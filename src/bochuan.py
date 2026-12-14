"""Bochuan Library. Local metre coordinates facing south, Y positive toward the main building.
Oblique and reflective-pool photo fit in bofit.py. Open upper light wells and the north
trussed gallery are independent areas. Interior layout follows the five public diagrams."""
from masonry import *
from shapely.affinity import scale as scale2
from paving import tessellate,splitstones
from math import atan2,ceil,floor
import urban,soil
from mathutils import Vector
Q=bca
G=AXIS+'/伯川图书馆 · 1999'
planurl='https://lib.dlut.edu.cn/gqgk/gsbj1/bctsggsbj.htm'
aerial='https://gach.dlut.edu.cn/info/1077/8494.htm'
flowers='https://www.dlut.edu.cn/?gkfrom=card'
former='https://news.dlut.edu.cn/info/1022/79556.htm'
roofsrc='https://xszx.dlut.edu.cn/info/1007/7492.htm'
poolpic='https://lib.dlut.edu.cn/info/1054/1358.htm'
# Fitted datums. The roof of the 26.4 m square passage has its own level.
A=19.435;B=25.796;C=29.603;D=44.764
a1=.95;a2=3.365;a3=49.819;a4=62.344;a5=68.431
top=23.972;side=22.959;flank=22.860
soil0=.119;dz=.152;upper=soil0+32*dz;pitch=4.218;first=upper-pitch
linkwidth=26.40;linkhigh=19.0;linkstart=a5-linkwidth
X=13.506;xt=16.098;zp=17.026;zu=20.839
thin=.145
def zlv(n):return upper+(n-2)*pitch
def kit():
 if '伯川 · 浅石框'in mats:return
 urban.walls()
 for prefix,cols,gap,r in [
    ('伯川 · 瓷灰','988e89 9c958f 9c9290 958a8a a89d98 9a928d 978c8b a79997 948a88 a79e9c',.0048,.566),
    ('伯川 · 背砖','8f8580 8d827d 9c9390 9d918b 998a88 958a89 918280 9c908c',.0051,.609),
    ('伯川 · 浅陶','dbd3c7 e5d9d1 e4dcd3 eae5dd e0d7d0 ece6db bfb9b5 ddd3c8',.0043,.596)]:
  brickkit(prefix,cols.split(),'a79f99' if prefix.endswith('浅陶')else'736966',.192,.0625,gap,r)
  n=mats[prefix].node_tree.nodes
  tx=next(node for node in n if node.type=='TEX_BRICK')
  tx.offset=0.;tx.offset_frequency=1
  tx.inputs['Mortar Smooth'].default_value=.413
 for nm,c,r,m,gr,scale0,dep in [
  ('浅石框','ece3dd',.423,.053,.112,9.727,.0014),('白带','e7dfd8',.478,.065,.134,13.224,.0011),
  ('金属挂板','b4aaa1',.435,.381,.146,8.734,.0013),('排水板','6c696a',.313,.613,.178,11.53,.0011),
  ('细缝','655f5b',.541,.094,.167,13.06,.002),('外门','c9c8c5',.216,.601,.073,11.372,.000067),
  ('刻面铝','a7a39e',.266,.568,.074,11.68,.00037),('内墙','dfd4c3',.676,.016,.117,6.731,.0019),
  ('粗麻石','958b84',.712,.031,.522,23.79,.00277),('磷铜','5f4230',.293,.658,.102,7.494,.00026),
  ('压顶','86817c',.342,.265,.228,5.902,.00083),('金字','926f48',.216,.727,.081,34.1,.00011),
  ('镀银框','eff0ec',.223,.593,.124,14.61,.00073),('柔光板','e0d2be',.57,.11,.087,6.78,.00038),
  ('窗垫','2d3134',.372,.231,.231,16.661,.00069),('深槽','302e2f',.697,.031,.338,15.738,.00216),
  ('铸铝座','8d8271',.328,.479,.291,41.871,.00039),('镁白','ede5d9',.265,.36,.11,7.312,.00068),
  ('内装格','c6b4a1',.494,.213,.157,1.17,.00269),('橡木','966146',.486,.036,.36,13.641,.00054)]:
  material('伯川 · '+nm,c,r,m,0.,gr,scale0,dep)
 for j,c in enumerate(['253e55','38566d','345368','506778','213949','395469','465768','204765','152d41','59687c','253b50','6d8393']):
  material('伯川窗'+str(j),c,.123+.019*(j%4),.524,.0,.088,1.422,.000077,True)
 for j,c in enumerate(['ffa655','fbdbab','ffd68b','fff2d9','ffd7b8','fff4e1']):
  material('伯川灯'+str(j),c,.338,.19,[2.75,1.18,4.73,2.176,1.28,1.9][j])
 for key,c,opacity in [('伯川 · 透光窗','597a94',.283),('伯川 · 门玻璃','607e8b',.146),('伯川 · 蓝玻','698bad',.576),('伯川 · 天窗','8ab4d2',.207)]:
  m=material(key,c,.116,.801,.0,.044,.953,.00023,True)
  nt=m.node_tree;nodes=nt.nodes;wire=nt.links.new
  out=nodes.get('Material Output');out.location=(573,72)
  tr=nodes.new('ShaderNodeBsdfTransparent');tr.location=(-242,482)
  tr.inputs[0].default_value=(.883,.942,.958,1.)
  fr=nodes.new('ShaderNodeFresnel');fr.location=(-781,622);fr.inputs['IOR'].default_value=1.488
  rg=nodes.new('ShaderNodeMath');rg.operation='MULTIPLY_ADD';rg.location=(-565,617)
  rg.inputs[1].default_value=.988-opacity;rg.inputs[2].default_value=opacity
  wire(fr.outputs[0],rg.inputs[0])
  mix=nodes.new('ShaderNodeMixShader');mix.location=(287,236)
  wire(rg.outputs[0],mix.inputs[0]);wire(tr.outputs[0],mix.inputs[1]);wire(nodes.get('Principled BSDF').outputs[0],mix.inputs[2]);wire(mix.outputs[0],out.inputs['Surface'])
