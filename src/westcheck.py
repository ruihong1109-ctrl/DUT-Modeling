"""Numerical tests for the detached leaves and the clearance of the entrance walk."""
import sys,bpy,math,os,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
from filmplan import *
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=bpy.context.scene
def local(ob):
 raw=np.empty(len(ob.data.vertices)*3,dtype='f')
 ob.data.vertices.foreach_get('co',raw)
 coords=raw.reshape((-1,3))
 mat=np.array(ob.matrix_world)
 coords=np.einsum('ik,jk->ij',coords,mat[:3,:3])+mat[:3,3]
 assert np.isfinite(coords).all(),ob.name
 x,y,z,a=RG['lane']
 return np.einsum('ij,jk->ik',coords-np.array([x,y,z]),np.array([[cos(a),-sin(a),0.],[sin(a),cos(a),0.],[0.,0.,1.]]))
def collision(ob1,ob2):
 a,b=local(ob1),local(ob2)
 if np.any(a.max(axis=0)<b.min(axis=0)) or np.any(a.min(axis=0)>b.max(axis=0)):return False
 objs=[BVHTree.FromPolygons(co.tolist(),[p.vertices[:] for p in ob.data.polygons])for ob,co in [(ob1,a),(ob2,b)]]
 return objs[0].overlap(objs[1])
checks=[]
def check(mark,value):
 if not value:checks.append(mark)
def verify():
 fall=[ob for ob in s.objects if '着地帧'in ob and '母树'in ob]
 start=1;falls=[];speed=[];clearance=[];length=0
 for ob in fall:
  a=ob['起始帧'];b=ob['着地帧']
  curves=ob.animation_data.action.fcurves
  t=np.arange(a,b+1)
  xyz=np.array([[f.evaluate(int(i))for f in curves[:3]]for i in t])
  dz=np.diff(xyz[:,2])
  check('vertical '+ob.name,dz.max()<1.e-6 and dz.min()>-.052)
  check('after '+ob.name,abs(curves[2].evaluate(b+120)-curves[2].evaluate(b))<1.e-6)
  dxyz=np.diff(xyz,axis=0)
  speed.append(-dz.min()*30)
  p=relative('lane',xyz[0]);q=relative('lane',xyz[-1]);r=relative('lane',xyz[-min(16,len(xyz))])
  check('edge '+ob.name,abs(q[1])<2.662 and .0559<q[2]<.087)
  clearance.append(q[2]-.056)
  falls.append([ob.name,a,b,p,q,r])
  length+=len(t)
 print('FALLING',len(fall),'SAMPLES',length,'TERMINAL',np.round(np.percentile(speed,[0,50,100]),3),'GROUND DELTA',np.round(np.percentile(clearance,[0,50,100]),5))
 for j,(nm,a,b,p,q,r)in enumerate(falls):
  if 11<=q[0]<=24 or (p[0]>=8 and p[0]<26 and q[0]<16):
   print(j,a,b,np.round(p,2),np.round(q,2),np.round(r,2))
 Path('log/westleaves.json').write_text(json.dumps(falls,ensure_ascii=False,indent=1))
 bikes=[ob for ob in s.objects if ob.name.startswith('自行车 · ')]
 hedge=[ob for ob in s.objects if ob.name.startswith(('银杏路 · 灯具','西山7舍 · 门前立面','西山7舍 · 屋面','园篱 · 七舍'))]
 for i,ob in enumerate(bikes):
  V=local(ob)
  check('ground '+ob.name,abs(V[:,2].min()-.213)<.0043)
  for o2 in [*bikes[i+1:],*hedge]:
   hit=collision(ob,o2)
   if hit:checks.append(('BICYCLE',ob.name,o2.name,len(hit)))
 print('BICYCLES',len(bikes),'CLEARANCE OBJS',len(hedge))
 trees=[ob for ob in s.objects if ob.name.startswith('银杏') and '对应季相' in ob]
 for ob in trees:
  V=local(ob)
  if V[:,1].max()>6.793:
   x0,y0,z=relative('lane',ob.location)
   h1=V[:,1]+.00813*V[:,0]
   test=(h1>6.873)&(V[:,2]<19.0)&(abs(V[:,0])<51.6)
   if test.any():
    checks.append(('BRANCHES',ob.name,round(x0,3),round(h1.max(),3),test.sum()))
  check('roots '+ob.name,V[:,2].min()<.0)
 print('STREET TREES',len(trees),'FAULTS',checks,flush=True)
 if os.getenv('STRICT'):assert not checks
verify()

