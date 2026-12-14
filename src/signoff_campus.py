"""Cross-check the three published files against the decoded masters and fresh Blender readback."""
from pathlib import Path
import json,sys,re,os
import numpy as np
import cv2
from publish import dest,names
from mediaqa import fullsha,inspect
def read(p):return json.loads(Path(p).read_text())
def check_movies():
 out={}
 timing=read('build/record_timing.json')
 for key,n in [('campus',5400),('record',67500)]:
  path=dest/names[key]
  q=read('log/check_'+key+'.json')
  z=read('reel/masters/'+key+'.json')
  assert path.stat().st_size==q['bytes']==z['bytes']
  assert fullsha(path)==q['digest']
  assert n==z['frames']==q['decode']['decoded']
  assert not q['decode']['pts_mismatches'] and not q['decode']['errors']
  tbl=inspect(path,n)
  assert json.loads(json.dumps(tbl))==q['tables']
  assert tbl['vide']['pts_errs']==0 and tbl['vide']['dt'][1000]==n
  assert tbl['soun']['timescale']==48000 and tbl['vide']['timescale']==30000
  log=Path('log/apple_'+key+'.log').read_text()
  assert path.name in log and '1920x1080 30.000 fps'in log
  chapter=[(float(t),c) for t,c in re.findall(r'^CHAPTER ([.\d]+) (.+)$',log,re.M)]
  assert len(chapter)==len(z['chapters'])==tbl['text']['count']
  assert f'AVFOUNDATION {n} frames, 0 sample-time mismatches, 0 empty, 0 wrong raster.'in log
  assert f'PCM 48000 Hz 2 channels {n*1600} samples. AVReader completed 1'in log
  for (t,c),(frame,tag) in zip(chapter,z['chapters']):
   assert tag==c and abs(t*30-frame)<.001,(tag,c,t,frame)
  a=np.load('log/decode_'+key+'.npz')['frames']
  assert len(a)==n and np.array_equal(np.arange(n)*1000,a[:,0])
  lo,hi=(0,n) if key=='campus'else (timing['begin'],timing['finish'])
  same=np.where(np.diff(a[lo:hi,2])==0)[0]
  assert len(same)==0,(key,len(same),same[:7])
  out[key]=dict(file=path.name,sha256=q['digest'],bytes=path.stat().st_size,decoded=n,seconds=n/30,chapter_count=len(chapter),pcm_frames=n*1600,check_range=[lo,hi],consecutive_repeated=len(same))
  print('VERIFIED MOVIE',out[key],flush=True)
 return out
def clean(f):
 t=Path(f).read_text()
 assert 'Blender quit'in t and not re.search(r'Traceback|Error:|unfreed|Exception ignored|WARNING',t),f
 return t
def check_views(r):
 name='standpoints'+r
 p=Path('preview/fullscene')/name
 data=read(p/'proof.json')
 assert len(data)==12 and {x['key']for x in data}=={f'A{i:02}'for i in range(1,13)}
 assert 'STILL FINISHED 12'in clean('log/'+name+'.log')
 out={}
 for x in data:
  k=x['key']
  assert x['selected'] and x['name']==x['after']
  assert x['scene']==('总图 · 正北俯视'if k=='A12'else '取景 · 校园静帧')
  img=cv2.imread(str(p/(k+'.png')))
  assert img is not None and img.std()>12.
  if k=='A12':
   assert img.shape[0]==img.shape[1]
  else:assert img.shape[:2]==(486,864)
  if int(k[1:])<=10:
   old=cv2.imread('preview/fullscene/standpoints15/'+k+'.png')
   err=cv2.absdiff(img,old).mean()
   print('CROSSCHECK',k,round(err,5),flush=True)
   out[k]=float(err)
   assert err<1.0
 return out
def check_scene(r):
 key='release'+r
 path=dest/names['scene']
 v=read('log/'+key+'_verified.json')
 w=read('build/validate_release.json')
 assert Path(v['source']).stem==key and w['source']==path.name
 assert w['sha256']==v['sha256']==fullsha(path)
 for sk in v:
  if sk not in ('sec','source'):assert v[sk]==w[sk],sk
 base=read('log/release13_verified.json')
 for sk in base:
  if sk not in ('sec','source','sha256'):assert base[sk]==v[sk],sk
 assert w['views']==47 and w['timeline']==35 and w['frames']==5400
 assert w['assets']==48 and w['snippets']==1476 and len(w['guide'])==4
 for f in ['task_'+key,'verify_'+key,'reopened'+r,'assets_delivered'+r]:
  t=clean('log/'+f+'.log')
  if f.startswith('reopened'):
   for v0 in ['EXTERNAL []','ACTIVE Layout 凌水 · 校园','VERIFIED PLAN','VERIFIED STILL SCENE','NATIVE CAMERA KEYS 5400']:assert v0 in t
  if f.startswith('assets_'):assert 'APPENDED & PLACED 48' in t and 'MISSING IMAGE PATHS []' in t
 print('VERIFIED MODEL',path.name,v['sha256'],path.stat().st_size,flush=True)
 return dict(file=path.name,sha256=v['sha256'],bytes=path.stat().st_size,still_compare=check_views(r))
def check_promo(r):
 name='delivered'+r
 p=Path('preview/fullscene')/name
 t=clean('log/full_'+name+'.log')
 logo=read('build/guide/manifest.json')[1]['shots']
 frames=[i['start']+(i['stop']-i['start']+1)//2 for i in logo]
 counts={}
 samples=sorted(p.glob('*.png'))
 assert len(samples)>=6
 for f in samples:
  assert int(f.stem)in frames and (' '+str(int(f.stem))+' CPU 11 spp')in t
  a,b=cv2.imread(str(f)),cv2.imread('preview/fullscene/delivered13/'+f.name)
  assert a.shape==b.shape and a.std()>10
  e=cv2.absdiff(a,b)
  counts[f.name]=[float(e.mean()),float(np.percentile(e,99)),int(e.max())]
  assert e.mean()<1.,(f.name,counts[f.name])
 print('VERIFIED MOTION SAMPLES',len(samples),'mean variation at most',max(z[0]for z in counts.values()),flush=True)
 return counts
if __name__=='__main__':
 r=sys.argv[1]
 if r=='movies':check_movies()
 elif r=='stills':print(check_views(sys.argv[2]))
 else:
  report=check_movies()
  report['scene']=check_scene(r)
  report['samples']=check_promo(r)
  for key in names:
   pub=next(x for x in reversed([json.loads(row)for row in Path('log/publications.jsonl').read_text().splitlines()])if x['product']==key)
   assert report[key]['sha256']==pub['sha256'] and report[key]['bytes']==pub['bytes']
  Path('log/signoff_'+r+'.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
  print('ALL THREE VERIFIED')
