"""1963 · main building on the Lingshui axis. Coordinate scale inferred from
the historical front elevation, contemporary photos and plan. The central
field has nine pairs of windows and two single bays, not eleven pairs.
"""
from masonry import *
from finishes import aggregate
from motion import action
import urban,soil
mq=Frame(262.0,-253.4,3.65,.011)
MA=AXIS+'/主楼 · 1963'
F=MA+'/中楼'
W=MA+'/西侧楼'
E=MA+'/东侧楼'
P=MA+'/主楼广场'
central='547580516';west='300180512';east='300180514'
def send(b,note,op,group=F,width=0,code=central,ref='',n=5):
 d=info(code,'校史馆立面图配合现状照片推定开间、层高和材质')
 d['立面参考']=ref or 'https://dangan.dlut.edu.cn/info/1025/1054.htm'
 ob=mq.put(b,note,group,info=d,bevel=width)
 rec.take(op,n)
 return ob
def finishes():
 if '东暖墙'in mats:return
 for k,base,shade in [
 ('东暖墙','ddcaae','c2a381'),('老喷砂','ccb896','ab9174'),('浅麂墙','e2d2bd','cbb696'),('檐部','efdfc6','d4c6aa'),
 ('浅米压顶','e4d4b9','c4b08f'),('肩墙','eadbc5','dcc6a9'),('披水','c6b99e','96876f'),('须弥座','b4a691','8f7f69'),
 ('台阶火烧板','c0b9a7','867e70'),('勒脚拉槽','b4a183','97866e'),('拱心','dacca8','99846e'),('灰泥分缝','98816d','7c6853'),
 ('复古花台','bdb6ac','93918a'),('细灰砾','c8bfb6','9c9184'),('室外花石','aa8472','8d695a')]:
  aggregate(k,base,shade,.731 if k!='台阶火烧板'else .583)
 for k,c,ro,met in [('旧铜拉手','916541',.277,.748),('老红木','7e3221',.363,.118),('门线','4b2418',.457,.034),('玻璃压条','a7603c',.372,.076),('窗扉','4e4942',.428,.318),('暗褐窗框','554036',.38,.329),('窗芯','908a7a',.328,.189),('七十年','e6dac4',.276,.11),('门匾','483326',.358,.48),('门匾金','c6995c',.273,.632),('灰绿','747b6a',.802,.0)]:material(k,c,ro,met,0,.113,19.77,.001)
 for i,c in enumerate('333639 3c423d 434849 34434d 3c4850 4f595b 4a565b 60574c 6b7171 8a918a 939687 d5d6bd cdcab6 c7c0a6 d5cdb4'.split()):
  material('老楼玻璃'+str(i),c,.186 if i<10 else .268,.472 if i<10 else .285,0,.053,1.24,.001,True)
 material('晴窗','dbd4bb',.493,.135,.071);material('肉桂灯','f4d799',.282,.054,1.742)
 material('墙灰痕','7f7161',.783,.02)
def mainbase():
 fins=[box(-21.863,.04,21.863,14.506),box(-30.712,1.016,30.712,14.371),box(-58.29,1.69,58.338,9.671)]
 hall=Polygon([(-6.85,14.371),(2.122,14.371),(11.458,35.628),(7.662,37.052),(3.69,38.131),(.125,38.706),(-4.059,38.677),(-8.053,38.252),(-11.405,37.441),(-15.42,35.699)])
 pg=unary_union(fins+[hall])
 b=Mesh()
 b.extrude(pg.buffer(.356,join_style=2),-1.931,2.572,'须弥座','台阶火烧板')
 void=box(-9.707,-.829,9.707,1.04)
 b.extrude(pg.buffer(.186,join_style=2)-void,.631,.596,'勒脚拉槽')
 b.extrude(pg.buffer(.269,join_style=2)-void,1.197,.139,'檐部')
 b.extrude(pg.buffer(.154,join_style=2)-void,1.333,.124,'披水')
 send(b,'主楼 · 石勒脚','按前后轴线套合老图、扇形后厅与现有底图，放出石勒脚')
 b=Mesh()
 # Floor plates are set back from the fenestration.
 for j,h in enumerate([1.121,4.845,8.531,12.231,15.942,19.642,23.883]):
  w=21.675 if j==6 else 30.604 if j==5 else 57.883
  outline=unary_union(fins).intersection(box(-w,.159,w,14.616)).buffer(-.157)
  if j==1:outline=outline-box(-9.72,-2,9.72,1.453)
  b.extrude(outline,h-.141,.212,'concrete','roof'if j==6 else 'mossglass')
 for sd in [-1,1]:
  b.block(sd*13.677,7.389,1.091,15.921,9.176,22.581,'warmgrey')
  b.block(sd*25.948,8.031,1.224,7.69,9.443,19.033,'stone')
  b.block(sd*44.507,5.79,1.241,27.56,4.691,15.192,'stone')
 b.block(0,9.79,1.32,12.986,4.186,22.401,'stone')
 send(b,'中楼 · 逐级落下的楼板','依立面分开中楼六层、肩部五层和四层连廊')
 return hall
