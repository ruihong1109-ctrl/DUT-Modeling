"""Independent checks after re-opening a Blender file."""
from pathlib import Path
import os,sys,math,bpy
from math import *
import numpy as np
from mathutils import Matrix,Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0,str(Path.cwd()/'src'))
from filmplan import *
sc=bpy.context.scene
south=bpy.data.collections['南门 · 校名石']
def obj(text):return next(o for o in south.all_objects if text in o.name)
T=obj('浅麻面板').matrix_world.inverted()
def xyz(ob):
 p=np.empty(len(ob.data.vertices)*3,'f')
 ob.data.vertices.foreach_get('co',p)
 M=np.array(T @ ob.matrix_world)
 Q=np.einsum('ij,kj->ik',p.reshape((-1,3)),M[:3,:3])+M[:3,3]
 assert np.isfinite(Q).all()
 return Q
floor=[ob for ob in sc.objects if any(ob.name.startswith(a)for a in ['地貌 · ','建筑散水与人行步道','校园广场与石铺地','机动车路网'])and ob.type=='MESH']
def testground(world):
 x,y,z=world;start=Vector((x,y,z+3))
 results=[]
 for ob in floor:
  M=ob.matrix_world.inverted()
  ok,p,_,_=ob.ray_cast(M@start,M.to_3x3()@Vector((0,0,-1)),distance=9)
  if ok:results.append(((ob.matrix_world@p).z,ob.name))
 return max(results,default=(-999,'?'))
obit=[];root=[];issues=[];trees=set();bad=0
for o in south.all_objects:
 if o.type!='MESH' or 'species'not in o.data:continue
 x,y,z=T @ o.location
 a,n=testground(o.location)
 if abs(a-o.location.z)>.008 or n.startswith(('建筑散水','机动车道','机动车路网','校园广场')):
  issues.append(('GROUND',o.name,round(x,2),round(y,2),n,round(o.location.z-a,5)))
 root.append(o.location.z-a)
 trees.add((round(x,3),round(y,3)))
 if abs(x)>16.1 or y>10:continue
 p=xyz(o);sel=(p[:,1]<1.09)&(p[:,1]>-.07)&(p[:,2]<3.)&(p[:,2]>1.1)&(np.abs(p[:,0])<10.19)
 if np.any(sel):issues.append(('WALL',o.name,round(x,2),round(y,2),int(sel.sum()),round(float(p[sel,1].min()),2)))
 if (p[:,2].min()>.01):issues.append(('FLOAT',o.name))
 if y>=8.25 and y<8.7:issues.append(('RAIL',o.name))
for o in south.all_objects:
 if o.get('颗数',0):bad+=int(o['颗数'])
near=sorted((dist(p,q),p,q)for p in trees for q in trees if p<q and dist(p,q)<1.51)
if near:issues.append(('CLOSE',near))
codes=[]
for ob in sorted([k for k in south.all_objects if '单字'in k],key=lambda o:xyz(o)[:,0].mean()):
 p=xyz(ob);codes.append(ob['单字'])
 if abs(float(p[:,1].max())+.0115)>.001:issues.append(('CHAR',ob.name))
 if np.any((p[:,2]<=1.445)|(p[:,2]>=2.989)):issues.append(('HEIGHT',ob.name))
assert ''.join(codes)=='大连理工大学'
print('ROOTS',len(trees),'PROBES',len(root),'CLEARANCE',np.round(np.percentile(root,[0,50,100]),5),'PEBBLES',bad,'CHARACTERS',''.join(codes))
print('NEAREST TREE',min((dist(p,q),p,q)for p in trees for q in trees if p!=q))
print('ISSUES',len(issues),issues[:25],flush=True)
flag=obj('五星红旗')
keys=flag.data.shape_keys.key_blocks
A=np.empty((len(keys),len(flag.data.vertices)*3),'f')
for i,k in enumerate(keys):k.data.foreach_get('co',A[i])
A=A.reshape((len(keys),-1,3));D=np.linalg.norm(A[:,:,:2],axis=2)
locks=np.flatnonzero(np.ptp(A[:,:,0],axis=0)<1.e-6)
assert D.min()>.077 and len(locks)==31
print('CLOTH',A.shape,'PINNED',len(locks),'POST_CLEARANCE',round(float(D.min()-.077),5),'SPEED',round(float(np.linalg.norm(np.diff(A,axis=0),axis=2).max()*30),3))
if 'stonegate'in registry:
 t=registry['stonegate']
 path=[t.here(i)[0]for i in range(t.count)]
 sp=np.linalg.norm(np.diff(path,axis=0),axis=1)*30
 zms=np.min([p[2]-testground(p)[0]for p in path])
 print('CAMERA',t.name,'FRAMES',len(path),'LOW',round(zms,3),'SPEED',np.round(np.percentile(sp,[0,50,100]),3))
 assert zms>=.5
if os.getenv('STRICT'):assert not issues

