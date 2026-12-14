"""Window gardens of the Mechanical Engineering workshops. Local XY follows
the east verge. Inferred scales are tied to the available width of the site."""
from xiuqi import *
import lanes,understory as us
from architecture import sign
from botany import strand
from craft import tilted
from shapely.ops import substring
from hardscape import streetlighting
labref='https://xszx.dlut.edu.cn/info/1007/6511.htm'
pathgroup=platform+'/实验室竹木栈桥'
yscreen=platform+'/玉兰格栅'
A=546.74;B=594.87;top=7.974
def warm():
 hcolors()
 if '栈道 · 螺帽' in mats:return
 for i,(k,c,rough,metal) in enumerate([
   ('栈道 · 螺帽','c2c8c1',.277,.853),('栈道 · 防滑','75614c',.816,.067),('栈道 · 缆绳','9ea4a4',.358,.853),
   ('格栅 · 压条','a76131',.439,.173),('格栅 · 茶','854723',.579,.083),('格栅 · 蜜','b76a38',.467,.14),
   ('大道 · 耐候钢','764134',.48,.612),('大道 · 切边','ae765c',.474,.518),('大道 · 题字','eae6db',.396,.345)]):
  material(k,c,rough,metal,0,.116 if i<3 else .219,12.8,.00094)
 for j,c in enumerate('af8457 b08a65 ab815f b38965 a37b58 b49072 b48c63'.split()):
  m=material('栈道 · 竹木'+str(j),c,.572,.077,0,.391,8.926,.00114)
  n=m.node_tree.nodes;wire=m.node_tree.links.new
  tc=next(w for w in n if w.type=='TEX_COORD');noise=next(w for w in n if w.type=='TEX_NOISE')
  tc.location=(-1151,109);mult=n.new('ShaderNodeVectorMath');mult.operation='MULTIPLY';mult.inputs[1].default_value=(.147,9.136,6.5)
  mult.location=(-937,44);wire(tc.outputs['Object'],mult.inputs[0]);wire(mult.outputs[0],noise.inputs['Vector'])
def limits(t):
 # The lab front x coordinate varies with y. The back of the deck keeps
 # at least 85 cm clear to leave a planted strip beside the existing windows.
 x,y,a=section(R,t)
 edge0=6.612
 limit=((-43.262+.01758*(y-110.511))-x-.617)/max(.4,sin(a))
 return edge0,min(10.096,limit)
def by(t,f,z):
 a,c=limits(t)
 return (*atroad(t,a*(1.-f)+f*c),z)
def band(t0,t1,d0,d1):
 return Polygon([by(t0,d0,0)[:2],by(t0,d1,0)[:2],by(t1,d1,0)[:2],by(t1,d0,0)[:2]])
def planks(b,a,c,ht,n,r,detail=0):
 d=(c-a)/n
 for i in range(n):
  v=a+i*d
  pg=band(v+.0028,v+d-.0028,.0,1.)
  b.extrude(pg,ht-.059,.059,'栈道 · 竹木'+str(r.randrange(7)))
  for j in range(1,5):
   t=v+d*j/5
   b.poly([by(t-.0018,.0,ht+.0009),by(t-.0018,1.,ht+.0009),by(t+.0018,1.,ht+.0009),by(t+.0018,.0,ht+.0009)],'栈道 · 防滑')
  for s0 in (.029,.969):
   for ds in ((.232,.768) if detail else (.5,)):
    x,y,z=by(v+ds*d,s0,ht-.00034)
    b.cyl(x,y,z,.0048,.0015,'栈道 · 螺帽',8)
 count['防腐竹木']+=n
