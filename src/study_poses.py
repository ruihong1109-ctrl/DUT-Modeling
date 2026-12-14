import studiojob as sj,workbook as wk
from pathlib import Path
import numpy as np,os,cv2,sys,json,subprocess
from scanrecord import arranged
def chapters(idx,folder,percent=(.003,.245,.526,.815,.997)):
 base=Path('preview')/folder;base.mkdir(exist_ok=True,parents=True)
 ms,ob,rows=sj.stock(wk.ROOT)
 fs0=sj.frames(rows,wk.W,wk.H,None,wk.RATE)
 w,h=1140,760;asset='vcheck'
 job=base/'posed.job'
 fs=[];cards=[]
 for k in idx:
  beg=wk.BEGINS[k];end=wk.BEGINS.get(k+1,wk.BODY)
  for j in percent:
   f=min(end-1,int(beg+j*(end-beg)))
   pose=fs0[f];fs.append(pose)
   cards.append((str(f),f"{k}   {pose[0]}    {j*100:.1f}%"))
 sj.pack(job,ms,ob,fs,w,h,2,1792)
 with subprocess.Popen(['env/studio',str(wk.ROOT),str(job)],stdout=subprocess.PIPE)as pr:
  for i,f in enumerate(fs):
   buf=pr.stdout.read(w*h*4)
   if len(buf)!=w*h*4:raise RuntimeError((i,f,len(buf),pr.poll()))
   array=np.frombuffer(buf,'uint8').reshape(h,w,4)
   cv2.imwrite(str(base/(cards[i][0]+'.jpg')),array[:,:,:3],[cv2.IMWRITE_JPEG_QUALITY,96])
  assert not pr.wait()
 arranged(base,cards,len(percent),5,288)
 print('SAMPLES',len(fs),flush=True)
 job.unlink()
if __name__=='__main__':chapters(list(map(int,sys.argv[2:])),sys.argv[1])

