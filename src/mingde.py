"""Mingde Road. Terrace, pedestrian paving and tree trenches at the arts centre."""
from hardscape import *
from culture import cq,cu,CU
rr=Random(2304)
def centreline(u):
 return -29.923+.01834*u
def cu_grade(x,y):
 return elev(*cq.xy(x,y))-cq.z
def treebay(b,x,y,w=1.69,angle=0):
 n=len(b.v)
 b.block(0,0,.087,w+.033,w+.033,.044,'frame')
 b.block(0,0,.129,w-.163,w-.163,.025,'darksoil')
 for j in [-1,1]:
  b.block(j*w*.5,0,.074,.133,w+.129,.117,'greystone')
  b.block(0,j*w*.5,.074,w-.137,.128,.117,'greystone')
  for k in range(13):
   u=k*.115-.69
   r0=sqrt(max(0,.12-u*u))
   b.block(u,j*(w*.25+r0*.5-.029),.139,.029,w*.5-.073-r0,.028,'iron')
  b.block(0,j*.492,.161,w-.128,.061,.017,'frame')
 b.rail([(*p,.161)for p in circle(0,0,.359,24)],.018,'iron',6,True)
 place(b,n,x,y,0,angle);drape(b,n,cq)
 count['tree_bays']+=1
def walkway(b,side):
 ys=centreline
 # Two paving fields. Warm recessed pavers opposite the stair and lighter along the avenue.
 for a,c in [(-122.483,-40.5),(-40.5,53.117),(53.117,123.94)]:
  close=a==-40.5
  length=c-a
  wid=(3.987 if side<0 else 2.864 if close else 4.343)
  mid1=(c+a)*.5;y0=ys(mid1)+side*(5.406+wid*.5)
  ang=atan(.01834);i=len(b.v)
  # Tessellate the subbase separately so all corners follow the grade.
  for q in np.arange(a,c,1.263):
   le=min(1.264,c-q)
   b.block(q+.5*le,ys(q+.5*le)+side*(5.405+wid*.5),-.122,le+.021,wid,.218,'jointred' if side>0 else 'jointgrey',ang)
  drape(b,i,cq)
  i=len(b.v)
  pave_rect(b,0,0,.109,length,wid,'grainrose'if side>0 else 'grainlight',(.308,.154)if close else (.419,.218),0,rule=lambda x,y,j,k:'graindark' if j%20==0 and side<0 else 'grainrose'if side>0 else 'grainlight',stagger=.5,seed=3+side,withbase=False)
  place(b,i,mid1,y0,0,ang)
  drape(b,i,cq)
  l=LineString([(a,ys(a)+side*5.462),(c,ys(c)+side*5.462)])
  kerbline(b,l,cq,.123,.181,'curb',1.007)
 for k in range(17):
  u=-114.11+14.027*k;v=ys(u)+side*5.223
  h=cu_grade(u,v)
  i=len(b.v)
  b.block(u,v,-.015,.931,.284,.067,'anthracite')
  for j in range(13):b.block(u+(j-6)*.069,v,.049,.023,.29,.013,'pewter')
  drape(b,i,cq)
