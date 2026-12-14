"""Lakeshore pedestrian courts, east side of Xiuqi Road. Photographed features
are placed by the landmarks and estimated distances along the surveyed axis."""
from eastwing import *
from paving import *
from botany import strand,Variants
import reading as rb,avenue,urban,arbor,groundscatter as gs,meadow,soil
from topiary import Clipset
from hardscape import constrain,handwalk,park_lamp
from shapely.ops import substring
from valley import section,offset,at,curve,organic
import functools
R=roads['1123482445'][0]
tag=rb.tag
alley=tag+'/玉兰树阵'
smallpark=tag+'/船舶西园'
platform=tag+'/栈道与窗前'
url=rb.url
eye=Frame(0.,0.,0.)
def atroad(s,d):return offset(R,s,-d)
def edgepoly(t0,t1,d0,d1,ds=1.2):
 n=max(1,round((t1-t0)/ds))
 return Polygon([atroad(t,d0) for t in np.linspace(t0,t1,n+1)]+[atroad(t,d1)for t in np.linspace(t1,t0,n+1)]).buffer(.0)
def hcolors():
 rb.finishes();avenue.materialset();swatches();urban.walls()
 if '树阵 · 步道0'in mats:return
 for j,c in enumerate('aa8976 b5957c b58e73 b49379 a18571 ba9b8a b99478 b4907d ab8c78 a68775 a4826b ae9585 bd9581 a78b79'.split()):
  material('树阵 · 步道'+str(j),c,.792,.015,0,.273,31.65,.0026)
 for j,c in enumerate('b9b7a3 b2a790 ac9d85 c2b29b c6baa3 b29c8e'.split()):
  material('树阵 · 砌石'+str(j),c,.717,.046,.0,.347,16.82,.0123)
 for k,c in {'树阵 · 黄缝':'776759','树阵 · 土':'594438','树阵 · 草茎':'71933c','树阵 · 路缘':'d8d2bf','树阵 · 收边':'cfc6b5','树阵 · 排水':'414941','树阵 · 卡位':'a4755d','树阵 · 暖面':'ce9d79','树阵 · 基础':'9a9583','树阵 · 竖缝':'504338'}.items():
  material(k,c,.674,.033,.0,.214,9.977,.0047)
def tin(z0,z1):
 c=np.column_stack([z0,z1])
 unique,inv=np.unique(np.round(c,5),axis=0,return_inverse=True)
 val=np.array([soil.floor(x,y) for x,y in unique])
 return val[inv]
def adapt(b,st=0):
 if len(b.v)==st:return
 a=np.asarray(b.v[st:]);a[:,2]+=tin(a[:,0],a[:,1]);b.v[st:]=a.tolist()
def grout(b,g,dh,mat='树阵 · 黄缝',depth=.13,space=.717):
 # Top-only TIN, with vertices on the ground sampled across the whole interior.
 import triangle
 for p in parts(g):
  if p.area<.004:continue
  p=orient(segmentize(p,space*.99),1.)
  rings=[np.array(l.coords[:-1]) for l in (p.exterior,*p.interiors)]
  vv=np.vstack(rings)
  seg=[];start=0
  for ring in rings:
   n=len(ring)
   seg.extend([[start+j,start+((j+1)%n)] for j in range(n)])
   start+=n
  x,y,r,t=p.bounds
  u,v=np.meshgrid(np.arange(x+.13,r,space),np.arange(y+.1,t,space))
  mask=shapely.contains_xy(p.buffer(-.11),u,v)
  tri0=triangle.triangulate(dict(vertices=np.vstack([vv,np.column_stack([u[mask],v[mask]])]),segments=np.array(seg)), 'pQ')
  pts=np.asarray(tri0['vertices'])
  fc=np.asarray(tri0['triangles']);cc=pts[fc].mean(axis=1)
  fc=fc[shapely.contains_xy(p,cc[:,0],cc[:,1])]
  idx=len(b.v);b.v.extend([(x,y,dh+soil.floor(x,y))for x,y in pts])
  for f in fc:b.face((idx+int(j) for j in f),mat)
  st=len(b.v)
  for ln in (p.exterior,*p.interiors):
   for u,v in zip(ln.coords,list(ln.coords)[1:]):
    b.poly([(*u,dh-depth),(*v,dh-depth),(*v,dh),(*u,dh)],mat)
  adapt(b,st)
