"""Evergreen garden edging. Interchangeable lengths with rounded noisy shoulders
and short sprays of paired leaves growing out through the clipped surface."""
from paving import *
from arbor import foliage
def waxleaf():
 boxwood()
 if '蜡叶0'in mats:return
 for j,colour in enumerate(['263619','324122','394f23','537228','758434','819344','94a949','a2b650','486133','315021','617923','2c491a']):
  foliage('蜡叶'+str(j),colour,.123)
def sprig(b,r,centre,dir0,level):
 # Intersect the shrub core. The leading shoots are longer where the plant gets more light.
 a=dir0+r.uniform(-.637,.631)
 x,y,z=centre
 m=r.uniform(.036,.128);ht=r.uniform(.081,.162)
 tip=move2(x,y,a,m,0)
 top=(*tip,z+ht)
 root=(x,y,z)
 cl=r.choice([1,2,3,8,9,10])
 if level>1:
  b.tube(root,top,.0035,'olive',4,.00172)
 for j in range(3 if level>1 else 2):
  cx,cy,cz=mid(root,top,(j+.91)/(3 if level>1 else 2))
  for sg in (-1,1):
   beta=a+sg*(.941+j*.32)+r.uniform(-.464,.447);length=r.uniform(.044,.076)
   c=r.randrange(2,8)if j>=2 else cl
   colour='蜡叶'+str(c)
   blade(b,cx,cy,cz,beta,length*r.uniform(.479,.684),length*r.uniform(.669,1.082),length*r.uniform(.155,1.033),.012,colour,3 if level>1 else 2)
def clipped(b,r,k,detail=1,dark=1):
 waxleaf();i0=len(b.v)
 # One-metre module, with broad, rounded edges rather than vertical planar faces.
 nx=14;ny=12
 def surf(u,v):
  return .996-.079*abs(2*v)**5+.019*sin(23*u+5*k+v*13)+.014*cos(7*v+k*2+u*26)
 def wall(u,z,a):
  return .497-.084*min(1,max(0,(z-.775)*4.9))**2+.023*sin(18*u+7*a+12*z+k)+.019*sin(17*z+12*u+k)
 for j in range(nx+1):
  x=j/nx-.5
  for l in range(ny+1):
   y=l/ny-.5
   b.v.append((x,y,surf(x,y)+r.uniform(-.044,.042)))
   i=len(b.v)-1
   if j and l:b.face((i-ny-2,i-1,i,i-ny-1),r.choice(['boxshade','boxshade','boxbright']if not dark else['boxshade']),True)
 # The vertical sides of a rounded clipping ripple along their length.
 for a in [-1,1]:
  for j in range(nx+1):
   x=j/nx-.5
   for k1 in range(9):
    z=.066+.112*k1
    y=a*(wall(x,z,a)+r.uniform(-.031,.033))
    b.v.append((x,y,z if k1<8 else surf(x,y)+.0071))
    i=len(b.v)-1
    if j and k1:b.face((i-10,i-1,i,i-9)[::-a],'boxshade',True)
  # Shaded low branches and leaf pairs show in the gaps at path level.
  for j in range(116 if detail>1 else 62):
   u=r.uniform(-.498,.5);z=r.uniform(.083,.857)
   rad=wall(u,z,a)-.045;az=a*pi*.5
   sprig(b,r,(u,a*rad,z),az,detail)
 b.block(0,0,.039,1.008,.908,.807,'boxshade')
 for j in range(142 if detail>1 else 78):
  x=r.uniform(-.498,.498);y=r.uniform(-.474,.474)
  z=surf(x,y)-.097
  sprig(b,r,(x,y,z),r.uniform(-pi,pi),detail)
 for sign in [-1,1]:
  b.block(.496*sign,0,.091,.013,.896,.783,'boxshade')
  for j in range(23 if detail>1 else 14):
   sprig(b,r,(.472*sign,r.uniform(-.447,.447),r.uniform(.171,.842)),pi if sign<0 else 0,detail)
 for k in range(5):
  b.cyl((k-2)*.186,r.uniform(-.281,.281),-.091,.027,.274,'bark',6,.016)
 count['黄杨模块']+=1
class Clipset:
 def __init__(self,group,tag,n=3,rounded=False):
  fn=evergreen if rounded else clipped
  self.tag=tag
  self.variants={i:Variants('园篱 · '+tag,group,n,lambda b,r,k,i=i:fn(b,r,k,i),18849+i*491)for i in [1,2]}
  self.rr=Random(38117)
 def put(self,q,ctrx,ctry,z,w,d,h,theta=0,detail=1):
  r=self.rr;v=self.variants[detail]
  n=max(1,round(w/(1.249 if detail==1 else 1.024)));step=w/n
  for k in range(n):
   x,y=move2(ctrx,ctry,theta,(k-(n-1)*.5)*step,0)
   zd=z if not callable(z) else z(x,y)
   v.put(q.xyz(x,y,zd),q.a+theta+pi*r.randrange(2),(step*1.03,d*r.uniform(.952,1.04),h*r.uniform(.952,1.063)),r.randrange(v.n))
  count['黄杨延米']+=w


