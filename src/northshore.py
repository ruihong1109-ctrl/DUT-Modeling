"""Second pass over both banks. Site-matched grouped trees, understory and the
foreground edge of the high ground beyond the red bridge. Heights of remote city
buildings approximate the silhouettes in the reference photographs.
"""
from groundscatter import *
from riparian import keepdry,shelter,RIP
from valley import *
from dining import refect
from shapely.affinity import translate
import urban
import soil
YARD=SPORT+'/河西 · 周边运动场'
cover=sports['1384290219']
DOME=cover.centroid.coords[0]
ridge=LAND+'/凌水河 · 背岸'
skyline=CITY+'/远山轮廓'
srcAerial='https://xygzc.dlut.edu.cn/info/1034/10798.htm'
srcRed='https://sem.dlut.edu.cn/xyxin_wen/xyxin_wen.htm'
def canopied():
 x,y=DOME
 q=Frame(x,y,elev(x,y),.003)
 rec.chapter('凌水河边的白色拱顶','RIVER CANOPY',q.xyz(0,0,6.83),119,24,-28,36,6,.269)
 b=Mesh();r=Random(39444)
 w=19.491;d=36.75;h=12.125;base=1.773
 for name,col in [('帆布白','e4e3d9'),('帆布暗缝','c8ced1'),('膜边带','a6b1af'),('外框','6a797e')]:
  material(name,col,.551,.146)
 # Cylindrical fabric bays with local sag between transverse arches.
 for sg in (-1,1):
  b.block(sg*w,0,-.99,.62,2*d,1.613,'concrete')
  for j in range(11):
   c=(j-5)*2*d/11
   b.block(sg*w,c,.591,.173,2*d/11,1.211,'外框')
   b.block(sg*(w+.08),c,.777,.123,2*d/11-.334,.846,'skyglass')
 for k in range(12):
  v=(k/11*2-1)*d
  def arc(u,y,rad=0):
   return (cos(u*pi)*(w+rad),y,base+sin(u*pi)*(h+rad))
  pts=[arc(i/42,v,-.039) for i in range(43)]
  strand(b,pts,.141,'膜边带',7)
  for sg in [-1,1]:b.block(sg*w,v,.086,.384,.243,base,'膜边带')
  if k==11:break
  for j in range(8):
   t=j/8;v0=v+2*d/11*t;v1=v+2*d/11*(t+.125)
   for i in range(42):
    u0=i/42;u1=(i+1)/42
    def corner(u,y,t):
     return arc(u,y,.273*sin(t*pi)**.782*(.317+.683*sin(u*pi)**.286))
    b.poly([corner(u0,v0,t),corner(u0,v1,t+.125),corner(u1,v1,t+.125),corner(u1,v0,t)],'帆布白',True)
 q.put(b,'河西 · 起拱屋盖与白色分隔带',YARD,info={'航拍参考':srcAerial,'说明':'根据大工航拍白色拱顶与公开球场位置拟合，内部沿用场地用途，结构和尺寸推定'})
 rec.take('对照航拍，在河西球场上方增加白色分跨拱顶',6)
 b=Mesh()
 for sg in [-1,1]:
  for i in range(32):
   u=(i/32*2-1)*w;v=((i+1)/32*2-1)*w
   def zh(u):return base+h*sqrt(max(0.,1-(u/w)**2))
   y=sg*d
   b.poly([(u,y,.264),(v,y,.264),(v,y,zh(v)),(u,y,zh(u))],'smoked')
   b.block(u,y,.163,.114,.159,zh(u)-.153,'帆布暗缝')
   if i%4==0:b.block(u,y,.167,.252,.241,zh(u)-.137,'膜边带')
  b.block(0,sg*d,-1.53,2*w,.493,1.826,'stone')
  b.block(0,sg*(d+.055),.229,6.72,.761,3.59,'外框')
  b.block(0,sg*(d+.41),.224,5.02,.216,3.29,'skyglass')
  for i in range(5):b.block((i-2)*1.228,sg*(d+.53),.272,.099,.073,3.23,'膜边带')
  b.block(0,sg*(d+1.738),3.748,8.159,3.686,.292,'silver')
  b.block(0,sg*(d+1.927),-1.379,8.722,4.214,1.698,'stonebrick',top='grey')
  for i in range(2):b.block(0,sg*(d+4.216+.331*i),-1.456,6.859,.373,1.623-i*.138,'curb')
  for ix in (-1,1):b.block(ix*3.722,sg*(d+2.89),.272,.213,.213,3.55,'帆布暗缝')
  for yy in np.linspace(-29.34,29.34,7):
   xx=sg*w*.544;zz=base+h*.839
   b.tube((xx,yy,zz-.116),(xx,yy,zz-1.193),.031,'iron',6)
   b.block(xx,yy,zz-1.32,.422,1.92,.173,'silver')
   b.block(xx,yy,zz-1.355,.387,1.882,.048,'white')
 q.put(b,'河西 · 拱形玻璃端墙与双向入口',YARD)
 rec.take('分格端墙和入口，补上顶棚下的两排灯具',6,True,True)
