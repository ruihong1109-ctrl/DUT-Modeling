"""Northern circulation court and new skylight of Bochuan Library.
Roof span is the published 26.4 metres. The triangular module, caps,
flashings and gutters follow the campus maintenance close-ups.
"""
from bochuan import *
from botany import strand
from shapely.ops import unary_union
north='北翼与连廊'
x0=13.20;y0=linkstart
attic=zlv(5)+pitch
def filled(b,p,q,start,end,n,seed,base=1,last=5,ceramic=rear,door=None,glow=True,atrium=False):
 # Cut windows in this wall of masonry before placing casements.
 length=math.dist(p,q);yaw=atan2(q[1]-p[1],q[0]-p[0])
 r=Random(seed)
 i=len(b.v);holes=[];win=[]
 for level in range(base,last+1):
  for j in range(n):
   z=zlv(level)+(.7 if not atrium else .637)
   if atrium and level==5:z=19.073
   x=(j+.5-.5*n)*(length-.981)/n;dx=(length-.981)/n
   h=2.184 if not atrium else (2.057 if level==5 else 2.451);w=dx*.73
   if (door and level==base and abs(x)<door*.5+w*.54) or z+h>end-.043:continue
   if z<start+.17:continue
   holes.append(rectangle(x,z,w,h))
   win.append((x,z,w,h,level,j))
 if door:holes.append(rectangle(0.,start-.016,door,zlv(base)+2.76-start+.016))
 wall=box(-length/2,start,length/2,end)
 if holes:wall=wall-unary_union(holes)
 solid_xz(b,wall,0.,.387,ceramic)
 for x,z,w,h,k,j in win:
  cubicle(b,x,.24,z,w,h,r,1 if glow and ((k+j)%3!=0)else 0,False,k+j)
  b.block(x,.056,z-.063,w+.146,.46,.067,sill)
  if atrium:
   b.block(x,-.047,z+h+.204,w*.417,.106,.137,belt)
   for v in [-1,1]:b.block(x+v*(w+.207)/2,-.089,z-.039,.211,.257,h+.391,gray)
   b.block(x,-.092,z+h+.132,w+.323,.237,.137,pale)
  if k==5:
   yy=z+h-.117
   b.block(x,-.068,yy,w+.1,.21,.134,'伯川 · 金属挂板')
 if door:
  doorway(b,0.,.111,zlv(base),door-.093,4 if door>3 else 2,2.527,glass)
  b.block(0,.141,zlv(base)+2.65,door,.137,.109,'伯川窗5')
  b.block(0.,-.757,zlv(base)+2.878,door+1.121,1.91,.144,sill)
  b.block(0.,-.966,zlv(base)+3.004,door+1.22,1.602,.087,belt)
  for j in range(4):
   z=soil0+(first-soil0)*(j+1)*.25
   b.block(0.,-1.734+.353*j,.0,door+.714,.355,z,marble,top=white)
  b.block(0.,-.178,.008,door+.714,.673,first-.008,white)
 for k in range(base,last+1):
  z=zlv(k)+pitch
  if start<z<end-.126:b.block(.0,-.037,z-.107,length+.018,.121,.234,belt)
 b.block(.0,.146,end-.062,length+.057,.561,.132,iron)
 place(b,i,*mid(p,q),0,yaw)