gray='伯川 · 瓷灰';rear='伯川 · 背砖';pale='伯川 · 浅陶'
white='伯川 · 浅石框';belt='伯川 · 白带'
silver='伯川 · 镀银框';extr='伯川 · 刻面铝';iron='伯川 · 排水板'
gap='伯川 · 细缝';sill='伯川 · 压顶';rubber='伯川 · 窗垫'
marble='伯川 · 粗麻石';inside='伯川 · 内墙';shade='伯川 · 深槽'
glass='伯川 · 透光窗';blue='伯川 · 蓝玻';glassdoor='伯川 · 门玻璃'
def send(b,n,act,g='外檐',source=flowers,t=6,bevel=0):
 md=info('300180517')
 md['平面来源']=planurl+' · '+aerial;md['照片或图纸']=source
 md['尺寸说明']='立面按透视和已知尺寸推算。连廊跨度与高度依据校方修缮记录。'
 ob=Q.put(b,'伯川 · '+n,G+'/'+g,bevel=bevel,info=md)
 metres(ob);rec.take(act,t);return ob
def sheet(b,x,y,z,w,h,mat):b.poly([(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h)],mat)
def layer(p):
 # Front edge folds inward on each side. Retain a pair of cores beside
 # the gallery; the upper atrium volumes are never filled by solid blocks.
 bound=bcsite
 for d in (-1,1):
  # Recess the floors behind the free-standing lattice. A lip extends
  # out from the slab at each level to carry the white screens.
  for x,y,r,t in [(A,.821,B-.214,1.879),(C-.954,a2+.718,C+.72,25.64),(C-.954,27.35,C+.72,a3+.012),(C-.217,a3-.081,40.127,a3+.974)]:
   v=box(x,y,r,t);bound=bound-(v if d>0 else scale2(v,-1,1,origin=(0,0)))
 if p==1:bound=bound-box(-13.52,-.3,13.52,5.01)
 if p==2:bound=bound-box(-13.55,-.3,13.55,4.967)
 if p in [3,4,5]:bound=bound-box(-10.734,9.534,10.73,32.187)
 if p in [2,3]:bound=bound-box(-9.621,34.831,9.621,41.414)
 if p>=3:bound=bound-box(-13.51,-1.841,13.51,3.621)
 if p==3:bound=bound-box(-8.232,.021,8.232,7.131)
 # The audiovisual room on the ground floor has no open pit.
 if p>=2:
  for d in [-1,1]:
   # Through openings for the dogleg stairs, clear of the local frame.
   xx=24.316*d
   bound=bound-box(xx-2.264,29.154,xx+2.264,35.118)
 if p==2:bound=bound|box(-13.371,56.817,13.372,68.337)
 if p==3:bound=bound|box(-13.32,56.112,13.32,68.241)
 if p==4:bound=bound|box(-13.32,52.641,13.32,68.241)
 if p==5:bound=bound-box(-12.693,32.476,12.693,47.263)
 if p>=2:bound=bound.union(box(-11.973,32.067,11.991,34.102))
 return bound.buffer(0)
