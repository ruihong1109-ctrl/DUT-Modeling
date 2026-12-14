"""An architectural reconstruction of the teaching hall, from the school tour
photographs. Only the basin has published dimensions. The shell, structural
members, fittings and painted surfaces use relative sizes estimated in the views.
The scene is shown at rest."""
from eastwing import *
from finishes import aggregate
from shapely import affinity
from collections import Counter
F=tank_frame
BAY=5.926
length=15*BAY
Y0=-length
deck=.474
surf=.106
ceiling=8.698
group=J+'/船模拖曳水池'
source='https://naoe.dlut.edu.cn/info/2021/14111.htm'
source2='https://naoe.dlut.edu.cn/info/1671/15571.htm'
def swatch():
 swatches()
 if 'poolBlue' in mats:return
 for k,c,metal,r in [
 ('poolBlue','598bae',.272,.349),('poolTrim','365b75',.317,.404),
 ('poolIbis','cd5244',.293,.358),('poolWhite','efeee8',.052,.484),
 ('poolWarm','d8d9d4',.038,.518),('poolGlass','6c8798',.454,.114),
 ('poolBrass','e09e31',.269,.339),('poolGold','f1b642',.231,.285),
 ('poolYellow','dfa34e',.168,.253),('poolSteel','8a9da5',.581,.249),
 ('poolRail','793e33',.423,.314),('poolDark','323737',.477,.421),
 ('poolBase','87979a',.237,.473),('poolSupport','657782',.244,.403),
 ('poolWorn','768589',.471,.195),('poolDrive','bc3529',.319,.358),
 ('poolCord','1c292c',.221,.356),('poolCloud','9fc1c8',.132,.163),
 ('poolSheen','b2b6b0',.212,.247),('poolBlack','2e3b44',.414,.172),
 ('poolStone','696e70',.067,.455),('poolSeal','363c41',.119,.554),
 ('poolPrimer','a5a8a8',.074,.451)]:
  material(k,c,r,metal,0,.161,3.557,.00124)
 aggregate('poolGranite','b9bdba','7e817e',.366)
 aggregate('poolCoping','bdc2c0','969997',.302)
 material('poolLED','dcefff',.22,.091,8.841)
 material('poolBright','e1f1fb',.117,.126,24.323)
 # Single layer window pane, tint and non-shadowing translucent clerestory.
 for i in range(2):
  m=material('poolGlaze'+str(i),'bfcdd1',.174 if i else .101,.264)
  nt=m.node_tree;p0=nt.nodes['Principled BSDF'];out=nt.nodes['Material Output']
  out.location=(656,144)
  tr=nt.nodes.new('ShaderNodeBsdfTransparent');tr.location=(33,434);tr.inputs[0].default_value=(.923,.957,.986,1.)
  m1=nt.nodes.new('ShaderNodeMixShader');m1.location=(384,170)
  m1.inputs[0].default_value=.074+i*.081
  nt.links.new(tr.outputs[0],m1.inputs[1]);nt.links.new(p0.outputs[0],m1.inputs[2]);nt.links.new(m1.outputs[0],out.inputs[0])
  m.diffuse_color=(.142,.231,.337,1.)
 m=material('poolCalm','17504a',.052,.343)
 n=m.node_tree.nodes;wire=m.node_tree.links.new;p0=n['Principled BSDF']
 p0.inputs['IOR'].default_value=1.333;p0.inputs['Coat Weight'].default_value=.391
 p0.inputs['Coat Roughness'].default_value=.046
 tc=n.new('ShaderNodeTexCoord');tc.location=(-1001,227)
 t=n.new('ShaderNodeVectorMath');t.operation='MULTIPLY';t.location=(-798,221);t.inputs[1].default_value=(.377,1.,1.)
 wire(tc.outputs['Object'],t.inputs[0])
 no=n.new('ShaderNodeTexNoise');no.noise_dimensions='4D';no.location=(-594,210)
 no.inputs['Scale'].default_value=3.229;no.inputs['Detail'].default_value=2.48
 no.inputs['Roughness'].default_value=.534;wire(t.outputs[0],no.inputs[0])
 b=n.new('ShaderNodeBump');b.location=(-244,214);b.inputs['Strength'].default_value=.311;b.inputs['Distance'].default_value=.00561
 wire(no.outputs[0],b.inputs['Height']);wire(b.outputs[0],p0.inputs['Normal'])
 for idx,v in [(1,.0),(720,.573),(1440,.0),(2160,-.573),(2880,.0)]:
  no.inputs['W'].default_value=v;no.inputs['W'].keyframe_insert('default_value',frame=idx)
