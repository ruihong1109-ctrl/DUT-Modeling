"""The northern pair of pylons and the avenue. Structural dimensions from
the official 2019 report, the rest estimated from the head-on photograph.
Local -y points north, names placed on the outside face of the marble.
"""
from paving import *
from craft import paver
from masonry import solid_xz
import newgategrade as ng
import soil,urban,arbor,hedgerow,hedgeball,lanes
import site_data as sd
from architecture import wordmark,lettermesh,glyph
from shapely.ops import unary_union
from shapely import affinity
from random import Random
import math
import numpy as np
Q=Frame(ng.X,ng.Y,ng.Z,ng.A)
ref='https://xygzc.dlut.edu.cn/info/1006/7186.htm'
NG=NORTH+'/新北门与红凌路'
rng=Random(742521)
co=9.389
def c(n):return '新北门 · '+n
def ink():
 if c('理石0') in mats:return
 lanes.coat();urban.walls()
 for kind,pal,depth,sc in [('理石','b8aa96 d0c4ae cbbca8 d1c3ad cbbda6 c4b498',.0012,4.471),('花岗岩','777978 585957 858781 989a96 aaaba6 6c716f a3a49c 696759 808179 66696d 979794 8a8d85',.00261,47.367),('卵石砖','a29b92 a2998e a69a91 aaa196 999187 a4968b',.00283,49.535),('路边石','d2ccc6 bbb4b0 ccc3b9 c8c3b8 c7c1b8',.00164,26.818)]:
  for i,col in enumerate(pal.split()):
   m=material(c(kind+str(i)),col,.631 if kind!='理石'else .476,.018,.0,.423 if kind!='理石'else .243,sc,depth)
   if kind=='理石':
    nt=m.node_tree
    tx=next(n for n in nt.nodes if n.type=='TEX_NOISE')
    tx.inputs['Distortion'].default_value=.651;tx.inputs['Detail'].default_value=5.823
 for k,col,r,m,grain,sc in [('石边','b0997d',.478,.041,.184,3.12),('基座','363338',.411,.043,.381,32.17),('深缝','44423c',.812,.01,.214,13.6),('白牌','e0e2e5',.368,.375,.02,17.96),('书法','242033',.358,.431,.021,23.95),('框条','352f32',.391,.466,.08,31.702),('黑金','282422',.421,.442,.213,38.58),('银边','b7b6ad',.287,.619,.119,32.71),('小屋玻璃','465567',.137,.311,.061,13.703),('行车路面','444747',.822,.031,.446,13.06),('扇纹','615f56',.677,.055,.287,26.97),('反光红','ba3020',.427,.32,.11,27.82)]:
  material(c(k),col,r,m,.0,grain,sc,.0011)
 material(c('透光带'),'eee5dc',.447,.167,.233)
def send(b,n,t,g='门柱',bevel=0):
 info={'照片及尺寸':ref,'参考时段':'2019年通车实拍、2021年夏季照片、2023年到校侧拍。2026年5月校方交通图仅核对入口位置。','正面参考':'https://news.sina.com.cn/c/2021-06-30/doc-ikqcfnca4196737.shtml','侧面参考':'https://note.com/lin_fenxiang/n/na453225f95ef','尺度':'门柱 7 m，入口铺地 17 m，单向车道 7 m，中央绿带 2.2 m。横向尺寸、地面坡度和板材规格由照片比例估测。'}
 ob=Q.put(b,'新北门 · '+n,NG+'/'+g,bevel=bevel,info=info)
 rec.take(t,6)
 return ob
def plinth(b,w,d,l,h,mat,inset=.0):
 vals=[(-1,-1),(1,-1),(1,1),(-1,1)];i=len(b.v)
 for off,z in [(0.,l),(inset,l+h)]:b.v.extend((a*(w*.5+off),p*(d*.5+off),z)for a,p in vals)
 for j in range(4):
  k=(j+1)%4;b.face((i+j,i+k,i+k+4,i+j+4),mat)
 b.face((i+3,i+2,i+1,i),mat);b.face((i+4,i+5,i+6,i+7),mat)
