"""Compile chaptered 1080p footage offline. Atomic per-reel checkpoints."""
import os,sys,subprocess,json,time,math,threading,hashlib
from pathlib import Path
import numpy as np
import cv2
from workbook import *
def x264(output,crf='16.7',preset='medium',pix='bgra',gop=90,cores=5,maxrate='28M',filters=''):
 to709='scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p'
 return ['env/ffmpeg','-y','-nostdin','-hide_banner','-loglevel','error','-f','rawvideo','-pix_fmt',pix,'-s:v','1920x1080','-r','30','-i','pipe:0','-an','-filter_threads','2',
 '-vf',(filters+',' if filters else '')+to709,'-color_range','tv','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
 '-c:v','libx264','-preset',preset,'-threads',str(cores),'-crf',str(crf),'-g',str(gop),'-x264-params','aq-mode=3:aq-strength=0.83:bframes=3:ref=4:deblock=-1,-1:rc-lookahead=39:vbv-init=0.86',
 '-maxrate',maxrate,'-bufsize','46M','-profile:v','high','-level:v','4.1','-pix_fmt','yuv420p','-movflags','+faststart','-video_track_timescale','30000',str(output)]
def checksize(movie,n):
 cap=cv2.VideoCapture(str(movie))
 props=[int(cap.get(k))for k in (cv2.CAP_PROP_FRAME_COUNT,cv2.CAP_PROP_FRAME_WIDTH,cv2.CAP_PROP_FRAME_HEIGHT,cv2.CAP_PROP_FPS)]
 cap.release()
 if props!=[n,1920,1080,FPS]:raise ValueError((movie,n,props))
 return True
def submit(writer,picture):
 if picture.dtype!='uint8' or not picture.flags.c_contiguous:raise ValueError('frame data')
 data=memoryview(picture).cast('B')
 cnt=writer.write(data)
 if cnt!=len(data):raise RuntimeError((cnt,len(data)))
def grade(v):
 s=v[::10,::10,:3].astype(np.int32)
 # in the display-referred gamma space
 g=(s[:,:,1]*172+s[:,:,2]*54+s[:,:,0]*18)//244
 return (float(g.mean()),float(g.std()),float(g[24:72,36:108].std()),float(np.mean(np.abs(np.diff(g)))) ,float(np.mean(np.abs(np.diff(g,axis=0)))))
def completed(slot, count, base=OUT):
 m=base/('part%02d'%slot)
 video=m.with_suffix('.mp4')
 if video.exists() and m.with_suffix('.json').exists() and checksize(video,count):
  print('Already complete',slot,video,count,flush=True)
  return True
 return False

def assemble(slot,c0,c1,begin,end,label,ms,ob,fs,base=OUT,sample=False):
 m=base/('part%02d'%slot);video=m.with_suffix('.mp4')
 meta=m.with_suffix('.json')
 if not sample and completed(slot,end-begin,base):return
 job=m.with_suffix('.job');tmp=m.with_suffix('.part.mp4')
 aa=int(os.getenv('AA','4'));ss=int(os.getenv('SMAP','2816'))
 assert len(fs)==end-begin
 pack(job,ms,ob,fs,W,H,aa,ss)
 run=Session()
 stream=np.empty((H,W,4),dtype=np.uint8)
 metrics=[]
 t=time.time();s0=t
 print('REEL_START',slot,c0,c1,begin,end,label,'AA',aa,'MAP',ss,flush=True)
 with open(m.with_suffix('.txt'),'w')as logfile:
  with subprocess.Popen(['env/studio',str(ROOT),str(job)],stdout=subprocess.PIPE,stderr=logfile,bufsize=16*1024*1024)as stage:
   try:
    with subprocess.Popen(x264(tmp,crf=os.getenv('QUALITY','16.7'),preset=os.getenv('PRESET','medium'),cores=int(os.getenv('THREADS',5))),stdin=subprocess.PIPE,bufsize=16*1024*1024)as enc:
     for j,frame in enumerate(fs):
      got=stage.stdout.readinto(stream)
      if got!=stream.nbytes:raise RuntimeError(('truncated',j,got,stage.poll()))
      step=frame[0]
      g=grade(stream)
      metrics.append((step,)+tuple(round(i,3)for i in g))
      if max(g[1:])<.14:raise ValueError(('empty image',step,j,g))
      im=run.frame(step,j+begin,stream);submit(enc.stdin,im)
      now=time.time()
      if now-s0>25 or j+1==len(fs):
       print('STEP',slot,j+1,len(fs),step,'%.2f fps'%((j+1)/(now-t)),flush=True);s0=now
     enc.stdin.close()
     if enc.wait()!=0:raise RuntimeError('Encode rejected')
   except BaseException:
    if stage.poll()is None:stage.terminate()
    raise
   if stage.wait()!=0:raise RuntimeError('Studio viewer error')
 checksize(tmp,end-begin)
 tmp.rename(video)
 stats=np.array(metrics)
 np.save(m.with_suffix('.npy'),stats)
 summary=dict(start=begin,frames=end-begin,ch=c0,part=slot,label=label,time=round(time.time()-t,2),aa=aa,shadows=ss,first_step=int(fs[0][0]),last_step=int(fs[-1][0]),min_global_std=round(float(np.min(stats[:,2])),2),min_middle_std=round(float(np.min(stats[:,3])),2),size=video.stat().st_size)
 meta.write_text(json.dumps(summary,ensure_ascii=False,indent=2))
 job.unlink()
 print('REEL_COMPLETE',summary,flush=True)
def produce(indices,sample=None):
 t=time.time()
 cv2.setNumThreads(1)
 fs=None
 for slot,c0,c1,begin,end,label in parts():
  if indices and slot not in indices:continue
  # A fully checkpointed run needs neither geometry nor camera interpolation.
  if fs is None:
   if not sample and completed(slot,end-begin):continue
   ms,ob,data=stock(ROOT)
   fs=frames(data,W,H,None,RATE)
   assert len(fs)==BODY
  if sample:
   picked=[j for j in range(begin,end) if sample[0]<=fs[j][0]<=sample[1]]
   if not picked:continue
   base=Path('preview/recordcheck');base.mkdir(exist_ok=True)
   start=picked[0];stop=picked[-1]+1
   assemble(slot,c0,c1,start,stop,label,ms,ob,fs[start:stop],base,True)
  else:
   assemble(slot,c0,c1,begin,end,label,ms,ob,fs[begin:end])
 print('TOTAL_SECONDS',time.time()-t,flush=True)
if __name__=='__main__':
 if len(sys.argv)>1 and sys.argv[1]=='test':
  produce(None,list(map(int,sys.argv[2:4])))
 else:
  produce(list(map(int,sys.argv[1:])))

