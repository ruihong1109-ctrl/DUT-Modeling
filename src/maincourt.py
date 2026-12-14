"""Main court from the building steps to Shuyang Road.
Contours estimated by registering the frontal and oblique summer photographs.
All tile centres are measured in model metres, relative to the central bay.
"""
from sidehalls import *
import arbor,hedgerow,hedgeball,deodar,meadow,salvia
from paving import tessellate
from botany import Variants
refeast='https://www.dlut.edu.cn/?detailType=1'
refwest='https://www.dlut.edu.cn/xxgk.htm'
reflamp='https://math.dlut.edu.cn/info/1043/7771.htm'
def put(b,nm,op,sub='',bev=0,ref=refeast,**kw):
 ob=mq.put(b,nm,P+sub,bevel=bev,info={'外观参考':ref,'说明':'按照片透视和相邻建筑推估位置，尺寸未实测',**kw})
 rec.take(op,5)
 return ob
def courtcoat():
 if '水磨黄0'in mats:return
 for prefix,cols in [('水磨黄',['d3bca5','d6bc9c','ceb596','d7bd9e','d6b59b','cdad94']),
 ('象牙岩',['d8ceba','cfbca7','cfbfa9','d3c1ae','d1bfa7','cabda8']),
 ('雪花岩',['c2bcb1','bdb8ab','c5c1ba','c3b9ac','c7c2b7','c8c3b8']),
 ('檀红',['b5775b','b37856','b5785a','b5785d','ba7e60','ae7055']),
 ('褐红石',['915d4e','885443','925a46','8b5040','7f4a3c','905642'])]:
  for k,tone in enumerate(cols):material(prefix+str(k),tone,.649,.026,0,.284,14.912,.0021)
 for k,c,r,m in [('白漆钢管','bec4c3',.317,.489),('路灯花架','2775b8',.312,.366),('孔雀蓝','286797',.327,.244),
 ('反光漆','eaedd8',.393,.194),('黑色桶盆','343638',.347,.147),('花箱立板','494339',.498,.053),
 ('棕刷油','874e38',.381,.077),('石缝深','7a5743',.562,.026),('旧石缝','968a75',.642,.012),('香樟色','5c752a',.859,.018)]:
  material(k,c,r,m,0,.092,16.3,.002)
 material('乳白灯球','ecede3',.371,.176,.12)
 aggregate('纪念台麻面','b9907f','9c7061',.419)
 aggregate('纪念台磨面','ca9786','97564a',.248)
 aggregate('细麻路沿','b6b4a7','8c887a',.701)
def mirror(area,sd):
 return area if sd==1 else affinity.scale(area,xfact=-1,yfact=1,origin=(0,0))
def lawnoutline():
 # Four rounded corners frame the central paving, two small islands near the stairs.
 p0=box(13.212,-8.069,51.042,.986).buffer(-2.193).buffer(2.193)
 p1=box(32.717,-47.652,50.967,-21.221).buffer(-3.223).buffer(3.223)
 p2=box(29.742,-122.133,53.851,-54.032).buffer(-4.177).buffer(4.177)
 return [mirror(a,sd)for sd in [1,-1]for a in [p0,p1,p2]]
def outergarden():
 # Arc and two lobes. Central walk is a break in the two outer planting beds.
 c=Point(0,-97.891)
 half=c.buffer(12.042,quad_segs=33)&box(-16,-116,16,-97.891)
 a=box(2.251,-124.193,21.219,-97.891)
 outer=a-Point(0,-97.891).buffer(14.968,quad_segs=30)
 clip=box(12.52,-124.3,21.249,-116.0)-Point(12.792,-115.767).buffer(8.426,quad_segs=30)
 wing=((outer-clip).buffer(-.418).buffer(.418)).simplify(.014)
 return [half,wing,mirror(wing,-1)]
def boundary():
 # Outer hedge in a horseshoe and two narrow lawns. Keep two narrow openings
 # on the side of the small paths closest to the plinth.
 block=box(-19.985,-88.675,19.985,-50.312)-box(-14.437,-90.,14.437,-63.907)
 return block.buffer(-1.133).buffer(1.133).simplify(.018)
