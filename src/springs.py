"""Lingshui campus music fountain and avenue between the two athletic fields.
The lobes, pedestal and arcs follow the alumni plan and maintenance photographs.
Positions, hidden structure and masonry pitch are photo-based approximations."""
from bcgarden import *
from shapely import segmentize
import shapely
from math import tau
url='https://alumni.dlut.edu.cn/info/1005/8594.htm'
service='https://zcglc.dlut.edu.cn/info/1060/1201.htm'
square='https://dbji.dlut.edu.cn/info/1115/10409.htm'
pavers='https://lihang.dlut.edu.cn/info/1094/17541.htm'
prefix=AXIS+'/音乐喷泉与草坪'
cx=90.484;cy=11.482;z0=2.969+.101-Q.z
px=Point(cx,cy)
circle6=unary_union([Point(cx+6.241*cos(i*tau/6.),cy+6.241*sin(i*tau/6.)).buffer(4.637,quad_segs=20)for i in range(6)]+[px.buffer(6.728,quad_segs=20)])
pool=circle6.buffer(.548,quad_segs=12).buffer(-.548,quad_segs=12)
D=box(63.671,-10.839,114.53,68.193)
pts=[(65.651,t)for t in [2.993,9.817,18.614,31.447,38.478,49.172,57.82,65.21]]
def grade(x):return float(np.interp(x,[54.,58.81,74.83,105.34,119.,124.],[3.396,3.375,2.969,2.969,2.054,1.922]))-Q.z+.101
def send0(b,n,act,tag,src=service,d=6):
 o=Q.put(b,'喷泉 · '+n,prefix+'/'+tag,info={'参考':src,'定位依据':url,'复原说明':'据校方示意图、广场活动照片与养护报道估算。喷嘴停喷。'})
 rec.take(act,d);return o
def basecourse(b,geom,h,thick,material0):
 # Split the bedding by grade, so that no diagonal of a slab can span a crest.
 for x1,x2 in [(53.,58.81),(58.81,74.83),(74.83,105.34),(105.34,119.),(119.,123.)]:
  p=geom.intersection(box(x1,-35.,x2,85.))
  if not p.is_empty:b.extrude(segmentize(p,1.05),h-thick,thick,material0,bottom=False)
def align(b):
 for k,(x,y,z)in enumerate(b.v):b.v[k]=(x,y,z+grade(x)-z0)