def stonePiers():
 ink()
 rec.chapter('新北门 · 双柱','NEW NORTH ENTRANCE',Q.xyz(0.,0,3.113),32.478,13,47,53,8,.183)
 for side in [-1,1]:
  b=Mesh();x=side*co
  z=.064
  # A narrow, taller front pier and two short returns. The 2021 image
  # resolves the white insets on the returns and the double cap mouldings.
  b.block(0,0,-.592,2.614,2.529,.846,c('理石2'))
  b.block(0,0,.217,2.563,2.512,.254,c('基座'))
  b.block(0,0,.456,2.54,2.529,.053,c('黑金'))
  b.block(0,0,.494,2.287,1.881,4.99,c('深缝'))
  for sg in [-1,1]:
   for j in range(4):
    b.block(sg*.943,0.,.503+1.009*j,.584,1.989,.993,c('理石'+str(rng.choice([1,2,3]))))
   b.block(sg*.961,0.,4.517,.651,2.062,.954,c('框条'))
   b.block(sg*.966,0.,4.552,.711,2.099,.078,c('框条'))
   b.block(sg*.966,0.,5.367,.747,2.142,.091,c('框条'))
   b.block(sg*1.299,.0,4.656,.045,1.861,.685,c('透光带'))
   b.block(sg*1.328,.0,4.619,.032,.071,.768,c('框条'))
   for k in [-1,1]:
    b.block(sg*1.301,k*.977,4.617,.064,.083,.814,c('框条'))
    b.block(sg*.982,k*1.051,4.648,.445,.048,.701,c('透光带'))
   b.block(sg*1.022,.0,5.434,.699,2.246,.193,c('理石1'))
   b.block(sg*1.023,.0,5.624,.714,2.268,.047,c('石边'))
  b.block(0,0,.503,1.527,2.307,5.982,c('理石3'))
  for k in [-1,1]:
   b.block(0,k*1.146,6.271,1.542,.079,.081,c('石边'))
  plinth(b,1.528,2.334,6.307,.135,c('石边'),.066)
  plinth(b,1.669,2.471,6.433,.077,c('理石0'),-.023)
  plinth(b,1.637,2.419,6.501,.172,c('理石4'),.106)
  plinth(b,1.857,2.643,6.663,.067,c('石边'))
  plinth(b,1.852,2.647,6.721,.279,c('理石1'))
  place(b,0,x,.0,z)
  send(b,'门柱 · '+('西' if side>0 else '东'),'竖起七米高的门柱，按近照逐层排列深色石座、干挂面板和压顶线脚',bevel=.0048)
 b=Mesh()
 for side in [-1,1]:
  x=co*side
  for sg in [-1,1]:
   b.block(x,sg*1.164,1.19,1.014,.109,4.484,c('石边'))
   b.block(x,sg*1.216,1.251,.938,.026,4.352,c('基座'))
   b.block(x,sg*1.237,1.276,.903,.025,4.303,c('白牌'))
   for i in [-1,1]:
    for z in [1.492,5.472]:
     b.tube((x+i*.393,sg*1.239,z),(x+i*.393,sg*1.254,z),.011,c('银边'),8)
 send(b,'竖式匾额','给朝向软件园路的两块校名牌收口，并安装金属边框')
 mats0=wordmark();cuts=[84,119,155,189,220,253,284]
 for side in [1,-1]:
  b=Mesh();x=co*side
  title='大连理工大学'+('研究生院'if side<0 else '')
  d=4.016/len(title)
  for j,ch in enumerate(title):
   for sg in [-1,1]:
    shape=mats0.intersection(box(cuts[j],-52,cuts[j+1],2))if j<6 else glyph(ch)
    l,t,r,u=shape.bounds
    factor=(.892,1.0,.932,.742,.972,.923)[j] if j<6 else .863
    f=min(d*.839/max(.081,u-t),.633/max(.081,r-l))*factor
    lettermesh(b,shape,x,sg*1.248,5.478-d*(j+.5),(r-l)*f,(u-t)*f,c('书法'),.014,0 if sg<0 else pi)
  send(b,'校名 · '+title,'将「'+title+'」的各字对齐竖向中心，保留每一笔的宽窄和收锋')
 rec.take('从校外正面比照两块竖牌、窗带和压顶',7,True,True)
