"""Pocket garden below the School of Naval Architecture. Coordinates in metres.
The long seats and tables face downhill toward Lingshui Lake, with the two
levels held apart by a battered, stone-faced wall. Photo H1/33, 37 and 38.
"""
from xiuqi import *
import understory as us
from finishes import aggregate
from masonry import solid_xz
from scipy.spatial import Voronoi
from shapely.geometry import MultiPoint
from shapely import voronoi_polygons
from architecture import sign
from hardscape import bench
qp=Frame(-37.564,10.787,8.593,-1.4012)
upper=qp.pg(box(-14.527,.0,12.053,2.498))
lookout=qp.pg(box(-14.644,-.234,12.126,.256))
eastlimit=LineString([(-29.13,-21.82),(-30.,3.4),(-30.97,32.75),(-21.811,35.69)]).buffer(1.818,cap_style=2)
garden=(Polygon([(-40.24,-22.179),(-43.129,-3.607),(-47.914,31.804),(-33.298,33.628),(-31.449,26.433),(-29.613,-22.294)])-roadpg.buffer(2.421)).buffer(.0)
sg=smallpark
plants=sg+'/窗前乔灌木'
swall=sg+'/毛石墙与座席'
def rubble(b,q,w,depth,lo,hi,seed=2808,rt=.282):
 # Voronoi cells on the vertical face; each has a mortar reveal and its own
 # irregular projected edge. Coping is tiled independently around corners.
 r=Random(seed)
 start=len(b.v)
 b.block(0.,0,lo,w,depth,hi-lo-.083,'树阵 · 黄缝')
 rect0=box(-w/2,lo+.012,w/2,hi-.105)
 pts=[]
 for j,z in enumerate(np.arange(lo+.015,hi-.045,rt*.731)):
  for x in np.arange(-w/2-.174,w/2+.511,rt*1.238):
   pts.append((x+r.uniform(-.143,.142)+.153*(j%2),z+r.uniform(-.077,.076)))
 cells=voronoi_polygons(MultiPoint(pts),extend_to=rect0)
 for piece in cells.geoms:
  p=(piece&rect0).buffer(-.011,join_style='mitre').buffer(.006,quad_segs=1)
  if p.is_empty or p.area<.0014:continue
  for sgn in (-1,1):
   a=r.choice([0,1,1,2,3,4,5])
   offset1=r.uniform(.043,.089)
   ii=len(b.v)
   solid_xz(b,p,-depth*.497-offset1 if sgn<0 else depth*.492-.013,offset1+.019,'树阵 · 砌石'+str(a))
   # A small fraction of the face is rough-hewn, without non-planar n-gons.
   for j in range(ii,len(b.v)):
    x,y,z=b.v[j]
    if sgn*y<depth*.51:continue
    y+=sgn*(.013*sin(13.941*x+27.831*z)+.0048*cos(26.673*x-16.151*z))
    b.v[j]=(x,y,z)
   count['碎拼石']+=1
 n=round(w/.322)
 for j in range(n):
  u=(j-(n-1)*.5)*w/n
  b.block(u,.0,hi-.114,w/n-.012,depth+.123,.114,'树阵 · 砌石'+str(r.randrange(6)))
 place(b,start,q.x,q.y,q.z,q.a)
def cboards(b,q,n0,n1,p0,p1,z0,r):
 # Window-side deck. Every board extends over four stringers on piers.
 width=(p1-p0);h=(n1-n0)
 az=(n0+n1)/2;ac=(p0+p1)/2
 st=len(b.v)
 for v in np.linspace(p0+.102,p1-.113,4):
  b.block(az,v,z0-.198,h,.108,.149,'timber')
  for u in np.linspace(n0+.178,n1-.194,17):
   z=soil.floor(*q.xy(u,v))-q.z-.219
   if z>z0-.187:continue
   b.block(u,v,z,.174,.18,z0-.172-z,'树阵 · 基础',0,'silver')
 b.block(az,ac,z0-.064,h,width,.013,'树阵 · 竖缝')
 n=round(h/.142);pitch=h/n
 for j in range(n):
  u=az+(j-(n-1)/2)*pitch
  b.block(u,ac,z0-.057,pitch-.0054,width,.057,r.choice(['deck_1','deck_2','deck_3','树阵 · 卡位']))
  for v in (p0+.072,p1-.072):
   for dx in (-.032,.032):b.cyl(u+dx,v,z0-.0008,.0037,.0011,rb.AL,7)
 count['口袋公园铺板']+=n
 for v in (p0+.031,p1-.031):b.block(az,v,z0-.231,h,.053,.219,'树阵 · 卡位')
 for x in (n0+.022,n1-.022):b.block(x,ac,z0-.265,.064,width,.219,'树阵 · 卡位')
 place(b,st,q.x,q.y,q.z,q.a)
