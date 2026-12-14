"""West service yard, small car park, bicycle bays and courtyard approach.
Outline alignment based on the campus drawing and completion photographs.
Stock vehicles are shared instances, no textures or images on license plates."""
from bcgarden import *
from shapely import affinity
import lanes,streetcars,mobility
from valley import curve
import math
road='停车与通行'
postplan='https://gach.dlut.edu.cn/info/1077/8494.htm'
bx=Frame(-73.346,43.751,.0,.66)
lot=rounded(Polygon([(5.358,1.1),(5.358,21.11),(14.577,21.11),(23.748,14.223),(21.769,2.004),(14.997,1.116)]),1.681)
# The car park runs alongside the existing wall. An oblique planting strip
# separates the two kinds of parking, with a few stone breaks for access.
curve0=[(24.087,-.813),(24.497,1.536),(24.687,6.376),(24.198,11.569),(23.776,13.837),(22.196,16.367),(19.968,18.583),(17.34,20.457)]
bankpath=LineString(curve0)
br=.5
for i in range(6):br*=37.5/bankpath.buffer(br,quad_segs=5).area
bankyard=bankpath.buffer(br,quad_segs=5)
westcourt=bx.pg(box(-5.297,-27.793,5.27,26.072))
lane=bx.pg(lot)
bank=bx.pg(bankyard)
postpos=bx.pg(box(5.72,-5.631,21.451,-.148))
forming=lane.intersection(bank)
def lotyard():
 rec.chapter('伯川 · 西侧小院','WEST COURT',Q.xyz(-66.834,44.176,2.846),66.657,31,-37,56,7,.218)
 r=Random(83915);b=Mesh()
 # Long, low building with a deep verge, smooth top and red membrane
 # between the two greyer blocks in the overhead image.
 for i,(u,v,ht,roof) in enumerate([(-27.115,-14.621,4.168,'zinc'),(-14.617,6.779,3.934,'tilered'),(6.79,25.612,4.132,'roof')]):
  if roof=='tilered':roof='tileSienna'
  d=v-u;y=(u+v)*.5;w=10.053
  b.block(0.,y,-1.103,w,d,ht+1.097,'eastWall')
  b.block(0.,y,-.418,w+.071,d+.042,.871,marble)
  b.block(0.,y,ht-.087,w+.716,d+.026,.159,sill)
  b.block(.016,y,ht+.047,w+.539,d-.018,.086,roof)
  b.block(5.259,y,ht-.184,.158,d,.291,iron)
  for j in range(9):b.block((j-4)*1.225,y,ht+.129,.021,d-.073,.027,sill)
  n=round(d/3.073)
  for j in range(n):
   yy=u+(j+.5)*d/n
   if (j==1 or j==n-2) and i!=0:
    b.block(5.002,yy,h-.041,.197,1.753,2.489,gap)
    b.block(5.127,yy,2.652,1.167,2.356,.131,iron)
    for k in [-1,1]:
     b.block(5.082,yy+.41*k,h,.057,.794,2.391,'伯川窗3')
     b.cyl(5.216,yy+.079*k,h+.837,.013,.391,extr,7)
   else:
    b.block(5.017,yy,1.292,.15,1.613,1.351,white)
    b.block(5.086,yy,1.361,.081,1.491,1.223,'伯川窗2'if j%2 else'伯川窗4')
    b.block(5.093,yy,1.29,.287,1.751,.104,sill)
    for p in [-1,1]:b.block(5.127,yy+.258*p,1.381,.045,.047,1.206,extr)
  for j in (-1,1):
   yy=y+j*(d*.5-.432)
   b.cyl(5.105,yy,.043,.053,ht-.113,extr,9)
   b.block(5.074,yy,3.396,.233,.167,.072,marble)
 b.block(0.,26.818,.0,9.445,2.531,3.317,inside)
 b.block(0.,26.959,3.23,9.774,2.741,.197,iron)
 place(b,0,bx.x,bx.y,0,bx.a)
 ob=send(b,'低层用房 · 三段平屋顶','按俯视图复原沿凌水路斜放的三个屋面，给侧墙加挑檐、窗组和落水管',road,postplan)
 b=Mesh()
 # Projected footprint is approximate. Preserve the separation to the road
 # and do not raise the surface under the green island.
 hard=unary_union([lane,postpos,bx.pg(box(4.996,-25.667,11.733,20.883)),bx.pg(box(10.118,-13.687,22.067,8.619)),bx.pg(box(15.377,-4.88,30.35,14.376)),box(-78.031,53.177,-43.881,72.925),box(-63.072,34.811,-41.372,64.226)])
 hard=hard-westcourt-bank
 hard=hard-box(-161.,72.922,0.,91.)
 hard=hard-box(-45.419,47.072,-26.293,78.993)
 # Permeable 2:1 modules are turned in alternate two-brick panels.
 def band(i,j,x,y):return oldred+str((i*19+j*23+r.randrange(8))%10)
 tessellate(b,hard,h,.421,.21,band,(bx.x,bx.y),bx.a,detail=0,stagger=.5,grout='灰芯砖',pitch=.0097,seed=32493)
 for j in range(6):
  x,y=bx.xy(7.981,2.629+j*2.755)
  b.block(x,y,h-.004,5.192,.083,.017,'米灰砖',bx.a)
 for j in range(5):
  x,y=bx.xy(17.729,2.629+j*2.755)
  b.block(x,y,h-.004,5.192,.083,.017,'米灰砖',bx.a)
 ob=send(b,'西侧停车和过道 · 透水铺地','沿老建筑排布透水砖，给车位和人行道留出不同方向的分格',road,photo_lot)
 ob['改造区域设计参考']='约 300 m²';ob['模拟车位范围 m²']=round(lot.area,3)
 b=Mesh()
 bed(b,bank,.273,'midsoil',white,.316,.142)
 for t in [2.437,2.897,3.357,bankpath.length-2.11,bankpath.length-2.535,bankpath.length-2.96]:
  x,y,a=section(bankpath,t);u,v=bx.xy(x,y)
  b.block(u,v,h,.412,br*2-.055,.177,stone,bx.a+a,top=white)
 ob=send(b,'三十七平方米弧形绿篱','根据施工照片，铺一条顺着停车区转折的绿带，用浅色汀步穿过黄杨',road,photo_lot)
 ob['绿带投影 m²']=round(bank.area,3)
 for i in range(2):
  off=(-1 if i==0 else 1)*.291
  for j,(u,v) in enumerate([(.089,2.139),(3.728,bankpath.length-3.341),(bankpath.length-1.786,bankpath.length-.103)]):
   pt=[]
   for dd in np.linspace(u,v,max(3,round((v-u)/.468))):
    x,y,a=section(bankpath,dd);pt.append(bx.xy(*move2(x,y,a,0,off)))
   hedgerow.row(Q,fol+'/小叶黄杨',LineString(pt),.225,.497,.528,'常青',0,3674+i*3+j,.714)
 rec.take('依次在三段绿带中栽两排小叶黄杨，在汀步前后留出断口',6)
 for n,(x,y,k,c,f)in enumerate([
 (8.04,4.01,0,'pearlpaint',0),(8.046,6.747,1,'greypaint',1),
 (8.048,12.221,0,'blackpaint',0),(8.041,14.943,2,'wintergrey',1),
 (17.701,4.079,0,'pearlpaint',1),(17.739,9.509,1,'blackpaint',1),(17.756,12.272,0,'bluepaint',0)]):
  u,v=bx.xy(x,y)
  pos=Frame(*Q.xyz(u,v,h),Q.a+bx.a+pi*.5+f*pi)
  streetcars.setcar(pos,k,G+'/'+road+'/西院停靠',c,1)
 rec.take('使用同一组车身和轮胎原型，按停车线校准轴向和胎面高度',7)
 exclude(Q,hard.union(westcourt).union(bank).buffer(.779))
 print('BOLOT',round(lot.area,3),round(bank.area,3),round(br,4),round(bankpath.length,3),flush=True)
 rec.take('沿凌水路检查西院出入口与花坛边缘',6,True,True)
