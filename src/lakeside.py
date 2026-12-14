"""Lake, timberwork, waterside terraces and Alumni Centre."""
from bridge import *
rng_l=Random(7805)
linkdeck=pavlink.buffer(1.15,cap_style='flat',join_style='mitre',mitre_limit=1.7)
pavcentre=(-118.94,118.64)
walkz=6.806;deckz=walkz+.015
POND=WATER+'/凌水湖 · 2024'
def thinplate(b,pg,z,height,m,edge=None):
 b.extrude(pg,z-height,height,edge or m,m,bottom=False)
def woodwalk(b,pg,x0,y0,ang,z=deckz,wood=('deck_1','deck_2','deck_3','deck_1'),pitch=.162):
 # Cut every board to the outline. A shadow recess underneath the individual planks carries the loads.
 base=affinity.rotate(translate(pg,-x0,-y0),-ang,(0,0),use_radians=True)
 k=len(b.v);l,t,r,u=base.bounds
 b.extrude(base,z-.181,.124,'timber','mahogany_dark')
 w=ceil((r-l)/pitch);pitch=(r-l)/w
 for j in range(w):
  p0=base.intersection(box(l+j*pitch+.0035,t-.1,l+(j+1)*pitch-.0035,u+.1))
  if p0.area<.001:continue
  thinplate(b,p0,z,.061,rng_l.choice(wood))
  count['board']+=1
 place(b,k,x0,y0,0,ang)
def strip_path(b,ln,left,right,z,depth,m,side=None,ds=.65):
 n=max(1,round(ln.length/ds));q=[section(ln,ln.length*j/n)for j in range(n+1)]
 def pt(j,d):
  x,y,a=q[j];return x-d*sin(a),y+d*cos(a)
 i=len(b.v)
 for j in range(n+1):
  u=pt(j,left);v=pt(j,right)
  h=z(ln.length*j/n)if callable(z)else z
  b.v.extend([(*u,h),(*v,h),(*v,h-depth),(*u,h-depth)])
  if j:
   k=i+4*j
   b.face((k-4,k-3,k+1,k),m)
   if depth>0:
    b.face((k-3,k-2,k+2,k+1),side or m)
    b.face((k-2,k-1,k+3,k+2),side or m)
    b.face((k-1,k-4,k,k+3),side or m)
 if depth>0:
  b.face((i+3,i+2,i+1,i),side or m)
  b.face((k,k+1,k+2,k+3),side or m)
def getbuoy(b,x,y,z,ang=0):
 i=len(b.v);n=32;k=8
 for j in range(n):
  a=j*2*pi/n
  for u in range(k):
   phi=2*pi*u/k
   b.v.append(((.298+.057*cos(phi))*cos(a),.057*sin(phi),(.298+.057*cos(phi))*sin(a)))
 for j in range(n):
  for u in range(k):
   a=i+j*k+u;t=i+((j+1)%n)*k+u
   b.face((a,a+(u+1)%k-u,t+(u+1)%k-u,t),'white' if j%8==1 else 'coral',True)
 b.block(0,.075,.29,.113,.191,.063,'silver')
 place(b,i,x,y,z,ang)
def parksmalllight(b,x,y,z,ht=3.65,metal='iron'):
 b.cyl(x,y,z-.13,.151,.313,'stone',8)
 b.cyl(x,y,z,.071,ht-.25,metal,9,.041)
 b.cyl(x,y,z+ht-.33,.082,.19,metal,9,.112)
 b.cyl(x,y,z+ht-.15,.113,.142,'lamp',10,.21)
 b.cyl(x,y,z+ht-.038,.253,.077,metal,12,.172)
