"""Light coloured polished floor, central exhibition, wall lanterns and walnut shelving.
Interior fittings shown are representative. The door, concrete kerbs, room masses
and central circulation are in separate edit groups from the facade."""
from bcnorth import *
from botany import Variants
import lingxi,lxreading
g='天井与门厅'
hallphot='https://xygzc.dlut.edu.cn/info/1034/8618.htm'
booktable='https://lib.dlut.edu.cn/jb/info/2176/4116.htm'
finish_tiles=['书厅大理石'+str(i)for i in range(6)]
nut='书厅 · 胡桃木'
darknut='书厅 · 深棕染木'
mount='书厅 · 铜边'
lamp='书厅 · 灯带'
brick='伯川 · 内柱砖'
level=upper+.017
def bc_lighting():
 lingxi.lgm();lxreading.finishes()
 if nut in mats:return
 for k,c in enumerate('b8b6b1 c6c4be c3c2bb bcbab6 c3bfbb bcbebb'.split()):
  mat=material(finish_tiles[k],c,.154,.038,0,.462,9.369,.000143,True)
  tex=next(n for n in mat.node_tree.nodes if n.type=='TEX_NOISE')
  tex.inputs['Roughness'].default_value=.688
  tex.inputs['Detail'].default_value=8.
  tex.inputs['Distortion'].default_value=1.307
 material('书厅 · 灰带','75706c',.15,.085,0,.286,9.362,.00014,True)
 material('书厅 · 草绿釉','667439',.468,.122,.0,.411,23.478,.00016)
 material(nut,'7a4930',.347,.018,0,.473,17.36,.00027)
 material(darknut,'452f24',.292,.054,0,.372,19.387,.00031)
 material(mount,'a18454',.257,.719,0,.119,31.157,.00028)
 material(lamp,'ffebc6',.37,.022,5.91)
 material('书厅 · 灯笼','fff0cf',.324,.062,3.122)
 material('书厅 · 上层光','ffe3b2',.301,.044,2.261)
 material('书厅 · 指示灯','86aa62',.477,.089,1.871)
 brickkit(brick,'74675f 756861 787068 695d54 756860 7a6e61'.split(),'574b42',.225,.055,.0052)
def light(x,y,z,w,l,power,shade=(1.,.759,.512),offset=(0,0,-3.),n='书厅 · 面光',grp=g):
 data=bpy.data.lights.new(n,'AREA')
 data.shape='RECTANGLE';data.size=w;data.size_y=l
 data.energy=power;data.color=shade
 o=link(bpy.data.objects.new(n,data),G+'/'+grp+'/灯具');o.location=Q.xyz(x,y,z)
 o.rotation_euler=(Vector(Q.xyz(x+offset[0],y+offset[1],z+offset[2]))-o.location).to_track_quat('-Z','Y').to_euler()
 return o
def railingtrim(b,wx,y,z,angle,span,n):
 i=len(b.v)
 unit=span/n
 b.block(0.,.136,-1.233,span,.328,1.226,white)
 for h in [-1.238,-1.062,-.321,-.167,-.087]:
  b.block(0.,-.052,h,span,.103 if h<-.12 else .21,.137 if h<-.16 else .091,white if h<-.16 else darknut)
 for k in range(n+1):b.block((k-n*.5)*unit,-.036,-1.072,.097,.109,.781,white)
 b.block(0.,0.,1.212,span,.099,.05,darknut)
 place(b,i,wx,y,z,angle)
def inlet(b,x,y,z,h):
 b.block(x,y,z,.866,.821,h,brick)
 b.block(x,y,z,.911,.912,.233,'书厅 · 灰带')
 b.block(x,y,z+.196,.931,.944,.068,white)
 for n in (0,pi):
  start=len(b.v)
  b.block(0.,-.438,2.56,.319,.076,1.508,darknut)
  b.block(0.,-.573,2.572,.376,.294,1.127,'书厅 · 灯笼')
  for ht in (2.532,3.697):
   b.block(0.,-.556,ht,.406,.357,.051,darknut)
   b.block(0.,-.554,ht+.044,.393,.353,.024,mount)
  for j in (-1,1):
   b.block(j*.186,-.708,2.54,.021,.033,1.173,darknut)
   b.tube((j*.156,-.456,4.031),(j*.156,-.715,3.747),.012,darknut,6)
  place(b,start,x,y,z,n)
