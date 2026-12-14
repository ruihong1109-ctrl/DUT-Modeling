"""Final shoreline pass, with the track kerbs, soil, water and terrace at
their finished heights. Backfill and guard over the existing path supports."""
from amphi import *
from shores import rock
from groundscatter import carpet,blanket
import hortensia,littoral,riprap
from hedgeball import shrub
from monument import Q as Qs
from archfit import Q as Qb
G=WATER+'/凌水湖 · 2024/岸石与花境'
D=Frame(-181.12,179.15,6.598,.694)
def angleface():
 # Small lake-edge notice in the school homepage photograph.
 q=Frame(*Qs.xyz(5.295,1.143,0),.771);z=soil.floor(q.x,q.y)
 q.z=z
 b=Mesh();b.block(.0,.019,-.279,.041,.032,.788,'iron')
 b.block(.0,.0,.255,.387,.026,.324,'silver')
 b.block(.0,-.014,.263,.373,.006,.308,'enamel')
 b.block(.0,-.016,.264,.375,.006,.078,'red')
 for c,v in [('水深危险',.508),('请勿靠近',.441)]:
  sign(b,c,.074,-.021,v,.212,.048,'iron',.004)
 sign(b,'请看管好您的小孩',0.,-.021,.303,.341,.041,'chalk',.004)
 for h,d,m in [(.066,.021,'iron'),(.057,.024,'butter')]:
  b.poly([(-.115-h,-d,.429),(-.115+h,-d,.429),(-.115,-d,.43+1.713*h)],m)
 b.block(-.115,-.025,.466,.011,.002,.041,'black')
 b.block(-.115,-.025,.448,.012,.002,.009,'black')
 q.put(b,'湖畔 · 提示牌',G,info={'参照':'https://www.dlut.edu.cn/','备注':'下部小字参考同类告示拟写。'})
 rec.take('依湖名石近照，在红花丛中加上水深提示牌',5)
def verge():
 b=Mesh();r=Random(943)
 rec.chapter('合影区的弯道','ALONG THE TRACK',Qs.xyz(1.64,6.41,.321),25.17,32,-39,28,5,.424)
 # Lay a fine-strip grassy strip parallel to the inner kerb. Fill the visible
 # toe of the shore with a narrow rubble edge where the slope is steep.
 for t in np.arange(323.824,338.422,.269):
  p=offset(west_run,t,-2.121)
  if nameterrace.distance(Point(p))<.424:continue
  n=nearest_points(lake.boundary,Point(p))[0]
  v=n.coords[0];len0=math.dist(v,p)
  if len0>3.587:continue
  for j in range(2):
   x,y=mid(v,p,r.uniform(-.117,.35));sz=r.uniform(.184,.444)
   z=min(6.314,soil.floor(x,y))
   rock(b,x,y,z-.029,sz,sz*r.uniform(.547,.992),sz*r.uniform(.68,.885),r,r.choice(['sandblock','buff','rock_s','rock_l']))
 b.emit('合影区 · 回弯块石',G,origin=Qs.xyz(0.,8.1,-.417))
 rec.take('在急弯处的坡脚增加浅黄块石和小石缝',6)
 sedge=Variants('合影区 · 莎草',G,5,littoral.fronds,3633)
 for t in np.arange(324.277,337.962,.265):
  d=r.uniform(-2.62,-2.216);x,y=offset(west_run,t,d);p=Point(x,y)
  if nameterrace.distance(p)<.462 or waters.distance(p)<.051:continue
  z,n=soil.hit(x,y);yaw=r.uniform(0,tau)
  o=sedge.put((x,y,z-.068),yaw,r.uniform(.467,.829))
  soil.hillslope(o,n,yaw,.311)
 for x0 in (5.967,7.913,8.119,8.442,8.514,9.671,9.826,12.63):
  x,y=Qs.xy(x0,r.uniform(1.494,1.983))
  sedge.put((x,y,soil.floor(x,y)-.041),r.uniform(-pi,pi),r.uniform(.562,.893))
 rec.take('以草叶缝合红跑道和石滩，给石头右侧留出湖面',6)
 angleface()
 # Break the straight strip of the bank face with angular blocks and
 # occasional short grass tufts, especially in the foreground of the stone.
 b=Mesh()
 for k in range(258):
  t=170.+r.random()*115.74
  p=Point(offset(west_run,t,-2.37));near=nearest_points(p,lake.boundary)[1]
  if near.distance(p)>3.2:continue
  sz=r.uniform(.117,.394)
  x,y=mid(p.coords[0],near.coords[0],r.uniform(.672,1.12))
  z=soil.floor(x,y)
  rock(b,x,y,z-.033,sz,.653*sz,sz*.673,r)
 b.emit('东岸 · 水滨零星石组',G,origin=(-67.,91.,5.96))
 rec.take('沿东岸林木和芦苇的间隙配置小块天然石',6,True,True)
