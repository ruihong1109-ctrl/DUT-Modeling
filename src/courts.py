"""Sports courts reconstructed from the university's facilities photographs and the OSM footprints."""
from sport import *

def tennis(b,x,y,z,ang=0,east=False):
 j=len(b.v)
 b.block(0,0,-.038,11,23.84,.038,'court_blue' if east else 'tennis')
 for side in [-1,1]:
  stringline(b,[(side*4.115,-11.885),(side*4.115,11.885)],.069,.016)
  stringline(b,[(-4.115,6.4*side),(4.115,6.4*side)],.068,.016)
  stringline(b,[(0,11.56*side),(0,11.885*side)],.073,.016)
  b.cyl(side*6.4,0,-.074,.049,1.185,'meshgreen',9)
  b.cyl(side*6.4,0,1.1,.057,.041,'sportwhite',10)
 stringline(b,[(0,-6.4),(0,6.4)],.063,.016)
 rectline(b,0,0,10.97,23.77,.016,.072)
 top=lambda xx:.914+(.156)*(xx/6.4)**2
 for k in range(28):
  x0=-6.4+12.8*k/28;x1=-6.4+12.8*(k+1)/28
  b.beam((x0,0,top(x0)),(x1,0,top(x1)),.021,'white',.057)
  b.poly([(x0,0,.067),(x1,0,.067),(x1,0,.112),(x0,0,.112)],'iron')
  for c in range(6):
   u=x0+c*(x1-x0)/6
   b.poly([(u-.006,0,.069),(u+.006,0,.069),(u+.006,0,top(u)),(u-.006,0,top(u))],'charcoal')
  for c in range(1,12):
   h=c/12
   b.poly([(x0,0,h*top(x0)),(x1,0,h*top(x1)),(x1,0,h*top(x1)+.007),(x0,0,h*top(x0)+.007)],'charcoal')
 b.block(0,0,.01,.054,.037,.899,'white')
 # Umpire chair, ladder, two seats, backrests.
 for yy in (-.29,.29):
  b.tube((7.29,yy,0),(7.04,yy,1.92),.034,'silver',7)
  b.tube((6.63,yy,0),(6.85,yy,1.86),.027,'silver',7)
 b.block(6.97,0,1.66,.59,.66,.116,'court_sky')
 b.block(7.21,0,1.76,.09,.62,.43,'court_sky')
 for k in range(6):
  b.tube((7.26-.041*k,-.29,.22+.25*k),(7.26-.041*k,.29,.22+.25*k),.025,'silver',6)
 for yy in [-3.8,3.8]:bench(b,7.64,yy,0,-pi*.5,2.22,'teak')
 place(b,j,x,y,z,ang)
 count['tennis']+=1