def pier(b,x,z,w,h,depth,main='肩墙',y=0,cap=True,foot=True):
 b.block(x,y-depth/2+.016,z,w,depth+.046,h,main)
 if foot:
  b.block(x,y-depth*.5,z-.04,w+.162,depth+.14,.216,'檐部')
  b.block(x,y-depth*.5,z+.179,w+.08,depth+.079,.071,'浅米压顶')
 if cap:
  b.block(x,y-depth*.5,z+h-.268,w+.065,depth+.089,.097,'浅米压顶')
  b.block(x,y-depth*.5,z+h-.168,w+.144,depth+.187,.118,'肩墙')
  b.block(x,y-depth*.5,z+h-.053,w+.264,depth+.268,.093,'檐部')
def bands(b,x,y,z,w,scale=1.,cap=False):
 nums=[(-.191,.137,.064,'披水'),(-.131,.242,.103,'浅米压顶'),(-.027,.339,.083,'肩墙'),(.057,.634,.132,'檐部'),(.189,.657,.044,'披水')]
 if cap:nums=[(-.147,.175,.104,'浅米压顶'),(-.045,.389,.131,'肩墙'),(.088,.321,.072,'披水'),(.16,.426,.153,'檐部'),(.314,.499,.084,'肩墙'),(.391,.533,.063,'披水')]
 for dz,d,h,c in nums:b.block(x,y-d*.5*scale+.008,z+dz*scale,w+d*scale*1.77,d*scale+.03,h*scale,c)
def sash(b,x,z,w,h,r,detail=2,split=.748,glass=None,coat='窗扉',opening=0,arch=False):
 # Compound frame and independent upper light within each rough opening.
 t=.182;y=.287
 m0=glass if glass is not None else r.choice([0,0,1,2,2,3,4,4,5,6,7,8,10])
 if arch:
  r0=w/2-.011
  top=z+h-r0
  pg=arched(x,z,w,h,r0,32)
  solid_xz(b,pg,y,.046,'老楼玻璃'+str(m0))
  for u in [-1,1]:b.block(x+u*(w*.5-.054),y-.074,z,.095,.149,h-r0,coat)
  b.rail([(a,y-.084,b0)for a,b0 in arcpath(x,z+h-.047,w-.093,r0-.046,28)],.066,coat,7)
  b.block(x,y-.076,top-.041,w,.144,.103,coat)
  for a in [pi/4,pi*.5,pi*.75]:
   b.beam((x,y-.087,top),(x+r0*cos(a),y-.087,top+r0*sin(a)),.041,coat,.061)
  for sd in [-1,1]:b.block(x+.278*w*sd,y-.094,z,.063,.136,top-z,coat)
  b.block(x,y-.094,z,w,.146,.072,coat)
 else:
  z1=z+split*h
  m1=(r.randrange(10,15) if r.random()<.657 else min(14,m0+3))
  b.block(x,.386,z,w+.025,.162,h,'inset')
  b.block(x,y,z+.027,w-.055,.05,h*split-.044,'老楼玻璃'+str(m0))
  b.block(x,y,z1+.019,w-.055,.05,h*(1.-split)-.043,'老楼玻璃'+str(m1))
  for s0 in [-1,1]:b.block(x+s0*(w/2-.028),y-.063,z,.069,.113,h,coat)
  for dz in [0.,h*split-.028,h-.058]:b.block(x,y-.061,z+dz,w,.108,.066,coat)
  if w>1.843:
   for dx in (-.243,.243):b.block(x+w*dx,y-.074,z,.054,.151,h*split,coat)
   b.block(x,y-.076,z+split*h,.059,.149,h*(1.-split),coat)
  elif detail and r.random()<.453:
   side=r.choice([-1,1]);roll=r.uniform(.089,.337)*w
   b.block(x+side*(.5*w-.052-roll/2.),y-.039,z+.052,roll,.014,h*split-.091,'老楼玻璃'+str(r.choice([8,9,12,13])))
   if detail>1:
    for j in range(2):b.block(x+side*(.5*w-.071-roll+j*.024),y-.047,z+.052,.012,.013,h*split-.091,'窗芯')
  if detail>=2:
   if m0 in [7,8,10]:
    h0=(.071*(7+m0%4))*(h*split-.084)
    b.block(x,y-.043,z+h*split-.049-h0,w-.146,.024,h0,'老楼玻璃'+str(min(m0+4,14)))
    b.block(x,y-.061,z+h*split-.061-h0,w-.134,.013,.023,'窗芯')
    for j in range(1,int(h0/.047)):
     b.block(x,y-.056,z+h*split-.049-h0+j*.047,w-.147,.008,.0051,'老楼玻璃'+str(m0))
   for side in [-1,1]:
    b.block(x+side*(w*.5-.081),y-.059,z+.061,.029,.124,h*split-.099,'窗芯')
    b.block(x+side*(w*.5-.008),t*.5,z+.031,.045,t,h-.034,'浅米压顶')
   for hi in [.067,h*split-.073,h*split+.054,h-.085]:
    b.block(x,y-.073,z+hi,w-.081,.107,.025,'窗芯')
   for i in [0,1]:
    b.cyl(x-w*.46,.127,z+.311+h*.443*i,.016,.11,'pewter',6)
   if opening:hinged(b,x,y-.098,z+.071,w-.152,h*split-.133,opening,'老楼玻璃'+str(m0),coat,.04)
  if detail:
   b.block(x,.094,z-.04,w+.133,.541,.066,'檐部')
   b.block(x,-.162,z-.089,w+.069,.054,.058,'披水')
   b.block(x,-.005,z+h+.005,w+.076,.118,.026,'浅米压顶')
