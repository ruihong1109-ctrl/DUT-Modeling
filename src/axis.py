from architecture import *
def main_building():
 group=AXIS+'/主楼 · 1963'
 # Looking north from Shuyang Road; origin on the front of the central block.
 q=Frame(262.0,-253.4,3.65,radians(.63))
 def send(b,n,t,bev=0,k='547580516',frames=6):
  q.put(b,n,group,bevel=bev,info=info(k));rec.take(t,frames)
 rec.chapter('主楼的五段立面','MAIN BUILDING',q.xyz(0,-8,9),198,27,-86,44,15,.37)
 b=Mesh();b.block(0,7.5,-1.6,117,10.8,2.63,'base');b.block(0,7,-1.6,46.3,16.9,2.67,'warmgrey')
 send(b,'主楼 01 · 勒脚','放样中轴，砌筑石材基座',.06)
 b=Mesh()
 b.block(0,7.85,.88,44.2,15.7,23.29,'limestone',top='roof')
 b.block(0,13.2,23.97,37,4,1.12,'sandstone',top='roof')
 b.block(0,20,0,9,11,17.7,'limestone',top='zinc')
 fan=[(-5,15), (5,15)]+[(36*cos(a),2+36*sin(a))for a in np.linspace(1.18,pi-1.18,17)]
 slab(b,fan,-.4,15.8,'limestone','zinc')
 send(b,'主楼 02 · 中楼与扇形后厅','中央体量升高，向北接出扇形后厅',.055)
 b=Mesh()
 for d in [-1,1]:
  b.block(d*26.35,7.2,-.14,8.75,13.1,20.9,'cream',top='roof')
  b.block(d*45.6,7.45,.45,29.9,10.5,16.7,'limestone',top='roof')
  b.block(d*45.5,7.35,.1,30.1,10.9,1.0,'warmgrey')
  b.block(d*45.5,7.4,15.68,30,10.9,.26,'cream')
 send(b,'主楼 03 · 肩部与侧廊','对称延展肩部与两侧连廊',.048)
 for side,nam,k in [(-1,'西','300180512'),(1,'东','300180514')]:
  b=Mesh();w=16 if side==-1 else 13.3
  b.block(side*(57.6+w/2),-13.5,-.8,w,75,18.2,'limestone',top='zinc')
  b.block(side*(57.6+w/2),-13.5,-.5,w+.68,75.7,1.55,'base')
  b.block(side*72.8,15.25,-.8,28.8,20,18.65,'limestone',top='zinc')
  b.block(side*72.7,-46.5,-.9,29.6,18.7,18.5,'limestone',top='zinc')
  b.block(side*72.8,-46.5,-.5,30.1,19,1.32,'base')
  b.block(side*64.6,-55.99,0,11.4,.7,17.15,'cream')
  send(b,'主楼 04 · '+nam+'侧楼',nam+'翼向广场南侧围合',.055,k)
 b=Mesh()
 for f in range(6):
  for j in range(-5,6):
   if f==0 and abs(j)<3:continue
   for h in [-1,1]:
    x=j*3.83+h*.81
    win(b,x,0,1.42+3.80*f,1.25,2.39 if f!=5 else 2.27,['smoked','steelglass','deepglass','lakeglass'][(j*7+f*3+h)%4],'pale',0,3)
 for side in [-1,1]:
  facade(b,side*26.3,.63,.97,7.2,2,5,3.8,2.12,1.97,fr='pale',style=3)
  facade(b,side*44.2,2.2,.66,25.2,7,4,3.85,2.22,1.83,fr='cream',style=3)
 send(b,'主楼 05 · 纵向双联窗','按开间排布六层双联窗与横向窗梃')
 b=Mesh()
 for j in range(-6,6):
  x=(j+.5)*3.83
  if abs(x)>22:x=copysign(21.44,x)
  b.block(x,-.244,.8,.62,.66,19.35,'cream')
  b.block(x,-.33,19.73,.88,.82,.46,'chalk')
  b.block(x,-.27,.78,.93,.86,.34,'sandstone')
  b.block(x,-.18,20.42,.54,.52,3.47,'cream')
 for side in [-1,1]:
  for i in range(8):
   x=side*(31.6+i*3.6)
   b.block(x,2.04,.7,.49,.64,15.87,'cream')
  for i in (-1,1):b.block(side*(26.36+i*4.04),.35,.75,.76,.69,19.7,'cream')
 for z,h,d,w,m in [(4.2,.15,.36,44.25,'sandstone'),(19.92,.52,1.1,44.93,'cream'),(20.45,.2,1.35,45.1,'chalk'),(23.89,.65,1.2,45.13,'cream'),(24.5,.19,1.42,45.4,'chalk')]:
  b.block(0,-.25,z,w,d,h,m)
 send(b,'主楼 06 · 壁柱与线脚','叠加浅色壁柱、柱头和分层檐口',.024)
 b=Mesh()
 for side in [-1,1]:
  w=16 if side==-1 else 13.3
  for j,(x,angle) in enumerate([(side*57.6,-side*pi/2),(side*(57.6+w),side*pi/2)]):
   # x is interior or exterior face of the north–south wing
   facade(b,x,-16,.78,41.3,12,4,3.93,2.1,1.74,angle,'white',2,col=True,seed=517+j)
  facade(b,side*72.7,-55.87,.77,27.25,8,4,3.93,2.22,1.97,fr='white',style=2)
  for u in [-46.5,15.25]:facade(b,side*87.28,u,.86,16.8,5,4,3.94,2.1,1.74,side*pi/2,'white',2)
  facade(b,side*64.6,-56.37,.73,10.7,3,4,3.95,2.38,2.09,fr='white',style=3,col=True)
  facade(b,side*57.54,-46.1,.75,16.85,5,4,3.96,2.19,1.86,-side*pi/2,'white',2,col=True)
  facade(b,side*57.54,16.35,.75,15.6,4,4,3.96,2.36,2.09,-side*pi/2,'white',2,col=True)
  for u in [(-40 if side<0 else -32)]:
   facade(b,side*73,25.28,.7,26.7,8,4,3.9,2.1,1.9,pi,'white',1)
  facade(b,side*45.0,12.77,.66,25.7,7,4,3.85,2.1,1.88,pi,'white',1)
  facade(b,side*14,15.78,.87,14.8,4,6,3.81,2.33,2,pi,'white',2)
  facade(b,side*22.1,7.85,.86,13.2,4,6,3.81,2.12,1.7,side*pi/2,'white',2)
 send(b,'主楼 07 · 侧楼窗组','延续两翼窗列和端部转角')
 b=Mesh()
 for j in range(5):
  x=(j-2)*3.85
  b.block(x,-.12,.78,3.53,.4,4.85,'mahogany')
  for h in [-1,1]:
   win(b,x+h*.81,-.337,1.18,1.22,2.03,'smoked','cedar',0,2)
   win(b,x+h*.81,-.337,3.63,1.29,1.28,'steelglass','cedar',0,2)
   b.cyl(x+h*.17,-.6,1.29,.034,1.1,'gold',8)
 steps(b,0,-9,.01,23.2,5,.91,7,'pavers');b.block(0,-2,.01,23.2,4,.92,'pavers')
 for j in range(-3,3):
  x=(j+.5)*3.85
  for y in [-4.0,-1.18]:
   b.block(x,y,.85,.96,.94,5.09,'sandstone')
   for z,w,h in [(.9,1.23,.38),(5.32,1.14,.37),(5.64,1.25,.21)]:b.block(x,y,z,w,w,h,'cream')
 b.block(0,-2.7,5.77,21.8,5.8,.68,'sandstone')
 b.block(0,-2.69,6.41,22.26,6.18,.23,'cream')
 b.block(0,-2.69,6.64,22.5,6.39,.23,'warmroof')
 sign(b,'大连理工大学',0,-5.626,6.12,6.1,.52,'mahogany',.07)
 send(b,'主楼 08 · 门廊与台阶','补入石阶、六列廊柱与木框门',.012)
 b=Mesh()
 for d in [-1,1]:
  w=16 if d<0 else 13.3
  roof(b,d*(57.6+w/2),-14,17.45,w,49,'cream','zinc',.44)
  roof(b,d*72.7,-46.5,17.67,29.6,18.7,'cream','zinc')
  roof(b,d*72.8,15.25,17.9,28.8,20,'cream','zinc')
  roof(b,d*45.2,7.45,17.2,28.93,10.5,'cream','roof')
  roof(b,d*26.37,7.2,20.82,8.73,13.1,'cream','roof')
  vents(b,d*66,-36,17.59,3,1.26,1.19,pi/2)
  for yy in [-22,-8,18]:
   b.block(d*65.6,yy,17.64,2.2,2.3,1.26,'concrete',top='silver')
  for j in range(8):
   x=d*(32.6+3.15*j);b.cyl(x,3,17.2,.19,1.8,'enamel',10)
 roof(b,0,7.85,24.64,44.38,15.88,'cream','roof')
 for j in (-1,1):vents(b,16*j,7.2,24.72,3)
 b.block(0,11,24.6,11,4,1.6,'limestone',top='slate')
 send(b,'主楼 09 · 屋顶构件','收边屋面，排列机箱与通风帽')
 main_plaza(q,group)