def basketball(b,x,y,z,ang=0,scale0=1,paint='basket',hoop='grassmetal',zone='basket_orange'):
 j=len(b.v)
 b.block(0,0,-.025,15.1,28.1,.025,paint)
 rectline(b,0,0,15,28,.018,.067)
 stringline(b,[(-7.5,0),(7.5,0)],.064,.018)
 stringline(b,circle(0,0,1.8,44),.063,.018,'mark',True)
 for side in [-1,1]:
  b.block(0,side*11.093,.002,4.9,5.8,.007,zone)
  rectline(b,0,side*11.093,4.91,5.8,.018,.062)
  stringline(b,circle(0,side*8.2,1.8,40),.064,.018,'mark',True)
  pp=[(-6.59,14*side)]+[(6.59*sin(t),side*(11.25-6.63*cos(t)))for t in np.linspace(-pi/2,pi/2,49)]+[(6.59,14*side)]
  stringline(b,pp,.073,.018)
  pp=[(1.24*sin(t),side*(12.42-1.24*cos(t)))for t in np.linspace(-pi/2,pi/2,21)]
  stringline(b,pp,.063,.018)
  for iy in [9.05,10,11.02,12.06]:
   for ix in [-1,1]:
    stringline(b,[(ix*2.45,iy*side),(ix*2.67,iy*side)],.05,.018)
  # The board stands on a twin cantilever and the ring sits at 3.05 m.
  b.block(0,15.04*side,.005,.65,.61,.106,hoop)
  for d in (-1,1):
   xx=d*.143
   b.tube((xx,15.04*side,.015),(xx,15.04*side,3.36),.067,hoop,8)
   b.tube((xx,15.04*side,3.34),(xx,12.84*side,3.34),.064,hoop,8)
   b.tube((xx,14.99*side,2.89),(xx,13.52*side,3.34),.039,hoop,7)
   b.tube((xx,14.35*side,3.35),(.64*d,12.87*side,3.83),.034,hoop,7)
   b.block(d*.865,12.8*side,2.9,.058,.12,1.13,'white')
   b.block(d*.301,12.737*side,3.042,.031,.035,.437,'netred')
  for h in [.33,1.74,3.11]:
   b.tube((-.145,15.04*side,h),(.145,15.04*side,h),.035,hoop,7)
  b.block(0,12.8*side,2.912,1.75,.064,1.042,'skyglass')
  for h in (2.89,3.985):b.block(0,12.8*side,h,1.81,.122,.052,'white')
  for h in (3.045,3.468):b.block(0,12.738*side,h,.614,.035,.035,'netred')
  b.block(0,12.65*side,3,.156,.265,.049,'netred')
  rings=[[(u,v,w)for u,v in circle(0,12.42*side,r,14)]for r,w in ((.233,3.05),(.144,2.71))]
  b.rail(rings[0],.018,'netred',6,True)
  b.rail(rings[1],.006,'net',4,True)
  for l in range(14):
   for pro in [-1,1]:
    b.tube(rings[0][l],rings[1][(l+pro)%14],.0042,'net',4)
 place(b,j,x,y,z,ang,scale0)
 count['basketball']+=1

def volley(b,x,y,z,ang=0):
 i=len(b.v)
 b.block(0,0,-.04,9.01,18.01,.04,'court_blue')
 rectline(b,0,0,9,18,.01,.08)
 for yy in (0,-3,3):stringline(b,[(-4.5,yy),(4.5,yy)],.081,.013)
 for xx in (-5.01,5.01):
  b.cyl(xx,0,0,.057,2.53,'white',10)
  b.cyl(xx,0,.1,.115,1.33,'navy',9)
 for zz in (1.45,2.43):b.beam((-5.01,0,zz),(5.01,0,zz),.025,'white',.045)
 for xx in np.arange(-4.99,5,.1):b.poly([(xx,0,1.46),(xx+.011,0,1.46),(xx+.011,0,2.43),(xx,0,2.43)],'iron')
 for h in np.arange(1.53,2.43,.1):b.poly([(-5,0,h),(5,0,h),(5,0,h+.012),(-5,0,h+.012)],'iron')
 place(b,i,x,y,z,ang)
 count['volleyball']+=1

def fence_rect(b,x,y,z,w,d,height=4.15,gates=(0,),m='meshgreen',dense=True):
 pts=[(x-w/2,y-d/2,z),(x+w/2,y-d/2,z),(x+w/2,y+d/2,z),(x-w/2,y+d/2,z)]
 drawmesh(b,pts+[pts[0]],height,gates,2.9,m,dense)

def entry_gate(b,x,y,z,a,txt):
 j=len(b.v)
 for d in [-1,1]:
  b.block(1.52*d,0,-.15,.134,.156,3.53,'iron')
  b.block(1.47*d,.01,2.27,.097,.173,1.45,'meshgreen')
 for h in [2.44,3.481]:b.block(0,0,h,3.11,.131,.096,'meshgreen')
 b.block(0,0,2.589,2.43,.151,.69,'indigo')
 sign(b,txt,0,-.079,2.939,2.13,.356,'white',.034)
 b.block(2.7,.224,.31,1.63,.16,1.62,'white')
 b.block(2.7,.136,1.67,1.6,.09,.26,'blue')
 for u in (-1,1):b.block(2.7+.63*u,.25,0,.065,.078,1.893,'iron')
 for l in range(7):b.block(2.7,.122,.58+l*.134,1.31,.042,.021,'zinc')
 place(b,j,x,y,z,a)