def centralbody():
 # South elevation. Use a single perforated surface for each change in render/stone.
 r=Random(7947)
 openings=[];core=Mesh()
 for j in range(6):
  z=[1.841,5.522,9.232,12.968,16.649,20.471][j]
  h=[2.135,2.194,2.172,2.176,2.136,2.782][j]
  for u in range(20):
   i=(u+1)//2-5;d=1 if u%2==0 else -1
   x=3.913*i+d*.781
   if abs(i)==5:x=copysign(18.869,i)
   if j<=1 and abs(i)<3:continue
   w=1.316 if abs(i)<5 else 1.349
   openings.append((x,z,w,h,i,j))
 cut=[rectangle(x,z,w,h)for x,z,w,h,*tt in openings]
 cut+=[rectangle(0,.516,19.413,7.126)]
 remaining=box(-21.871,1.39,21.871,24.593).difference(unary_union(cut))
 for z1,z2,material0 in [(1.32,4.69,'勒脚拉槽'),(4.69,19.818,'东暖墙'),(19.818,25.6,'浅麂墙')]:
  solid_xz(core,remaining.intersection(box(-23,z1,23,z2)),0,.742,material0)
 send(core,'中楼 · 六层开窗墙','用老图校准九对双联窗与两侧单窗，在墙体上逐个开洞')
 for f0,f1 in [(0,3),(3,6)]:
  b=Mesh()
  for x,z,w,h,i,j in openings:
   if not f0<=j<f1:continue
   opening=.174 if (i,j)in [(-5,2),(4,1),(2,3),(-3,4)] and x<3.934*i else 0.
   sash(b,x,z,w,h,r,2,.738 if j!=5 else .72,opening=opening)
   if j and -5<i<5:
    for side in [-1,1]:b.block(x+side*(w/2+.031),-.012,z-.043,.037,.063,h+.098,'浅米压顶')
  send(b,'中楼 · '+('下层窗扇'if f0==0 else '高窗和亮子'),'在窗洞内嵌入金属框、上悬窗、窗帘和窗下披水')
 b=Mesh()
 for i in range(-5,5):
  x=(i+.5)*3.913
  start=4.821 if abs(x)>9. else 7.593
  pier(b,x,start,1.125,19.532-start,.276,foot=abs(x)>9.)
  pier(b,x,19.866,1.125,3.753,.226,cap=False,foot=False)
  if abs(x)>9.:pier(b,x,1.406,.962,3.304,.127,'勒脚拉槽',foot=False,cap=False)
 for side in [-1,1]:
  b.block(20.672*side,-.132,4.777,2.346,.387,14.933,'肩墙')
  b.block(20.672*side,-.081,19.931,2.346,.309,3.605,'肩墙')
  b.block(20.633*side,-.14,1.447,2.448,.396,3.304,'勒脚拉槽')
  for i in range(5):
   b.block(side*20.643,-.346,1.571+.631*i,2.391,.02,.018,'灰泥分缝')
  bands(b,side*15.923,-.127,4.652,11.897,.844)
 bands(b,0,-.125,19.691,43.82,.863)
 bands(b,0,-.041,23.591,43.819,.458)
 bands(b,0,-.036,24.445,43.817,1.014,True)
 send(b,'中楼 · 浅色壁柱、柱头和檐线','按影像恢复第五层转折的长檐线、整高壁柱和窗间浅槽',width=.014)