def facebrick(b,path,near,d0,angle=-.304,span=9):
 r=Random(15119);S=.108
 # Basket weave in pairs; cut the boundary against a curve, then drape on the
 # same terrain triangles. Rendered boards have a 4 mm open joint.
 grid=affinity.rotate(affinity.translate(path,-near[0],-near[1]),-angle,(0,0),use_radians=True)
 c1=grid.buffer(-S*1.432);c2=grid.buffer(S*1.434)
 x,y,u,v=grid.bounds
 X,Y=np.meshgrid(np.arange(floor(x/(2*S))-1,ceil(u/(2*S))+1),np.arange(floor(y/(2*S))-1,ceil(v/(2*S))+1))
 valid=shapely.contains_xy(c2,(X+.5)*2*S,(Y+.5)*2*S)
 inner=shapely.contains_xy(c1,(X+.5)*2*S,(Y+.5)*2*S)
 st=len(b.v)
 for a,c,inside in zip(X[valid],Y[valid],inner[valid]):
  p=(a+.5)*S*2;q=(c+.5)*S*2
  flip=(a+c)%2
  for sg in (-1,1):
   x,y=p+(S*sg*.5 if flip else .0),q+(.0 if flip else S*sg*.5)
   w,h=(S,S*2)if flip else (S*2,S)
   mat='树阵 · 步道'+str(r.randrange(14))
   rr=hypot(x,y);det=2 if rr<span else 1
   top=d0+r.uniform(-.00084,.00085)
   if inside:
    paver(b,x,y,top,w,h,mat,.0044,.00264,.055,det)
   else:
    pg=box(x-w*.5+.0022,y-h*.5+.0022,x+w*.5-.0022,y+h*.5-.0022)
    piece=grid&pg
    if piece.area<.00037:continue
    b.extrude(piece,top-.055,.055,mat)
    count['paver_cut']+=1
 place(b,st,*near,0.,angle);adapt(b,st)
def edging(b,l,height=.052,w=.113,res=.647):
 n=max(1,round(l.length/res));st=len(b.v)
 for j in range(n):
  a=(j+.006)*l.length/n;c=(j+.994)*l.length/n
  xy=[offset(l,a,-w/2),offset(l,c,-w/2),offset(l,c,w/2),offset(l,a,w/2)]
  b.extrude(xy,height-.165,.165,'树阵 · 收边','树阵 · 路缘',bottom=False);count['kerb']+=1
 adapt(b,st)
def plot():
 return curve([atroad(t,w) for t,w in [(345.72,5.698),(351.299,9.233),(361.115,10.397),(368.31,10.671),(376.177,11.576),(382.011,13.818),(391.857,14.289),(401.284,11.913),(407.598,11.259),(414.663,13.993),(418.593,15.217),(424.715,14.613),(429.894,13.051)]],.284)
def waypoint(path,t):
 x,y=atroad(t,12.95)
 return path.project(Point(x,y))
def seatcoord(path,t,side=1):
 u=waypoint(path,t)
 a0=section(path,u)[2]
 p=offset(path,u,-2.503*side)
 a=a0-pi if side>0 else a0
 groundvalues=[soil.floor(*move2(*p,a,dx,dy)) for dx in (-1.153,1.153) for dy in (-.226,.363)]
 return Frame(*p,max(groundvalues)+.012,a)
def support(q,b):
 for x in (-1.146,1.146):
  for y,dy in ((-.217,.211),(.346,.318)):
   co=q.xy(x,y)
   u=soil.floor(*co)
   b.block(*co,u-.306,.177,dy,q.z-u+.302,'树阵 · 基础',q.a)
