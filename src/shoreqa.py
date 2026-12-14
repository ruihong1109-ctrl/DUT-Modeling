"""Independent verification in a saved copy. Uses live F-curves, not the curve generator."""
import bpy, sys, math, numpy as np, json
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
sys.path.insert(0,str(Path.cwd()/'env/geom'))
from shapely.geometry import Point, Polygon, LineString
from valley import waters, lakehard, island
from mathutils.bvhtree import BVHTree
from mathutils import Vector
def channels(ob):
 ad=ob.animation_data
 return [x for l in ad.action.layers for st in l.strips for p in st.channelbags if p.slot==ad.action_slot for x in p.fcurves]
s=bpy.context.scene;fps=s.render.fps
birds=sorted([o for o in s.objects if o.name.startswith(('黑天鹅 · ','野鸭 · '))],key=lambda o:int(o.name.split()[-1]))
def sample(o):
 cols=[f for f in channels(o) if f.data_path=='location' or f.data_path=='rotation_euler' and f.array_index==2]
 cols.sort(key=lambda x:(x.data_path,x.array_index))
 first=round(cols[0].keyframe_points[0].co.x)
 stop=round(cols[0].keyframe_points[-1].co.x)
 p=np.array([[f.evaluate(i)for f in cols]for i in range(first,stop+1)])
 assert np.max(abs(p[:,2]-5.86))<.0001
 assert np.linalg.norm(p[-1,:3]-p[0,:3])<.0002
 assert abs(p[-1,3]-p[0,3]-2*math.pi)<.0001
 v=(p[1:,:2]-p[:-1,:2])*fps
 speed=np.linalg.norm(v,axis=1)
 y=(p[1:,3]+p[:-1,3])*.5
 turn=np.abs(np.diff(p[:,3]))*fps
 heading=np.arccos(np.clip((v[:,0]*np.cos(y)+v[:,1]*np.sin(y))/speed,-1,1))*180/math.pi
 shore=LineString(p[:,:2]).distance(waters.boundary)
 clear=LineString(p[:,:2]).distance(lakehard.union(island))
 print('BIRD',o.name,'frames',len(p),'speed min/max',speed.min(),speed.max(),'dev',heading.max(),'turn rate',turn.max(),'shore',shore,'clearance',clear,'loop dv',np.linalg.norm(v[0]-v[-1]))
 assert heading.max()<3.
 assert max(speed)<.78 and min(speed)>.122
 assert turn.max()<.192
 assert shore>3 and clear>2.5
 assert np.linalg.norm(v[0]-v[-1])<.018
 return p
paths=[sample(o)for o in birds]
assert len(paths)==7
# Convex hulls of the silhouettes above water. Use the separated axis test on
# nearby tracks. Some overlap of the expanding wakes is expected.
from scipy.spatial import ConvexHull
def hull(ob):
 me=ob.data
 v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v)
 v=v.reshape((-1,3))
 v=v[v[:,2]>.024]*np.asarray(ob.scale)
 q=v[:,:2]
 poly=Polygon(q[ConvexHull(q).vertices]).simplify(.0008)
 return np.asarray(poly.exterior.coords)[:-1]
def rotate(path,v):
 a=path[:,3]
 x,y=v.T
 return np.stack((np.outer(np.cos(a),x)-np.outer(np.sin(a),y)+path[:,0,None],np.outer(np.cos(a),y)+np.outer(np.sin(a),x)+path[:,1,None]),axis=2)
shapes=[rotate(t,hull(b)) for b,t in zip(birds,paths)]
minimum=10.;pair=()
for i,sk in enumerate(shapes):
 for j,sk2 in enumerate(shapes[:i]):
  d=np.linalg.norm(paths[i][:,:2]-paths[j][:,:2],axis=1)
  cand=np.where(d<1.45)[0]
  if len(cand)==0:continue
  for t in cand[::2]:
   pd=Polygon(sk[t]).distance(Polygon(sk2[t]))
   if pd<minimum:minimum=pd;pair=(i+1,j+1,int(t))
print('Minimum convex clearance',minimum,'pair',pair)
assert minimum>.005
# Check tree root contact against exact terrain triangles.
names=['地貌 · 临近街区','地貌 · 校园草坡','地貌 · 北部山坡','建筑散水与人行步道','校园广场与石铺地','机动车路网','场地边界','河床']
# Raised planters and paired seasonal avenues are explicitly verified separately.
standard=[o for o in s.objects if '地表高程' in o]
trees=[o for o in standard if '树种' not in o and not any(c.name.startswith('外沿乔木')for c in o.users_collection)]
print('SHORE standard, grade trees',len(standard),len(trees))
terrain=[bpy.data.objects.get(k)for k in names];terrain=[o for o in terrain if o]
if trees and terrain:
 dg=bpy.context.evaluated_depsgraph_get()
 ints=[];miss=[]
 for ob in trees:
  x,y,z=ob.location
  pos=Vector((x,y,360))
  trials=[g.evaluated_get(dg).ray_cast(pos,Vector((0,0,-1)))for g in terrain]
  heights=[hit[1].z for hit in trials if hit[0]]
  if '植床'in ob:
   g=bpy.data.objects[ob['植床']].evaluated_get(dg)
   inv=g.matrix_world.inverted()
   hit=g.ray_cast(inv@pos,Vector((0,0,-1)))
   if hit[0]:heights.append((g.matrix_world@hit[1]).z)
  if not heights:miss.append(ob.name);continue
  ints.append(max(heights)-z)
 print('Terrain contact',len(ints),min(ints),max(ints),'unmatched',miss)
 assert not miss and min(ints)>0.042 and max(ints)<.052
print('SHORE QA PASS')