def fillbooks(b,r,k):
 # Double-sided low cabinet with 4 rows and two smaller showcases on top.
 b.block(0.,0.,0.,2.318,.639,.113,darknut)
 b.block(0.,.0,.031,2.324,.037,1.277,nut)
 for i in range(5):
  x=(i-2)*.579
  b.block(x,0.,.013,.028 if i in [0,4]else .018,.694,1.319,nut)
  if i not in (0,4):continue
  for j in [-1,1]:
   b.block(x+.018*(i/2-1),j*.169,1.028,.017,.276,.208,inside)
 for j in range(5):
  z=.105+.303*j
  b.block(0.,0.,z,2.341,.687,.027,nut)
  if j==4:continue
  for d in [-1,1]:
   for i in range(4):
    qty=r.uniform(.292,.528)
    x=(i-2)*.579+.029;end=x+qty
    while x<end-.022:
     thick=min(r.uniform(.022,.062),end-x);height=r.uniform(.174,.257)
     length=r.uniform(.129,.216)
     yy=d*(.31-r.uniform(.00,.032)-length/2)
     c='令希书脊'+str(r.randrange(18)if r.random()<.84 else k%4+13)
     b.block(x+thick/2,yy,z+.027,thick-.0017,length,height,c)
     if r.random()<.71:b.block(x+thick/2,yy+d*(length*.5+.0001),z+.067,thick-.004,.0017,.026,inside)
     x+=thick
 for i in range(9):
  x=(i-4)*.251
  for d in [-1,1]:
   if r.random()<.146:continue
   # Book inclined onto the folded acrylic easel, spine touches shelf.
   j=len(b.v);y=d*.204
   b.block(x,y,1.344,.165,.027,.24,'令希书脊'+str(r.randrange(18)))
   b.block(x,y+.014*d,1.511,.114,.0018,.039,inside)
   b.block(x,y-.015*d,1.357,.152,.005,.207,inside)
   tilted(b,j,(x,y,1.339),'X',d*.239)
   b.block(x,y-d*.046,1.343,.071,.036,.098,extr)
def scene_relief(b):
 # A small, freestanding carved panel with the main building in shallow relief.
 # Rebuilt in geometry from the visible centreline, never using the source image as a texture.
 for d in [-1,1]:
  b.block(d*1.06,0,.0,.108,.117,2.05,darknut)
  b.block(d*1.061,0,.0,.211,.795,.092,nut)
  b.block(d*1.061,0,.091,.147,.531,.064,nut)
  for j in [-1,1]:
   b.beam((d*1.061,.31*j,.093),(d*1.061,.0,.403),.053,darknut)
 for h in [.302,.659,2.014]:
  b.block(0.,0.,h,2.177,.096,.059,darknut)
 for k in range(-10,11):
  u=.0965*k
  b.block(u,0,.336,.041,.048,.309,darknut)
  b.block(u,0,.4+(k%2)*.107,.095,.093,.048,nut)
 b.block(0.,0.,.724,1.927,.062,1.241,nut)
 b.block(0.,-.031,.779,1.82,.01,1.117,'lxReflection6')
 b.block(0.,-.042,.775,1.82,.015,.404,'书厅 · 草绿釉')
 b.block(0.,-.069,1.095,1.737,.068,.382,marble)
 for k in range(-12,13):
  x=k*.0642
  for j in range(3):b.block(x,-.101,1.161+.114*j,.034,.016,.081,'伯川窗1')
 for k in range(-4,5):
  x=k*.0581
  b.cyl(x,-.134,1.118,.011,.352,belt,7)
 for j in range(4):b.block(0.,-.14,1.047+.019*j,.698-.063*j,.061,.021,white)
 b.block(0.,-.106,1.473,1.764,.071,.034,darknut)
 b.block(0.,-.138,1.472,.59,.077,.052,white)
 b.block(0.,-.114,1.518,.452,.086,.029,nut)
 b.cyl(.0,-.081,1.541,.0042,.198,iron,6)
 b.block(.047,-.082,1.663,.094,.011,.062,'书库 · 绯红')
 for x in [-.963,-.913,.913,.963]:b.block(x,0,.722,.017,.102,1.21,mount)
 for z in [.728,.769,1.9,1.946]:b.block(0,0,z,1.921,.116,.012,mount)
 for x in [-1.004,1.004]:
  for j in range(16):b.block(x,0,.735+j*.079,.095,.066,.037,nut)

