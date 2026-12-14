"""West sports ground. The measured red track has eight 1.22 m lanes, an
84.39 m straight, and a 36.50 m kerb radius. Environs interpreted from
the university's record of completion. The western pitch is the lower court.
"""
from courts import *
import lanes,soil,arbor,deodar,hedgerow,hedgeball
from hardscape import exclude
from random import Random
import site_data as sd
src0='https://xszx.dlut.edu.cn/info/1007/6971.htm'
src1='https://news.dlut.edu.cn/info/1022/126344.htm'
src2='https://lihang.dlut.edu.cn/info/1032/32512.htm'
def ribbon():track(True)
def westtrack():ribbon();court_west()

from westgrade import WZ
from craft import tilted
Wq=Frame(-825,263,WZ,-.234)
stw=SPORT+'/西部田径场'
def coat():
 if '西场 · 红塑胶'in mats:return
 for nm,c,r,m,grain,sz,b in [('红塑胶','ce4934',.728,.037,.231,43.16,.002),('深蓝','1e719f',.725,.027,.156,31.19,.002),('水蓝','2589b5',.771,.036,.154,52.836,.003),('白钢','e2e2e0',.341,.491,.096,3.658,.001),('铸铝','526373',.364,.612,.089,17.134,.0005),('深钢','343d41',.341,.685,.101,7.38,.00051),('灯面','efeede',.258,.372,.081,7.145,.00059),('水泥','aba7a5',.788,.014,.246,2.085,.003),('看台石','d7dbdf',.684,.013,.192,12.83,.0024),('石墙','97989b',.786,.0,.28,3.723,.006),('槐叶','5a732b',.719,.0,.117,25.87,.005)]:
  material('西场 · '+nm,c,r,m,.0,grain,sz,b)
def c(st):return '西场 · '+st
def out(b,n,title,grp=stw):
 ob=Wq.put(b,'西部 · '+n,grp,info={'外观参考':src0,'球场参考':src1,'绿化参考':src2,'推定':'台阶高差、灯具尺寸、树位和场内器材按斜视图估计。'})
 rec.take(title,7);return ob
def lampbox(b,x,y,z,a,tilt,kind=0):
 # Work at the yoke pivot and rotate the lens down as a rigid assembly.
 st=len(b.v);s=.747 if kind else .566;d=.31 if kind else .181;h=.393 if kind else .127
 b.block(0,-.062,-h*.5,s,d,h,c('深钢'))
 b.block(0,-.061-d/2,-h*.413,s*.941,.043,h*.817,c('铸铝'))
 b.block(0,-.084-d/2,-h*.337,s*.855,.019,h*.711,c('灯面'))
 for j in range(7):b.block((j-3)*s*.115,-.107-d/2,-h*.364,.015,.039,h*.71,c('铸铝'))
 for i in range(9):b.block((i-4)*s*.106,.531*d-.051,-h*.414,.021,.062,h*.848,c('深钢'))
 for side in [-1,1]:b.tube((side*.417*s,0,.0),(side*.677*s,0.,.0),.029,c('白钢'),8)
 tilted(b,st,(0,0,0),(1,0,0),tilt)
 place(b,st,x,y,z,a)
def double_lamp(b,x,y,z,h,col):
 coat()
 b.cyl(x,y,z-.172,.263,.355,'concrete',10)
 b.cyl(x,y,z+.119,.129,h-.15,c('深钢'),12,.074)
 b.block(x,y,z+h-.09,1.814,.105,.089,c('深钢'))
 for d in [-1,1]:
  tt=d*pi/2
  b.block(x+.549*d,y,z+h-.156,.714,.074,.089,c('铸铝'))
  if (d>0 and col>3)or (d<0 and col==0):continue
  b.block(x+.786*d,y,z+h-.398,.095,.082,.314,c('铸铝'))
  lampbox(b,x+.786*d,y,z+h-.343,tt,1.531)