def main_plaza(q,group):
 b=Mesh()
 b.block(0,-62.5,-.1,63.8,123.6,.16,'tile')
 for x in range(-31,32,2):b.block(x,-62.5,.061,.028,123.4,.01,'warmgrey')
 for y in range(-123,-4,2):b.block(0,y,.06,63.73,.034,.012,'warmgrey')
 for u in [-1,1]:
  for i in [6.9,13.6,22.8,30.9]:
   b.block(u*i,-25,.075,.65,44,.019,'rose')
  b.block(26*u,-89,.074,.76,73,.027,'rose')
 for v in [-12,-18,-25,-32,-39,-47,-93]:b.block(0,v,.082,62,.58,.025,'rose')
 for v in [-.1,1.25]:
  for i in [-1,1]:b.block(i*(14.8+v),-26,.082,.34,34,.04,'bronze')
 q.put(b,'主楼广场 · 花岗石分缝',group)
 rec.take('沿轴线划分广场石材与引导线',7)
 b=Mesh()
 for side in [-1,1]:
  b.block(side*17.35,-65,.11,5.95,35,.38,'cream',top='green')
  for u in (-1,1):b.block(side*17.35+u*2.75,-65,.45,.63,34.9,.68,'hedge')
  b.block(side*10.2,-48,.09,20.2,4.62,.51,'hedge')
  for j in range(8):
   b.sphere(side*17.35,-51.2-4.08*j,.71,1.87,1.82,1.28,'topiary'if j%2 else 'hedge',11,6,jitter=.1)
  for j in range(9):
   b.block(side*13.81,-11.1-4.13*j,.1,1.15,2.35,.38,'warmgrey')
   b.sphere(side*13.81,-11.1-4.13*j,.63,.57,1.06,.38,['petal','butter','vermilion'][j%3],9,5)
 q.put(b,'主楼广场 · 两侧绿篱',group)
 rec.take('修剪对称绿篱，布置花钵',6)
 b=Mesh();c=Point(0,-96)
 bed=c.buffer(15.6,quad_segs=34).intersection(box(-16,-113,16,-95.8))
 beds=[bed]+[(box(-26,-124.4,-1.15,-96)if j<0 else box(1.15,-124.4,26,-96)).difference(c.buffer(18.7,quad_segs=48)).buffer(-3).buffer(3)for j in [-1,1]]
 for i,r in enumerate(beds):
  b.extrude(r,.12,.42,'curb','green');b.extrude(r-r.buffer(-1.1),.54,.72,'hedge','topiary')
  rng=Random(14+i);l,t,rr,uu=r.bounds;inner=prep(r.buffer(-1.29))
  for j in range(900):
   x,y=rng.uniform(l,rr),rng.uniform(t,uu)
   if inner.contains(Point(x,y)):b.sphere(x,y,.72,.35,.34,.24,rng.choice(['moss','leaf','petal','blossom','coral']if i else ['leaf','topiary','blossom','pale']),5,3,False)
 q.put(b,'主楼广场 · 半圆花坛',group);rec.take('裁切弧形花坛，分区栽植',6)
 b=Mesh()
 # Simplified nonfigurative stone marker with stepped plinth.
 for w,d,z,h,m in [(26,23,.13,.33,'rose'),(23.5,20.8,.46,.32,'tile'),(12,10,.78,.29,'rose'),(9,7.4,1.07,.39,'tile'),(6.6,5.7,1.46,.29,'warmgrey'),(5.1,4.62,1.75,4,'rose'),(5.47,4.94,5.73,.27,'warmgrey'),(4.32,3.83,6,.52,'sandstone')]:
  b.block(0,-74,z,w,d,h,m)
 for j in [-1,1]:
  for i in range(3):b.block(j*(2.18+i*.1),-74,1.84,.13,4.76,3.63,'sandstone')
 b.cyl(0,-74,6.52,1.65,3.6,'limestone',7,1.05,False)
 b.cyl(.11,-74.1,10.02,1.05,1.78,'cream',7,.32,False)
 for x in (-10,-5,0,5,10):
  b.cyl(x,-49,.3,.063,12.1,'inox',10);b.sphere(x,-49,12.43,.128,.128,.128,'gold',8,4)
 q.put(b,'广场 · 石材基座与抽象纪念标志',group,bevel=.036)
 rec.take('铺设纪念台基与旗杆，雕塑作抽象简化',7)
 b=Mesh()
 for h in (-1,1):
  for yy in (-12,-42,-88):
   x=h*28.7
   b.cyl(x,yy,.1,.27,1.15,'stone',10,.19)
   b.cyl(x,yy,1.2,.15,10.4,'silver',10,.086)
   for i in range(6):
    xx,y=move2(x,yy,i*pi/3,.66,0);b.tube((x,yy,11.24),(xx,y,11.87),.052,'silver',6)
    b.sphere(xx,y,12.04,.274,.274,.297,'lamp',10,6)
 q.put(b,'广场 · 六臂高灯',group)
 rec.take('竖立广场灯，检查主楼中轴线',10,True,True)