def emit(b,name,action,seconds=6,groupname=group,metadata=None,last=False):
 ob=F.put(b,'船池 · '+name,groupname,info=metadata)
 rec.take(action,seconds,last,last)
 return ob
def shotview(t):
 return (F.xyz(-1.016+t*1.537,-66.1+t*8.302,1.609+t*1.651),F.xyz(.785,-33.+7*t,3.463+t*1.212),19.436-1.015*t)
def civil():
 rec.chapter('船模拖曳水池','THE TOWING TANK',F.xyz(0,0,3.),213,38,-23,35,5,.212)
 b=Mesh()
 shaft=box(-3.5,-80.,3.5,80.)
 b.extrude(box(-3.802,-80.308,3.802,80.308),surf-4.357,.357,'poolBase')
 b.extrude(box(-3.842,-80.368,3.842,80.368)-shaft,surf-4.011,4.+deck-surf-.024,'poolStone','poolCoping')
 b.extrude(box(-7.91,-length-.184,7.91,length+.184)-shaft,-.579,deck+.53,'poolPrimer')
 b.extrude(shaft,surf-.025,.025,'poolDark','poolCalm')
 md=info(E4,'水池长160米，横向净宽7米，深4米。池壁厚度、起重梁与屋架间距按照片比例。')
 md.update({'池体尺寸资料':source2,'室内参考':source,'池面长':160.,'池面宽':7.,'池深':4.})
 emit(b,'池体和水面','按学院公开尺寸留出长 160 米、宽 7 米、深 4 米的水池',9,metadata=md)
 b=Mesh()
 # These blocks form the cut edge at the waterline. The assembly is open to
 # overhead daylight and has two wide maintenance walkways.
 for sg in [-1,1]:
  for i in range(160):
   y=i-79.5
   b.block(sg*3.741,y,deck-.136,.513,.996,.136,'poolGranite',top='poolCoping')
   b.block(sg*3.498,y,deck-.062,.053,.996,.065,'poolCoping')
  for i in range(-89,89,2):
   b.block(sg*5.997,i+1,deck-.092,4.011,1.993,.091,'poolGranite')
  for j in range(9):
   b.block(j*.889-3.556,sg*(80.+(length-80.)*.5),deck-.113,.882,length-80.-.002,.113,'poolGranite',top='poolCoping')
  b.block(0.,sg*80.137,deck-.054,7.108,.281,.055,'poolCoping')
 emit(b,'石材压顶与检修道','用独立的水磨石压顶包住池壁，留出两侧检修道')
 b=Mesh();r=Random(61523)
 # Annex on the western side is visible from the Haihan entrance.
 shell=orient(affinity.rotate(translate(bldg[E4][0],-F.x,-F.y),-F.a,(0,0),use_radians=True),1.)
 service=(shell&box(-20,-49.965,-7.731,89.113)).buffer(0)
 shoulder=shell&box(-20,-89.521,-7.764,-49.976)
 for p0 in [service,shoulder]:
  lowwall(b,p0,0.,4.264,'poolWhite','ridgeGrey')
 for i in range(22):
  y=-46.683+i*6.273
  x=-14.685+.01128*(y+50.)
  if y<56.1:continue
  st=len(b.v)
  gwindow(b,r,0.,1.362,3.826,1.716,5,-.167,True)
  b.block(2.813,-.119,.306,.351,.372,3.964,'labSill')
  place(b,st,x,y,0.,-pi/2-.0113)
 b.block(-10.291,89.243,.017,5.649,.496,4.521,'matC')
 for x in [-11.933,-9.684]:
  if x<-11:leaf_door(b,x,89.611,.113,1.763,2.566,pi,side='silver',panel='smoked')
  else:win(b,x,89.537,1.357,1.746,1.633,'shipWin4','iron',pi)
 emit(b,'西侧低跨与回廊','衔接长池外的辅助房，北端回廊面对海涵楼')
 b=Mesh()
 for sg in [-1,1]:
  b.block(0,sg*length,.039,15.914,.373,ceiling-.04,'poolWhite')
  b.poly([(-7.968,sg*length,ceiling-.042),(7.968,sg*length,ceiling-.042),(0.,sg*length,ceiling+1.66)][::-sg],'poolWhite')
  for k in [-2,0,2]:
   b.block(k*2.416,sg*(length-.183),deck,3.966,.331,2.818,'poolSupport')
   leaf_door(b,k*2.416,sg*(length-.396),deck,3.719,2.621,0 if sg==1 else pi,side='palealum',panel='poolGlass')
   b.block(k*2.416,sg*(length-.427),3.631,1.224,.102,.082,'poolLED')
  if sg>0:
   for x in [-5.412,-2.718,.0,2.718,5.412]:
    win(b,x,length+.195,5.764,2.216,1.391,'shipWin2','hhWhite',pi)
    b.block(x,length+.203,1.283,2.417,.231,2.917,'matA')
    win(b,x,length+.332,1.431,2.046,2.138,'shipWin1','hhBlack',pi)
   b.block(0.,length+.313,4.323,15.992,.578,.336,'poolWarm')
  b.block(0.,sg*(length-.272),5.896,15.65,.181,.231,'poolBlue')
 emit(b,'池厅山墙','关闭端墙，预留上层采光和尽端检修门')
