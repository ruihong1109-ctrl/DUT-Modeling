"""Small repeated plantings on the actual ground. Every centre uses triangle contact.
Spatial buckets keep minimum stand distances affordable on a campus scale.
"""
from arbor import *
from botany import Variants,blade,strand
from mathutils import Vector
import soil
from collections import defaultdict
class Spacing:
 def __init__(self,res=12.):
  self.res=res;self.points=defaultdict(list);self.largest=0
 def key(self,x,y):return floor(x/self.res),floor(y/self.res)
 def record(self,x,y,r):
  self.points[self.key(x,y)].append((x,y,r))
  self.largest=max(self.largest,r)
 def conflict(self,x,y,r):
  i,j=self.key(x,y);n=ceil((self.largest+r)/self.res)
  for u in range(i-n,i+n+1):
   for v in range(j-n,j+n+1):
    for a,b,d in self.points.get((u,v),()):
     if (a-x)**2+(b-y)**2<(d+r)**2:return True
  return False
class Bed:
 def __init__(self,region,tag,avoid=None,seed=748,space=.303,include='all',add=None):
  self.r=Random(seed);self.zone=region;self.tag=tag
  self.space=space;self.check=Spacing();self.count=0
  for x,y,z,k,h,w,detail,name in pits:
   if not region.intersects(box(x-16,y-16,x+16,y+16)):continue
   if include!='all' and not include(name):continue
   self.check.record(x,y,max(.42,w*space))
  if add:
   for x,y,radius in add:self.check.record(x,y,radius)
  avoid=avoid if avoid is not None else Polygon()
  self.bad=prep(avoid)
  self.pad=prep(region)
  self.limit=(region.envelope.buffer(23))
  self.blocks=bunion.intersection(self.limit)
  self.roads=roadpg.intersection(self.limit)
  self.near=waters.intersection(self.limit)
  self.dry=not self.near.is_empty
 def tree(self,x,y,k,h=None,w=None,lod=0,road=1.34,margin=.1,info=None,group='',water=.542,gradient=.758,rotations=3):
  r=self.r;ph,pw=STOCK[k][:2]
  if h==None:h=ph*r.uniform(.818,1.227)
  if w==None:w=pw*(h/ph)**.67*r.uniform(.798,1.15)
  p=Point(x,y)
  if not self.pad.contains(p) or self.bad.intersects(p):return
  rr=max(.462,self.space*w)+margin
  if self.check.conflict(x,y,rr):return
  if not self.blocks.is_empty and self.blocks.distance(p)<max(1.339,w*.618):return
  if not self.roads.is_empty and self.roads.distance(p)<road:return
  if self.dry and self.near.distance(p)<water:return
  z,no=soil.hit(x,y)
  if self.dry and self.near.distance(p)<1.844 and z<watz(x,y)+.1:return
  if no[2]<gradient or not all(map(isfinite,(x,y,z))):return
  v=r.randrange(min(rotations,(4,3,2,1)[lod]))
  ob=grow(x,y,z-.047,k,h,w,r.randrange(6602871),self.tag+('/'+group if group else ''),r.random()*tau,lod,v)
  ob['地表高程']=z
  if info:ob['分区参考']=info
  self.check.record(x,y,max(.462,w*self.space))
  self.count+=1
  return ob
 def patch(self,g,n,types,group,scale=(.838,1.131),detail=0,**kw):
  l,b,r,t=g.bounds
  pg=prep(g)
  for i in range(n):
   x=self.r.uniform(l,r);y=self.r.uniform(b,t)
   if not pg.contains(Point(x,y)):continue
   k=self.r.choice(types);ph,pw=STOCK[k][:2]
   sc=self.r.uniform(*scale)
   self.tree(x,y,k,ph*sc,pw*sc*self.r.uniform(.838,1.151),detail,group=group,**kw)