def stones():
 courtcoat()
 rec.chapter('用方石复原铺地线','THE FORECOURT',mq.xyz(0,-21,1.41),94.6,42,-109,43,7,.166)
 ranges=lawnoutline();step=box(-11.791,-8.253,11.791,.314)
 p0=box(-58.184,-52.083,58.184,.391)|box(-57.914,-1.31,57.914,1.764)
 p1=box(-29.755,-121.133,29.755,-52.082)|box(-22.451,-124.583,22.451,-117.295)
 terrace=box(-12.471,-89.356,12.471,-65.015)
 rim=boundary();tongues=outergarden()
 tiles=p0-unary_union(ranges+[step,rim])
 shoulder=p1-unary_union(ranges+ [terrace,rim]+tongues)
 exclude(mq,box(-91.6,-125.016,92.53,41.236))
 detail=(lambda i,j,x,y: 2 if abs(x)<17.51 and y<-9.23 and y>-45.269 else 1)
 def pattern(i,j,x,y):
  # Double terracotta borders and one fine counterline in each warm border bay.
  u=abs(x)
  def strip(t):
   return '檀红' if t<.365 else ('水磨黄'if t<.916 else None)
  stripe=min([abs(u-k)for k in (3.6,9.6,15.,21.6,27.6,33.6,40.8,50.4,56.4)])
  for x0 in [13.8,16.2,29.4]:
   if abs(u-x0-.301)<.188 and y<-11.4 and y>-45.6:return '檀红'
  for y0 in [-13.2,-39.6,-46.2]:
   if abs(y-y0)<.34:return '檀红'
   if abs(y-y0)<.91:return '水磨黄'
  if y>-13.2 and u<31.26:return '雪花岩'
  if y<-46.2:return '象牙岩' if not (y<-50.4 and u>20.)else '雪花岩'
  if stripe<.41:return '水磨黄' if 14.32<u<15.6 else '檀红'
  if stripe<.64:return '水磨黄'
  if 14.411<u<15.599:return '象牙岩'
  return '雪花岩'if u>21.9 else '象牙岩'
 def peripheral(i,j,x,y):
  if any(abs(y-p)<.417 for p in [-54.,-64.2,-73.8,-82.8,-92.4,-96.6,-105.6,-116.4]) or any(abs(abs(x)-p)<.397 for p in [3.6,10.2,22.8,27.6]):
   return '水磨黄'
  return '雪花岩'if abs(x)>18 else '象牙岩'
 def draws(pg,name,op,style,dt=detail):
  b=Mesh();rng=Random(665+int(pg.area))
  mark=count['paver']+count['paver_cut']
  tessellate(b,pg,.106,.6,.6,lambda *args:style(*args)+str(rng.randrange(6)),detail=dt,pitch=.009,grout='旧石缝',seed=6947)
  amount=count['paver']+count['paver_cut']-mark
  print('STONE COURT',name,amount,flush=True)
  put(b,name,op,'/石材',分块=amount)
 middle=box(-31.2,-51.001,31.2,2.01)
 draws(tiles&middle,'主楼前 · 方石中场','按主楼门心对称排布暖灰色方砖，错开陶红色镶边',pattern)
 for sd,t in [(1,'东'),(-1,'西')]:
  pg=box(0,-56,59,2.01)
  draws((tiles-middle)&mirror(pg,sd),t+'侧楼 · 内院方石','顺接'+t+'侧楼的散水、台阶和地面接缝',pattern,1)
 draws(shoulder,'主楼至书阳路 · 方石侧道','沿弧形花坛逐块切边，给根系和排水留出条带',peripheral,1)
 b=Mesh()
 for pg in ranges+[rim]+tongues:
  b.extrude(pg,-.291,.453,'须弥座','香樟色')
  kerb(b,pg,.194,.257,.121,'细麻路沿','须弥座',.724,1)
  b.extrude(pg.buffer(-.099),.154,.022,'midsoil','park'if pg not in tongues else 'darksoil')
 put(b,'草坪与花池 · 石边','让花坛路缘高出广场，逐块转角、在土面留出栽植带','/石材',ref=refwest)
 # The walls of the terrace and the relief on its base are kept separate.
 b=Mesh();y=-77.18;w=24.945;d=24.34
 for j in range(4):
  a=w-j*.668;v=d-j*.668;z=.106+j*.151
  b.block(0,y,z,a,v,.147,'纪念台麻面')
  b.block(0,y,z+.108,a+.023,v+.026,.043,'纪念台磨面')
  for side in [-1,1]:
   for k in range(1,round(a/.917)):b.block(a*(k/round(a/.917)-.5),y+side*v*.5,z,.008,.02,.136,'石缝深')
   for k in range(1,round(v/.982)):b.block(a*side*.5,y+v*(k/round(v/.982)-.5),z,.02,.008,.142,'石缝深')
  if j==3:
   for ii in range(34):
    for jj in range(34):
     paver(b,(ii-16.5)*a/34,y+(jj-16.5)*v/34,.752,a/34,v/34,('grainrose'if ii in [1,32]or jj in [1,32]else 'grainwarm')+str((ii*7+jj*3)%6),.008,.004,.052,1)
 for a,v,z,h,m in [(10.431,9.813,.738,.231,'纪念台磨面'),(9.854,9.114,.96,.221,'纪念台麻面'),(7.725,6.957,1.18,.302,'纪念台磨面'),(5.622,5.209,1.481,.553,'纪念台麻面')]:
  b.block(0,y+1.139,z,a,v,h,m)
 for j in range(5):
  b.block(0,y+1.139,2.034+j*.949,5.193,4.831,.948,'石缝深')
  b.block(0,y+1.139,2.043+j*.949,5.216,4.854,.935,'纪念台麻面')
 b.block(0,y+1.139,6.776,5.43,5.098,.228,'纪念台磨面')
 b.block(0,y+1.139,7.001,4.348,4.014,.376,'肩墙')
 put(b,'广场 · 纪念台基','沿台基四面铺四级石阶，按水平砌缝分开基座和压顶','/台基',.011,说明_范围='石阶与基座，摄影避开人物雕塑。')
