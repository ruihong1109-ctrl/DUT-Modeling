"""The two transverse buildings on the 1963 axis. Both sides are modelled.
Survey rectangles differ slightly and have been kept independent.
The east footprint is fitted to the four-storey renovation report.
"""
from portico import *
import hedgeball
def edgework(b,x,z,n):
 # Pairs of linked fretwork ornaments under the upper openings
 # with stepped corner returns in the surrounding recess.
 for t,w,d,h,col in [(z,2.302,.042,1.307,'檐部'),(z+.071,2.156,.068,1.166,'老喷砂')]:
  b.block(x,-.042-.5*d,t,w,d,h,col)
 for p in [-1,1]:
  for q in [-1,1]:b.cyl(x+1.009*p,-.119,z+.642+.501*q,.071,.062,'浅米压顶',8)
 for sd in [-1,1]:
  coords=[(.094,-.241),(.331,-.241),(.331,-.151),(.406,-.151),(.406,.158),(.336,.158),(.336,.242),(.112,.242),(.112,.153),(.043,.153),(.043,-.161),(.289,-.161),(.289,.066),(.166,.066),(.166,-.086)]
  pts=[(x+sd*u,-.137,z+.65+v)for (u,v)in coords]
  for p,q in zip(pts,pts[1:]):b.beam(p,q,.032,'檐部',.031,up=(0,1,0))
 b.block(x,-.129,z+.619,.321,.056,.04,'檐部')
def bulkdoor(b,x,w,dz):
 # Fixed light above paired leaves, transoms and panels with low bronze handles.
 r=Random(1522+int(10*x))
 rosewood(b,x,.137,dz,w,2.635,2,1,1722+int(10*x))
 z=dz+2.633
 b.block(x,.156,z,w,.127,.941,'暗褐窗框')
 for j in range(4):
  for k in range(3):
   b.block(x+w*(j-1.5)/4,.089,z+.042+.298*k,w/4-.046,.053,.243,'老楼玻璃'+str(r.choice([2,3,4,5])))
def arched_hall(b,span=15.66):
 r=Random(621157);holes=[]
 for k in [-1,0,1]:
  x=k*3.122
  for j in range(3):
   high=5.336+3.768*j
   if j==2:
    pg=arched(x,high,2.193,2.753,1.086,32)
    holes.append(pg)
    solid_xz(b,pg.buffer(.185,join_style=2)-pg,-.158,.331,'肩墙')
    sash(b,x,high,2.193,2.753,r,2,.714,None,'暗褐窗框',arch=True)
   else:
    holes.append(rectangle(x,high,2.193,2.383))
    sash(b,x,high,2.193,2.383,r,2,.752,r.choice([5,6,7,11,13]),'暗褐窗框')
    b.block(x,.223,high+.751,2.138,.096,.064,'暗褐窗框')
    edgework(b,x,high+2.42,j)
   for sd in [-1,1]:
    b.block(x+sd*1.183,-.093,high-.164,.185,.23,(2.917-1.075 if j==2 else 3.773),'浅米压顶')
  holes.append(rectangle(x,.883,1.899,3.586))
  bulkdoor(b,x,1.899,.885)
 for d in [-1,1]:
  for j in range(4):
   h=1.611 if not j else 5.329+(j-1)*3.766
   ht=2.672 if not j else 2.383
   holes.append(rectangle(d*5.992,h,1.471,ht))
   sash(b,d*5.992,h,1.471,ht,r,2,.742,None,'暗褐窗框')
  x=d*1.562
  b.block(x,-.05,2.865,.331,.134,.865,'旧铜拉手')
  b.block(x,-.164,2.912,.234,.119,.778,'肉桂灯')
  b.block(x,-.221,3.269,.296,.019,.047,'旧铜拉手')
  b.block(x,-.221,2.951,.017,.019,.731,'旧铜拉手')
  for xx in [-.134,.134]:b.block(x+xx,-.193,2.87,.034,.072,.859,'门线')
 wall=box(-span*.5,.732,span*.5,17.531)-unary_union(holes)
 solid_xz(b,wall.intersection(box(-9,0,9,4.749)),0,.671,'复古花台')
 solid_xz(b,wall.intersection(box(-9,4.749,9,18)),0,.559,'老喷砂')
 for x in [-6.185,6.185]:bands(b,x,0,1.326,3.226,.459)
 for z in [4.673,4.854,15.897,17.438]:bands(b,0,0,z,span,.85 if z>15 or z==4.854 else .359,cap=z==17.438)
 b.block(0,-.774,4.56,10.131,1.658,.127,'台阶火烧板')
 b.block(0,-.761,4.677,10.245,1.771,.121,'披水')
 for x in [-3.043,3.043]:b.cyl(x,-1.274,4.514,.131,.07,'肉桂灯',12)
 b.block(0,-1.017,.097,10.917,2.162,.787,'台阶火烧板')
 stair(b,0,-2.097,10.173,5,.884,.115,.284)
 for side in [-1,1]:
  x=side*6.134
  b.block(x,-1.813,-.21,1.721,2.477,1.098,'复古花台')
  b.block(x,-1.813,.869,1.855,2.6,.143,'台阶火烧板',top='midsoil')
  b.block(x,-1.813,.997,1.518,2.263,.018,'darksoil')
  for dd in [-1,1]:
   b.block(x+dd*.854,-1.813,1.004,.159,2.643,.063,'檐部')
   b.block(x,-1.813+dd*1.232,1.004,1.781,.174,.063,'檐部')
