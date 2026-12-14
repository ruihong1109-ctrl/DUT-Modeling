"""Haishan / Innovation Park.
A: 55.6 m, B: 85.6 m. Sources are stored in the Blender assemblies."""
from hardscape import *
HS=NORTH+'/海山楼 · 创新园大厦'
id_haishan='1381605755'
hsref='https://xszx.dlut.edu.cn/info/1007/2661.htm'
qA=Frame(406.66,535.72,23.10,.0164)
qB=Frame(351.29,509.4,23.10,.01953)
def hs_send(q,b,label,step,cat='A 区',bevel=0,hold=False,height=None):
 data=info(id_haishan,'A 区和 B 区按学校公布的建筑高度复原，幕墙分格、开窗位置与裙楼依照公开实景和总图推定。')
 data['修缮资料']=hsref
 if height:data['公布高度 m']=height
 o=q.put(b,'海山 · '+label,HS+'/'+cat,info=data,bevel=bevel)
 rec.take(step,7,hold,hold)
 return o
def tower_A():
 q=qA;w=62.08;d=19.31;h=55.6;z0=11.84;half=31.04
 rec.chapter('海山楼 · 东塔','HAISHAN  /  A',q.xyz(-.5,8.4,26.71),95.7,15,-70,48,12,.29)
 b=Mesh()
 # Front and rear cores support an actual opening through the ground floors.
 for side in [-1,1]:
  b.block(24.52*side,9.6,-.94,13.05,d+.13,z0+.998,'anthracite')
  b.block(19.51*side,10.15,.056,3.63,18.65,z0,'smoked')
  b.block(24.71*side,9.62,-1.32,13.12,19.87,1.55,'base')
  for i in range(5):
   v=1.978+3.79*i
   b.block(17.725*side,v,.139,.361,.29,z0,'inset')
  b.block(24.1*side,-.18,-.131,8,.573,z0+.951,'graphite')
 b.block(0,9.47,z0-.053,w,d+.15,41.611,'anthracite',top='roof')
 b.block(0,9.51,z0-.553,w-.22,19.592,.564,'pewter',top='grey')
 b.block(0,9.44,z0-.738,38.866,19.324,.244,'frame')
 b.block(0,9.52,53.314,60.623,18.69,.54,'slate',top='tar')
 hs_send(q,b,'A 区核心筒与架空层','按 55.6 米的公开高度确定东塔框架，底层留出南北通道',height=h)
 b=Mesh()
 for u in [-1,1]:
  for j,y0 in enumerate([1.335,7.365,13.16,18.366]):
   x=5.139*u
   b.cyl(x,y0,-.65,.902,.849,'onyx4',32)
   b.cyl(x,y0,.153,.791,z0-.813,'aluframe',32)
   for t in np.arange(.446,z0-.662,1.782):b.cyl(x,y0,t,.795,.017,'midgrey',32)
   b.cyl(x,y0,z0-.94,.799,.317,'pewter',32,1.155)
   if j!=3:b.block(x,y0+2.99,z0-.86,1.931,6.07,.237,'anodized')
   for h1 in [1.1,3.67]:b.cyl(x,y0,h1,.799,.016,'whitesilver6',32)
 b.block(0,9.5,-.423,36.45,19.51,.526,'jointgrey',top='greystone')
 pave_rect(b,0,9.51,.114,35.87,19.404,'grainlight',(.881,.881),1,rule=lambda x,y,i,j:'graindark'if i%9==0 else 'grainlight',seed=958)
 for y0 in (2.78,8.97,15.33):
  for x0 in [-12.44,-6.43,0,6.43,12.44]:b.block(x0,y0,z0-.828,.73,.73,.101,'warmstrip')
 hs_send(q,b,'银色通高柱与入口铺装','核对南立面两列银柱，分段包覆金属外皮并铺设石材')
 b=Mesh()
 # Outer frame, constructed as individual aluminium panels.
 for side in [-1,1]:
  x0=side*(half-2.727)
  b.block(x0,9.53,-.781,5.454,20.47,56.368,'onyx3',top='onyx1')
  clap(b,x0,-.722,.076,5.454,h-.076,(1.359,1.833),'onyx',0,.073,.022,seed=373+side)
  clap(b,x0,19.811,.071,5.454,h-.071,(1.359,1.833),'onyx',pi,.071,.022,seed=271+side,detail=0)
  clap(b,side*(half+.004),9.527,0,20.483,h,(1.348,1.833),'onyx',side*pi/2,.061,.019,seed=179+side,detail=0)
 b.block(0,-.071,52.61,51.169,1.32,2.99,'anthracite')
 b.block(0,19.,52.61,51.17,1.57,2.99,'anthracite')
 clap(b,0,-.731,52.61,51.172,2.99,(1.537,1.46))
 clap(b,0,19.801,52.61,51.172,2.99,(1.537,1.46),a=pi,detail=0)
 hs_send(q,b,'A 区黑色铝板外框','沿塔楼侧边和顶部装配黑色铝板，保留板缝')
 b=Mesh()
 for side in [-1,1]:
  grille(b,side*21.594,-.581,.165,7.83,z0-.301,dy=.213,th=.052,deep=.237,cl='anodized',bg='deepglass')
  grille(b,side*21.594,19.47,.156,7.859,z0-.309,pi,.246,.057,.198,'silver','frame','deepglass')
  for j in range(4):ribbon(b,side*17.525,9.44,.36+2.601*j,17.1,2.44,9,-side*pi/2,('tallglass3','deepglass','tallglass5'),'frame',shade=False)
  leaf_door(b,side*17.285,8.21,.132,2.35,2.766,-side*pi/2)
 hs_send(q,b,'底层百叶和侧门','在架空层两侧开门洞，安装银灰色遮阳百叶')
 b=Mesh()
 b.block(0,-.961,z0-.312,50.949,1.599,41.032,'midgrey')
 b.block(0,-.78,z0-.476,51.05,2.11,.313,'onyx6')
 for side in (-1,1):gridwall(b,side*25.505,-.982,z0,1.62,40.763,1,10,side*pi/2,'anodized','tallglass1',.081,.267)
 hs_send(q,b,'A 区悬挑玻璃盒','从黑色边框向外挑出整片玻璃幕墙')
 for j in range(2):
  b=Mesh()
  tallcurtain(b,0,-1.836,z0+j*20.384,50.881,20.384,27,5,0,421+j)
  hs_send(q,b,'南立面 · '+('上部'if j else '下部'),'逐层嵌入中空玻璃、银框和开启扇'if not j else '接合上部窗带，调整不同角度的开启扇与窗帘')
 b=Mesh()
 b.block(0,19.871,z0-.418,51.,1.073,41.13,'midgrey')
 tallcurtain(b,0,20.432,z0,50.924,40.774,27,10,pi,628,1)
 for s0 in [-1,1]:b.block(s0*25.523,19.991,z0-.393,.133,1.226,41.11,'anodized')
 hs_send(q,b,'北立面幕墙','向软件园路一侧补齐北立面分格和边框')
 b=Mesh()
 # End openings facing the atrium and the east campus.
 for sy in [-1,1]:
  for j in range(12):
   ht=1.249+4.172*j
   for u in [-1,1]:
    x=sy*31.086;y=9.523+5.93*u
    win(b,x,y,ht,2.07,1.779,('tallglass2','tallglass8','tallglass4')[(j+u)%3],'anthracite',sy*pi/2,2,False)
  b.block(sy*31.089,9.59,1,.138,1.094,51.82,'onyx4')
  for y in [6.69,12.82]:b.cyl(sy*31.112,y,.312,.093,52.117,'onyx0',8)
 hs_send(q,b,'侧面窗与立管','还原两侧暗墙上的竖向开口与雨水管')
 b=Mesh()
 for j in range(8):
  xx=(j-3.5)*6.742
  b.block(xx,-1.249,52.635,1.664,.91,.459,'stonecold')
  b.beam((xx,-.161,53.691),(xx,-2.241,53.291),.087,'silver')
  b.beam((xx,-.17,52.979),(xx,-2.249,53.289),.073,'pewter')
  b.block(xx,-2.204,53.05,.804,.319,.217,'midgrey')
  b.block(xx,-2.043,53.073,.751,.023,.154,'warmstrip')
 for j in [-1,1]:
  for y in [-.03,19.09]:b.cyl(30.1*j,y,h-.016,.054,.472,'silver',7)
  vents(b,15.7*j,6.36,53.846,6)
  b.block(19.46*j,13.11,53.8,8.46,4.05,1.194,'stonecold',top='silver')
  b.block(15.91*j,9.23,53.79,15.95,.894,.422,'silver')
 b.block(0,10.4,53.82,11.54,5.627,1.356,'midgrey',top='silver')
 for i in range(11):b.block(0,7.926+i*.492,55.166,10.666,.047,.061,'pewter')
 hs_send(q,b,'A 区挑灯与天台','复核顶檐灯架、检修带和天台设备',hold=True)