def borderwoods():
 surface_finish()
 rec.chapter('音乐喷泉 · 林缘','THE SPRUCE EDGE',Q.xyz(cx,cy,4.112),99.7,33,-53,43,7,.18)
 prior=len(placed);r=Random(592784)
 def add(x,y,sp,H,W,v,group='音乐喷泉旁'):
  p=Point(Q.xy(x,y))
  if site_data.roadpg.distance(p)<1.41 or site_data.walkpg.distance(p)<.248 or D.distance(Point(x,y))<.918:return
  if any(dist((x,y),other)<2.88 for other in placed):return
  return plant(x,y,sp,H,W,1 if sp in ("broad","plane") and y>2. and x>0 else 0,r,None,v%3,group,square)
 for j in range(22):
  y=-73.588+j*6.728
  if -26.82<y<-15.423 or -1.182<y<23.772 or 39.148<y<46.123:continue
  add(61.22+r.uniform(-.57,.64),y,'plane',r.uniform(11.413,15.16),r.uniform(8.621,11.448),j%4)
 for j in range(23):
  y=-73.789+6.455*j
  if -37.33<y<-25.784 or 13.<y<23.:continue
  add(115.557+r.uniform(-.068,.264),y,'plane',r.uniform(11.982,17.112),r.uniform(8.217,11.157),j%4)
 rec.take('错开球场西侧的树列与广场绿带，在两头给步行通道留开口',7)
 for j in range(14):
  x=61.176+4.128*j;y=71.597+r.uniform(-.669,.481)
  if 84.732<x<97.521:continue
  add(x,y,'broad',r.uniform(8.867,12.316),r.uniform(6.436,9.123),j%4)
 for i in range(2):
  for j in range(9):
   x=65.246+j*6.043+r.uniform(-.536,.717)
   sp='cedar' if i==0 else 'fir';H=r.uniform(7.917,11.317) if not i else r.uniform(13.269,17.413)
   add(x,-14.871-i*5.193+r.uniform(-.728,.837),sp,H,H*r.uniform(.798,.943) if not i else H*r.uniform(.246,.29),j%3)
 rec.take('依升旗活动照片，广场南侧前排布置雪松，后排为高水杉',7)
 # The lawn itself stays clear, while the tree line follows the boundary.
 for i in range(2):
  for j in range(8):
   x=66.111+j*6.213+r.uniform(-1.133,.679);y=-65.483-5.276*i+r.uniform(-1.582,1.637)
   add(x,y,'fir',r.uniform(12.347,18.365),r.uniform(4.164,6.124),j%3)
 for i in range(2):
  for j in range(7):
   add(108.771-5.731*i+r.uniform(-.912,.645),-22.947-6.435*j+r.uniform(-1.093,.871),'plane'if i else'fir',r.uniform(11.615,17.883),r.uniform(6.146,9.871) if i else r.uniform(4.246,6.638),j%3)
 for i in range(3):
  for j in range(9):
   x=-84.767+4.318*j-.589*i+r.uniform(-.694,.584);y=6.362-7.311*i+r.uniform(-1.592,1.664)
   if x>-55.925:continue
   add(x,y,'plane'if j%3 else 'broad',r.uniform(9.881,16.172),r.uniform(7.614,10.911),j%4,'凌水路西侧')
 print('FOUNTAIN BUFFER',len(placed)-prior,flush=True)
 rec.take('沿南草坪外围加密水杉，并在凌水路斜对面接续悬铃木',6,True,True)
