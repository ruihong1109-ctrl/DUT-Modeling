"""Main portico. Measured from the photographic grid. Working in metres.
Reuse a four-leaf transom module and its octagonal pendant in the two wings.
"""
from rectory import *
faceref='https://news.dlut.edu.cn/info/1011/148335.htm'
porch=F+'/门廊'
axisline=[(i-2.5)*4.114 for i in range(6)]
deck=1.196
def handle(b,x,y,z,h=.921,rad=.029):
 # The grips sit off the face of the door, on two capped brackets.
 for d in [0,h]:
  b.tube((x,y+.014,z+d),(x,y-.083,z+d),rad*1.491,'旧铜拉手',12)
  b.tube((x,y-.058,z+d),(x,y-.129,z+d),rad*1.76,'旧铜拉手',12,rad*1.063)
  b.cyl(x,y-.105,z+d-.083,rad*1.335,.169,'旧铜拉手',12)
  b.sphere(x,y-.105,z+d+(.086 if d else -.086),rad*1.358,rad*1.358,rad*1.524,'旧铜拉手',12,8)
 b.cyl(x,y-.105,z+.079,rad,h-.16,'老红木',12)
 for d in [.081,h-.111]:b.cyl(x,y-.105,z+d,rad*1.287,.032,'铜拉环',12)
def rosewood(b,x,y,z,w,h,npanel=4,detail=1,seed=6171):
 if '铜拉环' not in mats:
  material('铜拉环','bf9869',.267,.717)
  material('赭红漆','a2462d',.324,.131,0,.21,14.92,.001)
 r=Random(seed)
 for sd in [-1,1]:
  b.block(x+sd*(w*.5-.043),y+.059,z,.102,.263,h,'门线')
  b.block(x+sd*(w*.5-.069),y-.061,z,.084,.06,h-.046,'老红木')
 b.block(x,y+.059,z+h-.111,w,.263,.116,'门线')
 b.block(x,y-.061,z+h-.132,w-.07,.076,.121,'老红木')
 b.block(x,y+.037,z,w,.354,.026,'窗芯')
 pitch=(w-.224)/npanel;dz=(h-.183)*.25
 for j in range(npanel):
  xx=x+(j-(npanel-1)/2)*pitch
  for d in [-1,1]:
   b.block(xx+d*(pitch*.5-.033),y,z+.023,.064,.106,h-.153,'赭红漆')
   b.block(xx+d*(pitch*.5-.073),y+.003,z+.05,.022,.089,h-.235,'玻璃压条')
  for k in range(5):
   t=.106 if not k else .081
   ha=z+.059+k*dz
   b.block(xx,y,ha-.037,pitch-.121,.107,t,'老红木')
   if k==4:continue
   b.block(xx,y+.022,ha+.024,pitch-.122,.031,dz-.022,'老楼玻璃'+str(r.choice([3,5,5,4,7,8,11])if k==3 else r.choice([2,3,3,5,5,7,8])))
   for d in [.04,dz-.048]:
    b.block(xx,y+.003,ha+d,pitch-.121,.084,.024,'玻璃压条')
  if detail:
   sd=1 if j%2==0 else -1
   handle(b,xx+sd*(pitch*.5-.057),y-.056,z+h*.288,h*.436,.027)
   for hh in [.26,h*.5,h-.31]:b.cyl(xx-sd*(pitch*.5-.01),y-.047,z+hh-.048,.017,.091,'旧铜拉手',9)
def lamp8(b,x,y,z,size=1):
 a0=len(b.v)
 b.cyl(0,0,-.156,.508,.161,'门线',8,.619,False)
 b.cyl(0,0,-.304,.253,.254,'肉桂灯',8,.584,False)
 b.cyl(0,0,-.321,.256,.058,'门线',8,.312,False)
 b.cyl(0,0,-.327,.221,.016,'晴窗',8)
 for i in range(8):
  theta=2*pi*i/8;u,v=cos(theta),sin(theta)
  b.tube((.601*u,.601*v,-.051),(.26*u,.26*v,-.31),.013,'门线',8)
  a=theta+pi/8
  for d in [-1,1]:
   path=[]
   for p,t in [(0,.26),(.031,.283),(.041,.317),(.028,.343),(.011,.319)]:
    path.append((t*cos(a)-d*p*sin(a),t*sin(a)+d*p*cos(a),-.312+(t-.229)*.799))
   b.rail(path,.0051,'旧铜拉手',6)
 for i in [-1,1]:
  for j in [-1,1]:
   b.cyl(i*1.2046,j*1.003,-.019,.079,.03,'窗扉',14)
   b.cyl(i*1.2046,j*1.003,-.026,.059,.013,'晴窗',14)
 place(b,a0,x,y,z,0,size)
