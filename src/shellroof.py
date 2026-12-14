"""Boundary curves and barrel-vault cantilevers of Liu Changchun Gymnasium.
A pair of lower biaxial sectors and two steeper glazed ones share diagonal
valleys in plan. The gap between vaults forms the X-shaped clerestory.
Dimensions derived from campus photography and the building footprint.
"""
from craft import *
Q=Frame(580.15,-475.65,.95,-pi/2+.01)
P=Frame(587.35,-543.886,.95,.0098)
G=SPORT+'/刘长春体育馆 · 2003'
DECK=6.465;HALF=25.82;SPAN=36.83
def palette0():
 if 'ribChampagne'in mats:return
 for k,v,r,m in [('ribChampagne','b7ab9e',.367,.491),('ribIvory','e3d9c9',.346,.431),
 ('roofShadow','776f68',.321,.387),('spaceChord','e2dfd5',.321,.422),('wallGrey','cccac1',.671,.086),
 ('wallIvory','d9d6cc',.622,.098),('trimWhite','e5e8e0',.311,.314),('braceBase','848f96',.381,.426),
 ('hallFrame','456065',.343,.521),('hallMullion','293d44',.292,.53),('stonePlinth','af695d',.489,.113),
 ('deckTile','d6cdc0',.652,.019)]:
  material(k,v,r,m,0,.091,.727,.004)
 for k,v in [('baglass','3c5f69'),('baglass2','66858a'),('baglass3','5a7b82'),('zenithGlass','658b9b'),('clerestory','648f9e')]:
  material(k,v,.145,.486,0,.047,2.114,0,True)
 m=material('archClear','84aaae',.116,.751,.0,0,1.,.0,True)
 nt=m.node_tree;nn=nt.nodes;wire=nt.links.new
 pr=nn.get('Principled BSDF');out=nn.get('Material Output');out.location=(621,60)
 tr=nn.new('ShaderNodeBsdfTransparent');tr.location=(-49,414);tr.inputs[0].default_value=(.818,.948,.931,1)
 mix=nn.new('ShaderNodeMixShader');mix.location=(271,211)
 fres=nn.new('ShaderNodeLayerWeight');fres.location=(-675,567);fres.inputs['Blend'].default_value=.346
 amp=nn.new('ShaderNodeMath');amp.operation='MULTIPLY_ADD';amp.location=(-361,667)
 amp.inputs[1].default_value=.513;amp.inputs[2].default_value=.382
 wire(fres.outputs['Fresnel'],amp.inputs[0]);wire(amp.outputs[0],mix.inputs[0])
 wire(tr.outputs[0],mix.inputs[1]);wire(pr.outputs[0],mix.inputs[2]);wire(mix.outputs[0],out.inputs['Surface'])
def send(b,name,note,frame=Q,t=7):
 ob=frame.put(b,name,G,info=info('233806531' if frame==Q else 'SW'))
 rec.take(note,t);return ob
