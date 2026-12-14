"""An original floating wind study. The reference documents a student
event in this hall. Placement and motion are illustrative, not a permanent exhibit
or a reproduction of any team's test data."""
from towing import *
import rig
from arbor import grow
from mathutils import Euler
sourcewind='https://naoe.dlut.edu.cn/info/1069/13041.htm'
study=group+'/海上风能 · 竞赛印象'
centre=(.167,-31.917,surf)
heading=.142
hub=(.0,-.128,1.23)
span=.798
def windcell(b,r):
 # The three little floats, their triangular braces and the instrument mast.
 for z,r0,r1,height,m in [(-.264,.159,.109,.243,'poolBrass'),(-.026,.109,.102,.324,'poolGold'),(.284,.112,.116,.027,'poolGold'),(.302,.072,.056,.108,'poolSteel'),(.401,.039,.031,.808,'poolBlack'),(1.177,.037,.037,.038,'poolSteel')]:
  b.cyl(0.,0.,z,r0,height,m,36,r1)
 for i in range(3):
  a=tau*i/3.-.294
  def at(p,z,j=a):return (cos(j)*p,sin(j)*p,z)
  x,y,z=at(.567,0.)
  b.cyl(x,y,-.218,.097,.282,'poolBrass',25,.086)
  b.cyl(x,y,.051,.089,.019,'poolGold',25)
  for z1 in [-.147,.101]:
   b.tube(at(.049,z1),at(.562,.021 if z1>0 else -.117),.018,'poolGold',11)
  b.tube(at(.069,.259),at(.57,.04),.022,'poolGold',15)
  b.tube(at(.567,-.019),at(.567,-.019,a+tau/3),.013,'poolBrass',12)
  b.cyl(x,y,.067,.019,.009,'poolSteel',8)
  for k in range(7):
   ang=a+.098+k*.862
   b.cyl(x+.058*cos(ang),y+.058*sin(ang),.067,.004,.006,'poolSteel',6)
 # Signal line wraps twice round the mast, then dives into a gland at the base.
 for j in range(5):
  z=.326+j*.0171
  b.rail([(.062*cos(a),.062*sin(a),z+.0171*a/tau)for a in np.linspace(0.,tau,29)],.0076,'poolWarm',6)
 for k in range(3):
  p=[(.037*cos(.46*k+.115),.037*sin(.46*k+.115),.411)]
  for j in range(20):
   t=j/19
   p.append((.052+.137*t+.045*sin(pi*t),.015*k+.231*t,.41-.517*t+.056*sin(pi*t)+.0062*cos(6*pi*t)))
  b.rail(p,.0027,['poolBlack','poolDrive','silver'][k],6)
 # Machined test head with a perforated silver support, pickups and output lead.
 b.block(0.,.031,1.17,.073,.249,.077,'poolSteel')
 b.block(0.,.006,1.178,.054,.181,.032,'poolCloud')
 b.tube((0.,-.095,1.23),(0.,.087,1.23),.045,'poolSteel',24)
 b.tube((0.,-.133,1.23),(0.,-.079,1.23),.023,'poolDark',18)
 b.tube((0.,.069,1.23),(0.,.178,1.23),.032,'poolBlack',21)
 for j in range(10):
  y=.081+j*.0082
  b.tube((0.,y,1.23),(0.,y+.0036,1.23),.036,'poolSteel'if j==1 else 'poolDark',18)
 for sg in [-1,1]:
  b.block(sg*.043,.004,1.157,.009,.142,.106,'poolSheen')
  for ii in range(4):
   for jj in range(2):b.tube((sg*.045,.037*ii-.053,1.187+.048*jj),(sg*.053,.037*ii-.053,1.187+.048*jj),.009,'poolSeal' if ii in (1,2)else 'silver',6)
 for j in [-1,1]:
  b.rail([(j*(.012+.05*sin(t*pi)),.176*cos(.5*pi*t)+.061*sin(2*pi*t),1.236-.267*t)for t in np.linspace(0.,1.,22)],.0035,'poolDrive' if j==1 else 'poolSeal',6)
 return b
