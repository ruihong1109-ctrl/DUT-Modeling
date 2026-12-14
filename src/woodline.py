"""The canopy behind the skyline, derived from the view down the main axis
https://news.sina.cn/gn/2021-04-17/detail-ikmyaawc0176227.d.html
and from the building footprint, roadway, sports and terrain layers.
The foreground uses leaf-based models. These lobed crowns subtend a few pixels
and carry shaded lower surfaces and broken highlights across a smooth crown.
"""
from groundscatter import *
from pointlibrary import SourceSet
import northshore
from shapely.geometry import box
from shapely.affinity import translate
wood=None
stands=[]
area=LAND+'/远景 · 林冠'
P=['1d361e 244625 33532b 48622e 688038','203722 2a451e 395725 596d29 77883b','153128 1d4129 294d30 376535 657a42','203822 304723 466229 526e25 798f38','1a3327 274329 395735 537339 64863b']
def lobe(b,r,k,c,rx,ry,h,base=1,n=7,needle=False):
 i=len(b.v)
 sig=r.random()*tau
 chain=[(.13,.59),(.287,1.05),(.517,.91),(.738,.59),(.882,.278)] if needle else [(.117,.714),(.318,.982),(.567,1.),(.837,.771),(.958,.436)]
 x,y,z=c
 b.v.append((x,y,z))
 twist=r.uniform(-.11,.214);drift=r.uniform(-.22,.22)
 def paint(v):
  return '层林 · %d / %d'%(k,min(4,max(0,v)))
 for j,(t,w)in enumerate(chain):
  s0=len(b.v)
  for d in range(n):
   a=tau*d/n+sig+j*twist+r.uniform(-.121,.119)
   s=w*r.uniform(.794,1.244)
   b.v.append((x+rx*(cos(a)*s+drift*t),y+ry*sin(a)*s,z+h*(t+r.uniform(-.06,.06))))
  for d in range(n):
   u=s0+d;v=s0+(d+1)%n
   if j==0:b.face((i,v,u),paint(0),True)
   else:b.face((u-n,v-n,v,u),paint(j-2+base+r.choice([-1,0,0,0,1])),True)
 top=len(b.v)
 b.v.append((x+drift*rx,y,z+h))
 for d in range(n):
  u=s0+d;v=s0+(d+1)%n
  b.face((u,v,top),paint(base+r.choice((1,2,2,3))),True)
 # Fine extremities: small sprays, each folded across the midrib. These
 # catch rim light instead of making a smooth, spherical outside contour.
 for k0 in range(17 if needle else 19):
  u=i+1+r.randrange(n,4*n)
  q=Vector(b.v[u]);axis=q-Vector((x,y,z+.51*h))
  axis.normalize()
  v=Vector((-axis.y,axis.x,.0)).normalized();tip=axis.cross(v).normalized()
  c=q-axis*.18
  offset=r.uniform(.096,.262);w0=r.uniform(.151,.381)
  basept=c-v*w0
  bendpt=q+axis*offset+tip*r.uniform(-.197,.227)
  endpt=c+v*w0
  stem=c-axis*.236+tip*r.uniform(.37,.684)
  color=paint(r.randint(1,3) if q.z<z+.566*h else r.randint(2,4))
  j0=len(b.v)
  b.v.extend(tuple(t)for t in [basept,bendpt,endpt,stem])
  b.face((j0,j0+1,j0+3),color);b.face((j0+1,j0+2,j0+3),color)
def sapling(j):
 b=Mesh();r=Random(1741+781*j)
 k=(j*7)%len(P);fir=(j%7 in (3,6))
 b.cyl(0,0,-.205,.223,7.66,'枝干 · 山坡',6,.107)
 if not fir:
  dx=r.uniform(-.821,.821);dy=r.uniform(-.762,.762)
  lobe(b,r,k,(dx,dy,4.232),2.876,2.751,7.88,1,10)
  for v in range(6):
   a=tau*v/6+r.uniform(-.339,.34)
   d=r.uniform(1.425,2.422)
   root=(d*cos(a),d*sin(a),r.uniform(2.985,5.03))
   b.tube((0,0,2.157),(*root[:2],root[2]+1.61),.126,'枝干 · 山坡',4,.061)
   sz=r.uniform(1.44,2.26)
   lobe(b,r,k,root,sz,sz*r.uniform(.894,1.178),r.uniform(4.37,6.686),r.choice([1,1,2]),6)
 else:
  k=r.choice([0,2,4])
  for v in range(4):
   rad=3.03-.535*v
   lobe(b,r,k,(r.uniform(-.327,.327),r.uniform(-.318,.318),1.42+v*2.086),rad,rad*1.057,5.821-.232*v,1,11,True)
 return b