def windowcells(b,z,h,active,low=False):
 n=2;span=BAY;openw=2.197
 for j in range(n):
  x=(j-.5)*2.67
  if not active:
   b.block(x,0.,z,openw+.04,.331,h,'poolWhite')
   continue
  # Slot: no opaque backing behind the glass.
  b.block(x,0.,z+.041,openw-.027,.014,h-.064,'poolGlaze1'if low else 'poolGlaze0')
  m='poolBlack'
  for v in [0.,h-.071]:b.block(x,-.008,z+v,openw+.015,.118,.071,m)
  for v in range(4):b.block(x+(v-1.5)*openw*.3263,-.007,z,.059,.126,h,m)
  if low:b.block(x,-.009,z+1.643,openw-.018,.127,.062,m)
  b.block(x,-.018,z-.059,openw+.229,.464,.068,'poolPrimer')
 for x,w in [(-2.694,.526),(0,.478),(2.694,.526)]:b.block(x,0.,z,w+.026,.332,h,'poolWhite')
def clerestory():
 b=Mesh()
 for i in range(30):
  y=(i-14.5)*BAY
  for sg in (-1,1):
   start=len(b.v)
   windowcells(b,1.247,2.149,(sg==1 or i>=26),True)
   windowcells(b,5.184,1.011,True)
   windowcells(b,6.704,1.052,True)
   for z,top in [(-.082,1.247),(3.396,5.184),(6.195,6.704),(7.756,ceiling+.113)]:
    b.block(.0,0.,z,BAY,.332,top-z,'poolWhite')
   if i%2==0:
    drainpipe(b,2.781,-.329,.102,8.746,False)
    b.block(2.781,-.236,8.627,.403,.422,.253,'labFin')
   b.block(0.,-.217,8.583,BAY+.001,.267,.175,'poolWarm',top='tin')
   b.block(0.,-.147,.161,BAY,.198,.559,'poolPrimer')
   b.block(0.,.398,4.314,1.47,.236,.12,'poolWhite')
   b.block(0.,.512,4.322,1.376,.086,.072,'poolLED')
   b.block(0.,.293,3.904,BAY,.08,.05,'silver')
   place(b,start,sg*7.815,y,0.,sg*pi/2)
 emit(b,'通透高窗','对照学院参观照片，在两侧排出上下两行三分格高窗',8)
 b=Mesh()
 for sg in (-1,1):
  a=-sg*atan2(1.624,7.99)
  start=len(b.v)
  w=hypot(8.276,1.682)
  b.block(0.,0.,-.191,w,2*length+.647,.191,'poolWarm',top='ridgeGrey')
  for k in range(10):
   x=(k-4.5)*w/10
   b.block(x,0.,-.333,.118,2*length-.14,.241,'poolWhite')
   b.block(x,0.,-.008,.063,2*length+.67,.041,'labFin')
  for i in range(61):b.block(0.,(i-30)*BAY*.5,-.26,w,.067,.092,'poolWhite')
  # local X rotates around Y. The right-hand half descends toward the eave.
  tilted(b,start,(0.,0.,0.),'Y',-a)
  place(b,start,sg*4.101,0.,ceiling+.883)
 b.block(0.,0.,ceiling+1.694,.274,2*length+.733,.183,'labFin')
 emit(b,'金属屋面及檩条','沿屋脊分坡，沿纵向加檩条、压条和边沟')