def sportsmast(b,x,y,z,h,face):
 st=len(b.v)
 metal=c('白钢')
 b.cyl(.0,.0,-.487,.536,.763,'concrete',16,.502)
 b.cyl(0,0,.222,.41,.127,metal,18)
 for j in range(8):
  a=j*pi/4
  b.cyl(.337*cos(a),.337*sin(a),.338,.037,.082,c('铸铝'),6)
 b.cyl(.0,.0,.28,.238,h-.271,metal,14,.114)
 b.cyl(.0,.331,.0,.036,h-.162,metal,8)
 for i in range(9):b.block(.0,.207,1.172+i*(h-2.842)/8,.136,.33,.073,metal)
 for i in range(2):
  u=h-1.117*i
  b.block(.0,.0,u-.091,4.71,.131,.136,metal)
  for j in range(4):
   x0=1.141*(j-1.5);y0=-.496
   b.block(x0,-.196,u-.074,.073,.548,.096,metal)
   for side in [-1,1]:
    b.block(x0+side*.437,y0,u-.416,.059,.084,.448,c('铸铝'))
   b.block(x0,y0,u-.088,.886,.089,.098,metal)
   lampbox(b,x0,y0,u-.393,-.089*(j-1.5),.731+.224*i,1)
 for k in [-1,0,1]:
  b.block(2.046*k,0,h-1.396,.129,.133,1.539,metal)
 place(b,st,x,y,z,face)
