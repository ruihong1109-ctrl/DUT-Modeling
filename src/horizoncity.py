"""Lightweight skyline and woods past the campus survey. The city beyond
campus is a removable, artistic backdrop. Footings use the actual terrain.
"""
from kernel import *
from mathutils.bvhtree import BVHTree
from mathutils import Vector
import site_data as sd,urban,woodline
from groundscatter import Spacing
from craft import place
from random import Random
from math import *
import math
source='https://news.sina.cn/gn/2021-04-17/detail-ikmyaawc0176227.d.html'
city=sd.CITY+'/群山与城市 · 远景推定'
def outside():
 vertices,faces=sd.farterrain
 return BVHTree.FromPolygons(vertices.tolist(),faces.tolist(),all_triangles=True)
def contact(x,y):
 c,n,i,d=far.ray_cast((x,y,920.),(0.,0.,-1.),2400.)
 if i is None:return (None,0)
 return float(c.z),n.z
def facade(b,r,w,N,h,col,cap,usize):
 # Width is approximately 13 px from the camera. Real silhouette with
 # floor-specific reflective panes to retain the exposure pattern at dusk.
 nc=max(1,round((w-1.836)/usize));p=(w-1.836)/nc
 for j in range(nc):
  x=(j-.5*(nc-1))*p
  width=p*(.68 if j%4 in (1,2) else .49)
  for k in range(N):
   z=(k+.173)*h
   glass='skyPane'+str(r.choice([1,2,3,4,6,10,12,13,14,15,16]))
   urban.gridded(b,x,z,width,h*.606,glass,-.101)
  if j%3==2:
   b.block(x-p/2,-.14,.0,.35,.406,N*h,cap)
 for lv in [2,N-3,N-1]:
  b.block(0,-.073,lv*h-.169,w+.183,.277,.191,cap)
def tower(b,q,r,N,w,d,reverse):
 pts=[contact(*q.xy(i*w*.508,j*d*.511))[0]for i in [-1,1]for j in [-1,1]]
 low=min(pts)-q.z-1.6
 st=len(b.v)
 col='courtWall'+str(r.choice([0,1,2,3,5,7,8,9,10,11]))
 cap=r.choice(('silk','grey','cream','pewter'))
 h=r.uniform(3.024,3.196);H=N*h
 b.block(0,0,low,w,d,-low+H,col,top='zinc')
 b.block(.0,.0,H-.094,w+.254,d+.249,.849,cap,top='tar')
 b.block(-.2,.17,H+.748,w*.393,d*.59,r.uniform(2.676,4.918),col,top='slate')
 for sy in [-1,1]:
  for t,x,y,a in [(w,.0,-sy*d/2,0. if sy>0 else pi),(d,w/2*sy,0.,sy*pi*.5)]:
   ix=len(b.v);facade(b,r,t,N,h,col,cap,3.691 if t==w else 4.624)
   place(b,ix,x,y,.0,a)
  for xx in (w*.256,-w*.256):
   if reverse and sy<0:continue
   x=xx;y=sy*(d*.5+.678)
   b.block(x,y,low,w*.171,1.787,H-low+.449,cap,top='slate')
   for k in range(N):
    ix=len(b.v)
    urban.gridded(b,0.,k*h+.523,w*.131,1.983,'skyPane'+str(r.choice([2,4,7,9,14])),-.927)
    place(b,ix,x,y,.0,pi if sy>0 else 0.)
  if not reverse:b.block(-w*.341,sy*d*.316,H+.701,4.271,3.538,1.64,'pewter',top='zinc')
 place(b,st,q.x,q.y,q.z,q.a)