def atrium():
 bc_lighting()
 rec.chapter('伯川 · 一楼到二楼大厅','BOCHUAN  /  ATRIUM',Q.xyz(0.,16.,8.),17,10,-64,32,8,.242)
 rec.view=lambda t:(Q.xyz(2.619-t*3.062,7.851+3.181*t,6.614+t*.35),Q.xyz(-.047,22.552,7.119),22.13)
 b=Mesh()
 central=box(-13.91,5.078,13.91,32.013)
 def tone(i,j,x,y):
  if abs(10.71-abs(x))<.323 or abs(y-9.471)<.211 or abs(y-31.516)<.337:return '书厅 · 灰带'
  return finish_tiles
 tessellate(b,central,level,.629,.63,tone,pitch=.0031,center=(.0,5.731),detail=2,thick=.038,grout=gap)
 # The geometry under the door is ramped into the lobby.
 for d in [1,-1]:
  b.block(d*13.921,18.546,upper-.003,.06,26.935,.022,extr)
 for y in (9.572,31.981):
  for d in [-1,1]:inlet(b,d*5.79,y,level,2*pitch-.267)
 for d in [-1,1]:
  for y in [15.481,25.467]:
   inlet(b,d*11.147,y,level,2*pitch-.251)
  for y in [9.491,32.053]:
   inlet(b,d*10.971,y,level,2*pitch-.217)
 send(b,'反光地面和通高灯笼','按展览现场的两次照片逐格铺设亮面石材，在灰砖方柱添壁灯',g,booktable)
 b=Mesh()
 for k in (3,4,5):
  z=zlv(k)
  for y,a in [(9.564,pi),(32.124,0)]:railingtrim(b,0,y,z,a,21.475,10)
  for d in (-1,1):railingtrim(b,d*10.73,20.844,z,-pi/2*d,22.631,11)
  if k==3:
   # The guard over the double-height entry, visible from the central atrium.
   railingtrim(b,0.,7.136,z,pi,16.463,8)
   railing(b,(-8.224,7.121,z),(8.224,7.121,z),1.225,silver,1.371,.232)
   sheet(b,.0,7.126,z+.11,16.467,1.093,glassdoor)
   for d in [-1,1]:
    railingtrim(b,d*8.223,6.111,z,-pi/2*d,2.048,2)
    railing(b,(8.223*d,3.663,z),(8.223*d,7.121,z),1.183,silver,1.73,.239)
 b.block(0.,6.431,8.459,16.623,3.121,.268,white)
 b.block(0.,8.605,8.437,21.462,1.863,.519,inside)
 for j in range(-4,5):
  x=1.779*j
  b.block(x,7.297,8.406,.21,4.103,.081,marble)
  b.block(x,7.297,8.398,.138,4.059,.036,lamp)
 for k in range(16):
  x=1.237*(k-7.5)
  for y in (5.691,8.614):
   b.cyl(x,y,8.396,.076,.071,extr,12)
   b.cyl(x,y,8.394,.063,.027,'书厅 · 上层光',12)
 for k in [-1,1]:
  light(k*3.614,7.226,8.323,6.363,3.561,714.,(1.,.832,.675),(0.,1.02,-3.35))
  light(k*3.174,4.012,8.197,5.37,.653,164.,(1.,.736,.473),(0.,-.92,-2.6))
 send(b,'白色壁板和顶灯','在每层围栏下装浅色压边和矩形板，按照门厅白光带排吊顶',g,booktable)
 shelves=Variants('伯川 · 双面期刊展示',G+'/'+g+'/矮书架',4,fillbooks,597131)
 for d in [-1,1]:
  for k in range(4):
   shelves.put(Q.xyz(d*3.261,10.264+2.345*k,level),Q.a+d*pi*.5,key=(k+1)%4)
 rec.take('在门和大厅之间制作双面期刊柜、顶层书托和高低不同的书册',8)
 b=Mesh()
 scene_relief(b);place(b,0,.0,23.471,level,0.)
 send(b,'木框立屏 · 主楼','给中厅制作一扇独立木屏，把主楼的屋檐、石柱和窗压成浮雕',g,hallphot)
 b=Mesh()
 for k in range(2,6):
  z=zlv(k)
  for d in [-1,1]:
   # A corridor-accessible entrance on either side of the central well.
   x=13.667*d;ht=pitch-.19
   for a,c in [(8.7,14.336),(16.759,23.903),(26.321,31.714)]:
    b.block(x,(a+c)/2,z,.181,c-a,ht,inside)
    b.block(x-d*.094,(a+c)/2,z,.027,c-a,.134,darknut)
    for t in range(round((c-a)/1.767)):
     y=a+1.767*(t+.5)
     b.block(x-d*.116,y,z+1.773,.039,1.341,.082,'书厅 · 灰带')
     for h in (.051,.462):
      b.block(x-d*.11,y,z+1.674+h,.092,1.343,.026,sill)
   for y in [15.547,25.112]:
    idx=len(b.v)
    doorway(b,0.,0.,z,2.347,2,2.45,glass)
    b.block(0.,0.,z+2.542,2.459,.211,ht-2.542,inside)
    b.block(0.,-.127,z+2.94,.734,.054,.156,'书厅 · 指示灯')
    place(b,idx,x,y,0.,-pi*.5*d)
   for j in range(5):
    y=11.821+j*4.473
    b.block(12.161*d,y,z+3.784,.48,2.54,.166,white)
    b.block(12.161*d,y,z+3.761,.344,2.379,.083,'书厅 · 上层光')
   for j in (0,1):light(d*12.112,15.112+j*10.692,z+3.661,2.057,8.247,291.,offset=(-d*.562,0.,-3.))
   # Ceilings in the side bays: no light is placed above the open truss.
   for x in (16.952,23.876):
    for y in [8.969,15.983,22.976,39.127]:
     for u in [-1,1]:
      b.block(x*d+u*1.649,y,z+3.702,.432,2.318,.212,'书库 · 矿棉')
      b.block(x*d+u*1.649,y,z+3.685,.354,2.275,.062,'伯川灯5')
  if k in (3,4):
   for x in [-4.938,4.938]:light(x,8.314,z+3.653,7.161,1.376,176.,offset=(0.,1.1,-3.1))
 for d in [-1,1]:
  for y in (14.071,23.847):
   x=6.982*d
   light(x,y,19.893,5.148,5.951,967.,(1.,.88,.731),offset=(-x*.356,0.,-5.))
   b.block(x,y,19.987,1.307,.175,.073,extr)
   b.block(x,y,19.956,1.274,.153,.041,'书厅 · 上层光')
   for x2 in [-.59,.59]:b.cyl(x+x2,y,20.047,.016,1.925,iron,7)
  for k in range(1,6):
   z=zlv(k)
   light(d*24.316,27.385,z+3.763,2.077,.423,147.,(1.,.817,.624),(0.,2.73,-1.93))
   if k<5:
    # Upper wall-mounted luminaire above the intermediate landing.
    x=d*24.316
    b.block(x,34.962,z+4.841,1.562,.163,.294,sill)
    b.block(x,34.871,z+4.863,1.496,.165,.231,lamp)
    light(x,34.681,z+4.937,1.49,.284,102.,(1.,.837,.677),(0.,-1.33,-2.53))
  for y in [59.271,64.952]:
   light(d*6.15,y,4.284,10.541,4.66,426.,(1.,.777,.541),n='过廊 · 顶灯',grp=north)
 send(b,'穿过天井的走廊','按平面沿两侧阅览室留出门洞，补入走廊灯和两处楼梯间的照明',g,planurl)
 rec.take('检查从入口看到的两列书柜和立屏正面',7,True,True)
