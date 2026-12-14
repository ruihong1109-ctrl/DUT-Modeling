"""Two MEP laboratories and the naval architecture buildings beside Xiuqi Road.
Ground heights come from the same edited terrain as the promenade. Only the exterior
and plaza are resolved. Room use and the hidden sides are not inferred from the glazing.
"""
from haihan import prepHH,edges
from halls import *
from urban import Order,record_block,block
from hardscape import carsites
from shapely.affinity import translate
from shapely.geometry.polygon import orient
import soil
E1='1381605727';E2='1381605728';E3='1381605729';E4='1381605730';E5='1381605732'
T=CENTRE+'/修齐路 · 东岸楼群'
K=T+'/内燃机实验室'
J=T+'/船舶工程学院'
z0=Frame(0.,0.,0.)
LURL='https://news.dlut.edu.cn/info/1022/119284.htm'
studies='https://naoe.dlut.edu.cn/xygk/xyjj.htm'
labwall=Frame(-43.255,110.511,6.672,-1.588377)
def swatches():
 prepHH()
 if 'matA' in mats:return
 for name,c in {'matA':'e7d8c2','matB':'c2b7a0','matC':'e2d6bc','matD':'ae9f88','matE':'796e60','deckAsh':'a4896f','shipAlu':'95a6af','shipWarm':'d5b991','shipBirch':'b2936e','clayBall':'b6653a','labRed':'995c34','labTan':'d5c3b2','engineReturn':'9d5e44','ridgeGrey':'84878a','labFin':'a7a3a2','labWell':'707878','labSill':'e2dbd3'}.items():
  material(name,c,.584,.037,0.,.167,8.224,.00194)
 for i,c in enumerate(['303d43','283b4c','475565','556979','434e53','53565c','647278']):material('shipWin'+str(i),c,.137,.44,0.,.077,3.421,.00078,True)
def register(b,nm,group,note,n=6,meta=None,last=False):
 if b.f:
  ctr=np.mean(np.asarray(b.v),axis=0)
  ob=b.emit(nm,group,origin=ctr,info=meta)
  rec.take(note,n,last,last)
  return ob
def lowwall(b,p,base,height,clr,roof):
 h=height+base
 b.extrude(p.buffer(.122,join_style=2),base-2.137,2.589,'concrete','grey')
 b.extrude(p,base+.407,height-.407,clr,roof)
 b.extrude(p.buffer(.088,join_style=2)-p.buffer(-.161,join_style=2),h-.028,.471,clr,'tin')
 b.extrude(p.buffer(.216,join_style=2)-p.buffer(-.226,join_style=2),h+.402,.132,'stonebrick','tin')
def gwindow(b,r,x,z,w,h,n,offset=-.159,pale=False,grate=0):
 trim='hhWhite' if pale else 'h1black'
 b.block(x,offset+.114,z-.086,w+.194,.179,h+.194,'labWell')
 ribbon(b,x,offset,z,w,h,n,panel=['shipWin'+str(v)for v in (1,2,3,4,2,2,0)],edge=trim,bar=.052,split=.723,deep=.078,seed=r.randrange(14171),shade=False)
 b.block(x,offset-.068,z-.119,w+.237,.431,.095,'labSill')
 if grate:
  for i in range(ceil(w/.162)):
   u=x-w*.5+i*w/ceil(w/.162)+.071
   b.cyl(u,offset-.236,z,.012,h,'labFin',5)
  for v in (z+.117,z+h-.116,z+.4*h):b.block(x,offset-.236,v,w,.038,.029,'labFin')
