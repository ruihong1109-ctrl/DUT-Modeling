"""Clearances and contact after reopening the sports precinct."""
import bpy,numpy as np,sys,os,math
from mathutils import Vector
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
from filmplan import *
s=bpy.context.scene
f=bpy.data.collections['体育馆广场']
rg=RG.copy()
anchor('test',463,-509.50,.95,.011)
anchor('test2',580.15,-475.65,.95,-math.pi/2+.01)
def hit(ob,p,up=.301,down=.9):
 M=ob.matrix_world.inverted()
 ok,v,n,i=ob.ray_cast(M@Vector((p[0],p[1],p[2]+up)),M.to_3x3()@Vector((0,0,-1)),distance=down+up)
 if not ok:return -1e9,''
 mat=ob.data.materials[ob.data.polygons[i].material_index]
 return (ob.matrix_world@v).z-p[2],mat.name
floor=[ob for ob in s.objects if any(ob.name.startswith(a) for a in ['地貌 · ','建筑散水','校园广场','机动车路网'])and ob.type=='MESH']
floor+= [ob for ob in f.all_objects if '叶片'not in ob.data and 'species'not in ob.data and '轮胎半径'not in ob]
zone=[o for o in bpy.data.collections['刘长春体育馆 · 2003'].all_objects if o.type=='MESH']
field=[o for o in bpy.data.collections['中心体育场'].all_objects if o.type=='MESH']
trees=[];issue=[];err=[];car=[]
for o in f.all_objects:
 if o.type!='MESH':continue
 if 'species'in o.data:
  p=o.location
  a,ma,n=max((*hit(u,p,.928,.47),u.name)for u in floor+zone+field)
  err.append(a);trees.append(tuple(p))
  x,y,z=relative('test',p)
  if abs(a)>.027 or n.startswith(('建筑散水','机动车路网','校园广场')) or not n.startswith(('地貌','训练馆南侧 · 树池')):
   issue.append(('TREE',o.name,round(x,2),round(y,2),round(a,3),ma,n))
 if '轮胎半径' in o:
  v=np.empty(3*len(o.data.vertices),'f')
  o.data.vertices.foreach_get('co',v);v=v.reshape((-1,3))
  for k in (-1,1):
   for d in (-1,1):
    w=v[(v[:,0]*k>0)&(v[:,1]*d>0)]
    p=o.matrix_world@Vector(w[w[:,2].argmin()])
    a,m=max(hit(u,p,.1,.33)for u in floor)
    car.append(a)
    if abs(a)>.016:issue.append(('WHEEL',o.name,a,m))
ob=next(x for x in field if '基层'in x.name)
dist=ob['测量线长度 m'];dr=ob['分道宽 m']
print('TRACK',round(dist,6),dr,flush=True)
assert abs(dist-400)<.003 and dr==1.22
for h in [-1,1]:
 for j in range(8):
  x=(36.50+(j+.5)*dr)*h
  for y in [-39,12.58,38.16]:
   p=world('test',(x,y,.111))
   a,m=hit(ob,p,.093,.13)
   assert m=='EPDM'and abs(a)<.001,(x,y,a,m)
print('GROUND',len(trees),np.round(np.percentile(err,[0,50,100]),5),'MIN_TREE_SPACING',round(min(math.dist(q[:2],p[:2])for j,p in enumerate(trees)for q in trees[:j]),4))
print('WHEELS',len(car),np.round(np.percentile(car,[0,50,100]),6))
print('ISSUES',len(issue),issue[:32],flush=True)
if 'track'in registry:
 t=registry['track'];path=[t.here(i)[0] for i in range(t.count)]
 speed=np.linalg.norm(np.diff(path,axis=0),axis=1)*30
 clearance=[-max(hit(u,p,.061,62)[0]for u in field+floor) for p in path]
 print('PATH',len(path),'SPEED',np.round(np.percentile(speed,[0,50,100]),3),'HEIGHT',np.round(np.percentile(clearance,[0,50,100]),3))
 assert min(clearance)>.42
if os.getenv('STRICT'):assert not issue