def portals():
 rec.chapter('水池上空的蓝色门架','THE HIGH ROOF',F.xyz(0.,-48.,5.51),22.73,32,-87,27,5,.167)
 rec.view=shotview
 b=Mesh()
 for k in range(31):
  y=(k-15)*BAY
  # A widened knee on each portal. Flanges close the welded edges.
  for sg in (-1,1):
   prof=[(sg*x,z)for x,z in [(7.621,.44),(7.621,8.498),(0.,9.998),(0.,9.406),(5.992,8.179),(6.942,7.259),(6.942,.44)]]
   solid_xz(b,Polygon(prof),y-.2075,.415,'poolBlue')
   b.block(sg*7.251,y,.396,.914,.846,.289,'poolTrim')
   b.block(sg*7.263,y,3.891,.825,.499,.072,'poolSteel')
   for a in (-1,1):
    for v in [-1,1]:
     x=sg*7.231+.34*a;b.cyl(x,y+v*.294,.66,.031,.085,'poolSteel',6)
   b.beam((sg*7.673,y,8.529),(.0,y,10.053),.537,'poolBlue',.126)
   b.beam((.0,y,9.438),(sg*5.997,y,8.206),.51,'poolBlue',.089)
   b.beam((sg*5.997,y,8.206),(sg*6.963,y,7.303),.5,'poolBlue',.121)
   b.block(sg*6.952,y,.467,.096,.504,6.861,'poolBlue')
   for h0 in [3.941,7.344]:b.block(sg*7.249,y,h0,.729,.663,.07,'poolTrim')
   if k in (3,11,19,27):
    for f in (0,1):
     p=(sg*7.421,y+f*BAY,.621);p2=(sg*7.421,y+(1-f)*BAY,8.243)
     b.beam(p,p2,.088,'poolBrass',.13)
  if k%4==0 and k<30:
   for f in [0,1]:
    for sg in [-1,1]:
     b.beam((sg*.13,y+BAY*f,9.572),(sg*6.818,y+BAY*(1-f),8.28),.049,'poolWhite',.071)
  if 0<k<30:
   # Steel frame numbers as seen along both inside faces.
   for sg in [-1,1]:tight_text(b,str(k),sg*6.896,y,5.337,.247 if k<10 else .334,.32,'poolGold',.012,-sg*pi/2)
   b.cyl(0.,y,8.866,.024,.626,'poolCord',6)
   b.cyl(0.,y,8.842,.112,.145,'poolSupport',11)
   b.cyl(0.,y,8.781,.239,.121,'poolWhite',19,.117)
   b.cyl(0.,y,8.763,.233,.022,'poolBright',19)
   for u in (-1,1):b.block(.471*u,y,9.448,.256,.363,.039,'poolBlack')
 emit(b,'蓝色排架与高处照明','按照片比例放出蓝色门架，加宽柱顶转折并支承屋面')


