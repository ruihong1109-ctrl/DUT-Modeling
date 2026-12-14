"""Outside of the two wings. Register the shoulders of the court and
the bend of Shuyang Road separately. Do not add vehicles to the ceremonial court.
"""
from hardscape import *
import lanes,streetcars,soil,arbor,hedgeball,site_data as sd
from groundscatter import Spacing
from shapely.ops import substring
from shapely import contains_xy
from shapely.geometry.polygon import orient
from shapely.prepared import prep
from shapely import segmentize
from collections import Counter
from paving import tessellate
from maincourt import mq
from math import *
from random import Random
from valley import section,offset
import math
current='https://news.dlut.edu.cn/info/1011/133585.htm'
sides='https://news.sina.cn/gn/2021-04-17/detail-ikmyaawc0176227.d.html'
title=AXIS+'/两翼街园'
r=Random(291453)
tag=Counter()
stats=[]
def take(b,note,act,st='庭院',local=False):
 if not b.f:return
 meta={'航拍参考':sides,'广场实景':current,'说明':'按建筑轮廓、主路转角和树冠分布近似复原。车位、树位、铺装和树种非逐项实测。'}
 ob=mq.put(b,note,title+'/'+st,info=meta) if local else b.emit(note,title+'/'+st,info=meta)
 rec.take(act,5)
 return ob
def chap(label,en,x,y,w=93.,a=-64.):
 rec.chapter(label,en,mq.xyz(x,y,5.9),w,37.,a,41,6,.188)
def islands():
 # From the central lawns to the forecourt of Houmin and the curved west path.
 # Clipping by the final right of way keeps a clear diagonal walking route.
 fixed=[box(-90.285,-61.,-52.,-36.),box(52.,-58.55,86.91,-35.),box(-54.71,-126.41,54.71,40.21)]
 pads=[box(-123.,-118.667,-55.376,-65.112),box(-108.796,-61.719,-95.741,-23.839),
       box(-111.86,-7.394,-94.397,30.071),box(-88.72,-35.207,-81.697,-24.207),
       box(55.469,-119.055,88.493,-61.833),box(78.21,-35.129,87.01,-24.891),
       box(91.172,-26.326,101.912,-9.034),box(93.332,-5.113,101.204,27.414)]
 corridor=LineString([(54.219,-95.1),(61.97,-92.45),(71.41,-85.774),(90.422,-76.826)]).buffer(1.621,quad_segs=3)
 west=LineString([(-72.76,-63.106),(-77.061,-74.11),(-76.863,-82.065),(-65.727,-112.953)]).buffer(1.357)
 no=unary_union([sd.bunion.buffer(3.571),sd.roadpg.buffer(3.564),sd.walkpg.buffer(.369),mq.pg(unary_union([*fixed,corridor,west])),mq.pg(box(68.45,-102.91,72.854,-94.881))])
 return [pg for p in pads for pg in parts((mq.pg(p)-no).buffer(-1.673,quad_segs=3).buffer(1.673,quad_segs=4))if pg.area>26.114]
def finish_slopes(b,g,m,z):
 # Short triangles contact the campus terrain exactly at the corners.
 st=len(b.v);x1,y1,x2,y2=g.bounds
 for x in np.arange(x1,x2,3.72):
  for y in np.arange(y1,y2,3.72):
   for sub in parts(g.intersection(box(x,y,x+3.72,y+3.72))):
    if sub.area<.0011:continue
    vv,ff=tri(sub)
    for poly in ff:b.poly([(*vv[j],z) for j in poly],m)
 lanes.follow(b,st)