def structure():
 kit();urban.loaded.add('300180517')
 rec.chapter('伯川图书馆 · 中庭','BOCHUAN  /  PLAN',Q.xyz(.2,31.981,7.78),116,42,-70,50,8,.207)
 b=Mesh();g='楼板及核心筒'
 # North upper-floor connections have an unobstructed ground-level passage.
 b.extrude(bcsite.buffer(.13,join_style=2)-box(-14.,-1.891,14.,4.61),-1.279,1.758,'base',marble)
 b.extrude(box(-13.304,linkstart,13.304,a5),-1.434,1.561,'base',inside)
 ob=send(b,'东西书库和北廊基础','按图书馆公布的平面确定南入口与北连廊，核对主楼轴线',g,aerial)
 ob['北廊跨度 m']=linkwidth;ob['北廊高度 m']=linkhigh
 levels=[]
 for k in range(1,6):
  b=Mesh()
  pg=layer(k);z=zlv(k)
  levels.append(pg.area)
  b.extrude(pg,z-.299,.299,'concrete','porcelain')
  for d in [-1,1]:
   for x in [14.96,21.173,27.995,34.782,41.277]:
    for y in [5.816,12.738,19.654,26.567,33.483,40.399,47.315,54.234,61.145,66.725]:
     if pg.covers(box(d*x-.269,y-.269,d*x+.269,y+.269)):
      b.block(d*x,y,z-.364,.519,.522,pitch+.127,inside)
   if k==1:
    for x in [10.421,3.271]:
     for y in [6.289,13.182,30.214,39.551]:
      b.block(d*x,y,-.721,.526,.541,5.674,inside)
   if k>=1:
    x=11.846*d
    b.block(x,38.13,z-.412,2.646,3.084,pitch+.331,marble)
    b.block(x,36.539,z,1.646,.197,2.29,extr)
    for j in [-1,1]:b.block(x+.371*j,36.447,z+.026,.739,.063,2.197,'伯川 · 外门')
    b.block(x,36.395,z+.044,.012,.049,2.154,rubber)
    b.block(x,36.42,z+2.479,.595,.067,.157,shade)
    b.block(x-.998*d,36.494,z+.977,.136,.163,.373,extr)
   # Beam returns over the access corridor, aligned with pairs of columns.
   if k in [2,3]:
    for i in range(2):
     y=35.2+5.76*i
     b.block(4.914*d,y,z+pitch-.482,9.869,.343,.261,'concrete')
   for y in [6.527,18.071,28.641,35.767]:
    b.block(21.488*d,y,z+pitch-.639,14.936,.307,.386,inside)
  ob=send(b,'第 %d 层及竖向支承'%k,['给一层视听阅览室留出与中厅相接的楼板','退进二层读者服务大厅，打开门前平台','沿三层阅览区围合前厅，空出中庭','按四层两侧阅览室位置补回北段横向通道','收口五层两侧书库和南侧阅览区'][k-1],g,planurl)
  ob['楼板水平面积 m²']=round(pg.area,2)
 print('BOCHUAN AREAS',np.round(levels,2),round(sum(levels),3),flush=True)
 rec.take('沿中轴核对两处挑空和两侧书库的净距',5,True,True)
def strip(b,x,y,z,width,n,mat=blue,height=2.286):
 for j in range(n):
  u=x+(j+.5-n*.5)*width/n
  sheet(b,u,y,z,width/n-.008,height,mat)
  for side0 in [-1,1]:
   b.block(u+side0*(width/n-.011)*.5,y+.011,z,.011,.031,height,rubber)
 for t in [z,z+height]:b.block(x,y+.052,t-.017,width,.181,.033,rubber)