def bikewalk():
 rec.chapter('伯川 · 书阳路一侧','BICYCLE COURT',Q.xyz(.046,63.665,3.891),117.488,23,117,-43,6,.194)
 r=Random(4882);b=Mesh();g=G+'/'+road
 big=box(-45.516,49.418,45.623,75.526)-bcsite.buffer(.012,join_style=2)
 big=big-box(-13.223,42.,13.219,a5+.034)
 big=big-box(-45.519,49.402,26.775,49.793)
 big=big-(front|lowerflower|eastbulb)
 big=big|box(-13.124,68.37,13.124,75.75)
 # The previous landscape projects the building masses to their walls.
 wall=box(-45.419,47.096,-29.517,49.851)
 big=(big|wall|box(-46.581,22.389,-29.55,49.678))-bcsite
 beds=[]
 for d in [-1,1]:
  m=rounded(box(d*14.614,72.495,d*40.742,74.769),1.014)
  beds.append(m);big=big-m
 # Taper onto the road camber. At the northern edge it follows the
 # world mesh to within 12 mm, staying flush with the bike markings.
 def dy(xx,yy):
  w=np.clip((yy-71.826)/3.353,0,1)
  return w*(.012+np.array([floor0(x,y)if y>71.82 else 0. for x,y in zip(xx,yy)])-h)
 tessellate(b,big,h,.424,.278,tile+'4',detail=1,stagger=.5,grout='灰芯砖')
 patchheight(b,0,dy)
 ob=send(b,'透水砖 · 北廊到车道','让后门步道随书阳路横坡缓降，在两组车位之间留出步行区',road,postplan)
 b=Mesh()
 # Beneath the bridge there is an open level floor.
 tessellate(b,box(-13.084,42.183,13.084,68.371),.143,.822,.822,'grainlight',detail=1,grout='灰芯砖')
 for j in range(6):
  y=43.941+4.134*j
  b.block(0.,y,.138,26.134,.119,.006,slate)
 for x in [-11.088,-8.672,8.672,11.088]:
  b.block(x,55.146,.138,.116,26.172,.007,slate)
 for i,d in enumerate([-1,1]):
  bed(b,beds[i],.337,'midsoil',white,.371,.149)
  x=27.622*d
  for y in [70.317,72.339]:
   b.block(x,y,h-.01,25.919,.081,.019,'米灰砖')
  for j in range(11):b.block(x+(j-5)*2.594,71.343,h-.005,.071,2.037,.016,'米灰砖')
  for j in range(6):
   xx=x+(j-2.5)*4.817
   b.block(xx,71.989,h,3.928,.11,.102,darkcap)
   for t in range(6):
    xx2=xx+(t-2.5)*.624
    for d0 in [-1,1]:
     u=xx2+d0*.071
     b.tube((u,71.937,h+.046),(u,72.124,h+.326),.0166,extr,6)
     b.tube((u,72.124,h+.326),(u,72.21,h),.0166,extr,6)
 ob=send(b,'北廊与两列车位','参考校方布置图，在连廊两侧设置自行车停放线、停车器与修长花坛',road,postplan)
 cycle=mobility.cycle_bank(g+'/北廊自行车',5,True)
 for d in [-1,1]:
  x=d*27.622
  for j in [0,1,2,3,4,5]:
   xx=x+(j-2.5)*4.817
   for k in [0,1,2,3,4,5]:
    if r.random()>.487:continue
    xx2=xx+(k-2.5)*.624
    cycle.put(Q.xyz(xx2+(d*.037 if abs(xx2)<15.42 else .0),71.224,h),Q.a+pi*.5+r.uniform(-.073,.069),r.uniform(.917,1.047),r.randrange(5))
  hedgerow.run(Q,fol+'/北廊花池',x,73.647,.289,24.979,.687,.487,'嫩绿',0,0,573+d)
  for j in range(5):ball(x+(j-2)*4.798,73.691,.289,1.411,1.041,'青',j)
  rec.take('隔出临街自行车停放区，逐组放置车架与修剪低篱',5)
 rec.take('复查书阳路南侧从街道走入连廊的空间关系',6,True,True)