def promenade():
 g=POND+'/环湖跑道与水上栈道'
 rec.chapter('凌水湖的红色步道','THE LAKESIDE LOOP',(-117,88,6.75),235,57,-80,56,10,.34)
 b=Mesh()
 def ztop(delta):return lambda t:walkz+delta+rise_track(t)
 strip_path(b,west_run,1.874,-1.874,ztop(0.),.314,'lakerubber','stone',.49)
 # Continuous footing bears into the sloped bank beneath each edge.
 strip_path(b,west_run,1.969,-1.969,ztop(-.061),1.826,'stonebrick','bridge_fascia',.395)
 for d in [-1,1]:
  strip_path(b,west_run,1.837*d+.067,1.837*d-.067,ztop(.011),.097,'ivorytile',ds=.62)
  strip_path(b,west_run,1.985*d+.086,1.985*d-.086,ztop(-.014),.225,'greystone',ds=.66)
 b.emit('沿湖 · 塑胶步道及两侧压边',g,origin=(-101.,109.,6.8),info={'全环中心线长度 m':lakerun.length,'参考':'https://jjc.dlut.edu.cn/info/1018/3286.htm','说明':'总长按校方资料控制，各段方位与曲率参考航拍估计。'})
 rec.take('按公开总长 497.5 米校准环湖慢跑道',7)
 b=Mesh()
 n=round(pier.length/4.34);L=pier.length/n
 for j in range(n+1):
  x,y,a=section(pier,j*L)
  for d in [-1,1]:
   xx,yy=move2(x,y,a,0,1.26*d)
   b.cyl(xx,yy,4.23,.19,2.107,'rawwall',12)
   b.cyl(xx,yy,6.315,.232,.147,'iron',10)
  b.block(x,y,6.35,.356,3.5,.21,'iron',a)
 for d in [-1,1]:
  strip_path(b,pier,d*1.689+.108,d*1.689-.108,6.641,.211,'mahogany_dark')
 b.emit('栈道 · 支承桩与工字梁',g,origin=(-119,79,5.94));rec.take('沿曲线等距打桩，落下主梁和横担',7)
 b=Mesh()
 strip_path(b,pier,1.852,-1.852,walkz-.047,.191,'timber','mahogany_dark')
 strip_path(b,pier,1.816,-1.816,walkz,.064,'lakepath','wood')
 for side in [-1,1]:
  strip_path(b,pier,1.763*side+.074,1.763*side-.074,walkz+.006,.115,'deck_2','mahogany_dark')
  strip_path(b,pier,1.852*side+.034,1.852*side-.034,walkz+.023,.32,'deck_1')
 for j in range(1,n):
  x,y,a=section(pier,j*L)
  b.block(x,y,walkz-.006,.018,3.48,.012,'mahogany',a)
 b.emit('栈道 · 变向铺面和伸缩缝',g,origin=(-119,79,6.7))
 rec.take('拼合水面上的弯道，分段处理伸缩缝',7)
 gap=pier.project(Point(pavlink.coords[0]))
 for side in [-1,1]:
  b=Mesh()
  intervals=[(0,gap-1.47),(gap+1.47,pier.length)] if side<0 else [(0,pier.length)]
  for xa,xb in intervals:
   n0=ceil((xb-xa)/1.43)
   for j in range(n0):
    u=xa+(xb-xa)*j/n0;v=xa+(xb-xa)*(j+1)/n0
    p=offset(pier,u,1.775*side);r=offset(pier,v,1.775*side)
    ang=atan2(r[1]-p[1],r[0]-p[0])
    b.block(*p,walkz,.057,.056,1.106,'coffeered',ang)
    b.block(*p,walkz,.104,.088,.051,'iron',ang)
    for h,t,w,clr in [(1.123,.061,.083,'coffeered'),(.936,.032,.037,'mahogany_dark'),(.114,.043,.038,'coffeered')]:
     b.beam((*p,walkz+h),(*r,walkz+h),w,clr,t)
    for k in range(1,12):
     x,y=mid(p,r,k/12)
     b.block(x,y,walkz+.105,.019,.021,.845,'bronzed',ang)
   b.block(*r,walkz,.065,.069,1.137,'coffeered',ang)
  for dd in [12.4,75.2,134.1]:
   x,y=offset(pier,dd,1.657*side);a=section(pier,dd)[2]
   getbuoy(b,x,y,walkz+.713,a if side==1 else pi+a)
  b.emit('栈道 · '+('东侧临湖栏杆'if side<0 else'西侧临河栏杆'),g,origin=(-140,85,6.8))
  rec.take('在亭前留出通道，细分临湖栏杆' if side<0 else '装配沿河护栏、扶手和救生圈',7)
 b=Mesh()
 for j in range(25):
  t=3.4+j*(west_run.length-5)/25
  if 4<t<111 or t>west_run.length-31:continue
  x,y,a=section(west_run,t);xs,ys=offset(west_run,t,2.4)
  if roadpg.distance(Point(xs,ys))<.42:continue
  z=elev(xs,ys)
  if not j%3:
   b.block(xs,ys,z-.251,2.34,.91,.457,'pavers',a);bench(b,xs,ys,z+.206,a,1.91,'deck_2')
  else:parksmalllight(b,xs,ys,z-.109,3.95)
 for ln in (west_bank,up_bank):
  for t in np.arange(8.1,ln.length,16.34):
   xx,yy=offset(ln,t,1.25)
   if stage.buffer(2.44).contains(Point(xx,yy)):continue
   parksmalllight(b,xx,yy,elev(xx,yy)-.126,3.51,'silver')
 b.emit('沿湖 · 路灯与木椅',g,origin=(-136,78,6.998))
 rec.take('沿两岸步道布置长椅和庭灯',7)
 from runmark import stripes
 stripes()