def retain():
 hcolors()
 r=Random(56211)
 rec.chapter('船舶楼西园 · 高差','STONE TERRACE',qp.xyz(-.33,.314,1.45),33.924,27,-145,23,5,.21)
 b=Mesh()
 u0,u1=-14.527,12.053
 q=Frame(*qp.xyz((u0+u1)*.5,.0,0.),qp.a)
 rubble(b,q,u1-u0,.364,-1.392,.517)
 # Earthen fill with the high side faced below the level of the boards.
 st=len(b.v)
 b.block((u0+u1)*.5,1.311,-.971,u1-u0,2.292,.744,'树阵 · 基础',0,'树阵 · 土')
 place(b,st,qp.x,qp.y,qp.z,qp.a)
 for sgn,u in [(-1,u0),(1,u1)]:
  q=Frame(*qp.xyz(u,1.336,0.),qp.a+pi/2)
  rubble(b,q,2.276,.311,-1.167,-.041,1974+sgn)
 register(b,'船西园 · 毛石砌墙',swall,'让临湖一侧降低，把挡墙外皮分割成不规则毛石，压顶单独砌筑',8,{'参考':url,'布置依据':'按修齐路改造航拍和临湖近照估算'})
 b=Mesh();cboards(b,qp,u0,u1,.214,2.514,.0,r)
 register(b,'船西园 · 卡座木地面',swall,'在墙后留出木平台，从横向支架排到每块面板的螺钉',7)
 b=Mesh()
 tbs=Variants('临湖 · 小圆桌',swall,1,rb.cafe)
 stools=Variants('临湖 · 弧靠背高椅',swall,1,rb.stools)
 for k in range(5):
  x=-11.367+5.071*k
  y=1.067
  obj=tbs.put(qp.xyz(x,y,.0),qp.a);obj['资料参考']=url;obj['临湖卡座']=k+1
  for sg0 in (-1,1):
   dx=x+sg0*.658
   ob=stools.put(qp.xyz(dx,y+.133,.002),qp.a-sg0*1.182)
   ob['临湖卡座']=k+1
  if k==1:rec.take('给高脚凳加脚踏横梁，校正桌面与弧形靠背的高差',6)
 rec.take('在石墙背后沿湖摆齐五组黑色休闲卡座',7)
 constrain(upper.union(lookout))
def gardenfloor():
 a=LineString([(-43.612,-12.888),(-36.58,-12.833),(-33.264,-12.451)]).buffer(2.143,cap_style=2)
 c=LineString([(-35.743,-21.67),(-35.839,-12.76),(-34.815,-1.022),(-39.044,25.613),(-39.89,32.408)])
 path=c.buffer(.613,cap_style=2,join_style=2)
 rear=qp.pg(box(-14.896,2.452,12.04,3.607))
 left=LineString([(-46.86,22.213),(-42.087,22.38),(-41.471,26.821),(-38.317,26.641)])
 cross=left.buffer(1.09,cap_style=2,join_style=2)
 # Retain room for the garden wall and the exact footprint of the platform.
 main=unary_union([a,box(-38.812,-16.806,-34.046,-9.634),box(-36.587,-15.966,-28.785,-11.28),box(-37.866,-12.252,-34.032,-7.431)])
 ends=qp.pg(box(-16.593,.015,-14.57,3.716)).union(qp.pg(box(12.093,.057,14.045,3.769)))
 walk=(unary_union([path,rear,cross,ends,main])-upper.buffer(.014)-lookout.buffer(.017)-roadpg.buffer(.016)).buffer(.0)
 return walk,main
