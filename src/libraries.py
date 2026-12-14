from architecture import *
def bochuan():
 g=AXIS+'/伯川图书馆 · 1999'
 # Front towards the Main Building, across Shuyang Road.
 q=Frame(265.8,-404.3,3.396,pi+.011)
 def send(b,n,txt,bevel=0):q.put(b,'伯川 · '+n,g,bevel=bevel,info=info('300180517'));rec.take(txt,7)
 rec.chapter('伯川图书馆','BOCHUAN LIBRARY',q.xyz(0,15,10.0),129,24,85,-40,11,.2)
 b=Mesh()
 b.block(0,35,-1.6,55.7,62.7,2.38,'base')
 b.block(0,10,-1.3,88.1,19.9,2.1,'concrete')
 for side in [-1,1]:
  b.block(side*35,10,.7,17.7,19.9,20.8,'plaster',top='grey')
  b.block(side*17.9,42,.41,20.4,49.3,20.85,'plaster',top='grey')
 b.block(0,14.03,.32,54.5,15.3,20.6,'grey',top='zinc')
 b.block(0,46,.5,22,32,18.1,'concrete',top='zinc')
 send(b,'馆体与侧翼','按倒 T 形平面搭建阅览区和前厅',.085)
 b=Mesh()
 for side in [-1,1]:
  b.block(23.2*side,9.8,-.82,8.8,20.7,24.77,'grey')
  b.block(23.2*side,0,1.3,6.7,2.6,22.4,'plaster')
  b.block(side*16.38,3.7,1.1,2.89,8.9,22.6,'grey')
 b.block(0,2.75,19.24,43.75,8.08,4.56,'plaster')
 b.block(0,-.37,23.74,55.2,1.4,.44,'grey')
 b.block(0,3.6,22.6,41,8.6,1.72,'plaster')
 b.block(0,1.44,20.42,44.04,1.52,2.73,'lakeglass')
 send(b,'入口石框','加高门厅，留出通高的入口凹槽',.047)
 b=Mesh()
 gridwall(b,0,6.24,.34,33.89,18.95,19,5,fr='silver',gl='jadeglass',depth=.103,sub=.62)
 for side in [-1,1]:
  gridwall(b,side*19.3,-.08,.65,2.49,20.78,2,5,fr='silver',gl='mossglass',depth=.08)
  b.block(side*13.7,5.46,7.52,5.5,2.4,7.67,'concrete')
 b.block(0,5.19,8.01,31.1,4.08,6.5,'plaster')
 b.block(0,4.86,14.39,32.4,5.24,.47,'white')
 for i in range(-4,5):
  b.block(i*3.36,3.07,10.02,1.14,.42,1.05,'cream');b.block(i*3.36,2.81,10.16,.83,.16,.73,'night')
 send(b,'幕墙及方窗带','分隔门厅幕墙，加入横排方窗')
 b=Mesh()
 for j in range(-4,5):
  x=j*3.34
  bottom=7.58 if abs(j)<4 else .24
  b.block(x,1.97,bottom,.286,.89,19.25-bottom,'limestone')
  b.block(x,1.89,7.61,.54,1.03,.35,'chalk')
 b.block(0,2.54,7.5,28.22,2.25,.41,'white',top='grey')
 for side in [-1,1]:
  b.block(side*13.2,-1.45,20.27,2.61,2.07,3.37,'cream')
  b.block(side*13.2,-2.54,20.65,1.91,.33,2.62,'deepglass')
  for i in range(1,5):b.block(side*23.2,-1.348,4.82*i,6.63,.12,.16,'chalk')
  b.block(side*16.38,-.88,8.11,2.93,.23,.2,'white')
 sign(b,'伯川图书馆',0,-1.418,22.44,16.7,1.58,'porcelain',.138)
 send(b,'石柱与馆名','细化挑檐、门厅竖梃和立体馆名',.012)
 b=Mesh()
 for d in [-1,1]:
  facade(b,d*35.7,.034,.84,15.21,5,5,4.02,2.39,1.89,fr='white',style=3,col=True)
  facade(b,d*43.87,10.06,1,18.24,5,5,4.08,2.29,2.34,d*pi/2,'white',2,col=True)
  facade(b,d*28.11,43.28,.56,44,13,5,4.02,2.26,2.20,d*pi/2,'white',2,col=True)
  facade(b,d*17.95,66.67,.67,19.28,6,5,4.02,2.25,1.87,pi,'white',2,col=True)
  for f in range(1,6):
   b.block(d*35.6,-.19,4.06*f+.1,16.57,.54,.42,'porcelain')
   b.block(d*44.05,10,4.06*f+.1,.55,20.3,.42,'porcelain')
   b.block(d*28.17,42.8,4.03*f+.1,.54,46.18,.42,'porcelain')
  for j in range(6):b.block(d*(28.03+3.09*j),-.41,.78,.31,1.08,20.07,'porcelain')
 send(b,'外墙窗阵','构造两翼白色格栅与进深窗组')
 b=Mesh()
 for d in [-1,1]:
  roof(b,d*35.4,10,21.54,16.85,20,'chalk','zinc')
  roof(b,d*17.9,43.13,21.33,20.4,46.76,'white','slate')
  for j in range(5):b.block(d*17.9,25+9.01*j,21.44,19.87,.12,.08,'zinc')
  vents(b,d*17.9,56,21.43,4,1.8,1.47)
 roof(b,0,10.4,24.26,55.1,21.2,'plaster','zinc')
 roof(b,0,45,18.6,21.8,31.8,'plaster','darkroof')
 b.block(0,45,18.9,9,18,.92,'lakeglass')
 for j in range(13):b.block(0,36+1.5*j,19.83,9.14,.095,.085,'silver')
 b.block(0,8,24.4,17.6,7,2.43,'concrete',top='grey')
 for j in range(5):b.block(0,4.42,24.67+.34*j,14.4,.3,.195,'frame')
 send(b,'屋顶与天窗','封合阅览区屋面和采光顶')
 b=Mesh()
 steps(b,0,-7.17,.1,22.9,10.86,3.79,23,'limestone')
 b.block(0,4.94,.14,22.88,2.38,3.78,'limestone')
 for d in [-1,1]:
  b.beam((d*11.18,-7.15,.41),(d*11.18,3.82,4.22),.69,'white',.7)
  railing(b,(d*10.39,-7.11,.31),(d*10.39,3.8,4.15),.9,'silver',1.18)
 for j in [-1,0,1]:
  b.block(3.2*j,5.89,3.89,3.26,.63,3.49,'silver')
  gridwall(b,3.2*j,5.5,3.91,2.98,3.25,2,1,fr='inox',gl='smoked',depth=.09)
 b.block(0,4.69,7.23,12.08,3.2,.26,'white',top='slate')
 send(b,'馆前踏步与入口','将台阶接入二层平台，安装栏杆和雨篷')
 b=Mesh()
 # Reflecting pool set behind the pedestrian walk.
 b.block(0,-9.48,.11,28,3.71,.32,'base',top='pool')
 parapet(b,0,-9.48,.43,28.2,3.82,'warmgrey',.136,.26)
 for h in [-1,1]:
  b.block(h*26.18,-5.62,.09,15.9,8.6,.46,'limestone',top='green')
  b.block(h*26.18,-8.67,.49,15,1.67,.76,'hedge')
  for i in range(5):b.sphere(h*(20.2+3.05*i),-5.24,1.08,1.64,1.3,1.16,'juniper',11,6,jitter=.09)
 b.cyl(-7.6,-9.2,.41,.84,2.18,'warmgrey',24)
 b.cyl(-7.6,-9.2,2.56,.93,.16,'bronze',24)
 b.cyl(-7.6,-9.2,2.71,.55,.85,'copper',12,.26)
 send(b,'镜池与绿化','铺设入口镜池与两侧绿化池')
 b=Mesh()
 for i in range(2):
  for u in [-1,1]:
   x=u*(15.3+i*20.9);y=-7
   b.cyl(x,y,.12,.138,4.38,'silver')
   for d in [-1,1]:
    b.tube((x,y,4.14),(x+d*.45,y,4.61),.058,'zinc',8)
    b.sphere(x+d*.46,y,4.85,.235,.235,.248,'lamp')
 send(b,'双头庭灯','安放庭灯，检查门前尺度')
 b=Mesh()
 for i in [-1,1]:
  b.block(i*33,-1.2,.125,6.3,.19,1.42,'stone')
  b.block(i*33,-1.25,1.55,6.5,.28,.06,'inox')
 sign(b,'图书馆',33,-1.35,.96,3.6,.79,'cream',.093)
 sign(b,'DUT',-33,-1.35,.95,3.3,.8,'cream',.093)
 send(b,'导视墙','安装馆前导视墙')
 rec.take('核对正面与主楼的相对朝向',8,True,True)