def competition(q,g):
 coat()
 rec.chapter('西部 · 红蓝看台','TRACKSIDE',q.xyz(49.37,7.436,1.316),113.704,22,163,42,8,.187)
 b=Mesh();lo=.051
 # Lower straight end of the west bleachers is blue, as in the 2025 aerial.
 for i in range(5):
  x=47.387+.721*i;z=.051+.3284*(i+1)
  b.block(x,-1,-.417,.722,124.889,z+.386,c('水泥'))
  for j in range(15):
   y=-1.00+(j-7)*8.326
   for k in range(6):
    v=y+(k-2.5)*1.38767
    m=c('看台石') if abs(v-1.683)<.735 or abs(v+31.623)<.933 or abs(v-29.59)<.934 else c('红塑胶')if v<4.741 else c('深蓝')
    b.block(x,v,z-.064,.724,1.382,.077,m)
    b.block(x-.343,v,z-.33,.041,1.382,.312,m)
    b.block(x-.322,v,z+.007,.032,1.367,.009,c('看台石')if m==c('看台石')else m)
 b.block(50.991,-1.,-.221,.788,124.989,3.242,c('石墙'))
 for j in range(161):b.block(50.994,-63.419+.777*j,2.954,.839,.771,.103,c('看台石'))
 # Terrace above the pitch takes a dense clipped belt.
 b.block(52.616,-.99,-.157,3.024,125.147,2.992,'earth',top='midsoil')
 for sg in [-1,1]:b.block(52.634,sg*62.485-1.,-.283,3.097,.254,3.368,c('水泥'),top=c('看台石'))
 out(b,'五级红蓝看台','把俯视图中的红、蓝、白三级色带分配到每条坐席与立面')
 b=Mesh()
 for sg in [-1,1]:
  y=sg*67.54-1.0;x0=45.081;dd=.321;lar=1.17;n=18;rise=(3.056-lo)/n
  for j in range(n):
   xx=x0+dd*(j+.5)+(lar if j>=9 else 0.);z=lo+(j+1)*rise
   b.block(xx,y,-.331,dd+.002,6.611,z+.277,c('水泥'))
   for k in range(6):
    b.block(xx,y+(k-2.5)*1.099,z-.077,dd+.009,1.092,.077,c('看台石'))
    for k2 in (.067,.092):b.block(xx-dd*.5+k2,y+(k-2.5)*1.099,z-.001,.008,1.069,.003,c('石墙'))
   if j==8:b.block(xx+dd*.5+lar*.5,y,-.328,lar,6.61,z+.328,c('看台石'))
  for sd0 in [-1,1]:
   yy=y+sd0*3.389
   b.block(48.59,yy,-.331,7.054,.277,3.564,c('看台石'))
   railing(b,(45.132,yy,3.211),(52.017,yy,3.211),.848,'silver',1.653)
  b.block(52.921,y,-.395,2.103,6.63,3.46,c('看台石'))
  # Contrast yellow anti-slip edge at the stand.
  b.block(46.915,y-sg*3.254,.053,.154,.437,.019,'butter')
 out(b,'看台两端的白石踏步','补上照片中两次折高的白石台阶与平台，量到路沿的高度')
 # Six high masts. Each unit uses eight shielded lamps, grouped in two tiers.
 b=Mesh()
 for sg in [-1,1]:
  for v in [-77.723,.0,77.723]:
   x=sg*(49.412 if not v else 42.329)
   z=.051 if sg<0 or v else 1.693
   if sg>0 and v==0:x=50.047
   if sg<0 and v==0:x=-50.43
   sportsmast(b,x,v,z,19.317-z,-sg*pi/2+(-.863 if v<0 else .863 if v else 0)*sg)
 out(b,'六组双排泛光灯','根据近照搭起双层灯架，每杆八盏独立调整投光角')
 b=Mesh()
 # West fence, two returns, rear and equipment gates to the south.
 for p,h,gate in [([(-51.1,-90.53),(-51.1,-43),(-51.1,6),(-51.1,52),(-51.1,87.03)],3.751,[1]),([(-51.1,-90.556),(-29.,-90.556),(-9.,-90.556),(8.,-90.556),(51.,-90.556)],3.611,[2]),([(50.91,71.366),(50.91,87.083)],3.617,[0]),([(50.88,-90.536),(50.88,-72.367)],3.617,[0])]:
  drawmesh(b,[(x,y,lo)for x,y in p],h,gate,2.891,'meshgreen',True)
 # A stone retaining wall and red-brick finish cap the north side.
 b.block(-.0,86.63,-.471,102.79,1.773,2.945,c('石墙'),top='midsoil')
 b.block(-.0,85.751,-.344,102.87,.303,2.976,'concrete')
 for j in range(116):
  x=(j-57.5)*.884
  b.block(x,85.721,2.566,.876,.503,.144,c('看台石'))
 out(b,'围网和挡墙','照航拍分出东西两端的挡墙和网球场入口，给两列高台阶留空')
 b=Mesh()
 for i in range(3):
  y=80.013+i*1.993
  for x in [-24.36,-22.46,-20.56,-18.66]:b.cyl(x,y,.02,.056,2.24-i*.34,'white',8)
  b.tube((-24.37,y,2.247-i*.34),(-18.67,y,2.247-i*.34),.043,c('深蓝'),7)
 for j in range(8):
  x=8.937+j*1.451
  for u in [-1,1]:b.cyl(x,82.224+u*.647,.017,.045,2.431,'white',8)
  for k in range(5):b.tube((x,81.573,.431+k*.384),(x,82.87,.431+k*.384),.032,c('深蓝'),7)
 for u in [-1,1]:
  b.tube((8.937,82.224+u*.647,2.419),(19.101,82.224+u*.647,2.419),.045,'white',7)
 for j in range(32):
  x=8.932+j*.328
  b.tube((x,81.573,2.419),(x,82.87,2.419),.032,'white',7)
 out(b,'器械区','在北端弯道外加上单双杠和带水平横档的天梯')
 exclude(q,box(-51.51,-129,53.91,88.079))

