"""Winged begonias for the summer beds. Library of individual plants and
water-edge clumps: each open flower faces slightly away from the stem.
Species of red bedding plant inferred from flower colour and low stature."""
from botany import *
from kernel import *
import meadow,arbor
def dyes():
 if '海棠 · 萼'in mats:return
 meadow.dyes()
 for nm,cols in [('海棠 · 叶','263708 183a0f 375011 473112 645424 66332a 773623 973526 36551d 4e651f 5c6920'),('海棠 · 瓣','8d0616 a30817 c80b23 d40613 f11f26 f7262a f54b3b ff634a')]:
  for j,c in enumerate(cols.split()):arbor.foliage(nm+str(j),c,.152 if nm.endswith('叶')else .292)
 material('海棠 · 茎','914329',.566)
 material('海棠 · 萼','662220',.68)
def leaflet(b,p,a,r,length,slope,col):
 # Short succulent leaf with an off-centre, wing-shaped base, waxy edge
 # and a blush along the small side. Midrib runs directly from the petiole.
 n=10;idx=len(b.v);sw=r.choice([-1,1]);w=r.uniform(.32,.473)
 for j in range(n+1):
  t=j/n;k=.97 if j%2 else 1.024
  d=k*w*max(.008,max(sin(pi*t),0)**.613)*(1.34-.846*t)
  for i,u in enumerate((-.78,-.47,0,.48,1.04)):
   along=t-abs(u)*d*(.44+.89*max(.0,u))*(1-t)
   side=sw*(u*d+.116*t*t)
   high=sin(t*pi)*.211+(u**2-.645)*.275*d+slope*t
   b.v.append(meadow.pt(*p,a,length*along,length*side,length*high))
   v=len(b.v)-1
   if i and j:
    corners=(v-6,v-1,v,v-5)
    b.face(corners if sw>0 else corners[::-1],col,True)
 center=[tuple(Vector(b.v[idx+5*j+2])+Vector((0,0,.000485))) for j in (0,2,4,6,8,10)]
 strand(b,center,[.001,.00096,.00072,.00045,.00038,.00024],'海棠 · 叶4',4)
def rosetip(b,p,a,r,diam,hue):
 at=len(b.v)
 w=diam*.5
 b.sphere(0,0,-.004,.0041,.0043,.00564,'海棠 · 萼',5,4)
 for k in range(4):
  ang=k*tau/4+r.uniform(-.1,.1)
  u=Vector((cos(ang),sin(ang),0));v=Vector((-sin(ang),cos(ang),0))
  lg=w*(.948 if k%2 else .78);sw=w*(.685 if k%2 else .411)
  c='海棠 · 瓣'+str(min(7,hue+r.randint(0,2)))
  # Half-elliptical ends; two larger petals opposite each other.
  for j,(rt,wt)in enumerate([(.01,.01),(.21,.42),(.49,.81),(.736,1.),(.917,.824),(.997,.204)]):
   for i in range(5):
    t=(i-2)*.5
    z=(.013+.195*rt+.25*wt*wt*(.24+t*t))*(1.+(k%2)*.16)
    pt=lg*u*(rt-.21*t*t*wt)+sw*v*t*wt
    b.v.append((pt.x,pt.y,z*lg));m=len(b.v)-1
    if j and i:b.face((m-6,m-1,m,m-5),c,True)
 for j in range(9):
  phi=tau*j/9
  b.sphere(.0031*cos(phi),.0031*sin(phi),.005+r.uniform(-.001,.002),.00165,.00135,.00276,'花芯'+str(r.randrange(4)),5,3)
 from craft import tilted
 tilted(b,at,(0,0,0),'Y',r.uniform(.095,.887))
 place(b,at,*p,a)
def begonia(b,r,k):
 dyes()
 for j in range(7):
  a=2.3999*j+r.uniform(-.266,.266)
  reach=r.uniform(.044,.128);h=r.uniform(.172,.258)+.04*(.1-reach)
  start=(r.uniform(-.023,.023),r.uniform(-.02,.02),-.043)
  p1=meadow.pt(*start,a,reach*.76,.016,h*.559)
  p2=meadow.pt(*start,a,reach,0.,h)
  strand(b,[start,p1,p2],[.0061,.004,.0018],'海棠 · 茎',6)
  for idx in range(4):
   t=.48+idx*.13
   p=mid(start,p1,t*2) if t<.5 else mid(p1,p2,(t-.5)*2)
   direction=a+(idx%2*2.-1.)*r.uniform(.261,1.961)
   base=meadow.pt(*p,direction,r.uniform(.021,.044),.0,r.uniform(.017,.04))
   b.tube(p,base,.0018,'海棠 · 茎',5,.0012)
   leaflet(b,base,direction,r,r.uniform(.056,.089),r.uniform(-.231,.618),'海棠 · 叶'+str(r.choice([0,1,1,2,3,3,5,8,8,8,9,9,10])))
  hue=r.choice([1,2,3,3,4,5])
  for it in range(r.choice([2,2,3,4])):
   ang=a+it*2.3999
   tip=meadow.pt(*p2,ang,r.uniform(.019,.043),.0,r.uniform(.016,.04))
   b.tube(p2,tip,.00136,'海棠 · 萼',5,.00113)
   if r.random()<.193:b.sphere(*tip,.0081,.0084,.01135,'海棠 · 瓣'+str(hue),6,5)
   else:rosetip(b,tip,ang,r,r.uniform(.028,.0463),hue)
def fronds(b,r,k):
 # Sedge by the coping. A fine core of upright leaves inside older arched blades.
 dyes()
 a0=r.uniform(.123,2.08)
 for j in range(7):
  rx=r.uniform(.0,.143);ph=j*2.3999
  xx=rx*cos(ph);yy=rx*sin(ph)
  h=r.uniform(.383,.759)
  for i in range(25):
   a=ph+2.3999*i+r.uniform(-.14,.14)
   u=sqrt(i/25)
   p=move2(xx,yy,a,.065*u,.0)
   ht=h*r.uniform(.644,1.26)*(1.14-.6*u)
   blade(b,*p,-.081,a,r.uniform(.011,.027),.05+u*r.uniform(.136,.341),ht+.16,u*ht*r.uniform(.342,.933),'麦冬'+str(r.choice([0,1,1,2,3,3,4,5,6,6,7])),7)
  if j%2:
   p=(xx,yy,-.12);q=(xx+.081*cos(a0),yy+.087*sin(a0),h+.196)
   b.tube(p,q,.0032,'麦冬4',5,.0023)
   for i in range(19):
    u=mid(p,q,1.-i*.0098)
    t=meadow.pt(*u,2.399*i,.0176,.0,.035)
    b.tube(u,t,.001,'海棠 · 叶4',4)
    b.sphere(*t,.0037,.0037,.0123,'花芯6',4,3)