def tower_B():
 q=qB;w=20.11;d=39.33;z0=12.783;zh=85.6
 rec.chapter('海山楼 · 西塔','HAISHAN  /  B',q.xyz(6.43,13.85,41.21),167,19,-83,62,10,.314)
 def send(b,label,note,hold=False):hs_send(q,b,label,note,'B 区',hold=hold,height=zh)
 b=Mesh()
 b.block(-.027,d*.5,-1.32,w-.323,d,79.846,'anthracite',top='tar')
 b.block(2.11,d*.5,-.817,w-4.906,d+.733,79.707,'inset',top='roof')
 b.block(2.621,.152,-.93,14.142,1.859,z0+1.044,'onyx0')
 b.block(2.405,38.998,-.83,14.011,1.469,z0+.935,'onyx0')
 for i in (-1,1):b.block(9.669*i,19.812,-.84,.793,40.86,79.586,'onyx2')
 send(b,'B 区纵向体量','按 85.6 米定西塔高度，收窄南向立面的比例')
 b=Mesh()
 for side in [-1,1]:
  clap(b,side*10.071,19.806,.011,40.845,78.751,(1.652,2.165),'onyx',side*pi*.5,.078,.022,seed=820+side,detail=0)
  clap(b,9.693*side,-.627,.037,.812,zh-.037,(.8,1.777),'onyx',depth=.071,seed=133+side)
  clap(b,9.689*side,40.262,.037,.814,zh-.037,(.8,1.679),'onyx',a=pi,depth=.071,seed=177+side)
 clap(b,2.634,-.786,.005,13.828,z0,(1.379,1.718),'onyx')
 clap(b,2.479,39.786,.046,13.733,z0,(1.361,1.761),'onyx',pi)
 send(b,'竖向包边与黑色基座','铺设深灰铝板，收口底部实墙与突出竖框')
 b=Mesh()
 strip=-6.676
 grille(b,strip,-.379,.092,5.099,78.42,0,.209,.051,.572,'anodized','frame','tallglass3')
 grille(b,strip,39.544,.102,4.92,78.39,pi,.237,.049,.456,'aluframe','frame','recess')
 for j in range(4):
  for k in range(2):b.block(-1.75+6.046*k,-.854,2.456+2.532*j,.323,.12,.288,'silver')
 send(b,'西塔百叶通风井','在左侧窄缝中安装竖向贯穿的金属百叶')
 b=Mesh()
 b.block(2.617,-.536,z0-.141,13.389,.977,65.92,'midgrey',top='pewter')
 for k in range(2):
  tallcurtain(b,2.631,-1.071,z0+k*32.75,13.174,32.75,7,8,0,345+k)
  if k==0:send(b,'B 区下段幕墙','接合百叶和下部八排带窗，细分可开启窗框');b=Mesh()
 send(b,'B 区上段幕墙','继续上部八排玻璃分格，逐扇调节明暗')
 b=Mesh()
 tallcurtain(b,2.63,39.957,z0,13.043,65.501,7,16,pi,7692,1)
 for side in [-1,1]:
  xx=10.125*side;theta=side*pi/2
  for v in [2.36,9.543,19.14,26.985,34.49]:
   facade(b,xx,v,z0-.227,2.375,1,16,4.09376,1.976,2.118,theta,'onyx1',2,('tallglass2','tallglass1','tallglass4','steelglass'),seed=912+int(v))
   for j in range(3):win(b,xx,v,1.17+4.031*j,2.136,1.967,'tallglass2','onyx0',theta,2)
  for y in [5.75,23.31,37.31]:
   b.block(10.143*side,y,0,.112,.473,78.846,'anthracite')
 send(b,'西塔背面及长边窗组','依据侧影恢复黑色立面上的独立窗组和背面窗列')
 b=Mesh()
 # Top crown seen as an open frame from the lawn. No opaque wall behind the voids.
 for side in [-1,1]:
  for i in range(7):
   y=.113+i*6.453
   b.block(side*9.662,y,78.15,.801,1.24,7.409,'onyx3')
  b.block(side*9.657,19.81,83.472,.82,40.862,2.127,'onyx1')
  for y in np.arange(1.28,39.99,1.61):b.block(side*10.073,y,83.491,.008,.027,2.048,'slate')
  for y in [3.75,34.253]:vents(b,4.65*side,y,78.902,3,1.342,1.451)
 for i in range(11):
  y=-.295+i*3.987
  for h in (80.335,83.606,84.893):
   b.block(0,y,h,19.294,.196,.181,'frame')
  b.block(0,y,84.893,19.359,.241,.058,'onyx1')
  for j in range(6):
   x=-9.65+j*3.216
   b.beam((x,y,83.702),(x+3.216,y,84.923),.113,'onyx5')
 for y0 in (.047,39.74):
  b.block(2.496,y0,78.523,13.493,.806,7.058,'steelglass',top='iron')
  gridwall(b,2.574,y0-.427 if y0<1 else y0+.461,78.517,13.308,6.994,7,2,0 if y0<1 else pi,'anodized','curtain4',.075,.383)
  for j in range(24):
   b.block(2.537,-.958 if y0<1 else 40.22,78.571+.29*j,13.343,.074,.043,'aluframe')
 b.block(-1.21,14.23,78.827,8.78,10.616,3.144,'frame',top='silver')
 for i in range(9):b.block(-1.21,9.37+i*1.207,81.962,8.67,.092,.052,'anodized')
 for side in [-1,1]:b.block(5.44*side,26.066,78.793,3.059,7.41,1.771,'midgrey',top='slate')
 send(b,'B 区透空冠架','留出顶层空隙，安装钢梁、风撑、设备间和横向遮阳片')
 # Bridges between A and B and a raised entrance on the north.
 b=Mesh();t=Frame(368.72,537.016,23.1,.013)
 b.block(0,4.97,-.791,16.546,10.38,50.42,'inset')
 tallcurtain(b,.756,-.311,9.456,15.012,39.998,8,10,0,31861,1,False)
 tallcurtain(b,.568,10.176,9.456,15.161,39.998,8,10,pi,31862,1,False)
 b.block(0,5.15,49.437,17.071,10.88,.428,'anthracite',top='tar')
 for i in range(14):
  x=(i-6.5)*1.06
  b.block(x,5.217,49.816,.987,8.55,.207,'skyglass',top='tallglass3')
  b.block(x+.51,5.217,49.917,.076,9.081,.196,'silver')
 for i in range(6):b.block(0,1.103+i*1.61,50.1,15.32,.09,.078,'pewter')
 hs_send(t,b,'塔间连廊','把低反射玻璃连廊嵌入两塔间，封闭顶部采光面','两塔之间')
 b=Mesh()
 ribbon(b,0,-.274,.268,14.4,9.047,8,0,('tallglass3','deepglass'),'black',.111,.55,.195,4,False)
 for d0 in [-1,1]:
  leaf_door(b,1.718*d0,-.517,.31,3.188,3.36)
  b.cyl(6.576*d0,-3.21,-.32,.167,4.674,'pewter',16)
 b.block(0,-2.264,4.137,14.52,4.38,.29,'frame',top='silver')
 for i in range(9):b.block(-6.89+i*1.72,-2.268,4.398,.064,4.096,.052,'inox')
 for i in range(8):b.block(-6.02+1.72*i,-2.263,4.411,1.63,4.03,.025,'smoked')
 steps(b,0,-2.46,.008,14.56,1.91,.307,2)
 b.block(0,-2.132,3.976,12.66,3.883,.171,'anodized')
 sign(b,'创新园大厦',0,-4.486,4.61,4.78,.75,'anodized',.109)
 hs_send(t,b,'连廊门厅与雨棚','在楼间玻璃门厅补全入口雨棚和分扇门','两塔之间',hold=True)