def clearwalk():
 q=Wq
 coat();lanes.coat()
 rec.chapter('西场外沿 · 路树与步道','CYPRESS BORDER',q.xyz(15.286,62.567,4.438),137.336,29,219,40,8,.211)
 b=Mesh();r=Random(942281);g=stw+'/球场外缘'
 for j in range(3):
  material('西场石'+str(j),['8a8c8c','aba9a0','a1a4a2'][j],.741,0,.0,.346,4.17,.0074)
 for j in range(8):
  for i in range(130):
   x=-51.15+i*.796+(j%2)*.396
   if x>51.14:continue
   z=.051+j*.314;old=len(b.v)
   b.block(x,85.596,z,.783,r.uniform(.048,.082),.296,'西场石'+str(r.randrange(3)))
   for k in range(old,old+8):b.v[k]=(b.v[k][0]+r.uniform(-.081,.081),*b.v[k][1:])
 for j in range(54):
  x=(j-26.5)*1.86
  kind='cypress' if j%9!=1 else 'pine'
  h=r.uniform(3.948,6.614);w=r.uniform(1.737,2.869)if kind=='cypress'else 4.263
  arbor.grow(*q.xyz(x,86.53+.034*sin(j),2.468),kind,h,w,13596+j,g+'/北侧松柏',r.uniform(0,tau),0)
 hedgerow.run(q,g+'/北侧松柏',0,86.689,2.468,101.3,1.421,.913,'常青',0,0.,3589)
 out(b,'北侧毛石墙','邻校道做八皮错砌石块，种植上缘的桧柏和黑松')
 b=Mesh()
 # East lawn is an almost continuous belt between the two public staircases.
 for j in range(62):
  y=-61.787+j*2.011
  x=52.301+.211*sin(j)
  height=r.uniform(2.352,4.317);w=height*.517
  arbor.grow(*q.xyz(x,y,2.824),'cypress',height,w,54982+j,g+'/东侧看台',r.uniform(0.,tau),0)
 for j in range(21):
  y=-60.94+j*6.018
  x=53.353
  kind=r.choice(['crepe','broad','cherry','plane','redmaple'])
  arbor.grow(*q.xyz(x,y,2.827),kind,r.uniform(4.829,7.234),r.uniform(3.328,4.773),10571+j,g+'/东侧看台',r.uniform(0,tau),0)
 for i,kind in enumerate(['常青','金边']):
  hedgerow.run(q,g+'/东侧看台',51.811+i*1.456,-1.004,2.821,123.661,.84,.624+.099*i,kind,0,pi/2,2661+i)
 for sy in [1,-1]:
  y=sy*67.54-1.
  # A short, lightly graded strip joins the upper pavement at the road.
  for i in range(9):
   x=53.969+(i+.5)*.207
   h=soil.floor(*q.xy(x,y))-q.z+.074
   z=3.065+(h-3.065)*(i+1)/9
   for k in range(9):b.block(x,y+(k-4)*.726,z-.496,.208,.719,.496,c('看台石'))
  for u in [-1,1]:
   b.cyl(45.278,y+u*2.892,.035,.231,.662,'iron',12,.313)
   b.cyl(45.278,y+u*2.892,.692,.331,.061,c('石墙'),12)
   b.cyl(45.278,y+u*2.892,.742,.268,.013,'black',12)
   for a in np.linspace(0,tau,17)[:-1]:
    b.tube((45.278+.237*cos(a),y+u*2.892+.237*sin(a),.138),(45.278+.311*cos(a),y+u*2.892+.311*sin(a),.657),.013,'teak',5)
 out(b,'东侧看台外缘','沿东侧看台绿带布置常青树列和乔木，高处以碎石路接到校道')
 b=Mesh();g2=SPORT+'/西部网球场/林带与小品'
 b.block(1.294,-128.605,-.316,103.293,1.117,3.157,c('水泥'),top='midsoil')
 b.block(1.415,-128.019,-.163,103.488,.231,2.847,c('看台石'))
 for j in range(47):
  u=2.167*(j-23)+1.
  arbor.grow(*q.xyz(u,-128.571,2.818),'cypress',r.uniform(3.156,5.715),r.uniform(1.473,2.092),44849+j,g2,r.uniform(.0,tau),0)
 for j in range(4):
  for k in range(4):
   x=(j-1.5)*23.63+1.524+2.291*(k-1.5);y=-126.014
   bench(b,x,y,.079,pi,2.241,'teak',True,'iron')
   for u in [-1,1]:
    b.cyl(x+u*.926,y+.155,.519,.028,.166,'iron',7)
    b.beam((x+u*.926,y+.196,.659),(x+u*.926,y-.236,.677),.054,'iron',.057)
 out(b,'网球场木椅','参照竣工照改成木条、黑钢支座和双扶手的连续长椅',g2)
 b=Mesh()
 # Two-zone grating with regular recessed fastener blocks at the pitch edge.
 for side in [-1,1]:
  for j in range(86):
   y=(j-42.5)*1.217
   b.block(side*34.188,y,.144,.308,1.216,.06,'pitchgreen')
   b.block(side*34.222,y,.173,.187,1.207,.043,'graphite')
   for k in range(14):
    b.block(side*34.222,y+(k-6.5)*.086,.211,.174,.061,.01,'meshgreen')
  for yy in [-52.47] if side<0 else []:
   for xx in [-3.66,3.66]:
    ysign=1 if yy>0 else -1
    b.tube((xx,yy,.216),(xx,yy+ysign*1.91,.216),.041,'white',8)
    for j in range(1,12):
     p=2.44*j/12
     b.tube((xx,yy,.219+p),(xx,yy+ysign*(1.9-j*.65/12),.219+p),.006,'net',4)
    for j in range(1,13):
     b.tube((xx,yy+ysign*1.25*j/13,2.659),(xx,yy+ysign*1.9*j/13,.219),.005,'net',4)
 for yy in [-52.47,52.47]:
  s0=1 if yy>0 else -1
  for j in range(43):
   x=(j-21)*.169
   b.tube((x,yy,2.658),(x,yy+s0*1.25,2.658),.005,'net',4)
  for j in range(6):
   b.tube((-3.66,yy+s0*.185*(j+1),2.657),(3.66,yy+s0*.185*(j+1),2.657),.005,'net',4)
  for x in [-3.66,3.66]:
   ysign=s0
   if yy<0:continue
   b.tube((x,yy,.216),(x,yy+ysign*1.91,.216),.041,'white',8)
   for j in range(1,12):
    p=2.44*j/12
    b.tube((x,yy,.219+p),(x,yy+ysign*(1.9-j*.65/12),.219+p),.006,'net',4)
   for j in range(1,13):
    b.tube((x,yy+ysign*1.25*j/13,2.659),(x,yy+ysign*1.9*j/13,.219),.005,'net',4)
 out(b,'球网和排水沟','在球门上缘和侧面加网格，嵌入足球场两侧排水沟和盖板')
 b=Mesh()
 line,w,n=sd.roads['217125480']
 for ofs in [-1,1]:
  lanes.stripe(b,line,7.32,line.length-5.611,ofs*(.5*w-.273),.116,'白')
  lanes.edge(b,line,6.871,line.length-6.173,ofs*(.5*w+.091),pitch=1.061)
 lanes.stripe(b,line,7.436,line.length-6.733,0,.129,'黄',3.771,2.811)
 for y in [-117.231,-68.61,66.531,84.391]:
  d=line.project(Point(*q.xy(57.311,y)))
  lanes.crossing(b,lanes.section(line,d),w,3.173,8,stop=0)
 for i in range(10):
  y=-115.852+i*21.277;x=63.657+.0021*y
  xy=q.xy(x,y)
  if sd.roadpg.distance(Point(xy))<.637:continue
  lanes.pole(b,*xy,soil.floor(*xy)-.061,q.a-pi*.5,6.187,banner=False)
 b.v=[(*q.inv(*v[:2]),v[-1]-q.z)for v in b.v]
 out(b,'球场外校道','在两处主入口和转角布置过街标线，顺三角网逐段贴合路面')
 rec.take('回到场地上空，复核田径场和网球场的色带、连通性与树墙',8,True,True)
def complete():ribbon();clearwalk()

