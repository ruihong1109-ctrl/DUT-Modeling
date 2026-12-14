"""海涵楼 • glazing after the 2025 summer works. Main crest and corner gallery
proportions are matched to the bulletin photographs, not to a survey.
Site +Y is north. The open court at the L joint is on its southeast side."""
from halls import *
from urban import walls,rooftop,block
from hardscape import carsites
from shapely.affinity import translate
import soil
key='1381605726'
hh=Frame(-2.51,205.31,8.5)
HH=CENTRE+'/海涵楼'
p=orient(translate(bldg[key][0],-hh.x,-hh.y),1.)
R=8.11
def C(r):return Point(0,0).buffer(r,quad_segs=27)
core=(p-C(R-.113)).buffer(0.)
levels=[.369,4.96,8.773,12.566,16.359,20.148]
h=levels[-1]
def prepHH():
 walls()
 if 'hhTile' in mats:return
 brickkit('hhTile','b5b1a6 ada99f 9e998c b9b7ac b2afa5 aeaca0 b2b1a4 b4b2a6'.split(),'dedacf',.251,.072,.008)
 for nm,clr in {'hhStone':'eee8d9','hhFine':'e6ded0','hhTone':'cfc6b8','hhPlaster':'d6d4ce','hhSoffit':'a69f94','hhBlack':'303236','hhJoint':'4c4842','hhColumn':'efeae1','hhDesk':'533930','hhFloor':'bab2a7','hhWhite':'f4efe0'}.items():
  material(nm,clr,.612,.017,0,.1,12.1,.0044)
 for i,c in enumerate('152736 213f58 254566 243d53 2e4a68 38536f 2f526a 335779'.split()):
  a=material('hhPane'+str(i),c,.095,.466,0,.032,1.893,.00007,True)
  a.node_tree.nodes.get('Principled BSDF').inputs['Coat Weight'].default_value=.879
 material('hhLamp','f8fdff',.347,.014,5.896)
 material('hhPanels','c5c9c9',.433,.113,0.,.05,14.,.0002)
 material('hhVarnish','5f3927',.352,.131,0.,.327,4.,.00314)
 material('hhSmoke','2b3441',.173,.62)
 material('hhPorcelain','aab1ad',.183,.314,0.,.152,5.34,.00035)
 pv=mats['hhPorcelain'].node_tree.nodes['Principled BSDF']
 pv.inputs['Coat Weight'].default_value=.783
 pv.inputs['Coat Roughness'].default_value=.089
 m=material('hhTrans','9ab7bb',.082,.346)
 nt=m.node_tree;p0=nt.nodes.get('Principled BSDF');out=nt.nodes.get('Material Output')
 tr=nt.nodes.new('ShaderNodeBsdfTransparent');tr.location=(0,396);tr.inputs[0].default_value=(.864,.912,.938,1.)
 mix=nt.nodes.new('ShaderNodeMixShader');mix.location=(331,180);out.location=(602,177)
 mix.inputs[0].default_value=.253
 nt.links.new(tr.outputs[0],mix.inputs[1]);nt.links.new(p0.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],out.inputs[0])
 m.diffuse_color=(.108,.177,.236,1.)
def edges(pg):
 pts=list(orient(pg,1.).exterior.coords)
 for j,(v,w)in enumerate(zip(pts,pts[1:])):
  yield j,*mid(v,w),math.dist(v,w),atan2(w[1]-v[1],w[0]-v[0])
def add(b,title,did,n=6,g='外墙与屋面',bevel=0.,meta=None):
 obj=metres(hh.put(b,'海涵 · '+title,HH+'/'+g,bevel=bevel,info=meta))
 rec.take(did,n)
 return obj
