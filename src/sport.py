from craft import *
from westgrade import WZ
def strip(b,pts,w,m='mark',z=.18,loop=False):
 if loop:pts=pts+[pts[0]]
 for p,q in zip(pts,pts[1:]):
  x,y=p;xx,yy=q;dx=xx-x;dy=yy-y;L=hypot(dx,dy)
  if L<.001:continue
  u,v=-dy*w/(2*L),dx*w/(2*L)
  b.poly([(x-u,y-v,z),(xx-u,yy-v,z),(xx+u,yy+v,z),(x+u,y+v,z)],m)
def path_ring(b,p,w,z,m):
 for ring in lines(p.boundary):strip(b,list(ring.coords),w,m,z)
def arena():
 group=SPORT+'/刘长春体育馆 · 2003'
 q=Frame(580.15,-475.65,.95,-pi/2+.01)
 def send(b,n,txt):
  q.put(b,'刘长春 · '+n,group,info=info('233806531'))
  rec.take(txt,7)
 rec.chapter('刘长春体育馆','LIU CHANGCHUN GYMNASIUM',(569,-491,16),184,34,169,62,13,.27)
 b=Mesh()
 b.block(0,0,-1,78.1,83.55,2.33,'warmgrey')
 b.block(0,0,1.25,75,80,5.72,'concrete')
 b.block(0,0,6.6,82,86,1.15,'plaster',top='pavers')
 for i in [-1,1]:
  b.block(i*35.8,1,7.64,7.85,61.5,5.18,'plaster',top='roof')
  gridwall(b,i*39.78,1,8.12,55.1,4.36,22,2,i*pi/2,'silver','smoked',.115)
 send(b,'比赛馆基座','构建比赛馆的长方形基座和悬挑平台')
 b=Mesh()
 for x in [-30,30]:
  for y in [-31,31]:
   b.cyl(x,y,7.68,1.86,4.36,'white',18,1.18)
   b.beam((x,y,11.78),(copysign(25.36,x),copysign(25.41,y),11.12),.94,'white',.86)
 b.cyl(0,0,7.68,27.95,6.0,'smoked',84,28.4)
 b.cyl(0,0,11.86,29.16,.74,'white',84)
 b.cyl(0,0,13.48,28.4,.27,'grey',84)
 for y,a in [(-40.25,0),(40.25,pi)]:gridwall(b,0,y,1.24,73.93,4.93,28,2,a,'silver','jadeglass',.12)
 b.block(0,-43.5,-.21,65,6.55,1.49,'concrete',top='pavers')
 steps(b,0,-49.86,.02,24,3.13,1.26,8,'pavers')
 for side in [-1,1]:
  steel_stair(b,side*12.0,-45.64,1.28,5.95,18.43,6.47,38,'plaster',-side*pi/2)
  b.block(side*35.2,-44.63,6.48,9.57,8.1,1.27,'plaster',top='pavers')
  b.block(side*36.22,-43.9,-.15,7.46,7.45,6.76,'concrete')
  for ix in [31.1,37.8]:
   b.block(ix*side,-47.35,-.3,.68,.61,6.95,'white')
  railing(b,(side*30.43,-48.66,7.75),(side*40,-48.66,7.75),1.01,'silver')
  railing(b,(side*40,-48.66,7.75),(side*40,-43,7.75),1.01,'silver')
  for xx in [7.48,20.2,30.44]:
   b.block(side*xx,-40.84,1.26,.79,1.03,5.62,'plaster')
   b.block(side*xx,-42.98,6.79,.584,.151,.58,'porphyry')
  for ix in range(3):
   xx=side*(6.1+ix*1.72);gridwall(b,xx,-40.64,1.31,1.72,3.04,2,1,0,'enamel','smoked',.086)
  for u in range(5):
   x=side*(12.41+u*.34);b.block(x,-48.54,.01,.33,2.92,.52+.24*u,'plaster')
 send(b,'内外平台和阶梯','设置圆形内场、侧向楼梯与临空栏杆')
 # Four curved roof panels. A bowed perimeter rises to a central ridge over diagonal trusses.
 def facet(t,r,side,off=0):
  # t across the eave, r along the seam from centre to the edge.
  m=34.5-9.1*abs(t)**2
  y=-m*r;x=25.4*t*r
  # The transverse wings carry the glazed seam above the lower entrance roof.
  z=24.04-6.77*r*r-5.89*(r*t)**2
  if side%2:z+=2.55*(1-.963*r*r)+7.22*r*r*(1-t*t)
  u,v=move2(0,0,side*pi/2,x,y)
  return (u,v,z+off)
 for side in range(4):
  b=Mesh();c=34;stepsN=21
  for j in range(stepsN):
   r=j/stepsN;rr=(j+1)/stepsN
   for i in range(c):
    t=i/c*2-1;tt=(i+1)/c*2-1
    pts=[facet(t,r,side),facet(t,rr,side),facet(tt,rr,side),facet(tt,r,side)]
    if j==0:pts=pts[:3]
    b.poly(pts,'cladding' if side%2==0 else 'warmgrey',True)
  for j in range(1,33):
   if side%2:
    p=[facet(t,j/33,side,.063)for t in np.linspace(-1,1,36)]
    b.rail(p,.055,'silver',5)
  if not side%2:
   for i in range(-34,35):
    u=i/35
    b.rail([facet(u/r,r,side,.039)for r in np.linspace(max(abs(u),.005),1,19)],.044,'grey',5)
  if not side%2:
   for t in [-1,1]:
    p=[facet(t,r,side,2.55*(1-.963*r*r)+.08)for r in np.linspace(0,1,40)];b.rail(p,.239,'white',9)
    z=[facet(t,r,side,.052)for r in np.linspace(0,1,40)];b.rail(z,.145,'inox',7)
    for j in range(39):
     b.poly([p[j],z[j],z[j+1],p[j+1]],'jadeglass')
     b.beam(p[j],z[j],.146,'inox',.166)
     if j%7==0:b.beam(mid(p[j],z[j],.56),mid(p[j+1],z[j+1],.56),.09,'white')
     b.beam(p[j],p[j+1],.38,'white',.31)
  p=[facet(t,1,side,.07) for t in np.linspace(-1,1,37)]
  b.rail(p,.243,'inox',8)
  ledge=[(x*.99,y*.99,z-.53)for x,y,z in p];b.rail(ledge,.13,'grey',7)
  inner=[(x*.953,y*.953,z-1.36) for x,y,z in p];b.rail(inner,.127,'white',8)
  for j in range(len(p)-1):
   b.poly([p[j],p[j+1],ledge[j+1],ledge[j]],'silver')
   b.tube(ledge[j],inner[j],.056,'white',6)
   b.tube(ledge[j+1],inner[j],.059,'white',6);b.tube(ledge[j],inner[j+1],.034,'enamel',5)
   a0,c0,d0=inner[j]
   b.tube(inner[j],(a0*.79,c0*.79,13.51),.106,'iron',7)
  send(b,'曲面屋盖 %02d'%(side+1),['架设西向弧形屋面','拼入南侧金属壳面','沿对角线闭合东翼','安装北翼与交叉采光带'][side])
 b=Mesh()
 for side in range(4):
  for k in range(37):
   t=-1+2*k/36
   u,v,z=facet(t,1,side)
   x,y=u*.953,v*.953
   top=z-1.23
   b.tube((x,y,7.74),(x,y,top),.063,'frame',6)
   if k:
    b.poly([(px,py,7.75),(x,y,7.75),(x,y,top),(px,py,pz)],'jadeglass' if k%7 else 'lakeglass')
    b.beam((px,py,pz),(x,y,top),.158,'inox')
    b.beam((x,y,top),(pu,pv,zz),.101,'inox')
    for h in np.arange(9.1,top-.45,2.29):
     b.beam((x,y,h),(px,py,min(h,pz)),.074,'frame')
   if k%4==1:b.cyl(u,v,z,.13,.54,'silver');b.sphere(u,v,z+.62,.165,.165,.16,'lamp',6,4)
   px,py,pz=x,y,top;pu,pv,zz=u,v,z
 send(b,'弧形玻璃和钢檩','顺着曲面边缘排布玻璃幕墙和外露桁架')
 b=Mesh()
 for j in range(28):
  a=2*pi*j/28
  b.cyl(29.38*cos(a),29.38*sin(a),7.74,.306,5.89,'white',12)
 for y in [-43,43]:
  span=30.42 if y<0 else 31.76
  railing(b,(-span,y,7.76),(span,y,7.76),1.02,'silver',1.42)
 for side in [-1,1]:
  for j in [-1,1]:
   xx=side*21.5
   b.block(xx,j*26.8,7.75,7.24,5.12,3.83,'concrete',top='silver')
   gridwall(b,xx,j*29.38,7.75,7,3.66,5,2,0 if j<0 else pi,'silver','lakeglass',.085)
 for x in [-41,41]:railing(b,(x,-42.85,7.76),(x,42.85,7.76),.97,'silver')
 send(b,'立柱与平台护栏','接合内场结构和二层外廊')
 pool=Frame(586,-544,.95,.008)
 b=Mesh();b.block(0,0,-.4,101.6,40.1,13.33,'grey')
 for d in (-1,1):
  facade(b,0,d*20.12,.42,96,29,3,3.94,2.66,2.21,0 if d==-1 else pi,'plaster',1,col=True)
  for i in range(5):b.block(50.9*d,-16+8*i,0,.5,.92,13.28,'white')
  for i in range(1,5):gridwall(b,51.2*d,-20+i*8,2,1.65,11.4,1,5,pi/2*d,'frame','deepglass',.11)
 pool.put(b,'游泳馆 · 墙身',group,info=info('SW'));rec.take('在比赛馆南面衔接游泳馆',7)
 b=Mesh()
 def wave(x,y):return 15.8+4.6*(1-(x/53)**2)+.6*sin(.07*y)
 for j in range(45):
  y=-22.7+j*45.4/45
  row=[]
  for i in range(44):
   x=-53.5+i*107/44;xx=x+107/44;yy=y+45.4/45
   b.poly([(x,y,wave(x,y)),(xx,y,wave(xx,y)),(xx,yy,wave(xx,yy)),(x,yy,wave(x,yy))],'skyglass' if j in (11,12,22,23,33,34)else 'grey',True)
   row.append((x,y,wave(x,y)+.08))
   if j==0 or j==44:
    v=y if j==0 else yy
    b.poly([(x,v,12.7),(xx,v,12.7),(xx,v,wave(xx,v)),(x,v,wave(x,v))],'lakeglass')
    b.beam((x,v,12.7),(x,v,wave(x,v)),.105,'silver')
  row.append((53.5,y,wave(53.5,y)+.08));b.rail(row,.071,'silver',5)
 for d in [-1,1]:
  for i in range(18):
   y=-22.7+i*45.4/18;yy=y+45.4/18;x=53.5*d
   b.poly([(x,y,12.68),(x,yy,12.68),(x,yy,wave(x,yy)),(x,y,wave(x,y))],'lakeglass')
   b.beam((x,y,12.68),(x,yy,wave(x,yy)),.121,'white');b.beam((x,y,wave(x,y)),(x,yy,12.68),.13,'white')
 b.block(0,0,12.45,107.07,45.44,.36,'grey')
 for xx in [-52.95,52.95]:
  for y in np.linspace(-20.32,20.32,9):
   b.block(xx,y,12.29,.34,.32,2.88,'silver')
   b.beam((copysign(50.42,xx),y,9.88),(xx,y,12.47),.215,'silver')
 for side in [-1,1]:
  for x in np.arange(-48,50,6.5):
   b.beam((x,19.9*side,10.36),(x,22.57*side,12.49),.195,'white')
 pool.put(b,'游泳馆 · 波形屋架',group);rec.take('铺设游泳馆弧顶与条形天窗',7)
 b=Mesh()
 # A second stair on the side facing the entrance square. The west flight faces the track.
 b.block(0,43.75,-.27,15.9,7.2,2.81,'plaster',top='pavers')
 steps(b,0,52.22,.012,15.2,4.94,2.52,15,'greystone',pi)
 for side in [-1,1]:
  b.beam((side*7.59,52.28,.13),(side*7.59,47.34,2.7),.39,'plaster',.47)
  railing(b,(side*7.59,52.18,.39),(side*7.59,47.25,2.94),.74,'inox',1.23)
  steel_stair(b,side*7.83,44.42,2.53,5.62,23.86,5.22,32,'plaster',-side*pi/2,length=4.66)
  b.block(side*35.86,43.63,6.37,8.43,7.4,1.38,'plaster',top='pavers')
  for xx in [33.2,39.21]:
   b.block(side*xx,45.03,-.04,.68,.71,6.57,'white')
   b.block(side*xx,42.08,-.06,.68,.71,6.61,'white')
  railing(b,(side*31.7,47.28,7.75),(side*40,47.28,7.75),1.03,'silver')
  railing(b,(side*40,47.28,7.75),(side*40,43,7.75),1.03,'silver')
  b.block(side*22.58,48.57,-.062,28.62,3.7,.331,'curb',top='green')
  b.block(side*22.58,48.61,.27,28.42,1.73,.62,'hedge')
  for k in range(10):
   b.sphere(side*(10.04+2.75*k),48.02,.876,.968,.926,.74,'juniper',8,5)
  for x2 in [6.13,23.16,30.71]:
   b.block(x2*side,42.98,6.79,.522,.18,.684,'bronzed')
   b.block(x2*side,41.22,.07,.837,1.78,6.74,'white')
  for ix in range(3):
   xx=side*(1.17+ix*1.81);gridwall(b,xx,40.58,2.49,1.79,3.42,2,1,pi,'white','mossglass',.086)
 send(b,'东广场宽阶与廊下绿篱','按照东广场实景增加中央宽阶、架空平台和侧向双跑梯')
 b=Mesh()
 for k in range(8):
  gridwall(b,43.2,34-9.4*k,2,9.23,5.38,4,2,pi/2,'frame','smoked',.133)
 b.block(42.38,0,1.65,1.28,80,5.94,'stone')
 b.block(43.88,0,.01,2.32,80,1.69,'stone')
 send(b,'比赛馆附属通廊','衔接平台和附属通廊')
 b=Mesh()
 b.extrude(Point(25,-51.86).buffer(4.94).intersection(box(19,-58,31,-49)),.016,.148,'curb','pavers')
 b.block(25,-52,.158,6.87,1.36,.34,'warmgrey')
 k0=len(b.v)
 b.block(25,-52.22,.43,6.51,.42,1.45,'porphyry')
 sign(b,'刘长春体育馆',25,-52.431,1.21,5.6,.722,'iron',.041)
 tilted(b,k0,(25,-52.2,.43),'X',radians(-23))
 for xx in [22.11,27.89]:b.beam((xx,-51.52,.512),(xx,-51.73,1.65),.14,'mahogany')
 for xx in [22.3,25,27.7]:
  b.block(xx,-53.34,.153,.155,.18,.19,'stone')
  b.block(xx,-53.34,.31,.304,.122,.201,'silver');b.block(xx,-53.246,.329,.264,.051,.162,'lamp')
 place(b,0,0,5.56,0,pi)
 send(b,'斜面题名石','斜置红色题名石和三座地灯')
 rec.take('复核两座场馆屋盖的衔接',8,True,True)