def foundation(q,b):
 # Each end plate and its two anchor bolts fasten onto their own footing.
 support(q,b)
def sharedbooks():
 if not hasattr(sharedbooks,'lib'):
  sharedbooks.lib=(Variants('书页 · 弧形托架',tag+'/书型座椅',1,rb.book_base),Variants('书页 · 木条与压顶',tag+'/书型座椅',1,rb.timber,203))
 return sharedbooks.lib
def seatset(qs,assembly):
 pages,wood=sharedbooks();b=Mesh();out=[]
 for n,q in enumerate(qs):
  foundation(q,b)
  o=pages.put(q.xyz(0,0,0),q.a);out.append(o)
  for a,c in rb.specs.items():o[a]=c
  o['位置']=assembly;o['本组序号']=n+1
  m=o.modifiers.new('漆面圆角','BEVEL');m.width=.00232;m.segments=2;m.harden_normals=True;m.limit_method='ANGLE';m.angle_limit=.731
  constrain(q.pg(box(-1.291,-.703,1.291,.552)))
 register(b,'书页 · 独立基础',tag+'/书型座椅','用四个入地墩托住两端，给白色侧板切出翻页缝',7)
 for q,p in zip(qs,out):
  ob=wood.put(q.xyz(0,0,0),q.a);ob['位置']=assembly;ob['面板数']=19
  ob.parent=p;ob.location=(.0,.0,.0);ob.rotation_euler[2]=.0
 rec.take('沿弧线装上十九道木条和两排沉头螺钉，复用同一组网格',8)
 return out
def turfpatch(b,x,y,rad,rr):
 j=len(b.v)
 p=Point(x,y).buffer(rad,quad_segs=8)
 b.extrude(p,-.113,.129,'树阵 · 土')
 for s in range(41):
  a=s*2.399;r=rad*sqrt(rr.random())
  b.block(x+r*cos(a),y+r*sin(a),.014,rr.uniform(.027,.086),rr.uniform(.018,.044),.012,rr.choice(['bark','木枝' if '木枝'in mats else'trunk','树阵 · 土']),rr.uniform(-pi,pi))
 adapt(b,j)
def candidate(g,ln,qs,avoid):
 # Selected along four staggered rows. Positions in the narrower southern end
 # are adjusted for the drainage swale and mature trees.
 r=Random(78797);base=[]
 for t in np.arange(348.971,424.,4.899):
  for d in [7.686,17.191,22.532,28.133,33.54]:
   a=t+(1.2 if d>21. else 0)
   x,y=atroad(a,d);p=Point(x,y)
   if not g.contains(p) or soil.hit(x,y)[1][2]<.941:continue
   if min(ln.distance(p)-1.673,min(hypot(x-q.x,y-q.y)-1.29 for q in qs),avoid.distance(p))<1.824:continue
   if any(hypot(x-u,y-v)<4.3 for u,v in base):continue
   base.append((x,y))
 base.sort(key=lambda pt:R.project(Point(*pt)))
 print('ROW CANDIDATES',len(base),flush=True)
 if len(base)<31:raise ValueError('trees '+str(len(base)))
 return [base[i]for i in np.round(np.linspace(0,len(base)-1,31)).astype(int)]
