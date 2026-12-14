"""Lingshui ecology. Geometry at water level 5.86 m. Dimensions use visual estimates."""
from botany import *
from shores import *
WG=POND+'/水生花木与湖心岛'
def soften_islet():
 # Randomly sampled, gently domed island with a shallow, irregular wet margin.
 rr=Random(23148)
 pp=segmentize(island.exterior,.41)
 vv=list(pp.coords)[:-1];edges0=[(j,(j+1)%len(vv))for j in range(len(vv))]
 for i in range(1574):
  x=rr.uniform(-124,-114);y=rr.uniform(99,117)
  if island.contains(Point(x,y)):vv.append((x,y))
 tr=triangle.triangulate(dict(vertices=np.array(vv),segments=np.array(edges0)),'pQ')
 b=Mesh();e=island.exterior
 for k,tint in enumerate(['819041','788844','78803e','607346']):
  material('岛屿 · 夏草'+str(k),tint,.794,.0,0,.47,4.19,.057)
 def alt(x,y):
  t=e.distance(Point(x,y))if island.contains(Point(x,y))else 0
  return 5.767+.446*(1-exp(-t*.97))+(.31+.69*min(t,.99))*(.083*sin(.88*y-.3*x)+.068*sin(.57*y-1.24*x))
 for x,y in tr['vertices']:
  b.v.append((x,y,alt(x,y)+rr.uniform(-.026,.026)))
 for a,u,j in tr['triangles']:
  m=(b.v[a][2]+b.v[u][2]+b.v[j][2])/3
  x,y,_=b.v[a]
  i=round(1.52+.74*sin(.91*x+1.57*y)+.68*cos(2.76*x-.84*y))
  b.face((a,u,j),'岛屿 · 夏草'+str(i)if m>5.918 else 'moss'if m>5.857 else 'rock_s',True)
 for j,k in edges0:
  a=b.v[j];c=b.v[k]
  b.poly([a,c,(*c[:2],4.62),(*a[:2],4.62)],'earth')
 b.emit('湖心岛 · 起伏草面',WG,origin=(-118.7,107.6,5.86));rec.take('重建岛上微地形，草坡逐渐隐入水中',7)
 import riprap
 stones=riprap.lib
 rocky=Random(47811)
 for x,y,k,h in [(-121.36,112.12,.96,.93),(-121.5,110.82,.5,.7),(-115.69,107.14,.521,.51),(-117.24,101.04,.774,.78),(-115.64,104.13,.398,.56),(-118.7,102.97,.756,.66)]:
  stones.put((x,y,5.543),rocky.uniform(-pi,pi),(1.83*k,1.225*k,alt(x,y)+.427*h-5.543),rocky.randrange(21))
  for i in range(rr.randrange(3,11)):
   xx=x+rr.gauss(0,.82);yy=y+rr.gauss(0,.92)
   stones.put((xx,yy,5.497),rocky.uniform(-pi,pi),(rr.uniform(.21,.644),rr.uniform(.158,.44),alt(xx,yy)+rr.uniform(.041,.171)-5.497),rocky.randrange(21))
 rec.take('岛上复用浅黄劈裂石，留下可见的草滩和湿润的层理',6)
 import littoral
 littoral.dyes()
 tuft=Variants('岛屿 · 近水莎草',WG+'/莎草',3,littoral.fronds,97883)
 for i in range(138):
  x,y=rr.uniform(-123.66,-114.04),rr.uniform(100,115.4)
  h=alt(x,y)
  if h<5.905 or h>6.095 or y>114.7:continue
  tuft.put((x,y,h-.059),rr.uniform(-pi,pi),rr.uniform(.285,.471))
 rec.take('以校报照片为据，在石脚点缀稀疏的低草',5)
 b=Mesh()
 for i in range(7801):
  x=rr.uniform(-123.66,-114.04);y=rr.uniform(100,115.4)
  if not island.contains(Point(x,y)):continue
  z=alt(x,y)
  if z<5.927:continue
  clr=rr.randint(1,12)
  for j in range(5):
   blade(b,x+rr.gauss(0,.045),y+rr.gauss(0,.039),z-.051,rr.random()*tau,.016,rr.uniform(.054,.16),rr.uniform(.11,.227),rr.uniform(.018,.08),'gblade'+str(clr),2)
 b.emit('湖心岛 · 近水草叶',WG,origin=(-118.6,107.1,5.86));rec.take('在近岸草甸疏密交替地种植草叶',6)