def square0():
 surface_finish()
 rec.chapter('音乐喷泉 · 铺地','THE FOUNTAIN SQUARE',Q.xyz(cx,35.,2.),98.3,59,-35,-41,8,.203)
 b=Mesh();ext=box(58.509,-7.413,66.221,.743)|box(58.773,21.161,66.822,28.554)|box(58.324,42.139,66.824,46.55)|box(85.047,63.132,96.112,74.196)|box(111.345,13.732,119.115,21.013)
 exclude(Q,box(57.915,-74.613,118.702,74.118))
 treeholes=unary_union([box(x-1.678,y-2.796,x+1.678,y+2.796) for x,y in pts])
 disk=px.buffer(14.889,quad_segs=54)
 arc=px.buffer(17.727,quad_segs=49)-disk
 fan=arc.intersection(box(52.22,cy,126.,cy+22.21))
 p0=(D|ext)-treeholes-disk-fan
 def pattern(i,j,x,y):
  if i%6==0 or j%6==0:return ['青灰石','阶石3','青灰石']
  return ['米灰砖',tile+'3',tile+'6',tile+'9']
 st=count['paver']+count['paver_cut']
 basecourse(b,p0,z0-.016,.274,'jointpale')
 tessellate(b,p0,z0,.604,.604,pattern,(cx+.301,cy+.302),detail=1,pitch=.009,seed=783,base=False)
 align(b)
 send0(b,'格纹石坪','依广场照片，每五排浅色大理石嵌一行深色带，沿树池切砖','广场',pavers)
 b=Mesh()
 # Individual sectors compress in width toward the centre.
 inner=pool.buffer(.516,join_style=1)
 for i in range(23):
  radius=5.301+i*.4179
  next0=min(14.889,5.301+(i+1)*.4179-.007)
  if radius>next0:break
  n=max(48,int(round(tau*(radius+.21)/.594/6))*6)
  for k in range(n):
   a0=tau*k/n+.004/radius;a1=tau*(k+1)/n-.004/radius
   g=Polygon([(cx+r*cos(a),cy+r*sin(a))for a,r in [(a0,radius),(a0,next0),(a1,next0),(a1,radius)]])
   if radius<11.54:g=g-inner
   if g.area>.001:b.extrude(g,z0-.072,.072,'青灰石'if i in [16,22]else'米灰砖'if i%2 else tile+'9')
 basecourse(b,disk-inner,z0-.083,.944,stone)
 for j in range(6):
  r=14.893+j*.4694;dz0=.116*(j+1)
  for k in range(65):
   a0=k*pi/65+.000261;a1=(k+1)*pi/65-.000261
   if abs((a0+a1)/2-pi/2)<.128:continue
   g=Polygon([(cx+d*cos(a),cy+d*sin(a))for a,d in [(a0,r),(a0,r+.468),(a1,r+.468),(a1,r)]])
   b.extrude(g,z0-.348,.348+dz0,'阶石2'if j%2 else'阶石3')
  r1=r+.468
  g=Polygon([(cx+d*cos(a),cy+d*sin(a))for d,ar in [(r,np.linspace(pi/2+.156,pi/2-.156,22)),(r1,np.linspace(pi/2-.156,pi/2+.156,22))]for a in ar])
  b.extrude(g,z0-.267,.267,'青灰石')
 # Back of the low terraced steps.
 basecourse(b,fan,z0-.015,.198,stone)
 align(b)
 send0(b,'弧阶和浅色放射带','对照返校日平面图，在池北侧布置弧形坐阶和居中通路','广场',url)
 print('FOUNTAIN TILES',count['paver']+count['paver_cut']-st,flush=True)
 b=Mesh();r=Random(19734)
 for j,(x,y)in enumerate(pts):
  kerb(b,box(x-1.678,y-2.796,x+1.678,y+2.796),z0+.159,.327,.141,'curb','stone',.859,1)
  b.block(x,y,z0-.207,3.074,5.339,.301,'midsoil')
  plant(x,y,'plane'if j%3 and j<5 else 'ginkgo',r.uniform(9.616,13.327),r.uniform(6.163,9.814),1,r,grade(x)+.094,j%3,'广场树池',square)
  for a in [-1.,1.]:
   xx=x+1.01*a
   hedgerow.run(Q,fol+'/广场树池',xx,y,grade(xx)+.094,4.958,.667,.496,'常青',0,pi*.5,254+j*21+int(a))
 align(b)
 send0(b,'行道树池','沿伯川东路设置石围边和矮篱，在浅色铺装旁留出步行入口','广场',square)