def classicalfield(b,x0,y0,a,w,n,nfloor,r,ht,mode='inner',det=1,upper=False):
 # A wing or passage between the shoulder and the perpendicular teaching wing.
 start=len(b.v);openings=[];glassset=[]
 pitch=w/n
 for i in range(n):
  x=(i-(n-1)*.5)*pitch
  for j in range(nfloor):
   z=1.692+j*3.748
   h=2.128 if j==0 else 2.321
   if mode=='shoulder':
    for u in (-1,1):glassset.append((x+u*.888,z,1.398,h,False))
   else:
    wd=min(pitch*.526,1.574)
    glassset.append((x,z,wd,h,False))
 for x,z,wd,h,ar in glassset:
  openings.append(rectangle(x,z,wd,h))
  sash(b,x,z,wd,h,r,det,.751,None,'暗褐窗框',opening=r.uniform(.124,.241)if r.random()<.032 and det>1 else 0)
 ashlar=box(-w*.5,1.371,w*.5,ht)-unary_union(openings)
 solid_xz(b,ashlar.intersection(box(-w,1.315,w,4.701)),0,.534,'勒脚拉槽')
 solid_xz(b,ashlar.intersection(box(-w,4.701,w,ht+.1)),0,.534,'东暖墙' if mode!='inner'else '浅麂墙')
 for j in range(1,n):
  x=(j-n*.5)*pitch
  pier(b,x,4.876,.766 if mode=='inner'else .612,ht-5.641,.232,cap=True,foot=False)
 if mode=='shoulder':
  for sd in (-1,1):b.block(2.986*sd,-.109,4.855,2.443,.316,ht-5.274,'肩墙')
 bands(b,0,-.044,4.695,w,.724)
 bands(b,0,-.023,ht-.468,w,.897,True)
 place(b,start,x0,y0,0,a)
def arms():
 q=mq;r=Random(5304)
 for sd,k,s1 in [(-1,west,'西'),(1,east,'东')]:
  b=Mesh()
  classicalfield(b,sd*26.291,1.009,0,8.825,1,5,r,20.422,'shoulder',2)
  classicalfield(b,sd*44.557,1.733,0,27.876,9,4,r,16.818,'inner',2)
  b.block(sd*30.564,5.954,1.448,.427,9.81,18.791,'肩墙')
  b.block(sd*21.706,6.344,1.421,.397,12.697,23.036,'肩墙')
  b.block(sd*21.712,13.463,1.421,.308,2.079,23.038,'肩墙')
  for rail in [sd*26.291,sd*44.557]:
   wd=8.818 if abs(rail)<33 else 27.718
   for i in range(1,6):
    b.block(rail,(1.006 if abs(rail)<33 else 1.73)-.009,1.511+i*.536,wd,.029,.022,'灰泥分缝')
  send(b,'主楼 · '+s1+'肩和连廊','参照老图确定'+s1+'肩双联窗和连廊窗列，转角处留出退台')
 # Rear wings, side returns, rear elevation and fan-shaped assembly hall.
 b=Mesh()
 for sd in (-1,1):
  classicalfield(b,sd*44.341,9.703,pi,27.491,9,4,r,16.829,'inner',1)
  classicalfield(b,sd*26.164,14.391,pi,8.689,2,5,r,20.416,'inner',1)
  classicalfield(b,sd*21.859,7.309,sd*pi*.5,14.379,4,6,r,24.421,'inner',1)
  ln=(-21.875,-6.58)if sd==-1 else (2.101,21.875)
  classicalfield(b,sum(ln)*.5,14.496,pi,ln[1]-ln[0],round((ln[1]-ln[0])/3.861),6,r,24.521,'inner',1)
 for j in range(-2,2):
  for f in range(2):win(b,-2.281+j*2.017,14.521,17.13+3.408*f,1.376,2.123,'老楼玻璃4','窗扉',pi,2)
 b.block(-2.281,14.167,15.372,8.989,.672,9.221,'东暖墙')
 send(b,'主楼 · 后立面与山墙','沿中楼后侧、山墙和连廊背面连续布窗')