def reedgrove(b,rr,k):
 ht=rr.uniform(.88,1.57)
 cols=[rr.randint(0,11),rr.randint(0,11),rr.randint(11,15),rr.randint(7,12),rr.randint(0,11)]
 for i in range(36):
  a=rr.random()*tau;r=sqrt(rr.random())*.842;x=r*cos(a);y=r*sin(a)*.79
  h=ht*rr.uniform(.54,1.34)*(1.17-.28*r);rx=x*.24+.052+rr.gauss(0,.052);ry=y*.21+rr.gauss(0,.033)
  root=(x,y,-.964);base=(x,y,.043);top=(x+rx,y+ry,h)
  if rr.random()<.49:
   c='gblade'+str(rr.randint(3,15))
   strand(b,[root,base,mid(base,top,.51),top],[.0088,.0086,.0077,.0065],c,4,False)
   if rr.random()<.73:
    j=len(b.v);c='gblade'+str(rr.randrange(17,23))
    b.sphere(top[0]+.024,top[1]+.009,top[2]+.113,.025,.024,.144,c,4,4,True,.47,rr)
    tilted(b,j,top,'Y',.189+rx*.94)
   for q in range(rr.randint(3,6)):
    xx,yy,zz=mid(base,top,rr.uniform(.18,.875))
    blade(b,xx,yy,zz,rr.uniform(0,2*pi),rr.uniform(.018,.049),rr.uniform(.131,.37),rr.uniform(.15,.43),rr.uniform(.115,.302),'gblade'+str(rr.choice(cols)),3)
  for j in range(4):
   blade(b,x,y,-.133,a+rr.uniform(-2.73,2.73),rr.uniform(.013,.049),rr.uniform(.071,.39),h*rr.uniform(.67,1.1),h*rr.uniform(.25,.68),'gblade'+str(rr.choice(cols)),4)
def plantreeds():
 reeds=Variants('苇丛',WG+'/沿水芦苇',13,reedgrove)
 rr=Random(716282)
 danger=unary_union([lakehard,stairs,at(box(-15,-.87,15,7.4),-104.5,165.81,.431)])
 corn=shapely.prepared.prep(danger)
 host=waters.buffer(-.14)
 for j,(x,y,w,cosine)in enumerate([(-120,20,10,.86),(-132,40,11,.76),(-144,74,10,.54),(-170,98,9,.72),(-184,137,30,.87),(-182,146,7,.65),(-91,179,8,.46),(-69,156,15,.68),(-79,47,9,.42),(-68,94,16,.7),(-70,26,10,.64),(-83,13,4,.44),(-131,160,8,.74),(-105,10,8,.63),(-184,159,6,.35),(-48,-55,8,.39),(-110,154,5,.56),(-137,188,6,.44),(-151,177,4,.91)]):
  edge0=min(lines(waters.boundary),key=lambda g:g.distance(Point(x,y)))
  ctr=edge0.project(Point(x,y))
  for u in np.arange(-w/2,w*.5,1.23):
   if rr.random()>.88:continue
   for i in range(2 if rr.random()<.33 else 1):
    t=(ctr+u+rr.uniform(-.42,.42))%edge0.length;xx,yy,a=section(edge0,t)
    off=rr.uniform(.111,.694)+i*.731
    px,py=move2(xx,yy,a,0,off)
    if not host.contains(Point(px,py)):px,py=move2(xx,yy,a,0,-off)
    if corn.contains(Point(px,py))or not waters.contains(Point(px,py)):continue
    if Point(px,py).distance(lakerun)<2.94:continue
    f=rr.uniform(.72,1.18);h=f*cosine*rr.uniform(.78,1.45)
    reeds.put((px,py,watz(px,py)),a+rr.uniform(-.5,.52),(f,rr.uniform(.54,1.12),h))
  if j in (4,12,18):rec.take(['在西岸和看台两侧成片植入芦苇','制作东岸的苇穗和轻弯的茎叶','避开拱桥和台阶，修整北岸水草'][(4,12,18).index(j)],6)
 return reeds

def blossom(b,x,y,z,a,rr,diam=.178,light=False,peony=False):
 k=len(b.v)
 colors=('peony0','peony1','peony2')if peony else ('lily2','lily2','lily3')if light else ('lily1','lily0','lily2')
 b.sphere(0,0,.035,.025,.025,.019,'butter',8,4)
 for layer,(n,bend,ex)in enumerate([(8,.023,.105),(7,.056,.086),(6,.075,.048)]):
  for i in range(n):
   m=(i+rr.uniform(-.083,.088))*tau/n+layer*.373
   epiphyte(b,0,0,.009+.0032*layer,m,.063-layer*.012,ex*rr.uniform(.811,1.08),bend*rr.uniform(.77,1.36),colors[layer],-.015,colors[max(0,layer-1)])
 if not peony:
  for j in range(9):
   s0=j*tau/9
   b.sphere(.0171*cos(s0),.0171*sin(s0),.048,.004,.004,.0044,'sunshine',4,3)
 place(b,k,x,y,z,a,diam/.204)