def lawn(gardens):
 chap('主楼两翼 · 树池和园路','THE SIDE GARDENS',-79.,-77.,124.,-54.)
 b=Mesh()
 for j,pg in enumerate(gardens):
  finish_slopes(b,pg,'park',.123)
  shell=segmentize(pg,.944)
  for ring in (shell.exterior,*shell.interiors):
   path=LineString(ring)
   lanes.edge(b,path,0.,path.length,0.,.204,.192,.889)
   tag['路缘石']+=round(path.length/.889)
 take(b,'绿岛与石砌收边','在西侧弯道和东侧庭院留出树池，沿既有步道切开绿岛')
 b=Mesh()
 walk=LineString([(54.254,-95.07),(61.97,-92.45),(71.41,-85.774),(90.422,-76.826)]).buffer(1.59,cap_style=2,join_style=1)
 west=LineString([(-72.76,-63.106),(-77.061,-74.11),(-76.863,-82.065),(-65.727,-112.953)]).buffer(1.267,cap_style=2)
 shelf=unary_union([box(54.469,-61.43,87.821,-55.34),box(-90.088,-64.86,-54.421,-58.469),walk,west,box(68.361,-102.94,72.946,-94.841)])
 def c(i,j,x,y):
  return ('grainwarm'if j%9==0 else 'grainlight')
 tessellate(b,shelf,.087,.655,.412,c,detail=1,stagger=.5,grout='jointgrey',pitch=.009,seed=3886)
 place(b,0,mq.x,mq.y,0.,mq.a)
 lanes.follow(b,0)
 take(b,'弯道树荫下的浅色铺砖','以灰白石板错缝铺出绿地下的捷径，再把两条小路接到楼前的石台阶')
def layby(gardens):
 chap('六角楼南侧 · 支路','THE EASTERN LANE',95.,-76.,96.,-129.)
 gr=title+'/支路'
 b=Mesh();pits=[]
 # Both parking courts have a continuous link to a campus street.
 # Keep the path through the west grove separate from the access lane.
 links=[[(101.142,-113.1),(101.148,-125.655)], [(-93.142,-50.21),(-94.266,-60.41),(-108.291,-65.471),(-123.407,-67.32)]]
 for path in links:
  link=LineString([mq.xy(*p) for p in path]).buffer(2.37,quad_segs=3,cap_style=2)
  link=link.difference(unary_union([sd.roadpg,*gardens]))
  for sub in parts(link):
   finish_slopes(b,sub,'asphalt',.038)
 # Two narrow parking courts outside the east and west wings.
 centers=[(98.274,-92.64,13.624,53.691,'east'),(-96.421,-33.1,10.082,44.117,'west')]
 for cx,cy,w,d,where in centers:
  p=mq.pg(box(cx-w/2,cy-d/2,cx+w/2,cy+d/2).buffer(-1.126).buffer(1.126,quad_segs=3))
  p=p-unary_union([sd.bunion.buffer(1.14),*gardens])
  finish_slopes(b,p,'asphalt',.043)
  for pg in parts(p):
   for ring in (pg.exterior,*pg.interiors):
    path=LineString(ring)
    lanes.edge(b,path,.016,path.length-.02,0.,.086,.051,.994)
  ql=LineString([mq.xy(cx+.816*int(where=='east'),cy-d*.5+.233),mq.xy(cx+.816*int(where=='east'),cy+d*.5-.267)])
  if where=='east':
   lanes.stripe(b,ql,1.,ql.length-1.,.0,.088,'白',dash=1.629,gap=2.13,top=.059)
  n=int((d-3.846)/2.733)
  for i in range(n+1):
   pos=(i-n*.5)*2.733
   ln=LineString([mq.xy(cx-w*.5+.328,cy+pos),mq.xy(cx-w*.5+5.318,cy+pos)])
   if p.contains(ln):lanes.stripe(b,ln,.0,ln.length,.0,.087,'白',top=.063)
   if i==n:continue
   x0=cx-w*.5+2.778;y0=cy+pos+1.3665
   car=mq.pg(box(x0-2.491,y0-1.122,x0+2.491,y0+1.122))
   if not p.contains(car) or sd.bunion.distance(car)<2.116:continue
   for off in (-.668,.668):
    st=len(b.v)
    b.block(*mq.xy(x0-1.437,y0+off),.043,.181,.67,.112,'路漆 · 灰铁',mq.a,'路漆 · 黄')
    lanes.follow(b,st)
   if r.random()>.393:pits.append((x0,y0))
  tag['车格']+=n
 # The path from the classroom door to the lay-by lies outside the building footprints.
 for path,w in [([(101.371,-70.3),(105.214,-64.836),(109.889,-60.2)],2.743),([(104.755,-77.357),(111.21,-77.377)],5.489), ([(89.494,-69.23),(91.465,-69.232)],1.23)]:
  gp=LineString([mq.xy(*p)for p in path]).buffer(w*.5,cap_style=2)
  for part in parts(gp-sd.bunion):
   finish_slopes(b,part,'pavers',.076)
 take(b,'支路 · 白线和限位器','在两翼外侧分出小型停车带，保持主楼门前开敞','支路')
 for x0,y0 in pits:
  x,y=mq.xy(x0+r.uniform(-.112,.176),y0+r.uniform(-.129,.127))
  z,nn=soil.hit(x,y);a=mq.a+pi*.5*r.choice([-1,1])+r.uniform(-.024,.024)
  q=Frame(x,y,z+.045,a)
  paint=r.choice(['pearlpaint']*4+['blackpaint']*3+['greypaint','bluepaint','tealpaint','wintergrey'])
  streetcars.setcar(q,r.choice([0,0,1,1,2]),gr,paint,1,normal=nn);tag['车']+=1
 rec.take('按坡面法线调整轮胎接地，错开相邻车辆的朝向和漆色',6)
