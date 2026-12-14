"""Xiuyuan Road · red arch and the white footbridges. Dimensions are visual estimates."""
from craft import *
from valley import *
def lake_palette():
 for name,c in {'whitegranite':'d6d1c8','ivorytile':'ddd4c3','sandblock':'beb7a8','stonebrick':'a49b8b','buff':'cdbb98','drywall':'868579','lakepath':'bf654f','lakerubber':'bc5744','deck_1':'875a43','deck_2':'7f4c37','deck_3':'9f6348','deck_4':'ae6d48','rawwall':'8e8677','yellowstone':'ac7d53','brownrock':'665546','rock_s':'938573','rock_l':'bba789','rock_a':'807867','rock_d':'746052'}.items():
  material(name,c,.63,.014,0,.17,2.3,.017)
 for name,c in {'bridge_red':'c32b33','bridge_sat':'dc393b','bridge_under':'a22529','bridge_top':'e44b49','bridge_cable':'a9a5a1','bridge_wall':'e2dfd7','bridge_fascia':'d4d3cd','bridgejoint':'731f27','coffeered':'7e3730','mahogany_dark':'5c4137','brass':'b99151','deepjade':'355548','pavmetal':'343f4b','pavalum':'547786','roofveneer':'56848c','verdigris':'92ada8','bright':'fcfaf3'}.items():
  material(name,c,.311,.275)
 material('pondglass','669b91',.18,.33,.035,.11,.41,.016,True)
 material('podgold','edbd63',.31,.55)
 material('paintline','eee7d7',.57,.008)
 material('caution','e2ac46',.55,.01)
def planar_arch(b,pts,width,height,front,top,under=None,trim=0):
 # A closed continuous arch swept along a vertical plane. Tangent at each section is averaged.
 frames=[];n=len(pts)
 for i,(x,y,z)in enumerate(pts):
  a=pts[max(i-1,0)];c=pts[min(i+1,n-1)]
  dx=c[0]-a[0];dz=c[2]-a[2];s=hypot(dx,dz)
  tx,tz=-dz/s*.5*height,dx/s*.5*height
  frames.append(((x-tx,y-width*.5,z-tz),(x-tx,y+width*.5,z-tz),(x+tx,y+width*.5,z+tz),(x+tx,y-width*.5,z+tz)))
 # Each steel face has a continuous normal in the longitudinal direction, with a hard return at the edges.
 for j,m in enumerate([under or front,front,top,front]):
  k=len(b.v)
  for u,vv in enumerate(frames):
   b.v.extend((vv[j],vv[(j+1)%4]))
   if u:
    a=k+2*u
    b.face((a-2,a-1,a+1,a),m,True)
 b.poly(list(reversed(frames[0])),front)
 b.poly(frames[-1],front)
 if trim:
  for i in range(trim,n-1,trim):
   a=Vector(pts[i+1])-Vector(pts[i-1]);a.normalize()
   c=Vector(pts[i])
   b.beam(tuple(c-a*.009),tuple(c+a*.009),width+.009,'bridge_red',height+.008)
def bridge_guard(b,p,q,metal='white',posts='white',ht=1.16,spacing=1.5,raildetail=1):
 L=math.dist(p,q);n=max(1,round(L/spacing));a=atan2(q[1]-p[1],q[0]-p[0])
 for j in range(n+1):
  x,y,z=mid(p,q,j/n)
  b.block(x,y,z-.018,.068,.082,ht+.003,posts,a)
  b.block(x,y,z,.113,.113,.076,posts,a)
  if j<n and raildetail:
   kk=ceil(L/n/.132) if raildetail==2 else 6
   for u in range(1,kk):
    xx,yy,zz=mid(p,q,(j+u/kk)/n)
    b.block(xx,yy,zz+.133,.022,.026,ht-.261,metal,a)
 for offset0,w,h in [(.143,.045,.051),(ht-.131,.042,.046),(ht,.083,.075)]:
  b.beam((*p[:2],p[2]+offset0),(*q[:2],q[2]+offset0),w,metal,h)