def gatehouse():
 ink()
 b=Mesh()
 rec.chapter('新北门 · 石带','THRESHOLD',Q.xyz(0,-2.184,2.317),29.716,16,116,-43,7,.237)
 # Two setback glass sides enclose the booth. Split stone bands below
 # a floating canopy carried on narrow square-section posts.
 material(c('压边'),'27272a',.26,.533)
 material(c('玻璃反射'),'697777',.101,.602,glass=True)
 material(c('岗亭内侧'),'776a60',.654,.021)
 material(c('线脚阴面'),'76695c',.611,.019)
 y0=4.883
 def box0(x,y,z,w,d,h,t):
  b.block(x,y0+y,z,w,d,h,c(t))
 box0(0,0,-.451,2.108,3.12,.679,'基座')
 box0(0,0,.224,1.878,2.958,.801,'深缝')
 for sg in [-1,1]:
  for i in [-1,1]:
   box0(sg*.957,i*.741,.26,.082,1.465,.678,'理石1')
   box0(i*.496,sg*1.486,.26,.971,.068,.678,'理石2')
  box0(0,sg*1.53,.957,2.064,.134,.059,'银边')
 box0(0,0,.948,2.057,3.117,.156,'压边')
 box0(0,0,1.09,1.714,2.774,1.226,'岗亭内侧')
 for sg in [-1,1]:
  for j in range(3):
   box0(sg*.917,(j-1)*.972,1.062,.033,.949,1.268,'玻璃反射')
   box0((j-1)*.632,sg*1.452,1.059,.616,.034,1.286,'玻璃反射')
  for j in range(4):
   box0(sg*.956,(j-1.5)*.978,1.052,.109,.065,1.346,'框条')
   box0((j-1.5)*.637,sg*1.489,1.062,.048,.087,1.344,'框条')
  box0(sg*.968,0,2.074,.071,2.991,.043,'框条')
  box0(0,sg*1.491,2.074,2.015,.057,.043,'框条')
 box0(0,0,2.307,2.076,3.113,.137,'压边')
 box0(0,0,2.438,2.033,3.079,1.045,'线脚阴面')
 for j in range(2):
  for sg in [-1,1]:
   h=2.459+j*.537
   for k in [-1,1]:
    box0(k*.527,sg*1.573,h,1.047,.063,.432,'理石2' if j==0 else '理石1')
    box0(sg*1.036,k*.779,h,.067,1.549,.429,'理石1')
   box0(sg*1.039,.0,h+.418,.126,3.222,.091,'框条')
   box0(.0,sg*1.581,h+.418,2.113,.106,.091,'框条')
 for i in [-1,1]:
  for j in [-1,1]:box0(i*.863,j*1.381,3.475,.101,.111,.287,'压边')
 box0(.0,.0,3.728,2.499,3.669,.09,'压边')
 box0(.0,.0,3.811,2.513,3.696,.032,'黑金')
 send(b,'中央小屋','按两次现场照片调整中央小屋的高度、玻璃三分格、阴缝和挑檐','门柱',.0041)
 b=Mesh()
 # Four separate arms; pale removable guides visible on the 2021 photo.
 for side in [-1,1]:
  for x0 in [1.385,7.957]:
   x=side*x0;t=side if x0<2 else -side
   z=grade(x,.612)+.012
   b.block(x,.617,z-.171,.447,.647,.245,c('基座'))
   b.block(x,.617,z+.046,.322,.546,1.114,c('框条' if x0>2 else '线脚阴面'))
   b.block(x,.617,z+1.114,.337,.556,.085,c('黑金'))
   b.block(x,.29,z+.192,.079,.061,.723,c('银边'))
   b.cyl(x,.313,z+.989,.062,.074,c('透光带'),12)
   b.block(x+t*1.578,.613,z+.972,3.178,.076,.088,'white')
   for j in range(14):b.block(x+t*(j+.575)*.221,.613,z+.974,.093,.079,.088,c('反光红'))
  for k in range(4):
   x=side*4.61;y=1.241+k*2.245;z=grade(x,y)+.009
   for sign in [-1,1]:
    u=y+sign*1.044
    b.block(x,u,grade(x,u)+.006,.298,.285,.088,c('黑金'))
    b.block(x,u,grade(x,u)+.064,.093,.089,.582,'white')
   for dz in [.145,.487]:
    b.beam((x,y-1.04,grade(x,y-1.04)+dz),(x,y+1.04,grade(x,y+1.04)+dz),.052,'white')
   for j in range(10):
    v=y+(j-4.5)*.202
    b.block(x,v,grade(x,v)+.137,.022,.028,.356,'white')
 send(b,'入口构件','根据公开照片分开四条出入车道，补上矮白色分道栏和反光条')