def borders():
 rec.chapter('阅读台两翼','TERRACE PLANTING',A.xyz(1.4,6.027,1.311),39.152,27,-85,27,5,.31)
 # Hide exposed side faces under a sloping lawn. Stone fragments on
 # the west connect the lotus pond to the edge of the lake.
 r=Random(6522);b=Mesh();c=Mesh();cl=carpet(G+'/近水草甸',0,4)
 stones=riprap.lib;left0=stones.nr
 rr=Random(4672)
 front=6.996
 for side in (-1,1):
  prev=None
  ranges=[14.631,15.56,16.314,17.55,19.482,22.98,26.,30.,35.,41.373]
  lows=[1.24,1.4,2.027,2.383,2.176,1.787,2.461,2.631,2.08,2.2]if side<0 else [.872,1.024,1.324,1.731,2.327,2.654,2.415,2.357,2.874,2.969]
  slices=np.arange(edge-.025,37.16 if side<0 else 39.477,.245)
  for ix,a in enumerate(slices):
   x=side*a;near=nearest_points(Point(A.xy(*bend(x,0.))),west_run)[1];t=west_run.project(near)
   # Parameterise by the inside curve so every surface runs right up to the stone kerb.
   t=min(96.8,max(26.9,65.27+side*(a*.955)))
   top=offset(west_run,t,-1.997)
   x1,y1=A.inv(*top)
   if a<16.3:
    # blend the radial aisle edge with the inner edge of the run
    x2,y2=bend(x,7.31)
    t0=min(1.,max(0,(a-edge+.025)/1.631))
    x1=x1*t0+x2*(1.-t0);y1=max(y1,y2)
   x0,y0=bend(x,.213)
   low=np.interp(a,ranges,lows)
   # Real camera-side soil is kept below the outer stair nosings.
   w=max(0,min(1,(a-14.3)/4.37))
   ex=x0*(1.-w)+x1*w
   dy=np.interp(a,[14.49,21.,29.,34.6,40.],[.31,.88,.97,.83,.73])
   ey=min(y0+low*dy,y1-3.957)
   if side<0:ey=max(ey,y1-10.37)
   if side>0:ey=max(ey,y1-7.436)
   if side>0 and a>26.1:ey=y1-5.131+.36*sin(a*.47)
   prevn=len(b.v);x0s=x
   dz=walkz+rise_track(t)-A.z-.041
   def sample(p):
    x=ex*(1-p)+x1*p;y=ey*(1-p)+y1*p
    w0=max(0,1.-(a-edge+.025)/2.027)
    xh,yh=bend(x0s,p*7.608-.061)
    x=xh*w0+x*(1-w0);y=yh*w0+y*(1-w0)
    wet=1.-(1.-p)**2
    z0=.124+max(0,p)*1.421
    z1=.026+wet*(dz-.029)+.041*sin(p*pi)*sin(a*.697+p*.52)
    zz=z0*(1.-w)+z1*w
    h0=.091+1.457*p-.102*sin(pi*p)
    zz=h0*w0+zz*(1.-w0)
    return(*A.xy(x,y),A.z+zz)
   b.v.append((*sample(0.)[:2],4.024))
   for j in range(14):
    u=j/13;b.v.append(sample(u))
    if prev is not None:
     i=prev+j;k=prevn+j
     face=(i,k,k+1,i+1)
     b.face(face if side>0 else face[::-1],'grass'if j>1 or ix<8 else 'rock_l',j>1)
   b.v.append((*sample(1.)[:2],4.024))
   if ix in (0,len(slices)-1):
    # Close the two ends right down into the earth beside the cut stone.
    # The soil may reach slightly above a riser, and follows the same radius.
    b.v.extend((*sample(k/13.)[:2],4.024) for k in range(1,13))
    bottom=[prevn]+list(range(prevn+16,prevn+28))+[prevn+15]
    for j in range(13):
     e=(prevn+1+j,prevn+2+j,bottom[j+1],bottom[j]);b.face(e if (ix==0)==(side>0) else e[::-1],'midsoil')
   if prev is not None:
    for j in (14,):
     i=prev+j;k=prevn+j;face=(i,k,k+1,i+1)
     b.face(face if side>0 else face[::-1],'midsoil')
   prev=prevn
   for j in range(2 if side<0 else 1):
    x,y,z=sample(r.uniform(.0,.137 if side<0 else .068))
    h=r.uniform(.313,.797)if side<0 else r.uniform(.183,.45)
    if a<edge+.353:continue
    basement=5.371
    stones.put((x,y,basement),A.a+rr.uniform(-.732,.61),(h*1.367,h*1.118,z-basement+rr.uniform(.048,.315)),rr.randrange(21))
    count['rocks']+=1
   if a>16.65:
    for idx in range(2):
     u=r.uniform(.33,.856)
     x,y,z=sample(u)
     if lakerun.distance(Point(x,y))<2.676:continue
     yaw=r.uniform(-pi,pi);sc=r.uniform(.249,.462)
     o=cl.put((x,y,z-.019),yaw,(sc,sc*1.093,r.uniform(.493,.772)))
     u0=Vector(sample(u-.022));u1=Vector(sample(u+.022))
     normal=Vector((cos(A.a),sin(A.a),0.)).cross(u1-u0).normalized()
     soil.hillslope(o,normal,yaw)
 from bankgarden import taper,rooting
 rooting(b)
 b.emit('阅读台 · 两侧草坡',G,origin=A.xyz(0,0))
 rec.take('顺着坐阶的扇形侧边放坡，将草皮接到跑道下方',6)
 print('TERRACE BLOCKS',stones.nr-left0,flush=True)
 taper()
 rec.take('西侧接驳荷花池的天然石堰，东侧用细碎的角砾压边',6)
 rec.take('顺坡栽下沿水草丛，校对两侧草根落位',6,True,True)