def bands(b,x,w,l0,l1,r,focus=False,internal=False,trim='hhFine'):
 # Recessed face with light framing and the two-stage window sill.
 b.block(x,-.076,l0,w,.183,l1-l0,'hhTile')
 top=l1-l0
 zz=l0+(.85 if top<4 else .63)
 ht=min(top-.953,top-(zz-l0)-.452)
 ww=w-.411
 b.block(x,-.161,zz-.072,ww+.134,.176,ht+.144,'hhTone')
 panel=['hhPane'+str(i)for i in (1,2,4,7,6,4,2,3)]
 ribbon(b,x,-.229,zz,ww,ht,3 if ww>2.119 else 2,panel=panel,edge='hhBlack',bar=.046,split=.769,deep=.082,seed=r.randrange(9971),shade=internal)
 lip=.571 if focus else .429
 b.block(x,-lip/2,zz-.112,w-.046,lip,.118,trim)
 b.block(x,-lip/2-.006,zz-.011,w-.026,lip+.027,.038,'zinc')
 if focus:
  b.block(x,-.191,l1-.251,w-.038,.384,.21,trim)
  b.block(x,-.341,l1-.264,w-.036,.155,.04,'hhSoffit')
 if r.random()<(.68 if internal else .264) and l0>4.:
  conditioner(b,x+(ww-.893)*.445*r.choice([-1,1]),-.526,zz-.646,.934,detail=int(l0<11))
def flank(b,w,id0,r):
 # The north and west elevations alternate a deep square frame and undivided
 # two-section panels. The inner faces show more condensers.
 inside=id0 in (5,9)
 deep=id0 in (0,2,5,9)
 levels0=levels
 n={0:12,2:16,3:4,4:3,5:10,9:8,10:4}[id0]
 start=-w/2+.429
 end=w/2-.453
 if id0==5:end-=.223
 if id0==9:start+=.383
 pitch=(end-start)/n
 b.block(0.,-.043,h-.116,w,.29,.653,'hhFine')
 b.block(0.,-.067,h+.53,w+.086,.344,.065,'anodized')
 b.block(0.,-.046,.034,w,.211,.366,'hhTone')
 heavy={0:(0,1,2,3,4,10,11),2:(0,1,14,15),3:(0,1,2,3),4:(0,1,2),5:(),9:(),10:(0,1,2,3)}[id0]
 shutter=id0 in (0,2,5,9)
 blank={0:(0,1,2,3,4),2:(6,7,8),5:(0,1,2),9:(6,7)}.get(id0,())
 for i in range(n):
  x=start+(i+.5)*pitch
  plain=i in heavy
  thick=.231 if plain else .457
  if not plain or (i-1 not in heavy):
   b.block(x-pitch*.5,-.328,-.041,.339,.714,h+.59,'hhStone')
   if i%3==0:
    b.block(x-pitch*.5,-.711,.271,.132,.097,h+.47,'hhFine')
    b.block(x-pitch*.5,-.712,h+.53,.173,.181,.19,'hhColumn')
  for j,(z0,z1)in enumerate(zip(levels0,levels0[1:])):
   if shutter and i in blank and j<2:
    b.block(x,-.223,z0,pitch-.012,.523,z1-z0-.013,'hhPlaster')
    if j==1:b.block(x,-.332,z1-.097,pitch,.683,.161,'hhStone')
    continue
   if id0==0 and i in (5,6,7,8) and j==0:
    grille(b,x,-.215,z0,pitch-.2,z1-z0-.26,dy=.141,deep=.06,th=.048,cl='hhSoffit',edge='zinc',bg='stone')
    continue
   if j==0 and (id0,i) in [(2,12),(3,2),(4,1),(10,2)]:
    b.block(x,-.194,z0,pitch-.018,.456,z1-z0-.004,'hhFine')
    leaf_door(b,x,-.529,z0,1.959,2.674,side='hhBlack',panel='hhPane1')
    ribbon(b,x,-.525,z0+2.69,2.005,.52,2,panel='hhPane3',edge='hhBlack',bar=.042,split=0)
    stepbase(b,x,-2.951,-.061,2.72,1.142,.459,3,'grainlight1',hand=False)
    b.block(x,-1.126,-.114,2.72,1.357,.514,'grainlight2')
    continue
   if not plain:bands(b,x,pitch-.32,z0,z1,r,deep,inside)
   else:
    wall='hhFine' if (i+j)%5 else 'hhStone'
    b.block(x,-.177,z0,pitch-.014,.391,z1-z0-.014,wall)
    wh=1.884 if j>0 else 2.191
    ww=(1.204 if id0==2 else 1.866) if id0 not in (3,4) else 1.877
    z=z0+1.024
    b.block(x,-.391,z-.082,ww+.22,.106,wh+.164,'hhTone')
    ribbon(b,x,-.421,z,ww,wh,2,panel=['hhPane2','hhPane4','hhPane6'],edge='hhBlack',bar=.063,split=.8,shade=False)
    b.block(x,-.42,z-.133,ww+.279,.294,.113,'hhFine')
    if j>0 and r.random()<.313:
     conditioner(b,x+.36,-.714,z-.727,.894,detail=int(j<3))
   if not plain:
    b.block(x,-.295,z1-.207,pitch-.21,.68,.265,'hhStone')
    if j and not inside:b.block(x,-.288,z0+.247,pitch-.21,.611,.093,'hhStone')
  if (i%4==1)and id0 not in (3,4):
   x0=x+pitch/2+.103
   b.block(x0,-.143,h-.103,.212,.349,.859,'hhStone')
   b.block(x0,-.153,h+.753,.224,.372,.061,'zinc')
 b.block(end,-.329,-.021,.336,.687,h+.58,'hhStone')
 for sign0 in [-1,1]:
  b.block(sign0*(w/2-.091),-.097,.0,.183,.341,h+.551,'hhColumn')
  if inside:drainpipe(b,sign0*(w/2-.471),-.695,.119,h+.231,False)