def livingplaza():
 g='08 · 休闲广场与明德路'
 b=Mesh()
 # Alternating bands in the half-round square on the opposite side of the road.
 x=1.421;y=-39.394;z=-3.134
 rays=96;r=23.855
 disk=Polygon([(x,y)]+[(x+r*cos(t),y+r*sin(t))for t in np.linspace(pi,2*pi,rays+1)])
 b.extrude(disk,z-.147,.131,'stonecold','jointgrey')
 b.cyl(x,y-.178,z-.066,.452,.064,'stone',48)
 radii=list(np.linspace(.42,23.813,45));pat=[]
 for j in range(len(radii)-1):
  pat.append('grainlight' if j in (0,1,8,9,10,16,17,18,27,28,29,38,39,40,41) else 'graincream' if j==42 else 'graindark')
 ringstones(b,(x,y),z,(pi,2*pi),radii,pat,.778,.016,rr,thick=.066)
 for k in [0,5,10,15,20,25,30]:
  t=pi*(1+k/30);b.beam((x,y,z+.004),(x+(r-.22)*cos(t),y+(r-.22)*sin(t),z+.004),.106,'pumice',.023)
 for a in [pi*1.188,pi*1.5,pi*1.812]:
  x0=x+22.584*cos(a);y0=y+22.584*sin(a)
  b.cyl(x0,y0,z-.019,.216,.061,'anodized',18)
  b.cyl(x0,y0,z+.037,.161,.013,'lamp',18)
 cu(b,'弧形拼花铺地','按航拍中明德路西侧的半圆广场，切出浅色环带和放射缝',g)
 b=Mesh()
 # Small low walls are separated at the radial entrances.
 for k in range(4):
  t0=pi*(1+k*.25)+.049;t1=t0+.695
  P=LineString([(x+24.78*cos(t),y+24.78*sin(t))for t in np.linspace(t0,t1,22)])
  base=P.buffer(.956,cap_style='flat')
  bed(b,base,z+.371,'park','greystone',.597,.217)
  hedge_curve(b,P,z+.342,.922,.458,'hedge',rr,2.672)
  for frac in [.19,.5,.81]:
   xx,yy,a=section(P,P.length*frac)
   bench(b,xx-sin(a)*1.558,yy+cos(a)*1.558,z+.005,a+pi,2.521,'cedar')
   specimen(cq,xx,yy,z+.323,'maple',rr.uniform(6.08,7.32),rr.uniform(4.3,5.262),zone=CU)
 for d in [-1,1]:
  for k in range(7):
   u=x+d*(24.412+k*.612)
   b.block(u,y-1.424,z-.03,.31,3.036,.047,'greystone')
  xx=x+d*28.16;h=cu_grade(xx,y)
  park_lamp(b,xx,y,h,3.47)
 for i in [1,2]:
  for j in range(3):
   a=pi*(1+(i+j*.31)/3.827)
   xx=x+4.882*cos(a);yy=y+4.882*sin(a)
   b.cyl(xx,yy,z-.036,.109,.061,'graphite',16);b.cyl(xx,yy,z+.024,.087,.014,'lamp',12)
 exclude(cq,disk.buffer(2.236))
 cu(b,'弧形花坛、休息座椅和地灯','给不同方向留出入口，摆入十二组弧线上的座凳和数列地灯',g)
def cu_streetlamp(b,x,y,z,side):
 i=len(b.v)
 b.cyl(0,0,-.19,.197,.375,'base',10)
 b.cyl(0,0,.029,.114,1.998,'indigo',12,.097)
 b.cyl(0,0,1.97,.103,5.824,'aluframe',14,.061)
 b.cyl(0,0,7.737,.083,.235,'bronze',12,.066)
 b.block(0,0,.23,.216,.225,.314,'indigo')
 for k in range(3):b.block(0,-.115,.265+.033*k,.119,.011,.012,'anodized')
 pts=[(0,-side*.041,5.318),(0,-side*.29,5.958),(0,-side*.674,6.529),(0,-side*1.257,7.009),(0,-side*2.333,7.561)]
 strand(b,pts,[.068,.067,.061,.058,.043],'anodized',9)
 b.beam((0,-side*1.998,7.349),(0,-side*2.852,7.74),.224,'indigo',.135)
 b.beam((0,-side*2.076,7.331),(0,-side*2.795,7.647),.197,'enamel',.035)
 b.beam((0,0,6.653),(0,-side*1.281,7.023),.034,'aluframe',.045)
 place(b,i,x,y,z,.01834)
 streetlighting.append((*cq.xyz(x,y,z),7.246,cq.a+.01834+(pi if side<0 else 0)))