def boardwalk():
 warm();r=Random(35173)
 rec.chapter('实验室窗前栈道','TIMBER WALK',(-48.774,111.564,8.367),59.871,31,-129,29,6,.263)
 b=Mesh()
 for j,t in enumerate(np.linspace(A,B,33)):
  a,c=limits(t)
  assert a+1.776<c,(t,a,c)
  for f in (.066,.516,.948):
   x,y,_=by(t,f,top)
   z=soil.floor(x,y)
   assert z+.172<top,(x,y,z,top)
   b.block(x,y,z-.416,.371,.341,.467,'树阵 · 基础')
   b.block(x,y,z+.029,.152,.149,top-.215-z,'栈道 · 防滑')
   b.block(x,y,top-.237,.216,.224,.068,'timber')
  b.beam(by(t,.013,top-.169),by(t,.987,top-.169),.12,'timber',.112)
  if not j:prev=t;continue
  for f in [.017,.196,.366,.517,.67,.864,.982]:
   b.beam(by(prev,f,top-.093),by(t,f,top-.093),.093,'timber',.082)
  # Freestanding supports; the lab walls have no structural role.
  prev0=prev
  for f in (.0,1.):
   b.beam(by(prev0,f,top-.153),by(t,f,top-.153),.066,'栈道 · 竹木0',.214)
  prev=t
 register(b,'栈道 · 独立基础与纵梁',pathgroup,'量取路面和低跨厂房间的高差，按坡脚标高逐座落墩',6,{'图片':url,'建筑高程':'依据照片推定低跨标高，分离基础与窗台。'})
 b=Mesh()
 for j,t in enumerate(np.linspace(A,B,17)[:-1]):
  e=t+(B-A)/16
  b.extrude(band(t,e,.0,1.),top-.077,.016,'树阵 · 竖缝')
  planks(b,t,e,top,23,r,int(j in [0,15]))
 register(b,'栈道 · 防滑板与紧固',pathgroup,'按墙边净空逐段收窄竹木桥面，分离四道防滑槽和两端钉帽',7)
 b=Mesh()
 for side,x in [(-1,A),(1,B)]:
  low=max(soil.floor(*by(x+side*1.231,f,0)[:2])for f in (.0,.511,1.))
  dh=(top-low-.045)/3.0
  n=3
  if not .106<dh<.199:
   n=max(3,ceil((top-low-.046)/.178));dh=(top-low-.046)/n
  print('BOARD RISERS',x,n,round(dh,4),flush=True)
  for k in range(n):
   a=x+side*(.37*k+.025);u=x+side*(.37*(k+1)+.026)
   a,u=sorted([a,u])
   z=top-(k+1)*dh
   b.extrude(band(a,u,.0,1.),low-.429,z-low+.381,'树阵 · 基础')
   planks(b,a,u,z,3,r,1)
   p=x+side*(.37*k+.021)
   b.beam(by(p,.0,z+dh*.43),by(p,1.,z+dh*.43),.056,'栈道 · 竹木2',dh)
   for t in (0.,1.,2.):
    b.beam(by(p,.0,z+dh*(.152+.225*t)),by(p,1.,z+dh*(.152+.225*t)),.062,'栈道 · 防滑',.0067)
  xh=x+side*(.37*n+.025)
  y0=by(xh,.0,0)[:2];y1=by(xh,1.,0)[:2];y2=atroad(xh+side*.829,limits(xh)[1]);y3=atroad(xh+side*.889,5.723)
  ramp=Polygon([y0,y1,y2,y3]).buffer(.0)
  # Top of the landing follows the stair level across its full width.
  z0=top-dh*n
  b.extrude(ramp,z0-.838,.833,'concrete','grainwarm3')
  # Handrail on the downslope edge of the wider landing.
  b.cyl(*y2,z0-.274,.027,1.26,'silver',11)
  b.tube((*y2,z0+.988),(*y1,z0+.988),.033,'silver',12)
  for a0 in np.linspace(.04,.96,5):
   v=mid((*y0,1.),(*y1,1.),a0)
   w=mid((*y3,1.),(*y2,1.),a0)
   b.beam((*v[:2],z0-.006),(*w[:2],z0-.006),.009,'树阵 · 黄缝',.004)
  xx=by(xh,.966,top-dh*n+.987)
  b.tube(xx,by(x,.966,top+.987),.036,'silver',14)
  b.tube(xx,(*xx[:2],xx[2]-1.083),.032,'silver',14)
 register(b,'栈道 · 南北端阶梯',pathgroup,'以照片中三个踢面为准，按平台两端实际高程分别分配步高',7)
 b=Mesh()
 for i,t in enumerate(np.linspace(A,B,34)):
  x,y,z=by(t,.966,top)
  b.cyl(x,y,z-.058,.077,.128,'silver',15)
  b.cyl(x,y,z+.037,.039,.967,'silver',12,.031)
  for q0 in (0.,pi*.5,pi,1.5*pi):b.cyl(x+.056*cos(q0),y+.056*sin(q0),z+.064,.009,.019,'栈道 · 螺帽',6)
  if i:
   b.tube(by(t0,.966,z+.989),by(t,.966,z+.989),.036,'silver',12)
   for v in np.linspace(.172,.865,5):
    b.tube(by(t0,.966,z+v),by(t,.966,z+v),.0059,'栈道 · 缆绳',6)
  t0=t
 register(b,'栈道 · 不锈钢索栏杆',pathgroup,'沿低侧加上连续扶手，拉索分为五道并落在立柱上',6,last=True)
 ln=LineString([by(t,.0,0.)[:2]for t in np.linspace(A-1.36,B+1.36,36)]+[by(t,1.,0.)[:2]for t in np.linspace(B+1.36,A-1.36,36)])
 pg=Polygon(ln.coords).buffer(.0)
 constrain(pg);handwalk(eye,pg)