def square_hall(b,span=10.01):
 r=Random(50029);holes=[]
 # The inner face has two full-height piers. Windows of the central stair
 # are wider than the flanking single openings and have different floor levels.
 for u,w in [(0,3.672),(-3.114,1.428),(3.114,1.428)]:
  for z,h in [(1.022,1.887),(4.48,1.93),(7.849,2.104),(11.45,4.211)]:
   if u==0 and z<2:continue
   holes.append(rectangle(u,z,w,h))
   sash(b,u,z,w,h,r,2,.725,r.choice([3,5,6,9,13]),'暗褐窗框')
   if h>4:
    for j in range(1,7 if u==0 else 3):
     b.block(u,.172,z+.548*j*(1 if u==0 else 2),w,.09,.044,'暗褐窗框')
   if not u:
    for side in [-1,1]:b.block(u+side*1.262,.159,z,.057,.115,h,'窗扉')
 holes.append(rectangle(0,.885,3.718,2.597))
 rosewood(b,0,.162,.886,3.718,2.596,4,1,719)
 solid_xz(b,box(-span*.5,.731,span*.5,16.827)-unary_union(holes),0,.612,'浅麂墙')
 for sd in [-1,1]:
  for x in [2.177,4.339]:pier(b,x*sd,.862,.721,15.396,.33,'肩墙')
  b.block(sd*2.18,-.413,3.005,.224,.177,.686,'门线')
  b.block(sd*2.18,-.517,3.032,.183,.125,.627,'肉桂灯')
  for z in [3.219,3.41]:b.block(sd*2.18,-.58,z,.191,.024,.028,'门线')
  b.cyl(sd*4.97,-.17,.664,.074,15.841,'aluframe',8)
  for z in np.arange(1.13,15.98,2.241):b.cyl(sd*4.97,-.17,z,.086,.057,'灰绿',8)
 for z in [3.614,7.227,10.604,15.99]:b.block(0,-.092,z,8.841,.223,.091,'浅米压顶')
 bands(b,0,-.114,16.37,span,.828,True)
 b.block(0,-.632,-.15,9.194,1.415,1.034,'台阶火烧板')
 stair(b,0,-1.339,8.782,5,.884,.106,.314)
