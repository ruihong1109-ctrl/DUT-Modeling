"""East fir screen, terrace lights, west shade and the metasequoias by the pool.
Height, habit and palms clustered to match summer photographs from the library."""
from bccourt import *
import arbor,lanes,meadow,deodar
from shapely.geometry import Point
from math import dist,pi,cos,sin,atan2
import site_data
from collections import Counter
fol=G+'/树影'
ref='https://xygzc.dlut.edu.cn/info/1034/8849.htm'
placed=[]
def floor0(x,y):
 return soil.floor(*Q.xy(x,y))-Q.z
def plant(x,y,kind,H,W,lod,r,z=None,variant=None,grp='水杉林',url=ref):
 if z==None:z=floor0(x,y)
 if kind!='cedar':
  o=arbor.grow(*Q.xyz(x,y,z),kind,H,W,r.randrange(94171),fol+'/'+grp,r.uniform(0.,tau),lod,variant)
 else:
  o=deodar.grow(*Q.xyz(x,y,z),H,W,r.randrange(197514),fol+'/'+grp,r.uniform(0.,tau),lod,r.randrange(3) if variant==None else variant)
 o['种植依据']=url;placed.append((x,y));return o
def ball(x,y,z,w,H,shade,k,grp='球形灌木',lv=0):
 o=hedgeball.shrub(fol+'/'+grp,Q.xyz(x,y,z),(w,w*(.88+.119*cos(y)),H),shade,k%2,lv,Q.a+y*.1317)
 return o
def underlight():
 rec.chapter('伯川 · 林带与路灯','BOCHUAN  /  BLUE HOUR',Q.xyz(36.124,-9.45,4.347),43.85,18,-52,53,7,.19)
 b=Mesh()
 # The fixed light in each arm is recessed by a few millimetres.
 for j,y in enumerate([-44.35,-24.63,-2.036,22.318,44.89,69.523]):
  x=45.716-.00967*y
  ht=7.17;z=floor0(x,y)
  if -31.04<y<-7.45:z=rz
  if -7.45<=y<5.33:z=h
  if 5.33<y<47.32:z=.221
  # Pole uses world coordinates for the shared road-lighting register.
  k=len(b.v)
  lanes.pole(b,*Q.xyz(x,y,z),Q.a+pi*.5,ht,detail=1,banner=j>=3)
  for vv in range(k,len(b.v)):
   px,py,pz=b.v[vv];b.v[vv]=(*Q.inv(px,py),pz-Q.z)
  b.block(x+2.026,y,z+ht+.181,.506,.197,.044,whitebulb)
  light(x+2.029,y,z+ht+.137,1.041,.493,602.,(1.,.899,.743),(1.12,.0,-7.279),n='东侧路 · 钢臂灯',grp=deck)
  if j==1:
   # An opposed luminaire on the back arm lights the path and the plants.
   p=[(x,y,z+ht-.773),(x-.233,y,z+ht-.392),(x-.542,y,z+ht-.249),(x-1.18,y,z+ht-.161),(x-1.87,y,z+ht-.114)]
   strand(b,p,[.063,.047,.046,.037,.035],post,9)
   b.block(x-1.784,y,z+ht-.216,.976,.334,.124,extr)
   b.block(x-1.784,y,z+ht-.226,.926,.301,.028,whitebulb)
   light(x-1.784,y,z+ht-.306,.934,.315,364.,(1.,.857,.794),(-3.342,2.211,-5.677),n='步行区 · 背臂灯',grp=deck)
  if j in [0,4]:
   b.block(x-.391,y,z+5.113,.668,.041,.567,'路漆 · 天蓝')
   for d in [-1,1]:b.block(x-.392,y,z+5.374+d*.303,.681,.056,.021,'路漆 · 白')
 # A narrow light in the *outer* path edge, partially masked by the flowers.
 for j in range(4):
  x=44.913;y=-13.436-4.671*j
  b.cyl(x,y,rz-.034,.108,.787,iron,17)
  b.cyl(x,y,rz+.727,.127,.059,post,17)
  b.cyl(x,y,rz+.782,.126,.192,whitebulb,20)
  b.cyl(x,y,rz+.971,.164,.073,post,21,.091)
  for k in range(3):b.cyl(x,y,rz+.807+k*.064,.143,.019,darkcap,21)
  light(x-.186,y,.904,.324,.245,12.4,(1.,.795,.53),(-2.,0.,-.562),n='花池外侧 · 低位光',grp=deck)
 send(b,'金属灯杆与遮光帽','沿花带外侧布置灯杆，保留回照步道的灯臂，压低矮灯亮度',deck,flowers)