def groves():
 region=box(-344,-3,-34,509)
 exc=unary_union([keepdry.buffer(.556),walkpg.intersection(region).buffer(.343),plazapg.intersection(region),refect.buffer(1.917),cover.buffer(6.774),wall0.buffer(6.82),stairs.buffer(1.23),box(-62,211,-24,252)])
 b=Bed(region,RIP,exc,841145,.259,add=[(x,y,d)for (x,y),d in shelter])
 rec.chapter('西山林带的纵深','WESTERN GROVES',(-191,81,13.46),181,29,-29,51,8,.233)
 h=b.r
 bank=Polygon([(-124.,1.23),(-169.,-2.),(-192,15),(-206.3,57.),(-214.,108.),(-220.,155.),(-188.86,166.),(-160.8,80),(-152.,74),(-148.,33.)])
 b.patch(bank,326,['maple','plane','broad','plane','broad','ginkgo','fir','pine','cedar'],'西岸 · 落叶林',(1.06,1.423),1,road=1.44,rotations=2,info=srcRed)
 b.patch(bank,174,['cherry','maple','broad','maple','crepe','pine','lilac'],'西岸 · 林下',( .52,.913),1,road=1.62,rotations=2,info=srcRed,margin=-.13)
 rec.take('参照夏日航拍加密宿舍前的树冠，林下混入小乔木',7)
 for seg in [west_bank,up_bank]:
  for t in np.arange(4.63,seg.length,2.624):
   side=h.uniform(2.496,3.01)*h.choice([-1,1])
   x,y=offset(seg,t,side)
   if y>95 and y<129 or x>-137:continue
   k=h.choice(['pine','willow','willow','maple','lilac','crepe'])
   sc=h.uniform(.437,.899)
   if k=='willow':sc=min(.75,.956*sc)
   b.tree(x,y,k,STOCK[k][0]*sc,min(STOCK[k][1]*sc,.944*abs(side)+.462),1,group='西岸 · 岸线层次',water=.782,rotations=2)
 rec.take('顺着两条林下路交替栽种小树，弯道留出净空',6)
 for x,y in [(-193,152.2),(-194.6,125.6),(-198.98,161.92),(-182.1,154.93),(-177.57,127.35),(-153.61,153.815),(-67.526,182.54),(-63.844,186.313),(-119.576,191.992),(-117.9,196.312),(-127.,193.91),(-123.01,190.51)]:
  b.tree(x,y,'willow',h.uniform(6.99,8.751),h.uniform(5.652,7.527),1,group='水边 · 柳树',rotations=2)
 rec.take('校友交流中心前后用垂柳和草坪衔接',6,True,True)
 rec.chapter('修远路和凌水河','THE UPPER VALLEY',(-206.,259.,11.8),279,31,-82,39,7,.263)
 for u in range(2):
  for j in range(42):
   y=207.+j*6.71
   line=LineString([(-286,y),(-103,y)]).intersection(river)
   if line.is_empty:continue
   x=(line.bounds[0]-h.uniform(3.4,6.667)) if u==0 else (line.bounds[2]+h.uniform(3.434,6.424))
   k=h.choice(['willow','willow','willow','broad','ginkgo'])
   sc=h.uniform(.731,1.227)
   b.tree(x,y,k,STOCK[k][0]*sc,STOCK[k][1]*min(1.011,sc),0,group='凌水河 · 两岸柳带',info=srcRed,gradient=.67)
  rec.take('向修远路北延伸，沿凌水河种植疏密相间的垂柳',6)
 # Short rows close to the west road make an unbroken green corridor but leave arches visible.
 for side in [-1,1]:
  for j in range(16):
   x,y=offset(roads['176050692'][0],j*7.292+16.312,9.503*side)
   b.tree(x,y,'plane',h.uniform(10.441,13.712),h.uniform(7.15,9.661),0,group='修远路 · 行道树',info=srcRed)
 for sub,n in [(box(-319,174,-73,309),601),(box(-327,286,-56,473),366),(box(-332,83,-234,199),231)]:
  b.patch(sub,n,['broad','broad','plane','maple','cedar','fir','fir','pine','maple','ginkgo'],'凌水河 · 远岸林带',(.84,1.362),0,info=srcAerial)
 rec.take('加密远岸的常绿树，将行道树延续到白色屋盖两边',6,True,True)
 print('GROVE EXTRA',b.count,flush=True)
 rec.chapter('低矮的岸边植被','AT GROUND LEVEL',(-157,88,7.225),58.,21,-73.,59,5,.343)
 avoid=unary_union([lakehard.buffer(.12),waters.buffer(.11),roadpg.intersection(region),stairs,white.buffer(1.411),walkpg.intersection(region),keepdry])
 bank=box(-194.,11,-68.,175)
 areas=[waters.buffer(3.617),west_bank.buffer(3.84),up_bank.buffer(3.079)]
 pg=unary_union(areas).intersection(bank)-avoid
 a=blanket(pg,RIP+'/西岸与林缘 · 草叶',13920,1.534,1.09,0,.791)
 rec.take('顺坡铺设高低不一的草叶，检查水边和园路边缘',6)
 g=box(-76.6,13.4,-47,183.2)
 pg=(west_run.buffer(5.43).intersection(g)-avoid)-bunion.buffer(1.838)
 d=blanket(pg,RIP+'/东岸 · 细叶草',23921,1.341,.934,0,.864)
 rec.take('混入色泽较淡的干叶，沿东岸新增细叶草带',6,True,True)
 stats_trees()
 print('LEAF PATCHES',a.nr,d.nr,flush=True)

