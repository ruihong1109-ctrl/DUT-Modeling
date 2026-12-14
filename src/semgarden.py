"""Landscaping in the school entrance court. Planting derived from the
school's photographs of the name stone and of the arched entrance."""
from hcteach import *
from hcgarden import glevel,cgt,cgg,postsupport
from paving import *
import hedgerow as leaf
from hedgeball import shrub as ball
from meadow import groundcover
def soilz(x,y):return float(glevel(x,y))+.078
G=HC+'/'+cgt
D=HC+'/'+cgg
def closeplant(b):
 # A pair of concentric, continuously clipped borders. Quarter-turns use
 # shorter spans and denser stems than the straights along the centre.
 r=Random(89754)
 for j,(drop,w,h,kind)in enumerate([(.426,.441,.311,'金边'),(1.044,.853,.573,'嫩绿'),(1.691,.631,.521,'嫩绿')]):
  outline=longbed.buffer(-drop,quad_segs=47)
  leaf.row(hc,G+'/双色绿篱',LineString(outline.exterior.coords),soilz,w,h,kind,1 if j<2 else 0,17+51*j,.541 if j<2 else .773)
 for dx,y,z,h,w in [(-4.845,.811,.0,1.136,1.442),(-5.842,1.083,0,.822,.935),(4.891,.632,0,1.143,1.394),(5.897,2.072,0,.911,1.371),(2.065,3.102,0,.818,1.961),(-4.633,4.016,0,.841,1.665)]:
  x=wcx+dx
  ball(G+'/双色绿篱',hc.xyz(x,y,soilz(x,y)),(w,w*.932,h),'青',int(dx>0),int(y<2.2),r.uniform(-pi,pi))
 # Cloud-pruned juniper and black pine rise out of the border at different heights.
 x=wcx-5.937;y=2.976
 leaf.knotted(hc,G+'/造型柏',(x,y,soilz(x,y)),3.493,1.532)
 specimen(hc,wcx-2.733,3.464,soilz(wcx-2.733,3.464),'pine',4.921,4.569,zone=HC)
 # A young spreading deciduous tree on the far side now replaces two
 # conifers visible in the old Faculty photograph.
 x=wcx+4.443;y=3.56;z=soilz(x,y)
 specimen(hc,x,y,z,'broad',5.914,5.716,zone=HC)
 postsupport(b,x,y,z,1.749)
 # A clipped, lower return behind the freestanding stone and dry mulch around lamps.
 for y in [1.68,2.402]:
  leaf.run(hc,G+'/双色绿篱',wcx,y,soilz,8.61,.723,.512,'嫩绿',0,seed=int(y*791))
 stage=groundcover(G+'/花池地被',3,1)
 for dx in range(-5,6):
  for y in [3.124,4.25]:
   x=wcx+dx*.7
   if longbed.buffer(-2.18).contains(Point(x,y)):
    stage.put(hc.xyz(x,y,soilz(x,y)),r.uniform(-.147,.147),(.82,.89,1.336))
 # Paired maintenance placards. Borders and the little support rails stand in the soil.
 for i,(x,y) in enumerate([(wcx+4.612,-.542),(wcx+4.933,-.339)]):
  z=soilz(x,y)
  b.cyl(x,y,z-.082,.022,.948,'silver',12)
  b.block(x,y,z+.664,.417,.033,.279,'white')
  b.block(x,y-.021,z+.896,.411,.009,.043,'red' if i==0 else 'grassmetal')
  for j in range(2):
   b.block(x,y-.019,z+.72+j*.096,.287,.005,.009,'hcCap')
  if i==0:sign(b,'爱护花草',x,y-.021,z+.766,.325,.062,'bronzed',.007)
  else:
   for j in range(4):b.block(x,y-.019,z+.72+j*.039,.301,.006,.012,'hcCop')