def mark(b,x,y,z,scale=1.,filled=False):
 # Continuous calligraphic outlines on the Western Red Cedar fins.
 # A cup with overlapping tepals, a curving twig, and a bud.
 forms=[
 [(-.027,-.309),(-.053,-.099),(-.165,.121),(-.072,.327),(.038,.453),(.053,.267),(.103,.11),(.069,-.14),(-.012,-.31)],
 [(-.038,-.31),(-.247,-.254),(-.367,-.031),(-.379,.276),(-.291,.21),(-.174,.163),(-.069,-.011),(-.024,-.28)],
 [(.003,-.296),(.188,-.159),(.263,.139),(.389,.274),(.402,.131),(.396,-.043),(.321,-.213),(.148,-.304),(.023,-.29)],
 [(-.022,-.316),(-.288,-.266),(-.491,-.168),(-.578,-.05),(-.42,-.07),(-.305,-.17)],
 [(.058,-.326),(.178,-.323),(.306,-.32),(.447,-.251),(.523,-.168),(.383,-.172),(.287,-.242)],
 [(-.051,-.329),(-.019,-.363),(.019,-.335),(.061,-.32)],
 [(-.038,-.346),(-.048,-.412),(-.079,-.49),(-.116,-.538)],
 [(-.051,-.392),(-.163,-.403),(-.248,-.393),(-.339,-.362),(-.237,-.429),(-.119,-.444),(-.064,-.418)]]
 for j,control in enumerate(forms):
  pts=[(x+scale*n,y,z+scale*m)for n,m in rb.curve_frame(control,20)]
  strand(b,pts,.0069*scale,'大道 · 题字',6)
  if filled and j<5:
   g=Polygon([(p[0],p[2])for p in pts]).buffer(.0)
   from masonry import solid_xz
   solid_xz(b,g,y-.003,.012,'大道 · 题字')
def screen(b,r,k):
 warm()
 for i in range(4):
  start=len(b.v);w=1.811 if i%2==0 else 1.382;d=1.382 if i%2==0 else 1.811
  h=1.483
  b.block(-w*.5,-d*.5,-.157,.113,.112,h+.166,'格栅 · 茶')
  for z in (.19,1.324):b.block(0,-d*.5+.041,z,w,.054,.083,'格栅 · 压条')
  n=15 if i%2==0 else 12
  for m in range(n):
   x=(w-.102)*((m+.5)/n-.5)
   b.block(x,-d*.5,-.083,.062,.104,h+.083,r.choice(['格栅 · 压条','格栅 · 茶','格栅 · 蜜']))
   b.block(x,-d*.5,1.48,.063,.105,.012,'栈道 · 竹木4')
  mark(b,.0,-d*.5-.054,.819,1.279 if i%2==0 else .963)
  place(b,start,0,0,0,i*pi*.5)
 b.block(.0,.0,-.366,1.967,1.546,.419,'树阵 · 基础')
 b.block(.0,.0,.043,1.16,.989,1.113,'hhTone')
 b.block(.0,.0,1.136,1.213,1.073,.075,'silver')
def marker(b):
 r=Random(338)
 p=Polygon([(-.433,.0),(.33,.0),(.33,1.177),(-.282,1.057),(-.433,.803)])
 from reading import side
 side(b,p,-.465,.93,'大道 · 耐候钢')
 b.block(0,.0,-.294,1.026,.96,.357,'树阵 · 基础')
 for x,y,z,w in [(-.217,-.437,.569,.358),(.186,-.437,.427,.472),(-.143,-.437,.253,.253)]:
  mark(b,x,y,z,w,True)
 b.block(.0,-.438,.817,.924,.011,.061,'大道 · 切边')
 s0=len(b.v)
 b.block(.0,-.447,.806,.933,.017,.314,'大道 · 耐候钢')
 sign(b,'玉兰大道',.0,-.467,.993,.782,.136,'大道 · 题字',.008)
 tilted(b,s0,(.0,-.438,.819),'X',-.541)