def haishan():
 tower_A();tower_B();haishan_low();haishan_outdoors()
def haishan_low():
 q=Frame(343.3,465.08,23.10,.0194)
 rec.chapter('西侧低层群楼','HAISHAN  /  PODIUM',q.xyz(1.87,-3.8,4.318),120,34,-29,52,7,.246)
 def send(b,nm,step,hold=False):
  hs_send(q,b,nm,step,'低层与连廊',hold=hold)
 # Three wings joined by a glass-roofed gallery. The outline matches the north gate diagram and map.
 b=Mesh()
 for j,(cy,dy,h)in enumerate([(-31.978,23.52,6.42),(-6.169,22.171,6.63),(24.21,34.45,8.241)]):
  b.block(-6.65,cy,-.57,25.878,dy,h+.57,'onyx1',top='darkroof')
  b.block(-6.65,cy,-.44,26.163,dy+.22,.788,'midgrey')
  b.block(-6.65,cy,h-.13,26.395,dy+.41,.246,'pewter',top='roof')
  parapet(b,-6.65,cy,h+.067,26.395,dy+.41,'frame',.277,.189)
  for xx in [-16.967,-2.74]:
   vents(b,xx,cy,h+.113,2,1.134,.922)
  for side in [-1,1]:
   v=cy+side*(dy*.5+.03);a=pi if side>0 else 0
   ribbon(b,-7.336,v,1.204,22.44,2.542,13,a,('tallglass1','tallglass6','smoked'),'midgrey',.067,.677,.133,j+8,False)
   grille(b,-7.336,v+side*.071,h-1.511,20.19,1.061,a,.231,.041,.166,'frame','midgrey','inset')
  g0=dy*.5-.084
  for i in range(max(1,round(dy/4))):
   y0=cy-g0+(i+.5)*2*g0/max(1,round(dy/4))
   win(b,-19.604,y0,1.061,2.836,2.575,'tallglass3','frame',-pi*.5,2)
   b.block(-19.692,y0+1.83,.222,.277,.286,h-.192,'pewter')
  b.block(5.134,cy,0,9.31,5.931,5.81,'midgrey')
 send(b,'三段式裙房','参考北门区位示意与开放轮廓，分段建造低层群楼')
 b=Mesh()
 b.block(13.083,.031,-.577,12.622,87.89,6.028,'recess',top='slate')
 ribbon(b,13.124,-43.966,.198,12.794,5.158,7,0,('tallglass3','tallglass7','jadeglass'),'aluframe',.084,.722)
 for side in [-1,1]:
  x=13.086+6.371*side
  gridwall(b,x,0,.193,87.83,5.258,53,2,side*pi/2,'midgrey','tallglass3',.081,.446)
  b.block(x,0,.183,.46,88.21,.251,'silver')
  b.block(x,0,5.451,.326,88.342,.424,'pewter')
  for j in range(12):
   y0=(j-5.5)*7.671
   b.block(x,y0,.19,.522,.467,5.24,'silver')
  ribbon(b,13.079,44.009,.205,12.796,5.188,7,pi,('tallglass1','tallglass4'),'anodized',shade=False) if side==-1 else None
 for j in range(22):
  y0=(j-10.5)*3.992
  for side in (-1,1):
   for i in range(4):
    i0=len(b.v)
    x0=13.087+side*(i+.5)*1.613
    b.block(x0,y0,6.74,1.617,3.958,.101,'tallglass2'if (j+i)%3 else 'skyglass')
    b.block(x0+side*.779,y0,6.729,.061,4.018,.134,'silver')
    if i==0:b.block(x0-side*.799,y0,6.726,.066,4.016,.164,'aluframe')
    b.block(x0,y0-1.991,6.724,1.639,.092,.149,'pewter')
    tilted(b,i0,(13.087,0,6.789),'Y',.171*side)
 for u in [-1,1]:
  v=43.918*u
  b.poly([(6.754,v,5.413),(19.414,v,5.413),(19.414,v,5.789),(13.074,v,6.814),(6.754,v,5.781)],'tallglass2')
 send(b,'玻璃采光顶','把双坡采光顶沿连廊分为 22 跨，补齐玻璃端面')
 b=Mesh()
 for j,cy in enumerate([-36.52,-13.461,15.065,35.254]):
  b.block(18.171,cy,.044,3.073,4.241,8.611,'anodized',top='pewter')
  clap(b,19.748,cy,.176,4.223,8.478,(1.38,1.426),'whitesilver',pi*.5,depth=.092,gap=.032,seed=254+j)
  for sy in [-1,1]:clap(b,18.186,cy+2.12*sy,.174,3.106,8.418,(1.02,1.31),'whitesilver',0 if sy<0 else pi)
  ribbon(b,19.853,cy,.367,2.35,7.824,2,pi*.5,('smoked','tallglass6'),'midgrey',.112,.544,shade=False)
  b.block(19.933,cy,3.739,.179,2.39,.129,'anodized')
  b.block(19.935,cy,6.231,.17,2.39,.103,'anodized')
 for y0 in [-29.13,-5.741,24.465,41.072]:
  leaf_door(b,19.651,y0,.247,3.65,3.112,pi*.5)
  stepbase(b,23.34,y0,-.039,5.467,3.751,.276,2,'pavers',pi*.5,False)
 send(b,'灰白色井道','按实景抬起银色井道，沿长廊留出玻璃门和室外两步踏步')
 b=Mesh()
 for j in range(13):
  y0=(j-6)*6.91
  if not any(abs(y0-u)<1.134 for u in [-29.13,-5.741,24.465,41.072]):
   b.block(23.149,y0,.04,.278,.291,4.455,'midgrey')
   b.block(23.149,y0,.011,.415,.432,.493,'stone')
  b.block(21.46,y0,4.497,5.951,.207,.302,'frame')
  b.beam((23.11,y0,3.88),(21.817,y0,4.612),.134,'midgrey')
 for x in [19.433,23.14,24.416]:b.block(x,0,4.557,.136,86.92,.262,'pewter')
 for j in range(223):
  y0=(j-111)*.389
  b.block(21.892,y0,4.812,5.325,.151,.168,'anodized')
 b.block(21.38,0,4.685,4.573,86.724,.082,'tallglass5')
 send(b,'遮阳格栅和外廊柱','向广场一侧伸出挑梁，按檐口长度逐道排布遮阳片')
 b=Mesh()
 # A stepped service court with solid sidewalls.
 for y in [-18.86,5.866]:
  b.block(-4.619,y,-.81,24.51,2.389,.873,'stonecold',top='concrete')
  for j in range(3):b.block(8.55+j*.551,y,.021,1.114,2.362,.126*(j+1),'grey')
  for side in [-1,1]:railing(b,(-19.65,y+side*1.195,.023),(3.36,y+side*1.195,.023),1.114,'silver',2.05)
 for j in [-33.58,9.88,24.36]:
  leaf_door(b,-19.829,j,.172,2.183,3.117,-pi*.5)
  b.block(-20.7,j,3.491,2.757,3.958,.234,'anodized',top='slate')
  stepbase(b,-22.73,j,-.036,3.631,2.946,.21,2,'grey',-pi*.5,False)
 send(b,'裙楼西入口与服务院','衔接西侧步道和服务入口，沿凹入的天井布防护栏',True)