def facade():
 kit()
 g='南门大框'
 rec.chapter('伯川 · 南立面','STONE AND GLASS',Q.xyz(.007,2.321,12.581),62.,16,-109,42,9,.217)
 b=Mesh()
 hdr=box(-A,-.132,A,top)-box(-xt,-.286,xt,zu)
 lower=box(-xt+1.059,-.127,xt-1.059,18.134)-box(-X,-.214,X,zp)
 solid_xz(b,hdr,0.,.574,gray)
 solid_xz(b,lower,-.048,.519,gray)
 b.block(0.,.218,top-.061,2*A+.12,.624,.101,iron)
 for d in [-1,1]:
  x=18.047*d
  # The ceramic base returns to the splayed window wall.
  b.block(d*(A-.203),.953*.5,-.147,.399,.971,top+.088,gray)
  b.block(d*(xt+.163),.84,-.101,.316,1.271,zu+.092,rear)
  b.block(d*(X+.151),1.493,-.124,.302,2.93,zp+.061,rear)
  for k in range(2,6):
   z=zlv(k)-.089
   b.block(d*.5*(A+xt),-.014,z,A-xt,.057,.181,belt)
   b.block(d*.5*(15.018+X),-.077,z,15.018-X,.063,.181,belt)
   b.block(d*(X-.012),1.572,z,.052,3.083,.179,belt)
  b.block(d*(X+.143),-.089,.057, .394,.141,16.832,gray)
 b.block(0.,1.726,zp-.246,2*X-.118,3.54,.257,inside)
 b.block(0.,.873,zp-.283,2*X-.188,1.838,.083,pale)
 send(b,'南门的两层外框','根据正面和东南角照片分别切出两层U形洞口，给中间的玻璃留缝',g)
 b=Mesh()
 for d in [-1,1]:
  x=d*(A+xt)*.5
  area=box(x-(A-xt)*.5,.145,x+(A-xt)*.5,top-.064)
  area=area-unary_union([rectangle(x,zlv(k)-.101,A-xt+.148,.203)for k in range(2,6)])
  before=count['clay_bricks']
  brickskin(b,area,gray,2,0.,1888+d)
  ob=send(b,'白色腰线之间的瓷片 · '+('东'if d>0 else'西'),'让细长的灰色瓷片在白腰线上下各收一行',g)
  ob['小片瓷砖']=count['clay_bricks']-before
  b=Mesh()
 area=box(-xt,zu+.006,xt,top-.064)
 brickskin(b,area,gray,2,0.,27936)
 # Sparse replacement tiles in the top courses, as seen in the current oblique.
 rng=Random(761297)
 for i in range(47):
  xx=round(rng.uniform(-4.62,14.36)/.192)*.192+.096
  b.block(xx,-.019,round(rng.uniform(21.18,23.712)/.0625)*.0625,.185,.004,.061,rear+str(rng.randrange(6)))
 send(b,'门楣面砖','在横梁上延续齐缝砖，局部换成颜色略深的修补片',g)
 b=Mesh()
 strip(b,0.,.147,18.123,xt*2,24,'伯川窗6',zu-18.115)
 b.block(0.,.837,18.117,xt*2,.429,zu-18.112,shade)
 for d in [-1,1]:
  x=d*(xt-.528)
  w=1.056
  b.block(x,.462,.134,w,.337,18.072,shade)
  for k in range(7):
   strip(b,x,.1,.151+k*2.569,w,1,'伯川窗3',2.56)
  # A narrow, recessed metal shadow gap where the box returns to glass.
  b.block(x+d*.527,.156,.091,.031,.622,20.758,extr)
  b.block(x-d*.523,-.007,.117,.033,.413,18.034,rubber)
 send(b,'蓝玻璃嵌条','补齐外框与内框之间的两条细长玻璃和顶窗',g)
 b=Mesh()
 for d in [-1,1]:
  x=11.134*d;z=19.923;w=2.17;h=2.693
  b.block(x,-.476,z-h/2,w,1.481,h,gray)
  b.block(x,-1.19,z-(h-.267)*.5,w-.269,.176,h-.267,rubber)
  b.block(x,-1.289,z-(h-.32)*.5,w-.32,.073,h-.32,'伯川窗8')
  for j in [-1,1]:
   b.block(x+j*(w*.5-.062),-1.248,z-h*.5,.119,.164,h,white)
   b.block(x,-1.246,z+j*(h*.5-.059)-.06,w-.19,.173,.122,white)
   for dy in [.23,.96]:
    b.block(x,-1.152+dy,z+j*(h*.5-.11)-.093,w+.024,.036,.057,iron)
 send(b,'两只外挑盒窗','复原挑出玻璃的两只方盒，给白边内侧加暗色压条',g)
 b=Mesh()
 for j,ch in enumerate('伯川图书馆'):
  x=(j-2)*2.802
  sign(b,ch,x,-.078,22.165,1.219,1.344,'伯川 · 磷铜',.097)
  for u in [-.281,.28]:
   for v in [-.336,.331]:b.tube((x+u,.039,22.168+v),(x+u,-.089,22.168+v),.0182,'伯川 · 磷铜',7)
 send(b,'馆名铜字','把五个金属字单独定位在额枋上，拉开相邻字的空隙',g,flowers,6,.009)
 rec.take('从正面复查馆名、玻璃与两个盒窗的遮挡',6,True,True)


def rectangle_window(b,x,z,w,h,y=.0,shine=False):
 # Recessed square: warm-white concrete bezel, shadow joint and a deep reveal.
 shell=rectangle(x,z,w,h)-rectangle(x,z+.162,w-.327,h-.325)
 solid_xz(b,shell,y-.312,.377,white)
 lip=rectangle(x,z+.055,w-.105,h-.101)-rectangle(x,z+.115,w-.225,h-.226)
 solid_xz(b,lip,y-.333,.032,belt)
 b.block(x,y+.041,z+.131,w-.239,.089,h-.221,rubber)
 b.block(x,y-.012,z+.198,w-.385,.037,h-.397,'伯川窗8'if not shine else'伯川灯1')
 b.block(x,y-.341,z+.009,w+.053,.081,.057,'伯川 · 金属挂板')
