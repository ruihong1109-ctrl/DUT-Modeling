"""Refinement from the last camera pass. Refit plants to the constructed
slopes, not the underlying coarse TIN. Check the park-side ends of the bridge.
"""
from amphi import *
from arbor import pits
from groundscatter import Bed,carpet,blanket
from riparian import keepdry
from archfit import Q as bridgeq
from hedgeball import shrub
from botany import Variants
from mathutils.bvhtree import BVHTree
import littoral
bank=WATER+'/凌水湖 · 2024/坡顶与坡脚'
def taper():
 b=Mesh()
 # A narrow mowing edge anchored into the tread blocks covers the shoulder
 # between a sloping lawn and the little paired steps at each end.
 for side in (-1,1):
  k=side*(edge+.044)
  for j in range(16):
   start=len(b.v)
   b.block(k,(j+.5)*7.646/16-.049,-.477,.153,7.646/16-.004,.754,'坐阶 · 米石'+str((5*j+3)%7))
   for i in range(start,len(b.v)):
    x,y,z=b.v[i];h=.117+.191*y+.109*cos(.71*y+.19)
    b.v[i]=(*bend(x,y),z+h-.207)
 A.put(b,'石阶 · 贴草侧石',bank)
 rec.take('沿弧形踏步两侧铺细条压边，封住草皮下的土面',6)
def rooting(b):
 vmesh=BVHTree.FromPolygons(b.v,b.f)
 cl=carpet(bank+'/草甸',0,4);r=Random(47543)
 def hit(x,y):
  p,n,i,d=vmesh.ray_cast(Vector((x,y,13.)),Vector((0,0,-1)),30.)
  if p is None or n.z<.534 or p.z<6.15:return None
  return p.z,n
 # The bush that appears at the western edge is kept below the line of sight.
 n0=0
 for i,(x,y,z,k,h,w,detail,name) in enumerate(pits):
  a,d=A.inv(x,y)
  if abs(a)>39.6 or d<.0 or d>19.:continue
  change=hit(x,y)
  if not change:continue
  target,normal=change
  if target<z+.055:continue
  ob=bpy.data.objects[name]
  if k=='crepe':
   q=offset(west_run,45.313,-3.798);pair=hit(*q)
   if pair:x,y=q;target,normal=pair
  ob.location=(x,y,target-.047);ob['地表高程']=target;ob['植床']='阅读台 · 两侧草坡'
  pits[i]=(x,y,target-.047,k,h,w,detail,name);n0+=1
 print('TERRACE ROOTS',n0,flush=True)
 for side in (-1.,1.):
  for j in range(203):
   u=side*(edge+.397+(r.random()**1.525)*4.749)
   v=r.uniform(.56,7.61)
   x,y=A.xy(*bend(u,v))
   if lakerun.distance(Point(x,y))<2.399:continue
   info=hit(x,y)
   if info is None:continue
   z,n=info;az=r.uniform(-pi,pi);sc=r.uniform(.216,.422)
   o=cl.put((x,y,z-.015),az,(sc,sc*.955,r.uniform(.365,.587)))
   soil.hillslope(o,n,az,1.)
 print('TERRACE TURF',cl.nr,flush=True)