def haishan_outdoors():
 q=Frame(405.85,478.174,23.1,.0164)
 rec.chapter('塔楼前的绿地与台地','HAISHAN PLAZA',q.xyz(-3,-.1,.573),152,37,-72,58,6,.337)
 def send(b,nm,note,last=False):hs_send(q,b,nm,note,'庭院与广场',hold=last)
 b=Mesh()
 # Central axis and the stepped lawngarden in the front court. Keep the mid-block driveway at y≈510.
 lawn=Polygon([(-23.01,-32.55),(12,-32.55),(20.48,-24.4),(20.47,19.49),(8.22,23.523),(-23.01,23.523)])
 b.extrude(lawn,-.13,.346,'stone',top='park');kerb(b,lawn,.235,.265,.182,mode=1)
 for xx,yy,w,d in [(-18.4,14.18,6.6,11.55),(-16.77,-23.46,9,9.3),(5.09,-23.1,13.3,10.32)]:
  bed(b,box(xx-w*.5,yy-d*.5,xx+w*.5,yy+d*.5),.52,'park','greystone',.394,.18)
  hedge(b,xx,yy,.442,w-.412,d-.524,.424,m='juniper')
 for yy in (16.47,7.16,-12.98,-25.407):
  hedge(b,-5.88,yy,.194,24.41,.911,.285,m='hedge')
  if yy in (16.47,-12.98):hedge(b,8.477,yy-3.46,.207,1.192,8.02,.431,m='topiary')
 for xx,yy in [(-17.97,11.3),(-13.36,21.56),(15.83,18.645),(18.14,-5.596),(14.68,-17.52),(-11.873,-14.575)]:
  specimen(q,xx,yy,.203,'ginkgo',8.28,3.379,zone=HS)
 send(b,'广场矩形草坪与矮篱','按校方区位图在前场配置矩形草坪和分段矮篱')
 b=Mesh()
 for x0 in [-6.895,6.895]:
  for j in range(3):
   yy=41.15+j*6.116;tilepier(b,x0,yy,.039,3.44,6.064,.926+j*.379,row=.289)
   hedge(b,x0,yy,1.017+j*.379,3.36,5.951,.536,m='topiary')
   specimen(q,x0,yy,1.018+j*.379,'cypress',4.986,.976,zone=HS)
 pave_rect(b,0,44.746,.144,10.337,18.86,'grainlight',(.747,.443),1,rule=lambda x,y,i,j:'graindark'if i%10==1 and j>2 else 'grainlight',seed=851)
 for f in (-1,1):
  b.block(23.644*f,44.417,.028,23.558,17.577,.25,'curb',top='grass')
  hedge(b,23.644*f,35.946,.261,23.384,.843,.449,m='juniper')
  hedge(b,12.121*f,44.451,.259,.982,16.879,.476,m='hedge')
  for u in range(8):
   x0=f*(14.64+u*2.339)
   specimen(q,x0,47.348,.228,'cypress',3.23+.6*(u%3),1.293,zone=HS)
  for u in range(2):specimen(q,f*(19.13+11.42*u),41.543,.236,'plane',9.644+1.21*u,5.334,zone=HS)
 send(b,'入口分级树池与花岗岩','逐层砌筑分级花池，在通道正中铺好长方石板')
 b=Mesh()
 for j in range(6):
  x=-31.333+j*8.666;y=-37.33
  bed(b,box(x-2.47,y-2.14,x+2.47,y+2.14),.431,'park','greystone',.541,.252,1)
  hedge(b,x,y,.35,4.611,3.978,.416,m='hedge')
  specimen(q,x,y,.41,'plane',8.181,4.565,zone=HS)
  bench(b,x,y-2.617,.029,0,3.611,'cedar',False)
 for x0 in [-24.49,22.339]:
  for y0 in [-29.564,-15.413,1.354,18.788]:park_lamp(b,x0,y0,.011,3.267,-pi*.5)
 for j in range(5):park_lamp(b,-35.622,-31.021+j*13.465,.006,3.322)
 send(b,'铺地树池与草坪灯','补齐排树花坛、木栈坐面和草坪灯的太阳能板')
 b=Mesh()
 b.block(38.345,12.633,-.187,4.592,25.55,.291,'pavers')
 for u in [-1,1]:
  for j in range(3):
   bench(b,35.05*u,6.66+j*6.96,.078,-u*pi*.5,2.872,'wood')
  for j in range(2):
   x=33.355*u;y=-16.944+j*10.96
   bed(b,Point(x,y).buffer(1.86,quad_segs=8),.365,'green','curb',.388,.19)
   specimen(q,x,y,.326,'maple',8.251,5.267,zone=HS)
 send(b,'步道和圆形种植池','沿东西步道设置木椅，检查塔楼、裙楼和场地之间的净距',True)
 exclude(q,box(-42,-45,42,53))