def starters():stonePiers();gatehouse()

def grade(x,y):return ng.grade(x,y)
def lifted(b,n,step,g='进校大道'):
 patchheight(b,0,grade)
 arr=np.asarray(b.v,dtype='d');arr[:,0]+=ng.bend(arr[:,1]);b.v=arr.tolist()
 return send(b,n,step,g)
def roadskin():
 ink()
 rec.chapter('新北门 · 马蹄石','GRANITE SETTS',Q.xyz(2.,-7.961,1.04),26.348,48,53,71,7,.184)
 area=Polygon([(-8.136,-15.934),(8.136,-18.454),(8.136,.081),(-8.136,.081)])
 # A irregular running bond, corners independently clipped on the road side.
 w=.1463;d=.1237;cnt=0;pals=[c('花岗岩'+str(i))for i in range(12)]
 for j in range(3):
  b=Mesh();y0=-18.47+j*6.187;y1=y0+6.187
  s0=box(-8.138,y0,8.138,y1).intersection(area)
  if j==2:s0=s0-box(-1.063,-1.81,1.063,.2)
  n0=count['paver']+count['paver_cut']
  for t in np.arange(y0,y1,.367):
   b.extrude(box(-9.,t,9.,min(t+.367,y1)).intersection(s0),-.237,.236,c('深缝'))
  tessellate(b,s0,.012,w,d,lambda i,j,x,y:rng.choice(pals),center=(0,.081),detail=2,base=False,stagger=.5,pitch=.009,thick=.093,seed=8067+j)
  cnt+=count['paver']+count['paver_cut']-n0
  lifted(b,'马蹄石 '+str(j+1),'分段铺设花岗岩马蹄石，顺软件园路的斜边收口' if j==0 else '逐块调整色差与倒角，保留错半砖的砌缝')
 print('NORTH GATE',cnt,'setts',17.,'metres',flush=True)
 b=Mesh()
 def almost(x,y):
  return max(0.,min(1.,(y-117.716)/18.418))
 for a in np.arange(.081,137.02,.592):
  z=min(137.,a+.592)
  if z-a<.001:break
  wa=8.10-2.711*almost(0.,a);wb=8.10-2.711*almost(0.,z)
  for delta in [-1,1]:
   b.extrude(Polygon([(delta*1.1,a),(delta*wa,a),(delta*wb,z),(delta*1.1,z)]),-.175,.183,c('行车路面'))
  b.block(.0,(a+z)*.5,-.175,2.2,z-a,.183,c('行车路面'))
 for side in [-1,1]:
  for ofs in [.191,6.847]:
   x=side*(1.1+ofs)
   for y in np.arange(2.104,117.624,.51):
    b.block(x,y,.007,.12,.5101,.0028,'路漆 · 白')
  for i in range(22):
   x=4.6*side;y=4.711+5.147*i
   for j in range(5):b.block(x,y+.542*j,.007,.131,.5422,.0029,'路漆 · 白')
  for i in range(2):
   x=(2.817+i*3.5)*side
   for y in [17.377,61.731,105.311]:
    mark=Polygon([(-.097,-1.609),(.097,-1.609),(.097,.482),(.517,.482),(.0,1.67),(-.517,.482),(-.097,.482)])
    if side<0:mark=affinity.rotate(mark,180,origin=(0,0))
    # Right-hand traffic; +x is west and travels south along the west carriageway.
    b.extrude(affinity.translate(mark,x,y),.008,.003,'路漆 · 白')
 for k in range(4):
  y=121.31+k*.81
  b.block(0,y,.007,1.287,.184,.0034,'路漆 · 白')
 lifted(b,'单侧七米车道','两边各排两条行车带，向南顺原红凌路坡面回落，保留绿化带宽度')
 # A 2.2 m wide median with .074 m³ solid kerbs and rounded noses.
 b=Mesh()
 for lo,hi in [(-2.146,3.317),(6.475,118.462)]:
  pg=LineString([(0.,lo+1.1),(0.,hi-1.1)]).buffer(1.1,quad_segs=23)
  for yy in np.arange(lo,hi,.59):
   b.extrude(pg.intersection(box(-1.112,yy,1.112,min(hi,yy+.591))),-.319,.461,'earth',top='midsoil')
  length=hi-lo-2.2;num=max(1,round(length/.944));height=.074/(.219*(length/num-.007))
  for sg in [-1,1]:
   for j in range(num):paver(b,sg*.99,lo+1.1+(j+.5)*length/num,.209,.226,length/num,c('路边石'+str(rng.randrange(5))),.007,.005,height,2)
   cen=(lo+1.1 if sg<0 else hi-1.1)
   for i in range(8):
    a=i*pi/8+.003;b0=(i+1)*pi/8-.003
    pts=[(1.102*cos(t),cen+sg*1.102*sin(t))for t in np.linspace(a,b0,8)]
    pts.extend([(.883*cos(t),cen+sg*.883*sin(t))for t in np.linspace(b0,a,8)])
    b.extrude(Polygon(pts),-.179,.388,c('路边石'+str(rng.randrange(5))))
 lifted(b,'中央分隔带','直边基石按每块 0.074 立方米推回深度，圆角以独立弧形石收口')
 rec.take('核对两侧行车道、门柱和上方校名牌的投影关系',6,True,True)