def lab():
 swatches()
 p=orient(bldg[E1][0],1.)
 split=Polygon([(-58,80.928),(-12.44,80.119),(-7,170),(-58,170)])
 high=p-split
 low=p&split
 base0=6.672;top=base0+8.66
 z=8.507
 rec.chapter('内燃机实验室','ENGINE LABORATORY',(-32.74,96.16,12.31),145,27,-131,32,6,.321)
 b=Mesh();lowwall(b,low,base0,8.66,'labTan','ridgeGrey')
 lowwall(b,high,z,15.071,'matA','roof')
 md=info(E1,'校方楼宇表为4层。靠湖一翼按航拍取低跨，南段按四层高跨组合。')
 md['位置核对']=LURL
 register(b,'内燃机 · 高低两跨和屋面',K,'根据修齐路照片将实验室北翼地面降低，沿用南侧四层高度',7,md)
 r=Random(4729)
 for a in range(4):
  b=Mesh()
  for j,x,y,w,ang in edges(p):
   shift=len(b.v)
   if (j==0 and a==0)or(j>=11 and a==1):
    n=11 if j==0 or j==11 else 4
    s0=w/n
    for i in range(n):
     midx=(i-(n-1)/2.)*s0
     wall='labFin' if j==0 else 'labTan'
     b.block(midx,-.092,base0+.146,s0-.042,.211,8.313,wall)
     b.block(midx-.5*s0,-.188,base0+.242,.163,.383,8.269,'labSill')
     if j==0:
      b.block(midx,-.188,base0+.607,s0-.156,.186,2.213,'labSill')
      for k in range(5):
       b.block(midx+(k-2)*s0*.185,-.299,base0+.671,s0*.182,.079,2.093,'hhPlaster'if k%2 else 'labFin')
     if j!=0 and i==3:
      grille(b,midx,-.424,base0+.261,3.286,4.214,dy=.168,bg='hhBlack')
     else:gwindow(b,r,midx,base0+3.083,s0-.984,2.933,5,-.263,True)
     gwindow(b,r,midx,base0+6.94,s0-.984,1.036,4,-.143,True)
     b.block(midx,-.27,base0+6.729,s0,.641,.248,'hhStone',top='silver')
     if i%3==0:drainpipe(b,midx-s0/2+.041,-.342,base0+.234,8.712,False)
    b.block(0.,-.242,top-.191,w+.377,.721,.255,'matC',top='grey')
   elif (j in (1,2,3,4,5,6) and a==2)or(j in (7,8,9,10) and a==3):
    n=max(1,round((w-.681)/3.121));pitch=(w-.661)/n
    for f in range(4):
     lev=z+.397+f*3.664
     b.block(.0,-.161,lev+3.432,w+.056,.423,.169,'labSill',top='grey')
     for i in range(n):
      u=(i-(n-1)*.5)*pitch
      if j==4 and f==0:continue
      if j==7 and f==0 and i==n//2:
       leaf_door(b,u,-.264,lev,2.187,2.791,side='silver',panel='smoked')
       b.block(u,-1.487,lev-.727,2.991,2.623,.724,'grey',0,'pavers')
       b.block(u,-1.645,lev+2.793,3.333,3.568,.359,'matC')
       steps(b,u,-4.166,lev-.491,2.927,1.391,.501,3,'grey')
       continue
      gwindow(b,r,u,lev+.976,min(1.931,pitch-.654),2.127,2,-.103,True,not f and j<8)
      if f>=1 and r.random()<.417:conditioner(b,u,-.339,lev+.14,.891,detail=int(j in (4,7)))
    if j in (3,4,6,9):
     drainpipe(b,-w/2+.233,-.236,z+.175,15.462,True)
    if j==4:
     b.block(0,-.082,z-.321,w,.242,4.158,'matA')
     for k in range(3):b.block(0,-.091,z+1.104+k*1.118,w,.339,.072,'hhStone')
   else:continue
   place(b,shift,x,y,.0,ang)
  title=['西侧低窗','低跨侧墙','向南抬升','南翼正面'][a]
  note=['从临水一侧恢复通长上窗、檐口和低位遮板','补回北端高窗、卸货门及墙面排水','转向较高的西南翼，加设窗套、首层白色护栏','加入实验室入口雨棚、卷帘和分体空调'][a]
  register(b,'内燃机 · '+title,K,note)
 b=Mesh()
 # Cylindrical roof ventilators, boxed translucent rooflights and perimeter conduits.
 # The alternating rows are discernible in L10/11.
 for j in range(8):
  x=-33.182+(j-3.5)*.1271;y=110.866+(j-3.5)*7.1081
  b.block(x,y,top-.114,2.891,3.162,.524,'darkroof')
  b.cyl(x,y,top+.382,1.233,1.426,'labRed',19,1.061)
  for z1 in [.417,.589,1.626]:
   b.cyl(x,y,top+z1,1.271,.108,'engineReturn',18)
  b.cyl(x,y,top+1.801,.918,.095,'iron',19)
  for i in range(8):
   a=tau*i/8
   b.block(*move2(x,y,a,.414,.0),top+1.924,.898,.158,.051,'frame',a+.224)
  b.cyl(x,y,top+1.882,.223,.163,'silver',8)
  for i in [-1,1]:
   u=x+5.073*i
   b.block(u,y,top-.018,3.638,3.691,.298,'slate')
   b.block(u,y,top+.242,3.494,3.546,.412,'labSill',top='hhWhite')
   b.block(u,y,top+.667,3.697,3.718,.116,'stone',top='hhPlaster')
 for i in [-1,1]:
  x=-31.66+i*10.468
  for j in range(9):b.block(x,85.311+6.217*j,top,.174,.178,.422,'grey')
  b.tube((x,85.207,top+.487),(x,135.147,top+.487),.098,'silver',9)
 b.block(-29.987,57.474,z+15.018,7.48,6.855,2.739,'labTan',-.018)
 b.block(-29.987,57.474,z+17.751,7.788,7.119,.212,'tin',-.018,'roof')
 for sg in [-1,1]:grille(b,-29.987,57.474+3.511*sg,z+16.284,4.433,1.143,pi if sg>0 else 0,bg='graphite')
 vents(b,-28.861,70.64,z+15.025,4)
 register(b,'内燃机 · 排风与高侧天窗',K,'对照俯拍交替排布天窗和排风帽，给检修道留出空间',7,last=True)