def trough():
 # Floor rails and guards continue past both pool ends. The steel cap is
 # raised seventeen centimetres from the adjacent walkway.
 b=Mesh()
 for sg in (-1,1):
  x=sg*3.791
  for w,h,z,m in [(.154,.037,0.,'poolRail'),(.052,.128,.034,'poolRail'),(.113,.039,.151,'poolSteel'),(.047,.009,.187,'poolWorn')]:
   b.block(x,0.,deck+z,w,169.543,h,m)
  b.block(sg*4.134,.0,deck+.001,.018,168.721,.008,'poolYellow')
  b.block(sg*6.442,.0,deck+.001,.049,168.721,.008,'poolYellow')
  for i in range(193):
   y=(i-96)*.877
   b.block(x,y,deck,.281,.233,.034,'poolSupport')
   b.block(sg*3.945,y,deck-.018,.129,.103,.102,'poolSeal')
   for x0 in [x-.114,x+.114]:
    b.cyl(x0,y,deck+.028,.02,.036,'poolSteel',6)
   b.block(sg*3.589,y,deck,.14,.184,.111,'poolBase')
   b.block(sg*3.589,y,deck+.107,.149,.077,.013,'poolSeal')
   if i%8==0:
    b.block(sg*3.486,y,deck-.248,.04,.176,.231,'poolCloud')
    for l in range(5):b.block(sg*3.463,y+.024,deck-.214+l*.041,.01,.08,.016,'poolIbis' if l%2==0 else 'poolBlack')
  for k in [1,3,8,13,18,23,27]:
   y=(k-15)*BAY
   for j in [0,1]:
    x=sg*(6.004+.229*j)
    b.block(x,y,deck,.212,.312,.194,'poolBlack')
    b.cyl(x,y,deck+.173,.074,.892,'poolDrive',9)
    b.cyl(x,y,deck+1.044,.062,.039,'poolSteel',8,.022)
   b.block(sg*6.514,y,deck,.187,.288,.871,'poolWarm')
  for sg2 in (-1,1):
   b.block(sg*3.798,sg2*84.497,deck,.315,.399,.422,'poolDrive')
   b.block(sg*3.798,sg2*84.286,deck+.198,.285,.091,.242,'poolCord')
 # Low strip lights, cable trays and radiators below the sills.
 for j in range(-14,15):
  y=BAY*(j-.5)
  for sg in (-1,1):
   for z0 in [1.012,.714]:
    b.tube((sg*7.396,y-2.973,z0),(sg*7.396,y+2.973,z0),.037,'poolWarm',8)
   if j%2==0:
    x=7.41*sg
    b.block(x,y,.571,.221,2.71,.6,'poolPrimer')
    for i in range(31):
     b.block(x-.094*sg,y+(i-15)*.086,.571,.143,.033,.602,'poolWarm')
    for a in [-1,1]:b.block(x+.151*sg,y+1.16*a,.647,.192,.031,.421,'poolSteel')
   if j%2:
    b.block(7.541*sg,y+.146,2.692,.24,.39,.558,'poolWhite')
    b.block(7.408*sg,y+.146,2.919,.034,.287,.066,'poolSupport')
    b.cyl(7.441*sg,y+.126,3.212,.017,.687,'poolCord',7)
  if j%2==0:
   for sg in [-1,1]:
    a=-sg*pi/2;x=sg*7.01;y1=y-.733
    b.block(x,y1,.473,.122,.122,.674,'poolSteel')
    b.block(x,y1,.859,.175,.334,.42,'poolYellow')
    for d in [-.069,.069]:b.tube((x-.051*sg,y1+d,1.058),(x-.113*sg,y1+d,1.058),.038,'poolDrive'if d>.0 else 'greenblue',9)
 emit(b,'平行导轨与岸壁','按池边照片铺上两条钢轨，增加测尺、预埋座、暖气和挡块')