def fountain():
 rec.chapter('六瓣喷泉','SIX LOBES',Q.xyz(cx,cy,z0+.614),28.213,38,-39,100,7,.161)
 surface_finish()
 b=Mesh()
 b.extrude(pool.buffer(.516),z0-1.19,.671,'书池池壁')
 b.extrude(pool.buffer(.426)-pool,z0-.524,.707,'书池池壁','米灰砖')
 # Jointed rounded cap. Derive sectors by arc length of the actual lobe.
 e=pool.buffer(.487)
 ring=e-pool.buffer(-.053)
 b.extrude(ring,z0+.146,.063,'青灰石')
 rr=Random(45114)
 for i in range(96):
  a0=i*tau/96+.00051;a1=(i+1)*tau/96-.00051
  g=ring.intersection(Polygon([(cx,cy),(cx+12.3*cos(a0),cy+12.3*sin(a0)),(cx+12.3*cos(a1),cy+12.3*sin(a1))]))
  b.extrude(g,z0+.204,.078,rr.choice(['米灰砖',tile+'6','米灰砖',tile+'3']))
 b.extrude(pool.buffer(-.244)-pool.buffer(-.612),z0-.52,.403,stone)
 send0(b,'六瓣浅池 · 压顶','依图重建六瓣水池，按放射线分成九十六段弧形压顶','池体')
 b=Mesh()
 # Steel angles stand over the sump. The central island follows a smaller
 # six-fold outline with spaces between its stone pedestal legs.
 pillar=unary_union([Point(cx+1.857*cos(a),cy+1.857*sin(a)).buffer(1.429,quad_segs=10)for a in np.arange(6)*tau/6]+[px.buffer(2.16)]).buffer(.342).buffer(-.342)
 b.cyl(cx,cy,z0-.519,.718,1.049,stone,31)
 for j in range(6):
  a=j*tau/6
  x=cx+2.145*cos(a);y=cy+2.145*sin(a)
  b.cyl(x,y,z0-.52,.318,.184,'青灰石',20)
  b.cyl(x,y,z0-.336,.246,.858,'米灰砖',24)
  b.cyl(x,y,z0+.411,.248,.142,stone,20,.419)
 b.extrude(pillar,z0+.52,.191,'米灰砖')
 b.extrude(pillar.buffer(.117),z0+.691,.106,'米灰砖')
 b.extrude(pillar.buffer(.093)-pillar.buffer(-.238),z0+.794,.088,'米灰砖')
 for i in range(-15,16):
  y=cy+i*.6413
  for l in lines(pool.intersection(LineString([(cx-12,y),(cx+12,y)]))):
   x1,x2=l.bounds[0],l.bounds[2]
   b.block((x1+x2)/2,y,z0-.222,x2-x1,.037,.099,'iron')
   b.block((x1+x2)/2,y+.016,z0-.134,x2-x1,.064,.012,'iron')
  x=cx+i*.6413
  for l in lines(pool.intersection(LineString([(x,cy-12),(x,cy+12)]))):
   y1,y2=l.bounds[1],l.bounds[3]
   b.block(x,(y1+y2)/2,z0-.173,.034,y2-y1,.059,'iron')
   b.block(x+.019,(y1+y2)/2,z0-.124,.071,y2-y1,.014,'iron')
 send0(b,'中心台与角钢支承','在石台下分设六支圆柱，按照喷泉清理照片补交叉角钢','池体')
 b=Mesh()
 for j in range(6):
  a=tau*j/6.
  for k in range(10):
   t=a+(k-4.5)*.2411
   x=cx+6.241*cos(a)+3.956*cos(t);y=cy+6.241*sin(a)+3.956*sin(t)
   b.cyl(x,y,z0-.167,.081,.119,'bronze',10)
   b.cyl(x,y,z0-.049,.043,.167,'copper',10,.023)
   b.cyl(x,y,z0+.117,.022,.004,'iron',10)
   b.cyl(x+.277*cos(t),y+.277*sin(t),z0-.131,.127,.125,'frame',17)
   b.cyl(x+.277*cos(t),y+.277*sin(t),z0-.009,.112,.005,'glass',17)
   if k%3==0:
    b.cyl(x-.231*cos(t),y-.231*sin(t),z0-.521,.049,.309,'frame',10)
  p0=(cx+1.97*cos(a),cy+1.97*sin(a))
  b.cyl(*p0,z0+.792,.085,.122,'bronze',14,.041)
 b.cyl(cx,cy,z0+.789,.294,.073,'iron',32)
 for k in range(9):
  a=k*tau/9
  b.cyl(cx+.171*cos(a),cy+.171*sin(a),z0+.861,.044,.078,'bronze',12,.033)
 # A reflective surface sits between the edge stone and the central platform.
 m=material('音乐喷泉 · 静水','356168',.106,.184,.0,.316,4.771,.0056,True)
 mat0=m.node_tree.nodes.get('Principled BSDF');mat0.inputs['IOR'].default_value=1.333
 b.extrude(pool.buffer(.006),z0-.011,.061,'音乐喷泉 · 静水')
 b.extrude(pillar.buffer(-.231),z0+.786,.051,'音乐喷泉 · 静水')
 send0(b,'六列喷嘴与水下射灯','沿池内缘布置六十个环列喷头，铜嘴略高于静水面','池体')