def eastern():
 r=Random(179136);gx='阅览室东侧'
 for j in range(8):
  y=7.361+j*5.385
  x=33.136+r.uniform(-.7,.677)
  H=[10.136,7.184,8.913,8.315,10.171,8.242,8.818,9.913][j]
  plant(x,y,'cedar',H,H*r.uniform(.51,.632),1,r,.221,j%3,gx,flowers)
  if j==4:rec.take('在东侧窗前恢复常绿树，面向广场的一株略高于后排',6)
 for j in range(9):
  y=7.514+j*4.513
  x=43.322+r.uniform(-.332,.352)
  H=r.uniform(12.117,16.931)
  plant(x,y,'fir',H,r.uniform(4.051,5.754),1 if j<5 else 0,r,.221,j%3,gx,flowers)
 for j in range(6):
  x=33.412+(j-2.5)*.814;y=4.838+r.uniform(-.144,.176);shade='紫'if j<2 else '青'
  ball(x,y,.221,1.209+r.random()*.537,1.01+r.random()*.426,shade,j,lv=1)
 for k in range(5):
  for j in range(5):
   x=35.388+r.uniform(-.133,.193)
   y=6.797+k*8.433+j*1.424
   ball(x,y,.221,r.uniform(1.211,1.705),r.uniform(.693,1.271),'暖' if j!=1 else '紫',j)
 rec.take('顺着东窗修出两段红叶与常青球冠，接上水杉和拐角树影',6)
 for x,y,w in [(41.967,26.324,39.995),(31.081,26.741,39.681)]:
  hedgerow.run(Q,fol+'/东侧篱带',x,y,.221,w,.572,.584,'常青',0,pi/2,928+int(x))
 for j in range(8):
  y=6.71+5.57*j
  ball(43.362,y,.221,1.601,1.223,'暖' if j%2 else'青',j)
 rec.take('把球灌木放入路沿与两侧树池之间，留出步行通道',5)
def grove():
 rec.chapter('伯川 · 水杉林','DAWN REDWOODS',Q.xyz(-14.384,-31.758,6.937),87.32,21,-21,-41,7,.231)
 r=Random(22817)
 # Irregular triangular planting strip at the west, reserved by bccourt.
 for j,(x,y) in enumerate([(-21.141,-10.71),(-22.717,-15.852),(-27.921,-9.983),(-31.833,-10.568),(-28.073,-15.621),(-24.662,-19.722)]):
  assert westcut.buffer(-.293).contains(Point(x,y)),(x,y)
  if j==0:plant(x,y,'broad',12.741,10.119,1,r,.221,0,'水池西的庭荫','https://lib.dlut.edu.cn/info/1054/1358.htm')
  elif j in [1,3]:plant(x,y,'cypress',6.837,2.118,1,r,.221,j%2)
  else:plant(x,y,'plane',r.uniform(10.814,12.517),r.uniform(6.94,9.384),1,r,.221)
 for i in range(9):
  x=-19.696;y=-7.581-1.25*i
  if westcut.buffer(-.357).contains(Point(x,y)):ball(x,y,.221,1.486,1.149,'暖',i)
 b=Mesh()
 # Bed against the west wall of the water. Hostas overhang the stone lip.
 x=-12.691;y=-30.571
 b.block(x,y,.082,.452,19.224,.356,stone)
 b.block(x,y,.406,.411,19.173,.059,'midsoil')
 b.block(x+.219,y,.112,.098,19.16,.346,white)
 b.block(-13.36,y,.161,.133,19.163,.791,marble)
 send(b,'池边花槽','沿水池西侧的白色压顶留一条玉簪种植槽',deck,poolpic)
 hosta=Variants('池边 · 玉簪',fol+'/书池玉簪',5,lambda b,r,k:meadow.hosta(b,r,k,1),32218)
 for i in range(57):
  pos=Q.xyz(-12.644+r.uniform(-.047,.051),-21.139-i*.336,.465)
  hosta.put(pos,r.uniform(-pi,pi),r.uniform(.85,1.154),i%5)
 rec.take('交叠放置池沿玉簪叶，让叶尖垂向水面',6)
 # Sides of the old southern footpath. Distances use the project road
 # centrelines and the actual terrain mesh, including the downhill stretch.
 trial=[]
 for i in range(17):
  for j in range(19):
   x=-53.317+5.337*j+r.uniform(-.74,.74);y=-19.533-4.731*i+r.uniform(-.719,.753)
   p=Point(x,y);q=Point(Q.xy(x,y))
   if y>-32.619 and x>0.:continue
   if (x>45.729 or x<-56.914 or x<-.671*(y+100.19)+8.32):continue
   if westcut.distance(p)<.89 or front.distance(p)<1.461 or lakeframe.distance(p)<3.241 or eastgarden.distance(p)<1.6:continue
   if site_data.roadpg.distance(q)<2.086:continue
   if y>-42.441 and -16.832<x<16.473:continue
   if -55.133<y<-39.332 and abs(x)<4.852:continue
   if x>39.228 and y>-35.641:continue
   if any(dist((x,y),v)<2.453 for v in placed):continue
   trial.append((x,y))
 for i,(x,y) in enumerate(trial):
  H=r.uniform(11.863,17.956);width0=H*r.uniform(.214,.369)
  plant(x,y,'fir',H,width0,1 if -51.11<y and abs(x)<21.11 else 0,r,None,i%3)
  if i==len(trial)//2:rec.take('根据主校区水杉林的位置在坡上交错栽树，主路两边留空',7)
 rec.take('沿坡地重新取高程，保留面对图书馆的水杉通廊',6)
 for j in range(9):
  x=-39.513-j*.862;y=-5.631+j*3.825
  if front.distance(Point(x,y))<.917 or y>8.173:continue
  plant(x,y,'broad',r.uniform(8.918,12.337),r.uniform(6.671,8.416),0,r)
 print('BO FOREST',len(placed),'PLANTS',len(trial),flush=True)
 rec.take('整体检查水杉林与通往凌水路的开口',6,True,True)
def bcgarden():
 underlight();eastern();grove()

