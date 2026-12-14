"""Saved meshes in the two gardens. Contact is checked within the stone or soil mesh, including any slope."""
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

anchor('r',-701.4794289035198,167.85224987804352,27.4,-0.2251474735072685);anchor('j',-732.7178847158186,269.8587612950264,27.4,1.345648853287628)
sm=match('银杏书韵 · ');mm=match('枫林书境 · ')
mt=[o for o in mm if any(t in o.name for t in ['人行道','转角','路口树岛','三角形','馆北树池','对角拼石','停车区和'])]
st=[o for o in sm if any(t in o.name for t in ['两端石阶','红色人字','挡土','银杏树盘','木座椅']) and not '树荫下'in o.name]
walls=match(('令希 · 密集书库基础','令希广场 · 入口缓坡'))
print('SUPPORTS',[x.name for x in st+mt])
g=bpy.data.collections['令希馆周边'];errors=[];records={};skips=[]
def test(o,kind,which,u,limit=(.005,.005),pattern=None,above=.741):
 loc=relative(which,u)
 dz,c,n=upper((mt if which=='j'else st)+foundation+walls,u,above,.537)
 records.setdefault(kind,[]).append(dz)
 if dz < -limit[0] or dz>limit[1] or (pattern and pattern not in n):
  errors.append((o.name,pt(loc),kind,round(dz,5),c,n))
for o in g.all_objects:
 if o.type!='MESH' or o.hide_render:continue
 if '轮胎半径'in o:
  v=np.empty(3*len(o.data.vertices),'f')
  o.data.vertices.foreach_get('co',v);v=v.reshape((-1,3))
  for k in (-1,1):
   for d in (-1,1):
    w=v[(v[:,0]*k>0)&(v[:,1]*d>0)]
    p=o.matrix_world@Vector(w[w[:,2].argmin()])
    test(o,'wheel','j',p,(.004,.009),'人行道')
 elif o.get('树池')=='木座椅':
  test(o,'spring','r',o.location,(.00013,.00013),'木座椅')
 elif o.get('树池')=='廊道 · 支撑':
  test(o,'ginkgo','r',o.location,(.00015,.00015),'银杏树盘')
 elif o.get('分园')=='西侧行道树':
  test(o,'street','j',o.location,(.019,.061),'人行道')
 elif o.get('分园')=='路口乔木':
  test(o,'corner','j',o.location,(.024,.061),'路口树岛')
 elif o.get('分园')=='北墙树池':
  test(o,'lane','j',o.location,(.00017,.00017),'馆北树池')
 elif o.get('分园')=='枫林书境':
  test(o,'maple','j',o.location,(.00016,.00016),'三角形')
 elif o.get('分园')=='银杏书韵':
  test(o,'grove','r',o.location,(.00016,.00016),'挡土')
 elif 'species' in o.data:skips.append(o.name)
for k,v in records.items():print('CHECK',k,len(v),rng(v))
print('OTHERS',len(skips),skips[:15])
print('ISSUES',len(errors),errors[:22],flush=True)
if os.getenv('STRICT'):
 assert len(records['wheel'])==24 and len(records['spring'])==344 and len(records['ginkgo'])==32
 assert not errors and not skips