def sided(d,p,q):return (p,q)if d==1 else(q,p)
def wings():
 kit();glasslab()
 rec.chapter('伯川 · 北侧阅览室','THE NORTH FACADE',Q.xyz(.14,55.411,10.171),116,28,71,47,7,.187)
 for d in [-1,1]:
  b=Mesh();side0='东'if d>0 else'西'
  filled(b,*sided(d,(D*d,a3+.781),(D*d,a4)),.057,flank,4,81+d,door=1.991)
  filled(b,*sided(d,(D*d,a4),(d*41.043,a4)),-.133,flank,1,9823+d,glow=False)
  filled(b,*sided(d,(41.043*d,a4),(41.043*d,a5)),.044,flank,1,371+d,glow=False)
  send(b,side0+'山墙与后门','把尽端的阅览室外墙折回书阳路一侧，安放白框门组',north,former)
  b=Mesh()
  u=41.043*d;v=x0*d
  # The overhead map shows a second colonnade and eight stacks facing the square.
  screen(b,*sided(d,(u,a5),(v,a5)),8,flank,2,72874+d)
  b.block(d*26.949,a5+.307,-.423,28.247,1.224,.609,marble)
  send(b,side0+'北端连排窗和基座','以俯视图核对北面遮阳格，落到临街石基上',north,aerial)
  b=Mesh()
  filled(b,*sided(d,(x0*d,a5),(x0*d,y0)),.024,flank,8,23571+d,atrium=True)
  # Wall washers along the atrium, short sill shields and the lower gutter.
  for j in range(8):
   y=a5-(j+.5)*3.3
   b.block(d*(x0-.014),y,18.812,.231,3.397,.245,'伯川 · 金属挂板')
  send(b,'北连廊内侧 · '+side0,'参照更换玻璃时拍到的窗组，按八个开间排布内廊窗',north,roofsrc)
 b=Mesh()
 # Front edge of the link faces toward main building across Shuyang Road.
 filled(b,(x0,y0),(-x0,y0),.061,flank,8,53565,door=4.196,atrium=True)
 for k in range(2,5):
  xl=13.154;z=zlv(k);v=(56.817,56.112,52.641)[k-2]
  b.block(0.,v-.184,z-.531,xl*2+.641,.472,.631,white)
  b.block(0.,a5-.113,z-.553,xl*2+.741,.486,.651,rear)
  for i in [-1,1]:
   for m in [0,1]:
    y=a5-1.441 if m else v+.201
    b.block(10.967*i,y,z-.596,.519,.836,.596,marble)
    if k<4:
     b.block(10.967*i,y,z,.498,.459,pitch-.215,marble)
    else:b.block(10.967*i,y,z,.498,.459,18.346-z,marble)
    if k==2:b.block(10.967*i,y,.121,.629,.671,z-.41,marble)
  for x in [.0,-8.133,8.133]:
   b.block(x,(a5+v)*.5,z-.617,.33,a5-v,.437,white)
  railing(b,(-12.872,v+.061,z),(12.881,v+.061,z),1.174,silver,1.38,.432)
  for ix in range(14):
   xx=(ix-6.5)*26.34/14
   sheet(b,xx,v+.042,z+.058,1.871,1.018,glass)
   sheet(b,xx,a5-.382,z+.061,1.879,pitch-.542,blue)
   b.block(xx+.935,a5-.391,z,.071,.145,pitch-.291,extr)
   b.block(xx,a5-.392,z+2.535,1.887,.125,.074,extr)
 b.block (0.,a5-.314,zlv(4)+pitch-.679,26.424,.52,1.274,rear)
 b.block (0.,a5-.426,zlv(5)+.519,26.417,.344,.941,'伯川 · 天窗')
 for j in range(15):b.block((j-7)*26.338/14,a5-.324,zlv(5)+.44,.077,.371,1.104,extr)
 for d in (-1,1):
  for x in [4.92,9.911]:
   b.block(d*x,a5-.587,.113,.427,.91,4.87,white)
   b.block(d*x,a5-.611,.121,.648,1.032,.53,marble)
  b.block(d*10.969,54.076,zlv(4)-.436,.547,3.723,.358,sill)
 b.block(.0,a5-.242,4.514,26.47,.604,.476,gray)
 send(b,'朝书阳路的北连廊','在一层留出穿行空间，沿上部过廊补立柱、窗带与扶手',north,roofsrc)
 rec.take('从书阳路复核两端翼墙的相对高度和窗间距',7,True,True)