def foothill():
 q=bridgeq
 rec.chapter('修远路下的花木','BENEATH XIUYUAN',q.xyz(6.885,-10.866,-1.314),90.35,21,-48,41,7,.366)
 r=Random(344271)
 # Clearance discs include a small margin beyond nearby rails and abutments.
 west=q.pg(Polygon([(-33.8,-11.91),(-9.26,-11.41),(-9.32,-19.61),(-20.81,-21.73),(-36.47,-19.082)]))
 east=q.pg(Polygon([(23.177,-11.183),(34.928,-9.353),(45.74,-8.869),(71.57,-1.32),(72.99,-17.74),(30.9,-19.687)]))
 cut=unary_union([waters.buffer(.383),lakerun.buffer(2.799),wall0.buffer(2.351),archdeck.buffer(1.068),xiuyuan.buffer(8.419),roadpg.intersection(q.pg(box(-49.,-44.,87.,12.))).buffer(1.023),
  LineString([(-177.944,181.8),(-171.02,185.16),(-163.53,189.85),(-157.32,191.45)]).buffer(.83),white.buffer(.78)])
 strip=west.union(east).difference(cut)
 bed=Bed(strip,bank,cut,3771,.331)
 for x,y,k,h,w in [(-31.268,-14.781,'lilac',3.521,3.077),(-18.86,-14.281,'maple',5.24,4.21),(-14.572,-17.615,'crepe',3.925,3.663),(-24.39,-18.62,'cherry',4.472,5.145),(-33.933,-19.114,'pine',7.19,6.21),
  (35.269,-10.541,'lilac',3.142,3.249),(44.353,-12.151,'maple',6.145,4.313),(49.624,-9.226,'lilac',4.068,3.957),(57.734,-6.503,'cherry',5.728,5.931),(63.366,-7.285,'pine',5.913,5.361),(65.427,-10.427,'willow',6.347,5.766)]:
  bed.tree(*q.xy(x,y),k,h,w,lod=1,group='沿桥坡面',water=.691,gradient=.577,rotations=2)
 rec.take('注意弧拱轨迹，将树冠移开翼墙，给红桥留足净空',6)
 # Small grouped infill, not a hedge along the whole slope.
 centers=[]
 for u,v,r0,n in [(-28.81,-14.52,2.83,18),(-20.654,-13.813,2.12,14),(-11.074,-16.,3.536,21),(30.,-12.,4.116,32),(43.317,-12.5,2.947,21),(45.838,-10.086,2.878,28),(60.364,-7.276,3.61,19),(69.71,-5.117,4.3,29)]:
  for j in range(n):
   d=r0*sqrt(r.random());theta=r.uniform(0.,tau)
   x,y=q.xy(u+d*cos(theta),v+d*sin(theta)*.723)
   if not strip.contains(Point(x,y)):continue
   z,no=soil.hit(x,y)
   if z<6.087 or no[2]<.472 or z>10.242:continue
   rad=r.uniform(.428,.846)
   if any((x-a)**2+(y-b)**2<(.482*(w+rad))**2 for a,b,w in centers):continue
   centers.append((x,y,rad))
   a=r.uniform(-pi,pi)
   ob=shrub(bank+'/夹岸木本', (x,y,z-.131),(rad*2,rad*1.647,rad*r.uniform(1.57,2.216)),r.choice(['暖','青','青','暖','青']),r.randrange(2),0,a)
   soil.hillslope(ob,no,a,.382)
 rec.take('以成丛小叶常绿灌木遮住坡顶与桥台之间的接缝',6)
 grass=blanket(strip,bank+'/桥旁细草',37137,1.074,.783,0,.678)
 rec.take('沿两岸折坡铺上成片的草叶，避过踏石并随地形倾斜',6)
 # Tufts above each waterline break the straight concrete cut face.
 sedge=Variants('坡脚 · 莎草',bank+'/坡脚',4,littoral.fronds,22462)
 for ln in (donorpond.exterior,lotus.exterior):
  for u in np.arange(0.,ln.length,.528):
   if r.random()<.36:continue
   x,y=offset(ln,u,r.uniform(.564,.852));p=Point(x,y)
   if waters.distance(p)<.404 or archdeck.distance(p)<.814 or west_run.distance(p)<2.374 or stairs.distance(p)<.516 or wall0.distance(p)<3.656 or white.distance(p)<1.316:continue
   z,n=soil.hit(x,y);yaw=r.random()*tau
   if z<6.11 or n[2]<.638 or z>7.953:continue
   o=sedge.put((x,y,z-.078),yaw,r.uniform(.443,.824))
   soil.hillslope(o,n,yaw,.393)
 rec.take('从岸石缝间冒出低矮的莎草，留出湖面和莲叶',6,True,True)
 print('BRIDGE PLANTING',strip.area,bed.count,len(centers),grass.nr,sedge.nr,flush=True)