def roadsides():
 chap('西弯道与主楼北面','THE BEND IN THE ROAD',-9.,15.,289.,-65.)
 b=Mesh();paths=[]
 # Preserve the centre section of Shuyang Road already marked in terraces.
 segments=[('33126279',(-153.,-109.,-87.,29.)),('1108279698',(-102.,27.,11.,70.)),('1108279698',(33.,27.,145.,70.)),('31159412',(62.,-145.,111.,-121.))]
 for key,extent in segments:
  ln,w,nm=sd.roads[key];reach=ln.intersection(mq.pg(box(*extent)))
  for l in lines(reach):
   if l.length<16.:continue
   if any(code==key and s<ln.project(l.centroid)<t for code,s,t,side in lanes.lined):continue
   w2=w*.5
   lanes.marked(b,l,[(1.165,l.length-1.181)],w,k=key)
   for shift in [-.237,.237]if w>=14. else [.0]:lanes.stripe(b,l,.661,l.length-.844,shift,.129,'黄')
   if key=='31159412':
    for side in [-1,1]:lanes.stripe(b,l,.887,l.length-.739,side*3.642,.114,'白',2.97,4.642)
   if key=='1108279698':lanes.crossing(b,section(l,l.length-5.367 if extent[0]<0 else 5.356),w,3.229,13)
   for i,t in enumerate(np.arange(7.113,l.length-2.,27.416)):
    x,y,a=section(l,t)
    sg=1 if i%2 else -1
    x,y=move2(x,y,a,0.,sg*(w2+1.124))
    if any(hypot(u-x,v-y)<11.332 for u,v,*_ in streetlighting):continue
    if sd.bunion.distance(Point(x,y))<2.197:continue
    lanes.pole(b,x,y,soil.floor(x,y),a+pi*int(sg<0),7.331,detail=0)
   paths.append((l,w))
 take(b,'道路 · 弯道排水、灯杆和人行横道','在弯道逐段铺路缘石，按地面起伏贴合双向分界线和过街条纹','街道')
 return paths