def truss(b,ax,ay,z,w,l,n,m,name,ht=1.15):
 # Square-on-square steel space truss. Hollow round diagonals end at
 # welded spherical nodes. Four sides rest on continuous edge beams.
 white0='伯川 · 镁白'
 dx=w/n;dy=l/m
 def pos(i,j,t=0):return (ax-.5*w+i*dx,ay-.5*l+j*dy,z-t)
 for i in [0,n]:
  b.block(pos(i,0)[0],ay,z-ht-.117,.324,l+.344,.292,sill)
 for j in [0,m]:
  b.block(ax,pos(0,j)[1],z-ht-.117,w+.227,.321,.292,sill)
 for i in range(n+1):
  for j in range(m+1):
   p=pos(i,j)
   b.sphere(*p,.089,.089,.089,white0,9,5)
   if i<n:b.tube(p,pos(i+1,j),.047,white0,9)
   if j<m:b.tube(p,pos(i,j+1),.047,white0,9)
   if i in [0,n]or j in [0,m]:
    b.cyl(*pos(i,j,ht-.098),.064,ht-.098,white0,10)
    b.cyl(*pos(i,j,ht-.101),.167,.029,iron,9)
   if i<n and j<m:
    q=pos(i+.5,j+.5,ht)
    b.sphere(*q,.083,.083,.083,white0,9,5)
    for a in [0,1]:
     for e in [0,1]:b.tube(q,pos(i+a,j+e),.033,white0,8)
    if i<n-1:b.tube(q,pos(i+1.5,j+.5,ht),.037,white0,8)
    if j<m-1:b.tube(q,pos(i+.5,j+1.5,ht),.037,white0,8)
    for s1 in [-1,1]:
     if i==0 and s1<0 or i==n-1 and s1>0:b.tube(q,pos(i+.5+.5*s1,j+.5,ht),.046,white0,7)
     if j==0 and s1<0 or j==m-1 and s1>0:b.tube(q,pos(i+.5,j+.5+.5*s1,ht),.046,white0,7)
 ob=send(b,name+' · 钢网架','让每个下弦节点用四根斜腹杆承接上弦，周边节点落在支承梁上',north,roofsrc)
 ob['上弦节点']=(n+1)*(m+1);ob['下弦节点']=n*m;ob['水平投影面积 m²']=round(w*l,3);ob['网架跨度 m']=w
 b=Mesh();z+=.349
 # 1.2 percent crossfall from the ridge to the two edge gutters.
 def grade(x):return z-.012*abs(x-ax)
 Nx=n*2;Ny=m*2
 for j in range(Ny):
  for i in range(Nx):
   x,y,_=pos(i/2+.25,j/2+.25)
   gap0=.0084
   u=dx*.25-gap0;v=dy*.25-gap0
   # One sheet of glass. Normal points towards the sky.
   b.poly([(a,c,grade(a))for a,c in [(x-u,y-v),(x+u,y-v),(x+u,y+v),(x-u,y+v)]],'伯川 · 天窗')
   for d in [-1,1]:
    b.block(x+d*(u+.002),y,grade(x+d*u)-.061,.013,v*2+.009,.063,rubber)
 for i in range(Nx+1):
  x=pos(i/2,0)[0]
  b.block(x,ay,grade(x)-.107,.064,l+.098,.121,extr)
  b.block(x,ay,grade(x)+.009,.023,l+.061,.021,iron)
  for j in range(Ny+1):
   u=pos(i/2,j/2)[1]
   b.cyl(x,u,grade(x)+.017,.016,.018,silver,7)
   if i%2==0 and j%2==0:
    b.block(x,u,z-.354,.112,.123,.353-.012*abs(x-ax),white0)
 for j in range(Ny+1):
  y=pos(0,j/2)[1]
  for d in [-1,1]:
   a=(ax,y,grade(ax)-.042);c=(ax+w*.5*d,y,grade(ax+w*.5*d)-.042)
   b.beam(a,c,.059,extr,.116)
   b.beam((a[0],a[1],a[2]+.066),(c[0],c[1],c[2]+.066),.026,iron,.018)
 for i in [-1,1]:
  x=ax+i*(w*.5-.069)
  b.block(x,ay,grade(x)-.271,.293,l+.327,.116,iron)
  for h0 in [-.151,.144]:b.block(x+h0,ay,grade(x)-.216,.021,l+.287,.221,extr)
  for d in [-1,1]:
   y=ay+(l*.5-1.724)*d
   b.cyl(x,y,.319,.084,grade(x)-.474,extr,10)
   for k in range(1,10):b.block(x+i*.057,y,1.976*k,.199,.187,.067,iron)
   b.tube((x,y,.371),(x-.206*i,y,.164),.084,extr,10)
 ob=send(b,name+' · 玻璃及排水','逐片压紧天窗，按双坡分水，把排水槽接回四支雨水管',north,roofsrc)
 ob['玻璃块数']=Nx*Ny;ob['中央标高 m']=z