def hiproof(b,x,y,z,r,h,shape=4,angle=pi*.25,clr='pavalum',cap='pavmetal',shrink=.049):
 pts=[(x+r*cos(angle+2*pi*k/shape),y+r*sin(angle+2*pi*k/shape),z) for k in range(shape)]
 inner=[(x+shrink*(px-x),y+shrink*(py-y),z+h)for px,py,_ in pts]
 b.poly(inner,cap)
 for j in range(shape):
  p=pts[j];q=pts[(j+1)%shape];u=inner[j];v=inner[(j+1)%shape]
  b.poly([p,q,v,u],clr)
  b.poly([(x0,y0,h0-.062)for x0,y0,h0 in (u,v,q,p)],'bluegrey')
  b.beam(p,q,.113,cap,.177)
  b.beam(p,u,.082,cap,.098)
  for f in [1/4,2/4,3/4]:b.beam(mid(p,q,f),mid(u,v,f),.034,cap,.039)
  b.beam(mid(p,u,.49),mid(q,v,.49),.028,'silver',.028)
 return pts
def pavilion():
 import architecture
 architecture.identified.add('1531591149')
 g=POND+'/湖心亭'
 rec.chapter('水上的双檐亭','THE LAKE PAVILION',(*pavcentre,8.08),36.4,27,-85,76,10,.42)
 c=Point(pavcentre)
 b=Mesh();plinth=box(-3.7,-3.7,3.7,3.7)
 plinth=plinth.intersection(affinity.rotate(box(-4.51,-4.51,4.51,4.51),45))
 plinth=translate(plinth,*pavcentre)
 full=plinth.union(linkdeck)
 for x in (-2.79,0,2.79):
  for y in (-2.79,0,2.79):
   xx,yy=c.x+x,c.y+y
   b.block(xx,yy,4.26,.443,.443,2.249,'rawwall')
   b.block(xx,yy,6.388,.56,.56,.211,'iron')
 for j in range(8):
  t=pavlink.length*j/7
  for d in (-1,1):
   xx,yy=offset(pavlink,t,.88*d);b.cyl(xx,yy,4.22,.141,2.38,'stone',10)
 b.extrude(full,6.456,.215,'iron','timber')
 b.emit('湖心亭 · 立柱基础和折桥',g,origin=(*pavcentre,5.8))
 rec.take('根据岸边照片定位湖心亭和折线木桥',7)
 b=Mesh();woodwalk(b,linkdeck-plinth,c.x,c.y,0)
 woodwalk(b,plinth,c.x,c.y,pi/2)
 b.emit('湖心亭 · 逐板裁切的木平台',g,origin=(*pavcentre,6.73),info={'板材数量':count['board'],'假设板宽 m':.162,'施工参考':'https://alumni.dlut.edu.cn/info/1004/8714.htm'})
 rec.take('按折角裁切单块木板，板下保留支承层',8)
 b=Mesh()
 sidepath=full.exterior
 for p,q in zip(sidepath.coords,sidepath.coords[1:]):
  if pier.distance(Point(mid(p,q)))<1.5 or math.dist(p,q)<.065:continue
  bridge_guard(b,(*p,deckz),(*q,deckz),'mahogany_dark','pavmetal',1.066,1.2,2)
 b.emit('湖心亭 · 木扶手与密格栏杆',g,origin=(*pavcentre,deckz))
 rec.take('安装木栈桥两侧细栏和方形转角扶手',7)
 q=Frame(*pavcentre,deckz)
 b=Mesh()
 for i in (1,-1):
  for j in (1,-1):
   for y in (1.61,2.08):
    x=2.03*i
    b.block(x,y*j,0,.151,.147,3.43,'pavmetal')
    b.block(x,y*j,0,.237,.237,.136,'graphite')
    b.block(x,y*j,2.942,.219,.247,.31,'pavmetal')
   b.beam((2.03*i,2.05*j,2.41),(2.03*i,.94*j,3.26),.088,'pavmetal')
   b.beam((2.03*i,2.05*j,2.41),(.92*i,2.05*j,3.26),.088,'pavmetal')
 for f in [-1,1]:
  b.block(2*f,0,3.072,.193,5.13,.169,'pavmetal')
  b.block(0,2.06*f,3.074,5.26,.193,.165,'pavmetal')
 for x,y,a in [(1.76,0,-pi/2),(0,1.76,0),(0,-1.76,pi)]:bench(b,x,y,0,a,2.88,'deck_1',False)
 q.put(b,'湖心亭 · 钢柱和檐下长凳',g);rec.take('组装双柱、角撑和檐下木凳',6)
 b=Mesh()
 material('亭顶 · 青灰','536b79',.439,.31,0,.118,6.252,.0014)
 lower=hiproof(b,0,0,3.24,3.33,.895,8,pi*.125,'亭顶 · 青灰','pavmetal',.49)
 for a0,c0 in zip(lower,lower[1:]+lower[:1]):
  a1=mid((0.,0.,3.24),a0,.49);c1=mid((0.,0.,3.24),c0,.49)
  for j in range(10):
   f=(j+.614)/10
   b.beam(mid(a0,(*a1[:2],4.154),f),mid(c0,(*c1[:2],4.154),f),.017,'pavmetal',.021)
 for i in range(8):
  a=(i*.25+.125)*pi
  b.block(1.235*cos(a),1.235*sin(a),4.001,.109,.107,.851,'pavmetal',a)
  b.beam((2.93*cos(a),2.93*sin(a),3.184),(1.28*cos(a),1.28*sin(a),4.029),.085,'pavmetal')
 b.cyl(0,0,4.097,1.26,.077,'slate',8,None,False)
 q.put(b,'湖心亭 · 八角下檐和通风层',g);rec.take('沿八个方向分瓣，抬起通风夹层',6)
 b=Mesh()
 # Brushed zinc with shallow running seams and a dark fascia visible under each eave.
 material('亭顶 · 银灰','81919b',.424,.36,0,.103,4.012,.0017)
 ends=hiproof(b,0,0,4.638,2.993,.965,4,.107,'亭顶 · 银灰','pavmetal',.036)
 for a0,c0 in zip(ends,ends[1:]+ends[:1]):
  for k in (1,2,3,5,6,7,8,9,10,11,12,13,14):
   f=k/15.
   u=mid(a0,(0,0,5.642),f);v=mid(c0,(0,0,5.642),f)
   b.beam(u,v,.0121,'pavmetal',.015)
   b.beam((*u[:2],u[2]+.009),(*v[:2],v[2]+.009),.009,'silver',.01)
  b.beam(mid(a0,(0.,0.,4.638),.47),mid(c0,(0.,0.,4.638),.47),.084,'pavmetal',.167)
  b.beam((*a0[:2],4.571),(*c0[:2],4.571),.062,'pavmetal',.087)
 b.cyl(0,0,5.59,.096,.112,'pavmetal',10,.048)
 q.put(b,'湖心亭 · 四坡上檐及金属压条',g);rec.take('按实景拼装上层四坡屋顶和压条',6)
 b=Mesh()
 # The little red cabinet at the end of the guard rail is visible from the east.
 for x0 in (-.244,.244):b.block(x0,0,.161,.036,.034,.886,'pavmetal')
 b.block(0,0,.361,.632,.234,.508,'coral')
 b.block(0,.0,.823,.666,.246,.062,'white')
 b.block(0,-.122,.39,.578,.023,.42,'red')
 for x0 in (-.233,.233):b.cyl(x0,-.139,.516,.009,.189,'silver',6)
 place(b,0,2.151,-3.714,0,0.)
 getbuoy(b,2.103,-3.482,.736,pi)
 q.put(b,'湖心亭 · 栏外红箱与浮圈',g,info={'可见轮廓':'https://news.dlut.edu.cn/info/1022/116764.htm'})
 rec.take('补入近水一侧栏杆上的红箱和浮圈，再核对上檐的比例',7,True,True)

def lakeside():
 promenade();pavilion()
 from alumni import alumni
 alumni()
 from shores import waterfront
 waterfront()
 from watergarden import waterplants
 waterplants()
 from lake_motion import aerator
 aerator()
 from waterbirds import flock
 flock()