def lawn():
 hcolors();r=Random(324811)
 ln=plot();qs=[seatcoord(ln,t)for t in (389.171,373.521,405.44,416.52)]
 q=qs[0]
 print('BOOK ORIGIN',q.x,q.y,q.z,q.a,'LEN',ln.length,flush=True)
 for j,h in enumerate(qs):print('BOOK Q',j,[round(v,5)for v in (h.x,h.y,h.z,h.a)])
 rec.chapter('劳服楼与玉兰大道','MAGNOLIA WALK',(-12.81,-76.91,9.22),94.144,29,-137,24,5,.255)
 # Four storeys in the campus buildings table. The roof wells map to a back court.
 urban.block(E5,2,group=T+'/劳服楼',src=url)
 rec.take('按图廓在劳服楼围合内院，临湖一侧给玉兰林留出空地',7)
 ground=(edgepoly(346,427.,6.1,42.5)-bunion.buffer(3.461)-roadpg.buffer(2.447)).buffer(0.)
 spot=ln.buffer(1.577,cap_style=2)
 b=Mesh()
 grout(b,spot,.043)
 register(b,'玉兰 · 石砂垫层',alley,'让曲线步道跟随现有地形，往两端接入人行路',6,{'景观改造':url})
 b=Mesh()
 facebrick(b,spot,(q.x,q.y),.0512,q.a+pi/2,11.9)
 for sg in (-1,1):edging(b,ln.offset_curve(sg*1.623),.059,.11,.641)
 register(b,'玉兰 · 篮纹铺地与边界',alley,'按两横两竖的铺法裁切道砖，沿转弯半径逐块砌上白色侧石',8,{'尺寸估算':'路面砖约 216 × 108 毫米，缝宽约 4.4 毫米','照片':url})
 constrain(spot);handwalk(eye,spot)
 rec.chapter('书页长椅','THE OPEN BOOK',q.xyz(0,0,.66),3.898,14,degrees(q.a)-33.,37.,3,.205)
 seatset(qs,'劳服楼西侧')
 # The mature trunks cast shade across both the footway and the furniture.
 b=Mesh();spec=[]
 for j,(t,d,sz,diam,kind) in enumerate([(389.971,18.337,11.39,7.156,'plane'),(384.013,17.58,10.846,6.933,'broad'),(395.276,17.111,12.18,7.31,'plane'),(400.572,16.855,11.58,7.176,'ginkgo'),(378.211,16.647,10.31,6.811,'maple'),(370.161,15.215,11.14,6.156,'ginkgo'),(387.917,8.016,10.886,7.479,'plane'),(398.532,7.431,11.858,6.911,'ginkgo'),(379.624,7.877,10.067,6.264,'plane'),(393.129,7.08,9.442,6.338,'broad'),(410.71,8.254,11.247,7.196,'plane'),(417.531,8.572,11.785,8.073,'ginkgo')]):
  x,y=atroad(t,d);z=soil.floor(x,y)
  if ln.distance(Point(x,y))<2.165:continue
  if min(hypot(x-h.x,y-h.y)for h in qs)<.972:continue
  tr=arbor.grow(x,y,z-.034,kind,sz,diam,17623+j,alley+'/原有乔木',r.uniform(-pi,pi),2 if j in (0,1,2,6,7)else 1,j%2)
  if j<6:
   # Older park trees, unlike the street row, are dark to the ground.
   arbor.barkmaterial('furrow')
   for slot in tr.material_slots:
    if slot.material and slot.material.name in [arbor.trname('lime'),arbor.trname('patch')]:
     slot.link='OBJECT';slot.material=mats[arbor.trname('furrow')]
  turfpatch(b,x,y,.631,r)
  spec.append((x,y))
 register(b,'玉兰 · 林下旧树穴',alley,'在书椅后安排原有乔木，给午后的座面和步道遮荫',8,last=True)
 rec.chapter('新植三十一株玉兰','MAGNOLIA GROVE',(-14.3,-64.17,9.53),63.,32,-124,26,5,.263)
 void=unary_union([Point(x,y).buffer(1.74) for x,y in spec])
 pp=candidate(ground,ln,qs,void)
 for j in range(2):
  b=Mesh()
  for i,(x,y) in enumerate(pp):
   if int(i>=15)!=j:continue
   h=r.uniform(4.933,6.341);w=r.uniform(2.217,3.536);a=r.random()*tau
   tag0=alley+'/新植树阵'
   obj=avenue.plant(x,y,h,w,a,77152+i,i not in (0,12,19,28),tag0,1,url,i+1)
   z=soil.floor(x,y)
   turfpatch(b,x,y,.737,r)
   avenue.sling(b,x,y,z,1.166*h/5.68,.052,a+.147,1.394,4,1)
  register(b,'玉兰 · 树撑与树穴 '+str(j+1),alley,'把新栽玉兰分成白、紫两类，留出四面竹撑和浇水盘'if j==0 else'按校方记录对齐四株白玉兰和二十七株紫玉兰，绑扎点随树高调整',8,{'分区':url})
 from groundscatter import blanket
 trim=ground-spot.buffer(.112)-unary_union([Point(x,y).buffer(.687)for x,y in spec+pp])
 p1=Point(q.x,q.y).buffer(9.45)
 b0=blanket(trim-p1,alley+'/远草',34113,1.63,.682,0,.482)
 rec.take('布置树阵间的低草，避开树穴和铺装',6)
 c=blanket(trim&p1,alley+'/近草',34117,.659,.601,1,.932)
 b=Mesh()
 for j in range(270):
  a=r.uniform(.0,tau);rad=r.uniform(.83,5.619)
  x,y=q.xy(cos(a)*rad,sin(a)*rad)
  if not trim.contains(Point(x,y)):continue
  for k in range(r.randrange(6,13)):
   ang=r.uniform(-pi,pi)
   xx=x+r.uniform(-.137,.137);yy=y+r.uniform(-.135,.135)
   for i in range(5):
    ht=r.uniform(.041,.128)
    blade(b,xx,yy,soil.floor(xx,yy)-.006,ang+.307*i,r.uniform(.003,.0058),ht*r.uniform(.16,.749),ht,ht*.422,'草茎'+str(r.randrange(12)),4)
 register(b,'玉兰 · 椅下细叶',alley,'在近景补足草尖，按树影断开的地段降低草丛高度',7)
 constrain(ground)
 print('XIUQI LAWN',len(pp),len(spec),b0.nr,c.nr,dict(count),flush=True)
 import understory as us
 band=trim.intersection(q.pg(box(-3.366,-.99,4.17,2.698)))
 us.damp_edge(band,alley+'/近草',56491)
 rec.take('在椅脚和树穴旁添入三叶草、高羊茅与卷曲枯叶',6)
 rec.take('检视临湖弯道和成片树阵',7,True,True)