def lighting():
 rec.chapter('广场灯与花钵','LIGHTS AND PLANTERS',mq.xyz(0,-32.63,5.483),72.45,14,-119,33,6,.171)
 b=Mesh()
 for sd in [-1,1]:
  for k,y in enumerate([-13.624,-41.845]):
   x=sd*(34.257 if not k else 33.77)
   z=.174 if k else .105
   b.cyl(x,y,-.091,.586,.346,'须弥座',12)
   b.cyl(x,y,.252,.427,.149,'白漆钢管',16)
   b.cyl(x,y,.394,.373,.881,'孔雀蓝',16,.294)
   b.cyl(x,y,1.262,.333,.126,'路灯花架',12)
   b.cyl(x,y,1.367,.169,9.024,'白漆钢管',14,.098)
   b.cyl(x,y,9.197,.239,.386,'孔雀蓝',16)
   b.cyl(x,y,9.552,.319,1.081,'路灯花架',16,.275)
   b.cyl(x,y,10.378,.52,.157,'孔雀蓝',16)
   b.cyl(x,y,10.548,.148,1.618,'白漆钢管',14,.087)
   for i in range(6):
    a=i*pi/3+.267
    pt=lambda d,h:(x+cos(a)*d,y+sin(a)*d,h)
    p=pt(1.371,11.857)
    for u,v in [(pt(.134,10.14),pt(.809,10.817)),(pt(.809,10.817),pt(1.367,11.095)),(pt(1.367,11.095),p),(pt(1.365,11.092),pt(.175,11.24))]:
     b.tube(u,v,.058,'路灯花架',9)
    b.cyl(p[0],p[1],11.577,.116,.148,'孔雀蓝',10,.185)
    b.sphere(*p,.294,.294,.317,'乳白灯球',14,9)
    b.tube(pt(.214,9.359),pt(.42,10.379),.038,'白漆钢管',7)
   b.cyl(x,y,12.158,.217,.181,'孔雀蓝',11,.297)
   b.sphere(x,y,12.526,.373,.373,.396,'乳白灯球',16,9)
 put(b,'广场 · 四座七球灯','按照片恢复白漆灯杆、蓝色花架和上下两层乳白灯球','/灯具',ref=reflamp)
 b=Mesh()
 for i in range(8):
  x=(-17.964+4.68*i)if i<4 else 17.964-4.68*(7-i);y=-58.31
  b.cyl(x,y,-.289,.298,.632,'须弥座',14)
  b.cyl(x,y,.311,.168,.467,'inox',16,.101)
  b.cyl(x,y,.754,.084,10.28,'inox',12,.051)
  b.sphere(x,y,11.109,.124,.124,.138,'inox',12,7)
  b.tube((x+.134,y,1.369),(x+.046,y,10.982),.006,'反光漆',5)
 for k in range(-5,6):
  x=2.371*k
  b.cyl(x,-10.417,.103,.244,.067,'细麻路沿',16)
  b.cyl(x,-10.417,.171,.07,.633,'silver',12,.056)
  for z in [.582,.692]:b.cyl(x,-10.417,z,.074,.044,'反光漆',12)
  b.sphere(x,-10.417,.818,.082,.082,.069,'inox',12,6)
 put(b,'广场 · 两列旗杆与入口柱','依照片在绿地内插入八根旗杆，把入口路桩排在台阶前','/灯具')