def corner(b,w,r):
 # The top clerestorey has seven glass modules across, and a pair of
 # opening lights every three rows (photograph HH3/6, 2025 works).
 wing=7.517
 pane_w=wing-.914
 joint=.076
 b.block(0.,-.051,0,w,.284,h+.437,'hhFine')
 for sig in (-1,1):
  b.block(sig*(wing/2-.192),-.881,.0,.386,1.939,h+3.48,'hhFine')
  b.block(sig*(wing/2-.177),-1.872,.354,.345,.154,h+3.181,'hhColumn')
  for z0 in levels[1:]:
   b.block(sig*(wing/2-.196),-1.951,z0,.32,.022,.021,'hhTone')
 b.block(0.,-.847,0,wing-.09,1.857,1.474,'hhStone')
 b.block(0.,-.921,1.397,wing-.661,1.672,h+.153,'hhBlack')
 b.block(0.,-.862,h+1.209,wing-.387,1.885,2.082,'hhStone')
 grille(b,0.,-1.784,.379,pane_w,.72,dy=.081,deep=.081,th=.037,cl='iron',edge='midgrey',bg='inset')
 b.block(0.,-1.779,1.209,pane_w+.144,.403,.186,'hhWhite')
 b.block(0.,-.9,h+3.26,wing+.075,1.91,.125,'tin')
 dy=(h+1.244-1.409)/15;dx=pane_w/7
 for j in range(15):
  z0=1.409+j*dy
  for k in range(7):
   x=(k-3)*dx
   shade=r.choice([0,0,1,3])if j<5 else r.choice([2,4,5,7,4])
   b.block(x,-1.78,z0+.016,dx-.02,.088,dy-.022,'hhPane'+str(shade))
   if k in (2,4) and j%3==1:
    hinged(b,x,-1.864,z0+.05,dx-.041,dy-.094,r.choice([.027,.082,.129,.0134]),'hhPane2','hhBlack',.038)
  b.block(0.,-1.834,z0,pane_w,.055,.044,'hhBlack')
 for j in range(8):b.block((j-3.5)*dx,-1.835,1.411,.042,.057,h-.096,'hhBlack')
 # A pavement railing encloses the lightwell, without crossing an entrance.
 for i in range(3):
  q1,q2=[((-5.11,-.284,.046),(-5.11,-3.219,.046)),((-5.11,-3.219,.046),(4.81,-3.219,.046)),((4.81,-3.219,.046),(4.81,-.284,.046))][i]
  railing(b,q1,q2,.959,'hhBlack',1.29,.214)
  n=ceil(math.dist(q1,q2)/.126)
  for k in range(n):b.cyl(*mid(q1,q2,(k+.5)/n),.014,.938,'hhBlack',6)
  b.beam(q1,q2,.131,'stone',.192)