def ilg(b,x,y,z,L,w,h,m,vert=False):
 s0=len(b.v)
 b.block(.0,.0,z-h*.5,L,w,.035,m)
 b.block(.0,.0,z+h*.5-.035,L,w,.035,m)
 b.block(.0,.0,z-h*.5+.026,L,.036,h-.05,m)
 place(b,s0,x,y,.0,pi/2 if vert else 0.)
def hoist():
 b=Mesh()
 for sg in [-1,1]:
  x=sg*5.368
  # Bridge crane rails over the short near section and braced supports.
  ilg(b,x,-56.3,7.476,64.,.315,.354,'poolBrass',True)
  for i in range(12):
   y=(i-15)*BAY
   if y<-88.4:continue
   b.block(x,y,7.624,.289,.228,.648,'poolBrass')
   b.block(x,y,8.131,.448,.453,.067,'poolTrim')
   b.beam((sg*5.28,y,7.73),(sg*5.984,y,8.162),.081,'poolGold')
   for u in [-.149,.149]:
    b.cyl(x+u,y,8.111,.027,.093,'poolSteel',7)
  b.block(x,-24.471,7.295,.326,.104,.521,'poolDrive')
  b.block(x,-88.167,7.295,.326,.104,.521,'poolDrive')
  for j in [-1,1]:
   xw=sg*7.226
   y=-13.5*BAY+j*.05
   b.beam((xw,y-j*2.861,1.037),(xw,y+j*2.861,7.42),.124,'poolBrass')
 # Beam and small red trolley in the winter excursion photos.
 for j,(y,u)in enumerate([(-52.363,-2.632),(-78.119,2.904)]):
  for sg in [-1,1]:
   x=sg*5.368
   b.block(x,y,6.788,.302,1.426,.471,'poolGold')
   b.block(x,y,6.705,.331,.715,.128,'poolBrass')
   for dx in [-.218,.218]:
    for dy in [-.467,.467]:
     b.block(x+dx,y+dy,7.124,.068,.33,.412,'poolBrass')
     b.tube((x+dx,y+dy,7.454),(x+dx*.413,y+dy,7.454),.122,'poolBlack',14)
     b.tube((x+dx*1.198,y+dy,7.454),(x+dx*.488,y+dy,7.454),.041,'silver',8)
  ilg(b,0.,y,6.558,11.323,.432,.509,'poolGold')
  b.block(0.,y-.213,6.371,10.713,.038,.38,'poolBrass')
  for c in (-1,1):b.beam((4.811*c,y,6.679),(5.32*c,y,7.126),.217,'poolGold')
  b.block(u,y,6.274,.811,.591,.211,'poolBrass')
  for d in [-.327,.327]:
   b.block(u+d,y,6.031,.121,.591,.426,'poolSteel')
   for sg in (-1,1):
    b.tube((u+d,y+.073*sg,6.464),(u+d,y+.323*sg,6.464),.102,'poolDark',13)
    b.tube((u+d,y+.331*sg,6.464),(u+d,y+.246*sg,6.464),.047,'poolGold',8)
  b.tube((u-.518,y,6.07),(u+.531,y,6.07),.219,'poolDrive',17)
  for c in [-1,1]:
   for t in [.239,.427,.511]:
    b.tube((u+c*t,y,6.07),(u+c*(t+.031),y,6.07),.234,'poolIbis',17)
   b.cyl(u+.091*c,y,5.084,.008,.938,'poolCord',6)
  b.tube((u,y-.047,5.072),(u,y+.063,5.072),.112,'poolDrive',14)
  b.cyl(u,y,4.912,.047,.115,'poolSteel',7)
  b.rail([(u+.109+.109*cos(t),y,4.877+.116*sin(t))for t in np.linspace(pi,2.12*pi,14)],.023,'poolDark',7)
  b.rail([(u-.088-.451*sin(pi*t),y-.087,6.166-t*.222-.821*sin(pi*t))for t in np.linspace(0,1,25)],.011,'poolCord',7)
 for sg in (-1,1):
  for j in range(4):b.tube((sg*5.563,-88.261,7.371+j*.054),(sg*5.563,-24.396,7.371+j*.054),.014,'poolDrive'if j%2 else 'poolDark',7)
  for h in [.964,8.04]:
   b.tube((sg*6.942,-88.261,h),(sg*6.942,88.261,h),.026,'poolWarm',7)
 emit(b,'上方的黄色横梁','参考水池内部的对角视图，吊起横梁、小车和卷筒',7)