def rooftop(b,pg,xx,y,sd):
 b.extrude(pg,16.292,.226,'stonecold','tar')
 b.extrude(pg.boundary.buffer(.153,join_style=2),16.515,.361,'浅麂墙','披水')
 b.extrude(pg.boundary.buffer(.182,join_style=2),16.874,.051,'披水','铝压边')
 # Ten condenser cases on a single plinth with tubing and a fan grille.
 b.block(xx,y,16.508,4.92,10.075,.144,'石墨沥青')
 for i in range(5):
  for j in range(2):
   x0=xx+sd*(j*2.673-1.29);y0=y+1.711*(i-2)
   b.block(x0,y0,16.617,1.26,1.316,1.787,'aluframe',top='enamel')
   for k in [-1,1]:
    b.block(x0+k*.412,y0,16.67,.33,1.363,1.616,'palealum')
    b.cyl(x0+.273*k,y0,18.411,.251,.047,'iron',15)
    for l in [-1,0,1]:b.block(x0+.273*k+.12*l,y0,18.453,.026,.439,.021,'silver')
   for k in range(11):b.block(x0-sd*.639,y0,16.762+.143*k,.019,1.19,.069,'midgrey')
  b.tube((xx-.78,y0,16.823),(xx+.81,y0,16.823),.066,'silver',9)
 b.block(xx,y,16.641,.562,9.342,.298,'aluframe')
 for pl,q in zip(pg.exterior.coords,list(pg.exterior.coords)[1:]):
  if math.dist(pl,q)<2.:continue
  for j in range(ceil(math.dist(pl,q)/3.293)):
   u,v=mid(pl,q,j/ceil(math.dist(pl,q)/3.293))
   b.cyl(u,v,16.902,.033,.163,'silver',6)
  b.tube((*pl,17.04),(*q,17.04),.019,'silver',6)
