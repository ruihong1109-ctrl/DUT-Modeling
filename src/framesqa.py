"""Verify image sequence and motion, including consistency against the shared Blender rig."""
import sys,os,json,hashlib,cv2,time,math
from pathlib import Path
import numpy as np
from filmplan import *
cv2.setNumThreads(2)
def qa(key,folder='reel/a',complete=True,full=True):
 track=registry[key]
 d=Path(folder)/key
 files=sorted(d.glob('[0-9][0-9][0-9][0-9].png'))
 now=len(files);needed=track.count
 assert now>0,(key,'missing')
 if complete:assert now==needed,(key,now,needed)
 logged={x['frame']:x for x in [json.loads(t)for t in (d/'render.jsonl').read_text().splitlines() if t]}
 stamps=[];prev=None;bad=[];times=[];seen=set();processed=0;P=None
 for k,path in enumerate(files):
  assert path.stem==str(k).zfill(4),(key,k,path)
  if not complete and k not in logged:continue
  e=logged[k];cost=e['seconds'];times.append(cost)
  eye,target,lens,dof=track.here(k)
  assert math.dist(e['camera'][0],eye)<.001 and math.dist(e['camera'][1],target)<.001 and abs(e['camera'][2]-lens)<.001,('camera',key,k)
  assert path.stat().st_size==e['bytes'],('truncated',path)
  if not full and k%11:continue
  frame=cv2.imread(str(path),cv2.IMREAD_COLOR)
  assert frame is not None and list(frame.shape[1::-1])==e['size'],('corrupt',path)
  small=cv2.resize(frame,(560,315),interpolation=cv2.INTER_AREA)
  ma=hashlib.blake2b(small.tobytes(),digest_size=12).hexdigest()
  if ma in seen:bad.append((k,'repeat'))
  seen.add(ma)
  gray=cv2.cvtColor(small,cv2.COLOR_BGR2GRAY)
  assert gray.max()>19 and gray.std()>1.,('black',key,k)
  if prev is not None:
   delta=cv2.absdiff(gray,prev)
   # Track corners over each pair. Discard weak responses or sections leaving view.
   mag=.0;mov=.0
   if full:
    pts=cv2.goodFeaturesToTrack(prev,320,.023,6.,blockSize=5)
    if pts is not None:
     q,ok,err=cv2.calcOpticalFlowPyrLK(prev,gray,pts,None,winSize=(17,17),maxLevel=2,criteria=(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,12,.026))
     sel=(ok[:,0].astype(bool)) & (err[:,0]<15.)
     if sel.sum()>=8:
      dist0=np.linalg.norm((q-pts)[sel,0,:],axis=1)*frame.shape[1]/560
      mag=np.percentile(dist0,90);mov=np.median(dist0)
   stamps.append((k,gray.mean(),delta.mean(),np.quantile(delta,.98),mov,mag))
  prev=gray;processed+=1
 a=np.asarray(stamps)
 drops=[]
 if len(a)>=7 and full:
  for j,row in enumerate(a):
   if j<=1 or j>=len(a)-2:continue
   k=int(row[0]);prior=np.median(a[[j-2,j-1,j+1,j+2]],axis=0)
   if row[2]>prior[2]*1.71+1.8 or (row[4]>2.1*prior[4]+.71 and row[5]>prior[5]+.741) or abs(a[j-1,1]-row[1])>3.6:drops.append(k)
 result={'shot':key,'n':now,'required':needed,'duration':now/FPS,'sum_s':round(sum(times),3),'seconds_per_frame':np.round(np.percentile(times,[5,50,95]),3).tolist(),'mean_s':round(np.mean(times),3),'bad':bad,'suspect':drops,'frames_checked':processed}
 if len(a)>0:
  result.update({'motion_px':np.round(np.percentile(a[:,4],[2,50,98]),3).tolist(),'p90_motion_px':np.round(np.percentile(a[:,5],[2,50,98]),3).tolist(),'drift':round(abs(a[1:,1]-a[:-1,1]).max(),3)if len(a)>1 else 0.0})
 print('SEQ',json.dumps(result,ensure_ascii=False),flush=True)
 (Path('log')/('seq_'+key+'.json')).write_text(json.dumps(result,indent=1))
 if not full:return
 np.savetxt(str(Path('log')/('seq_'+key+'.csv')),a,fmt='%.5f',delimiter=',',header='frame,level,avg_difference,p98_difference,median_flow_pixels,p90_flow_pixels')
 assert len(bad)==0
 return result
if __name__=='__main__':
 keys=sys.argv[1:]or [x.name for x in sorted(Path('reel/a').iterdir())if x.is_dir()]
 for k in keys:qa(k,os.getenv('REEL','reel/a'),not os.getenv('PARTIAL'),not os.getenv('QUICK'))