def court_west():
 q=Frame(*Frame(-825.,263.,WZ,-.234).xyz(1.525,-109.449),-.234)
 group=SPORT+'/西部网球场'
 rec.chapter('西部网球场','TENNIS  /  WEST',q.xyz(0,0,3),139,52,-87,38,9,.24)
 b=Mesh()
 b.block(0,0,-.72,101.66,37.38,.799,'concrete',top='ath_blue')
 q.put(b,'西部 · 丙烯酸球场面层',group);rec.take('建立西部网球场周围的蓝色缓冲带',6)
 for j in range(4):
  b=Mesh();tennis(b,(j-1.5)*23.63,0,.083)
  q.put(b,'西部 · 网球场 %02d'%(j+1),group)
  rec.take(['画单双打边线和两条发球线','用弧线表现网带中段的下垂','搭建裁判椅和球员长椅','校正相邻网球场的间距'][j],6)
 b=Mesh();fence_rect(b,0,0,.081,96.46,35.32,4.64,(0,1,2,3))
 for j in range(3):
  x=-23.63+j*23.63
  drawmesh(b,[(x,-17.58,.087),(x,17.58,.087)],4.24,(),3.24,'meshgreen',True)
 q.put(b,'西部 · 场界围网与场间隔网',group);rec.take('加装场间隔网和外侧出入口',6)
 b=Mesh()
 from westtrack import double_lamp
 for j in range(5):
  for offs in (-13.932,-4.227,4.227,13.932):double_lamp(b,(j-2)*23.63+.388,offs,.079,9.243,j)
 for j in range(2):
  x=50.266;y=(j-.5)*13.4
  b.block(x,y,-.3,3.5,13.28,4.63,'courtred',top='zinc')
  gridwall(b,x-1.802,y,.61,11.6,2.53,6,2,-pi/2,'silver','smoked')
  b.block(x,y,4.32,4.9,13.44,.22,'white',top='slate')
 q.put(b,'西部 · 照明与东侧器材间',group)
 rec.take('布置灯杆、器材间和阴影下的休息座',8,True,True)
def eastball():
 q=Frame(694,-561,.15,-.009)
 group=SPORT+'/东门运动场地'
 rec.chapter('东门球场','EAST GATE  /  COURTS',q.xyz(0,5,3),335,54,167,29,10,.25)
 b=Mesh()
 b.extrude(affinity.rotate(translate(sports['233806573'],-q.x,-q.y),-q.a,(0,0),use_radians=True),-.39,.49,'concrete','court_sky')
 b.block(-.6,76.32,.095,30.5,109.76,.029,'basket')
 q.put(b,'东门 · 硅 PU 与丙烯酸场地',group);rec.take('按东门场地的狭长轮廓铺设面层',7)
 for j in range(3):
  b=Mesh()
  for index in (2*j,2*j+1):basketball(b,-.6,121.76-index*18.05,.153,pi/2,.975)
  q.put(b,'东门 · 篮球场 %02d 至 %02d'%(2*j+1,2*j+2),group)
  rec.take(['构造第一组橙色限制区和三分线','制作带双支撑的绿色球架','定位六片篮球场和十二个篮圈'][j],6)
 b=Mesh();fence_rect(b,-.6,76.19,.1,30.58,109.89,4.43,(0,3))
 for i in range(2):
  yy=94.68-i*36.1
  drawmesh(b,[(-15.72,yy,.1),(14.67,yy,.1)],3.78,(0,),2.8,'meshgreen',True)
 q.put(b,'东门 · 场地隔网',group);rec.take('围合篮球场，在隔网中部留出通道',6)
 b=Mesh()
 b.block(.24,-30.64,.093,33.22,82.82,.029,'court_sky')
 for j in range(4):tennis(b,.24,-1.14-j*19.23,.162,pi/2,True)
 q.put(b,'东门 · 网球场四片',group);rec.take('横向排布四片蓝色网球场',7)
 b=Mesh()
 fence_rect(b,.24,-30.08,.08,33.22,79.07,4.17,(0,3))
 for i in range(3):
  yy=-10.78-i*19.23;drawmesh(b,[(-16.33,yy,.1),(16.75,yy,.1)],4.21,(0,),2.83,'meshgreen',True)
 b.block(7.44,-102.2,.066,22.15,51.5,.06,'basket_orange')
 volley(b,7.44,-102.2,.155)
 fence_rect(b,7.44,-102.05,.086,21.86,51.45,4,(2,))
 q.put(b,'东门 · 排球场与网球围网',group);rec.take('安装网球围网，铺设排球场的蓝橙色面层',6)
 b=Mesh()
 for j,yy in enumerate((114,81,43,-7,-40,-63,-103)):
  for side in (-1,1):
   x=-.65 if yy>0 else .29 if yy>-80 else 7.44
   dx=15.1 if yy>0 else 16.34 if yy>-80 else 10.56
   sport_light(b,x+side*dx,yy,.14,10.72,-side*pi/2,6 if j==1 else 4)
 for i in range(4):bench(b,-10.34+6.71*i,15,.106,0,2.46,'teak')
 q.put(b,'东门 · 十四组灯杆与长椅',group)
 rec.take('按修缮记录布设十四组灯杆和六十盏灯具',8,True,True)