def football(b,w,d,z,stripes=14,goal=True,tones=('turf','turflight')):
 for j in range(stripes):
  b.block(0,-d*.5+(j+.5)*d/stripes,z-.08,w,d/stripes,.08,tones[j%2])
 z+=.0018;wd=.121
 strip(b,[(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)],wd,'mark',z,True)
 strip(b,[(-w/2,0),(w/2,0)],wd,'mark',z)
 strip(b,circle(0,0,min(w*.14,9.15),62),wd,'mark',z,True)
 b.cyl(0,0,z,.21,.013,'mark',14)
 for t in [-1,1]:
  y=t*d/2
  for size,dep in [(min(w*.59,40.32),min(d*.157,16.5)),(min(w*.272,18.32),min(d*.052,5.5))]:
   strip(b,[(-size/2,y),(-size/2,y-t*dep),(size/2,y-t*dep),(size/2,y)],wd,'mark',z)
  spot=y-t*min(11,d*.105)
  strip(b,[(min(9.15,w*.137)*sin(a),spot-t*min(9.15,w*.137)*cos(a))for a in np.linspace(-.93,.93,32)],wd,'mark',z)
  b.cyl(0,spot,z,.17,.012,'mark',10)
  for side in [-1,1]:
   strip(b,[(side*(w/2-.96*sin(a)),y-t*.96*cos(a))for a in np.linspace(0,pi/2,11)],wd,'mark',z)
   if goal:
    b.cyl(side*w/2,y,z,.026,1.45,'white',7)
    b.poly([(side*w/2,y,z+1.55),(side*w/2+.44,y+.12,z+1.37),(side*w/2,y,z+1.18)],'butter')
  if goal:
   h=2.44;gx=3.66
   for side in [-1,1]:
    b.cyl(side*gx,y,z,.081,h,'white',9)
    b.tube((side*gx,y,z+h),(side*gx,y+1.95*t,z),.048,'enamel',6)
    b.tube((side*gx,y,z+h),(side*gx,y+1.25*t,z+h),.044,'enamel',6)
   for yy,hh,r in [(y,h,.077),(y+1.25*t,h,.045),(y+t*1.9,0,.036)]:
    b.tube((-gx,yy,z+hh),(gx,yy,z+hh),r,'white',8)
   for i in range(21):
    x=-gx+2*gx*i/20;b.beam((x,y+1.25*t,z+h),(x,y+1.9*t,z),.017,'white')
   for i in range(1,8):
    yy=y+t*(1.9-i*.65/8);b.beam((-gx,yy,z+h*i/8),(gx,yy,z+h*i/8),.018,'white')
