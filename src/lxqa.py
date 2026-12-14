"""Reopen the library and check cut levels, planting surfaces and camera path.
No mock scene generator is imported here. Rays test saved geometry in its own frame.
"""
from mathutils import Vector,Matrix
from pathlib import Path
import math,bpy,os,sys,numpy as np
sys.path.insert(0,str(Path.cwd()/'src'))
from filmplan import *
s=bpy.context.scene;anchor('q',-690.7,243.5,27.4,radians(77.1))
def world0(x,y,z):return world('q',(x,y,z))
def rev(p):return relative('q',p)
def hit(ob,p,up=.307,down=.892):
 M=ob.matrix_world.inverted()
 flag,pos,n,i=ob.ray_cast(M@Vector((p[0],p[1],p[2]+up)),M.to_3x3()@Vector((0,0,-1)),distance=up+down)
 if not flag:return -1e8,''
 mat=ob.data.materials[ob.data.polygons[i].material_index]
 return (ob.matrix_world@pos).z-p[2],mat.name
def upper(surfaces,p,above=.713,below=1.):
 return max((*hit(o,p,above,below),o.name)for o in surfaces)
def match(key):return [o for o in s.objects if o.type=='MESH' and o.name.startswith(key)]
def rng(arr):return np.round(np.percentile(arr,[0,50,100]),6)
def pt(st):return tuple(round(z,4) for z in st)
foundation=match(('地貌 · ','建筑散水','校园广场','机动车路网'))
stone=match(('令希广场 · ','令希 · 一级平台','令希 · 二段之间','令希 · 门厅前两跑','令希 · 花台、石栏板'))
slopes=match('令希 · 入口缓坡')
f=bpy.data.collections['东广场']
allground=foundation+stone+slopes
trees=[];bad=[];errs=[];sprouts=0;samples=0
for ob in f.all_objects:
 if ob.type!='MESH':continue
 if ob.get('落根面')or '球冠'in ob.data.name or '球柏' in ob.name or '球灌'in ob.name or '修剪灌木'in ob.name:
  p=ob.location
  a,c,n=upper(allground,p,1.719,1.4)
  errs.append(a)
  if ob.get('落根面'):trees.append(rev(p))
  if abs(a)>.021 or '入口缓坡'not in n:bad.append(('tree or shrub',ob.name,pt(rev(p)),a,c,n))
 if ob.get('母库') and ob.name.startswith(('蒲公英 ·','草叶 ·')):
  pts=np.array([v.co for v in ob.data.vertices])
  tex=np.array([a.value for a in ob.data.attributes['form'].data])
  lib=bpy.data.collections[ob['母库']]
  assert tex.max()<len(lib.objects) and tex.min()>=0
  for u,v,w in pts:
   p=ob.matrix_world@Vector((u,v,w))
   a,c,n=upper(stone,p,.81,.39)
   if abs(a)>.001 or '早春草'not in c:bad.append(('grass',ob.name,pt(rev(p)),a,c,n))
  sprouts+=len(pts)
print('SAVED',len(trees),'mature',len(errs),'root offsets',rng(errs),'spacing',round(min(math.dist(a[:2],b[:2])for i,a in enumerate(trees)for b in trees[:i]),4),'low plants',sprouts,flush=True)
print('CLASSES',[(o.name,len(o.data.vertices))for o in foundation],flush=True)
flatZ=.071;low=-.349;z=flatZ
residual=[]
for first,spans,pitch,gap,names in [(-90.413,[5,5,4],.37,1.937,[-22.661,-5.913,3.231,15.739]),(-30.04-.717-7.579,[8,9],.346,1.697,[-8.116,-.312,7.782])]:
 y=first
 for span in spans:
  for j in range(span):
   z+=.158
   for x in names:
    p=world0(x,y+.126,z)
    a,c,n=upper(allground,p,.173,.431)
    residual.append(a)
    if abs(a)>.0012:bad.append(('paver',x,y,z,a,c,n))
   y+=pitch
  y+=gap
assert abs(z-4.969)<.0001
for j in range(3):
 z=low+(j+1)*.14
 for k in range(-34,35):
  p=world0(k*1.044,-118.281+(j-3)*.483+.222,z)
  a,c,n=upper(allground,p,.179,.376)
  residual.append(a)
  if abs(a)>.001:bad.append(('low stair',k,j,a,c,n))
print('STAIR',len(residual),rng(residual),'metres',flush=True)
ramp=[]
for x in [36.463,37.677,41.017,43.662]:
 for d in [-1,1]:
  for j in range(32):
   k=(j+.437)/32.
   p=world0(x*d,-118.281-9.234*(1.-k),low+k*(flatZ-low))
   a,c,n=upper(allground,p,.61,.411)
   ramp.append(a)
   if a>.0012 or a<-.014:bad.append(('ramp',x*d,j,a,c,n))
print('RAMP',len(ramp),rng(ramp),flush=True)
if 'library'in registry:
 t=registry['library'];path=[t.here(i)[0] for i in range(t.count)]
 speed=np.linalg.norm(np.diff(path,axis=0),axis=1)*30
 heights=[-upper(allground,p,.007,58.)[0] for p in path]
 dots=[rev(p)for p in path]
 tips=[]
 for o in match(('蒲公英 · 近景','蒲公英 · 微距','蒲公英 · 草地')):
  if not o.get('母库'):continue
  lib=bpy.data.collections[o['母库']]
  for v,j in enumerate(o.data.vertices):
   dd=lib.objects[o.data.attributes['form'].data[v].value]
   zz=max(z[2]for z in dd.bound_box)*o.data.attributes['shape'].data[v].vector.z
   pt0=o.matrix_world @ j.co
   k=rev(pt0)
   if abs(k[0])<1.1 and k[1]<-143:tips.append((k[0],k[1],k[2]+zz))
 tips.append((-.0571,-144.69235,-.0217+.024))
 clearance=min(math.dist(a,b) for a in dots for b in tips)
 print('CAMERA',len(path),'m/s',rng(speed),'centreline height m',rng(heights),'nearest flower tip m',round(clearance,3),flush=True)
 if min(heights)<.161 or clearance<.116:bad.append(('camera',heights[:2],clearance))
print('ISSUES',len(bad),bad[:18],flush=True)
if os.getenv('STRICT'):assert not bad