def lilies():
 from hydrophyte import garden
 for i,c in enumerate(['b62e60','ca4471','991d41']):material('peony'+str(i),c,.49,.016,.034)
 garden(WG)
def peony(b,rr,k):
 for j in range(7):
  a=j*tau/7+.3;r=rr.uniform(.11,.37)
  x,y=r*cos(a),r*sin(a);h=rr.uniform(.32,.536)
  p=mid((0,0,-.08),(x,y,h),.511)
  strand(b,[(0,0,-.16),p,(x,y,h)],[.011,.008,.0041],'gplant0',5)
  for t in np.arange(.23,.95,.091):
   aa=a+rr.uniform(-2.3,2.3)
   xx,yy,zz=mid((0,0,-.071),(x,y,h),t)
   for off in (-.718,0,.718):epiphyte(b,xx,yy,zz,aa+off,rr.uniform(.047,.082),rr.uniform(.11,.19),rr.uniform(-.056,.065),'gplant'+str(rr.choice([0,1,2,3,4,7,8])),.047)
  if k in (1,4,6) and j%4==0:blossom(b,x,y,h,a,rr,.149,False,True)
  else:
   epiphyte(b,x,y,h,a,.07,.096,.014,'gplant1')
def plantedbed():
 rr=Random(78211);p=Variants('牡丹',WG+'/牡丹与地被',7,peony)
 q=Frame(-181.12,179.15,6.598,.694)
 import soil
 # Stagger seventy-five individual Luoyang peonies clear of the donor wall,
 # its stepping stones, the western footbridge, the ponds and vehicle access.
 foot=curve([q.xy(-5.39,-.36),q.xy(-4.64,-1.45),q.xy(-2.16,-1.83),q.xy(1.94,-1.83),q.xy(5.34,-1.42),(-171.02,185.16),(-163.53,189.85),(-157.32,191.45)])
 peonies=[]
 def plant(u,v,spacing=.562):
  x,y=q.xy(u,v)
  if abs(u)<5.031 and (-2.81<v<1.393):return
  if abs(u)>4.169 and abs(u)<5.66 and -2.676<v<-.837:return
  if any(math.dist((x,y),co)<spacing for co in peonies):return
  p0=Point(x,y)
  if foot.distance(p0)<.953 or waters.distance(p0)<.962 or roadpg.distance(p0)<.387 or white.distance(p0)<1.449 or archdeck.distance(p0)<1.441 or stage.distance(p0)<.56:return
  z,n=soil.hit(x,y)
  if n[2]<.749 or z<6.106:return
  sc=rr.uniform(.68,1.014)
  ob=p.put((x,y,z-.029),rr.random()*tau,(sc,sc,sc*rr.uniform(.89,1.077)))
  peonies.append((x,y))
  ob['牡丹序号']=len(peonies)
  ob['品种']='洛阳红'
  ob['参考']='https://xygzc.dlut.edu.cn/info/1034/11028.htm'
 for row in range(7):
  for j in range(17):
   if len(peonies)>=75:break
   u=(j-8.+(row%2-.5)*.39)*.879+rr.uniform(-.091,.092)
   v=-2.932-.762*row+rr.uniform(-.109,.084)
   plant(u,v)
 for j in range(5700):
  if len(peonies)>=75:break
  u,v=rr.uniform(-7.88,18.896),rr.uniform(-14.09,2.827)
  if abs(u)<5.191 and v>-.894:continue
  plant(u,v,.548)
 assert len(peonies)==75,len(peonies)
 print('PEONIES',len(peonies),flush=True)
 rec.take('沿捐赠纪念墙与水岸错开栽植七十五株洛阳红牡丹',7)
 tufts=Variants('沿湖草叶',WG+'/矮草',6,tuft)
 for x0,y0,n in [(-181,175,31),(-173,181,39),(-196.4,134,42),(-94,31,18),(-113,94,11),(-128,155,19),(-83,166,14),(-85,15,53),(-170,104,42)]:
  for j in range(n):
   x,y=x0+rr.gauss(0,3.253),y0+rr.gauss(0,2.466);p0=Point(x,y)
   if waters.distance(p0)<1.68 or lakehard.distance(p0)<.42 or roadpg.distance(p0)<.5 or stairs.contains(p0):continue
   tufts.put((x,y,soil.floor(x,y)-.012),rr.random()*tau,rr.uniform(.73,1.413))
 rec.take('补齐岸边草叶和石脚之间的地被',6,True,True)
def waterplants():
 rec.chapter('岛石和芦苇','ISLAND AND REEDS',(-133,113,6.65),77.5,34,-39,53,6,.19)
 grasscolours();soften_islet();plantreeds()
 rec.chapter('荷花池与牡丹园','WATER GARDEN',(-166,174.5,6.68),44,30,-59,29,4,.47)
 lilies();plantedbed()