def decklight():
 rec.chapter('伯川 · 两座采光顶','SPACE TRUSSES',Q.xyz(0.,42.,18.753),69,54,124,-73,5,.201)
 truss(Mesh(),.0,a5-13.2,linkhigh-.349,linkwidth,linkwidth,10,10,'北连廊',1.162)
 # Central lightwell. Its independent roof is bounded by the two towers.
 truss(Mesh(),.0,20.861,21.972,21.471,22.653,8,9,'中庭',1.123)
 rec.take('从上方检查两组天窗的分格与通风口',8,True,True)


def stair_return(b,x,level):
 # A clear landing on the high side serves the next flight. The middle
 # landing lies inside the opening, the full landing is part of the floor.
 z=zlv(level);rise=pitch/28;dx=.3094
 u=29.143;v=u+14*dx
 b.block(x,.5*(v+35.171),z+pitch*.5-.216,4.597,35.182-v,.216,'concrete',top=white)
 for j in [0,1]:
  s=1-2*j;x0=x-.107*s
  z0=z+j*pitch*.5
  q=u if j==0 else v
  def loc(t,h=.0,of=0.):return (x0+of,q+s*t*dx,z0+t*rise+h)
  # The folded concrete landing carries 14 separate treads.
  for k in range(14):
   p=loc(k+.5);xc=x0-1.036*s
   b.block(xc,p[1],z0+rise*k-.236,2.112,dx+.008,.374,white)
   b.block(xc,p[1]-.008*s,z0+rise*(k+1)-.042,2.127,dx+.018,.042,sill,top='graincream'+str(k%6))
   if not k%2:
    b.cyl(x0,p[1],z0+rise*(k+.589),.028,1.115,extr,8)
   b.cyl(x0,p[1],z0+rise*(k+.788),.014,.738,silver,7)
  for h,w in [(1.147,.039),(.716,.027),(.312,.022)]:
   b.tube(loc(0.,h),loc(14.,h),w,silver,9)
  if j==0:
   b.tube(loc(14.,1.147),loc(14.,1.147,.214),.039,silver,9)
  # Second rail follows the wall without cutting through the stringer.
  b.tube(loc(.18,1.151,-s*1.957),loc(13.911,1.151,-s*1.957),.031,extr,8)
  for k in [1,5,9,13]:
   a=loc(k,1.151,-s*1.957);knuckle=loc(k,1.035,-s*1.957);w=loc(k,1.035,-s*2.171)
   b.tube(a,knuckle,.013,extr,7);b.tube(knuckle,w,.014,extr,7)
   b.tube(w,loc(k,1.035,-s*2.105),.037,silver,8)
 if level>1:b.tube((x-.107,u,z+1.147),(x+.107,u,z+1.147),.039,silver,10)