def westshade():
 rec.chapter('伯川 · 西侧庭荫','SHADE AT THE WEST WALL',Q.xyz(-42.167,25.244,6.114),106.13,35,-26,42,6,.218)
 r=Random(7861);g=G+'/'+road
 b=Mesh()
 pits=[]
 # Formal rectangular shaded court west of the reading wing.
 walk=unary_union([box(-56.438,21.451,-39.616,53.161),Polygon([(-54.696,12.828),(-46.351,6.818),(-40.711,6.814),(-41.196,22.748),(-55.724,27.713)])])
 yx=rounded(Polygon([(-47.147,21.184),(-53.613,23.933),(-52.354,13.074),(-48.675,10.821),(-46.417,14.276)]),1.341)
 garden=rounded(box(-51.329,28.394,-47.639,46.362),1.126)
 walk=walk-(front|box(-46.581,22.389,-29.55,49.678)|box(-62.916,34.807,-45.419,71.689)|lane|postpos|westcourt|bank)
 beds=[yx,garden]
 for j in range(5):
  p=Point(-38.415,8.471+j*7.221).buffer(1.015,quad_segs=9)
  # The trees drop into openings cut below the finished stone surface.
  pits.append(p)
 for i,p in enumerate(beds):
  bed(b,p,.291,'midsoil',stone,.356,.184)
  walk=walk-p
 for p in pits:
  bed(b,p,.221,'midsoil','青灰石',.339,.172)
 tessellate(b,walk,h,.412,.211,oldred+'2',detail=0,stagger=.5,grout=slate,pitch=.007)
 send(b,'西侧庭院树池','依据绿化带方向收短转弯铺装，在通道两侧排布树池',road,photo_lot)
 for j,p in enumerate(pits):
  x,y=p.centroid.coords[0]
  plant(x,y,r.choice(['plane','ginkgo']),r.uniform(11.245,14.754),r.uniform(6.538,8.12),0,r,.173,j%4,road,photo_lot)
 for i,(x,y)in enumerate([(-50.078,16.028),(-49.871,21.13),(-49.612,31.192),(-49.241,37.98),(-49.758,44.381)]):
  plant(x,y,'redmaple'if i in [0,2]else'broad',r.uniform(6.916,10.196),r.uniform(4.334,6.123),1,r,.243,i%3,road,photo_lot)
 for j in range(7):
  x=-50.534;y=30.084+2.34*j
  ball(x,y,.243,1.398,.958,'青',j)
 rec.take('依停车坪照片加深墙边的树影，在入口外种红枫和阔叶树',6)
 # Vertical screen of dawn redwoods visible beyond the forecourt.
 for i in range(7):
  for k in range(3):
   x=-57.873+3.743*k-.617*i+r.uniform(-.63,.64)
   y=-8.88+4.671*i+r.uniform(-.534,.627)
   p=Point(x,y)
   if front.distance(p)<.77 or site_data.roadpg.distance(Point(Q.xy(x,y)))<1.47 or westcourt.distance(p)<.97:continue
   if yx.distance(p)<1.3 or walk.distance(p)<1.01 or any(dist((x,y),v)<1.97 for v in placed):continue
   plant(x,y,'fir'if i%3!=0 else 'plane',r.uniform(10.681,16.351),r.uniform(3.312,6.656),0,r)
 rec.take('沿凌水路与广场之间种植两层背景树',6)
 # Approach at the south end of the pool. Three levels step down to the
 # natural grade. The remaining south bank is continuous with the lawn.
 b=Mesh()
 b.block(0.,-41.317,-.696,30.469,.269,.724,marble)
 for i in range(3):
  z=h-(i+1)*.15
  y=-41.44-(i+1)*.362
  b.block(0.,y+.181,-.726,21.268,.366,z+.707,stone)
  nose(b,(-10.643,y),(10.643,y),z,.362,i,r,.15)
 for d in [-1,1]:
  x=d*12.964
  b.block(x,-41.884,-.778,4.624,1.09,1.043,'concrete')
  b.block(x,-41.884,.249,4.667,1.197,.079,'阶石3')
  b.block(x,-41.916,.301,4.482,1.008,.591,'midsoil')
  for k in [-1,1]:
   b.block(x,-41.914+k*.522,.309,4.631,.116,.635,stone)
   b.block(x,-41.914+k*.526,.902,4.671,.163,.096,'阶石4')
   b.block(x+k*2.242,-41.914,.31,.136,1.033,.621,stone)
  hedgerow.run(Q,fol+'/南池挡土花槽',x,-41.894,.892,4.293,.829,.537,'常青',0,0,719+d)
 send(b,'反射池南沿及下行步道','从水池南端降下三级，衔接水杉林坡地，给台基两侧留整齐花槽',road,poolpic)
 b=Mesh();a=-42.528
 # Set the first row exactly flush with the lowest tread. The gently curved
 # paths disperse downhill into the fir grove and join the old footway.
 startz=h-.45
 def ta(x,y):
  t=min(1,max(0,(a-y)/3.39));t=t*t*(3.-2.*t)
  return startz*(1.-t)+(floor0(x,y)+.02)*t
 apron=Polygon([(-10.647,-42.517),(10.646,-42.517),(10.647,-43.541),(5.321,-45.119),(2.872,-45.249),(2.741,-53.101),(-2.769,-53.101),(-2.89,-45.249),(-5.417,-45.14),(-10.647,-43.541)])
 tessellate(b,apron,.0,.491,.337,'graincream',detail=1,stagger=.5,grout=slate,pitch=.007)
 patchheight(b,0,lambda x,y:np.array([ta(u,v)for u,v in zip(x,y)]))
 send(b,'石阶至林带','让树荫下的石板路衔接地形，逐顶点落到缓坡上',road,ref)
 rec.take('从凌水路方向复核通行、硬铺地和周边树冠',6,True,True)
def bcyard():
 lotyard();bikewalk();westshade()