def bays():
 walk,main=gardenfloor()
 r=Random(421367)
 base=main.intersection(walk);b=Mesh()
 # Terrain remains the reference at both ends of the walk.
 grout(b,walk,.058,'jointpale')
 st=len(b.v)
 tessellate(b,base,.075,.567,.442,['grainlight','grainlight','grainpale' if 'grainpale0'in mats else 'grainwarm'],a=.021,detail=1,stagger=.5,base=False,pitch=.008)
 tessellate(b,walk-base,.075,.599,.649,['grainlight','grainwarm'],a=.0698,detail=1,stagger=0,base=False,pitch=.012)
 adapt(b,st)
 register(b,'船西园 · 休息亭坪与步石',sg,'对照航拍，沿路口和花境边缘接上浅色石板步道',6,{'参考':url})
 b=Mesh()
 for y in (-18.731,-5.361):
  q=Frame(-32.842,y,8.5,-1.557)
  rubble(b,q,6.81,.312,-.441,.718,2848+round(y),.248)
 register(b,'船西园 · 南入口矮墙',sg,'在林下铺地两边延伸矮墙，回转处保留通道',6)
 b=Mesh()
 for j,(x,y,a)in enumerate([(-34.518,-15.834,-pi*.5),(-34.49,-10.106,-pi*.5),(-40.91,-11.282,.0)]):
  z=max(soil.floor(*move2(x,y,a,dx,0))for dx in (-.761,.761))+.081
  bench(b,x,y,z,a,2.047,'树阵 · 暖面',True,'树阵 · 排水')
  for sgn in (-1,1):
   u,v=move2(x,y,a,.696*sgn,0)
   b.block(u,v,z-.22,.161,.574,.221,'树阵 · 基础',a)
 register(b,'船西园 · 三座休闲椅',sg,'在南侧休息区靠墙安置三把带靠背的长椅',6,{'照片':url})
 rec.chapter('船西园 · 书型椅','READING GARDEN',(-39.622,2.51,10.125),51.,27,-131,21,5,.22)
 qs=[]
 for x,y,a in [(-38.495,-19.361,-pi/2+.052),(-40.194,-5.849,-pi/2+.052),(-42.123,13.581,-pi/2+.171),(-43.865,29.374,-pi/2+.174)]:
  z=max(soil.floor(*move2(x,y,a,dx,dy))for dx in (-1.166,1.166)for dy in (.336,-.209))+.014
  qs.append(Frame(x,y,z,a))
 seatset(qs,'船舶楼西园')
 constrain(walk);handwalk(eye,walk)
 return walk,qs
def cafes():
 retain();bays()