def streets():
 global far
 far=outside();r=Random(9934861)
 urban.walls()
 rec.chapter('山脚的城市轮廓','DISTANT STREETS',(20.,1467.,77.),1633.,23.,-98.,33.,7,.21)
 gr=Spacing(65.)
 # silhouettes grouped at valley floors on the far side of North Hill
 rows=[(-438,1311,-.047,5,18,65.),(-326,1423,.016,5,25,61.),(-296,1566,.042,5,20,60.),
 (-539,1574,-.158,4,16,56.),(24,1296,.015,6,22,55.),(119,1446,.096,5,24,54.),
 (-169,1754,.042,6,29,53.),(62,1909,.17,5,26,53.),(152,1650,.194,4,20,49.),
 (-412,1877,-.158,5,24,56.),(-635,1763,.003,6,18,66.),(-1061,1691,-.174,3,23,50.),
 (-1038,1507,-.2,4,26,63.),(-1074,1312,-.012,3,21,57.),(-675,1354,-.013,4,17,56.),
 (421,1411,-.49,3,22,52.),(603,1511,-.12,4,21,55.),(-322,2026,.161,6,20,68.),
 (-1554,-542,.077,4,27,60.),(-1683,-353,.069,4,19,62.),(-1732,-272,.081,3,16,64.),
 (-1770,-719,.039,6,25,66.),(-1698,-811,.099,4,31,67.),(-1803,-968,.15,6,22,68.),
 (1423,-616,-.141,7,17,65.),(1459,-778,-.116,7,23,67.),(1478,-963,-.014,6,27,67.)]
 N=0
 for a0 in range(0,len(rows),3):
  b=Mesh();n=0
  if a0==18:rec.chapter('山谷对岸的街区','THE OUTER VALLEY',(-1544.,-531.,67.),751.,26.,34.,34.,6,.226)
  if a0==24:rec.chapter('东面远景','EASTERN SKYLINE',(1623.,-769.,41.),634.,24.,-113.,36.,6,.14)
  for xx,yy,a,amt,lev,gap in rows[a0:a0+3]:
   for i in range(amt):
    x,y=move2(xx,yy,a,i*gap,r.uniform(-5.2,5.2))
    if gr.conflict(x,y,22.811)or sd.surface_box.buffer(44.).intersects(Point(x,y)):continue
    z,nz=contact(x,y)
    if z is None or z<-6.4 or z>(85.741 if y>1240 else 58.668)or nz<.939:continue
    q=Frame(x,y,z,a+r.uniform(-.031,.042));w=r.uniform(24.585,38.11);d=r.uniform(16.743,19.421)
    levels=[contact(*q.xy(sg*w*.515,v*d*.556))[0]for sg in [-1,1]for v in [-1,1]]
    if max(levels)-min(levels)>7.654:continue
    gr.record(x,y,.55*w)
    tower(b,q,r,lev+r.choice([0,0,0,1,-1,2,-2]),w,d,r.random()<.654)
    N+=1;n+=1
  if not n:continue
  b.emit('远处城市轮廓 · '+str(a0//3+1),city,info={'航拍参考':source,'位置':'校外 · 视距超过一公里','说明':'山脚住宅是根据航拍天际线推定的远景衬托，不计入校园建筑。'})
  rec.take('在远处山谷底部补住宅轮廓，按照地形检查底座与坡面的相接',6)
 print('VALLEY TOWERS',N,flush=True)
 lib=woodline.parentlib();plants=[]
 for i in range(23221):
  x=r.uniform(-1836.,1490.);y=r.uniform(1198.,2048.)
  if y<1226. or gr.conflict(x,y,3.774):continue
  z,nz=contact(x,y)
  if z is None or z<12 or nz<.709 or (z<42. and i%4):continue
  sc=r.uniform(.751,1.577);w=sc*r.uniform(.915,1.139)
  plants.append(((x,y,z-.142),r.randrange(21),r.random()*tau,(w,w*r.uniform(.932,1.039),sc)))
  gr.record(x,y,3.174*sc)
 rec.chapter('北山以北的林线','THE FAR RIDGE',(49.,1472.,65.),2642.,24.,-79.,51.,7,.233)
 ob=lib.stand('山外林线 · 衬景',city,plants)
 ob['说明']='按高程三角网接地，非普查树位。'
 rec.take('让远景林线从实测高程的坡面延伸到远处楼群之间',7)
 print('VALLEY TREES',len(plants),flush=True)
 far=None

