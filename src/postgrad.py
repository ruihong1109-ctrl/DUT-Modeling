"""Graduate Education, looking toward the north entrance. Divide the long
upper bar from the court, short transverse rooms and hall. The declared
area is a diagnostic rather than a constraint on the unknown floor plans.
"""
from paving import *
import site_data as sd, architecture as ac
from northportal import Q,G
import urban,arbor,lanes,soil,streetcars,hedgerow
from shapely import affinity
from random import Random
from dataclasses import replace
key='277568583'
R=Frame(Q.x,Q.y,sd.ground(key),Q.a)
L=G+'/研究生教育大楼'
refs=['https://news.dlut.edu.cn/info/1261/89154.htm','https://mba.dlut.edu.cn/info/1019/9116.htm','https://gs.dlut.edu.cn/zytz/yjspyc/29.htm','https://gach.dlut.edu.cn/info/1077/8104.htm']
def register(b,n,t,grp=L):
 props=ac.info(key,'按公开层数、建筑轮廓和俯视图复原外形。广场铺装尺寸、矮楼层数、屋面设备按图像估算。')
 props.update({'层数':9,'区位图':refs[1],'外观':refs[2],'广场':refs[3]})
 obj=R.put(b,'研教楼 · '+n,grp,info=props)
 rec.take(t,6)
 return obj