def pattern():
 ink();rec.chapter('新北门 · 卵石方砖','FOOTWAY',Q.xyz(-9.168,14.131,-.101),21.917,41,137,41,6,.193)
 for sg in [-1,1]:
  b=Mesh()
  bound=Polygon([(sg*8.107,-17.194-.15486*8.107*sg),(sg*12.552,-17.194-.15486*12.552*sg),(sg*12.552,115.379),(sg*8.104,115.379)])
  beds=unary_union([box(sg*8.532,j*6.429+5.706,sg*9.926,j*6.429+7.112)for j in range(17)])
  # A pebble-textured tiled footway with paired diagonal borders. The
  # exact motifs are not recoverable from the frontal picture.
  bound=bound-beds
  for j in range(4):
   st=-19.+j*34.1;u=min(st+34.101,115.393)
   p=bound.intersection(box(-15.,st,15.,u))
   for y in np.arange(st,u,.731):
    b.extrude(p.intersection(box(-15.,y,15.,y+.731)),-.271,.393,c('深缝'))
   def tint(i,j,x,y):
    i=abs(i+int(i<0))
    z=(j+3)%18
    w=abs(9-z)
    if abs(i-5)==w-1 and w<6 or i in [0,10] and j%3==1:return c('扇纹')
    return c('卵石砖'+str(rng.randrange(6)))
   tessellate(b,p,.143,.398,.398,tint,(8.107*sg,.0),detail=(2 if j==0 else 1),pitch=.008,base=False)
  for j in range(17):
   x=sg*9.229;y=j*6.429+6.409
   b.block(x,y,-.321,1.402,1.411,.423,'earth',top='midsoil')
   for s0 in [-1,1]:
    b.block(x+.642*s0,y,.016,.124,1.396,.161,c('路边石'+str(j%5)))
    b.block(x,y+.638*s0,.019,1.174,.124,.158,c('路边石'+str((j+3)%5)))
  for y in np.arange(-17.147-.15486*sg*8.11,114.667,.899):
   paver(b,sg*8.156,y+.449,.1547,.158,.899,c('路边石'+str(rng.randrange(5))),.009,.006,.337,2)
  lifted(b,'卵石方砖 '+('西' if sg>0 else '东'),'按卵石豆沙色方砖分块铺人行道，嵌入深色斜纹，在树位处留出土面')
 exclude(Q,box(-21.,-19.673,14.,138.867))