def windows():
 warm()
 r=Random(14861)
 q0=Frame(.0,.0,.0)
 rec.chapter('海涵楼 · 玉兰大道','MAGNOLIA SCREENS',(-35.392,186.341,10.633),66.229,26,168,29,6,.263)
 # 170+ metres: a continuous hedge at the lab and two lengths interrupted
 # by ducts and first-floor openings along the west-facing facade.
 clip=Clipset(platform+'/常绿带','北海道黄杨',3,rounded=True)
 def along(ln,ht=.896,wd=.893,zcut=.064):
  n=max(1,round(ln.length/3.247))
  for j in range(n):
   t=(j+.5)/n*ln.length
   x,y,a=section(ln,t)
   clip.put(q0,x,y,lambda x,y:soil.floor(x,y)-zcut,ln.length/n+.019,wd,ht,a,2 if j in (0,n-1) else 1)
 def l1(a,b,dis):
  return LineString([atroad(t,dis)for t in np.linspace(a,b,max(3,round(b-a)+1))])
 along(l1(A-1.112,B+1.541,6.234),1.298,.692)
 along(l1(504.39,517.63,9.841),1.087,1.073)
 along(l1(541.,544.381,8.136),.877,.967)
 rec.take('沿竹木平台的临路侧布置黄杨篱，留出两端上下台阶',6)
 ln=LineString([(-33.027,153.745),(-25.369,204.563)])
 along(ln,.967,.984)
 along(l1(615.711,666.496,11.233),.874,.923)
 along(l1(510.331,515.41,6.686),.745,.815)
 rec.take('把一百七十余米常绿篱延伸至海涵楼的窗下，转角给格栅让出空档',7)
 art=Variants('玉兰 · 木格栅',yscreen,2,screen,437)
 for j,t in enumerate([617.531,631.77,647.217,663.241]):
  x,y=atroad(t,9.221);theta=section(R,t)[2]-pi
  z=max(soil.floor(*move2(x,y,theta,u,v))for u in (-.927,.924)for v in (-.719,.718))-.021
  o=art.put((x,y,z),theta)
  o['图案参考']=labref
  o['照片基准']=url
 rec.take('在四座木格栅的竖板外侧勾出交叠的玉兰花瓣',8)
 b=Mesh()
 for j,t in enumerate([612.144,622.071,626.441,636.616,641.774,652.553,657.484,667.927]):
  x,y=atroad(t,8.553)
  z=soil.floor(x,y);height=r.uniform(5.842,7.452)
  a=section(R,t)[2]+pi/4
  ob=avenue.plant(x,y,height,r.uniform(3.517,4.208),a,31712+j,False,platform+'/玉兰大道',1,url)
  avenue.sling(b,x,y,z,1.312,.065,a,1.264,4,1)
  turfpatch(b,x,y,.621,r)
 register(b,'玉兰大道 · 支撑脚',platform,'用分层的高干玉兰补回窗前树列，支脚分别落在坡面',7,{'参考':labref})
 q=Frame(*atroad(670.17,7.79),soil.floor(*atroad(670.17,7.79)),section(R,670.17)[2]+pi*.5+.089)
 import verge
 b=Mesh();verge.metal(b,mark)
 q.put(b,'玉兰大道 · 铭牌',platform,bevel=.0031,info={'参考':url})
 rec.take('依照转角近照刻出“玉兰大道”四字、花枝和斜面铭牌',7)
 # Mixed purple, soft pink and white perennials among the green hedges.
 f0=Variants('玉兰大道 · 花境',platform+'/转角花境',4,lambda b,r,k:us.buttercup(b,r,k,'针蓝'if k!=3 else'粉花',1))
 f1=Variants('玉兰大道 · 串蓝',platform+'/转角花境',3,lambda b,r,k:meadow.salvia(b,r,k,1))
 f2=Variants('玉兰大道 · 玉簪',platform+'/转角花境',3,lambda b,r,k:meadow.hosta(b,r,k,0))
 for dx in range(-8,9):
  for dy in range(-4,8):
   p=(dx*.332+r.uniform(-.081,.061),dy*.331+r.uniform(-.044,.046))
   x,y=q.xy(*p)
   if abs(p[0])<.603 and abs(p[1])<.531 or walkpg.contains(Point(x,y)) or R.distance(Point(x,y))<6.155:continue
   if hypot(*p)>2.827 or p[1]<-1.739 or p[1]>1.967:continue
   z=soil.floor(x,y)
   ob=r.choice([f0,f0,f0,f1,f2]).put((x,y,z-.016),r.uniform(-pi,pi),r.uniform(.698,.971))
 b=Mesh()
 from hedgeball import shrub
 for j,t in enumerate([662.617,665.29,667.381,669.798]):
  x,y=atroad(t,11.519)
  shrub(platform+'/北转角树组',(x,y,soil.floor(x,y)-.037),(2.031,2.004,1.559),('暖'if j%2 else'青'),0,0,j*1.663)
 rec.take('在铭牌根部布置成片紫、粉花，后方补齐球形灌木',6)
 verge.endplant()
 pg=(edgepoly(611.,671.874,6.05,17.851)-bunion.buffer(1.152)-walkpg).buffer(.0)
 a=gs.blanket(pg,platform+'/花坛草地',31459,1.203,.688,1,.88)
 print('TRELLIS',len(art.items),art.nr,'FLOWER',f0.nr,f1.nr,f2.nr,a.nr,'HEDGE METRES',count['黄杨延米'],flush=True)
 rec.take('沿着新植树补上窗下草地',6,True,True)
 constrain(edgepoly(506.,672.34,5.865,18.649)-roadpg)
def trellis():
 boardwalk()
 windows()