def bridge():
 from archfit import coatings,bowrail,light,approaches
 coatings()
 group=WATER+'/修远路 · 彩虹桥'
 q=Frame(*bridge_origin,10.728,bridge_yaw)
 rec.chapter('修远路彩虹桥','THE RED ARCH',q.xyz(0,-1,4.8),98,23,-61,57,11,.22)
 def send(b,nm,txt,smooth=0):
  q.put(b,'彩虹桥 · '+nm,group,bevel=smooth,info={'参考图':'https://alumni.dlut.edu.cn/info/1004/15662.htm','定位':'修远路跨凌水河段，双拱外形与尺度按照片推定'});rec.take(txt,7)
 b=Mesh()
 for side in [-1,1]:
  x=side*17.86
  for y in (-9.14,9.14):
   b.block(x,y,-6.31,3.28,2.83,1.71,'concrete')
   b.block(x,y,-4.67,2.33,2.28,.71,'bridge_wall')
   b.block(x,y,-4.037,1.94,1.93,.277,'base')
   b.block(x,y,-3.771,1.69,1.71,.151,'frame')
  b.block(x,0,-5.5,1.93,16.4,3.96,'concrete')
  b.block(x,0,-1.72,2.32,17.84,.65,'bridge_wall')
  for j in range(-4,5):
   b.block(x,j*1.85,-1.071,.69,.47,.17,'rubber')
  x=side*33.94
  b.block(x,0,-5.43,2.3,16.41,4.79,'concrete')
  b.block(x,0,-1.2,2.39,16.8,.69,'bridge_wall')
  for sy in [-1,1]:
   b.block(side*30,sy*8.06,-4.83,8.6,.6,4.15,'stone')
   b.block(side*32.4,sy*8.16,-4.77,4.1,.148,4.3,'bridge_wall')
 send(b,'桥台与拱座','在河岸设置桥台、四处拱座和支承垫石',.036)
 b=Mesh()
 for k in range(-4,5):
  y=k*1.817
  b.block(0,y,-1.027,66.46,.57,.79,'bridge_fascia')
  b.block(0,y,-1.079,66.46,.897,.146,'bridge_fascia')
 for i in range(-8,9):b.block(i*3.68,0,-1.091,.287,16.37,.791,'concrete')
 b.block(0,0,-.553,69.92,16.21,.492,'concrete')
 b.block(0,0,-.075,70.27,12.09,.076,'asphalt')
 for side in [-1,1]:
  y=side*7.11
  b.block(0,y,-.065,69.69,2.171,.268,'bridge_wall',top='pavers')
  b.block(0,side*8.19,-.92,70.05,.224,1.17,'bridge_wall')
  for j in range(19):
   x=(j-9)*3.68
   b.block(x,y,-1.25,.38,2.68,1.12,'bridge_fascia')
   b.block(x,side*8.37,-1.054,.445,.49,1.21,'white')
  b.block(0,side*5.67,.014,70.26,.138,.016,'paintline')
 for u in (-1,1):
  b.block(0,u*.136,.01,70.26,.103,.012,'caution')
  for k in range(12):
   b.block((k-5.5)*5.94,u*3.09,.015,3.04,.13,.015,'mark')
 for x in (-33.43,-17.02,17.02,33.43):b.block(x,0,.021,.092,11.51,.021,'iron')
 send(b,'主跨箱梁和车道','铺设纵横梁系、桥面、车道标线和两侧步道')
 def arch(x):return -4.35+20.75*(1-(x/17.85)**2)
 for side in (-1,1):
  b=Mesh();y=side*9.11
  nodes=[(float(x),y,arch(x)) for x in np.linspace(-17.86,17.86,221)]
  planar_arch(b,nodes,1.14,1.11,'bridge_red','bridge_top','bridge_under',22)
  for k in (-1,1):
   nodes=[(k*x,y,-3.93+3.61*(1-((34.1-x)/16.1)**1.89))for x in np.linspace(18,34.1,33)]
   if k<0:nodes.reverse()
   planar_arch(b,nodes,.91,.74,'bridge_red','bridge_sat','bridge_under',8)
   b.block(k*34,side*8.29,-1.69,1.68,2.89,1.91,'bridge_wall')
   b.block(k*17.82,y,-4.14,1.65,1.44,.53,'bridge_red')
  send(b,'南侧钢拱' if side<0 else '北侧钢拱','弯制近湖一侧的红色主拱与端拱'if side<0 else '对称合上另一道钢拱，保留拼接缝')
 b=Mesh()
 for x in (-9.,0,9.):
  h=arch(x)
  b.block(x,0,h-.474,1.071,17.41,.794,'bridge_red',top='bridge_sat')
  for sy in (-1,1):
   b.block(x,sy*8.5,h-.537,1.131,.316,.92,'bridge_red')
 for side in [-1,1]:
  for j in range(-3,4):
   x=3.68*j;h=arch(x)-.463;y=side*9.11
   b.block(x,side*8.61,-1.18,.59,1.96,.89,'white')
   b.block(x,y,-.33,.42,.42,.44,'bridge_fascia')
   for d in (0,):
    xx=x
    b.tube((xx,y,.075),(xx,y,h),.045,'inox',7)
    b.cyl(xx,y,.065,.063,.513,'silver',8,.046)
    b.cyl(xx,y,h-.53,.051,.61,'iron',7,.068)
   b.block(x,y,h-.22,.53,.59,.416,'bridge_under')
 send(b,'风撑与吊杆','连接三道横撑、成组吊杆与桥面锚座')
 b=Mesh()
 for side in (-1,1):
  y=side*8.09
  bowrail(b,-34.95,34.95,y,side,.229)
  for j in range(70):
   b.block(-34.5+j,side*6.11,.198,.977,.233,.079,'curb')
   b.block(-34.5+j,side*7.15,.199,.993,1.85,.025,('grey','greystone','grey','plaster')[j%4])
  for j in (-29.56,-13.4,13.4,29.56):
   light(b,j,side*7.719,side)
 send(b,'栏杆和桥灯','逐节装配白色防护栏、路缘石和弯臂路灯')
 b=Mesh()
 for side in (-1,1):
  for sx in (-1,1):
   x=sx*34.78;y=side*7.09
   b.block(sx*34.06,side*8.32,-4.77,1.35,2.32,4.79,'whitegranite')
   b.block(sx*18.38,side*8.07,-4.34,1.26,1.53,3.49,'bridge_fascia')
   b.block(sx*18.38,side*8.07,-1.26,1.61,1.81,.4,'plaster')
   b.block(sx*34.932,y,.084,.181,1.988,.098,'greystone')
   b.block(sx*35.33,y+side*.82,.022,.754,.523,1.31,'plaster')
   b.block(sx*35.33,y+side*.82,1.3,.83,.59,.115,'stone')
  y=side*7.95
  for j in [-1,1]:
   b.block(j*32.62,y,-1.06,2.48,.151,.738,'plaster')
 send(b,'桥头与引道','将步道放坡衔接修远路，封合桥头挡墙')
 rec.take('检查主跨下面的河道与通行空间',8,True,True)
 approaches()