def paving2():starters();roadskin();pattern()


def plantline():
 import season
 ink()
 from lxparks import cane,ties,paints
 paints()
 grp=NG+'/行道树与绿带'
 rec.chapter('新北门 · 进校树阵','BOX AND RED MAPLE',Q.xyz(-.8,21.,3.117),53.569,26,111,-45,8,.33)
 # Place hedges in the 2.2 m median, including the short rounded nose.
 def soilz(x,y):return grade(x-ng.bend(y),y)+.123
 for off in [-.436,.436]:
  for lo,hi,di in [(-1.381,3.106,1),(6.756,12.79,1),(12.79,117.669,0)]:
   pp=LineString([(ng.bend(v)+off,v)for v in np.linspace(lo,hi,2+int((hi-lo)*.967))])
   hedgerow.row(Q,grp,pp,soilz,.789,.548,'嫩绿',di,477+round(lo+7*off))
 rec.take('围着两端的圆弧栽小叶黄杨，再顺道路中线调整两排绿篱的根部',6)
 r=Random(89731)
 b=Mesh()
 # Keep a common mesh for the two seasons. Change only the slots on the
 # autumn copies so the silhouette and their trunk ties remain coincident.
 for i in range(17):
  y=12.792+i*6.343;x=ng.bend(y)
  z=soilz(x,y)+.002
  h=r.uniform(6.278,8.392);w=r.uniform(3.349,4.438)
  if i==0:h=5.776;w=3.144
  angle=r.uniform(0,2*pi)
  tree=arbor.grow(*Q.xyz(x,y,z),'maple',h,w,55644+i,grp+'/夏季',angle+Q.a,1 if i<5 else 0)
  other=add_inst(tree.data,'北美红枫 · 秋色',grp+'/秋季',tuple(tree.location),angle+Q.a,tuple(tree.scale))
  for sl in other.material_slots:
   k=sl.material.name
   if k.startswith('冠叶 · maple'):
    k=k.replace('maple','redmaple')
    arbor.matready(k);sl.link='OBJECT';sl.material=mats[k]
  season.switch(tree,'autumn',False);season.switch(other,'autumn',True)
  tree['树种']='北美红枫';tree['色叶']=other.name;other['绿叶']=tree.name
  # The first rings come from the central stem before lateral shoots.
  n=11 if i<5 else 5
  j=5 if i<5 else 1
  p=np.array([tuple(tree.data.vertices[j*n+k].co)for k in range(n)])*np.asarray(tree.scale)
  cx,cy,dz=p.mean(axis=0)
  cx,cy=move2(x,y,angle,cx,cy)
  rad=float(np.linalg.norm(p-p.mean(axis=0),axis=1).mean())
  ties(b,cx,cy,dz+z,rad)
  for j0 in range(3):
   a=j0*2*pi/3.+pi*.5+r.uniform(-.137,.133)
   u,v=move2(x,y,a,.796,0.)
   cane(b,(u,v,soilz(u,v)-.145),(*move2(cx,cy,a,rad*.826,0),z+dz+.062),.030)
 send(b,'枫树三脚撑','沿分隔带挖树穴，竹竿下端埋入土中，上端在每一棵枫树的主干上扎紧','行道树与绿带')
 b=Mesh()
 for sg in [-1,1]:
  for j in range(17):
   y=j*6.429+6.409;x=sg*9.229
   root=grade(x,y)+.092
   width=r.uniform(3.812,5.671)
   if sg>0 and 57.<y<95.:width*=.821
   p=Q.xyz(x+ng.bend(y),y,root)
   typ='plane' if j%4==3 else 'broad'
   arbor.grow(*p,typ,r.uniform(7.534,10.421),width,12389+sg*21+j,grp,r.uniform(.0,pi*2),1 if j<5 else 0)
   for k in range(8):
    t=r.random()*pi*2;d=r.uniform(.197,.461)
    xx,yy=move2(x,y,t,d,.0)
    b.sphere(xx+ng.bend(yy),yy,grade(xx,yy)+.097,.083,.062,.014,c('基座') if k%4==1 else 'midsoil',7,3)
 send(b,'树池','给两边各十七个方形树盘补齐阔叶行道树及根部的碎石','行道树与绿带')
 b=Mesh()
 for sign in [-1,1]:
  for j,y in enumerate([9.632,35.356,61.072,86.793,112.47]):
   x=8.635*sign;u=x+ng.bend(y)
   lanes.pole(b,u,y,grade(x,y)+.129,-sign*pi*.5,7.641)
  for i in range(8):
   y=13.531+13.112*i;x=sign*7.753
   for j in range(19):
    u=x+ng.bend(y);v=y+.034*(j-9);h=grade(x,v)
    b.block(u,v,h+.005,.244,.034,.004,c('黑金'))
    b.block(u,v,h+.008,.244,.012,.005,'路漆 · 灰铁')
 send(b,'路灯和排水箅子','让路灯错开树干，沿横坡最低处加雨水箅子','进校大道')
 rec.take('转向新北门内侧，核对中央隔离带、门前小屋和树阵的位置',8,True,True)