# Viewed from the small street, the shallow north wing is one storey lower than
# the south return. Their axes are aligned to the photographed recessed entrance.
front=Frame(-14.416,3.653,8.5,-1.55851)
sill0=.653
storey=3.672
south=Frame(-14.289,-5.987,8.5,-1.55851)
northwall=Frame(-17.829,17.169,8.5,-1.55851)
sunurl='https://naoe.dlut.edu.cn/info/1069/3041.htm'
doorurl='https://xygzc.dlut.edu.cn/info/1034/8880.htm'
def swindow(b,r,x,lev,width=1.638,detail=True,zinc=True):
 # Twin casements and short blind above. Light vertical texture on the returned reveal.
 ht=2.273
 z=lev+.9
 b.block(x,-.264,z-.065,width+.146,.192,ht+.141,'matE')
 ribbon(b,x,-.357,z,width,ht,2,panel=['shipWin'+str(i)for i in (0,1,5,4,3,3,2)],edge='h1frame',bar=.049,split=.816,deep=.061,seed=r.randrange(4000),shade=False)
 b.block(x,-.374,z-.065,width+.154,.359,.083,'h1frame',top='tin')
 if zinc:
  for j in range(6):b.block(x,-.396,z+ht+.055+.059*j,width+.04,.092,.032,'labFin')
 if detail:
  if r.random()>.323:
   extent=r.randrange(6,28)
   for j in range(extent):b.block(x-width*.247,-.461,z+1.761-.067*j,width*.44,.012,.056,'shipWarm' if x<0 else 'curtainwhite')
  b.block(x+width*.044,-.505,z+.719,.016,.032,.131,'inox')