def details():
 surface_finish()
 rec.chapter('广场 · 旗台与休息区','THE FLAG COURT',Q.xyz(89.377,58.683,4.682),45.311,22,-67,66,7,.218)
 b=Mesh();y=61.356
 for k in [-1,0,1]:
  x=cx+3.943*k
  b.block(x,y,z0-.046,1.949,1.861,.248,'雕台 · 红麻石')
  b.cyl(x,y,z0+.199,.139,.081,'silver',23)
  b.cyl(x,y,z0+.267,.116,17.714,'silver',23,.058)
  b.cyl(x,y,z0+17.947,.092,.091,'inox',20)
  b.sphere(x,y,z0+18.126,.116,.116,.118,'silver',17,10)
  for d in [-1,1]:b.tube((x-.034,y-.121+d*.015,z0+.73),(x-.023,y-.076+d*.015,z0+17.947),.0044,'chalk',6)
  b.block(x,y-.117,z0+.716,.079,.069,.196,'iron')
 send0(b,'三座旗台','在红色花岗岩石座上安装三根收梢钢杆与升降索','北广场',square)
 from flags import fabric,animatemesh
 for name,c in [('flagStar','ffdc47'),('flagRed','ca091a')]:
  if name not in mats:
   mat=material(name,c,.796,.008,0,.094,65,.00023)
   mat.node_tree.nodes.get('Principled BSDF').inputs['Sheen Weight'].default_value=.086
 # Reuse the computed cloth field after a small phase offset in the wind.
 cloth,states=fabric()
 ob=Frame(*Q.xyz(cx,y,z0+17.891),Q.a-.087).put(cloth,'音乐喷泉广场 · 五星红旗',prefix+'/北广场',info={'现场照片':square,'旗面':'3.6 × 2.4 m'})
 animatemesh(ob,[(i+1,p)for i,p in enumerate(states[16:])],repeat=False)
 rec.take('复用重力和风压下烘焙的布料轨迹，调整两处迎风时间',7)
 b=Mesh()
 for j in range(6):
  x=68.751;y=[3.117,9.817,18.614,31.447,49.172,57.82][j];z=grade(x)
  for d in [-1,1]:
   b.block(x,y+d*.786,z-.023,.594,.059,.077,'iron')
   for side in [-1,1]:b.block(x+.235*side,y+d*.786,z+.049,.061,.059,.361,'iron')
   b.block(x,y+d*.786,z+.392,.596,.076,.047,'iron')
   b.beam((x-.25,y+d*.786,z+.401),(x-.341,y+d*.786,z+.932),.061,'iron')
  for k in range(6):b.block(x-.237+k*.094,y,z+.431,.079,1.926,.033,'timber')
  for k in range(4):b.block(x-.272-.018*k,y,z+.54+k*.102,.037,1.926,.081,'teak')
 for i,(x,y)in enumerate([(69.715,-8.97),(109.613,-8.97),(69.441,23.117),(109.391,24.113),(69.371,43.149),(109.32,43.149),(69.126,64.211),(109.43,64.211)]):
  # Reuse four satellite globes and add the two transverse curved arms.
  h=4.397;z=grade(x)-.022
  globes(b,x,y,z,h,2,1.29,pi*.5,1.174)
  for d in [-1,1]:
   p=[(x,y,z+h-.356),(x+.138*d,y,z+h-.179),(x+.24*d,y,z+h-.07),(x+.71*d,y,z+h-.022)]
   strand(b,p,[.034,.028,.027,.023],post,10)
   u,v,w=p[-1];b.cyl(u,v,w-.011,.097,.074,post,12,.144)
   b.cyl(u,v,w+.038,.146,.024,wash,16)
   b.sphere(u,v,w+.164,.197,.197,.187,whitebulb,26,14)
   b.cyl(u,v,w+.141,.213,.026,post,26)
   b.cyl(u,v,w+.137,.203,.035,wash,26)
   b.cyl(u,v,w+.331,.057,.021,post,12)
   b.sphere(u,v,w+.367,.021,.023,.036,wash,10,7)
 send0(b,'木长椅与四球庭灯','把六张木条靠椅朝向广场，根据照片补上两对相向的球灯','北广场','https://futureschool.dlut.edu.cn/info/1002/7712.htm')
 rec.take('检查柱脚、铺地、六瓣压顶和林带的相对位置',7,True,True)
def springs():
 borderwoods();square0();fountain();details()