def lower():
 palette0()
 rec.chapter('刘长春体育馆','LIU CHANGCHUN GYMNASIUM',Q.xyz(0,0,9),141,26,-143,44,9,.232)
 b=Mesh()
 b.block(0,0,-.627,76.78,82.96,1.243,'concrete')
 b.block(.41,0,.579,72.63,78.94,DECK-1.815,'slate')
 b.block(.399,0,DECK-1.217,76.62,83.786,1.217,'wallGrey',top='deckTile')
 b.cyl(0,0,DECK-.017,26.74,4.97,'baglass',108,26.93)
 b.cyl(0,0,DECK+4.746,26.879,.36,'trimWhite',108)
 b.cyl(0,0,DECK+5.098,26.91,.68,'hallMullion',108)
 b.cyl(0,0,DECK+5.778,25.11,2.153,'smoked',100)
 b.cyl(0,0,DECK+7.924,25.746,.258,'wallIvory',100)
 for a in np.arange(0,2*pi-.001,pi/48):
  for z in [14.918,15.414]:
   b.tube((25.38*cos(a),25.38*sin(a),z),(25.38*cos(a+pi/48),25.38*sin(a+pi/48),z),.047,'silver',6)
  b.cyl(25.38*cos(a),25.38*sin(a),14.636,.043,.786,'silver')
  if abs(cos(a))>.914:
   b.cyl(25.119*cos(a),25.119*sin(a),14.426,.233,6.835-20*sin(a)**2,'wallGrey')
 for a in np.arange(0,2*pi-.001,pi/14):
  x,y=27.74*cos(a),27.74*sin(a)
  b.cyl(x,y,DECK,.337,5.03,'enamel',16)
  b.beam((x,y,DECK+4.81),(x*.939,y*.939,DECK+4.81),.436,'white',.458)
 send(b,'比赛馆 · 斜挑台基与内场','放置首层梁板，设置环绕内场的柱列')
 b=Mesh()
 for side in [-1,1]:
  gridwall(b,0,39.819*side,.568,72.732,4.761,52,3,0 if side<0 else pi,'silver','baglass',.084)
  for j in range(-4,5):
   x=8.23*j+.4
   b.block(x,40.54*side,-.27,.766,1.351,5.65,'wallIvory')
   b.block(x,41.971*side,DECK-.827,.356,.174,.389,'stonePlinth')
  for k in range(-38,39):b.block(k,41.913*side,DECK-1.199,.017,.022,1.14,'grey')
  for j in range(3):b.block(0,41.917*side,DECK-.301-j*.3,76.3,.018,.012,'grey')
  for x in [-5.68,-2.117,2.117,5.68]:
   gridwall(b,x,40.103*side,.592,1.972,3.462,2,1,0 if side<0 else pi,'enamel','smoked',.08)
   for i in [-.127,.127]:b.cyl(x+i,40.425*side,1.638,.026,.852,'inox',9)
 gridwall(b,-36.156,.16,.565,77.342,4.833,54,3,-pi/2,'silver','baglass',.094)
 for j in range(-5,6):
  y=7.11*j+.16
  b.block(-36.82,y,.006,1.338,.788,5.428,'wallIvory')
  b.block(-37.964,y,DECK-.832,.118,.41,.473,'bronzed')
 for k in range(-84,84):b.block(-37.921,k*.495,DECK-1.198,.026,.011,1.145,'grey')
 for j in range(3):b.block(-37.925,0,DECK-.301-j*.3,.022,83.481,.014,'grey')
 for y in [-4.6,-1.603,1.603,4.6]:
  gridwall(b,-36.481,y,.728,2.427,3.37,2,1,-pi/2,'silver','baglass',.073)
  for i in [-.123,.123]:b.cyl(-36.762,y+i,1.649,.023,.82,'inox',8)
 b.block(-38.05,.187,DECK-1.497,.245,14.659,1.374,'iron')
 b.block(-38.193,.187,DECK-1.409,.034,14.474,1.187,'graphite')
 material('LCCC红字','ff5124',.491,.041,1.393)
 sign(b,'卓越大工   魅力大工   幸福大工',-38.219,.188,DECK-.797,10.217,.684,'LCCC红字',.01,-pi/2)
 send(b,'首层 · 外墙和北门','沿首层玻璃排布铝框、方砖缝和北门显示牌')
 b=Mesh()
 # West faces the track; east and north stairs repeat the brackets of the two intermediate landings.
 for idx,(st,yy,split,wide,z,avail,angle) in enumerate([(1,-39.895,10.865,4.53,.66,18.255,0),
     (1,-39.996,9.523,4.77,2.31,19.873,pi),
     (1,-36.286,10.267,4.885,.957,20.698,-pi/2)]):
  i=len(b.v)
  b.block(0,yy-2.702,-.47,2*split+.44,5.614,z+.47,'wallGrey',top='grainlight3')
  n=round((z-.051)/.152)
  d=n*.364
  steps(b,0,yy-5.508-d,.043,2*split,d,z-.043,n,'grainlight2')
  for dr in (-1,1):
   b.beam((dr*(split-.108),yy-5.515-d,.238),(dr*(split-.108),yy-5.451,z+.189),.31,'wallIvory',.462)
   railing(b,(dr*(split-.11),yy-5.44-d,.432),(dr*(split-.11),yy-5.411,z+.412),.663,'silver')
   n0=ceil((DECK-z)/.162)
   steel_stair(b,dr*split,yy-2.419,z,wide,avail,DECK-z,n0,'wallGrey',-dr*pi/2,'inox',4.109)
   u=split+avail
   b.block(dr*(u+3.307),yy-2.323,DECK-1.202,6.638,wide+.383,1.213+idx*.004,'wallGrey',top='grainlight3')
   for xx in [u+.948,u+5.592]:
    b.block(dr*xx,yy-4.183,-.197,.647,.628,DECK-.88,'wallIvory')
    b.block(dr*xx,yy-.379,-.192,.647,.671,DECK-.88,'wallIvory')
   railing(b,(dr*u,yy-2.323-wide*.5,DECK),(dr*(u+6.561),yy-2.323-wide*.5,DECK),1.096,'silver',1.293)
   railing(b,(dr*(u+6.58),yy-2.323-wide*.5,DECK),(dr*(u+6.58),yy+.175,DECK),1.096,'silver',1.293)
  place(b,i,0,0,0,angle)
 send(b,'北东西三面 · 宽阶、双跑梯、外挑平台','连接三个入口和二层露台，安装不锈钢栏杆',t=9)
 b=Mesh()
 for y in [-41.65,41.65]:
  railing(b,(-29.1,y,DECK),(29.1,y,DECK),1.106,'inox',1.391,.43)
 for x in [-37.71,38.44]:
  railing(b,(x,-31.,DECK),(x,31.,DECK),1.11,'inox',1.32,.51)
 for dr in [-1,1]:
  for s0 in [-1,1]:
   x=dr*14.428;y=s0*32.811
   b.block(x,y,DECK,6.25,3.844,3.433,'baglass',top='grey')
   gridwall(b,x,y+1.979*s0,DECK,6.244,3.224,5,2,0 if s0<0 else pi,'silver','baglass',.051)
   for i in [-1,1]:gridwall(b,x+3.16*i,y,DECK,3.876,3.294,3,2,i*pi/2,'trimWhite','baglass2',.048)
   b.block(x,y,DECK+3.422,6.593,4.21,.123,'silver')
 for dr in [-1,1]:
  b.block(40.54,dr*13.765,-.13,5.165,24.974,6.706,'wallGrey',top='deckTile')
  gridwall(b,43.27,dr*13.765,.398,24.865,5.49,16,3,pi/2,'silver','baglass',.078)
  b.block(37.77,dr*29.,-.08,3.21,2.676,8.111,'concrete')
  for j in range(3):b.block(38.,dr*29,6.566+j*.486,3.233,2.94,.089,'grey')
 # South link to the training hall.
 b.block(42.21,.04,-.16,9.51,6.39,7.85,'wallIvory',top='zinc')
 gridwall(b,42.21,-3.174,2.03,9.31,4.03,8,3,0,'frame','baglass',.09)
 gridwall(b,42.21,3.274,2.03,9.31,4.03,8,3,pi,'frame','baglass',.09)
 send(b,'外廊、玻璃风斗和南侧连廊','完成二层玻璃入口和通往训练馆的连廊')
 b=Mesh()
 # Entry marker, on the west side of the north forecourt.
 k=len(b.v)
 b.extrude(Point(0,-.577).buffer(4.008).intersection(box(-4.521,-5,4.521,1.646)),.029,.149,'curb','graincream2')
 b.block(0,-.927,.173,6.31,1.792,.292,'warmgrey',top='grainwarm2')
 i=len(b.v)
 b.block(0,-1.321,.432,5.744,.639,1.522,'stonePlinth')
 sign(b,'刘长春体育馆',0,-1.649,1.273,4.828,.744,'iron',.036)
 tilted(b,i,(0,-1.321,.425),'X',radians(-23.41))
 for u in [-2.653,2.653]:
  b.beam((u,-.233,.463),(u,-.487,1.733),.148,'mahogany')
 for u in [-2.112,0,2.112]:
  b.block(u,-2.394,.167,.18,.22,.196,'stone')
  i=len(b.v)
  b.block(u,-2.376,.307,.319,.154,.243,'silver')
  b.block(u,-2.281,.324,.272,.037,.202,'lamp')
  tilted(b,i,(u,-2.377,.377),'X',.416)
 place(b,k,-62.411,-20.921,0,-pi/2)
 send(b,'北广场 · 红色题名石','按照广场实景配置倾斜石面、题字和地灯')