def academy_face(b,q,w,n,nf,r):
 initial=len(b.v);h=sill0+storey*nf
 b.block(0,-.119,.536,w,.384,h-.46,'matB')
 b.block(0,-.167,.019,w+.131,.393,.73,'matD',top='shipBirch')
 b.block(0,-.196,h-.207,w+.266,.637,.801,'matA',top='hhStone')
 b.block(0,-.182,h+.582,w+.296,.718,.09,'labFin')
 pitch=(w-1.161)/n
 for i in range(n):
  u=pitch*(i-(n-1)*.5)
  for f in range(nf):
   z=sill0+storey*f
   if nf==4 and u<-2.6 and f==0:continue
   swindow(b,r,u,z,pitch*.646,f<3,f==nf-1)
   if f==0:
    grille(b,u,-.361,z+.126,pitch*.727,.553,dy=.079,th=.037,cl='hhTone',edge='matB',bg='matE')
   else:
    b.block(u,-.235,z+.143,pitch*.87,.124,.596,'matB')
    # Air-conditioning brackets above and between the horizontal stone seams.
    if (i*2+f*3+nf)%7 not in [0,5]:
     cx=u+(.047 if i%3==1 else .379)
     conditioner(b,cx,-.482,z+.203,.9,'h1mat',1)
     for side0 in (-1.,1.):
      # Backing plates meet the wall surface at -.311 m.
      dx0=cx+side0*.2457
      b.block(dx0,-.302,z+.137,.083,.051,.539,'anodized')
      for dz in (.205,.606):
       b.tube((dx0,-.303,z+dz),(dx0,-.346,z+dz),.016,'pewter',6)
     xpipe=cx+(.528 if i%2 else -.513)
     b.rail([(cx+.418,-.521,z+.57),(cx+.432,-.398,z+.685),
             (xpipe,-.346,z+.696),(xpipe,-.348,z+.904),(xpipe,-.228,z+.91)],.023,'h1pipe',8)
   if f>0:
    # Mortar shadow on both sides of each vertical strip.
    for dz in (.139,.714,3.379):
     b.block(u,-.312,z+dz,pitch-.019,.009,.013,'matD')
  if i%3==1:drainpipe(b,u-pitch*.45,-.267,.141,h+.367,True)
 for i in range(n+1):
  x=(i-n*.5)*pitch
  edge=i==0 or i==n
  if nf==4 and i==0:continue
  w0=1.123 if edge else (.569 if i%2 else .828)
  zbase=.102 if edge or i%2==0 else storey+.559
  if nf==4 and i in (1,2):zbase=storey+.559
  b.block(x,-.223,zbase,w0,.827,h+.405-zbase,'matA')
  if i%2 and not edge:b.block(x,-.227,zbase-.075,w0+.045,.899,.112,'hhFine')
  for j in range(2,nf+3):
   zz=1.128+j*2.483
   if zz>zbase+.122 and zz<h-.122:
    b.block(x,-.637,zz,w0,.009,.021,'matD')
 for k in range(2):
  b.block(0,-.419,storey+.325+k*.146,w,.493,.137,'matA'if k else 'matD')
 if nf==4:
  # The dark-blue address plaque is just outside the last pair of windows.
  x=pitch*n*.5
  b.block(x,-.656,3.568,.684,.093,.635,'indigo')
  b.block(x,-.704,3.601,.621,.018,.265,'hhWhite')
  tight_text(b,'21',x,-.715,3.727,.248,.191,'h1black',.006)
  sign(b,'A1区',x,-.714,4.021,.459,.188,'hhWhite',.006)
 place(b,initial,q.x,q.y,q.z,q.a)
def wheel(b,x,y,z,rad=.363):
 # A wheel on a plinth at the side of the entrance, visible in the winter photo.
 b.block(x,y,z,.387,.286,.119,'matE')
 b.cyl(x,y,z+.102,.08,.544,'copper',11,.038)
 mid=z+.641
 for k in range(8):
  a=k*pi*.25
  p=(x+cos(a)*rad,y-.009,mid+sin(a)*rad)
  p2=(x+cos(a)*(rad+.118),y-.009,mid+sin(a)*(rad+.118))
  b.tube((x,y-.009,mid),p,.017,'gold',8,.026)
  b.tube(p,p2,.023,'mahogany',7,.012)
  b.sphere(*p2,.025,.027,.037,'teak',8,5)
 for r0,m,w in [(rad,'teak',.025),(rad-.024,'gold',.006),(.09,'copper',.014)]:
  b.rail([(x+cos(2*pi*k/52)*r0,y-.009,mid+sin(2*pi*k/52)*r0)for k in range(52)],w,m,9,True)
 b.tube((x,y-.081,mid),(x,y+.077,mid),.085,'gold',14)