def doorway(b,x,y,z,ww,n=2,h=2.539,m=glassdoor):
 d=ww/n
 for side0 in [-1,1]:
  b.block(x+side0*.5*ww,y,z-.01,.111,.218,h+.177,silver)
 b.block(x,y,z+h,ww,.218,.149,silver)
 b.block(x,y,z-.027,ww,.28,.034,extr)
 for j in range(n):
  u=x+(j-.5*(n-1))*d
  sheet(b,u,y,z+.122,d-.146,h-.229,m)
  for k in [-1,1]:
   x0=u+k*(d*.5-.042)
   b.block(x0,y+.007,z,.078,.086,h,'伯川 · 外门')
   for t in [.257,h-.239]:b.cyl(x0,y-.076,z+t-.057,.011,.116,extr,7)
  for v,hh in [(0.,.169),(h-.125,.112)]:
   b.block(u,y-.01,z+v,d-.021,.107,hh,silver)
  xo=u+(d*.5-.146)*(1 if j%2==0 else -1)
  for k in [-1,1]:
   b.cyl(xo,y+k*.121,z+.673,.0175,.992,silver,9)
   for v in [.776,1.526]:
    b.tube((xo,y+.125*k,z+v),(xo,y+.014*k,z+v),.014,silver,8)
    b.tube((xo,y-.02,z+v),(xo,y+.02,z+v),.027,extr,8)
  b.block(u,y-.027,z+1.149,d-.144,.027,.084,'伯川 · 镀银框')
def portals():
 rec.chapter('伯川 · 九扇方窗','NINE WINDOWS',Q.xyz(.117,2.413,9.277),34.479,12,-53,-69,8,.194)
 g='门廊与玻璃门'
 b=Mesh();width=24.831;bay=width/9;yn=2.396
 # The projecting partition runs between the two rectangular towers.
 for side0 in [-1,1]:
  b.block(side0*(X+12.413)/2,3.447,8.894,X-12.413,2.451,8.067,rear)
  b.block(side0*12.883,3.382,first-.39,1.047,2.582,8.69,gray)
  b.block(side0*12.971,3.391,.053,.483,2.096,9.371,gray)
 wall=rectangle(.0,9.014,width,4.261)
 holes=[rectangle(i*bay,10.397,.681,.665) for i in range(-4,5)]
 solid_xz(b,wall-unary_union(holes),yn,1.376,gray)
 for i in range(-4,5):
  rectangle_window(b,i*bay,10.181,1.077,1.097,yn)
  # The soffit turns up to the second-level lights.
  n=len(b.v)
  b.block(i*bay,3.657,8.79,bay-.027,2.814,.196,inside)
  tilted(b,n,(0.,yn,8.95),'X',-.239)
 send(b,'九扇小方窗','把九个挑出墙面的石框逐个嵌入三层窗间墙，补入坡形底板',g)
 b=Mesh()
 for i in range(10):
  x=(i-4.5)*bay
  base=.089 if i in [1,2,7,8] else 8.931
  b.block(x,3.203,base,.249,2.101,zp-.198-base,white)
  b.block(x,2.153,base+.008,.268,.117,zp-.26-base,white)
  b.block(x,3.207,13.267,.31,2.231,.148,belt)
  b.block(x,3.223,9.009,.294,2.176,.097,belt)
  if i in [1,2,7,8]:
   b.block(x,3.131,.047,.36,2.236,.627,marble)
   b.block(x,3.118,.661,.409,2.314,.064,sill)
 for k in range(9):
  x=(k-4)*bay
  # Dark louvred pockets, one behind each deep white fin.
  b.block(x,4.211,13.163,bay-.176,.109,3.729,shade)
  for j in range(13):
   z=13.342+.267*j
   b.block(x,4.07,z,bay-.257,.247,.127,iron)
   b.block(x,3.944,z-.008,bay-.281,.017,.044,extr)
 b.block(0.,2.73,16.768,26.823,5.339,.374,inside)
 send(b,'通高的梁片与上口百叶','把十片浅色梁板伸进檐下，封好板后通风百叶',g)
 b=Mesh()
 # Four side panes and the opening in the centre of the old reading hall.
 for d in [-1,1]:
  for i in range(2):
   x=d*((3.+i)*bay)
   for l in range(2):
    z=.212+4.071*l
    strip(b,x,4.784,z,bay-.011,2,blue,4.063)
    b.block(x,4.826,z+2.566,bay-.073,.197,.055,extr)
    b.block(x,4.811,z+4.011,bay-.016,.214,.088,extr)
    for f in [-1,1]:b.block(x+f*(bay-.046)/2,4.794,z,.077,.168,4.089,extr)
 for side0 in [-1,1]:
  x=side0*6.476
  b.block(x,4.771,.391,.619,.589,8.112,white)
  b.block(x,4.694,.048,.729,.668,.686,sill)
  b.block(x,5.093,upper-.946,1.779,.572,1.166,marble)
 # Below the flight, a second entrance opens onto the service level.
 b.block(0,5.217,3.24,12.891,.322,1.563,rear)
 for d in [-1,1]:
  b.block(d*4.664,5.285,.398,3.487,.247,3.391,gray)
  b.block(d*2.508,5.441,.707,1.216,.082,2.507,'伯川窗8')
 doorway(b,0.,5.74,first,3.954,4,2.445,glassdoor)
 b.block(0.,5.064,first-.498,4.661,1.164,.498,marble)
 send(b,'一层下穿门廊','把台阶两侧的窗带退到白色石柱之后，留出下穿通道',g,former)
 b=Mesh()
 width=12.255
 doorway(b,0.,5.04,upper,7.745,8,2.504)
 for d in [-1,1]:
  for i in range(2):
   x=(4.466+i*1.11)*d
   b.block(x-.55*d,5.014,upper,.084,.134,2.633,extr)
   sheet(b,x,5.019,upper+.032,1.083,2.61,glass)
   b.block(x,5.017,upper+.274,1.143,.152,.063,silver)
   b.block(x,4.986,upper-.013,1.144,.224,.104,extr)
 for j in range(13):
  x=(j-6)*width/12
  b.block(x,5.047,upper+2.659,.071,.162,.868,silver)
  if j<12:
   sheet(b,x+width/24,5.044,upper+2.669,width/12-.029,.807,blue)
 for z in [upper+2.946,upper+3.507]:b.block(0.,5.046,z,width,.116,.059,silver)
 b.block(0.,5.208,upper+3.553,width,.427,.491,inside)
 b.block(0.,4.339,8.284,11.898,1.552,.367,inside)
 for j in range(-4,5):
  b.cyl(j*1.29,4.107,8.267,.092,.031,'伯川灯2',16)
 send(b,'门厅推拉门和长窗','在二层入口安放四对通透玻璃门，补竖把手、顶窗和门槛',g,poolpic)
 rec.take('从台阶中轴核对九个窗洞和十根竖向构件',6,True,True)