def shade(walk,qs):
 r=Random(27814)
 # Maintained columnar clusters line the upper side of the platform. Large
 # specimens have a padded cross-braced green frame, as in the 2025 photos.
 rec.chapter('保留的银杏、黑松与花境','POCKET GARDEN',(-38.,5.07,9.62),62.67,35,-138,34,6,.258)
 exclude0=unary_union([walk.buffer(.187),upper,lookout,*[q.pg(box(-1.31,-.792,1.351,.573))for q in qs],box(-33.282,-22.124,-32.425,-15.257),box(-33.284,-8.801,-32.371,-1.92)])
 grown=[]
 wooded=Polygon([(-48.,36.93),(-48.33,28.431),(-40.755,-24.791),(-28.682,-22.566),(-29.181,28.92),(-31.082,34.255)])
 nursery=gs.Bed(wooded,plants,exclude0,.0,.266)
 b=Mesh()
 for i,(u,v,h,w,kind)in enumerate([(-14.351,4.482,10.772,5.389,'ginkgo'),(-9.173,4.831,10.318,5.362,'ginkgo'),(-4.121,4.95,9.931,5.24,'pine'),(1.207,4.783,11.729,6.021,'ginkgo'),(5.89,4.581,9.923,6.322,'pine'),(11.672,4.338,12.149,5.213,'ginkgo'),(17.247,3.51,10.821,5.446,'plane'),(19.119,1.936,9.82,5.32,'pine'),(30.126,1.382,11.183,5.992,'ginkgo'),(-18.346,5.697,8.957,5.053,'ginkgo'),(-5.316,8.846,9.861,5.289,'pine'),(-10.126,9.453,9.778,5.064,'broad')]):
  x,y=qp.xy(u,v)
  ob=nursery.tree(x,y,kind,h,w,1 if i!=0 else 2,road=.733,group='背湖侧',info=url)
  if not ob:continue
  z=soil.floor(x,y)
  grown.append((x,y,z+.036))
  turfpatch(b,x,y,.586,r)
  if v<5.123:
   # Two rigid arms at right angles to the connected spines. Expand the
   # collars to fit the actual trunk radius instead of cutting through the tree.
   rad=.172 if kind=='ginkgo' else .235
   b.cyl(x,y,z+1.662,rad,.236,'护树 · 墨绿',14)
   for a in [qp.a,qp.a+pi/2]:
    for sg0 in (-1,1):
     xx,yy=move2(x,y,a,sg0*1.166,0)
     b.tube((x,y,z+1.801),(xx,yy,soil.floor(xx,yy)-.14),.027,'护树 · 墨绿',7)
   if len(grown)>1 and dist(grown[-2],grown[-1])<6.4:
    x0,y0,z0=grown[-2]
    b.tube((x,y,z+1.77),(x0,y0,z0+1.734),.032,'护树 · 墨绿',8)
 register(b,'船西园 · 林下拉杆',sg,'将保留的银杏与黑松布置在石墙后，以深绿色拉杆联接树撑',6)
 b=Mesh()
 for j,(t,d,kind,h,wid)in enumerate([(438.358,7.752,'maple',6.794,4.794),(451.131,9.873,'broad',7.685,5.847),(459.617,8.243,'maple',8.143,6.19),(470.017,8.732,'ginkgo',9.892,4.516),(476.511,7.167,'ginkgo',8.616,4.71),(486.434,10.531,'ginkgo',10.922,6.141),(464.28,6.777,'crepe',5.366,3.231),(491.782,13.254,'ginkgo',11.613,6.984),(438.162,12.258,'plane',10.272,5.614),(447.814,13.583,'pine',9.279,6.1)]):
  x,y=atroad(t,d)
  if min(hypot(x-q.x,y-q.y)for q in qs)<1.945:continue
  ob=nursery.tree(x,y,kind,h,wid,1,road=2.481,group='临湖侧',info=url)
  if ob:
   turfpatch(b,x,y,.521,r)
   grown.append((x,y,soil.floor(x,y)))
 register(b,'船西园 · 向湖乔木',sg,'降低前排的冠幅，留出处处可见水面的空档',5)
 clips=Clipset(plants+'/护坡','园地黄杨',2)
 for x,y,L,a,h in [(-39.871,-15.508,2.827,-.019,.631),(-39.361,-9.962,3.417,.018,.822),(-35.197,-8.96,2.121,-.083,.537),(-31.629,-18.939,3.492,pi/2,.61),(-41.781,-3.769,3.063,-1.522,.913)]:
  clips.put(eye,x,y,soil.floor,L,1.163,h,a,1)
 for u,s0 in [(-8.422,4.011),(-4.671,2.831),(4.117,4.577),(9.066,4.217)]:
  clips.put(eye,*qp.xy(u,-.739),soil.floor,s0,.847,.553,qp.a,1)
 rec.take('用矮黄杨隔开桌椅和花境，给出入口让出路幅',6)
 # Mass the flower border in broad irregular ribbons, rather than random pixels.
 groups=plants+'/花境'
 fac={
  '黄':Variants('花带 · 金鸡菊',groups,4,lambda b,r,k:us.buttercup(b,r,k,'金盏',0)),
  '白':Variants('花带 · 白晶菊',groups,3,lambda b,r,k:us.buttercup(b,r,k,'芬芳',0)),
  '紫':Variants('花带 · 蓝紫色宿根',groups,4,lambda b,r,k:meadow.salvia(b,r,k,0)),
  '玉':Variants('花带 · 玉簪',groups,3,lambda b,r,k:meadow.hosta(b,r,k,0)),
  '红':Variants('花带 · 粉花',groups,3,lambda b,r,k:us.buttercup(b,r,k,'粉花',0)),
 }
 def flower(x,y,c,sc=1.):
  p=Point(x,y)
  if not garden.buffer(1.37).contains(p)or exclude0.buffer(.098).intersects(p) or min(hypot(g[0]-x,g[1]-y)for g in grown)<.461:return
  if walkpg.distance(p)<.056:return
  z,n=soil.hit(x,y);yaw=r.uniform(-pi,pi)
  o=fac[c].put((x,y,z-.028),yaw,r.uniform(.816,1.081)*sc)
  soil.hillslope(o,n,yaw,.47)
 for j,t in enumerate(np.arange(-9.874,11.982,.337)):
  for k in range(5):
   v=-1.05-k*.336-.446*sin(.368*t)
   x,y=qp.xy(t+r.uniform(-.039,.061),v+r.uniform(-.093,.083))
   flower(x,y,'黄紫白白黄'[k] if t<1.54 else '黄黄白紫紫'[k])
 for j,u in enumerate(np.arange(-14.943,12.486,.396)):
  x,y=qp.xy(u,r.uniform(4.041,4.41))
  flower(x,y,'玉'if j%14<8 else'黄')
 rec.take('沿石墙用白、黄和浅紫花序连成曲线',6)
 for x,y,col,ra in [(-42.614,-17.91,'黄',1.611),(-31.437,-20.491,'黄',.976),(-39.74,-8.472,'白',1.345),(-38.472,-18.782,'红',1.326),(-44.239,18.125,'红',1.274),(-42.861,20.269,'黄',1.228),(-41.341,26.817,'玉',1.871),(-34.566,-6.264,'黄',1.426),(-37.62,-2.649,'紫',1.339)]:
  for n in range(int(21*ra*ra)):
   a=2.399*n;d=sqrt(r.random())*ra
   flower(x+d*cos(a),y+d*sin(a),col)
 b=Mesh()
 for x,y,w in [(-38.099,-16.846,1.362),(-38.642,-8.644,1.814),(-35.18,-19.825,1.14),(-39.08,-21.524,1.343),(-32.17,-4.325,1.352),(-31.22,-6.118,1.684),(-37.163,-3.273,1.369),(-42.582,11.71,1.181),(-44.461,16.046,1.079),(-40.174,17.996,1.169),(-39.386,29.297,1.513),(-40.952,2.849,1.43)]:
  if exclude0.distance(Point(x,y))<.382:continue
  clipped_shrub(b,x,y,soil.floor(x,y)-.047,w,w*r.uniform(.878,1.118),w*r.uniform(.678,.94),r.choice([['darkleaf'],['leaf']]),r,1)
 register(b,'船西园 · 入口造型球',sg,'把路口的高低球形灌木逐株放在路缘内侧',6)
 carpet=gs.blanket(garden-exclude0.buffer(.151),plants+'/林下草坪',67191,.981,.865,0,.756)
 constrain(garden)
 print('GARDEN',len(grown),{k:v.nr for k,v in fac.items()},carpet.nr,flush=True)
 rec.take('补齐缓坡上的玉簪和林下草地',7,True,True)