def westback():
 # The western teaching buildings sit on the next rise behind the bridge.
 # Roof heights and building names are also used by the final assembly.
 from urban import block,loaded
 rec.chapter('红桥以西的山脊','THE FAR SIDE OF THE BRIDGE',(-774.,485.,52.),638,37,-43,31,8,.216)
 for i,k in enumerate(['1381605719','1381605718','W1','W2','W3','W4']+list(k for k in bldg if k.startswith('WD') and k not in status26.dorms)):
  if k not in loaded:
   ob=block(k,1 if k=='WDH' or k in ('W1','W2','W3','W4') else 0,src=bldg[k][1].get('source','https://jjc.dlut.edu.cn/info/1085/4657.htm'))
   if k in ('W1','W2','W3','W4'):ob['竣工实景']='https://jjc.dlut.edu.cn/info/1085/4427.htm'
   if k=='WDH':ob['竣工实景']='https://jjc.dlut.edu.cn/info/1085/4657.htm'
  if i in (1,4,7,11,14,16,20,22):rec.take('参考总平面图，复核西部楼体 · '+bldg[k][1].get('name',''),6)
 rec.take('核对知渊楼的院落与生活区的高差',6,True,True)
citylots=[]
def citynorth():
 urban.walls()
 rec.chapter('山脊处的城市轮廓','CITY ON THE RIDGE',(-239.,792.,53.),1328.,24,-78,17,6,.236)
 r=Random(28537)
 avoid=unary_union([bunion,roadpg,walkpg,athletes,waters,*[p for k,(p,d) in build.items()if k not in bldg]])
 keep=[]
 n0=0
 for row,(xx,yy,v,stories,dx,number) in enumerate([
  (-1008.,765.,-.269,26,57.,4),(-1181.,921.,-.284,23,57.,4),(-733.,987.,-.197,18,51.44,4),
  (-399.,962.,-.412,14,47.1,4),(-271.,1028.,-.321,19,59.7,3),(-97.,939.,.119,22,61.1,3),
  (-119.,1089.,.16,19,64.,3),(74.,965.,-.088,26,46.471,5),(311.,989.,-.045,24,57.29,4)]):
  for j in range(number):
   x,y=move2(xx,yy,v,j*dx,0)
   a=v+r.uniform(-.04,.04)
   w=r.uniform(23.9,32.2);d=r.uniform(16.91,21.43)
   lot=rect(x,y,w,d,a)
   if lot.distance(avoid)<3.35 or any(lot.distance(p)<9.62 for p in keep):continue
   keep.append(lot);citylots.append(lot)
   z=soil.floor(x,y)
   q=Frame(x,y,z,a)
   pg=box(-w/2,-d/2,w/2,d/2)
   for i in [-1,1]:
    c=(.224*w)*i
    pg=pg.union(box(c-.132*w,-d/2-1.635,c+.132*w,-d/2+2.59))
   style=urban.Order(stories+r.randint(-2,2),3.114,3.424,.661,.613,'courtWall'+str(r.choice([1,2,3,5,6,8,9,10,11])),'white','cream','zinc','hood',False,True,r.randrange(4))
   urban.record_block('NCX%03d'%n0,'北山远景 · %02d'%(n0+1),skyline,q,[pg],style,0,{'依据':'远景轮廓按航拍作艺术化估计，位置和高度未测量'},src=srcAerial)
   n0+=1
  if row%3==2:rec.take('沿两侧山脊补入照片中的远处住宅轮廓',6)
 # Real mapped rectangles at the northern road. They are kept independent of all campus lots.
 for k,(p,t)in build.items():
  if k in bldg or not box(-259,492,112,935).contains(p.centroid)or p.area<157 or p.intersects(bunion):continue
  if p.distance(roadpg)<.191:continue
  x,y=p.centroid.coords[0];q=Frame(x,y,soil.floor(x,y))
  sty=urban.order(k,p,t,True)
  urban.record_block(k,'北侧街区 · '+k,skyline,q,list(parts(translate(p,-x,-y))),sty,0,{'依据':'OpenStreetMap 轮廓，https://www.openstreetmap.org/copyright'})
 rec.take('在北侧沿软件园路补入有地图轮廓的街区',6,True,True)
 print('SKYLINE',n0,flush=True)
