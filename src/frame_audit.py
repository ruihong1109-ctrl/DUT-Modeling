"""Validate visibility of the recorded construction from selected angles."""
import cv2,sys,math
from pathlib import Path
import numpy as np
from studiojob import readlog 
def stat(f):
 im=cv2.imread(str(f),cv2.IMREAD_GRAYSCALE)
 if im is None:raise ValueError(f)
 h,w=im.shape
 def metrics(c):
  q=cv2.Canny(c,24,74)
  return np.std(c),np.mean(q)/2.55,np.percentile(c,95)-np.percentile(c,5),np.max(np.bincount((c//10).ravel()))/c.size
 return [*metrics(im),*metrics(im[h//4:-h//4,w//4:-w//4])]
def check(src='stepaudit'):
 xs=readlog('capture/layoutstaging7/record.jsonl')
 cv2.setNumThreads(1)
 paths=sorted((Path('preview')/src).glob('????.jpg'))
 print(src,len(paths))
 fs=np.array([int(f.stem)for f in paths])
 stats=np.array([stat(f)for f in paths])
 np.save('build/'+src+'_metrics.npy',stats)
 for j in (0,1,4,5,7):
  order=np.argsort(stats[:,j])if j!=7 else np.argsort(-stats[:,j])
  chosen={}
  for k in order: 
   step=int(fs[k]);ch=xs[step-1]['ch']
   if ch not in chosen:chosen[ch]='%d:%.2f'%(step,stats[k,j])
  print(j,' '.join(list(chosen.values())[:21]))
 print('flat',list(map(int,fs[(stats[:,0]<5)|(stats[:,1]<.19)|(stats[:,7]>.845)]))[:80])
if __name__=='__main__':check(*sys.argv[1:])
