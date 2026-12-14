"""Verify landed pots, roots, path framing and wall clearance on the main axis."""
from pathlib import Path
import os,sys,math,bpy
from math import *
import numpy as np
from mathutils import Vector
sys.path.insert(0,str(Path.cwd()/'src'))
from filmplan import *
sc=bpy.context.scene
main=bpy.data.collections['主楼 · 1963']
def find(key):return next(o for o in main.all_objects if key in o.name)
T=find('中楼 · 六层开窗墙').matrix_world.inverted()
def local(ob):
 a=np.empty(len(ob.data.vertices)*3,'f');ob.data.vertices.foreach_get('co',a)
 m=np.array(T @ ob.matrix_world)
 return a.reshape((-1,3))@m[:3,:3].T+m[:3,3]
def probe(objs,p,height=.16,below=2.):
 hit=[]
 for ob in objs:
  M=ob.matrix_world.inverted()
  ok,v,n,i=ob.ray_cast(M@(p+Vector((0,0,height))),M.to_3x3()@Vector((0,0,-1)),distance=height+below)
  if ok:hit.append(((ob.matrix_world@v).z,ob.name))
 return max(hit,default=(-999,'none'))
floor=[find('草坪与花池'),find('两列可移动花箱'),find('主楼前 · 方石'),find('门前 · 七级'),find('门厅 · 五开间')]
for ob in main.all_objects:
 if '外院入口'in ob.name or '拱窗和回纹'in ob.name:floor.append(ob)
flowers=[];specimen=[];clashes=[];issues=[]
for ob in main.all_objects:
 if ob.type!='MESH':continue
 is_tree='species'in ob.data
 root=ob.matrix_world.translation;x,y,z=T@root
 is_flower=ob.name.startswith(('中国石竹','蓝花鼠尾草','一串红','玉簪','月季丛'))
 if not(is_tree or is_flower):continue
 ground,nm=probe(floor,root)
 dz=root.z-ground
 if abs(dz)>.007:issues.append(('root',ob.name,round(x,2),round(y,2),round(dz,4),nm))
 if is_flower:
  flowers.append(dz);continue
 specimen.append((x,y,z))
 p=local(ob)
 if np.min(p[:,2])>z+.004:issues.append(('float',ob.name))
 XX=np.abs(p[:,0]);Y=p[:,1];Z=p[:,2]
 h=np.where(XX<22,-.157,np.where(XX<30.64,.878,1.499))
 collision=(Y>h)&(XX<58.)&(Y<9.73)&(Z<15.116) | ((XX<11.975)&(Y>-5.838)&(Y<.1)&(Z>.4)&(Z<8.91))
 collision|=(XX>57.612)&(Y>-51.76)&(Y<23.)&(XX<72.)&(Z<16.526)
 if collision.sum():clashes.append((ob.name,round(x,3),round(y,3),int(collision.sum()),np.round([p[collision].min(axis=0),p[collision].max(axis=0)],2).tolist()))
if len(specimen)>1:
 print('TREE MIN',min((dist(p,q),p,q)for p in specimen for q in specimen if p<q))
print('ROOTS',len(specimen),'FLOWERS',len(flowers),'DIFFERENCE',np.round(np.percentile(flowers,[0,50,100]),5).tolist()if flowers else '-')
print('GROUND',len(issues),issues[:10]);print('WALLS',len(clashes),clashes[:10])
if 'axes'in registry:
 t=registry['axes'];path=[t.here(i)[0]for i in range(t.count)]
 sp=np.linalg.norm(np.diff(path,axis=0),axis=1)*30
 dz=min(p[2]-probe(floor,Vector(p),0.,32.)[0]for p in path)
 print('CAMERA',len(path),'MIN GROUND',round(dz,3),'SPEED',np.round(np.percentile(sp,[0,50,100]),2))
 assert dz>.77
if os.getenv('STRICT'):assert not issues and not clashes