def finished():paving2();plantline();boundaryPlanting()

def boundaryPlanting():
 ink()
 rec.chapter('新北门 · 树荫下的边界','NORTH STREET',Q.xyz(4.76,-.144,2.28),35.534,17,-87,42,6,.210)
 def z(x,y):return soil.floor(*Q.xy(x,y))-Q.z
 b=Mesh()
 # Low curb and screened western edge. The verticals follow the
 # slope while each short handrail has two precisely seated ends.
 def fence(pts,h=1.79):
  for p,t in zip(pts,pts[1:]):
   distance=math.dist(p,t);n=ceil(distance/2.12)
   for j in range(n):
    a,d=mid(p,t,j/n),mid(p,t,(j+1)/n)
    za=z(*a);zd=z(*d)
    if j==0:b.block(*a,za-.056,.116,.116,h+.126,c('黑金'))
    b.block(*d,zd-.056,.116,.116,h+.126,c('黑金'))
    b.beam((*a,za+.065),(*d,zd+.065),.236,c('路边石2'),.232)
    for v in [.317,h-.237,h-.087]:
     b.beam((*a,za+v),(*d,zd+v),.053,c('黑金'))
    for k in range(13):
     x,y=mid(a,d,(k+.5)/13)
     zz=za+(zd-za)*(k+.5)/13
     b.block(x,y,zz+.17,.03,.033,h-.153,c('框条'))
 fence([(10.614,.803),(12.911,1.011),(13.059,10.375),(12.971,18.348),(11.56,46.67),(11.21,62.47),(10.831,83.6)])
 fence([(-10.628,.752),(-12.91,1.52),(-13.23,3.833)],1.586)
 send(b,'门柱以外的矮缘与围栏','把两侧金属细竖杆落在基座上，过转角时保持上缘连续','门侧')
 grp=NG+'/门侧'
 hedgeball.coat()
 for j,path in enumerate([[(14.096,1.094),(14.11,18.327),(14.986,31.823)],[(14.731,32.),(13.655,54.76),(13.583,78.941)],[(13.841,-.34),(17.893,-.383),(23.252,-.936)], [(-16.637,13.134),(-16.391,33.734),(-16.941,48.522)]]):
  hedgerow.row(Q,grp,LineString(path),z,1.893,1.513 if j<3 else .938,'常青',0,3122+j)
 r=Random(88716)
 for j in range(22):
  x=r.uniform(13.92,15.013);y=1.41+j*1.577
  hedgeball.shrub(grp,Q.xyz(x,y,z(x,y)+.012),(r.uniform(2.11,2.614),r.uniform(2.193,2.71),r.uniform(1.684,2.855)),r.choice(['青','暖']),r.randrange(3),0,r.uniform(0,2*pi))
 rec.take('以较深的常青篱遮住右侧低墙，打散修剪灌木的体量和色调',6)
 items=[]
 for ix,(x,y,h,w) in enumerate([(15.413,2.972,10.923,5.418),(18.18,2.437,7.713,4.851),(15.536,8.188,14.114,5.969),(14.931,14.243,10.613,5.713),(16.121,20.81,11.39,5.803),(16.467,26.61,12.72,6.722),(18.569,33.434,12.831,7.119),(-14.451,10.632,10.415,5.687),(-17.172,16.391,11.126,6.548),(-17.273,22.713,10.361,5.624)]):
  items.append((x,y,h,w))
 for j in range(14):
  items.append((13.+r.uniform(-.457,2.701),41.63+6.23*j,r.uniform(8.2,13.41),r.uniform(5.446,7.93)))
  items.append((-17.61+r.uniform(-.682,.491),29.94+6.051*j,r.uniform(7.694,11.968),r.uniform(5.113,7.243)))
 for j in range(7):items.append((r.uniform(14.714,16.252),29.366+5.121*j,r.uniform(8.365,14.79),r.uniform(5.916,8.118)))
 for j in range(9):items.append((r.uniform(20.43,24.651),37.573+6.768*j,r.uniform(8.981,13.633),r.uniform(6.827,8.89)))
 for i,(x,y,h,w)in enumerate(items):
  p=Q.xy(x,y)
  if sd.bunion.distance(Point(p))<.416*w or sd.roadpg.distance(Point(p))<.96:continue
  arbor.grow(*p,soil.floor(*p)-.039,r.choice(['plane','broad','maple','broad']),h,w,77432+i,grp,r.uniform(0,pi*2),1 if i<10 else 0)
 rec.take('照着夏季侧面照片补入路边高树，留出后方楼顶和窗格',6)
 # A shallow stone-framed wing at the east pier, from the visible return
 # on the campus archive. Only the visible two bays are interpreted.
 b=Mesh()
 b.block(-14.951,3.948,-1.1,4.627,4.683,1.19,c('基座'))
 b.block(-14.951,4.139,.031,4.548,4.08,3.217,c('小屋玻璃'))
 for i in [-1,1]:
  b.block(-14.95+i*2.183,2.742,.082,.348,2.438,3.229,c('理石1'))
 for i in range(5):
  b.block(-14.95+(i-2)*.991,2.059,.067,.092,.111,3.253,c('框条'))
 b.block(-14.948,3.621,3.221,4.847,5.231,.271,c('石边'))
 b.block(-14.948,3.609,3.472,4.921,5.307,.111,c('黑金'))
 b.block(-14.954,1.544,.025,4.688,1.186,.11,c('路边石3'))
 ob=send(b,'门侧短檐 · 轮廓推定','依据通车照片左侧短檐，保留能辨认的局部轮廓，不延伸成完整门廊','门侧',.009)
 ob['说明']='低檐位置和纵深不确定，按实拍画面可见部分推定。'
 rec.take('对照门柱、花岗石入口及远处十三层楼的透视比例',8,True,True)

