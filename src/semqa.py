"""Check a reopened, saved subset against elevation and free-space criteria."""
import bpy, sys, math, json
from math import *
from mathutils import Vector
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'));sys.path.insert(0,str(Path.cwd()/'env/geom'))
import numpy as np
from hcplan import *
import filmplan as fp
sc=bpy.context.scene
hc=bpy.data.collections['海川楼']
def name(s):return next(o for o in hc.all_objects if s in o.name)
pav=name('停车场 · 车位')
def ray(ob,co,z):
 mat=ob.matrix_world;inv=mat.inverted()
 ok,p,no,id=ob.ray_cast(inv@Vector((*co,z)),inv.to_3x3()@Vector((0,0,-1)),distance=6.)
 if ok:
  return (mat@p).z,ob.data.materials[ob.data.polygons[id].material_index].name
 return None
tyre={'三厢':(.764,-.012,4.676,1.809),'旅行':(.774,-.017,4.524,1.837),'长轴距':(.776,.009,4.873,1.849)}
many=[];gaps=[];failed=[];trees=[]
for ob in hc.all_objects:
 if ob.type!='MESH':continue
 if 'species'in ob.data:
  x,y,z=ob.location;u,v=local(x,y)
  tree=Point(u,v)
  trees.append((tree,ob.name))
  if hcfoot.distance(tree)<.37:failed.append(['WALL_TREE',ob.name,u,v])
  if v>65 and ray(pav,(x,y),z+1.6):failed.append(['PARK_TREE',ob.name,round(u,2),round(v,2)])
 if '轮胎半径' not in ob:continue
 a,b,ln,w=tyre[ob['原型']]
 pts=[]
 for d in (-1,1):
  for s in (-1,1):
   x,y,z=ob.matrix_world@Vector((d*a,s*ob['轴距']*.5+b,0))
   p=ray(pav,(x,y),z+.642)
   if p is None:failed.append(['NO_FLOOR',ob.name]);continue
   gaps.append(z-p[0])
   if abs(gaps[-1])>.029:failed.append(['CONTACT',ob.name,round(gaps[-1],3),p[1]])
   x,y,z=ob.matrix_world@Vector((d*(w*.5+.041),s*ln*.5,.715))
   pts.append(local(x,y))
 if len(pts)==4:
  body=Polygon(pts[:2]+pts[2:][::-1])
  for other,nm in many:
   if body.intersects(other):failed.append(['CAR_CAR',nm,ob.name,round(body.intersection(other).area,3)])
  if body.intersects(hcfoot):failed.append(['CAR_WALL',ob.name,body.centroid.coords[:]])
  many.append((body,ob.name))
for t,nm in trees:
 for veh,n in many:
  if veh.distance(t)<.365:failed.append(['CAR_TREE',n,nm])
near=min(((p.distance(q),n,m)for i,(p,n)in enumerate(trees)for q,m in trees[:i]),default=None)
print('TREES_AND_CARS',len(trees),len(many),'NEAREST',near,flush=True)
if gaps:print('WHEEL_GAPS',len(gaps),np.round(np.percentile(gaps,[0,5,50,95,100]),4),flush=True)
for name in ['hcarch','arcade']:
 track=fp.registry[name];pts=[track.here(i)[0]for i in range(track.count)]
 speed=np.linalg.norm(np.diff(pts,axis=0),axis=1)*30
 print(name,'speed',round(speed.min(),2),round(speed.max(),2),'m/s')
print('ISSUES',len(failed),failed[:26],flush=True)
if '--strict' in sys.argv:assert not failed