def glasslab():
 if '伯川阅览灯0'in mats:return
 # Lower luminance than the fixtures. A separate luminous ceiling sits behind
 # every clear window. The unlit rooms primarily reflect the surroundings.
 for k,c in enumerate(['fce8bc','ffe3b0','ffdaa4','ffefcb','f9dbac','fff3da']):
  m=material('伯川阅览灯'+str(k),c,.666,.0,[.931,1.37,1.047,1.213,1.409,.826][k])
  m['色温 K']=[3400,3200,2900,3700,3200,3900][k]
def cubicle(b,x,y,z,w,h,r,lvl=0,day=False,seat=0):
 rim=silver if not day else extr
 lit=lvl and r.random()<.653
 emboss=lit or r.random()<.273
 # A small room is projected behind the exterior window. The glass is kept
 # separate from books, louvers, desk lamps and the striated ceiling.
 mat=glass if lit else '伯川窗'+str(r.choice([1,2,6,8,4,4,7,0,5]))
 if lit:
  lamp='伯川阅览灯'+str(r.randrange(6))
  L=1.673
  b.block(x,y+L,z-.018,w+.237,.087,h+.064,lamp)
  b.block(x,y+L*.5,z-.043,w+.104,L,.062,'伯川 · 内装格')
  b.block(x,y+L*.5,z+h-.071,w+.138,L,.094,'伯川 · 内装格')
  for d in [-1,1]:
   b.block(x+d*(w+.084)/2,y+L*.518,z-.114,.147,L*1.037,h+.263,'伯川 · 内装格')
  if emboss:
   for j in range(4):
    xx=x+(j-1.5)*w*.263
    b.block(xx,y+1.318,z-.029,.036,.712,h+.031,inside)
   b.block(x,y+1.426,z+h-.418,w+.071,.296,.092,'伯川灯3')
   if seat%4:
    # An uneven bookshelf silhouette beneath the reflected sky.
    dh=r.uniform(.2,.556)
    for j in range(4):
     b.block(x+w*(j-1.5)*.219,y+1.217,z+.041,w*.136,.258,dh*r.uniform(.71,1.683),r.choice([gap,marble,inside,rubber]))
    b.block(x,y+1.184,z,w-.071,.483,.17,'伯川 · 橡木')
   else:
    for j in range(6):
     b.block(x+w*(j-2.5)/6,y+.779,z-.018,.039,.041,h*.72,inside)
 for j in range(3):
  a1=[0,.263,.757][j]*w;a2=[.263,.757,1.][j]*w
  xx=x-w*.5+(a1+a2)*.5;ww=a2-a1
  if j==1:
   sheet(b,xx,y,z+.04,ww-.033,h-.075,mat)
  else:
   for l,(a,d) in enumerate([(.034,.612*h),(.636*h,h-.026)]):
    sheet(b,xx,y,z+a,ww-.035,d-a,mat)
   b.block(xx,y-.052,z+h*.627,ww,.081,.047,rim)
  if j!=1 and not lit and r.random()<.236:
   xi=xx+(.029 if j==0 else -.029)
   b.block(xi,y-.066,z+.098,.029,.078,.544*h,extr)
   b.block(xi,y-.067,z+.636*h,ww-.071,.074,.042,extr)
 for j in [0,.263,.757,1.]:
  u=x+(j-.5)*w
  b.block(u,y-.016,z-.013,.067,.109,h+.031,rim)
  b.block(u,y-.082,z+.006,.027,.043,h-.012,silver)
 for a in [0,h-.045]:
  b.block(x,y-.049,z+a,w+.003,.113,.057,rim)
 if r.random()<.354:
  # Weather blind, stagger the amount lowered to avoid a regular facade.
  q=r.uniform(.13,.57)
  b.block(x,y-.042,z+h-q,w-.068,.022,q-.071,'伯川 · 柔光板')
  b.block(x,y-.067,z+h-q-.022,w-.091,.037,.036,extr)
  for k in range(int((q-.058)/.056)):
   b.block(x,y-.067,z+h-q+k*.056,w-.111,.014,.008,extr)
 if seat%3==1:
  b.block(x-w*.332,y-.097,z+.427,.027,.056,.105,'伯川 · 外门')
 count['panels']+=5