def half(sd,group,key):
 east0=sd>0
 def put(b,label,note,sub=''):
  send(b,('东侧楼' if east0 else '西侧楼')+' · '+label,note,group+sub,0,key,faceref)
 r=Random(119214+sd*1134)
 x0=58.126 if east0 else 57.868
 x1=74.4176 if east0 else 73.812
 outN=86.27 if east0 else 91.525
 outS=85.712 if east0 else 89.537
 yS=-52.369 if east0 else -56.047
 yN=24.54 if east0 else 23.81
 front=28.12 if east0 else 27.881
 back=-55.209 if east0 else -58.115
 k1=-38.12;k2=8.217
 north=box(sd*x1,k2,sd*outN,front);south=box(sd*(x1-2.331),back,sd*outS,k1)
 pg=unary_union([box(sd*x0,yS,sd*x1,yN),north,south])
 print('SIDE HALL',key,'nominal area',round(pg.area*4,2),flush=True)
 b=Mesh()
 for dz,w,h,c in [(-1.32,.343,1.833,'须弥座'),(.488,.175,.285,'勒脚拉槽'),(.757,.244,.081,'披水')]:
  b.extrude(pg.buffer(w,join_style=2),dz,h,c)
 for t in [.849,4.511,8.277,12.046,15.992]:
  b.extrude(pg.buffer(-.329,join_style=2),t-.139,.177,'concrete','warmgrey')
 b.extrude(pg.buffer(-2.281,join_style=2),.796,15.511,'warmgrey')
 put(b,'工字形平面','根据侧翼转折和连廊位置设置四层楼板与石材墙根')
 b=Mesh()
 # Walls facing the main courtyard. The old connector takes up exactly one interval.
 yc=-15.627;wi=10.01;yo=-14.945;wo=15.66
 def segment(x,y,a,w,n,detail=1):
  if w>.3:classicalfield(b,x,y,a,w,n,4,r,16.823,'inner',detail)
 def loc(u,v,x,n):
  segment(x*sd,(u+v)*.5,-sd*pi*.5,v-u,n,2)
 loc(9.711,yN,x0,5)
 loc(yc+wi*.5,1.687,x0,4)
 loc(yS,yc-wi*.5,x0,11)
 put(b,'广场侧窗列','避开主楼连廊，向南接出四层窗列与壁柱')
 b=Mesh();square_hall(b,wi);place(b,0,x0*sd,yc,0,-sd*pi*.5)
 put(b,'内门及楼梯间','用内院实拍区分三个楼梯平台和通高顶窗','/内门')
 b=Mesh()
 for y0,y1,n0 in [(k1,yo-wo*.5,5),(yo+wo*.5,k2,5)]:
  segment(x1*sd,(y0+y1)/2,sd*pi*.5,y1-y0,n0,2)
 for deep,y0,y1 in [(outS,back,k1),(outN,k2,front)]:
  segment(deep*sd,(y0+y1)/2,sd*pi*.5,y1-y0,6)
 # Four end walls of the projecting volumes and the short returns.
 for xleft,xright,y,a,n0 in [(x0,x1-2.331,yS,0,4),(x1-2.331,outS,back,0,5),
 (x0,x1,yN,pi,5),(x1,outN,front,pi,5),(x1,outN,k2,0,4),(x1,outS,k1,pi,4)]:
  segment(sd*(xleft+xright)*.5,y,a,xright-xleft,n0)
 for xx,y0,y1 in [(x1-2.331,back,yS),(x1,yN,front)]:
  segment(sd*xx,(y0+y1)*.5,-sd*pi*.5,y1-y0,1)
 # Continuous low base courses wrap around the wing.
 for ln,q in zip(pg.exterior.coords,list(pg.exterior.coords)[1:]):
  x,y=mid(ln,q);a=atan2(q[1]-ln[1],q[0]-ln[0]);w=math.dist(ln,q)
  if w<.41:continue
  line=LineString([ln,q])
  gapin=box(sd*x0-1.02,yc-wi*.5,sd*x0+1.02,yc+wi*.5)
  gapout=box(sd*x1-1.02,yo-wo*.5,sd*x1+1.02,yo+wo*.5)
  for seg in lines(line-(gapin|gapout)):
   x,y=mid(*seg.coords);w=seg.length
   b.block(x,y,.797,w+.012,.986,.603,'勒脚拉槽',a)
   b.block(x,y,1.281,w+.021,1.067,.134,'披水',a)
 put(b,'山墙和外院','将窗列绕过山墙，补回北翼和南翼的背面')
 b=Mesh();arched_hall(b,wo);place(b,0,x1*sd,yo,0,sd*pi*.5)
 put(b,'拱窗和回纹窗间板','按修缮后的外院照片切出三扇高拱窗，分别嵌入石框、窗扇和回纹浮雕','/外门')
 b=Mesh()
 for dr in [-1,1]:
  px,py=move2(x1*sd,yo,sd*pi*.5,6.134*dr,-1.813)
  hedgeball.shrub(group+'/外门',mq.xyz(px,py,1.01),(1.807,1.883,1.611),'青',int(dr>0),0,r.uniform(-.674,1.48))
 # Return stonework and a walk exactly aligned with the outer doors.
 b.block(0,-3.673,-.128,16.037,7.422,.219,'jointgrey')
 for i in range(-13,13):
  for j in range(12):
   paver(b,(i+.5)*.611,-(j+.5)*.611,.115,.611,.611,('grainlight'if abs(i)>7 else 'grainwarm')+str(r.randrange(6)),.009,.003,.054,1)
 place(b,0,x1*sd,yo,0,sd*pi*.5)
 put(b,'外院入口','连通两侧高花池和石阶前的方砖地面')
 b=Mesh();rooftop(b,pg,(x0+4.919)*sd,yc,sd)
 put(b,'防水层和设备','依屋顶俯拍增加两排外机、管槽和压顶')
def sidehalls():
 material('铝压边','979a96',.358,.514)
 material('石墨沥青','4c4b4a',.919,0,0,.046,7.254,.0008)
 for sd,group,key,az in [(1,E,east,-143),(-1,W,west,-35)]:
  rec.chapter(('东'if sd>0 else '西')+'侧楼的内院和外院','TEACHING WINGS',mq.xyz(sd*61.121,-15.671,7.228),78.291,17,az,21,7,.163)
  half(sd,group,key)