def practice_pitch(b,x,y,z,w,d,g=4.9):
 i=len(b.v)
 # Small-sided layout, with paired practice goals and penalty boxes.
 rectline(b,0,0,w,d,.021,.104)
 stringline(b,[(-w*.5,0),(w*.5,0)],.094,.021)
 stringline(b,circle(0,0,4.68,50),.101,.021,'mark',True)
 b.cyl(0,0,.02,.132,.012,'white',9)
 for side in [-1,1]:
  yy=side*d/2
  stringline(b,[(-8.22,yy),(-8.22,yy-7.2*side),(8.22,yy-7.2*side),(8.22,yy)],.098,.02)
  stringline(b,[(2.67*sin(a),yy-side*(7.24+2.67*cos(a)))for a in np.linspace(-pi/2,pi/2,27)],.092,.022)
  b.cyl(0,yy-5.89*side,.021,.114,.014,'mark',8)
  for sign0 in [-1,1]:
   x0=sign0*g*.5
   b.cyl(x0,yy,-.005,.048,2.06,'white',8)
   b.tube((x0,yy,2.04),(x0,yy+side*1.56,.084),.033,'enamel',7)
   b.tube((x0,yy,.054),(x0,yy+side*1.56,.054),.036,'white',7)
   b.tube((x0,yy,2.04),(x0,yy+side*.74,2.03),.028,'white',6)
  for depth,height in [(0,2.04),(.74,2.03),(1.56,.045)]:b.tube((-g/2,yy+side*depth,height),(g/2,yy+side*depth,height),.049 if depth==0 else .031,'white',8)
  for j in range(46):
   x0=-g/2+g*j/45
   b.poly([(x0,yy+side*.74,2.03),(x0+.015,yy+side*.74,2.03),(x0+.015,yy+side*1.56,.045),(x0,yy+side*1.56,.045)],'net')
  for k in range(1,19):
   h=2.04*k/19;d0=1.56-.82*k/19
   b.poly([(-g/2,yy+side*d0,h),(g/2,yy+side*d0,h),(g/2,yy+side*d0,h+.015),(-g/2,yy+side*d0,h+.015)],'net')
 place(b,i,x,y,z)
 count['smallfootball']+=1