def desks():
 rec.chapter('伯川 · 侧厅阅览位','THE CARRELS',Q.xyz(20.347,16.713,11.487),16,12,-122,37,6,.174)
 rec.view=lambda t:(Q.xyz(15.373+2.141*t,6.93+t*.413,10.812),Q.xyz(19.837+t,16.477,10.65),21.4)
 desks=Variants('伯川 · 四人阅读桌',G+'/阅览室/阅读桌',6,lxreading.groupdesk,189924)
 shelves=Variants('伯川 · 双列阅览架',G+'/阅览室/书架',5,lxreading.shelves,10736)
 for k in [3,4,5]:
  z=zlv(k)
  for d in [-1,1]:
   for j in range(6):
    y=9.118+j*3.439
    for u in [17.786,23.821]:
     desks.put(Q.xyz(u*d,y,z),Q.a+d*pi*.5,key=(j+k+int(u))%6)
   for y in [9.233,16.166,23.124,36.662]:
    for x in (15.317,20.98,26.284):
     for i in (-1,1):
      shelves.put(Q.xyz(x*d,y+i*.959,z),Q.a+d*pi*.5,key=(int(x+y)+k+int(i))%5)
   for y in (11.907,21.287):
    light(21.017*d,y,z+3.623,11.648,9.341,962.,(1.,.859,.671))
  rec.take('按第 %d 层东西两侧阅览室分配书架、阅读桌和座椅'%k,8)
 rec.take('从三楼东侧查看阅读桌、书架和走廊间距',6,True,True)
def bclobby():
 atrium();desks()