def forecourt():
 g='08 · 休闲广场与明德路'
 rec.chapter('明德路西侧休闲广场','MINGDE ROAD',cq.xyz(5.168,-39.18,-3.09),128,46,222,64,7,.481)
 livingplaza()
 for d in [-1,1]:
  b=Mesh();walkway(b,d)
  cu(b,'西侧步道' if d<0 else '门前砖道','分块铺装路缘石、错缝小砖和雨水箅子',g)
 b=Mesh()
 for d in [-1,1]:
  for k in range(33):
   x=-119.382+k*7.438+(.724 if d<0 else 0)
   y=centreline(x)+6.791*d
   if d>0 and -16.614<x<19.137:continue
   if d<0 and -2.885<x<5.113:continue
   treebay(b,x,y,1.534,atan(.01834))
   specimen(cq,x,y,cu_grade(x,y)+.154,'plane',rr.uniform(10.67,13.85),rr.uniform(6.221,7.29),zone=CU)
 for k in range(8):
  d=1 if k%2==1 else -1
  x=-101.211+k*29.746
  if -14<x<18:x=19.627
  y=centreline(x)+5.891*d
  cu_streetlamp(b,x,y,.065+cu_grade(x,y),d)
 cu(b,'梧桐树穴和蓝脚弯臂灯','依次铺设两列树篦，按台阶位置断开树列和路灯',g)
 b=Mesh()
 # Guard exposed edges at raised terraces and carry the grades to earth.
 for aa,bb,y0 in [(-117.671,-51.65,-10.571),(-51.65,-39.66,-10.571),(54.446,121.173,-7.604)]:
  stair_rail(b,(aa,y0,.021),(bb,y0,.021),1.139,'iron',.168)
 for s0,s1,h0 in [(-119.52,-50.881,-10.69),(67.275,119.66,-7.732)]:
  for k in np.arange(s0,s1,6.112):
   xx=k+2.734;yy=h0-1.314;z=cu_grade(xx,yy)
   j0=len(b.v)
   b.block(xx,yy,-.231,6.119,2.214,.422,'stone',top='park')
   b.block(xx,yy-.966,-.133,6.119,.218,.461,'stone',top='pumice')
   drape(b,j0,cq)
   for j in [-1,0,1]:
    xc=xx+j*1.944
    hedge(b,xc,yy,cu_grade(xc,yy)+.168,2.136,1.425,rr.uniform(.746,1.261),m='hedge',rr=rr)
   specimen(cq,xx,yy,cu_grade(xx,yy)+.19,'crepe',rr.uniform(3.713,5.612),2.661,zone=CU)
 for xx in [-68.932,-46.18]:
  bed(b,box(xx-2.066,29.048,xx+2.066,46.94),.251,'grass','pumice',.39)
  hedge(b,xx,39.667,.173,3.069,11.364,.742,m='juniper',rr=rr)
  for y in [32.69,38.662,44.473]:specimen(cq,xx,y,.203,'lilac',3.681,2.976,zone=CU)
 stair_rail(b,(-93.571,48.007,.011),(-29.23,48.007,.011),1.112,'frame',.14)
 # East parking spaces placed in the open bays beyond the entrance.
 for x0,x1 in [(-91,-39),(36,95)]:
  for xx in np.arange(x0,x1,2.73):
   j=len(b.v);b.block(xx,52.784,-.049,.109,5.138,.109,'line')
   b.block(xx+.652,51.097,-.015,.728,.164,.164,'iron')
   b.block(xx+1.917,51.097,-.015,.728,.164,.164,'iron')
   for us in [.552,.749,1.818,2.016]:b.block(xx+us,51.097,.044,.104,.176,.114,'ochre')
   drape(b,j,cq)
 cu(b,'绿化槽、栏杆和东侧停车带','在台地落差处加栏杆，按坡面做车位和限位墩',g,True)
 pg=Polygon([(x,centreline(x)+9.741)for x in [-123,124]]+[(x,centreline(x)-9.842)for x in [124,-123]])
 handwalk(cq,pg);exclude(cq,pg)