def prime():
 # Near the main building, pairs of rounded pines, some irregular deciduous
 # trees and umbrella-like cedars enclose the face. Keep the entrance open.
 r=Random(3415);zone=P+'/近楼树阵'
 rec.chapter('主楼前的松树','PINES AND CEDARS',mq.xyz(-9.643,-18.177,5.463),73.63,18,-117,41,6,.221)
 z=.176
 for sd in (-1,1):
  for i,(x,y,kind,h,w,level) in enumerate([
    (15.72,-5.314,'pine',5.58,5.944,2),(18.33,-2.976,'pine',6.237,4.996,1),
    (21.747,-3.663,'pine',6.967,6.614,2),(25.114,-4.424,'maple',6.518,5.119,1),
    (28.657,-4.018,'pine',6.682,5.766,2),(31.312,-2.429,'cypress',6.778,3.271,1),
    (33.948,-3.901,'pine',7.784,6.132,1),(37.269,-3.942,'pine',6.567,6.888,1),
    (40.619,-2.658,'pine',7.869,6.226,1),(43.541,-4.136,'maple',8.292,6.77,1),(47.869,-4.471,'pine',7.612,6.227,1),
    (39.611,-27.68,'雪松',17.486,13.541,2),(46.326,-32.928,'雪松',14.763,10.279,1),
    (38.168,-37.908,'雪松',16.878,12.981,1),(44.635,-41.552,'pine',9.782,7.445,1),
    (35.316,-25.797,'cypress',5.374,3.62,1),(35.547,-32.954,'pine',7.232,5.29,1),
    (48.88,-26.147,'broad',8.626,6.627,1),(48.972,-37.498,'broad',9.846,6.347,1)]):
   dx,dy=sd*(x+r.uniform(-.327,.319)),y+r.uniform(-.37,.374)
   h*=r.uniform(.927,1.068);w*=r.uniform(.947,1.03)
   a=r.uniform(-pi,pi);seed=r.randrange(1,1000000)
   if kind=='雪松':deodar.grow(*mq.xyz(dx,dy,z),h,w,seed,zone,a,level,r.randrange(2))
   else:arbor.grow(*mq.xyz(dx,dy,z),kind,h,w,seed,zone,a,level)
  rec.take(('西'if sd<0 else '东')+'侧松枝沿窗摊开，高雪松退到广场两侧',5)
  for i in range(14):
   x=sd*(18.944+i*2.262);y=-6.314+r.uniform(-.22,.343)
   h=r.uniform(1.041,1.941);w=r.uniform(1.841,2.883)
   hedgeball.shrub(zone,mq.xyz(x,y,z),(w,w*.87,h),'暖'if i%4==3 else '青',i%4,0,r.uniform(-pi,pi))
  for j in range(5):
   hedgerow.knotted(mq,zone,(sd*(34.017+r.uniform(-.162,.311)),-29.683-3.92*j,z),r.uniform(3.124,4.377),1.948,seed=47791+j+sd*2144)
  rec.take('在门廊两侧错开修剪球和造型桧柏，留出踏步通道',5)