def bookpark():
 retain()
 walk,qs=bays();shade(walk,qs)


def road():
 import lanes
 lanes.coat();hcolors()
 rec.chapter('修齐路慢行系统','XIUQI ROAD',(-44.68,8.11,8.263),114.6,46,-118,19,6,.257)
 b=Mesh()
 # East–west lanes in the photograph flank the two short ends of the garden.
 side1=curve([(-46.046,-28.12),(-39.839,-27.397),(-30.201,-27.513),(-24.183,-27.691),(-20.289,-28.187)],.827)
 side2=curve([(-53.728,37.166),(-43.781,37.514),(-35.26,37.606),(-27.151,36.374),(-21.791,37.973)],.773)
 cut0=unary_union([l.buffer(2.83,cap_style=2)for l in [side1,side2]])
 gardenwalk=gardenfloor()[0]
 # Pale, rounded kerbs join the side streets to the pocket garden and mark
 # two short return radii. The fill is drawn over the existing graded TIN.
 for i,ln in enumerate([side1,side2]):
  patch=ln.buffer(2.821,cap_style=2)
  patch=patch-roadpg.buffer(-.233)
  grout(b,patch,.022,'asphalt',.136,.439)
  lanes.lined.append(('园路'+str(i),0.,ln.length,(-1,1)))
  lanes.crossing(b,section(ln,6.324),5.685,2.496,7,0.,0,2,.0,.035)
  lanes.cuboid(b,section(ln,8.712),0.,1.306,.334,2.453,ztop=.051)
  constrain(ln.buffer(3.093));handwalk(eye,patch)
 register(b,'修齐路 · 学院路口',sg,'对照航拍补入绿地两端的短路与过街横道',6)
 b=Mesh()
 lanes.marked(b,R,[(325.342,364.362),(374.961,425.274),(434.64,491.445),(499.873,606.415),(612.047,677.143)],7.184,k='1123482445')
 for t in (366.467,421.942,436.785,489.117,502.238,603.316,614.733,675.714):
  lanes.crossing(b,section(R,t),7.183,3.179,9,stop=int(t in (421.942,436.785,489.117,502.238,675.714)),lift=.007)
 lanes.letters(b,R,454.731,'礼让行人',pitch=2.771,invert=True)
 lanes.letters(b,R,475.536,'礼让行人',pitch=2.836)
 for j,t in enumerate([359.211,385.117,411.982,443.811,468.738,490.234,529.217,555.246,578.681,602.327,628.475,654.849]):
  p=atroad(t,.246 if j%2 else .893);lanes.lid(b,*p,.673)
 register(b,'修齐路 · 礼让行人',sg,'沿修齐路放样双侧黄线、排水口、井盖和白色道路文字',7,{'参照':url,'说明':'按照片推定标线与人行横道的位置、间距和部分朝向。'})
 # Coarse warm aggregate in the maintenance photographs. Long joints
 # run across the promenade at the paving slab spacing.
 for i,(lit,deep) in enumerate([('e5d6c3','745855'),('e4d4c7','83675a'),('e3d1bb','806359'),('d8c8ad','806c65')]):
  aggregate('修齐路 · 露骨料'+str(i),lit,deep,.773)
 # East strip only; the running track and waterfront occupy the west.
 for j,(lo,hi,ang)in enumerate([(374.914,426.131,.305),(433.318,491.201,.092),(499.344,606.1,-.021),(612.681,672.136,-.15)]):
  b=Mesh()
  p=edgepoly(lo,hi,3.666,5.854,.972)
  clip=roadpg.union(cut0).buffer(.031)
  p=(p-clip-bunion.buffer(.4)-gardenwalk.buffer(.036)-plot().buffer(1.622)).buffer(.0)
  grout(b,p,.049,'树阵 · 黄缝',space=.589)
  st=len(b.v)
  tessellate(b,p,.063,1.047,.749,['修齐路 · 露骨料'+str(l)for l in range(4)],a=ang,detail=1,stagger=.0,pitch=.0058,base=False,seed=3047+j)
  adapt(b,st)
  register(b,'修齐路 · 东侧人行道 '+str(j+1),sg,['顺着玉兰林的外围转向，给书椅小径留出开口','绕过口袋公园两处入口，裁齐东侧步道砖','拉齐实验室一侧的路缘，与栈道平行过渡','用短砖处理海涵楼外微弯的步行道'][j],5)
  handwalk(eye,p)
 b=Mesh()
 for i,t in enumerate([351.125,376.431,403.499,438.619,464.64,487.113,513.212,542.673,572.573,599.397,631.115,659.641]):
  x,y=atroad(t,4.983 if t>515 else 5.962)
  a=section(R,t)[2]-pi
  lanes.pole(b,x,y,soil.floor(x,y)+(.071 if t>=513 else .0),a,7.043,banner=i%2==0,detail=1)
 register(b,'修齐路 · 白蓝路灯',sg,'按湖畔照片复用蓝白灯杆和弯臂，在路口控制退让',7,last=True)