def portico(b):
 st=len(b.v);z=sill0
 # Pink granite landing with four shallow, individually capped steps.
 b.block(-.332,-1.928,-.913,7.284,4.343,1.534,'matD')
 tessellate(b,box(-3.966,-4.121,3.305,.023),z,.59,.58,'grainwarm',pitch=.0045)
 for i in range(4):
  b.block(-.327,-5.403+i*.368,-.341,7.286,.389,.484+.152*i,'matA')
  b.block(-.327,-5.428+i*.368,.118+.152*i,7.297,.394,.08,'matC',top='grainwarm3')
  for off in [.0,.046,.091]:
   b.block(-.327,-5.566+i*.368+off,.196+.152*i,7.281,.019,.004,'base')
 # A projecting canopy bearing a bilingual sign.
 b.block(-.429,-2.011,4.126,7.663,4.488,.892,'matA')
 b.block(-.429,-2.011,5.012,7.79,4.591,.11,'matD',top='tin')
 b.block(-.44,-2.142,4.012,7.461,4.012,.133,'shipBirch')
 for u in (-1.492,.288,2.039):
  b.block(u,-1.046,3.993,1.269,.149,.037,'warmstrip')
 b.block(-.573,-4.027,3.512,6.986,.137,.527,'hhBlack')
 b.block(-.573,-4.112,3.558,6.896,.05,.442,'night')
 sign(b,'船舶工程学院',.923,-4.262,4.672,2.267,.282,'graphite',.036)
 tight_text(b,'School of Naval Architecture',.374,-4.262,4.348,3.293,.143,'hhBlack',.032)
 for x in [-3.794,2.771]:
  if x>0:b.block(x,-3.211,z,.576,.641,3.52,'matA')
  else:b.block(x,-1.814,z,.564,3.691,3.519,'matA')
  b.block(x,-3.176,3.944,.734,.851,.189,'matD')
 for i in range(3):
  x=-.473+(i-1)*1.946
  b.cyl(x,-2.957,3.99,.11,.046,'lamp',11)
  b.block(x,-.137,z,1.995,.336,3.535,'h1band')
  leaf_door(b,x,-.377,z,1.729,2.617,side='h1frame',panel='shipWin4')
  ribbon(b,x,-.395,z+2.683,1.681,.541,1,edge='h1frame',panel='shipWin1')
  for sg in (-1,1):b.block(x+sg*.918,-.172,z,.21,.693,3.403,'matA')
  b.block(x,-.276,z,1.791,.864,.026,'hhWhite')
 # Polished plaques and dark lettering under the eaves.
 for j in range(3):
  b.block(2.873,-.399,1.636+.513*j,.641,.228,.461,'bronze',top='copper')
  b.block(2.873,-.515,1.636+.513*j,.635,.019,.449,'copper')
  for sgn in [-1,1]:
   for v in [.036,.418]:
    b.tube((2.873+sgn*.283,-.519,1.636+.513*j+v),(2.873+sgn*.283,-.536,1.636+.513*j+v),.009,'gold',7)
  for k in range(4):b.block(2.871,-.518,1.739+.513*j+.066*k,.476,.025,.007,'matE')
 for j in range(3):
  b.block(-3.437,-1.433-j*.663,2.201,.176,.572,.36,'copper')
 # Light reflected by the deep canopy. The display remains unlettered.
 for i in range(6):
  x0=-3.878+i*1.166
  b.block(x0,-4.14,3.558,.01,.014,.432,'hhBlack')
 for zz in (3.55,4.001):
  b.block(-.573,-4.144,zz,6.906,.054,.021,'hhBlack')
 for i in range(3):
  x0=-.473+(i-1)*1.946
  for sg in (-1.,1.):
   b.cyl(x0+sg*.13,-.614,z+.679,.0216,.962,'silver',12)
   for dz in (.738,1.548):
    b.tube((x0+sg*.13,-.483,z+dz),(x0+sg*.13,-.616,z+dz),.0149,'inox',10)
   b.block(x0+sg*.131,-.584,z+1.76,.091,.016,.13,'shipBirch')
 for i in range(6):
  u=-3.291+1.181*i
  for j in range(3):
   b.block(u,-3.734+j*.953,4.006,1.176,.948,.018,'hhFine')
 for i in range(3):
  x0=-.473+(i-1)*1.946
  b.block(x0,-1.992,3.975,.611,.176,.048,'shipWarm')
  b.block(x0,-1.992,3.968,.576,.139,.017,'lamp')
 wheel(b,-2.31,-2.826,z)
 place(b,st,front.x,front.y,front.z,front.a)
