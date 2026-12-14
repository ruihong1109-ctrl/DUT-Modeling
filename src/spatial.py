"""Use build-time geometry for non-intrusive audit while renderers work."""
from pathlib import Path
from studiojob import stock
from editlist import plan,registry
from stillpoints import STILLS
from collections import Counter
from math import sqrt
import sys,math,os,json,time,ctypes as ct
import numpy as np
P=ct.c_void_p;I=ct.c_int
lib=ct.CDLL(str(Path("env/spatial.dylib").resolve()))
lib.safety.argtypes=[P,P,P,P,P,I,P,I,ct.c_double,P];lib.safety.restype=ct.c_int64
lib.support.argtypes=[P,P,P,P,P,I,P,I,P];lib.support.restype=ct.c_int64
class Geo:
 def __init__(self):
  self.repo=Path('capture/layoutstaging7')
  self.raw=np.memmap(self.repo/'geometry.bin',mode='r',dtype='B')
  self.ms,self.ob,self.rows=stock(self.repo)
  self.ranges=np.array([[q['offset'],q['vertices'],q['triangles']]for q in self.ms],dtype='uint64')
  self.mid=np.array([o['mesh']for o in self.ob],'i')
  self.mat=np.asarray([o['m']for o in self.ob],'d').reshape(-1,3,4)
  self.live=np.asarray(['last'not in o and not o.get('hidden')for o in self.ob])
  self.tags=np.array([o.get('tag','')for o in self.ob])
  self.kind=np.array([q['species'] for q in self.ms])[self.mid]
  self.shift=self.mat[:,:,3]
  self.t=self.mat[:,:,:3]
  self.lo=np.asarray([q['lo']for q in self.ms])[self.mid]
  self.hi=np.asarray([q['hi']for q in self.ms])[self.mid]
  self.md=np.einsum('nij,nj->ni',self.t,(self.lo+self.hi)*.5)+self.shift
  self.r=np.einsum('nij,nj->ni',np.abs(self.t),(self.hi-self.lo)*.5)
  self.a=self.md-self.r;self.b=self.md+self.r
  self.inputs=(self.raw.ctypes.data,self.ranges.ctypes.data,self.mid.ctypes.data,self.mat.ctypes.data)
  assert min(self.mid)>=0 and max(self.mid)<len(self.ms)
  assert np.isfinite(self.md).all()and np.isfinite(self.r).all()
  assert int(self.ranges[-1,0]+16*sum(self.ranges[-1,1:]))==len(self.raw)
  assert all(i==o['id'] for i,o in enumerate(self.ob))
 def allowed(self,season):
  return self.live & (((self.tags=='') | (self.tags==('+'+season))) | (np.char.startswith(self.tags,'-') & (self.tags!=('-'+season))))
 def overlap(self,pos,radius):
  return (self.b>=pos.min(0)-radius).all(1)&(self.a<=pos.max(0)+radius).all(1)
 def geo(self,oid):
  offset,vertices,triangles=map(int,self.ranges[self.mid[oid]])
  xyz=np.ndarray((vertices,4),'f',self.raw,offset=offset)[:,:3]
  face=np.ndarray((triangles,4),'I',self.raw,offset=offset+16*vertices)
  return np.einsum('ij,nj->ni',self.t[oid],xyz)+self.shift[oid],face
 def check(self,key,pos,radius,season='summer',restriction=None):
  pos=np.ascontiguousarray(pos,'d')
  sel=self.allowed(season)&self.overlap(pos,radius)
  active=np.flatnonzero(sel).astype('i')
  out=np.full((len(pos),4),-1.,'d')
  cycles=lib.safety(*self.inputs,active.ctypes.data,len(active),pos.ctypes.data,len(pos),radius,out.ctypes.data)
  found=np.where(out[:,0]>=0)[0]
  hits=[(int(j),self.ob[int(out[j,2])]['name'],round(out[j,3],6))for j in np.where(out[:,2]>=0)[0]]
  mindist=None;detail=[]
  if len(found):
   for obj in sorted(set(map(int,out[found,1]))):
    q=np.where(out[:,1]==obj)[0];j=q[np.argmin(out[q,0])]
    detail.append(dict(frame=int(j),distance=round(float(sqrt(out[j,0])),6),object=self.ob[obj]['name'],id=obj,group=self.ob[obj]['group']))
   detail.sort(key=lambda e:e['distance']);mindist=detail[0]['distance']
  doc=dict(shot=key,tested=len(pos),radius=radius,placed=len(active),samples=cycles,crossings=hits,near=detail)
  print(key,'samples',cycles,'candidates',len(active),'min',mindist,detail[0]['object']if detail else '','crossings',len(hits),flush=True)
  return doc
 def cams(self):
  results=[];t=time.time()
  for i,k,label,start,count in plan():
   tr=registry[k]
   points=np.array([tr.here(j)[0] for j in range(count)])
   doc=self.check(k,points,max(.341,1.36*tr.clip),tr.season,tr.keep)
   doc.update(i=i,start=start,clip=tr.clip)
   results.append(doc)
  for j,(label,p,q,l)in enumerate(STILLS):results.append(self.check('A%02d'%(j+1),np.array([p]),.731))
  out=Path('log/clearances.json')
  out.write_text(json.dumps(results,ensure_ascii=False,indent=1))
  total=sum(x['tested']for x in results);hits=sum(len(x['crossings'])for x in results)
  print('CAMERA_CHECK',total,'tests',hits,'hits',round(time.time()-t,3),'s',flush=True)
 def plants(self):
  t=time.time()
  extra=np.array([x['name'].startswith('山林树形 ')for x in self.ms])[self.mid]
  trees=np.flatnonzero(((self.kind!='')|extra)&self.live)
  roots=self.shift[trees].copy()
  out=np.full((len(trees),4),-1.e4,'d')
  v=self.live&(self.kind=='')&~extra
  terrain=np.array([e['group'].startswith(('01 ·','02 ·')) and ('远景' not in e['name']) for e in self.ob])
  keep=np.array([('idx'not in o)and not o.get('tag') for o in self.ob])
  def support(allowed):
   active=np.flatnonzero(allowed).astype('i')
   cycles=lib.support(*self.inputs,active.ctypes.data,len(active),roots.ctypes.data,len(roots),out.ctypes.data)
   print('TREE_DIMENSION',len(active),'items',cycles,'tests',flush=True)
  support(terrain&v)
  geo=out.copy()
  support(~terrain&v&keep)
  rz=roots[:,2];low=self.a[trees,2]
  err=low-out[:,0]
  buckets=np.where(err>.028)[0]
  print('roots',len(trees),'base gaps >.028m',len(buckets),'without base',int((out[:,0]<-1000).sum()),'terrain gaps',int(((low-geo[:,0])>.028).sum()),flush=True)
  print('distribution',np.round(np.percentile(err,[0,.1,1,25,50,75,99,99.9,100]),3))
  roof=np.where((rz-out[:,2]<-1.45)&(rz-geo[:,0]>-1.)&(out[:,2]<self.b[trees,2]+2.))[0]
  print('canopy-obstacle screen',len(roof),flush=True)
  print(Counter(self.ob[trees[j]]['group'] for j in buckets).most_common(15))
  IDs=sorted(buckets,key=lambda j:-err[j])
  def mark(j):
   k=trees[j];o=self.ob[k]
   return (int(k),o['group'],o['name'],np.round(roots[j],4).tolist(),round(float(err[j]),5),round(float(rz[j]-geo[j,0]),5),self.ob[int(out[j,1])]['name']if out[j,1]>=0 else '-')
  report=dict(total=len(trees),gaps=[mark(j) for j in IDs],obstructions=[mark(j) for j in roof])
  Path('log/treebase.json').write_text(json.dumps(report,ensure_ascii=False,indent=1))
  np.savez_compressed('build/heightcheck.npz',ids=trees,pts=roots,base=low,terrain=geo,report=out)
  print('largest',report['gaps'][:5],flush=True)
  print('PLANT_CHECK',len(trees),round(time.time()-t,2),flush=True)
if __name__=='__main__':
 g=Geo()
 if len(sys.argv)<2 or 'cams'in sys.argv:g.cams()
 if len(sys.argv)<2 or 'plants'in sys.argv:g.plants()