def stair(b,x,y,w,n,level=deck,datum=.106,d=.331,unit=.958):
 # y is the back edge of the highest step. Landings carry individual granite slabs.
 inc=(level-datum)/n
 for i in range(n):
  yy=y-(n-i-.5)*d
  top=datum+(i+1)*inc
  b.block(x,yy,-.109,w,d+.003,top+.034,'须弥座')
  num=round(w/unit)
  for j in range(num):
   xx=x+(j-(num-1)*.5)*w/num
   paver(b,xx,yy-.014,top,w/num,d+.03,'台阶火烧板',.004,.005,.076,2)
   for off in [.041,.064]:b.block(xx,yy-d*.5+off,top-.001,w/num-.012,.007,.002,'灰泥分缝')
 for sd in [-1,1]:
  xx=x+sd*(w*.5+.151)
  pts=[(y+.069,level+.195),(y-n*d-.139,datum+inc+.186),(y-n*d-.139,datum-.387),(y+.069,datum-.387)]
  st=len(b.v)
  solid_xz(b,Polygon(pts),-.151,.302,'须弥座')
  place(b,st,xx,0,0,pi*.5)
  b.beam((xx,y+.068,level+.209),(xx,y-d*n-.141,datum+inc+.204),.343,'檐部',.061)
def foundation():
 b=Mesh()
 w=23.475;d=5.969
 b.block(0,-d*.5,-.51,w,d,deck+.428,'须弥座')
 b.block(0,-d*.5,deck-.148,w+.085,d+.052,.089,'关山石')
 r=Random(592)
 for j in range(39):
  for i in range(10):
   x=(j-19)*w/39;y=-(i+.5)*d/10
   paver(b,x,y,deck,w/39,d/10,'graindark'+str(r.randrange(6))if j in [1,37]or i in [1,8]else 'grainlight'+str(r.randrange(6)),.005,.0036,.077,2)
 stair(b,0,-d,22.834,7)
 for sd in [-1,1]:
  x=sd*12.017
  b.block(x,-3.071,-.14,.592,6.137,1.636,'勒脚拉槽')
  b.block(x,-3.071,1.482,.676,6.23,.088,'浅米压顶')
  b.block(x,-3.071,1.567,.693,6.248,.048,'披水')
 send(b,'门前 · 七级踏步与落脚平台','将门口平台接到室内地坪，再铺七级火烧面花岗岩踏步',porch)
def behind():
 b=Mesh();r=Random(1426)
 doors=[(x,deck,3.265,3.378)for x in [-4.114,0,4.114]]
 glasses=[];holes=[rectangle(*u) for u in doors]
 for i in range(-2,3):
  x=i*4.114
  for k in [-1,1]:
   if abs(i)==2:glasses.append((x+k*.641,2.031,1.012,1.763))
   glasses.append((x+k*.663,5.11,1.226,1.984))
 holes.extend(rectangle(*t)for t in glasses)
 wall=box(-9.714,1.169,9.714,7.673)-unary_union(holes)
 solid_xz(b,wall.intersection(box(-10,0,10,4.733)),.004,.724,'老喷砂')
 solid_xz(b,wall.intersection(box(-10,4.733,10,8.2)),.004,.693,'东暖墙')
 b.block(0,1.991,deck-.118,19.412,4.077,.114,'关山石')
 for x,z,w,h in glasses:sash(b,x,z,w,h,r,detail=2,split=.756,glass=r.randrange(6))
 for xx in axisline[1:-1]:pier(b,xx,deck,.614,6.49,.246,'老喷砂')
 for x,z,w,h in doors:
  for side in [-1,1]:b.block(x+side*(w*.5+.054),-.079,z,.117,.214,h+.131,'浅米压顶')
  b.block(x,-.098,z+h+.013,w+.228,.256,.126,'肩墙')
  b.block(x,-.152,z+h+.139,w+.312,.398,.078,'披水')
 send(b,'门厅 · 五开间门墙','分开两侧窄窗、上亮和中间三组门，将洞口贯通墙身',porch,.007)
 b=Mesh()
 for k,(x,z,w,h) in enumerate(doors):
  rosewood(b,x,.125,z,w,h-.691,4,1,k+1146)
  b.block(x,.14,z+h-.675,w,.126,.687,'门线')
  for j in range(-2,2):
   for t in range(2):
    b.block(x+(j+.5)*(w-.184)*.25,.067,z+h-.604+.29*t,(w-.184)*.25-.034,.036,.254,'老楼玻璃'+str(r.randrange(5)))
 send(b,'门厅 · 十二扇木格玻璃门与拉手','按门扇近照细分漆木压条、四格玻璃、拉手与合页',porch,.004,ref=faceref)
