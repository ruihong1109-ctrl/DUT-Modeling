"""The three formal flower beds at the south end of the old campus axis,
stone margins, rose clumps and the barrier-free side approaches."""
from maincourt import *
import lanes
from botany import strand
from pointlibrary import SourceSet
from groundscatter import Spacing
def bloom(b,r,p,scale,red,near=False):
 # True cupped petals curl out over the dark throat. The petals in the outer
 # ring are broader, shorter and open further than those of the inner spiral.
 x,y,z=p
 for i in range(17 if near else 11):
  a=i*2.399+.091*r.random();s=i/(16 if near else 10)
  radius=(.0091+.033*s)*scale
  high=(.039-.023*s)*scale
  width=.718+.356*(1.-s)
  start=len(b.v)
  tint='月季瓣'+str(min(11,red+int(4*s)+r.randrange(2)))
  cols=7 if near else 3
  for j,(k,w) in enumerate([(0.,.163),(.28,.487),(.47,.965),(.814,1.),(1.,.799)]if near else[(0.,.318),(.467,1.),(1.,.96)]):
   for h in range(cols+1):
    side=(2.*h/cols-1.)
    theta=a+side*w*width
    spread=radius*(.31+.611*k**2+.077*(1.-side*side))
    height=high*sin(k*pi*.594)-.006*sin(theta)*s+.00211*cos(side*3.44)-.006*s*side*side
    b.v.append((x+spread*cos(theta),y+spread*sin(theta),z+height-.0035))
    if j*h:
     t=start+(j-1)*(cols+1)+h-1
     b.face([t,t+cols+1,t+cols+2,t+1],tint,True)
 for i in range(5):
  a=i*tau/5
  blade(b,x,y,z-.01,a,.0121,.028,.018,.013,'月季叶1',2)
def shoot(b,r,k,level):
 for i in range([7,9][level]):
  a=i*2.399+.11
  W=r.uniform(.146,.276);H=r.uniform(.301,.577)*(.827 if k in [4,6]else 1.)
  anchor=(.018*cos(a),.018*sin(a),-.054)
  first=meadow.pt(*anchor,a,.397*W,.013,.495*H)
  split=meadow.pt(*anchor,a,.871*W,-.023,.762*H)
  tip=meadow.pt(*anchor,a,W,.0,1.143*H)
  pts=[anchor,first,split,tip]
  strand(b,pts,[.006,.0048,.0037,.0021],'月季枝',5)
  for j in range(2,9):
   z0=j/3.21
   t=mid(pts[int(z0)],pts[int(z0)+1],z0%1)
   t1=a+j*2.39+r.uniform(-.18,.16)
   length=r.uniform(.073,.136)
   top=meadow.pt(*t,t1,length,0.,.043)
   b.tube(t,top,.0016,'月季枝',4,.00079)
   for side,rate in [(-1,.32),(1,.32),(-1,.711),(1,.711),(0,1.)]:
    q=mid(t,top,rate)
    leaf_tone='月季叶'+str(min(9,int(j*.54)+r.randrange(4)))
    if level:epiphyte(b,*q,t1+side*1.03,.031,.051,r.uniform(-.018,.044),leaf_tone,.013)
    else:blade(b,*q,t1+side*1.02,.0436,.066,r.uniform(.017,.056),.0221,leaf_tone,2)
  if i<(4 if level else 3)and k!=3:
   if not i and k in [2,8]:b.sphere(*tip,.0119,.0107,.02,'月季瓣3',6,4)
   else:bloom(b,r,tip,r.uniform(.792,1.331),[0,1,2,3,4,3,1,2,6][k%9],level)
