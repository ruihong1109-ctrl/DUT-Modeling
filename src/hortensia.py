"""Blue and violet inflorescences seen around the donor inscriptions.
A reusable plant. Basal woody stems fork in pairs, opposite serrated leaves,
caps with a rim of larger sterile florets, smaller fertile buds in the centre.
"""
from botany import *
from meadow import dyes,pt
from mathutils import Vector
import soil
def leaf(b,r,base,a,l,w,h,tilt,detail):
 t1=Vector((cos(a),sin(a),h));t2=Vector((-sin(a),cos(a),tilt))
 n=14 if detail else 7
 st=len(b.v);vein=[]
 colour='花叶'+str(r.choice([0,0,1,1,2,3,4,6]))
 for j in range(n+1):
  f=j/n
  wd=(.97 if j%2 else 1.05)*w*.5*max(.003,max(0,sin(f*pi))**.857)*(1.327-f*.661)
  u=t1*(l*f)
  for k in range(5):
   g=k*.5-1
   p=Vector(base)+u+t2*(wd*g)
   p.z+=wd*.283*abs(g)+l*.534*f*(1.-f)
   b.v.append(tuple(p))
   if k==2:vein.append((p.x,p.y,p.z+.0002))
   if j and k:
    i=len(b.v)-1;b.face((i-6,i-1,i,i-5),colour,True)
 if detail:
  strand(b,vein[::2],np.linspace(.00081,.00016,len(vein[::2])),'花叶7',4)
  for j in (2,5,8):
   for k in [-1,1]:
    dest=Vector(b.v[st+(j+2)*5+2+k*2]);dest.z+=.00033
    b.tube(vein[j],dest,.000285,'花叶4',4,.000119)
def head(b,r,p,a,L,basecolour,detail):
 # The stalk ends inside a small hemispherical panicle. Each floret has
 # four rounded sepals made from the same asymmetrical cupped surface.
 v=Vector(p);axis=Vector((cos(a)*.44,sin(a)*.44,1)).normalized()
 side=Vector((-sin(a),cos(a),0));up=axis.cross(side)
 n=74 if detail else 39
 for i in range(n):
  f=i/(n-.25)*1.126
  z=1.-f;u=sqrt(max(0,1-z*z))
  phi=2.399963*i
  normal=(axis*z+side*(u*cos(phi))+up*(u*sin(phi))).normalized()
  across=normal.cross(up if abs(normal.dot(up))<.86 else side).normalized()
  along=normal.cross(across)
  d=L*r.uniform(.937,1.061)
  c=v+d*normal
  b.tube(v,c,.00121,'花柄',4,.00082)
  radius=L*r.uniform(.201,.343)*(1. if detail else 1.273)
  if i<n*.135 and r.random()<.579:
   b.sphere(*c,.0044,.0044,.00631,'绣球9',5,3);continue
  clear=r.uniform(-.78,.84);m=r.randint(-1,2)
  for j in range(4):
   ang=pi*j*.5+clear
   t=along*cos(ang)+across*sin(ang)
   k=normal.cross(t)
   w=radius*r.uniform(.484,.63)
   height=radius*r.uniform(-.157,.434)
   col='绣球'+str(min(9,max(0,basecolour+m+r.randrange(3)-1)))
   nt=4 if detail else 2
   for row,(x,y)in enumerate([(.0,.043),(.372,.677),(.69,.997),(.959,.752),(1.,.096)]if detail else[(0.,.076),(.56,.947),(.912,.674),(1.,.071)]):
    for a0 in range(nt+1):
     s=a0*2./nt-1.
     u=c+t*(radius*(x-.123*s*s*y))+k*(w*y*s)+normal*(height*x+w*(.186*s*s-.073)*y)
     b.v.append(tuple(u));f=len(b.v)-1
     if a0 and row:b.face((f-nt-2,f-1,f,f-nt-1),col,True)
  b.sphere(*tuple(c+normal*.003),.00294,.00294,.00294,r.choice(['玉簪4','绣球8','绣球6']),5,3)
def bush(b,r,k,detail=0):
 dyes()
 for j in range(9):
  a=j*2.3999+r.uniform(-.17,.17)
  d=r.uniform(.068,.226)*(1.-j*.028)
  h=r.uniform(.272,.401)+.06*(j/8)
  v=Vector((r.uniform(-.049,.049),r.uniform(-.03,.03),-.116))
  center=Vector(pt(*tuple(v),a,d*.671,r.uniform(-.044,.044),.196))
  top=Vector(pt(*tuple(v),a,d,.0,h))
  strand(b,[v,center,top],[.0063,.0041,.0021],'绣球枝',6)
  for u in range(3):
   mid0=center.lerp(top,u*.31)
   for o in (0.,pi):
    theta=a+u*pi*.5+o
    base=pt(*tuple(mid0),theta,.032,.0,.031)
    b.tube(mid0,base,.00194,'花柄',4,.00141)
    ln=r.uniform(.097,.168)
    leaf(b,r,base,theta,ln,ln*r.uniform(.472,.65),r.uniform(-.427,.447),r.uniform(-.311,.38),detail)
  if j in (1,4,5,7,8):
   head(b,r,tuple(top),a,r.uniform(.057,.091),r.choice([1,2,2,3,4,4,5,6,6,7]),detail)
def library(tag,detail=0,amount=5):
 return Variants('蓝花 · 绣球',tag,amount,lambda b,r,k:bush(b,r,k,detail),771+162*detail)
def put(lib,x,y,scale,r):
 z,n=soil.hit(x,y)
 angle=r.uniform(-pi,pi)
 ob=lib.put((x,y,z-.014),angle,(scale,scale*r.uniform(.824,1.186),scale*r.uniform(.84,1.148)))
 if n[2]>.826:soil.hillslope(ob,n,angle,.162)
 return ob