def blade_surface(b):
 # A swept, twisted wing section with a rounded nose and thin trailing edge.
 b.tube((0.,-.039,.0),(0.,.024,.0),.046,'poolSteel',27,.053)
 b.tube((0.,-.048,.0),(0.,-.037,.0),.033,'poolPrimer',18,.031)
 b.tube((0.,-.062,.0),(0.,-.046,.0),.014,'poolDark',8)
 bladecolor='rotorPearl'
 for k in range(3):
  a=k*tau/3.
  start=len(b.v)
  b.cyl(0.,0.,.027,.0173,.056,'poolSteel',14,.0187)
  b.block(0.,.0,.041,.031,.049,.039,'poolSheen')
  for j in range(2):
   b.tube((0.,-.031,.043+j*.02),(0.,-.019,.043+j*.02),.0053,'poolSeal',7)
  ii=len(b.v)
  n=22
  station=34
  for j in range(station):
   t=(1.-cos(pi*(j/(station-1))))*.5
   z=.074+(span-.074)*t
   w=np.interp(t,[0.,.066,.191,.337,.63,.846,.96,.99,1.],[.023,.053,.078,.073,.056,.041,.032,.022,.002])
   theta=.081+.459*(1-t)**2.617
   tk=.109+.43*exp(-t*19.)
   for i in range(n):
    phi=tau*i/n;u=(1.-cos(phi))*.5
    v=5*tk*(.2969*sqrt(u)-.126*u-.3516*u*u+.2843*u**3-.1015*u**4)
    v=copysign(v,sin(phi))+.027*4*u*(1.-u)
    x=w*(u-.36)
    b.v.append((x*cos(theta)-w*v*sin(theta)-.025*t*t, x*sin(theta)+w*v*cos(theta)-.018*t,z))
   if j:
    for i in range(n):
     u=ii+(j-1)*n+i;v=ii+(j-1)*n+(i+1)%n
     b.face((u,v,v+n,u+n),bladecolor,True)
  b.face(range(ii+n-1,ii-1,-1),bladecolor)
  b.face(range(ii+n*(station-1),ii+n*station),bladecolor)
  tilted(b,start,(0.,0.,0.),'Y',a)
def margin():
 b=Mesh();r=Random(2063)
 # The dark high-water stripe and mineral stains on the masonry facing.
 for sg in [-1,1]:
  x=sg*3.488
  for j in range(160):
   y=j-79.5
   b.block(x,y,surf-.016,.017,1.,.108+r.uniform(-.006,.004),'watermark')
   b.block(x,y,surf+.086,.015,.997,.122,'calcite')
   for k in range(5):
    width=r.uniform(.012,.049);height=r.uniform(.031,.191);u=y+r.uniform(-.47,.47)
    b.block(x-sg*.01,u,surf+.228-height,width*.23,width,height,'watermark')
  for j in range(-6,7):
   y=j*10.+2.941
   b.cyl(sg*3.392,y,surf-.16,.022,.554,'poolWarm',9)
   b.tube((sg*3.392,y,surf+.389),(sg*3.513,y,surf+.389),.018,'poolWarm',9)
   b.cyl(sg*3.392,y,surf+.347,.041,.092,'poolSteel',10)
 for j in range(6):
  # A rack of small tank models along the west wall, just behind the cable route.
  y=-44.811+5.926*j;x=-6.181
  for dy in [-1.733,1.733]:
   for dx in [-.312,.312]:b.block(x+dx,y+dy,deck,.055,.052,2.022,'poolSupport')
   for z in [.556,1.274,1.981]:b.block(x,y+dy,z,.725,.062,.077,'poolSteel')
  for z in [.591,1.301,2.009]:
   for dx in [-.281,.281]:b.block(x+dx,y,z,.043,3.672,.066,'poolSupport')
   if r.random()<.172:continue
   for sy in [-1.332,1.332]:
    b.block(x,y+sy,z+.062,.535,.084,.088,'cedar')
   base=len(b.v)
   n=23;apron=r.uniform(.844,1.032)
   for k in range(n):
    f=k/(n-1);w=.294*(.113+.891*sin(.034*pi+f*.946*pi)**.618);h=.158+.081*(2.*f-1)**2
    for u,v in [(-1.,1.),(-.994,.41),(-.761,.06),(0.,0.),(.761,.06),(.994,.41),(1.,1.),(0.,1.)]:
     b.v.append((x+u*w,y+(f-.5)*4.246*apron,z+.106+h*v))
   color0=r.choice(['poolGold','poolBrass','poolIbis','poolWhite','poolSteel','poolWhite'])
   for k in range(n-1):
    for i in range(8):
     a=base+k*8+i;c=base+k*8+(i+1)%8
     b.face((a,a+8,c+8,c),'poolWarm'if i>5 else color0,True)
   b.face(range(base+7,base-1,-1),color0)
   b.face(range(base+(n-1)*8,base+n*8),color0)
 emit(b,'干舷水迹与模型架','参考新的池边近照补回水痕、竖尺和靠墙存放的试验模型',6)
