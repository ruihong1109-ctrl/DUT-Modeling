"""One native 30 fps picture per PNG. Every take starts on a closed IDR frame."""
import os,sys,subprocess,json,time,math,hashlib
from pathlib import Path
from editlist import plan
from projector import submit,checksize,x264
from post import slide
from filmtype import title_frame
import cv2
import numpy as np
cv2.setNumThreads(int(os.getenv('CVTHREADS',2)))
folder=Path('reel/graded')
folder.mkdir(exist_ok=True,parents=True)
def movie(i,k,n,title):
 video=folder/f'{i:02d}_{k}.mp4';tag=video.with_suffix('.json')
 if video.exists()and tag.exists()and not os.getenv('OVERRIDE'):
  assert checksize(video,n)
  print('COMPLETE',k,n,flush=True);return
 path=Path('reel/a')/k
 assert len(list(path.glob('????.png')))==n
 proof=Path('log')/('seq_'+k+'.json')
 r=json.load(open(proof))
 assert r['n']==n and not r['bad'] and r['frames_checked']==n
 t0=time.time()
 tmp=video.with_suffix('.part.mp4')
 command=x264(tmp,crf='14.8',preset='slow',pix='bgr24',gop=90,cores=4,maxrate='32M')
 metadata=[];prev=None
 print('START',i,k,title,n,flush=True)
 with subprocess.Popen(command,stdin=subprocess.PIPE,bufsize=16*1024*1024)as ff:
  for j,im in slide(k):
   frame=title_frame(k,j,im)
   assert frame.shape==(1080,1920,3)
   small=cv2.resize(frame,(384,216),interpolation=cv2.INTER_AREA)
   lum=cv2.cvtColor(small,cv2.COLOR_BGR2GRAY)
   delta=0 if prev is None else float(cv2.absdiff(lum,prev).mean())
   metadata.append([j,round(float(lum.mean()),4),round(float(lum.std()),4),round(delta,4)])
   prev=lum
   submit(ff.stdin,frame)
  ff.stdin.close()
  if ff.wait()!=0:raise RuntimeError(('Encoder',k,ff.returncode))
 assert len(metadata)==n
 assert checksize(tmp,n)
 tmp.replace(video)
 cost=time.time()-t0
 doc=dict(shot=k,frames=n,sec=round(cost,3),size=video.stat().st_size,settings=command,metrics=metadata)
 tag.write_text(json.dumps(doc,ensure_ascii=False,indent=1))
 print('PRINT',i,k,n,'%.3f s'%cost,'%.3f fps'%(n/cost),'%.3f Mb/s'%(video.stat().st_size*8.e-6*30/n),flush=True)
def create(keys):
 t0=time.time()
 for i,k,label,f,n in plan():
  if keys and str(i)not in keys and k not in keys:continue
  movie(i,k,n,label)
 print('PRINT_TOTAL',round(time.time()-t0,2),flush=True)
if __name__=='__main__':create(sys.argv[1:])