def track(west=False):
 if west:q=Frame(-825,263,WZ,-.234);name='西部田径场';base_r=36.50;half=42.195
 else:q=Frame(463,-509.5,.95,.011);name='中心体育场';base_r=36.50;half=42.195
 g=SPORT+'/'+name
 rec.chapter(name,'ATHLETICS  /  WEST' if west else 'ATHLETICS  /  EAST',q.xyz(0,0,4),303 if west else 320,44,167 if not west else -16,42,9,.22)
 def ring(r):return LineString([(0,-half),(0,half)]).buffer(r,quad_segs=48)
 b=Mesh()
 lane='athletic'if west else 'track'
 surround='ath_blue' if west else 'trackside'
 if west:
  b.extrude(box(-51.416,-90.763,51.303,87.374),-.311,.362,surround)
 b.extrude(ring(base_r+10.92),-.45,.51,surround)
 runway=ring(base_r+9.765)-ring(base_r)
 x=base_r+4.88 if west else -base_r-4.88
 runway=runway.union(box(x-4.88,-60,x+4.88,60))
 b.extrude(runway,.06,.087,lane)
 b.extrude(ring(base_r),.059,.088 if west else .083,surround)
 b.extrude((ring(base_r)-ring(base_r-.12)),.139,.051,'white')
 zlane=.1484 if west else .167
 for ra in (base_r-.29,base_r+9.97):path_ring(b,ring(ra),.113,.163,'graphite')
 q.put(b,name+' · 跑道与半圆区',g)
 rec.take('放样两条直道和两端的弯道',7)
 b=Mesh()
 for j in range(9):
  r=base_r+1.22*j
  for a in [1,-1]:
   x=a*r
   ext=60 if a==(-1 if not west else 1)else half
   strip(b,[(x,-ext),(x,ext)],.058,'mark',zlane)
   pts=[(r*cos(t),a*(half+r*sin(t)))for t in np.linspace(0,pi,145)]
   strip(b,pts,.058,'mark',zlane)
  if j<8:
   for theta in [pi*.5,.12*j,pi-.39,pi*.074]:
    v=[((r+d)*cos(theta),half+(r+d)*sin(theta))for d in [0,1.22]]
    strip(b,v,.091,'mark',zlane+.0009)
 for j in [-57.7,-42.2,-27,0,39,42.2,49,57.7]:
  x=1 if west else -1
  strip(b,[(x*base_r,j),(x*(base_r+9.76),j)],.091,'mark',zlane+.0009)
 if west:
  b.block(-3.3,60,.14,45.8,1.89,.024,'ath_soft')
  for x2 in (-20.6,):
   b.block(x2,60,.146,7.69,3.12,.028,'pitchgreen')
   rectline(b,x2,60,7.84,3.25,.192,.14,'white')
  for yy in (59.12,60.88):strip(b,[(-17,yy),(17,yy)],.1,'mark',.184)
  for x2 in (-15.9,15.9):
   b.block(x2,60,.17,.29,1.21,.04,'enamel')
  for d in [-1,1]:
   p0=(4.1*d,-60.12)
   p1=[(p0[0]+d*18.9*cos(t),p0[1]+18.9*sin(t)) for t in np.linspace(-.302,.302,27)]
   lay(b,Polygon([p0]+p1),.163,'ath_dark')
   strip(b,[p0]+p1,.136,'mark',.184,True)
   b.cyl(*p0,.16,1.04,.029,'athletic',28)
   strip(b,circle(*p0,1.09,40),.101,'mark',.194,True)
  lay(b,Point(0,-66.82).buffer(12.4,quad_segs=26).intersection(box(-18,-77.6,18,-66.82)),.158,'ath_dark')
  b.block(0,-64.94,.144,5.93,4.09,.022,'ath_dark')
  for side in (1,):
   for yy in (-54.73,43.92):
    for j in range(8):
     letter=glyph(str(j+1))
     l,t,r,u=letter.bounds
     letter=scale(translate(letter,-(r+l)*.5,-(t+u)*.5),.77/(r-l),1.55/(u-t),origin=(0,0))
     if yy<0:letter=affinity.rotate(letter,180,origin=(0,0))
     if side==1:lay(b,translate(letter,base_r+(j+.5)*1.22,yy),.1493,'mark')
 else:
  for d in [-1,1]:
   b.block(0,d*60,.145,13.2,5.4,.07,'courtred')
   strip(b,[(-6.6,d*57.3),(-6.6,d*62.7),(6.6,d*62.7),(6.6,d*57.3)],.1,'mark',.235,True)
   strip(b,[(-14,d*53.6),(-14,d*69),(14,d*69),(14,d*53.6)],.09,'mark',.18)
  b.block(7,62,.23,7.2,4.03,.66,'blue')
  b.block(7,62,.89,7.19,4.01,.09,'sky')
 q.put(b,name+' · 八道分道线',g);rec.take('按 1.22 米分道布置跑道线和起跑标记',7)
 b=Mesh();football(b,67.9,104.94,.218,26 if west else 18,True,('pitchgreen','pitchlight') if west else ('turf','pitch'))
 q.put(b,name+' · 足球场及球门',g);rec.take('分带铺装人工草坪，安装球门与球网',7)
 if not west:
  for seg in range(3):
   b=Mesh();rng=Random(78+seg)
   if seg==0:
    chunks=[(y,y+9.6,1)for y in np.arange(-41,41,10.3)]
   else:chunks=[(a,a+pi/11-.017,2 if seg==1 else -2)for a in np.arange(.035,pi-.20,pi/11)]
   for index,(a,c,tag)in enumerate(chunks):
    rows=10 if tag==1 else 7
    def coord(r,t,h):
     if tag==1:return (r,t,h)
     return r*cos(t),copysign(half+r*sin(t),tag),h
    for j in range(rows):
     rr=48.16+.78*j
     ht=1.03+j*.44
     def sat(r,t,z):return coord(r,t,z)
     p1=sat(rr,a,ht);p2=sat(rr,c,ht);p3=sat(rr+.78,c,ht);p4=sat(rr+.78,a,ht)
     b.poly([p1,p4,p3,p2],'grey')
     b.poly([sat(rr,a,.06),sat(rr,c,.06),p2,p1],'plaster' if j%2 else 'concrete')
     b.poly([p1,p4,sat(rr+.78,a,.045),sat(rr,a,.045)],'plaster')
     b.poly([p3,p2,sat(rr,c,.045),sat(rr+.78,c,.045)],'plaster')
     ns=14 if tag==1 else 20
     for m in range(ns):
      t=a+(c-a)*(m+.5)/ns
      x,y,z=coord(rr+.4,t,ht)
      col=['white','blue','cyan','sky','white','blue','cyan','blue'][(index+j//4+m//7)%8]
      ang=0 if tag==1 else (t if tag==2 else -t)
      fold_seat(b,x,y,z,ang,col)
    rr+=.78
    b.poly([p3,p4,sat(rr,a,0),sat(rr,c,0)],'grey')
    railing(b,p4,p3,1.18,'silver')
    if tag==1:
     for yy0 in [a+.2,c-.2]:b.block(55.22,yy0,0,.7,.65,7.5,'white')
     for off in [1.03,2.18,3.36,4.18,5.39]:
      b.beam((45.18,a+off,7.12),(54.57,a+off,7.05),.154,'inox',.24)
     b.block(50.33,(c+a)/2,7.21,10.86,c-a, .33,'tileblue')
     b.beam((55.12,a,4.48),(47.4,a,7.31),.24,'white')
     b.beam((55.12,c,4.48),(47.4,c,7.31),.24,'white')
   q.put(b,name+(' · 主看台'if seg==0 else ' · 弧形看台 '+str(seg)),g)
   rec.take(['将东侧看台分成八个座席区','逐排抬升北弯道看台','闭合南弯道看台，补上防护栏'][seg],6)
  b=Mesh();b.block(-54.2,0,-.6,10.2,42,5.27,'plaster',top='zinc')
  facade(b,-49,0,.28,39,12,1,4.2,2.91,2.68,pi/2,'silver',2)
  for y in [-21.3,21.3]:
   b.block(-53.55,y,.16,8.45,.61,6.82,'white')
  b.block(-52.4,0,7.21,13.6,44,.398,'sky',top='tileblue')
  for y in np.linspace(-20,20,8):
   b.cyl(-56.3,y,4.5,.153,2.8,'white')
   b.beam((-56.5,y,5),(-48,y,7.24),.143,'silver')
  q.put(b,'中心体育场 · 西侧司令台',g)
  rec.take('细化司令台和蓝色顶棚',7)
 else:
  from westtrack import competition
  competition(q,g)
 b=Mesh()
 for side in [-1,1]:
  for y in [] if west else [-73,73]:
   x=side*(38 if west else 47.4)
   b.cyl(x,y,-.67,.68,1.04,'concrete',10);b.cyl(x,y,.16,.295,20.4,'silver',10,.135)
   b.block(x,y,19.64,.55,3.72,2.07,'zinc')
   for i in range(6):
    for j in range(3):b.block(x-side*.35,y+(i-2.5)*.57,19.81+.59*j,.18,.5,.48,'enamel')
 if not west:q.put(b,name+' · 场地照明',g)
 rec.take('安装高杆照明，校核直道净空',8,True,True)