def foliage(gardens,paths):
 g=title+'/街树'
 check=Spacing()
 for x,y,z,k,h,w,det,name in arbor.pits:check.record(x,y,max(1.,w*.282))
 for (car,_,__)in streetcars.lots:check.record(car.x,car.y,2.183)
 for x,y,z,*_ in streetlighting:check.record(x,y,1.243)
 aligned=unary_union(gardens)
 edges=prep(aligned.buffer(-.716))
 # Spread above curbs, yet keep stems away from the walls and slope edges.
 deny=prep(unary_union([sd.bunion.buffer(3.653,quad_segs=2),sd.roadpg.buffer(.632),sd.walkpg.buffer(.156),sd.waters.buffer(.27),sd.athletes.buffer(1.73),mq.pg(box(-54.341,-125.,54.341,40.452))]))
 def tree(x,y,k,h,w,lod=0,free=False):
  if check.conflict(x,y,.268*w)or deny.contains(Point(x,y)):return
  if not free and not edges.contains(Point(x,y)):return
  if free:
   u,v=mq.inv(x,y)
   if (91.1<u<105.4 and -127.<v<-65.5) or (-104.<u<-89. and -61.4<v<-8.6):return
  if sd.bunion.distance(Point(x,y))<w*.434:return
  z,nn=soil.hit(x,y)
  if nn[2]<.88:return
  if edges.contains(Point(x,y)):z+=.123
  check.record(x,y,w*.268)
  arbor.grow(x,y,z-.022,k,h,w,r.randrange(793667),g,r.random()*tau,lod,r.randrange(3))
  tag[k]+=1;stats.append((x,y,z,k,h,w))
 for side in [-1,1]:
  chap(('西'if side<0 else '东')+'侧楼外 · 林下','BENEATH THE TREES',side*73.,-83.,117.,-88.-side*45.)
  for j in range(2):
   for i in range(92):
    u=side*r.uniform(55.,112.);v=r.uniform(-121.,-61.)
    k=r.choice((['plane','broad','plane','pine','plane','ginkgo'] if not j else ['pine','maple','cherry','cedar','maple','ginkgo']))
    h=r.uniform(10.38,17.114) if not j else r.uniform(4.683,8.145)
    w=h*r.uniform(.663,.826)if k!='pine' else h*.578
    tree(*mq.xy(u,v),k,h,w,int(not j and i%2==0))
   rec.take('保留林间捷径，先排成龄悬铃木的高树冠' if not j else '补入低一层的松树和小乔木，错开两排主干',6)
  for i in range(184):
   x,y=mq.xy(side*r.uniform(55.43,110.93),r.uniform(-119.,-6.))
   if check.conflict(x,y,.634)or not edges.contains(Point(x,y)):continue
   check.record(x,y,.634);z=soil.floor(x,y)+.124
   w=r.uniform(1.272,2.728)
   hedgeball.shrub(g,(x,y,z),(w,w*.916,r.uniform(.713,1.919)),'青' if i%3 else '暖',i%3,0,r.random()*tau)
   tag['灌丛']+=1
  rec.take('在树冠边缘补入常绿灌木，检查枝叶和小径的距离',5)
 chap('北院和弯道 · 林荫','THE NORTHERN COURT',-6.,44.,282.,-106.)
 for path,width in paths:
  for sg in [-1,1]:
   for dist in np.arange(3.71,path.length-1.,7.99):
    x,y=offset(path,dist,sg*(width*.5+3.343))
    tree(x,y,'plane',r.uniform(12.,17.236),r.uniform(8.53,12.144),0,True)
 rec.take('沿主路外沿布置成排行道树，把树根固定在坡面上',6)
 for side in [-1,1]:
  for i in range(470):
   u=side*r.uniform(.0,124.)
   v=r.uniform(33.,88.) if i%3 else r.uniform(-46.,32.)
   if v<33. and (abs(u)<80. or (u>0 and u<92. and -26.<v<-5.)or (u<0 and u>-103. and -55.<v<-4.)):continue
   if u>0 and v<-28.:continue
   x,y=mq.xy(u,v)
   if sd.plazapg.contains(Point(x,y)):continue
   tree(x,y,r.choice(['plane','broad','broad','ginkgo','pine']),r.uniform(9.436,15.939),r.uniform(7.124,11.391),0,True)
  rec.take('以老教学馆和主楼之间的阔叶冠层收拢北院，留出校道和入口',6)
def finish():
 lanes.coat()
 gardens=islands()
 lawn(gardens);layby(gardens)
 paths=roadsides();foliage(gardens,paths)
 for pg in gardens:constrain(pg)
 rec.take('回看主楼两翼，检查转弯处、建筑入口和树木的相互位置',7,True,True)
 print('WING GARDENS',len(gardens),dict(tag),flush=True)