def wallgarden():
 rec.chapter('桥脚的花丛','A GARDEN OF THANKS',D.xyz(0,.362,.653),13.726,17,-52,41,5,.593)
 r=Random(1387)
 # A low dark metal enclosure on the shaded bank, visible behind the
 # inscription with four colour fields.
 b=Mesh()
 for a,c in [((8.037,-5.61,-4.131),(16.695,-5.61,-4.131)),((18.925,-5.61,-4.131),(33.56,-5.61,-4.131))]:
  bridge_guard(b,a,c,'black','iron',1.637,1.742,2)
  n=round((c[0]-a[0])/.1281)
  for x in np.linspace(a[0],c[0],n):
   b.cyl(x,a[1],-2.481,.023,.135,'iron',5,.004)
 Qb.put(b,'红桥 · 桥下黑色栏杆',G)
 rec.take('对照校友活动的桥下视角，补足桥后铁栏杆与立柱',6)
 top=hortensia.library(G+'/绣球',0,5)
 for side in (-1,1):
  for i in range(9):
   a=(side*(4.759+.451*(i%3)),.48-(i//3)*.448+r.uniform(-.076,.084))
   x,y=D.xy(*a)
   if waters.distance(Point(x,y))<.371 or archdeck.distance(Point(x,y))<.327:continue
   hortensia.put(top,x,y,r.uniform(.711,1.069),r)
  rec.take('在纪念墙的'+('西' if side<0 else'东')+'侧复用蓝紫花序，逐朵分出四片萼片',6)
 for x,y,rad in [(-5.651,1.12,.949),(6.785,.526,.791),(-6.315,.172,.69),(5.913,1.04,.83)]:
  p=D.xy(x,y)
  if waters.distance(Point(p))<rad*.643 or archdeck.distance(Point(p))<rad*.52:continue
  shrub(G+'/小灌木',(*p,soil.floor(*p)-.035),(rad,rad*.911,rad*.81),'青',r.randrange(2),0,r.random()*tau)
 blanket(D.pg(box(-7.,-3.5,7.,1.256))-wall0.buffer(.174)-waters.buffer(.136),G+'/桥下地被',5337,.873,.719,0,.95)
 rec.take('在墙角和散水边缘收拢常绿小灌木与细叶草',6,True,True)
 print('HYDRANGEA',top.nr,flush=True)
def bankfit():
 verge();borders();wallgarden()
 from bankgarden import foothill
 foothill()