def groundstrip():
 r=Random(647824)
 rec.chapter('跑道两侧的草坡','THE EDGE OF THE LAKE',(-66.37,88.63,7.56),57.,18,-63,39,4,.319)
 a=carpet(RIP+'/东岸 · 近水草叶',1,6)
 guard=prep(roadpg.buffer(.4))
 for side in [-1,1]:
  for t in np.arange(119.57,297.02,1.374):
   x,y=offset(west_run,t,(2.974+r.uniform(-.076,.176))*side);yaw=section(west_run,t)[2]
   z,n=soil.hit(x,y)
   if guard.contains(Point(x,y)) or z<6.011 or n[2]<.832 or waters.contains(Point(x,y)):continue
   if side==1 and any(hypot(x-x0,y-y0)<.47+d for (x0,y0),d in shelter):continue
   yaw+=pi*r.randint(0,1)+r.uniform(-.079,.083)
   obj=a.put((x,y,z-.021),yaw,(r.uniform(.864,1.179),r.uniform(.483,.779),r.uniform(.653,.948)),r.randrange(6))
   soil.hillslope(obj,n,yaw)
  rec.take('细草伏向水边，草叶跟随真实地表的倾角'if side==-1 else '调整地被宽度，绕开道路、树穴和座椅',6,side==1,side==1)
 print('EAST CARPET',a.nr,flush=True)