def naval():
 swatches()
 rec.chapter('船舶工程学院','NAVAL ARCHITECTURE',(-6.91,9.36,14.688),73,23,-128,29,8,.126)
 pg=orient(bldg[E2][0],1.)
 r=Random(920818)
 # Fill the recessed lobby between the two photographed wings. Its opening
 # now sits behind the 3.5 m offset in the west facade.
 inlet=front.pg(box(-3.665,-.11,3.619,26.31))
 pg=unary_union([pg,inlet]).buffer(0.)
 pg=orient(max(parts(pg),key=lambda p:p.area),1.)
 north=pg&box(-45,6.71,43,50)
 lo=pg-north
 b=Mesh()
 for area0,n in ((north,3),(lo,4)):
  lowwall(b,area0,8.5,n*storey+sill0+.079,'matB','ridgeGrey')
 md=info(E2,'门廊北侧三层、南侧四层。照片与地图之间的凹口在入口处填合。')
 md.update({'立面参考':sunurl,'入口参考':doorurl,'绿地照片':LURL})
 register(b,'船舶 · 两翼退台',J,'比对雪后门前全景，将面西的两翼分成三层和四层',7,md)
 for q,w,n,nf,nm,note in [(northwall,21.126,8,3,'北翼','对应北翼四组双窗，逐段加入遮阳、窗托及室外机'),(south,13.231,5,4,'南翼','抬高南翼顶层，补回转角的门牌和滴水线')]:
  b=Mesh()
  academy_face(b,q,w,n,nf,r)
  register(b,'船舶 · '+nm,J,note)
 b=Mesh()
 portico(b)
 # The setback has one wide bay above each pair of entry leaves.
 for i in range(3):
  ii=len(b.v)
  for j in range(1,4):swindow(b,r,(i-1)*1.913,sill0+j*storey,1.26,True,j==3)
  b.block(-.973+i*1.913-1.891,-.16,4.998,.439,.688,10.891,'matA')
  place(b,ii,front.x,front.y,front.z,front.a)
 register(b,'船舶 · 双语字牌与石阶',J,'对照合影中的三组门，补两行字、四级台阶和门口的小舵轮',9,{'参考':doorurl})
 b=Mesh()
 for j,x,y,w,a in edges(orient(pg,1.)):
  if w<1.6:continue
  # Omit joined boundaries with the west facade, the shop and towing tank.
  u0,v0=move2(x,y,a,.0,-.27)
  if Point(u0,v0).distance(bldg[E3][0])<.445 or Point(u0,v0).distance(bldg[E4][0])<.445:continue
  if sin(a)<-.978 and x<-12.85:continue
  st=len(b.v);n=max(1,round((w-.52)/3.214));pitch=(w-.657)/n
  for i in range(n):
   xc=pitch*(i-(n-1)*.5)
   u1,v1=move2(x,y,a,xc,0)
   for t in range(3 if v1>6.74 else 4):
    z=8.5+sill0+storey*t
    gwindow(b,r,xc,z+.928,min(1.727,pitch-.435),2.164,2,-.142)
    if t>0 and i%3==0:conditioner(b,xc,-.326,z+.188,.782,detail=0)
    b.block(xc,-.073,z+3.266,pitch,.407,.131,'matA')
   if w>4.15:b.block(xc-pitch/2,-.132,8.743,.246,.392,storey*(3 if v1>6.74 else 4)+.397,'matA')
  place(b,st,x,y,0.,a)
 for x,y,z,n in [(2.651,-4.198,8.5+sill0+storey*4,4),(-12.71,19.316,8.5+sill0+storey*3,3)]:
  vents(b,x,y,z,n,1.341,1.067,.013)
 register(b,'船舶 · 侧后墙和屋顶',J,'延续山墙窗和檐口，避开北侧两座相连的实验楼',6)
 # Low garden walls flank the forecourt. The south side receives the evergreen screen.
 b=Mesh()
 p0=box(-21.572,-11.983,-14.464,-2.694).buffer(.016)
 p1=box(-21.963,10.796,-18.034,23.766)
 beds0=unary_union([p0,p1])
 for x in (p0,p1):
  bed(b,x,8.966,'park','hhStone',.796,.188)
  b.extrude(x.buffer(-.171),8.824,.096,'park','park')
  for e0 in lines(x.boundary):
   for t in np.arange(0.,e0.length,.849):
    x0,y0,theta=section(e0,t)
    b.block(x0,y0,8.467,.009,.044,.473,'matD',theta)
 from hedgeball import shrub
 import meadow
 bedplants=J+'/船舶楼 · 盆景'
 balls=[(-19.789,-4.657,2.713,2.669,2.223),(-17.478,-6.446,2.979,3.138,2.803),(-18.614,-10.19,2.611,2.446,2.317),(-20.13,14.038,2.189,2.037,2.178),(-20.064,16.803,2.176,2.143,2.14),(-19.871,21.717,2.638,2.242,2.193)]
 for i,(x,y,w,d,h) in enumerate(balls):
  shrub(bedplants,(x,y,8.907),(w,d,h),'青' if i!=1 else '暖',i%2,int(i==0),i*2.469)
 # Red-leaved background and groundcover leave a negative space beside the wheel.
 from botany import Variants
 import understory
 g=meadow.groundcover(bedplants,4)
 s1=Variants('镶边 · 黄花',bedplants,3,lambda b,r,k:understory.buttercup(b,r,k,'金盏',0))
 rr=Random(74816)
 for i in range(6):
  x=-20.71+i*.958
  for j in range(8):
   y=-3.488-1.064*j
   if any(math.hypot(x-u,y-v)<(a0+d0)*.149 for u,v,a0,d0,h0 in balls):continue
   g.put((x,y,8.899),rr.uniform(-.18,.18),(.98,1.19,1.234))
 for j in range(32):
  x=-21.107+rr.uniform(-.063,.121);y=-11.422+j*.261
  s1.put((x,y,8.911),j*2.39,rr.uniform(.652,.941))
 for i in range(4):
  shrub(bedplants,(-15.832,-3.704-1.521*i,8.896),(1.43,1.419,1.426),'紫',0,0,i*.621)
 rec.take('按现场照片为两侧花池修出球形绿篱，在路缘交替放入黄花和麦冬',7)
 # An engraved boulder at the end of the long planter.
 pcap=Frame(-20.281,11.927,8.933,-1.532)
 ii=len(b.v)
 b.sphere(0,0,.435,1.325,.594,.689,'matC',17,7,True,.201,r)
 b.block(0,-.427,.228,2.109,.262,.524,'matC')
 sign(b,'天道酬勤',0,-.561,.489,1.752,.341,'labRed',.016)
 place(b,ii,pcap.x,pcap.y,pcap.z,pcap.a)
 apron0=(box(-23.888,-13.313,-13.65,29.413)-pg.buffer(.1)-beds0)-front.pg(box(-4.092,-5.624,3.424,0.))
 tessellate(b,apron0,8.598,.602,.322,'grainwarm',a=.0141,stagger=.5,pitch=.007)
 splitstones(b,LineString([(-23.902,-13.284),(-23.902,29.411)]),8.618,.172,.263,.829)
 for j in range(17):
  v=8.254+.139*j
  b.block(-20.848,v,8.592,.043,.072,.344,'hhWhite')
  b.cyl(-20.848,v,8.936,.042,.067,'hhWhite',4,.002)
 for z in (8.676,8.857):b.block(-20.819,9.362,z,.045,2.396,.052,'enamel')
 for xx in (-20.33,-19.262):
  for j in range(5):clipped_shrub(b,xx,8.534+j*.424,8.579,.45,.45,.384,['leaf'],r,1)
 register(b,'船舶 · 外沿种植池',J,'在石材花池内分层布置修剪灌木，切齐院路面砖',6,last=True)
 constrain(unary_union([apron0,beds0]))

