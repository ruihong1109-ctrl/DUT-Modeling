"""Independent native MP4 sample table and full decode checks. No output trimming or re-timing."""
import struct,re,time,json,sys,os,hashlib,subprocess
from pathlib import Path
from collections import Counter
import numpy as np
from itertools import accumulate
import cv2
from projector import checksize
OUT=Path('reel/masters')
def fullsha(p):
 h=hashlib.sha256()
 with open(p,'rb')as fd:
  for block in iter(lambda:fd.read(4<<20),b''):h.update(block)
 return h.hexdigest()
def ints(x,offset,n):return struct.unpack_from('>'+str(n)+'I',x,offset)
def elements(raw,filename=False):
 cap=os.stat(raw).st_size if filename else len(raw)
 pos=0
 fd=open(raw,'rb')if filename else None
 while pos<cap:
  if fd:fd.seek(pos);h=fd.read(16)
  else:h=raw[pos:pos+16]
  size,tag=struct.unpack_from('>I4s',h)
  skip=8
  if size==1:
   size=struct.unpack_from('>Q',h,8)[0]
   skip=16
  if size==0:size=cap-pos
  assert 8<=size<=cap-pos,(size,pos,cap,tag)
  if fd:
   if tag==b'moov':
    fd.seek(pos+skip);body=fd.read(size-skip)
   else:body=size
  else:body=raw[pos+skip:pos+size]
  yield tag.decode('latin1'),body
  pos+=size
 if fd:fd.close()
def table(raw):return dict(elements(raw))
def timebox(q):
 if q[0]==0:return ints(q,12,2)
 return struct.unpack_from('>IQ',q,20)
def runs(raw,signed=False):
 n=ints(raw,4,1)[0]
 a=np.frombuffer(raw,dtype='>i4'if signed else '>u4',offset=8,count=2*n).astype(np.int64).reshape(-1,2)
 return np.repeat(a[:,1],a[:,0])
def inspect(path,expected=None):
 root=list(elements(path,True))
 tags=[t for t,p in root]
 assert tags.index('moov')<tags.index('mdat')
 moov=dict(root)['moov']
 movie=timebox(table(moov)['mvhd'])
 results={'tags':tags,'movie':movie}
 for k,x in elements(moov):
  if k!='trak':continue
  tk=table(x)
  hd=tk['tkhd']
  displaylen=struct.unpack_from('>Q'if hd[0]else '>I',hd,28 if hd[0]else 20)[0]
  data=table(tk['mdia'])
  rate,duration=timebox(data['mdhd'])
  kind=data['hdlr'][8:12].decode('latin1')
  samples=table(table(data['minf'])['stbl'])
  dt=runs(samples['stts'])
  count=ints(samples['stsz'],8,1)[0]
  assert len(dt)==count
  assert dt.sum()==duration
  edits=[]
  if 'edts'in tk:
   it=table(tk['edts'])['elst'];n=ints(it,4,1)[0]
   for j in range(n):
    w=20 if it[0]else 12
    edits.append(struct.unpack_from('>Qqi' if it[0]else '>Iii',it,8+w*j))
  block=dict(timescale=rate,media_duration=duration,playticks=displaylen,count=count,edits=edits,dt=Counter(map(int,dt)))
  if kind=='vide':
   comp=runs(samples['ctts'],bool(samples['ctts'][0]))if 'ctts'in samples else 0
   pts=np.sort(np.r_[0,np.cumsum(dt[:-1])]+comp)
   pts-=edits[0][1]if edits else 0
   mismatch=np.flatnonzero(pts*30!=np.arange(len(pts))*rate)
   block['pts_errs']=len(mismatch)
   block['firstpts']=int(pts[0])
   block['lastpts']=int(pts[-1])
   if len(mismatch):print('PTS errors',mismatch[:8],pts[mismatch[:8]])
   if 'stss'in samples:
    ids=np.frombuffer(samples['stss'],dtype='>u4',offset=8).astype(int)-1
    block['keyframes']=len(ids)
    block['maxgop']=int(max(np.diff(np.r_[ids,count]))) if len(ids)>0 else 0
   assert count==(expected or count)
   assert rate==30000 and set(dt)=={1000} and not len(mismatch),(kind,block)
  results[kind]=block
 if expected is not None:
  assert movie[0]*expected==movie[1]*30,(expected,movie)
  for k in ['vide','soun']:
   assert results[k]['playticks']*30==expected*movie[0],(k,expected,results[k])
  assert results['soun']['timescale']==48000
 return results
def parse_showinfo(f,n):
 # Different SPS at reel joins can restart a filter and reset showinfo's own n, but not PTS.
 frames=[];bad=[];hints=[]
 pat=re.compile(r'n:\s*(\d+) pts:\s*(-?\d+).*? duration:\s*(\d+) .*?iskey:(\d) .*?checksum:(\w+).*?mean:\[(\d+)\] stdev:\[([0-9.]+)\]')
 with open(f)as li:
  for ln in li:
   if 'pts_time:'in ln and 'showinfo'in ln:
    val=pat.search(ln)
    if not val:raise RuntimeError(ln[:180])
    j,f0,dt,k,crc,m,v=val.groups()
    if int(f0)!=len(frames)*1000 or int(dt)!=1000:bad.append((len(frames),int(f0),int(dt)))
    frames.append([int(f0),int(k),int(crc,16),int(m),float(v)])
   elif 'non-monoton'in ln.lower() or 'corrupt' in ln.lower()or 'error' in ln.lower() or 'invalid'in ln.lower():hints.append(ln[:180])
 assert len(frames)==n and not bad,(len(frames),n,bad[:10],hints[:10])
 return np.asarray(frames),hints