def haihan():
 prepHH()
 rec.chapter('海涵楼 · 临湖一侧','HAIHAN HALL',hh.xyz(-12.,-15.,10.85),96,21,149.,48,7,.21)
 b=Mesh()
 b.extrude(core.buffer(.401,join_style=2),-1.217,1.609,'hhTone','hhFloor')
 b.extrude(core,.368,h-.373,'hhSoffit','roof')
 b.extrude(core.buffer(.104,join_style=2)-core.buffer(-.216,join_style=2),h-.081,.626,'hhStone','zinc')
 for z0 in levels[1:-1]:b.extrude(core.buffer(.116,join_style=2)-core.buffer(-.091),z0-.221,.248,'hhTone','hhStone')
 md=info(key,'参考修缮前后实景，在转角加设两段不同的玻璃幕墙。')
 md.update({'外观':'https://news.dlut.edu.cn/info/1011/103324.htm','楼层说明':'学校楼宇资料标注6层，修缮照片中主体可见5排窗，外墙按可辨的5层处理，另设高出屋顶的局部空间。'})
 add(b,'折角楼身','按临湖立面和内院的交角拉出两翼体量',meta=md)
 r=Random(725399)
 for j,x,y,w,a in edges(p):
  if j in (6,7,8):continue
  b=Mesh()
  if j==1:corner(b,w,r)
  else:flank(b,w,j,r)
  place(b,0,x,y,0,a)
  title={0:'修远路',1:'转角竖向幕墙',2:'修齐路',3:'南山墙',4:'南坡转角',5:'内院西翼',9:'内院北翼',10:'东山墙'}[j]
  msg={0:'分出双层高实验室、明亮框架与首层卷帘',1:'照修缮照片分出七列深蓝玻璃和五对外开窗',2:'沿临湖长墙重复白色框格，补砌窗下灰砖',3:'延续到南侧山墙，开出作日常使用的侧门',4:'折回入口小路，衔接南端次入口台阶',5:'内院西翼的窗间墙与分体空调',9:'内院北翼的梁柱网与窗台板',10:'合拢东侧山墙和门楣'}[j]
  add(b,title,msg)
 b=Mesh()
 for x,y,z,w,d,ang in [(-14.27,-18.71,h,7.594,7.86,-.145),(23.014,7.278,h,7.614,5.049,.013)]:
  b.block(x,y,z-.076,w,d,2.762,'hhFine',ang)
  b.block(x,y,z+2.659,w+.422,d+.426,.257,'tin',ang,'roof')
  grille(b,*move2(x,y,ang,0,-d/2-.076),z+1.147,w*.64,1.247,ang,bg='inset')
 for x,y,n,a in [(12.06,6.26,4,.01),(-17.946,-33.273,5,1.4256),(-12.16,-5.371,4,1.4256)]:
  vents(b,x,y,h-.09,n,1.591,1.144,a)
 add(b,'屋面','封合小屋面、检修间与成组风机')
 foyer()


def ring(b,r1,r2,z,ht,clr,cap=None):
 b.extrude(C(r2)-C(r1),z,ht,clr,cap or clr)
def wallarc(b,r,aa,ab,z,h,d,clr,n=31):
 a=np.linspace(aa,ab,n+1)
 pts=[(cos(v)*r,sin(v)*r)for v in a]
 for p1,p2 in zip(pts,pts[1:]):
  u,v=mid(p1,p2);b.block(u,v,z,math.dist(p1,p2)+.004,d,h,clr,atan2(p2[1]-p1[1],p2[0]-p1[0]))