def lifebuoy(b,x,y,z,sg):
 for a in range(48):
  u,v=a*tau/48,(a+1)*tau/48
  r=.331
  b.tube((x,y+r*cos(u),z+r*sin(u)),(x,y+r*cos(v),z+r*sin(v)),.064,'poolIbis'if a%12<9 else 'poolWhite',9)
 b.cyl(x+sg*.076,y,deck-.02,.042,z-deck+.21,'poolSteel',8)
 b.block(x+sg*.076,y,deck,.236,.272,.046,'poolDark')
 b.block(x+sg*.052,y,z+.231,.116,.452,.038,'poolSteel')
def carriage():
 b=Mesh()
 # The instrument platform is at rest. Two longitudinal walkways straddle
 # the water with handrails, red lifebuoys and a glazed observation cab.
 y=35.487
 for i in (-1,1):
  x=i*3.799
  b.block(x,y,.901,.951,4.237,.337,'poolSupport')
  for sg in (-1,1):
   y0=y+sg*1.677
   b.block(x,y0,.839,.441,.919,.318,'poolSteel')
   for q in (-.15,.15):
    b.tube((x+q,y0,.893),(x+q*.319,y0,.893),.228,'poolBlack',18)
    b.tube((x+q*1.14,y0,.893),(x+q*.42,y0,.893),.124,'poolSupport',12)
   b.block(x,y0,.707,.514,.329,.373,'poolTrim')
  b.block(x,y,1.211,.745,4.237,.154,'poolBlue')
  for y1 in np.linspace(y-2.021,y+2.021,6):b.cyl(i*4.179,y1,1.319,.027,1.131,'poolBrass',8)
  for c in (-1,1):
   b.tube((i*4.179,y-2.021,2.115+c*.329),(i*4.179,y+2.021,2.115+c*.329),.026,'poolBrass',9)
  lifebuoy(b,i*4.626,y-3.928,1.713,i)
  lifebuoy(b,i*4.626,-69.731,1.713,i)
 for x in [-3.461,3.461]:
  b.block(x,y,2.981,.133,4.141,.177,'poolSteel')
  for sg in (-1,1):b.block(x,y+sg*1.881,1.296,.128,.129,1.777,'poolSteel')
 for sg in [-1,1]:
  v=y+sg*1.331
  ilg(b,.0,v,1.201,7.342,.386,.348,'poolSupport')
  b.block(0,v,1.326,7.918,1.342,.119,'poolSteel')
  for h in (1.724,2.364):
   b.tube((-4.179,y+sg*2.021,h),(4.179,y+sg*2.021,h),.027,'poolSteel',9)
  for j in range(11):b.cyl((j-5)*.815,y+sg*2.021,1.404,.035,.969,'poolSteel',8)
  b.block(.0,v,2.941,7.339,.139,.263,'poolTrim')
  b.block(-1.814,y+sg*1.551,1.412,2.42,.144,.619,'poolBlue')
  ribbon(b,-1.816,y+sg*1.573,2.036,2.261,.856,3,pi if sg>0 else 0,edge='white',panel='shipWin2')
 b.block(-1.792,y,2.864,2.619,3.353,.112,'poolWhite')
 for j in range(4):b.block(.556+j*.672,y-1.929,1.041,.329,.094,.174,'poolYellow')
 emit(b,'检修平台与救生圈','在水池较远端停放平台，给轨道留出净空',7)