def screen(b):
 # Tall, narrow ventilation slots beside the arch. Warm glass lettering and
 # the fluorescent visibility band sit just proud of the glass.
 material('semChart','c5cc30',.465,.044,.082);material('semStripe','228478',.269,.196)
 o=len(b.v)
 for sg in (-1,1):
  grille(b,sg*4.883,.241,3.793,.438,.317,dy=.046,th=.018,deep=.052,cl='hcFrame',edge='hcFrame')
  for j in [0,1]:
   x=sg*(.555+1.072*j)
   for zz,hh,m in [(1.228,.117,'semChart'),(1.294,.052,'semStripe')]:
    b.block(x,1.811,zz,.907,.012,hh,m)
   if j==1:
    b.block(x-sg*.321,1.798,1.393,.079,.012,.126,'blue')
    sign(b,'拉',x-sg*.321,1.789,1.451,.063,.075,'white',.007)
  for zz,hh,m in [(1.228,.117,'semChart'),(1.294,.052,'semStripe')]:
   b.block(sg*2.776,1.986,zz,1.056,.022,hh,m)
 b.block(0,1.768,3.026,1.106,.102,.349,'indigo')
 sign(b,'海川楼',0,1.713,3.2,.487,.173,'sportwhite',.008)
 place(b,o,-83.69,3.493,0,pi/2)
def boards(b):
 # Narrow freestanding notices shown at the left of the archway.
 # Lettering is intentionally simplified below the readable distance.
 material('semNotice','e3e9e6',.574,.068);material('semCorner','496780',.401,.387)
 for i in range(4):
  o=len(b.v)
  b.block(0,.022,-.399,.088,.119,1.748,'silver')
  b.block(0,0,-.203,.612,.115,1.756,'semCorner')
  corners=box(-.304,.024,.304,1.365).buffer(-.138,quad_segs=8).buffer(.138,quad_segs=8)
  solid_xz(b,corners,-.079,.031,'semNotice')
  b.block(.027,-.071,1.426,.386,.019,.056,'semLip')
  b.tube((-.211,-.071,1.459),(-.211,-.09,1.459),.054,'semWhite',12)
  for j in range(21):
   b.block(-.009 if j%5 else -.069,-.082,1.211-.052*j,.492 if j%5 else .371,.008,.009,'hcCap')
  place(b,o,-82.017,-2.844+.712*i,-.071,pi*.5+.061)
def periphery():
 b=Mesh()
 screen(b);boards(b)
 # A level steel wheel-stop only at each of the two ends of the apron.
 for x,y in [(-81.49,-7.017),(-80.571,-6.729)]:
  z=float(glevel(x,y))
  for d in (-1,1):
   b.cyl(x,y+.413*d,z,.022,.116,'hcFrame',8)
   b.block(x,y+.413*d,z+.004,.144,.086,.012,'hcFrame')
  for j in range(8):
   b.tube((x,y-.412+.103*j,z+.118),(x,y-.309+.103*j,z+.118),.022,'ochre' if j%2 else 'hcFrame',9)
 register(b,'门前 · 安全标记和公告栏',cgg,'按侧面照片加玻璃提示带、门把手标记、四片告示牌和限位杆')
 b=Mesh()
 # Low, rectangular beds meet the square opening of the vestibule.
 for i,(x,y,l,w)in enumerate([(-82.159,-4.102,7.24,2.441),(-82.126,14.742,15.607,2.422)]):
  pg=box(x-w*.5,y-l*.5,x+w*.5,y+l*.5)
  # Choose an interpolated grade corresponding to the heights of the filled tree pits.
  def ht(x,y):return np.maximum(-.138,glevel(x,y)+.135)
  st=len(b.v)
  bed(b,segmentize(pg,1.041),.046,'mulch','hcLight',.557,.145)
  patchheight(b,st,ht)
  for sg in [-1,1]:
   leaf.run(hc,D+'/入口花池',x+sg*.745,y,ht,l-.371,.615,.369,'红叶' if not i else '常青',1,pi/2,19*i+sg)
  for j in range(4+int(i)*4):
   yy=y-l*.5+.91+j*(l-1.679)/(3+i*4)
   z=float(ht(x,yy))
   ball(D+'/入口花池',hc.xyz(x,yy,z),(.925,1.116,.631),'紫' if i==0 else '青',j%2,0,j*1.57)
 # hedge bordering the footpath and the curb. Soft curve around the bend.
 for poly in [grove1,grove2]:
  inner=poly.buffer(-.66,resolution=12)
  for j,ln in enumerate(lines(inner.boundary.intersection(box(-92.345,-33.634,-15.217,-1.81)))):
   if ln.length>.19:leaf.row(hc,D+'/入口花池',ln,-.138,.893,.552,'常青',0,784+j)
 register(b,'门前 · 红叶小檗和矮绿篱',cgg,'从门廊踏步向两侧接条形种植池，在路口收成圆角')
 print('SEM_GARDEN',dict(leaf.quantity),flush=True)