def foyer():
 az=-.7932
 rec.chapter('海涵楼 · 内院','THE COURT',hh.xyz(4,-7,10.87),52.,15,-39,33,6,.17)
 b=Mesh()
 b.extrude(C(R+.064),-.967,1.287,'hhTone','hhFloor')
 ring(b,4.291,R+.093,4.522,.447,'hhFine','hhFloor')
 b.cyl(0.,0.,8.53,R+.091,.303,'hhColumn',108)
 b.cyl(0.,0.,8.823,R-.148,h-8.469,'hhBlack',108)
 # Face normal follows the cylinder, with the chamfer and the vertical
 # operable leaves noted at the top of each glass module.
 countpanes=36
 pitch=tau/countpanes
 width=2*R*tan(pitch*.5)
 r=Random(81716)
 for i in range(countpanes):
  t=i if i<=18 else i-countpanes
  a=az+t*pitch
  n=len(b.v)
  if abs(t)<=4:
   for j,(lo,up)in enumerate(zip(levels[:2],levels[1:3])):
    if j==0 and t in (-1,0,1):
     doorlite(b,width,lo,t)
     lo+=2.799
    if j==0 and t in (-4,4):
     b.block(0,0,lo,width,.271,up-lo,'hhStone')
    else:
     ribbon_arc(b,width,lo,up)
     if abs(t)==2:b.block(-copysign(.577,t),0.,lo,.289,.229,up-lo,'hhPanels')
    b.block(0.,-.048,up-.171,width+.018,.271,.246,'hhStone')
   b.block(-width/2,-.044,.218,.106,.263,8.645,'aluframe')
  else:
   b.block(.0,.097,.163,width+.014,.378,8.654,'hhSoffit')
   for j in range(2):
    lo=levels[j]
    if t in (5,11,16,-9,-14):
     b.block(0.,.299,lo,width+.024,.107,levels[j+1]-lo-.021,'hhPlaster')
     leaf_door(b,0.,.397,lo,width*.853,2.479,pi,side='hhVarnish',panel='hhVarnish',glass=False)
     for side in [-1,1]:
      b.block(side*.313,.553,lo+1.381,.157,.038,.571,'frame')
      b.block(side*.313,.575,lo+1.391,.128,.021,.55,'hhSmoke')
      b.block(side*.107,.571,lo+.769,.078,.055,.253,'iron')
      b.block(side*.167,.634,lo+.908,.189,.042,.024,'inox')
    else:
     for k in range(2):
      b.block(width*(k-.5)*.49,.277,lo+.081,width*.486,.121,levels[j+1]-lo-.113,'hhPanels')
     b.block(0.,.33,lo+.033,width,.082,.079,'graphite')
     for zz in (.636,2.573):b.block(0.,.339,lo+zz,width-.01,.004,.009,'hhJoint')
  if abs(t)<=5:
   for j in range(3):
    lo=levels[j+2]
    for u in range(3):
     b.block(0.,-.007,lo+u*3.804/3.+.013,width-.021,.179,3.808/3-.017,'hhPane'+str(r.choice((0,1,2,3,4,6))))
     b.block(0.,-.106,lo+u*3.804/3.+.001,width+.024,.096,.031,'hhBlack')
    b.block(width/2,-.107,lo,.069,.106,3.81,'hhBlack')
  if t in (-4,4):
   for j in range(2):
    lo=levels[j]
    b.block(0.,.235,lo-.018,width*.747,.192,levels[j+1]-lo,'hhPanels')
  place(b,n,R*cos(a),R*sin(a),0,a+pi/2)
 ring(b,R-.098,R+.193,8.617,.282,'anodized')
 ring(b,R-.114,R+.256,h+.056,.477,'hhFine')
 b.cyl(0.,0.,h+.13,R+.124,.411,'roof',108)
 add(b,'圆厅 · 分层幕墙','将独立的圆厅嵌进两翼，在门口留通透的两层窗',g='圆厅')
 b=Mesh()
 for j in range(18):
  a=az+j*tau/18
  b.cyl(7.086*cos(a),7.086*sin(a),h+.456,.106,2.049,'aluframe',10)
  b.beam((5.19*cos(a),5.19*sin(a),h+2.413),(8.991*cos(a),8.991*sin(a),h+2.413),.137,'aluframe',.19)
  b.beam((7.086*cos(a),7.086*sin(a),h+1.127),(8.693*cos(a),8.693*sin(a),h+2.332),.084,'aluframe',.081)
 ring(b,7.346,9.01,h+2.447,.111,'aluframe','curtainwhite')
 ring(b,8.937,9.049,h+2.271,.493,'hhStone','tin')
 ring(b,5.269,5.447,h+2.423,.216,'aluframe')
 b.cyl(0.,0.,h+.519,6.531,2.167,'hhTone',90)
 b.cyl(0.,0.,h+2.62,6.665,.152,'tin',90)
 b.cyl(0.,0.,h+2.747,6.534,.045,'roof',90)
 for i in range(52):
  a=tau*(i+.5)/52
  b.block(6.529*cos(a),6.529*sin(a),h+.572,.746,.159,2.011,'hhPane'+str(r.choice([1,2,4,6])),a+pi/2)
 for i in range(10):
  x=(i-4.5)*1.156
  b.block(x,0,h+2.791,.043,2*sqrt((6.237)**2-x*x),.037,'zinc')
 add(b,'圆厅 · 檐冠','补出高于女儿墙的两道同心檐圈、斜撑和横梁',g='圆厅')
 b=Mesh()
 a0,a1=az-.54,az+.54
 def sector(lo,hi):
  a=np.linspace(a0,a1,35)
  return Polygon([(d*cos(t),d*sin(t))for d,y in [(hi,a),(lo,a[::-1])]for t in y])
 b.extrude(sector(7.914,9.443),-.149,.523,'hhFloor','stone')
 b.extrude(sector(9.431,9.802),-.136,.378,'hhFloor','stone')
 b.extrude(sector(9.79,10.147),-.162,.285,'hhFloor','stone')
 wallarc(b,9.444,a0,a1,.349,.029,.039,'hhBlack')
 wallarc(b,9.803,a0,a1,.217,.029,.039,'hhBlack')
 wallarc(b,10.147,a0,a1,.098,.029,.039,'hhBlack')
 b.extrude(sector(7.955,10.802),3.842,.096,'anodized','skyglass')
 wallarc(b,10.809,a0,a1,3.729,.242,.094,'aluframe')
 for a in np.linspace(a0,a1,8):
  b.beam((8.026*cos(a),8.026*sin(a),3.791),(10.834*cos(a),10.834*sin(a),3.791),.107,'silver',.106)
  b.tube((8.031*cos(a),8.031*sin(a),5.273),(10.647*cos(a),10.647*sin(a),3.955),.027,'silver',9)
 add(b,'弧顶入口','逐片连接挑檐、拉杆和弧形踏步',g='圆厅')
 rec.chapter('海涵楼 · 圆厅','THE ROTUNDA',hh.xyz(0.,0.,2.931),19.77,5,126,31,4,.164)
 rec.view=lambda t:(hh.xyz(-3.812+t*2.041,4.164-t*.547,1.95+t*.63),hh.xyz(.771,-.766,3.33+t*1.331),15.9)
 b=Mesh()
 for j in range(-8,8):
  for k in range(-8,8):
   cut=box(j*1.044+.003,k*1.044+.003,(j+1)*1.044-.003,(k+1)*1.044-.003)&C(R-.27)
   if cut.area>.016:b.extrude(cut,.292,.082,'hhFloor','hhPorcelain',False)
 for zg in [4.419,8.385]:
  for i in range(36):
   a=tau*i/36;u,v=cos(a),sin(a)
   b.cyl(u*6.941,v*6.941,zg,.096,.13,'hhLamp',11)
   b.cyl(u*6.941,v*6.941,zg+.08,.128,.084,'hhBlack',11)
  for rd in (5.392,7.541):ring(b,rd,rd+.039,zg+.031,.128,'hhLamp')
 for j in range(21):
  a=tau*j/21
  b.cyl(2.97*cos(a),2.97*sin(a),8.507,.107,.047,'hhLamp',12)
 ring(b,3.421,3.466,8.496,.069,'hhLamp')
 ring(b,4.082,4.333,8.414,.126,'graphite')
 ring(b,4.31,5.414,4.325,.205,'hhBlack')
 ring(b,5.409,5.471,4.37,.158,'hhLamp')
 ring(b,4.393,4.551,4.894,.093,'anodized')
 ring(b,5.459,6.661,4.482,.059,'hhColumn')
 ring(b,4.272,4.348,4.364,.534,'hhBlack')
 for i in range(24):
  a=2*pi*(i+.5)/24
  b.cyl(4.957*cos(a),4.957*sin(a),4.317,.108,.124,'hhLamp',13)
 add(b,'圆厅 · 天花和地坪','沿室内通高空间拼接灯带、环形吊顶和石板',g='圆厅')
 b=Mesh()
 for j in range(35):
  a=j*tau/35;x=4.418*cos(a);y=4.418*sin(a)
  # Brushed fascia and a luminous line at every joint of the balcony.
  t=a+pi/35
  b.block(4.261*cos(t),4.261*sin(t),4.403,.742,.05,.523,'hhPanels',t+pi/2)
  b.block(4.258*cos(a),4.258*sin(a),4.414,.018,.064,.499,'hhLamp',a+pi/2)
  b.beam((4.256*cos(t),4.256*sin(t),4.503),(4.346*cos(t),4.346*sin(t),4.503),.287,'silver',.112)
  xy=(4.418*cos(a+tau/35),4.418*sin(a+tau/35))
  b.cyl(x,y,4.96,.039,1.162,'silver',9)
  b.block(x,y,4.934,.191,.147,.072,'anodized',a)
  b.beam((x,y,6.094),(*xy,6.094),.078,'hhBlack',.068)
  b.beam((x,y,5.684),(*xy,5.684),.032,'anodized',.038)
  b.beam((x,y,5.482),(*xy,5.482),.017,'hhTrans',.824)
  for z0 in (5.148,5.548):b.cyl(x,y,z0,.069,.057,'silver',9)
 # Radiator mounted to the wall at the right side of the inner doors.
 for i in [-6,9]:
  n=len(b.v);u=az+i*pitch
  b.block(0.,.468,.604,1.226,.158,.542,'hhColumn')
  for k in range(24):
   x=(k-11.5)*.052
   b.block(x,.533,.606,.038,.104,.541,'hhPanels')
   b.cyl(x,.595,.618,.011,.513,'hhWhite',6)
  for sg in [-1,1]:
   for z in [.635,1.113]:
    b.tube((sg*.563,.482,z),(sg*.959,.482,z),.022,'hhWhite',9)
    b.tube((sg*.953,.482,z),(sg*.953,.218,z),.022,'hhWhite',9)
    b.tube((sg*.712,.482,z),(sg*.767,.482,z),.031,'aluframe',9)
   b.block(.471*sg,.359,.649,.057,.328,.441,'silver')
   b.cyl(.424*sg,.503,.38,.017,.253,'hhFine',7)
   b.cyl(.424*sg,.503,.374,.044,.026,'aluframe',9)
  place(b,n,R*cos(u),R*sin(u),0.,u+pi/2)
 add(b,'圆厅 · 二层栏板','合上二层内圈栏板和扶手，加入金属固定件',g='圆厅')
 rec.take('回看圆厅首层与采光面的关系',5,True,True)
 rec.view=None