def campus():
 urban.walls();lanes.coat()
 rec.chapter('研教楼 · 九层长窗','GRADUATE SCHOOL',R.xyz(-75.2,47.,13.984),144.37,22.,-134.,76,9,.214)
 p,d=sd.bldg[key]
 local=affinity.rotate(affinity.translate(p,-R.x,-R.y),-R.a,(0,0),use_radians=True)
 bar=local.intersection(box(-130.,10.,-11.4,39.297))
 extension=local.difference(bar)
 atrium=extension.intersection(box(-91.94,39.296,-17.,64.07))
 extension=extension.difference(atrium)
 hall=extension.intersection(box(-131.,96.98,-43.,126.84))
 labs=extension.difference(hall)
 r=Random(51903);st=urban.order(key,p,d)
 dh=3.831;h=9*dh+.336
 material('研教暖灰墙','d3c6a9',.631,.006,0,.117,16.3,.0014)
 wall='研教暖灰墙';lip='silk'
 b=Mesh()
 b.extrude(bar.buffer(.128,join_style=2),-1.141,1.846,'eastBase','alpine')
 b.extrude(bar,.64,h-.64,wall,lip)
 for z,w,height,k in [(7*dh+.237,.174,.518,lip),(7*dh+.697,.119,dh-.828,'frame'),(8*dh+.061,.226,.459,lip),(h-.013,.381,.253,'alpine')]:
  b.extrude(bar.buffer(w,join_style=2),z,height,k,k)
 sty=replace(st,finish=wall,roof='zinc',sill=lip,frame='aluframe',family='campus',pitch=3.176,storey=dh)
 urban.rooftop(b,bar,h+.174,sty,1,r,key)
 register(b,'上部主楼','按学校公布的九层确定标高，在高区留出一整圈深色窗带')
 b=Mesh()
 for sg in [-1,1]:
  for i in range(32):
   x=-123.207+i*3.214
   v0=20.276+(-21.40-x)*.00208 if sg<0 else 39.297
   for j in range(9):
    if sg>0 and ((j<2 and x>-72.)or(j<4 and -105.5<x<-93.)):continue
    z=.93+j*dh;start=len(b.v)
    if i in (11,12,20,21)and j<7:
     b.block(0,-.133,z-.364,2.104,.348,dh-.047,'alpine2')
     b.block(0,-.342,z+.164,.922,.11,dh-.963,'steelglass')
     b.block(0,-.42,z-.264,1.417,.286,.193,lip)
    else:urban.lightbay(b,r,0,z,1.733 if j!=7 else 2.69,2.093 if j!=7 else 2.568,'windowwhite',lip,.267,'campus',2 if sg>0 else 1)
    place(b,start,x,v0+sg*(.131 if j==7 else .0),0.,pi if sg>0 else 0.)
  for k in range(4):
   for j in range(9):
    x=-21.354 if sg>0 else -124.98
    y=23.892+k*4.02
    at=len(b.v);urban.lightbay(b,r,0,.981+j*dh,2.272,1.949,'windowwhite',lip,.267,'campus',1)
    place(b,at,x+sg*(.118 if j==7 else .0),y,0.,sg*pi/2)
  for k in range(33):
   x=-124.805+k*3.218;v0=20.275+(-21.40-x)*.00208 if sg<0 else 39.297
   b.block(x,v0+sg*.174,7*dh+.642,.236,.33,dh-.681,'silk')
 register(b,'两侧分格','根据正立面较密的浅色小窗排布窗台和开扇，端墙的窗格另排')
 b=Mesh()
 for i,x in enumerate([-30.26,-110.61]):
  b.block(x,29.488,h+.092,15.29 if i==0 else 7.26,12.84,2.63,wall,top='grey')
  b.block(x,29.488,h+2.698,15.76 if i==0 else 7.63,13.41,.274,'windowwhite',top='slate')
  if i==0:
   ridge=Polygon([(-21.411,19.263),(-44.9,28.28),(-44.9,35.853),(-21.41,35.853)])
   b.extrude(ridge-ridge.buffer(-.677,join_style=2),h+.208,4.362,'campusBrick','tileSienna')
   b.extrude(ridge,h+3.976,.316,'campusBrick','slate')
 register(b,'屋顶红色斜墙','顺北侧斜角展开设备间屏风，压顶上方留出灰蓝色屋面')
 for i,(pg,n,k,note)in enumerate([(labs,3,'实验翼','将院落东侧的实验翼分成三组，按图纸的凹凸关系排出灰白窗框'),(hall,1,'南端报告厅','单独搭建南侧低顶报告厅，在转角加一道竖向红色楼梯墙')]):
  b=Mesh()
  st1=replace(sty,floors=n,storey=4.047 if i==0 else 8.023,window=.557 if i==0 else .428,pitch=3.152 if not i else 5.343,entrance=True)
  for p0 in parts(pg):
   if p0.area<10.:continue
   p0=urban.orient(p0.simplify(.06),1.)
   ht=st1.storey*n+.317
   b.extrude(p0.buffer(.12,join_style=2),-1.82,2.177,'stone','warmgrey')
   b.extrude(p0,.298,ht-.298,wall,'slate')
   urban.rooftop(b,p0,ht,st1,1,r,key)
   urban.skin(b,p0,R,st1,r,1)
   for j in range(n):
    ring=p0.buffer(.242,join_style=2,mitre_limit=2.)-p0.buffer(-.071)
    b.extrude(ring,(j+1)*st1.storey-.139,.42,'silk','slate')
  if i:
   b.block(-92.836,105.71,.079,1.84,11.75,11.723,'campusBrick')
   b.block(-76.67,101.69,.0,1.631,8.46,9.088,'campusBrick')
  else:
   for y in [52.27,75.451,98.37]:b.block(-106.18,y,.019,1.413,10.133,12.784,'campusBrick')
  register(b,k,note)
 b=Mesh()
 b.extrude(atrium,-1.461,1.694,'stone','silver')
 recess=box(-51.481,46.545,-41.211,52.08)
 b.extrude(atrium-recess,.195,7.611,wall,'zinc')
 b.extrude(atrium.buffer(.187,join_style=2),7.788,.383,lip,'slate')
 for j in range(14):
  x=-69.966+3.431*j
  for i in range(2):
   if -52.77<x<-40.2:continue
   z=i*3.721+.93
   at=len(b.v);urban.lightbay(b,r,0,z,1.881,1.802,'silver',lip,.146,'campus',2)
   place(b,at,x,49.37-(x+71.75)*.00218,0.,pi)
 for sg in [-1.,1.]:
  x=-46.35+sg*5.149
  b.block(x,49.531,.209,.615,1.193,7.683,'campusBrick')
  b.cyl(x,50.33,.26,.17,6.766,'silver',12)
 b.block(-46.35,46.617,.201,10.314,.26,7.357,'smoked')
 for j in range(10):
  x=-51.433+1.133*j
  b.block(x,46.805,.214,.087,.137,7.386,'silver')
  if j in (3,4,5,6):b.block(x,46.923,1.154,.063,.157,1.167,'white')
 for z in [3.031,4.615,6.034]:b.block(-46.35,46.82,z,10.18,.18,.097,'silver')
 b.block(-46.35,48.677,6.891,11.282,4.34,.34,'zinc',top='silk')
 for j in range(3):b.block(-46.35,48.751+j*.392,-.591,11.317+j*.464,3.385,.862-j*.092,'stone',top='alpine')
 register(b,'下部入口','在朝向研教楼广场的入口凹位嵌入通高玻璃，安装雨篷和金属拉手')
 print('POSTGRAD total level estimate',round(bar.area*9+atrium.area*2+labs.area*3+hall.area),flush=True)
 rec.take('从北侧对照长楼、广场和报告厅的高度关系',8,True,True)