def rosebeds():
 rec.chapter('弧形花床','FORMAL BORDERS',mq.xyz(.933,-108.174,1.213),53.531,36,-109,35,5,.333)
 if '月季叶0' not in mats:
  material('月季枝','634528',.587,.003,0,.198,33.,.0013)
  for k,colors in [('月季叶','152819 1c3623 313f18 3c511b 3d6022 4f7431 5e8134 78813a 848c48 8a9853'),
                   ('月季瓣','74091e 830a18 970c10 ae101d bc141e d21b21 e0242c ed343d f35256 f6777b f58e89 fdbd9d')]:
   for j,c in enumerate(colors.split()):arbor.foliage(k+str(j),c,.131)
 r=Random(6775);g=P+'/月季花床'
 lib=SourceSet('三辐花床 · 月季')
 # Build each reusable mesh only once, with nine distant and four border variants.
 for k in range(13):
  b=Mesh();shoot(b,Random(68956+k),k,int(k>=9))
  ob=b.emit('月季母株 %02d'%(k+1),g)
  me=ob.data;lib.append(me,'月季丛')
  # Geometry nodes consume the underlying mesh directly. No stray source objects.
  if tracking and pending and pending[-1][0]==ob:pending.pop()
  bpy.data.objects.remove(ob,do_unlink=True)
 for i,pg in enumerate(outergarden()):
  hedgerow.row(mq,g,LineString(pg.buffer(-.591).exterior.coords),.176,1.029,.695,'嫩绿',0,i*877,.732)
  sub=pg.buffer(-1.191);l,d,u,t=sub.bounds;layer=prep(sub)
  pts=[]
  for j,y in enumerate(np.arange(d,t,.467)):
   for x in np.arange(l+(j%2)*.213,u,.467):
    a0=x+r.uniform(-.053,.053);b0=y+r.uniform(-.051,.051)
    if not layer.contains(Point(a0,b0)):continue
    near=(b0<d+2.231 or (i==0 and abs(a0)<4.8 and b0<d+4.235))
    k=r.randint(9,12)if near else r.choice(([0,3,3,3,6,7]if not i else [0,1,1,2,3,4,5,6,7,8]))
    sc=r.uniform(.839,1.14)
    pts.append((mq.xyz(a0,b0,.176),k,r.random()*tau,(sc,sc,r.uniform(.689,1.017)if not i else r.uniform(.817,1.224))))
  ob=lib.stand(['中庭半圆','东侧弧形花床','西侧弧形花床'][i],g,pts)
  ob['参考']='https://sem.dlut.edu.cn/xyxin_wen/xyxin_wen/16.htm'
  ob['说明']='红色花丛按照片形态近似为月季。'
  print('ROSES',i,len(pts),flush=True)
  rec.take('在'+['半圆绿篱','东弧内圈','西弧内圈'][i]+'内错开花枝，保留石材圈边',5)
def groves():
 rec.chapter('两侧绿地和外侧通道','THE LANDSCAPED AXIS',mq.xyz(0,-73.323,3.29),99.417,29,-138,74,8,.293)
 r=Random(26257);z=.176
 plants=P+'/南段绿地'
 belt=boundary()
 hedgerow.row(mq,plants,LineString(belt.buffer(-.576).exterior.coords),z,.949,.911,'常青',0,847)
 for sd in [-1,1]:
  a=0 if sd<0 else 1
  for j in range(10):
   x=sd*(15.101+r.uniform(-.057,.177))
   y=-85.618+2.773*j
   hedgeball.shrub(plants,mq.xyz(x,y,z),(2.41,2.834,1.252+r.uniform(-.1,.125)),'暖',j%3,0,r.uniform(-pi,pi))
  group=P+'/林荫道'
  for j in range(7):
   x=sd*(32.337+r.uniform(-1.03,.832));y=-61.783-j*9.073+r.uniform(-.677,1.771)
   w=r.uniform(4.484,5.537);h=r.uniform(5.519,6.569)
   arbor.grow(*mq.xyz(x,y,z),'pine',h,w,r.randrange(154344),group,r.uniform(-pi,pi),1,j%3)
  for j in range(7):
   x=sd*(35.323+r.uniform(-.973,.736));y=-56.974-j*9.394+r.uniform(-.967,1.334)
   w=r.uniform(6.861,9.817);h=r.uniform(10.77,15.747)
   arbor.grow(*mq.xyz(x,y,z),'plane',h,w,r.randrange(414457),group,r.uniform(-pi,pi),1,j%3)
  for j in range(8):
   x=sd*(41.865+r.uniform(-1.,1.));y=-58.384-j*8.261+r.uniform(-.77,.94)
   w=r.uniform(7.072,10.218);h=r.uniform(11.411,16.681)
   arbor.grow(*mq.xyz(x,y,z),r.choice(['plane','broad','ginkgo']),h,w,r.randrange(322188),group,r.random()*tau,0)
  for i in range(6):
   x=sd*(49.019+r.uniform(-.815,.764));y=-61.913-10.761*i
   deodar.grow(*mq.xyz(x,y,z),r.uniform(10.712,15.141),r.uniform(7.51,8.871),i*12+134,group,r.random()*tau,0,i%3)
  for i in range(19):
   x=sd*r.uniform(30.798,31.829);y=-59.714-i*3.164
   w=r.uniform(2.193,3.377);h=r.uniform(3.413,5.223)
   # keep the hedge-like planting clear of the pine trunks
   distances=[math.dist((x,y),mq.inv(u,v))for u,v,*_ in arbor.pits if abs(u-mq.x)<50]
   if distances and min(distances)<1.515:continue
   arbor.grow(*mq.xyz(x,y,z),'cypress',h,w,199719+i,group,r.random()*tau,0)
  rec.take('按两侧冠幅顺序放置桧柏、黑松、行道阔叶和后排雪松',5)
 for i in range(16):
  x=(i-7.5)*1.951;y=-60.728+r.uniform(-.777,.619)
  h=r.uniform(2.114,3.029);w=r.uniform(2.091,3.049)
  kind='暖'if i%3==1 else '青'
  hedgeball.shrub(plants,mq.xyz(x,y,z),(w,w,h),kind,i%3,0,r.random()*tau)
 for i in range(16):
  x=(i-7.5)*1.83;y=-53.948+r.uniform(-.783,.741)
  w=r.uniform(2.211,3.112)
  hedgeball.shrub(plants,mq.xyz(x,y,z),(w,w*.92,r.uniform(1.376,2.882)),'青',i%4,0,r.random()*tau)
 rec.take('把两行起伏的常绿灌木收在台基背面',5)