def ribbon_arc(b,w,z0,z1):
 b.block(0.,.025,z0+.043,w-.035,.043,z1-z0-.089,'hhTrans')
 b.block(-w/2,.023,z0,.082,.187,z1-z0,'aluframe')
 b.block(0.,.014,z0,.039,.086,z1-z0,'aluframe')
 for a in ((0.,.34,.672,1.) if z1-z0>3.3 else (.0,.674,1.)):
  b.block(0.,.026,z0+.042+a*(z1-z0-.084),w+.002,.179,.069,'aluframe')

def doorlite(b,w,z,t):
 # Three bays, including an open central pair. Keep real views through both faces.
 b.block(0.,.037,z+2.664,w,.126,.168,'aluframe')
 for sg in [-1,1]:
  b.block(sg*(w/2-.053),.037,z,.094,.115,2.718,'palealum')
  i0=len(b.v)
  shift=-sg*(.25*w-.064)
  width=w*.5-.132
  b.block(shift,.004,z+.087,width,.018,2.485,'hhTrans')
  for x0 in [-.486*width,.486*width]:b.block(x0+shift,0,z+.034,.031,.045,2.602,'anodized')
  for zz in [.024,2.548]:b.block(shift,0,z+zz,width+.021,.054,.101,'hhWhite')
  x=shift-sg*(.5*width-.096)
  for sign0 in (-1,1):
   y=sign0*.104
   b.cyl(x,y,z+.604,.018,1.043,'inox',12)
   for zz in [.692,1.557]:b.tube((x,0.,z+zz),(x,y,z+zz),.014,'inox',8)
  place(b,i0,sg*(w/2-.116),.032,0.,sg*1.419 if t==0 else 0.)
 if t==0:
  b.block(0.,.154,z+2.699,.419,.073,.158,'graphite')
  sign(b,'出口',0.,.193,z+2.78,.169,.081,'hhLamp',.005,pi)