def canopy(t,r,side,dh=0):
 # normalised sectors |t|<=1 ; aperture tapers at all four bearing points
 # r denotes the ratio along the diagonal. u is the signed lateral offset.
 a=side*pi*.5
 s=HALF*t*r
 depth=r*(SPAN-(SPAN-HALF)*t*t)
 u,v=move2(0,0,a,s,-depth)
 if side%2:
  # Central columns follow a shallow vault. Vertical tangent steepens toward its ends.
  z=26.89-1.051*r*r-14.789*(.657*(r*t)**2+.343*(r*t)**4)
 else:z=23.514-7.082*r*r-5.448*(r*t)**2
 return u,v,z+dh
def znode(b,p,r=.128,m='spaceChord'):
 b.sphere(*p,r,r,r,m,8,4)
def vaults():
 palette0()
 rec.chapter('四瓣曲面屋盖','SHELL AND SPACE FRAME',Q.xyz(0,0,16),116,29,-113,68,8,.172)
 for k in range(4):
  b=Mesh()
  cols=72;rows=64
  ch='ribChampagne' if k%2 else 'ribIvory'
  def pnt(t,r,dh=0):return canopy(t,r,k,dh)
  v0=len(b.v);b.v.append(pnt(0,0))
  for j in range(rows):
   r=(j+1)/rows
   for i in range(cols+1):
    b.v.append(pnt(i/cols*2-1,r))
    if not i:continue
    n=len(b.v)-1
    if j:b.face((n-cols-2,n-1,n,n-cols-1),ch,True)
    else:b.face((0,n-1,n),ch,True)
  if k%2:
   # Rolled standing seams, running parallel to the prominent curved eaves.
   for j in range(1,65):
    r=j/64.
    spline=[pnt(t,r,.027)for t in np.linspace(-1,1,max(5,2*j//3+1))]
    for a,c in zip(spline,spline[1:]):
     b.beam(a,c,.056,'roofShadow',.071)
     b.beam((a[0],a[1],a[2]+.037),(c[0],c[1],c[2]+.037),.063,'ribChampagne',.016)
  else:
   for i in range(-49,50):
    u=i/50
    spline=[pnt(u/r,r,.027)for r in np.linspace(max(.001,abs(u)),1,max(4,30-abs(i)//2))]
    for a,c in zip(spline,spline[1:]):b.beam(a,c,.04,'ribChampagne',.063)
   for dr in [-1,1]:
    side=(k+dr)%4
    def low(r):return pnt(dr,r,.107)
    def high(r):return canopy(-dr,r,side,.065)
    lo=[low(j/25)for j in range(26)]
    hi=[high(j/25)for j in range(26)]
    for s1 in range(25):
     p,q,u,v=lo[s1],lo[s1+1],hi[s1],hi[s1+1]
     b.poly((p,q,v,u),'clerestory')
     b.beam(p,q,.421,'trimWhite',.273)
     b.beam(u,v,.434,'trimWhite',.316)
     b.beam(p,u,.23,'trimWhite',.252)
     if s1 in [6,13,19]:
      x=mid(p,u,.532);y=mid(q,v,.532)
      b.beam(x,y,.261,'white',.117)
      b.poly((x,y,mid(y,q,.78),mid(x,p,.78)),'baglass')
      b.beam(x,mid(x,p,.78),.25,'white',.11)
      b.beam(y,mid(y,q,.78),.25,'white',.11)
    b.beam(lo[-1],hi[-1],.45,'white')
  pts=[pnt(t,1,.053)for t in np.linspace(-1,1,73)]
  for p,q in zip(pts,pts[1:]):
   b.beam(p,q,.364,'trimWhite',.183)
   b.beam((p[0],p[1],p[2]-.275),(q[0],q[1],q[2]-.275),.351,'ribChampagne',.447)
  send(b,['西瓣 · 直立锁边金属板','南瓣 · 横向弧肋','东瓣 · 对角采光带','北瓣 · 主入口拱面'][k],
       ['给西侧低拱逐条铺设直立锁边板','沿南侧高拱的曲率架设横肋','接合东侧并闭合四条采光带','沿北入口大弧安装金属收边'][k],t=8)
  b=Mesh()
  def tread(t,h,inv): 
   x,y,z=pnt(t,1,h)
   return x*inv,y*inv,z
  for i in range(24):
   a=i/12-1;c=(i+1)/12-1;mid0=.5*(a+c)
   for inv in [.993,.952]:
    p=tread(a,-.481,inv);q=tread(c,-.481,inv)
    b.tube(p,q,.083,'spaceChord',9);znode(b,p)
    root=tread(mid0,-2.114,.957)
    for u in (p,q):b.tube(u,root,.05,'spaceChord',7)
    if inv==.993:
     b.tube(p,tread(a,-.481,.952),.042,'spaceChord',7)
     if i+1<24:
      b.tube(root,tread(mid0+1/12,-2.114,.957),.069,'spaceChord',9)
     znode(b,root,.167)
   if k%2:
    p=tread(a,-.163,.946);q=tread(c,-.163,.946)
    b.poly([p,q,tread(c,-.517,.988),tread(a,-.517,.988)],'ribIvory')
   if i%2==1 and k==3:
    u,v,w=tread(a,.031,.997);b.cyl(u,v,w,.072,.304,'frame')
    j=len(b.v);b.block(u,v,w+.203,.467,.332,.278,'braceBase')
    b.block(u-.244,v,w+.228,.027,.277,.218,'enamel');tilted(b,j,(u,v,w+.23),'Y',-.304)
  for i in range(25):
   a=i/12-1
   x,y,z=tread(a,-.79,.925)
   if i==0 or i==24:
    b.cyl(x,y,DECK,1.081,z-DECK,'wallIvory',20,.68)
   b.cyl(x,y,DECK,.047,z-DECK,'hallMullion',7)
   b.tube((x,y,z-.044),tread(a,-.45,.952),.094,'trimWhite',8)
   if not i:old=(x,y,z);continue
   px,py,pz=old
   b.poly([(px,py,DECK),(x,y,DECK),(x,y,z),(px,py,pz)],'archClear')
   b.beam((px,py,pz),(x,y,z),.169,'hallFrame',.174)
   for h in np.arange(DECK+1.74,max(z,pz),1.747):
    if h>=max(z,pz)-.012:continue
    f1=0 if pz>=h else(h-pz)/(z-pz)
    f2=1 if z>=h else(h-pz)/(z-pz)
    u=mid((px,py,h),(x,y,h),max(f1,0));v=mid((px,py,h),(x,y,h),min(f2,1))
    b.beam(u,v,.067,'hallMullion',.055)
   old=x,y,z
  send(b,['西侧','南侧','东侧','北侧'][k]+' · 玻璃拱廊与三角桁架','沿第 %d 片拱沿安装钢球节点、三角桁架和玻璃'%(k+1),t=7)
 rec.take('复核四个支点和屋脊玻璃的接缝',8,True,True)

def annex():
 palette0()
 rec.chapter('游泳馆和球类训练馆','THE POOL AND TRAINING HALL',P.xyz(0,0,7.636),149,28,-152,-68,7,.227)
 # The street-facing gable has five masonry panels. Its high edge is
 # on the south, above the V props, with the elevated side wall in glass.
 def height(x,y):
  u=(x+1.49)/53.461;t=(y+22.401)/44.802
  return 18.03+6.023*(1-u*u)-7.196*t-.626*(2*t-1)**2
 def roof(x,y,dz=0):return x,y,height(x,y)+dz
 b=Mesh()
 b.block(0,0,-.489,98.61,39.965,6.818,'wallGrey')
 b.block(0,0,6.279,98.23,39.31,1.65,'smoked',top='darkroof')
 for d in [-1,1]:
  x=d*49.45
  for j in range(5):
   u,v=-20.24+j*8.096,-20.24+(j+1)*8.096
   z1=height(x,u)-5.772;z2=height(x,v)-5.772
   b.poly([(x,u,.014),(x,v,.014),(x,v,z2),(x,u,z1)],'wallGrey')
   for l in np.arange(.711,max(z1,z2),.332):
    if l>=min(z1,z2):break
    b.beam((x+d*.002,u,l),(x+d*.002,v,l),.006,'stone',.014)
   for i in range(6):
    y=u+(i+.5)*(v-u)/6
    b.beam((x+d*.002,y,.827),(x+d*.002,y,height(x,y)-5.784),.011,'stone',.013)
   for i in range(4):
    lo=u+i*(v-u)/4;hi=lo+(v-u)/4
    b.poly([roof(x,lo,-5.772),roof(x,hi,-5.772),roof(x,hi,-2.206),roof(x,lo,-2.206)],'baglass2')
    b.beam(roof(x,lo,-5.708),roof(x,lo,-2.201),.087,'hallFrame')
    for dz in [-5.644,-3.842,-2.248]:b.beam(roof(x,lo,dz),roof(x,hi,dz),.113,'hallFrame')
  for j in range(6):
   y=-20.24+j*8.096
   z=height(x,y)-5.74
   b.block(x+d*.19,y,-.037,.685,1.117,z+.09,'wallIvory')
   for sign0 in [-1,1]:
    b.block(x+d*.19,y+sign0*.748,.378,.592,.31,z-.367,'hallMullion')
   b.block(x+d*.248,y,z-.209,.612,.697,.345,'braceBase')
   for dy in [-2.122,2.122]:
    if abs(y+dy)>22.4:continue
    b.tube((x+d*.274,y,z+.038),roof(x+d*1.33,y+dy,-1.781),.086,'white',9)
    b.tube((x+d*.223,y,z+.071),roof(x+d*3.836,y+dy,-.46),.079,'spaceChord',8)
    b.tube(roof(x+d*1.33,y+dy,-1.781),roof(x+d*3.836,y+dy,-.46),.052,'spaceChord',7)
  b.block(x+d*.034,0,-.12,.471,40.925,.763,'concrete',top='silver')
 send(b,'副馆 · 短立面和斜撑','按体育场东侧的照片连接五个实墙开间和白色斜撑',P)
 b=Mesh()
 for d in [-1,1]:
  y=d*20.049
  b.block(0,y,-.187,98.89,.28,5.079,'wallGrey')
  gridwall(b,0,y+d*.211,1.071,97.121,2.87,71,2,0 if d<0 else pi,'silver','steelglass',.082)
  for j in range(26):
   x=-49.451+j*98.902/26;xx=x+98.902/26
   z=height(x,y)-6.701;zz=height(xx,y)-6.701
   if min(z,zz)>5.13:
    b.poly([(x,y,4.858),(xx,y,4.858),(xx,y,zz),(x,y,z)],'wallGrey')
   for k in range(2):
    u=x+k*(xx-x)/2;v=u+(xx-x)/2
    b.poly([roof(u,y,-6.743),roof(v,y,-6.743),roof(v,y,-2.132),roof(u,y,-2.132)],'baglass')
    for dz in [-6.7,-5.19,-3.66,-2.16]:
     b.beam(roof(u,y,dz),roof(v,y,dz),.107,'hallFrame')
    b.beam(roof(u,y,-6.719),roof(u,y,-2.22),.107,'hallFrame')
   if not j%2:
    b.block(x,y+d*.222,-.115,.613,.746,z+.192,'wallIvory')
    b.tube((x,y+d*.35,z),roof(x,y+d*2.249,-.311),.091,'white',10)
    for sign0 in [-1,1]:
     if abs(x+sign0*3.35)>53.472:continue
     b.tube((x,y+d*.364,z),roof(x+sign0*3.35,y+d*.766,-2.12),.071,'white',9)
  for x in [-29.816,28.12]:
   gridwall(b,x,y+d*.563,.388,4.743,3.481,4,1,0 if d<0 else pi,'enamel','smoked',.097)
   steps(b,x,y+d*1.647,.032,5.12,.925,.359,3,'grey',pi if d>0 else 0)
   b.block(x,y+d*.948,3.826,5.949,2.041,.192,'white')
 send(b,'副馆 · 两侧高窗','沿屋面折线连续布置高侧窗和承重墙带',P)
 b=Mesh()
 corners=[(-53.481,-22.41),(53.481,-22.41),(53.481,22.41),(-53.481,22.41)]
 for p,q in zip(corners,corners[1:]+corners[:1]):
  dx,dy=q[0]-p[0],q[1]-p[1];L=hypot(dx,dy)
  def e(t,d=0,h=0):
   x,y=mid(p,q,t);return roof(x-d*dy/L,y+d*dx/L,h)
  n=round(L/2.12)
  for j in range(n):
   u=j/n;v=(j+1)/n;w=(u+v)/2
   b.poly([e(u,3.417,-2.211),e(v,3.417,-2.211),e(v,3.417,-.199),e(u,3.417,-.199)],'braceBase')
   for h,d in [(-.19,.03),(-.336,2.08),(-2.19,2.104)]:
    b.tube(e(u,d,h),e(v,d,h),.067,'spaceChord',7)
   pt=e(w,2.104,-2.19)
   znode(b,pt,.107)
   for t in [u,v]:
    for d in [.03,2.08]:b.tube(pt,e(t,d,-.211),.037,'spaceChord',6)
   b.beam(e(u,0,-.098),e(v,0,-.098),.24,'silver',.305)
   b.poly([e(u),e(v),e(v,3.426,-.207),e(u,3.426,-.207)],'ribIvory')
   b.beam(e(u,3.42,-2.213),e(v,3.42,-2.213),.123,'white',.231)
   b.beam(e(u,3.42,-2.213),e(u,3.42,-.21),.118,'braceBase')
 send(b,'副馆 · 连续桁架','沿四周悬臂檐口连接实腹梁和通长钢管桁架',P)
 b=Mesh()
 for j in range(80):
  y=-22.41+44.82*j/80.;yy=-22.41+44.82*(j+1)/80
  for i in range(54):
   x=-53.481+106.962*i/54;xx=x+106.962/54
   mat='zenithGlass' if i in range(25,49) and j%9 in (3,4) and j>7 and j<73 else 'ribChampagne' if i<19 else 'ribIvory'
   b.poly([roof(x,y),roof(xx,y),roof(xx,yy),roof(x,yy)],mat)
   b.beam(roof(x,y,.032),roof(xx,y,.032),.052,'ribChampagne',.074)
   if i in [9,19,25,32,38,48]:
    b.beam(roof(x,y,.068),roof(x,yy,.068),.226 if i==19 else .134,'silver',.124)
    if i==19:b.beam(roof(x+.34,y,.068),roof(x+.34,yy,.068),.182,'inox',.12)
 send(b,'副馆 · 带形天窗与曲面金属板','分出训练馆与游泳馆两个跨段，按航拍加入平行采光条',P,8)
 rec.take('核对比赛馆和副馆的屋顶交接',8,True,True)
def shellroof():
 lower();vaults();annex()