def stairs():
 rec.chapter('伯川 · 折返楼梯与栏杆','DOGLEG STAIRS',Q.xyz(.1,28.,14.714),68,42,-120,58,5,.237)
 for d in [-1,1]:
  b=Mesh();x=24.316*d
  for k in range(1,5):
   stair_return(b,x,k)
  for i in [-1,1]:
   b.block(x+2.315*i,31.526,-.153,.202,7.207,22.011,inside)
  b.block(x,35.151,.104,4.799,.168,21.665,inside)
  for k in range(1,6):
   b.block(x,27.327,zlv(k)+3.825,2.361,.438,.091,'伯川 · 柔光板',top=sill)
   b.block(x,27.327,zlv(k)+3.816,2.046,.292,.031,'伯川灯5')
  name='西' if d<0 else'东'
  ob=send(b,name+'翼折返梯','逐层检查'+name+'侧楼梯洞、折返平台与两跑之间的连续扶手','楼板及核心筒',planurl)
  ob['每层级数']=28;ob['踢面高 m']=pitch/28
 b=Mesh()
 # Each exposed upper floor has a thin perimeter post and glass infill.
 for k in range(2,6):
  z=zlv(k)
  for bld in parts(layer(k)):
   for hole in bld.interiors:
    left,low,right,high=LineString(hole.coords).bounds
    if left>21.99 or right<-21.99:continue
    for start,end in zip(hole.coords,list(hole.coords)[1:]):
     length=math.dist(start,end)
     if length<.128:continue
     railing(b,(*start,z),(*end,z),1.225,silver,1.35,.176)
     m=ceil(length/1.297)
     for j in range(m):
      p=mid(start,end,(j+.003)/m);q=mid(start,end,(j+.997)/m)
      b.poly([(*p,z+.168),(*q,z+.168),(*q,z+1.196),(*p,z+1.196)],glass)
     b.beam((*start,z-.177),(*end,z-.177),.114,sill,.402)
 send(b,'天井边缘防护','沿中庭挑空的各层楼板增加压边梁、栏杆和玻璃','楼板及核心筒',planurl)
 rec.take('从高处核查两侧楼梯和各层挑空线',6,True,True)
