"""Line of sight and chapter framing, based on actual geometry and lifetime."""
from spatial import *
import studiojob as sj,workbook as wk
lib.matched.argtypes=[P,P,P,P,I,I,P,P,I,P,P];lib.matched.restype=ct.c_int64
def go(g,a,b,low,high,steps,flags,keep=None):
 sel=np.array([(e['step'],e.get('last',999999999),sj.visibility(e))for e in g.ob],dtype='i')
 if keep is not None:sel[~keep,2]=0
 box=np.ascontiguousarray(np.stack([g.a,g.b],axis=1),'d')
 cap=np.empty((len(a),9),dtype='d')
 cap[:,:3]=a;cap[:,3:6]=b;cap[:,6]=low;cap[:,7]=high
 cap.view('i')[:,16]=steps;cap.view('i')[:,17]=flags
 result=np.zeros((len(a),2),'d')
 t=time.time()
 n=lib.matched(*g.inputs,len(g.ms),len(g.ob),box.ctypes.data,sel.ctypes.data,len(cap),cap.ctypes.data,result.ctypes.data)
 print('line tests',n,'rays',len(a),'hits',(result[:,1]>=0).sum(),round(time.time()-t,2),'s',flush=True)
 return result
def spots(p,q,lens,clip,step,mode,limit=.709,nx=3,ny=3,ratio=960/1440,span=.47):
 v=q-p;dist=np.linalg.norm(v,axis=1);r=np.cross(v,np.array([0.,0.,1.]))
 r/=np.linalg.norm(r,axis=1,keepdims=True)
 u=np.cross(r,v)
 dx,dy=np.meshgrid(np.linspace(-span,span,nx),np.linspace(-span,span,ny))
 h=dx.size
 target=q[:,None,:]+(r[:,None,:]*dist[:,None,None]*dx.reshape(1,-1,1)+u[:,None,:]*dy.reshape(1,-1,1)*ratio)*18./lens[:,None,None]
 return (np.repeat(p,h,0),target.reshape(-1,3),np.repeat(clip/dist,h),limit,np.repeat(step,h),np.repeat(mode,h))
def play(g,file='sight'):
 fs=np.asarray(sj.frames(g.rows,wk.W,wk.H,None,wk.RATE))
 assert len(fs)==wk.BODY
 stride=int(os.getenv('EACH','10'))
 idx=np.unique(np.concatenate([np.arange(0,len(fs),stride,dtype='i'),np.array(wk.START[:-1]),np.array(wk.START[1:])-1]))
 v=fs[idx,:]
 # step,ch,mode,localf,eye,at,lens,amount,near,grid
 n=3
 a=spots(v[:,4:7],v[:,7:10],v[:,10],v[:,12],v[:,0],v[:,2],.809,n,n,span=.407)
 rays=go(g,*a).reshape(-1,n*n,2)
 np.savez_compressed('build/'+file+'.npz',index=idx,selected=v,rays=rays)
 return analyze(g,file)
def analyze(g,file='sight'):
 d=np.load('build/'+file+'.npz')
 idx=d['index'];v=d['selected'];rays=d['rays']
 reports=[]
 for ch in sorted(set(map(int,v[:,1]))):
  ix=np.where(v[:,1]==ch)[0];r=rays[ix,:,0];m=r[:,4]
  k0=np.argmin(m);L=np.argmin(r.mean(1))
  avg=float(r.mean(1)[L]);ctr=float(m[k0])
  if avg>.527 and ctr>.35:continue
  k=L if avg<.41 else k0
  oo=[g.ob[i]['name']for i in map(int,rays[ix[k],:,1])if i>=0]
  section=next(i for i,c0,c1,a,b,label in wk.parts() if c0<=ch<c1)
  name=Counter(oo).most_common(1)[0][0]if oo else '-'
  pos=int(idx[ix[k]])
  step=int(v[ix[k],0])
  reports.append(dict(ch=ch,part=section,title=g.rows[step-1]['chapter'],step=step,frame=pos,center=round(ctr,4),mean=round(avg,4),low=round(float((r.mean(1)<.42).mean()),3),cover=name,closest=int(idx[ix[k0]]),more=int(idx[ix[L]]),front=[round(w,2)for w in r[k]]))
 for z in sorted(reports,key=lambda z:z['mean']):
  print(z['ch'],z['step'],z['mean'],z['center'],z['low'],z['title'][:20],z['cover'][:22])
 Path('log/'+file+'.json').write_text(json.dumps(reports,ensure_ascii=False,indent=1))
 print('FLAGGED',len(reports),'CHAPTERS (proximity, not necessarily a blockage)')
 return reports
if __name__=='__main__':
 g=Geo()
 if 'review'in sys.argv:analyze(g)
 else:play(g,os.getenv('SIGHT','sight'))