def whitestone():
 group=WATER+'/白桥与滨河步道'
 rec.chapter('河上的白桥','RIVER CROSSINGS',(-132,68,7.4),287,51,-35,34,6,.26)
 for k,(c,a,l,w,h)in enumerate(bridge_little):
  q=Frame(*c,h,a)
  b=Mesh()
  b.block(0,0,-.48,l,w,.484,'bridge_wall',top='pavers')
  for ss in [-1,1]:
   b.block(ss*(l*.43),0,-4.48,.89,w+.24,4.18,'whitegranite')
   b.block(ss*l*.43,0,-.85,1.16,w+.47,.48,'white')
  if k==0:
   b.block(0,0,-3.21,1.1,w-.19,2.82,'plaster')
   for sx in (-1,1):
    for sy in (-1,1):
     xc=sx*l*.214;yy=sy*(w/2-.086)
     # Masonry cheeks between deck and the two gently vaulted openings.
     for x0,x1 in zip(np.linspace(-5.96,5.96,49)[:-1],np.linspace(-5.96,5.96,49)[1:]):
      low=lambda x:-2.49+1.973*math.sqrt(max(0,1-(x/5.96)**2))
      b.poly([(xc+x0,yy,low(x0)),(xc+x1,yy,low(x1)),(xc+x1,yy,-.36),(xc+x0,yy,-.36)],'whitegranite')
      b.beam((xc+x0,yy,low(x0)),(xc+x1,yy,low(x1)),.211,'white',.158)
      if sy<0:b.poly([(xc+x0,yy,low(x0)),(xc+x0,-yy,low(x0)),(xc+x1,-yy,low(x1)),(xc+x1,yy,low(x1))],'whitegranite')
  else:
   for yy in [-1.73,-.51,.51,1.73]:b.block(0,yy,-.8,l-.34,.268,.36,'bridge_fascia')
   for dx in [-.238,.238]:
    for dy in [-1,1]:b.cyl(dx*l,dy*(w/2-.63),-4.33,.283,3.84,'plaster',12)
  q.put(b,'白桥 %02d · 桥身与桥墩'%(k+1),group)
  rec.take('在彩虹桥下游布置双券白桥' if k==0 else '支设凌水河下游第%d座步行桥'%(k+1),7)
  b=Mesh()
  for ss in (-1,1):
   yy=ss*(w*.5-.126)
   bridge_guard(b,(-l/2,yy,.01),(l/2,yy,.01),'white','bridge_wall',1.154,1.64,2)
   for j in [-1,1]:
    x=j*l*.418
    b.cyl(x,yy,0,.069,3.49,'silver',8,.055)
    b.cyl(x,yy,3.48,.086,.123,'iron')
    b.cyl(x,yy,3.59,.144,.17,'lamp',9,.22)
    b.cyl(x,yy,3.76,.25,.072,'iron',10,.084)
  for j in np.arange(-l/2,l/2,.8):b.block(j,0,.001,.015,w-.18,.008,'grey')
  for side in (-1,1):
   rx=side*l*.5
   za=elev(*q.xy(rx+side*4.2,0))-q.z
   for j in range(8):
    x0=rx+j*side*.55;x1=rx+(j+1)*side*.55;hz=za*(j+.5)/8
    b.block((x0+x1)*.5,0,hz-.36,.555,w,.369,'concrete',top='pavers')
  q.put(b,'白桥 %02d · 护栏灯具与踏步'%(k+1),group)
  rec.take('对接两岸踏步，嵌入灯杆和栏板',7,k==2,k==2)