def instrument():
 swatch()
 material('rotorPearl','edeee8',.277,.073,0.,.043,8.137,.00004)
 aggregate('calcite','9a9b90','50524f',.666)
 aggregate('watermark','66664e','313e32',.373)
 margin()
 rec.chapter('漂浮的风机模型','WIND ON WATER',F.xyz(*centre),3.16,11,-91,33,3,.15)
 rec.view=lambda t:(F.xyz(1.4-2.718*t,centre[1]-3.427,1.609-.22*t),F.xyz(.138,centre[1],1.083),33.248)
 loc=F.xyz(*centre)
 b=Mesh();windcell(b,Random(4))
 float0=b.emit('风能试验 · 浮台与测杆',study,loc,F.a+heading,info={'照片依据':sourcewind,'说明':'2024年参观及竞赛照片启发的演示场景，试验装置并非常设。尺寸与转速属估算。'})
 rec.take('依据竞赛影像搭出黄色浮体，接上测杆和信号线',8)
 b=Mesh();blade_surface(b)
 rotor=b.emit('风能试验 · 三翼叶轮',study)
 rotor.parent=float0;rotor.location=hub
 rec.take('逐段改变弦长和扭转角，三片叶片共用一个旋转轴',8)
 # Tiny vertical motions of a moored platform, rigidly coupled to the hub.
 # Vary the speed with a slow sinusoid. Angles are integrated analytically.
 dur=24.
 t=np.arange(0,721)/30.
 wobble=np.column_stack((.00331*np.sin(t*tau*11/dur),.00228*np.sin(t*tau*13/dur+.127),F.a+heading+.0091*np.sin(t*tau*3/dur)))
 drift=np.column_stack((.00251*np.sin(t*tau*5/dur+.91),.0036*np.sin(t*tau*4/dur),.0026*np.sin(t*tau*9/dur+.69)+.00136*np.sin(t*tau*13/dur-.11)))
 rig.curves(float0,'风能试验 · 轻涌',{'rotation_euler':wobble,'location':np.asarray(loc)+drift},offset=1)
 theta=t*tau*7/dur+.071*np.sin(2*tau*t/dur)-.288
 rig.curves(rotor,'风能试验 · 叶轮',{'rotation_euler':np.column_stack((0*t,theta,0*t))},offset=1)
 for o in [rotor,float0]:
  for fc in o.animation_data.action.fcurves:fc.modifiers.new('CYCLES')
 rec.take('让浮台与测杆随波动同步倾斜，核对叶片和水面净距',7,True,True)
 rec.view=None
def tankplants():
 # A renewable row of deciduous trees by the east bank of windows.
 rec.chapter('实验楼窗外','THROUGH THE WINDOWS',F.xyz(9.641,21.0,5.721),145,31,-26,47,4,.217)
 r=Random(54368)
 b=Mesh()
 for j in range(23):
  x=39.416-j*.196;y=8.6+j*7.587
  if j==7:y-=1.72
  z=soil.floor(x,y)
  k=r.choice(['plane','ginkgo','maple','plane','ginkgo','broad'])
  height=r.uniform(7.414,10.594)
  w=min(r.uniform(4.318,6.015),bldg[E4][0].distance(Point(x,y))*1.652)
  ob=grow(x,y,z-.047,k,height,w,7214+j,group+'/东廊林木',r.uniform(0.,tau),1,j%2)
  ob['地表高程']=z
  g=rect(x,y,1.485,1.591,F.a)
  kerb(b,g,z+.103,.314,.166,'grey','stone',.65,1)
  if j==11:rec.take('种下东面窗外的一列乔木，留出沿街的退让空间',6)
  if j%3==0:park_lamp(b,x+.237,y+2.952,soil.floor(x+.237,y+2.952)-.041,5.241)
 b.emit('试验池 · 路灯和树池',group+'/东廊林木',origin=(38.,95.,8.5))
 rec.take('沿实验楼的道路补回树池、路灯和步道收边',6,True,True)
def full():
 tank()
 instrument()
 tankplants()
 shop()