def decode(key,path,n):
 base=Path('log/decode_'+key)
 t=time.time()
 cmd=['env/ffmpeg','-nostdin','-hide_banner','-nostats','-xerror','-err_detect','explode','-threads','5','-i',str(path),'-map','0:v:0','-vf','scale=320:180:flags=area,format=gray,showinfo','-filter_threads','2','-an','-fps_mode','passthrough','-threads','1','-pix_fmt','gray','-f','rawvideo','pipe:1']
 stats=np.empty((n,6),'f')
 prev=None;count=0
 with open(base.with_suffix('.txt'),'w')as lg:
  with subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=lg,bufsize=8<<20)as pr:
   while True:
    raw=pr.stdout.read(320*180)
    if not raw:break
    assert len(raw)==320*180 and count<n,(len(raw),count,n)
    v=np.frombuffer(raw,dtype=np.uint8).reshape(180,320)
    view=v[12:172,:240]if key.startswith('record')else v
    if prev is not None:change=float(cv2.absdiff(view,prev).mean())
    else:change=0.
    mean,sd=cv2.meanStdDev(view)
    st=float(cv2.meanStdDev(view[39:-39,49:-49])[1][0,0])
    stats[count]=mean[0,0],sd[0,0],st,change,np.max(view),np.min(view)
    count+=1
    if count%3000==0:print('DECODED',key,count,n,'%.2f fps'%(count/(time.time()-t)),flush=True)
    prev=view
   if pr.wait()!=0:raise RuntimeError(('decode',key,count,pr.returncode))
 assert count==n,(count,n)
 frames,hints=parse_showinfo(base.with_suffix('.txt'),n)
 np.savez_compressed(base.with_suffix('.npz'),frames=frames,stats=stats)
 crc=np.where((frames[1:,2]==frames[:-1,2]))[0]+1
 black=np.where((stats[:,0]<11.)&(stats[:,1]<5.))[0]
 cuts=np.where(stats[:,3]>23.)[0]
 stoplist=[]
 for ix in np.split(crc,np.where(np.diff(crc)!=1)[0]+1):
  if len(ix)>=3:stoplist.append([int(ix[0]),int(ix[-1])])
 report=dict(decoded=count,pts_mismatches=0,duplicate_checksums=len(crc),frozen_spans=stoplist,black=black.tolist(),cuts=cuts.tolist(),errors=hints[:10],seconds=round(time.time()-t,2))
 if key.startswith('campus'):
  report['same']=crc.tolist()
  from editlist import plan
  intervals=[(x,k,x+y)for i,k,_,x,y in plan()if x<n]
  summary={}
  for f,k,e in intervals:
   q=stats[f+1:e,3]
   summary[k]=np.round(np.percentile(q,[1,50,99,100]),3).tolist()
  report['within_shot']=summary
  report['unexpected']=list(map(int,sorted(set(cuts)-set(x[0]for x in intervals))))
 print('DECODE OK',key,{k:(v[:6]if isinstance(v,list)else v)for k,v in report.items()if k!='within_shot'},flush=True)
 return report
def track(key,path):
 f=Path('log/volume_'+key+'.txt')
 with open(f,'w')as log:
  cmd=['env/ffmpeg','-nostdin','-hide_banner','-nostats','-xerror','-err_detect','explode','-threads','3','-i',str(path),'-vn','-map','0:a:0','-af','ebur128=peak=true:framelog=verbose','-f','null','-']
  subprocess.run(cmd,stderr=log,check=True)
 result=f.read_text()
 txt=result.split('Summary:')[-1]
 m=re.search(r'I:\s*([-\d.]+) LUFS.*?LRA:\s*([-\d.]+) LU.*?Peak:\s*([-\d.]+) dBFS',txt,re.S)
 assert m,txt
 vals=dict(zip(['LUFS','LRA','dBTP'],map(float,m.groups())))
 print('SOUND',key,vals,flush=True)
 assert vals['dBTP']<-.7 and -28<vals['LUFS']<-13
 return vals
def test(key,fast=False):
 video=OUT/(key+'.mp4')
 info=json.load(open(video.with_suffix('.json')))
 n=info['frames']
 assert video.stat().st_size==info['bytes']
 tables=inspect(video,n)
 for kind in ('movie','vide','soun'):print(kind,tables[kind],flush=True)
 assert checksize(video,n)
 if fast:return
 pic=decode(key,video,n)
 wave=track(key,video)
 digest=fullsha(video)
 r=dict(key=key,path=str(video),bytes=video.stat().st_size,tables=tables,decode=pic,loudness=wave,digest=digest)
 Path('log/check_'+key+'.json').write_text(json.dumps(r,ensure_ascii=False,indent=2))
 print('VERIFIED',key,digest,flush=True)
if __name__=='__main__':test(sys.argv[1],'fast' in sys.argv)