def behind():
 # Tie the pocket park into the green at the back of the shops. The cross lane
 # follows the top edge of the OSM geometry to avoid running into the loading court.
 from hardscape import hedge_curve
 from understory import buttercup
 hcolors()
 r=Random(77728)
 rec.chapter('树阵东侧 · 林荫路','TREE SHADE',(-3.055,-46.07,9.887),85.49,31,-154,20,4,.32)
 b=Mesh()
 orchard=(Polygon([(-41.12,-35.656),(-27.09,-52.54),(-8.479,-82.295),(4.5,-134.94),(21.,-145.),(40,-132.91),(47.626,-97.135),(46.6,-21.658),(39.768,-20.187),(38.135,-27.942),(-23.224,-26.49),(-28.492,-31.113)])-walkpg.buffer(.36)-bunion.buffer(3.282)).buffer(.0)
 zone=alley+'/侧院林地'
 ln=curve([(-39.12,-36.28),(-24.263,-34.618),(-19.238,-39.51),(-11.178,-46.115),(1.164,-51.742),(17.624,-51.184),(30.578,-46.31),(37.268,-41.194),(43.253,-40.028)],.593)
 strip=ln.buffer(1.369,cap_style=2)
 # Keep the verge clear of the brick lane by the book benches.
 strip=(strip-plot().buffer(1.638)-roadpg).buffer(.0)
 grout(b,strip,.039,'树阵 · 黄缝',.173,.68)
 i=len(b.v)
 tessellate(b,strip,.05,.586,.307,'grainwarm',a=.11,stagger=.5,detail=1,base=False,pitch=.007)
 adapt(b,i)
 for ln0 in lines(strip.boundary):edging(b,ln0,.054,.077,.694)
 register(b,'东岸 · 小径',alley,'补入劳服楼背后连接校园主路的林荫小径',6)
 handwalk(eye,strip);constrain(strip)
 near=gs.Bed(orchard,zone,avoid=strip.buffer(.633)|plot().buffer(2.8),seed=399,space=.304)
 for i in range(28):
  u=.8+(ln.length-1.6)*i/27.
  x,y=offset(ln,u,(-1)**i*r.uniform(2.695,3.84))
  near.tree(x,y,r.choice(['plane','ginkgo','maple','broad','plane','ginkgo']),r.uniform(9.842,14.228),r.uniform(5.138,8.032),1,group='林荫',road=2.23)
 for i in range(22):
  x,y=-17.133+i*2.823,-32.641+i*.137
  near.tree(x,y,r.choice(['ginkgo','fir','plane','broad']),r.uniform(9.87,13.62),r.uniform(5.216,7.831),1,group='北界',road=1.026)
 for x,y,k,h,w in [(-5.,-52.,'pine',8.41,6.039),(-12.642,-55.34,'maple',9.27,5.81),(3.76,-57.846,'pine',6.41,5.221),(-8.583,-47.371,'fir',13.941,5.341),(-9.81,-41.794,'cedar',14.97,6.888),(-.967,-35.697,'ginkgo',11.7,7.181),(-16.651,-39.161,'broad',8.737,5.781)]:
  near.tree(x,y,k,h,w,1,group='保留树',road=2.63)
 near.patch(orchard,361,['cedar','broad','crepe','plane','lilac','pine','maple','fir','broad','plane','ginkgo','maple','cherry'],'混植',scale=(.787,1.275),detail=0,road=2.441)
 rec.take('把近处树冠延续到院路另一侧，检查路口和树池间距',7)
 # Planting along the access on the lower side of the courtyard.
 b=Mesh();clip=Clipset(zone+'/书屋花篱','街边黄杨',3)
 for i in range(14):
  t=2.68+i*5.593
  x,y,a=section(ln,t)
  p=offset(ln,t,1.97)
  if strip.distance(Point(*p))<.371 or min(hypot(u-p[0],v-p[1]) for u,v,*_ in arbor.pits)<1.673:continue
  clip.put(eye,*p,soil.floor,4.692,.963,.632,a,1)
 for i in range(5):
  t=5.277+i*17.316
  x,y=offset(ln,t,-1.741)
  if plot().distance(Point(x,y))<2.137:continue
  park_lamp(b,x,y,soil.floor(x,y),3.951,section(ln,t)[-1],m='anodized')
 register(b,'树阵 · 庭院灯',alley,'沿屋前坡道加上窄边灯、太阳能板与绿篱',5)
 clip2=Clipset(zone+'/后勤绿带','树阵背景',2)
 for j in range(12):
  xx=-21.47+j*5.25;yy=-33.552+.062*(xx+21.47)
  if not orchard.contains(Point(xx,yy))or strip.distance(Point(xx,yy))<1.941:continue
  clip2.put(eye,xx,yy,soil.floor,5.156,.954,.811,.062,1)
 s0=Variants('花境 · 金鸡菊',zone+'/花带',3,lambda b0,r0,k:buttercup(b0,r0,k,'金盏',0))
 for j in range(76):
  x,y=offset(ln,19.+j*.35,r.uniform(-2.272,-1.742));z,nn=soil.hit(x,y)
  o=s0.put((x,y,z-.011),r.uniform(-pi,pi),r.uniform(.755,1.171))
 print('ORCHARD',near.count,flush=True)
 constrain(orchard);rec.take('转弯处沿路缘种上黄色小花',7,True,True)
def airtest():
 lawn()
 behind()
 eastback()
def eastback():
 urban.block('1381605725',1)
 urban.block('1381605724',1)