def streetedge():
 b=Mesh();g=P+'/书阳路';r=Random(563)
 for d in [-1,1]:
  for y in (-56.14,-88.842,-118.497):
   x=d*29.286
   b.cyl(x,y,-.085,.191,.31,'石墨沥青',9)
   b.cyl(x,y,.223,.073,4.513,'孔雀蓝',12,.049)
   b.block(x-d*.255,y,4.605,.669,.137,.166,'孔雀蓝')
   b.block(x-d*.337,y,4.569,.483,.099,.038,'乳白灯球')
   b.beam((x-d*.06,y,4.103),(x-d*.452,y,4.593),.036,'孔雀蓝')
  for x in [-27.482,-25.121,-22.671]:
   xx=d*x;y=-118.621
   b.block(xx,y,.104,.368,.337,.066,'孔雀蓝')
   b.cyl(xx,y,.16,.162,.534,'反光漆',12,.072)
   for z in [.188,.381,.538]:b.cyl(xx,y,z,.168-(z-.18)*.158,.088,'孔雀蓝',12,.156-(z-.18)*.158)
  # Low white rail sections and a small stone bollard at each crossing.
  for j in range(5):
   x=d*29.113;y=-101.921+9.57*j
   for a in [-3.86,0,3.86]:
    b.block(x,y+a,.106,.172,.322,.093,'石墨沥青')
    b.cyl(x,y+a,.181,.039,.591,'白漆钢管',8)
   for z in [.304,.665]:b.tube((x,y-3.87,z),(x,y+3.87,z),.027,'白漆钢管',7)
   for k in range(25):b.cyl(x,y+(k-12)*.297,.307,.0164,.341,'白漆钢管',6)
  b.sphere(d*21.774,-92.764,.392,.302,.302,.307,'细麻路沿',18,10)
 b.sphere(0,-119.784,.412,.317,.317,.317,'细麻路沿',18,10)
 put(b,'灯柱、路桩和短段白栏杆','参照街对面的照片布置庭灯、石球和白色短栏杆','/书阳路')
 b=Mesh()
 # Elevation and stripe geometry follow the corresponding segment of OSM 31159412.
 line=LineString([mq.xy(x,y)for x,y in [(-72.37,-133.78),(-26.281,-131.81),(42.35,-132.709)]])
 for side in [-1,1]:
  for dd in [3.561,6.994]:
   lanes.stripe(b,line,.14,line.length-.256,side*dd,.126,'白',dash=2.183,gap=3.368)
  lanes.stripe(b,line,.14,line.length-.224,side*.29,.139,'黄')
 for j in range(4):
  x,y,a=section(line,17.+j*28.655)
  lanes.lid(b,x,y,a,.0125)
 b.emit('书阳路 · 路拱和分道线',g)
 rec.take('按地形三角网修正书阳路横坡，把车道漆贴到路面',5)
def terraces():
 groves();rosebeds();streetedge()

