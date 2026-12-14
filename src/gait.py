"""Optical-flow check on the encoded film. Frame centres, no tests through editorial cuts."""
import numpy as np, cv2,sys,subprocess,json,time
from pathlib import Path
from editlist import plan
cv2.setNumThreads(2)
source=next(Path('../outputs').glob('03_*.mp4'))
w,h=640,360
def clip(pr):
 while True:
  b=pr.stdout.read(w*h)
  if not b:break
  assert len(b)==w*h
  yield np.frombuffer(b,dtype='u1').reshape(h,w)
def move(b,a,pts):
 p,status,errors=cv2.calcOpticalFlowPyrLK(b,a,pts,None,winSize=(17,17),maxLevel=3,criteria=(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,15,.008))
 q=(p-pts).reshape(-1,2)
 ok=status.ravel()&(errors.ravel()<20)
 ok=ok.astype(bool)&np.isfinite(q).all(1)&(np.linalg.norm(q,axis=1)<31.)
 return q,ok
def inspect(a,b,c):
 p=cv2.goodFeaturesToTrack(b,164,.005,15,blockSize=5)
 if p is None or len(p)<7:return None
 left,okl=move(b,a,p);right,okr=move(b,c,p);ok=okl&okr
 if ok.sum()<7:return None
 l=left[ok];r=right[ok]
 accel=np.linalg.norm(r+l,axis=1);vel=np.linalg.norm((r-l)*.5,axis=1)
 return [int(ok.sum()),float(np.median(vel)),float(np.median(accel)),float(np.percentile(accel,85)),float(np.mean(accel>.45)),float(a.mean()+c.mean()-2*b.mean())]
def go():
 start=time.time();tracks=[];bad=[];test=0;footage=[];omit=[]
 with subprocess.Popen(['env/ffmpeg','-nostdin','-loglevel','error','-xerror','-threads','2','-i',str(source),'-an','-vf','scale=640:360:flags=area,format=gray','-filter_threads','1','-fps_mode','passthrough','-threads','1','-pix_fmt','gray','-f','rawvideo','pipe:1'],stdout=subprocess.PIPE,bufsize=2<<20)as pr:
  seq=clip(pr)
  for i,key,title,x,n in plan():
   a=next(seq);b=next(seq);res=[]
   for j in range(1,n-1):
    c=next(seq)
    stat=inspect(a,b,c);a,b=b,c
    if stat is None:omit.append(x+j);continue
    test+=1
    obs=[x+j]+stat;res.append(obs);footage.append(obs)
    if stat[2]>.47 or abs(stat[5])>4.5:bad.append([key,obs])
   vals=np.array(res)
   assert vals.size>0 and np.isfinite(vals).all()
   section=dict(take=key,tests=len(res),motion=float(np.median(vals[:,2])),accel=np.percentile(vals[:,3],[50,95,100]).round(5).tolist(),worst=int(vals[vals[:,3].argmax(),0]))
   tracks.append(section);print('FLOW',i,section,flush=True)
  assert next(seq,None)is None and not pr.wait()
 out=dict(total=5400,tests=test,omit=omit,sections=tracks,flagged=bad,elapsed=time.time()-start)
 assert test+len(omit)==5400-len(tracks)*2
 np.save('log/flow_master.npy',np.array(footage))
 Path('log/flow_master.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 print('FLOW master tested',test,'low-contrast',len(omit),'for review',len(bad),'sec',round(time.time()-start,2),flush=True)
if __name__=='__main__':go()