def enclosed_fields():
 for old in (True,False):
  if old:q=Frame(-134.24,-256.85,15,.052);key='543818291';name='福佳足球场';w,d=76.1,80
  else:q=Frame(370.84,356.09,20.1,.003);key='894092911';name='七七足球场';w,d=63.8,70.28
  g=SPORT+'/'+name
  rec.chapter(name,'FOOTBALL  /  FUJIA' if old else 'FOOTBALL  /  77',q.xyz(0,0,1),135 if old else 119,48,-60 if old else -120,32,7,.18)
  b=Mesh();b.block(0,0,-.55,w+.69,d+.76,.68,'concrete',top='turf' if old else 'pitchgreen')
  for k in range(14):
   b.block(0,-d/2+d*(k+.5)/14,.12,w,d/14,.032,('pitch','turf')[k%2]if old else ('pitchgreen','turf')[k%2])
  q.put(b,name+' · 人工草皮',g);rec.take('区分草丝方向和场地边缘的灰色散水',6)
  for side in (-1,1):
   b=Mesh();practice_pitch(b,w*.247*side,0,.153,w*.453,d-8.8,5 if old else 4.27)
   q.put(b,name+(' · 西半场' if side==-1 else ' · 东半场'),g)
   rec.take('铺设小场边线、罚球区和球门'if side==-1 else '安装对向球门、框架和网绳',6)
  b=Mesh()
  fence_rect(b,0,0,.106,w,d,4.72,(0,2,3))
  entry_gate(b,0,-d*.5,.104,0,name)
  if old:
   for j in range(4):
    x0,y0=-w*.5+1.31,-24+j*11.6
    for k in [-1,1]:b.cyl(x0,y0+k*1.36,.14,.076,2.6,'violet',8)
    for k in range(7 if j%2==0 else 1):
     h=2.54-.305*k;b.tube((x0,y0-1.36,h),(x0,y0+1.36,h),.034,'blue',7)
  else:
   for x0 in (-w*.5,w*.5):
    b.block(x0,0,-.27,.54,d,1.18,'warmgrey')
    b.block(x0,0,.91,.64,d,.11,'grey')
  q.put(b,name+' · 金属边网、门牌与附属设施',g);rec.take('围合场地并安装出入口标识和附属设施',6)
  b=Mesh()
  for side in [-1,1]:
   for j in [-1,0,1]:
    sport_light(b,side*(w*.5-.31),d*.38*j,.154,12.76,-side*pi/2,8 if not j else 6)
   for k in [-1,1]:
    bench(b,side*(w*.5-1.33),d*.23*k,.143,-side*pi/2,2.52)
  q.put(b,name+' · 高杆灯与休息长椅',g)
  rec.take('按三组对向位置布置六根照明杆与长椅',7,True,True)
def mid_courts():
 rec.chapter('教学区篮球场','BASKETBALL COURTS',(347,395,26),383,45,-73,30,8,.17)
 for ii,(key,cn,w,d,a,nx,ny) in enumerate([
   ('1381605760','教学区西侧篮球场',26.3,93.12,-.018,1,3),
   ('894092912','明德篮球场',31.19,47.27,.022,1,3),
   ('1381605757','北辰篮球场',39.52,44.28,.015,2,1),
   ('1384290219','河西 · 周边运动场',36.42,72.18,.003,2,2)]):
  p=sports[key];x,y=p.centroid.coords[0]
  q=Frame(x,y,elev(x,y),a)
  if ii==3:rec.chapter('河西场地','RIVERSIDE COURTS',q.xyz(0,0,3),122,42,-83,12,3,.26)
  g=SPORT+'/'+cn
  b=Mesh();b.block(0,0,-.42,w,d,.536,'concrete',top='court_sky')
  for j in range(nx):
   for k in range(ny):
    flip=ii==1
    u=(j-(nx-1)*.5)*w/nx;v=(k-(ny-1)*.5)*d/ny
    basketball(b,u,v,.149,pi/2 if flip else 0,.932 if flip else .98,'basket','white' if flip else 'grassmetal')
  q.put(b,cn+' · 硅 PU 场地与篮架',g)
  rec.take('划分'+cn+'，定位篮架、篮板和球网',8)
  b=Mesh()
  fence_rect(b,0,0,.104,w,d,4.18,(0,3),'meshgreen',ii!=3)
  if ii in (1,2):entry_gate(b,0,-d*.5,.105,0,cn)
  for side in [-1,1]:
   for yy in (() if ii==3 else (-d*.34,d*.34)):
    sport_light(b,side*(w/2-.24),yy,.112,9.43,-side*pi/2,4)
  q.put(b,cn+' · 围网与门架',g);rec.take('补齐'+cn+('的围网与门架' if ii==3 else '的围网、门架与照明'),7,ii==3,ii in (2,3))
def courts():
 court_west();eastball();enclosed_fields();mid_courts()
 print('COURTS',dict(count),flush=True)