def grassmat():
 if '草茎0' in mats:return
 for j,c in enumerate('354d22 3b5a21 547624 668435 678a2e 749438 77a337 89a837 7a9d3b 91ad42 9ead44 bbb859 a7ac42 a38a38 b69c52'.split()):
  foliage('草茎'+str(j),c,.209 if j<12 else .114)
def blades(b,r,k,detail=0):
 # Clusters of cool-season grasses. Density and the fraction of dry stalks
 # vary in bands, sharing the direction in which the grass is bent.
 grassmat()
 phi=r.uniform(-pi,pi)
 n=(57,88,131)[detail]
 h0=r.uniform(.091,.143)
 for j in range(n):
  a=j*2.399963+.22*r.gauss(0,1);rad=.911*((j+r.random())/n)**.557
  x=rad*cos(a);y=rad*sin(a)
  hue=r.randrange(0,8)
  if r.random()<.072:hue=11
  h1=h0*r.uniform(.542,1.466)
  for q in range((4,6,9)[detail]):
   yaw=phi+r.gauss(0.,1.38)
   h=r.uniform(.625,1.42)*h1;thick=(.0251,.0122,.0068)[detail]*r.uniform(.749,1.191)
   m='草茎'+str(min(14,hue+r.randrange(4)))
   xx=x+r.uniform(-.064,.064);yy=y+r.uniform(-.059,.059)
   blade(b,xx,yy,-.059,yaw,thick,r.uniform(.039,.131),h+.117,r.uniform(.099,.144),m,2+detail)
   if detail and q==3 and hue>8:
    u=r.uniform(.169,.343)
    p=(xx,yy,-.051);v=move2(xx,yy,yaw,.071,.0)
    pt=(*v,u*.742)
    b.tube(p,pt,.0017,m,4,.00131)
    b.tube(pt,(*move2(xx,yy,yaw,.133,.0),u),.00384,'草茎12',5,.00228)
def carpet(group,level=0,n=5):
 return Variants('地被 · 细叶草丛',group,n,lambda b,r,k:blades(b,r,k,level),7162+level*123)
def blanket(pg,group,seed,spacing=1.351,height=1.,detail=0,coverage=.86):
 # Crop the carpet at hard edges and avoid floating quadrants on steep banks.
 r=Random(seed);clean=pg.buffer(-.44*spacing)
 a=carpet(group,detail)
 if clean.is_empty:return a
 l,b,x1,y1=clean.bounds
 xx,yy=np.meshgrid(np.arange(l,x1,spacing),np.arange(b,y1,spacing*.894))
 xx=xx+np.mod(np.arange(len(xx)),2)[:,None]*spacing*.5
 rn=np.random.default_rng(seed+15)
 xx=xx+rn.uniform(-.265,.265,xx.shape)*spacing
 yy=yy+rn.uniform(-.261,.261,yy.shape)*spacing
 shapely.prepare(clean)
 valid=shapely.contains_xy(clean,xx,yy)&(rn.random(xx.shape)<coverage)
 for x,y in zip(xx[valid],yy[valid]):
  z,v=soil.hit(x,y)
  if v[2]<.81:continue
  yaw=r.uniform(-pi,pi)
  side=spacing*r.uniform(.648,.955);ht=height*r.uniform(.716,1.34)
  tilt=Vector(v)
  bad=0.
  for phi in (yaw,yaw+pi*.5,yaw+pi,yaw+pi*1.5):
   q=move2(x,y,phi,side*.81,.0)
   actual=soil.floor(*q)
   gap=z-((q[0]-x)*tilt.x+(q[1]-y)*tilt.y)/tilt.z-actual
   bad=max(bad,gap)
  if bad>.177:continue
  depth=max(.006,bad-.021)
  obj=a.put((x,y,z-depth),yaw,(side,side*r.uniform(.799,1.086),ht),r.randrange(a.n))
  soil.hillslope(obj,v,yaw)
 return a