def dianthus(b,r,k,near=False):
 # Dianthus chinensis. Opposite narrow leaves, pointed calyx, five petals
 # with a pinked rim and a ring of dark colour at the base.
 meadow.dyes()
 if '石竹0' not in mats:
  for i,c in enumerate('840c2a ae0f2a ce1a39 d8213d e33452 ed4560 f27885 f5a0a6 f3ced0 f3e7da'.split()):arbor.foliage('石竹'+str(i),c,.173)
 for j in range(13 if near else 9):
  a=j*2.399+r.uniform(-.31,.29);reach=r.uniform(.026,.151);h=r.uniform(.191,.323)
  A=(0.,0.,-.034);B=meadow.pt(0,0,0,a,reach*.51,0.,h*.36)
  C=meadow.pt(0,0,0,a,reach,0.,h)
  b.tube(A,B,.0031,'花叶2',5,.0024)
  b.tube(B,C,.0024,'花叶3',5,.0018)
  for i in range(4):
   p=mid(A,B,.44+.231*i)if i<3 else mid(B,C,.349)
   for side in [-1,1]:
    theta=a+i*1.629+side*pi*.51
    blade(b,*p,theta,.0133,r.uniform(.034,.072),.0561,.033,'花叶'+str(r.randrange(1,5)),4 if near else 2)
  b.cyl(*C,.004,.016,'花叶2',7,.0084)
  if j==5 or r.random()<.13:continue
  m=1 if not k%5 else r.choice([2,3,3,4])
  ox,oy,oz=C
  b.sphere(ox,oy,oz+.017,.0039,.0039,.0035,'花芯4',5,3)
  for i in range(5):
   theta=i*tau/5+a;ang=r.uniform(.035,.387)
   start=len(b.v);n=10 if near else 4
   for q in range(4):
    t=[.0,.364,.784,1.][q];L=.026*t
    for j0 in range(n+1):
     u=(j0/n-.5)*1.161;rr=L*(1+.136*(j0%2)if q==3 else 1.)
     b.v.append((ox+rr*cos(theta+u),oy+rr*sin(theta+u),oz+.016+rr*(ang+.37*abs(u))+.0023*sin(t*pi)))
     if j0*q:
      s0=start+(q-1)*(n+1)+j0-1
      b.face([s0,s0+n+1,s0+n+2,s0+1],'石竹'+str(m+[0,1,3][q-1]),True)
def pots():
 r=Random(8681);g=P+'/列植花钵'
 b=Mesh();spots=[]
 for sd in [-1,1]:
  for j in range(11):
   x=sd*14.976;y=-14.471-j*3.064
   for u in [-.422,.422]:
    for v in [-.914,.914]:b.block(x+u,y+v,.102,.122,.134,.113,'孔雀蓝')
   b.block(x,y,.191,1.056,2.13,.312,'黑色桶盆',top='midsoil')
   for i in range(22):
    yy=y+(i-10.5)*.096
    for d in [-1,1]:b.block(x+.541*d,yy,.187,.042,.092,.393,'花箱立板')
   for d in [-1,1]:
    b.block(x,y+d*1.057,.187,1.083,.051,.388,'花箱立板')
    b.block(x,y+d*1.054,.551,1.134,.067,.041,'黑色桶盆')
    b.block(x+.535*d,y,.551,.069,2.156,.041,'黑色桶盆')
    for t in [-.471,.471]:
     b.tube((x+t,y+1.077*d,.446),(x+t,y+1.086*d,.446),.021,'pewter',8)
   for u in range(4):
    for v in range(8):
     spots.append((x+(u-1.5)*.248+r.uniform(-.022,.034),y+(v-3.5)*.253+r.uniform(-.032,.027),j))
 put(b,'两列可移动花箱','放出二十二个花箱，分别加底托、立板、金属包边和土层','/列植花钵')
 dian=Variants('中国石竹',g,7,lambda b,r,k:dianthus(b,r,k,k<3),721)
 sage=Variants('蓝花鼠尾草',g,5,lambda b,r,k:meadow.salvia(b,r,k,int(k<2)),136)
 lip=salvia.nursery(g,0,7)
 for j,(x,y,yj)in enumerate(spots):
  sz=r.uniform(.962,1.193)
  lib=(sage if r.random()<.058 else dian if r.random()<.657 else lip)
  lib.put(mq.xyz(x,y,.503),r.random()*tau,(sz,sz,r.uniform(.937,1.146)),r.randrange(lib.n))
  if j in (214,437):rec.take('在花箱中间点栽穗状花序，四周分散成簇的中国石竹',5)
 print('FLOWER COURT',dian.nr,sage.nr,lip.nr,flush=True)
 rec.take('为同一种草花选择不同花序方向和株型，核对花箱两端的轮廓',5)