def colonnade():
 b=Mesh();y=-4.718
 for i,x in enumerate(axisline):
  for h,w,t,m0 in [(0,1.14,.169,'须弥座'),(.159,1.064,.19,'勒脚拉槽'),(.343,.97,.081,'檐部'),(.417,.883,2.553,'老喷砂'),(2.965,.923,.067,'浅米压顶'),(3.027,.804,2.761,'肩墙'),(5.697,.898,.15,'浅米压顶'),(5.841,1.025,.13,'肩墙'),(5.964,1.128,.189,'檐部')]:
   b.block(x,y,deck+h,w,w,t,m0)
  for j in range(1,5):
   b.block(x,y,deck+.372+j*.522,.885,.885,.012,'灰泥分缝')
  b.block(x,(y+.19)*.5,7.007,.621,.21-y,.463,'浅米压顶')
  b.block(x,-.077,6.653,.632,.581,.588,'浅麂墙')
  if 0<i<5:
   b.block(x,y-.46,4.671,.146,.087,.541,'门线')
   b.cyl(x,y-.509,4.698,.109,.452,'肉桂灯',8)
   for h in [4.657,4.895,5.141]:b.cyl(x,y-.509,h,.121,.035,'旧铜拉手',8)
 for z,d,h,c in [(6.128,.428,.328,'檐部'),(6.462,.449,.062,'披水'),(7.149,1.016,.399,'肩墙'),(7.571,1.157,.137,'檐部')]:
  b.block(0,y,z,21.39,d,h,c)
  for sd in [-1,1]:b.block(sd*10.279,y*.5,z,d,-y,h,c)
 b.block(0,y*.5-.232,7.387,21.606,5.521,.168,'七十年')
 b.block(0,y*.5-.244,7.54,22.13,5.666,.578,'东暖墙',top='tar')
 bands(b,0,y-.59,7.783,21.998,1.112,True)
 for side in [-1,1]:
  st=len(b.v);bands(b,0,0,7.783,5.196,1.112,True);place(b,st,11.021*side,-2.712,0,pi*.5*side)
  b.block(side*10.802,-2.632,8.059,.385,5.116,.204,'浅麂墙')
 send(b,'六柱门廊 · 梁架与出檐','连接六根方柱、分层柱础和侧梁，檐头向外逐层挑出',porch,.012)
 b=Mesh()
 for j in range(5):
  x=(j-2)*4.114
  for i in range(3):
   w,d=3.623-i*.235,3.551-i*.226
   for sd in [-1,1]:
    b.block(x+sd*w*.5,-2.312,7.227+i*.062,.115,d+.111,.157-i*.032,'浅麂墙')
    b.block(x,-2.312+sd*d*.5,7.227+i*.062,w,.116,.157-i*.032,'浅麂墙')
  lamp8(b,x,-2.312,7.388,.961)
 send(b,'门廊 · 细木边八角灯','在五个藻井内加八角吸顶灯和周边筒灯',porch,ref=faceref)
 b=Mesh()
 for x,y,w,a,n in [(0,-5.448,20.57,0,5),(-10.285,-2.832,5.232,-pi*.5,1),(10.285,-2.832,5.232,pi*.5,1)]:
  st=len(b.v)
  for z,d,h in [(8.076,.412,.15),(8.218,.348,.083),(8.839,.362,.112),(8.946,.438,.056)]:
   b.block(0,0,z,w+.274,d,h,'浅米压顶' if z<8.94 else '檐部')
  for i in range(n+1):
   xx=(i/n-.5)*w
   b.block(xx,0,8.171,.371,.392,.782,'浅麂墙')
   b.block(xx,0,8.939,.474,.472,.114,'披水')
   if i==n:continue
   num=11 if n==1 else 9
   dx=(w/n-.302)/num
   for k in range(num):
    X=xx+.151+(k+.5)*dx
    b.block(X,0,8.249,.149,.143,.618,'檐部')
    b.block(X,0,8.255,.231,.192,.081,'浅米压顶')
    b.block(X,0,8.771,.232,.196,.079,'浅米压顶')
    b.cyl(X,0,8.334,.128,.264,'浅麂墙',8,.084)
  place(b,st,x,y,0,a)
 send(b,'门廊 · 透空石栏','沿屋顶前沿和两侧收边，逐跨排布短石栏、望柱和扶手',porch,.008)
def portico():
 finishes()
 if '关山石' not in mats:aggregate('关山石','cab9a2','958d83',.531)
 rec.chapter('门廊的五个开间','PORTICO   /   DETAILS',mq.xyz(0,-2.246,4.098),31.88,11,-114,39,6,.166)
 foundation();behind();colonnade()