def forecourt():
 colors='路漆 · 白'
 for i,col in enumerate(('afa69a','aaa297','aea79b','b5ab9e')):material('院砖'+str(i),col,.698,.024,0,.267,14.86,.0013)
 rec.chapter('北辰路 · 广场与街角','BEICHEN ROAD',Q.xyz(3.4,53.3,1.8),135.2,36.,-149,54,6,.24)
 r=Random(25102)
 L1=G+'/广场'
 # Two terraces flanking the descending boulevard.
 b=Mesh()
 a=Frame(R.x,R.y,23.1,R.a)
 for part,x1,x2,lo,hi in [(a,13.43,50.31,16.44,72.35),(R,-91.33,-16.86,51.52,94.61)]:
  field=box(x1,lo,x2,hi).buffer(-1.682).buffer(1.682)
  b=Mesh()
  b.extrude(field,-.386,.406,'stone',top='stonebrick')
  for u in np.arange(x1,x2,.98):
   b.extrude(field.intersection(box(u,lo,min(u+.973,x2),hi)),.014,.021,r.choice(['院砖0','院砖1','院砖2','院砖3']))
  for v in np.arange(lo+.774,hi-.07,1.441):
   b.block((x2+x1)*.5,v,.033,x2-x1-3.32,.013,.004,'grey')
  part.put(b,'广场 · 研教楼前'if part==R else '广场 · 海山楼东侧',L1)
  rec.take('将两块铺地各自调平到附近建筑的入口高程，纵向石带设细分缝',6)
 b=Mesh()
 # The court is left open at the lower end for drop-off and events.
 cars=0
 for x0,y0,n,ang in [(18.016,19.078,13,0),(18.016,24.921,13,pi),(18.016,38.374,11,0),(18.016,53.225,12,pi),(18.016,59.84,12,0)]:
  pitch=2.543
  for i in range(n+1):
   x=x0+i*pitch
   b.block(x-pitch*.5,y0,.036,.087,5.212,.0032,'路漆 · 白')
   if i>=n:continue
   b.block(x,y0+2.591*(1 if ang==0 else -1),.035,pitch,.09,.004,'路漆 · 白')
   for u in [-1,1]:b.block(x+.747*u,y0+1.679*(1 if ang==0 else -1),.036,.479,.172,.107,'路漆 · 灰铁')
   if r.random()<.76:
    C=Frame(*a.xyz(x+r.uniform(-.074,.071),y0,.041),a.a+ang+r.uniform(-.031,.033))
    streetcars.setcar(C,r.choice([0,0,1,2]),L1,r.choice(['pearlpaint','pearlpaint','pearlpaint','blackpaint','greypaint','blackpaint','bluepaint','wintergrey']),0)
    cars+=1
 a.put(b,'停车带 · 车位线与挡轮器',L1)
 rec.take('沿楼前停车区画出车位，统一轴距的车辆链接同一网格，分别上漆',6)
 b=Mesh()
 # Return across the planted edge at the foot of the sloping drive. A
 # pair of stairs allows the two lower courts to land on the sidewalk.
 for sg,q,y0 in [(1,a,70.81),(-1,R,78.88)]:
  from northgrade import grade
  x=sg*9.433;z=Q.z+grade(x,y0)+.135-q.z
  n=max(1,ceil(z/.161));step=z/n
  for i in range(n):
   x0=x+sg*(i+.5)*.35
   b.block(x0,y0,q.z-Q.z-.178,.355,3.601,.18+z-step*i,'stone',top='pavers')
  for side in [-1,1]:
   p1=(x,y0+side*1.701,q.z-Q.z+z)
   p2=(x+sg*.35*n,y0+side*1.701,q.z-Q.z+.0164)
   stair_rail(b,p1,p2,.955,'路漆 · 钢',.111)
  bottom=x+sg*n*.35
  extent=abs((sg*13.482 if sg>0 else -17.071)-bottom)
  if extent>.05:b.block(bottom+sg*.5*extent,y0,q.z-Q.z-.463,extent,3.594,.505,'stone',top='pavers')
  for u in [54.,86.,114.]:
   if abs(y0-u)<10.:continue
   xx=sg*(13.384 if sg>0 else 16.033);xx,yy=Q.xy(xx,u)
   if sd.athletes.distance(Point(xx,yy))<1.12:continue
   pu,pv=Q.inv(xx,yy)
   park_lamp(b,pu,pv,soil.floor(xx,yy)-Q.z,3.813,m='路漆 · 钢')
 Q.put(b,'两处广场落梯',L1)
 rec.take('沿北辰路两边的高差分别搭台阶和扶手，接到低处的广场',6)
 exclude(Q,box(-95,49,-9.49,96.784));exclude(Q,box(9.422,15.91,51.67,76.779))
 print('NORTHERN CARS',cars,flush=True)