def finalfront():
 rec.chapter('檐口到松枝','FINISHING THE MAIN FACADE',mq.xyz(0,-1.619,7.381),51.31,5,-114,42,4,.203)
 b=Mesh()
 # The rainwater drainpipe turns back just below the coping.
 for sd in [-1,1]:
  for x,y,z in [(21.914,-.069,24.56),(30.813,.964,20.18),(39.923,1.317,16.524),(52.313,1.33,16.524)]:
   u=sd*x
   b.cyl(u,y,.447,.071,z-.901,'aluframe',12)
   b.tube((u,y,.511),(u,y-.247,.231),.073,'aluframe',12)
   b.tube((u,y,z-.517),(u,y+.266,z-.218),.073,'aluframe',12)
   b.cyl(u,y+.266,z-.23,.074,.326,'aluframe',12,.139)
   for h in np.arange(.662,z-.541,2.823):
    b.cyl(u,y,h,.084,.058,'灰绿',10)
    b.block(u,y+.214,h+.019,.116,.391,.041,'灰绿')
 # Below the first-storey cornice are horizontal joints. At the sides they
 # end on the quoins instead of running across glass or spanning reveals.
 for sd in [-1,1]:
  for j in range(4):
   x=sd*((j+2.5)*3.913 if j<3 else 20.682)
   w=.947 if j<3 else 2.429
   v=-.145 if j<3 else -.339
   for k in range(5):b.block(x,v,1.813+.568*k,w,.019,.016,'灰泥分缝')
  for x,w in [(26.291,8.825),(44.557,27.876)]:
   y=.98 if x<30 else 1.696
   for t in [1.368,4.111,4.267,4.46]:
    b.block(x*sd,y,t,w,.08,.034,'披水')
  for j in [1,2,3,4,5]:
   x=sd*(j-.5)*3.913
   for z in [8.871,12.497,16.239,19.063]:
    b.block(x,-.283,z,1.102,.023,.014,'浅米压顶')
 put(b,'中楼 · 分格与雨水管','将檐下雨水管贴回转角，检查勒脚的分格线与窗洞是否冲突','/立面细部')
 r=Random(62173);zone=P+'/近楼树阵'
 for sd in [-1,1]:
  for j,(u,y,h,w) in enumerate([(14.08,-3.493,4.393,3.365),(16.466,-6.803,3.885,3.149),
  (19.522,-5.427,5.383,4.065),(23.726,-6.769,3.851,3.422),(27.876,-6.584,4.103,3.801),
  (31.198,-6.745,4.856,3.742),(38.251,-6.27,4.751,3.471)]):
   arbor.grow(*mq.xyz(sd*u,y,.176),'broad',h*r.uniform(.944,1.11),w,r.randrange(10000),zone,r.uniform(-pi,pi),1)
  for j in range(3):
   hedgeball.shrub(zone,mq.xyz((14.19+1.1*j)*sd,-6.13+r.uniform(-.38,.34),.176),(2.22,2.31,r.uniform(1.482,2.131)),'青',2+j,1,r.uniform(-pi,pi))
  rec.take('依夏季侧向航拍补足'+('西'if sd<0 else '东')+'侧台阶边缘的低枝和圆冠',5)
 g=P+'/林下玉簪'
 hostas=Variants('玉簪',g,7,lambda b,r,k:meadow.hosta(b,r,k,1 if k==2 else 0),751)
 for sd in [-1,1]:
  for j in range(65):
   x=sd*(15.431+.473*j+r.uniform(-.073,.074));y=-7.488+r.uniform(-.254,.167)
   hostas.put(mq.xyz(x,y,.176),r.uniform(-pi,pi),r.uniform(.736,1.046))
 rec.take('对照校园绿化记录，在松林边缘补一层玉簪',5)