def evergreen(b,r,k,detail=1):
 """Rounded clipping for the vantages where the return of a hedge is visible.
 Cross sections are closed loops, including the terminal shoulders. New leaves
 sprout in opposing pairs along twigs rooted in the visible outer shell.
 """
 from botany import epiphyte
 waxleaf()
 for j,c in enumerate('263816 344520 456023 55772b 5d762a 628938 729738 729846 84a853 779541 92ad46 a3b751'.split()):
  if not '冬青 · '+str(j) in mats:foliage('冬青 · '+str(j),c,.146)
 # Trace a rounded rectangle with approximately even arclength spacing.
 ring=[]
 for i in range(4):
  a=i*pi*.5
  co=cos(a);si=sin(a)
  for j in range(9):
   t=-.378+.756*j/9
   ring.append((.478*co-t*si,.478*si+t*co,a))
  for j in range(4):
   th=a+j*pi/8
   ring.append((.378*(co-si)+.10*cos(th),.378*(si+co)+.10*sin(th),th))
 n=len(ring);start=len(b.v)
 rr=Random(5311+k*538)
 shells=[(.044,.231),(.035,.667),(.063,.891),(.117,.949),(.218,.977),(.307,.99),(.394,1.),(.494,.997),(.594,1.01),(.706,1.),(.785,1.01),(.842,.996),(.894,.97),(.94,.902),(.969,.814),(.982,.696),(.985,.563),(.982,.437),(.991,.31),(.993,.191),(.993,.081)]
 for j,(z,sc) in enumerate(shells):
  for i,(x,y,phi) in enumerate(ring):
   d=.015*cos(29*x-8*y+k+7*z)+.011*sin(16*y+13*z-17*x)+rr.uniform(-.021,.022)
   t=z+.008*cos(17*x+18*y+k)+rr.uniform(-.022,.019)
   b.v.append((x*(sc+d*1.92),y*(sc+d*1.92),t))
   if j:
    a=start+j*n+i;f=start+j*n+(i+1)%n
    b.face((a-n,f-n,f,a),'boxshade' if j<13 or r.random()<.788 else 'boxbright',True)
 b.face(reversed(range(start,start+n)),'boxshade')
 b.face(range(len(b.v)-n,len(b.v)),'boxbright')
 for m in range(6):
  t=(m-2.5)*.16
  y=r.uniform(-.139,.139)
  b.cyl(t,y,-.236,.021,.541,'bark',7,.012)
  b.tube((t,y,.037),(t*.862,y*.54,.203),.019,'bark',5,.012)
 # Sample the surfaces in proportion to area. Use stem wood under the foliage
 # and raise the number of fresh pairs where the shoot is exposed to sky.
 for j in range(3,len(shells)):
  z0,sc0=shells[j-1];z1,sc1=shells[j]
  normals=(z1-z0,max(0.,.5*(sc0-sc1)))
  dens=(68,127)[detail==2]
  num=round(hypot(z1-z0,(sc1-sc0)*.5)*(sc1+sc0)*1.93*dens)
  for h in range(num):
   i=r.randrange(n)
   p0=start+(j-1)*n+i;p1=start+(j-1)*n+(i+1)%n
   f=r.random();u=r.random()
   surf=Vector(mid(mid(b.v[p0],b.v[p1],u),mid(b.v[p0+n],b.v[p1+n],u),f))
   a=ring[i][2]
   direction=Vector((cos(a)*normals[0],sin(a)*normals[0],normals[1])).normalized()
   dz=r.uniform(.041,.087);d=r.uniform(.029,.081)
   shoot=direction*d+Vector((r.uniform(-.034,.034),r.uniform(-.034,.034),dz))
   root=surf-direction*.041
   tip=surf+shoot
   b.tube(root,tip,.0029,'olive',4,.00117)
   angle=r.uniform(0,tau)
   hue=r.randint(0,4) if j<10 else r.randint(1,5)
   for s0 in range(3):
    cx,cy,cz=mid(root,tip,.373+.292*s0)
    for s1 in (0,pi):
     ang=angle+pi*.5*s0+s1+r.uniform(-.21,.21)
     ht=r.uniform(.009,.048);rd=r.uniform(.026,.052)
     colour='冬青 · '+str(hue+s0*2+r.randrange(3))
     if detail>1:
      epiphyte(b,cx,cy,cz,ang,rd*.613,rd,ht,colour,.0067)
     else:blade(b,cx,cy,cz,ang,rd*.526,rd,ht+.012,.016,colour,2)
 count['黄杨模块']+=1