def lingxi():
 group=WEST+'/令希图书馆 · 2010'
 q=Frame(-690.7,243.5,27.4,radians(77.1))
 def send(b,n,note,bev=0):
  q.put(b,'令希 · '+n,group,bevel=bev,info=info('544330661'))
  rec.take(note,7)
 rec.chapter('令希图书馆','LINGXI LIBRARY',q.xyz(0,-4,11.2),161,22,-11,37,12,.29)
 b=Mesh()
 b.block(0,3.8,-1.79,126.8,39.2,5.73,'base')
 b.block(0,3.49,-1.68,76.4,60.6,5.18,'concrete')
 for d in [-1,1]:
  b.block(54.15*d,3.69,3.61,17.44,38.95,19.73,'brick',top='roof')
 send(b,'台基和藏书侧翼','以西部中轴线为基准，突出两组红砖侧翼',.063)
 b=Mesh();b.block(0,4.1,2.2,65.4,47.3,24.1,'russet',top='slate')
 for d in [-1,1]:
  b.block(d*24.39,3,3.1,16.6,59.96,23.84,'brick',top='roof')
  b.block(d*39.39,5.17,3.6,13.72,34.24,17.9,'night',top='roof')
 b.block(0,28,2.6,77.4,10.5,21.9,'brick',top='roof')
 b.block(0,-23.4,24.1,32.8,7.24,2.82,'brick',top='roof')
 send(b,'中庭外框','合拢中庭上方的红砖横梁',.047)
 b=Mesh()
 for side in [-1,1]:
  for j in range(3):
   for k in [-1,1]:
    x=side*(19.11+3.79*j+k*.846)
    for f in range(5):
     y=-26.99;z=4.43+4.28*f
     b.block(x,y-.05,z-.18,1.046,.27,3.74,'russet')
     win(b,x,y-.18,z,.72,3.19,['deepglass','smoked','steelglass'][(f+j+k)%3],'frame',0,2,False)
     b.block(x,y-.41,z-.12,1.03,.45,.116,'sandstone')
  for y in [(-15.86)]:
   for f in range(4):
    b.block(side*54.51,y-.03,5.52+4.4*f,6.65,.24,2.04,'deepglass')
    for j in range(7):b.block(side*54.51,y-.21,5.52+4.4*f+j*.31,6.7,.28,.148,'sienna')
 send(b,'窄窗与百叶','在入口两侧切分六列窄窗和遮阳百叶')
 b=Mesh()
 gridwall(b,0,-19.79,3.86,32.4,20.4,18,10,fr='frame',gl='lakeglass',depth=.078)
 for i in range(5):b.block(0,-20.12,7.53+4.07*i,32,.33,.8,'black')
 for side in [-1,1]:
  b.block(side*11.71,-22.42,3.52,3.79,5.56,20.91,'brick')
  b.block(side*39.38,-12.1,3.36,13.42,.6,18.04,'graphite')
  gridwall(b,side*39.38,-12.5,3.81,13.3,16.74,8,8,fr='iron',gl='lakeglass',depth=.066)
  for j in range(4):b.block(side*39.38,-12.82,7+4.17*j,13.39,.26,.94,'graphite')
 b.block(0,-25.7,23.83,32.34,3.29,.26,'cream')
 send(b,'中庭玻璃与钢柱','把玻璃幕墙退入门框后，逐层设置遮蔽带')
 b=Mesh()
 for side in [-1,1]:
  facade(b,side*62.91,3.65,4.0,34.6,10,5,3.8,2.53,1.69,side*pi/2,'russet',2,seed=309)
  facade(b,side*32.74,-18.91,4,15.18,6,5,4.31,3.08,.88,side*pi/2,'russet',2)
  facade(b,side*54.12,23.21,3.99,14.9,6,5,3.78,2.69,1.17,pi,'russet',2)
  gridwall(b,side*41.44,22.35,3.63,8.76,17.72,5,9,pi,'frame','jadeglass',.07)
  facade(b,side*25.5,33.32,3.84,23.53,8,5,4.05,2.68,1.47,pi,'russet',2)
 gridwall(b,0,33.39,3.46,25.82,20.32,14,10,pi,'iron','glass',.13)
 send(b,'阅览室窗组','延续侧面竖窗，后厅设置第二面采光墙')
 b=Mesh()
 for d in [-1,1]:
  roof(b,54.15*d,3.69,23.44,17.44,38.95,'russet','zinc',.31)
  roof(b,39.39*d,5.17,21.59,13.24,34.24,'iron','roof',.27)
  vents(b,d*54.15,12,23.46,4)
 roof(b,0,3.01,27.0,65.43,59.94,'russet','slate')
 roof(b,0,30.1,24.51,77.36,6.34,'russet','roof')
 for j in [-1,1]:
  b.block(j*22.42,5,26.99,8.68,27,.77,'zinc')
  vents(b,j*22,4,27.8,6,2,2,pi/2)
 send(b,'屋顶女儿墙和设备','细分中央和侧翼的屋面标高')
 b=Mesh()
 b.block(0,2.7,27.07,31.8,23.3,1.04,'iron')
 gridwall(b,0,-8.93,27.51,31.6,1.63,24,1,fr='frame',gl='lakeglass',depth=.075)
 b.block(0,2.7,28,31.81,23.33,.69,'glass',top='skyglass')
 for j in range(25):b.block(-15.81+j*1.3175,2.7,28.67,.075,23.43,.14,'frame')
 for j in range(16):b.block(0,-8.83+j*1.536,28.75,31.84,.105,.13,'silver')
 for d in [-1,1]:
  for i in range(2):b.block(d*(15.55+i*.4),2.65,27.08,.23,24,2.25,'brick')
 send(b,'天窗与采光格构','给中庭加装矩形天窗和压条')
 b=Mesh()
 for d in [-1,1]:b.block(d*4.68,-21.41,3.97,.82,3.24,4.27,'cream')
 b.block(0,-21.59,7.4,10.21,3.5,.88,'porcelain')
 gridwall(b,0,-21.93,3.96,8.6,3.53,8,1,fr='silver',gl='deepglass',depth=.08)
 sign(b,'令希图书馆',0,-23.36,7.85,5.05,.612,'bronze',.077)
 b.block(0,-25.22,.05,33.4,10.68,3.96,'pavers')
 send(b,'主入口','细化白色门套、通行门和门楣馆名')
 b=Mesh()
 steps(b,0,-43.4,.04,55.7,6.21,1.87,12,'limestone')
 b.block(0,-35.47,.05,55.9,3.44,1.86,'limestone')
 steps(b,0,-33.78,1.91,33.41,4.96,2.12,13,'cream')
 for d in [-1,1]:
  b.block(d*21.54,-30.16,1.88,9.54,7.18,1.14,'cream',top='grass')
  b.block(d*17.52,-30.16,2.94,1.28,7.02,1.41,'hedge')
  b.block(d*31,-34,.01,5.6,15.4,2.19,'grey')
  b.beam((d*13.17,-42.8,.44),(d*13.17,-37.18,1.98),1.89,'cream',.38)
  b.beam((d*13.17,-42.13,.79),(d*13.17,-37.34,2.14),1.53,'bronze',.13)
  railing(b,(d*14.47,-33.76,2.05),(d*14.47,-28.78,4.16),.95,'silver')
 send(b,'两进石阶','按上下两段台阶接到中央广场')
 b=Mesh()
 for j in [-1,1]:
  for k in range(2):
   x=j*(14.56+8.21*k);y=-31.8
   b.cyl(x,y,3.01,.125,5.14,'iron',10,.072)
   for a in (0,pi/2,pi,1.5*pi):
    u,v=move2(x,y,a,.64,0)
    b.tube((x,y,7.58),(u,v,8.34),.046,'silver',6)
    b.sphere(u,v,8.55,.226,.225,.23,'lamp')
  b.block(j*36.4,-26.4,-1,11.75,14.2,1.75,'limestone',top='grass')
  b.block(j*36.4,-32,.66,11,1.95,.86,'topiary')
 send(b,'灯具和前场矮墙','加入庭灯、绿化池和挡土墙')
 b=Mesh()
 # Formal lawn and paving continuing toward the circular junction.
 for j in [-1,1]:
  for i in range(5):
   b.block(j*16,-46.7-5.85*i,-.14,24.4,4.52,.24,'tile'if i%2 else'white')
  b.block(j*12.7,-67.62,.122,15.42,32.71,.132,'curb',top='green')
  for l in [-1,1]:b.block(j*12.7+l*7.2,-67.62,.234,.41,32.6,.34,'hedge')
 send(b,'中轴草地','延伸前场石带和草坪边界')
 rec.take('检查入口框景和天窗轮廓',7,True,True)