def light_it():
 # Flux approximations for the large white reflectors under the beams.
 for k in range(-14,15,2):
  y=BAY*k
  data=bpy.data.lights.new('水池 · 工业吊灯','AREA')
  data.energy=228.56 if k%4 else 214.326
  data.shape='DISK';data.size=.76
  data.color=(.881,.927,1.)
  data.specular_factor=.089
  obj=link(bpy.data.objects.new('水池 · 顶光',data),group)
  obj.location=F.xyz(0.,y,8.724);obj.visible_glossy=False
 rec.take('检验门架节奏与水面反光，核对悬灯和高窗亮度',7,True,True)
 rec.view=None
def tank():
 swatch()
 civil()
 clerestory()
 portals()
 trough()
 hoist()
 carriage()
 light_it()
def shop():
 swatch()
 rec.chapter('造船工艺研究所','THE WORKSHOP',F.xyz(-18.5,4.384,4.428),131,31,-114,33,4,.192)
 b=Mesh();p=orient(bldg[E3][0],1.);r=Random(2410217)
 lowwall(b,p,8.493,7.817,'labTan','ridgeGrey')
 md=info(E3,'两层沿街建筑，端部和屋顶依照学校公开影像估计。')
 register(b,'造船工艺 · 长跨教研室',J,'按两侧道路边界对齐与船池连接的长跨用房',6,md)
 for k,x,y,w,a in edges(p):
  if k not in (0,3):continue
  b=Mesh();n=round(w/3.512);pitch=(w-.428)/n
  for i in range(n):
   u=(i-(n-1)*.5)*pitch
   for j in range(2):
    lev=8.787+j*3.831
    if j==0 and (i in (4,18,26)or k==3 and i==1):
     leaf_door(b,u,-.168,lev,2.528,2.926,side='aluframe',panel='smoked')
     b.block(u,-.776,lev-.418,2.772,1.56,.419,'concrete',top='grey')
     steps(b,u,-2.154,8.514,2.699,.616,.278,2,'grey')
     b.block(u,-.956,lev+2.976,3.068,2.241,.221,'hhStone')
    else:gwindow(b,r,u,lev+1.091,pitch*.679,1.922,3,-.115,True,j==0 and k==0 and i%5==1)
    if j and i%3==0:conditioner(b,u+.178,-.308,lev+.271,.79,detail=0)
   if i%3==1:drainpipe(b,u-pitch*.476,-.127,8.727,7.942,False)
   if i%4==1:b.block(u+.5*pitch,-.218,8.611,.132,.457,7.914,'matA')
  b.block(0.,-.128,12.461,w+.04,.41,.178,'matA')
  b.block(0.,-.187,16.088,w+.457,.64,.268,'matB',top='hhStone')
  place(b,0,x,y,0.,a)
  register(b,'造船工艺 · '+('道路一侧' if k==0 else '端墙'),J,'沿街放置实验室门窗、白色挑檐和排水管'if k==0 else'以短跨窗与入口门扇收齐北端')
 b=Mesh()
 for j in range(4):
  x,y=F.xy(-21.,-35.+25*j)
  vents(b,x,y,16.274,4,1.231,1.112,F.a)
 register(b,'造船工艺 · 屋顶',J,'延续低矮屋脊，检查屋顶和旁边池厅之间的接缝',5,last=True)