def parentlib():
 global wood
 if wood:return wood
 for k,cs in enumerate(P):
  for i,c in enumerate(cs.split()):
   material('层林 · %d / %d'%(k,i),c,.784,.0,0,.713,2.157,.204)
 material('枝干 · 山坡','473e31',.793)
 wood=SourceSet('北山树冠')
 for j in range(21):
  b=sapling(j)
  me=bpy.data.meshes.new('山林树形 %02d'%(j+1));me.from_pydata(b.v,[],b.f)
  for m in b.slots:me.materials.append(mats[m])
  me.polygons.foreach_set('material_index',np.asarray(b.mi,dtype=np.int32))
  val=np.zeros(len(b.f),dtype=np.bool_);val[b.smooth]=True
  me.polygons.foreach_set('use_smooth',val);me.update()
  wood.append(me,'针叶'if j%7 in (3,6) else '阔叶')
  rec.meshcount+=1;rec.facecount+=len(b.f)
 return wood
def occupied(x0,y0,x1,y1):
 limit=box(x0,y0,x1,y1).buffer(16.)
 avoid=[g for g in (status26.works,bunion,roadpg,walkpg,plazapg,athletes,waters)if g.intersects(limit)]
 future=[p for k,(p,t)in build.items() if k not in bldg and p.intersects(limit)]
 cover=unary_union([g.intersection(limit)for g in avoid]+future+[p for p in northshore.citylots if p.intersects(limit)])
 return cover.buffer(4.721,quad_segs=2)
def plant(pg,step,seed,xgap=.0):
 rng=np.random.default_rng(seed)
 x0,y0,x1,y1=pg.bounds;xx,yy=np.meshgrid(np.arange(x0,x1,step),np.arange(y0,y1,step*.928))
 shift=step*.327;xx+=rng.uniform(-shift,shift,xx.shape);yy+=rng.uniform(-shift,shift,yy.shape)
 avoid=occupied(x0,y0,x1,y1)
 # Broken clumps connected by thinner woodland, plus openings on the flats.
 vert=elev2(xx,yy)
 forest=np.clip(.512+np.maximum(0.,vert-20.)*.008+.241*np.sin(.031*xx+.014*yy)+.15*np.cos(.041*yy+.026*xx)+.19*np.sin(.137*xx-.111*yy),.132,.978)
 sel=(forest>rng.random(xx.shape))&(vert>1.)
 shapely.prepare(avoid);shapely.prepare(pg)
 sel&=shapely.contains_xy(pg,xx,yy)&(~shapely.contains_xy(avoid,xx,yy))
 rr=Random(seed)
 gr=Spacing()
 for x,y,z,k,h,w,det,ob in pits:
  if x0-15<x<x1+15 and y0-15<y<y1+15:gr.record(x,y,.36*w)
 pts=[]
 for x,y in zip(xx[sel],yy[sel]):
  z,n=soil.hit(x,y)
  if n[2]<.74:continue
  cl=rr.randrange(21)
  sz=rr.uniform(.691,1.344)*(1+.178*sin(.03*x-.055*y))
  width=sz*rr.uniform(.905,1.274)
  if gr.conflict(x,y,width*2.144):continue
  gr.record(x,y,width*2.144)
  pts.append(((x,y,z-.075),cl,rr.uniform(0,tau),(width,width*rr.uniform(.895,1.174),sz)))
 return pts
def elev2(x,y):
 import site_data
 return site_data.zgrid(x,y)
def northwest():
 rec.chapter('北坡山林','WOODS ON THE RIDGE',(-594,721,58.),1461,38,-66,36,7,.262)
 lib=parentlib()
 rec.take('远处的针叶树和阔叶树改用带有暗部的分层树冠',7)
 zones=[('西北山脊',Polygon([(-1311.,-59.),(-944.,-9.),(-885.,237.),(-842.,458.),(-732.,520.),(-599.,500.),(-317.,946.),(-398.,1211.),(-1311.,1211.)]),7.44),
 ('北侧谷地',Polygon([(-398.,1211.),(-317.,946.),(-599.,500.),(-628.,391.),(-355.,218.),(-233.,342.),(-132.,578.),(105.,592.),(86.,933.),(519.,944.),(712.,1212.)]),8.092)]
 for i,(n,p,step)in enumerate(zones):
  pts=plant(p,step,37132+443*i)
  obj=lib.stand(n,area,pts);stands.extend(pts)
  print('RIDGE',n,len(pts),flush=True)
  rec.take('以屋顶高差和道路为界布置'+n+'的高低树群',6)
 rec.take('给远处的小区留出街道和庭院间隙，检查天际线',6,True,True)