def evergreen():
 from lxparks import cane,ties,paints
 from groundscatter import Spacing
 from shapely import segmentize
 import northportal
 from season import pair
 paints();northportal.colors()
 rec.chapter('海山楼西 · 银杏林','THE GINKGO GROVE',(317.82,546.6,26.1),75.8,31,-62,59,6,.233)
 src='https://news.dlut.edu.cn/info/1022/143385.htm'
 gg=G+'/海山西侧'
 b=Mesh();r=Random(16188)
 p=LineString([(312.26,521.24),(314.84,540.63),(316.13,555.791),(312.17,559.141),(297.93,557.584)])
 route=p.buffer(1.627,cap_style='flat',join_style='round')
 for i in range(0,4):
  group=route.intersection(box(293.,519.+11.625*i,324.,519.+11.625*(i+1)))
  b.extrude(segmentize(group,.858),-.186,.211,'stonebrick',top='porphyry')
  tessellate(b,group,.051,.238,.126,lambda i,j,x,y:northportal.c('步砖'+str(r.randrange(13))),detail=1,base=False,stagger=.5,pitch=.006)
 lanes.follow(b,0)
 for ln in lines(route.boundary):kerbline(b,ln,height=.126)
 walk=b.emit('银杏林 · 红色人行道',gg,info={'资料':src,'养护':'位置和间距为推算值'})
 rec.take('根据修缮照片，把铺红砖的人行道绕过旧楼墙角，按坡度垫平路基',6)
 blocked=unary_union([sd.bunion.buffer(1.44,quad_segs=2),sd.roadpg.buffer(1.081,quad_segs=2),route.buffer(.956)])
 import shapely
 shapely.prepare(blocked)
 area=Polygon([(295.74,551.13),(307.39,540.89),(311.54,513.79),(322.35,513.63),(322.47,532.91),(341.38,556.41),(349.845,568.241),(289.37,558.89)])
 footing=Spacing()
 for x,y,z,k,h,w,det,ob in arbor.pits:
  if 275<x<366 and 490<y<581:footing.record(x,y,.342*w)
 # Recover the soil of the planted terrace under the grove where the
 # generalized courtyard footprint extends past the north wall.
 garden=(area-sd.roadpg.buffer(.768)-route.buffer(.118)-sd.bunion.buffer(.922)).buffer(-.418).buffer(.418)
 b=Mesh()
 for i in np.arange(287.,353.,1.142):
  for j in np.arange(513.,572.,1.173):
   g=box(i,j,i+1.142,j+1.173).intersection(garden)
   if g.area>.006:b.extrude(g,-.134,.158,'midsoil',top='park')
 lanes.follow(b,0)
 b.emit('银杏林 · 裸土和草坡',gg)
 rec.take('给绿地保留土面，在墙角和人行道边切出清晰的种植边界',6)
 b=Mesh();count=0
 for spacing in [3.752,3.174,2.971]:
  if count>=65:break
  mesh=[(x,y)for x in np.arange(290.,349.1,spacing)for y in np.arange(516.,570.,spacing)]
  r.shuffle(mesh)
  for x,y in mesh:
   if count>=65:break
   x+=r.uniform(-.274,.282);y+=r.uniform(-.249,.25);p0=Point(x,y)
   if not garden.contains(p0)or blocked.contains(p0)or footing.conflict(x,y,spacing*.377):continue
   z,n=soil.hit(x,y)
   if n[2]<.895:continue
   footing.record(x,y,spacing*.382)
   h=r.uniform(4.134,6.736);w=r.uniform(1.452,2.63)
   tr=arbor.grow(x,y,z+.012,'ginkgo',h,w,2410+count,gg,r.uniform(-pi,pi),0)
   tr['树群']='海山楼西侧 · 银杏林';tr['种植记录']=src
   z1=z+1.283
   ties(b,x,y,z1,.0475)
   for j in range(3):
    a=j*pi*2/3.+count*2.377;xx=x+.747*cos(a);yy=y+.747*sin(a)
    cane(b,(xx,yy,soil.floor(xx,yy)-.127),(x,y,z1+.071),.026)
   count+=1
 ob=b.emit('海山西 · 新植银杏的竹撑',gg,info={'资料':src,'建模株数':count})
 rec.take('按校方报道的株数布置银杏幼树，给每棵树绑上三根竹撑，避开街沿和楼基',7)
 assert count==65,count
 # 266 columnar junipers follow the inner side of the northern property line.
 rec.chapter('北侧的常绿树篱','THE EVERGREEN BORDER',(405.9,571.,26.17),225.,37,-100,41,5,.127)
 planted0=0
 for j,(n,pg)in enumerate([(62,LineString([(284.,558.36),(308.174,563.53),(327.641,566.36)])),(204,LineString([(327.641,566.36),(365.24,573.322),(405.73,580.38),(458.41,590.628),(484.512,595.423)]))]):
  for i in range(n):
   pt=pg.interpolate((i+.5)*pg.length/n)
   x,y=pt.x,pt.y
   for _ in range(17):
    if sd.roadpg.distance(Point(x,y))>=.89:break
    y-=.477
   z=soil.floor(x,y)
   tr=arbor.grow(x,y,z-.042,'cypress',r.uniform(2.381,3.427),r.uniform(.681,1.063),3741+planted0,gg,r.uniform(-pi,pi),0)
   tr['种植记录']=src;tr['树种']='蜀桧'
   planted0+=1
  rec.take('将'+str(n)+'棵蜀桧沿北侧缓坡等距排开，用实例变化株高与冠幅',6)
 constrain(area);constrain(LineString([(284.,558.36),(484.512,595.423)]).buffer(2.687))
 print('NORTH BORDER',count,planted0,flush=True)
 rec.take('对比旧图与最近整修照片，核对银杏林和北侧常绿树带',7,True,True)
def finished():campus();forecourt();evergreen()