def screen(b,p,q,n,head,which,seed,front=False):
 # p->q clockwise as seen from outside; the usual front is negative Y.
 o=len(b.v);length=math.dist(p,q);yaw=atan2(q[1]-p[1],q[0]-p[0]);r=Random(seed)
 step=length/n;gap0=1.093 if front else 1.114
 holes=[];notes=[]
 for i in range(n):
  xx=(i-(n-1)*.5)*step
  for k in range(1,6):
   w=min(step-.298,step*.833);h=2.018 if front else 2.399
   z=zlv(k)+(.693 if front else .618)
   holes.append(rectangle(xx,z,w,h))
   notes.append((xx,z,w,h,k,i))
 wall=box(-length/2,-.167,length/2,head)-unary_union(holes)
 solid_xz(b,wall,gap0-.298,.388,rear)
 for x,z,w,h,k,i in notes:
  # The upper pair of strips on the first reading bay is a shallow sun visor.
  cubicle(b,x,gap0-.074,z,w,h,r,1 if (i//3+k*2+which)%5!=3 and k>1 else 0,seat=i+3*k)
  b.block(x,gap0-.319,z-.046,w+.071,.475,.068,sill)
  for d in [-1,1]:
   b.block(x+d*(w/2-.036),gap0-.211,z,.069,.219,h,white)
  b.block(x,gap0-.196,z+h-.031,w,.181,.055,belt)
  if front or (i+k)%4==0:
   b.block(x,.796,z+h+.174,w+.059,.038,.134,belt)
 # Freestanding white lattice of projected shade fins and interstorey shelves.
 for j in range(n+1):
  x=-length*.5+j*step
  w=.213 if j in (0,n) else .163
  b.block(x,.38,-.069,w,.921 if not front else 1.098,head-.233,white)
  b.block(x,-.046 if not front else -.171,.128,w+.018,.152,head-.43,white)
  b.block(x,.296,-.241,w+.061,1.168,.457,marble)
  b.block(x,.344,head-.422,w,1.14,.267,silver)
  for k in range(2,6):
   b.block(x,-.122 if not front else -.249,zlv(k)-.059,w+.005,.037,.133,belt)
 for k in range(2,7):
  z=zlv(k)
  b.block(0.,.406,z-.209,length+.118,1.306,.226,white)
  b.block(.0,-.203,z+.007,length-.021,.093,.032,sill)
  if front or k in [2,4,6]:
   b.block(0.,.377,z-.994,length-.077,1.171,.137,white)
 b.block(0.,.822,head-.107,length+.254,.684,.144,sill)
 place(b,o,*mid(p,q),0,yaw)
def corner(b,d):
 # Recessed side door behind the three forward stacks of paired casements.
 x0=B*d;xt1=C*d;xc=(x0+xt1)*.5;w=C-B
 b.block(d*(B-.14),.5*(a1+a2),-.207,.352,a2-a1+.036,flank+.197,gray)
 pg=box(xc-w*.5,-.14,xc+w*.5,flank)-rectangle(xc,.63,1.675,2.823)
 solid_xz(b,pg,a2,.334,gray)
 for k in range(2,7):
  z=zlv(k)-.087
  b.block(xc,a2-.02,z,w+.031,.074,.191,belt)
  b.block(d*(B+.034),(a1+a2)*.5,z,.059,a2-a1+.04,.187,belt)
 for j in range(4):
  z=soil0+(j+1)*(first-soil0)/4
  yd=a2-2.237+.341*j
  b.block(xc,yd,.049,2.513,.349,z-.055,marble)
  b.block(xc,yd-.009,z-.013,2.536,.363,.026,white)
 b.block(xc,a2-.353,.041,2.537,1.077,first-.041,marble)
 for e in [-1,1]:
  xc1=xc+1.377*e
  b.block(xc1,a2-.956,.041,.241,2.148,first+.019,gray)
  for i in range(4):
   b.block(xc1,a2-2.167+i*.307,.007,.236,.424,.332+i*.129,marble)
  b.block(xc1,a2-1.089,first+.04,.262,1.787,.071,sill)
 doorway(b,xc,a2+.192,first,1.564,2,2.313,'伯川窗7')
 b.block(xc,a2+.368,first-.09,1.701,.215,2.927,shade)
 b.block(xc,a2+.172,first+2.464,1.607,.13,.271,'伯川窗6')
 b.block(xc,a2-.524,3.702,2.493,1.462,.212,extr)
 b.block(xc,a2-.547,3.879,2.67,1.56,.073,iron)
 for e in [-1,1]:
  b.block(xc+.656*e,a2-.489,3.676,.41,.181,.028,'伯川灯5')
 b.block(xc,a2-.056,3.22,.654,.129,.193,iron)
 # Corner return at the beginning of the long wall of windows.
 b.block(xt1-d*.132,a2+.408,-.169,.349,.838,flank+.122,gray)
 for k in range(2,7):b.block(xt1+d*.052,a2+.414,zlv(k)-.079,.043,.858,.178,belt)
def reading():
 glasslab()
 for d in [-1,1]:
  word='东'if d>0 else'西';g=word+'翼阅览区'
  rec.chapter('伯川 · '+word+'侧窗格','READING ROOMS  /  '+('EAST'if d>0 else'WEST'),Q.xyz(27.43*d,20.22,9.87),77,18,-26 if d>0 else -154,47*d,6,.274)
  def span(b,p,q,*args,**kw):screen(b,*((p,q)if d>0 else(q,p)),*args,**kw)
  b=Mesh()
  span(b,(A*d,a1),(B*d,a1),3,side,1,313313+d,True)
  corner(b,d)
  send(b,word+'南端三列竖窗与便门','把'+word+'侧三列窗框从入口平面后退，在转角添四级踏步和带檐侧门',g)
  b=Mesh()
  for k,(y,r)in enumerate([(a2+.821,25.629),(27.367,a3+.017)]):
   span(b,(C*d,y),(C*d,r),8,flank,k+2,51467+k*41+163*d)
   send(b,word+'廊 · 窗带'+str(k+1),'依侧立面窗格数和进深布置第'+str(k+1)+'段竖向遮阳，窗后加顶灯和卷帘',g,former)
   b=Mesh()
  b.block(d*(C-.167),26.502,-.146,.422,1.744,flank+.177,gray)
  b.block(d*(C-.524),26.514,.13,1.376,.293,flank-.213,iron)
  for i in range(5):
   b.block(d*(C+.049),26.472,zlv(i+2)-.063,.065,1.796,.169,belt)
   for j in range(2):
    b.block(d*(C+.195),26.496+.392*(j-.5),zlv(i+1)+1.522,.109,.119,.308,extr)
  # Expansion joint with a covered rainwater pipe.
  b.cyl(d*(C+.209),26.522,.196,.083,flank-.512,extr,12)
  for k in range(11):
   b.block(d*(C+.117),26.522,.503+k*2.104,.224,.19,.041,sill)
  b.tube((d*(C+.209),26.522,.244),(d*(C+.421),26.522,.136),.083,extr,12)
  send(b,word+'翼立管','在两排窗阵之间预留伸缩缝和带卡箍的竖管',g)
  b=Mesh()
  span(b,(C*d,a3),(40.109*d,a3),5,flank,6,42119+d)
  x0=d*(40.109+D)*.5
  b.block(x0,a3+.184,-.229,D-40.109,.397,flank+.251,gray)
  for k in range(5):
   b.block(x0,a3-.015,zlv(k+2)-.071,D-40.109+.083,.082,.181,belt)
   if k==0:b.block(d*(D-.071),a3+.47,-.192,.274,.975,flank+.22,gray)
  b.block(x0,a3+.18,flank-.039,D-40.109+.052,.479,.104,iron)
  send(b,word+'翼转折处','延续端部书库的五列遮阳格，下方一直落到基座',g)
  rec.take('从'+word+'侧便门复核窗楣、支承和落水管的位置',6,True,True)