def fanroom(hall):
 r=Random(1278);b=Mesh()
 b.extrude(hall,1.451,13.889,'浅麂墙','tar')
 b.extrude(hall.buffer(.266,join_style=2),15.339,.382,'檐部','roof')
 b.extrude(hall.boundary.buffer(.127,join_style=2),15.434,.418,'肩墙',top='披水')
 b.extrude(hall.buffer(-1.198,join_style=2),15.641,.375,'stone','zinc')
 shape=list(hall.exterior.coords)
 for k,(p,q)in enumerate(zip(shape,shape[1:])):
  if not k:continue
  dx,dy=q[0]-p[0],q[1]-p[1]
  width=hypot(dx,dy);a=atan2(dy,dx);x,y=mid(p,q)
  n=round(width/3.239);pitch=width/n
  st=len(b.v)
  for j in range(n):
   u=(j-(n-1)*.5)*pitch
   for f in range(3):win(b,u,0,2.02+3.954*f,min(1.747,pitch*.685),2.288,'老楼玻璃'+str(r.randrange(5)),'窗扉',0,2)
   b.block(u-pitch*.5,-.109,1.493,.382,.381,13.934,'肩墙')
  for h in [5.041,12.631,14.964]:b.block(0,-.057,h,width+.036,.316,.167,'檐部')
  place(b,st,x,y,0,a)
 b.block(-2.17,22.657,15.879,5.381,5.187,.839,'warmgrey',top='zinc')
 vents(b,-2.23,21.896,16.73,2)
 send(b,'主楼 · 扇形后厅','沿后厅曲面分段排窗，加上矮女儿墙和通风设备')
def roofworks():
 b=Mesh();r=Random(986211)
 for j,(x,y,z,w,d)in enumerate([(0,7.265,24.434,43.498,14.256),(-26.253,7.722,20.293,8.337,13.145),(26.253,7.722,20.293,8.337,13.145),(-44.12,5.613,16.723,27.923,7.673),(44.12,5.613,16.723,27.923,7.673)]):
  ht=.372
  roof(b,x,y,z,w,d,'浅米压顶','tar',ht)
  for side in [-1,1]:
   b.block(x+side*(w*.5+.167),y,z+ht,.227,d+.494,.081,'披水')
   b.block(x,y+side*(d*.5+.167),z+ht,w+.493,.237,.081,'披水')
  # Narrow seams of the rolled membrane and ridge flashing.
  n=max(3,round(w/1.25))
  for l in range(n):
   u=x+(l-(n-1)*.5)*w/n
   b.block(u,y,z+.029,.033,d-.147,.018,'bluegrey')
  for i in [-1,1]:
   x1=x+i*(w*.5-1.684)
   b.cyl(x1,y+2.14,z+.051,.207,1.013,'stonecold',12)
   b.cyl(x1,y+2.14,z+1.05,.241,.11,'zinc',12)
  if not j:
   b.block(x-7.386,y+1.63,z,5.644,3.52,1.481,'老喷砂',top='zinc')
   b.block(x+8.872,y+1.478,z,4.864,3.215,1.287,'老喷砂',top='zinc')
   for k in [-1,1]:
    b.cyl(k*9.742,1.388,z,.064,6.315,'silver',10,.029)
    b.cyl(k*9.742,1.388,z,.187,.477,'grey')
    for yy in [.16,14.389]:
     b.cyl(k*9.742,yy,-.12,.051,24.872,'灰绿',8)
   vents(b,-6.855,8.898,z+1.5,2)
  if j>2:
   for k in range(7):
    xx=x+(k-3)*2.03
    b.cyl(xx,y,z+.018,.413,1.081,'aluframe',12)
    b.cyl(xx,y,z+1.062,.479,.117,'inox',12)
    a=Vector((xx,y,z+1.143))
    b.tube(a,a+Vector((0,.081,.327)),.323,'silver',12,.422)
    b.cyl(xx,y+.083,z+1.469,.433,.095,'zinc',12)
 send(b,'主楼 · 设备间、风帽和顶层压边','对照两侧航拍，补齐屋脊、设备间和两列通风帽')
def body():
 urban.loaded.update([central,west,east]);finishes()
 rec.chapter('主楼的原始立面图','1963   /   MAIN BUILDING',mq.xyz(0,3.1,9.712),148.11,21,-121,49,15,.284)
 g=mainbase();centralbody();arms();fanroom(g);roofworks()