def apron():
 from hardscape import constrain
 from botany import Variants
 from topiary import Clipset
 r=Random(16075);gr=HH+'/院落与树池'
 rec.chapter('海涵楼 · 铺地','ARRIVAL COURT',hh.xyz(9.42,-10.17,1.39),59,34,-28,26,4,.264)
 # Broad paved parking area tapering between the two buildings: access from the east.
 b=Mesh()
 # Work around the base slab of the glazed drum and the high hall next door.
 t0=Polygon([(-4.62,-31.15),(11.851,-31.52),(13.01,-24.537),(36.4,-24.31),(40.26,-20.34),(40.53,-1.25),(32.711,1.82),(-5.617,2.09)])
 pool=affinity.translate(bldg['1381605730'][0],-hh.x,-hh.y)
 bay=(t0-p.buffer(.051)-C(8.379)-pool.buffer(.582)).buffer(.0)
 b.extrude(bay,-.339,.384,'concrete','asphalt')
 foot=(bay&(C(12.123).union(p.buffer(2.733))))-C(8.402)
 edge=foot.boundary
 tessellate(b,foot,.118,.601,.603,'grainlight',a=.0118,detail=1,stagger=0,pitch=.008)
 for g0 in parts(foot):kerb(b,g0,.117,.226,.127,'grey','limestone',.731)
 f=hh.put(b,'海涵 · 内院与石板路',gr,info={'照片参照':'https://xszx.dlut.edu.cn/info/1007/4121.htm'})
 constrain(hh.pg(bay))
 rec.take('按照片铺设内院，砖面转角按圆厅半径裁切',6)
 b=Mesh()
 for j in range(4):
  cx=13.931+2.659*j
  place0=box(cx-1.306,-8.457,cx+1.306,-2.953)
  if abs((place0-bay).area)>.002:continue
  b.block(cx,-3.051,.043,2.547,.097,.009,'mark')
  for sign1 in [-1,1]:b.block(cx+sign1*1.286,-5.735,.044,.084,5.47,.011,'mark')
  if j!=2:carsites.append((*hh.xyz(cx,-5.78,.046),pi,HH))
 for j in range(4):
  x,y=move2(3.381,-14.519,pi-.166,0,2.583*j)
  ang=-pi/2-.166
  lot=rect(x,y,2.467,5.371,ang)
  if (lot-bay).area>.003 or lot.distance(foot)<.02:continue
  for sg in (-1,1):b.block(*move2(x,y,ang,sg*1.254,0),.043,.076,5.339,.009,'mark',ang)
  if j!=3:carsites.append((*hh.xyz(x,y,.046),ang,HH))
 for x in [16.354,22.91,29.467,36.024]:
  for side in (-1,1):
   b.block(x,-16.082+side*4.742,.044,.442,.686,.014,'iron')
   for i in range(8):b.block(x,-16.082+side*4.742+(i-3.5)*.081,.056,.417,.031,.009,'hhTone')
 hh.put(b,'海涵 · 院内停车线和地漏',gr)
 print('HH PARK',[(round(i[0],1),round(i[1],1))for i in carsites if i[-1]==HH])
 rec.take('划出靠墙车位，中间留出车辆通行空间',6)
 b=Mesh()
 # Paved apron underneath the external window at the northwest corner and the grille at its base.
 stone=Polygon([(-30.11,13.7),(-25.764,-.411),(-18.36,-.127),(-6.31,10.19),(-4.921,15.46),(-21.937,15.77),(-28.97,14.97)])
 stone=stone-p
 tessellate(b,stone,.098,.618,.308,'grainlight',detail=1,stagger=.5,pitch=.0061)
 edge=stone.buffer(-.015)
 if not edge.is_empty:kerb(b,edge,.119,.779,.121,'grey','stone')
 # The turn at the corner follows a low railing protecting a lightwell.
 hh.put(b,'海涵 · 转角砖面与路缘',gr)
 constrain(hh.pg(stone))
 rec.take('转角灯井外砌筑收边砖与路缘，补齐围栏基础',6,True,True)