def roofs():
 rec.chapter('伯川 · 平屋面及检修口','THE ROOFLINE',Q.xyz(.29,31.214,22.073),107,61,-38,57,6,.136)
 g='屋顶及机房'
 b=Mesh()
 lightwell=box(-10.735,9.534,10.736,32.187)
 pg=bcsite-lightwell
 b.extrude(pg,attic-.312,.337,'concrete','zinc')
 b.extrude(pg.buffer(-.192,join_style=2),attic+.008,.073,'roof')
 outer=bcsite.buffer(-.112,join_style=2)
 a=outer-outer.buffer(-.366,join_style=2)
 b.extrude(a,attic-.076,flank-attic+.041,rear)
 b.extrude(a.buffer(.029,join_style=2),flank-.089,.107,iron,top=sill)
 # Apron to the parapet under the high front gable.
 b.block(0.,.88,attic,2*A-.743,.473,top-attic-.067,gray)
 b.block(0.,.889,top-.109,2*A-.738,.56,.126,sill,top=iron)
 for i in [-1,1]:
  b.block((A-.296)*i,.687,attic,.364,1.363,top-attic-.036,gray)
  b.block((A-.285)*i,.721,top-.107,.451,1.314,.117,iron)
 # Deep transfer beams bear on the columns flanking the atrium.
 for e in [-1,1]:
  b.block(e*10.783,20.807,20.358,.433,23.134,1.614,'concrete')
  b.block(0.,20.866+e*11.361,20.352,21.73,.521,1.616,'concrete')
  b.block(10.741*e,20.87,attic-.307,.362,22.702,.809,sill,top=iron)
  b.block(0.,20.866+e*11.265,attic-.278,21.61,.317,.775,sill,top=iron)
  for y in [9.497,32.202]:
   b.block(10.918*e,y,upper-.337,.523,.459,20.393-upper+.427,inside)
   b.block(10.918*e,y,-.684,.759,.673,upper+.701,marble)
 send(b,'两道女儿墙及中庭支承','沿屋缘布置压顶，给中庭采光顶补横梁与落地柱',g,aerial)
 b=Mesh()
 # Roll-roof coverage, recessed drains and junction boxes. Short seams are
 # clipped to the actual shape so no line continues through a skylight.
 membrane=pg.buffer(-.713,join_style=2)
 for j in range(-23,24):
  x=j*1.951
  for line in lines(LineString([(x,.0),(x,71.)]).intersection(membrane)):
   if line.length<.128:continue
   b.beam((*line.coords[0],attic+.083),(*line.coords[-1],attic+.083),.041,'zinc',.011)
 for d in [-1,1]:
  for x,y in [(27.283,6.12),(38.647,66.741),(15.697,44.641),(17.121,8.276),(26.562,66.411),(13.376,28.356),(26.714,33.748)]:
   b.cyl(x*d,y,attic+.074,.327,.027,iron,15)
   for j in range(7):b.block(x*d,y+(j-3)*.068,attic+.098,.439,.023,.015,sill)
 send(b,'防水接缝与雨水口','让屋面压条在天井和转折处收止，设置雨水篦子',g,aerial)
 for d in [-1,1]:
  b=Mesh();x=d*16.921;y=22.489
  b.block(x,y,attic-.061,7.207,4.891,3.242,gray)
  b.block(x,y,attic+3.051,7.314,5.061,.21,belt)
  b.block(x,y,attic+3.241,7.419,5.151,.088,iron,top='zinc')
  b.block(x,y,attic+3.281,4.088,2.716,1.057,extr,top=sill)
  b.block(x,y,attic+4.291,4.204,2.846,.183,iron)
  b.block(x-d*1.786,y-2.45,attic+.091,1.287,.095,2.069,sill)
  for k in range(3):
   b.block(x+d*(.472+.924*k),y-2.441,attic+1.331,.884,.126,.934,rubber)
   x0=x+d*(.472+.924*k)
   for j in range(8):b.block(x0,y-2.475,attic+1.342+j*.109,.823,.249,.062,iron)
  for j in range(2):
   x0=x+1.371*d
   u,v=10.703+j*24.517,8.22
   b.block(x0,u,attic+.074,6.87,2.43,.174,'concrete')
   vents(b,x0,u,attic+.241,3,1.633,1.228)
   for k in range(3):
    a=(x0+(k-1)*2.057,u+(-1)**j*.625,attic+.536)
    c=(x+d*2.466,u+1.906*(-1)**j,attic+.289)
    b.tube(a,c,.057,extr,8)
   b.tube(c,(x+d*2.466,y,attic+.315),.089,extr,8)
  send(b,('东'if d>0 else'西')+'侧屋面井','结合校园平面图补两座高出屋面的检修井和相连管线',g,aerial)
 b=Mesh()
 # Access for the underside of the truss. Shallow luminaire boxes,
 # suspended from the bottom-chord cluster nodes.
 for j in [1,4,7]:
  for i in [1,4,7]:
   x=-13.2+2.64*(i+.5);y=y0+2.64*(j+.5)
   b.cyl(x,y,17.036,.047,.566,iron,9)
   b.block(x,y,16.973,.678,.423,.111,rubber)
   b.block(x,y,16.949,.625,.372,.033,'伯川灯3')
 # The lower arcades receive their own downlights, offset from every beam.
 for i in range(9):
  for j in range(3):
   x=2.883*(i-4);y=58.412+3.376*j
   b.block(x,y,4.589,.416,.414,.116,extr)
   b.block(x,y,4.571,.394,.382,.041,'伯川灯5')
 send(b,'北廊底灯和网架灯具','按维修照片将方灯挂在钢网架下弦，给过廊添灯',north,roofsrc)
 rec.take('用屋顶视角核对天井、檐口和管线',7,True,True)