def alley():
 hcolors()
 import lanes
 b=Mesh()
 rec.chapter('船舶楼 · 院路','COURTYARD LANE',(-26.11,2.175,11.227),55.4,25,-103,18,4,.283)
 ln=roads['544369555'][0]
 lane=ln.intersection(box(-30.1,-21.639,-24.1,33.349))
 if lane.geom_type!='LineString':lane=max(lines(lane),key=lambda p:p.length)
 lane=LineString(sorted(lane.coords,key=lambda p:p[1]))
 # Tie the raised apron on the building side into the lane with a bevel and an
 # entrance break. The ink line at the edge of the shot must not be a crack.
 edge0=LineString([(-24.024,-13.36),(-24.024,29.428)])
 for j in range(49):
  x,y,a=section(edge0,(j+.5)*edge0.length/49)
  b.block(x,y,8.271,.866,.197,.271,'树阵 · 路缘',a)
  b.beam((x-.162,y,8.504),(x+.141,y,8.58),.864,'树阵 · 收边',.059)
 # The west gutter follows the angle of the side street.
 lanes.edge(b,lane,.0,lane.length,2.791,.163,.115)
 for t in [5.27,19.61,34.87,47.142]:
  lanes.drain(b,section(lane,t),d=2.406)
  lanes.lid(b,*offset(lane,t+.84,-.577),.862)
 lanes.stripe(b,lane,.4,51.117,2.479,.075,'黄')
 register(b,'船西园 · 门前排水沟',sg,'调整学院正门坡口，在对侧接上铸铁排水井',6)
 p=lane.buffer(4.913,cap_style=2)-lane.buffer(2.844)
 p=p.intersection(box(-33.227,-19.336,-26.867,31.183))-roadpg.buffer(-.046)
 p=p-upper.buffer(.21)-gardenfloor()[0].buffer(.084)
 b=Mesh();grout(b,p,.064,'树阵 · 黄缝',.174,.576)
 st=len(b.v)
 tessellate(b,p,.073,.322,.161,['grainwarm','grainlight','grainwarm'],a=.033,stagger=.5,detail=1,pitch=.005,base=False)
 adapt(b,st)
 register(b,'船西园 · 学院对面步道',sg,'沿着学院一侧的弯道逐块铺设淡红与浅灰人行砖',5)
 handwalk(eye,p)
 # The external photo shows dense spruce, trees beside the road and a planted
 # setback to the left of the facade. Leave a clear sightline to the new canopy.
 b=Mesh()
 for i,(x,y,h,wid,k) in enumerate([(-16.189,-9.33,9.432,3.17,'cedar'),(-19.838,19.275,10.129,4.132,'cedar'),(-19.764,23.14,9.357,4.147,'cedar'),(-20.113,14.935,8.073,3.529,'ginkgo'),(-15.518,30.892,9.962,4.589,'pine'),(-13.424,31.061,8.277,3.683,'maple')]):
  if i<4:
   z=8.914
  else:
   z=soil.floor(x,y)
   b.cyl(x,y,z-.197,.744,.319,'stone',16)
   b.cyl(x,y,z+.081,.686,.063,'树阵 · 土',16)
   z+=.134
  ob=arbor.grow(x,y,z-.053,k,h,wid,72648+i,J+'/外沿乔木',i*1.472,1,(i+2)%2)
  ob['地表高程']=z
 register(b,'船舶 · 北侧花池',J,'将合影和航拍中的松树补在门廊两翼，留出学院字牌视线',5)
 b=Mesh()
 for j in range(19):
  x,y=-21.797,11.29+.634*j
  if j%4==0:b.cyl(x,y,8.564,.058,.718,'enamel',9)
 for v in (.0,.622):b.tube((-21.797,11.223,8.625+v),(-21.797,23.399,8.625+v),.023,'enamel',8)
 for j in range(5):
  x=-20.126+j*.624
  b.block(x,-2.471,8.545,.341,.412,.264,'树阵 · 砌石2')
  b.block(x,-2.471,8.783,.392,.467,.066,'树阵 · 砌石4')
  b.cyl(x,-2.469,8.832,.151,.049,'树阵 · 土',12)
 register(b,'船舶 · 维护栏与花钵',J,'沿北侧花池补回白色小栏，转角处放置方形花钵',5)
 planter=Variants('花钵 · 夏花',J+'/门前花卉',3,lambda b,r,k:us.buttercup(b,r,k,'粉花',1))
 for j in range(5):planter.put((-20.126+j*.624,-2.471,8.865),j*1.993,.8)
 rec.take('把花丛作为链接实例放入花钵',5,True,True)
def assembly():
 bookpark();road();alley()

