"""Contacts and clearances in reopened Lingxi basement cutaway."""
import bpy,math,os,sys,json
from pathlib import Path
from mathutils import Vector
import numpy as np
sys.path.insert(0,str(Path.cwd()/'src'))
from filmplan import world,relative
sys.path.insert(0,str(Path.cwd()/'env/geom'))
import underplan as up
def p(x,y,z=0):
 return Vector(world('ling',(x,y,z)))
def r(x):
 return tuple(round(i,4)for i in relative('ling',x))
g=bpy.data.collections['令希广场地下车库 · 局部']
base=[o for o in bpy.context.scene.objects if o.type=='MESH' and o.name.startswith(('地貌 · ','建筑散水','校园广场','机动车路网'))]
obj=[o for o in g.all_objects if o.type=='MESH'and o.name.startswith('中心车库 · ')]
def proj(oo):return [(o,o.matrix_world.inverted())for o in oo]
def hit(ob,a,dir=(0,0,-1),maxd=9):
 best=1e6,'miss',''
 for o,m in ob:
  ok,pt,n,f=o.ray_cast(m@a,m.to_3x3()@Vector(dir),distance=maxd)
  if ok and (o.matrix_world@pt-a).length<best[0]:best=(float((o.matrix_world@pt-a).length),o.name,o.data.materials[o.data.polygons[f].material_index].name)
 return best
from collections import defaultdict
issues=[];stats=defaultdict(list)
def check(key,pos,dist,limit,desired=0):
 stats[key].append(dist[0]-desired)
 if abs(dist[0]-desired)>limit:issues.append((key,r(pos),dist))
frame=proj(base+obj);paving=proj(base+[o for o in obj if '引道' in o.name or '底板' in o.name])
earth=proj(base)
D=up.E-27.4
for o in g.all_objects:
 if '轮胎半径' in o:
  v=np.empty(len(o.data.vertices)*3,'f');o.data.vertices.foreach_get('co',v);v=v.reshape((-1,3))
  for a in [-1,1]:
   for b in [-1,1]:
    w=v[(v[:,0]*a>0)&(v[:,1]*b>0)]
    pos=o.matrix_world@Vector(w[w[:,2].argmin()]);check('tyres',pos,hit(paving,pos+Vector((0,0,.121))),.001,.121)
for sg in [-1,1]:
 for y in np.linspace(up.A-36.45,up.A+25.415,314):
  h=up.height(y)-27.4
  for u in [-4.26,-2.12,-.939,1.137,2.491,4.383]:
   x=sg*up.approach(y)+u
   a=p(x,y,h+.236)
   check('ramp',a,hit(paving,a),.002,.236)
   c=hit(frame,a,(0,0,1),2.228)
   if c[0]<5:issues.append(('height',r(a),c))
for y in np.linspace(up.A-35.9,up.A+20.,60):
 for x in [-3.975,2.319]:
  a=p(x,y,D+.142)
  if y>=up.A+11.321:check('under',a,hit(paving,a),.004,.142)
for o in bpy.data.collections['西部转盘与引路'].all_objects:
 if o.type!='MESH' or o.name.startswith('转盘'):continue
 a=o.location.copy()
 pool=proj([z for z in bpy.data.collections['西部转盘与引路'].all_objects if z.name.startswith('转盘 · 绿带')])
 check('trunk' if 'species'in o.data else 'hedge',a,hit(earth+pool,a+Vector((0,0,.081))),.0024,.081)
for k,v in stats.items():print('GARAGE PROBE',k,len(v),np.round([min(v),np.median(v),max(v)],5))
print('ISSUES',len(issues),issues[:8],flush=True)
assert len(stats['tyres'])>=88
if os.getenv('STRICT'):assert not issues

