"""A topiary nursery. One geometry per leaf colour, size class and habit,
shared between planter beds. Normalised width = 2 m. Z=0 at the planting line.
Each shoot follows the clipped envelope and has decussate pairs of tapered leaves.
"""
from topiary import *
from botany import epiphyte
from mathutils import Vector
import arbor
import math
from collections import Counter
stock={};uses=Counter()
def coat():
 waxleaf()
 if '球冠 · 青0' in mats:return
 for t,colours in [('青','193522 214527 2c522c 436c3b 45672d 4f7432 64843e 72943d 859b40 90a748 a5b94b a8bd54'),
                    ('暖','2c401a 3d5328 4c682b 588034 568132 638636 779f3d 85a543 90a941 a7bb4d b6cc5a c2ce65'),
                    ('紫','321d2c 4c2835 522536 68263a 6e2c36 702e3d 863641 903243 aa3647 c2454f c84854 c95866')]:
  for j,c in enumerate(colours.split()):arbor.foliage('球冠 · '+t+str(j),c,.156)
 for nm,c in [('青','294328'),('暖','4a6529'),('紫','4d2433')]:
  m=material('球冠 · '+nm+'底',c,.702,.015,.021,.837,28.36,.019)
  nt=m.node_tree
  no=next(a for a in nt.nodes if a.type=='TEX_NOISE')
  no.inputs['Detail'].default_value=3.231;no.inputs['Roughness'].default_value=.641
  ramp=next(a for a in nt.nodes if a.type=='VALTORGB').color_ramp
  ramp.elements[0].position=.318;ramp.elements[1].position=.668
def leaf(b,tip,dirn,l,w,curve,bank,tint,quality):
 u=Vector(dirn).normalized();v=u.cross(Vector((.015,.0,1.)))
 if v.length<.00001:v=u.cross(Vector((1.,0,0)))
 v.normalize();n=v.cross(u).normalized()
 v,n=v*cos(bank)+n*sin(bank),n*cos(bank)-v*sin(bank)
 start=len(b.v)
 for j,(t,f) in enumerate([(0,.026),(.347,.438),(.66,.512),(.872,.324),(1.,.011)] if quality else [(0,.063),(.624,.498),(1.,.018)]):
  p=tip+u*(l*t)+n*(4*t*(1-t)*curve)
  b.v.append(tuple(p+v*(f*w)+n*(.17*w*f)))
  b.v.append(tuple(p))
  b.v.append(tuple(p-v*(f*w)+n*(.17*w*f)))
  if j:
   a=start+(j-1)*3
   for k in (a,a+1):b.face((k,k+3,k+4,k+1),tint,True)
def clipped_ball(b,r,kind,quality,k):
 coat()
 prefix='球冠 · '+kind
 c=Vector((0.,0.,.858));f=k*2.4381
 def form(u):
  # Large, slow undulations plus smaller weekly growth are continuous.
  x,y,z=u
  l=1.+.023*sin(7.*x+3.*z+f)*sin(5*y+2.363*z)+.019*sin(12.*y-4*x+f)*cos(12*z+x)
  l+=.012*cos(21*x-17*z+f)*sin(24*y+7*z)
  return Vector((x*.896,y*.897,z*.901))*l+c
 # Sturdy central stems and radial branches meet the clipped shell.
 for j in range(7):
  theta=2.39996*j
  u=Vector((cos(theta),sin(theta),0.))
  root=u*.119+Vector((0.,0.,-.119))
  fork=u*.137+Vector((0.,0.,.267))
  tip=u*.596+Vector((0.,0.,.842))
  b.tube(root,fork,.033,'bark',7,.026)
  b.tube(fork,tip,.026,'bark',7,.011)
  for gs in (1.,-1.):
   a=theta+.53*gs
   b.tube(mid(fork,tip,.416),(.686*cos(a),.686*sin(a),.357),.016,'bark',5,.008)
 mat=prefix+'底'
 n,F=(50,26) if quality else (34,18)
 i=len(b.v);b.v.append(tuple(form((0,0,-1))))
 for j in range(1,F):
  z=cos(pi*j/F-pi);p=sin(pi*j/F)
  for m in range(n):
   t=(m+.5*(j%2))*tau/n
   b.v.append(tuple(form((p*cos(t),p*sin(t),z))))
 t1=len(b.v);b.v.append(tuple(form((0,0,1))))
 for j in range(n):
  a=i+1+j;a1=i+1+(j+1)%n
  b.face([i,a1,a],mat,True)
  for jj in range(1,F-1):
   b.face([a,a1,a1+n,a+n],mat,True);a+=n;a1+=n
  b.face([a,a1,t1],mat,True)
 # Quasi-uniform shoots oriented normal to their local growth surface.
 N=1777 if quality else 722
 for j in range(N):
  z=-.86+(1.86*(j+r.random())/N);t=j*2.39996323+r.uniform(-.049,.047)
  radial=math.sqrt(max(0.,1.-z*z))
  dirn=Vector((radial*cos(t),radial*sin(t),z))
  base=form(dirn)
  side=Vector((-sin(t),cos(t),0))
  tangent=dirn.cross(side)
  root=base-dirn*.032
  tip=base+dirn*r.uniform(.032,.077)+side*r.uniform(-.043,.043)+tangent*r.uniform(-.024,.024)
  tip.z+=r.uniform(.012,.056)
  b.tube(root,tip,.0036,'olive',4,.00187)
  phi=r.uniform(-pi,pi)
  hue=r.randint(0,3)+int(.975+z)+int(.5+.5*sin(7.6*t))
  for q in range(3 if quality else 2):
   place0=root.lerp(tip,(.394,.722,.971)[q] if quality else (.51,.908)[q])
   phi+=pi*.5+r.uniform(-.158,.158)
   d0=side*cos(phi)+tangent*sin(phi)
   for sg in (-1,1):
    d=d0*sg+dirn*r.uniform(.331,1.047)
    d.z+=r.uniform(.29,.91)
    length=r.uniform(.039,.082) if quality else r.uniform(.062,.108)
    tone=prefix+str(min(11,hue+q*2+r.randint(0,2)))
    leaf(b,place0,d,length,length*r.uniform(.415,.632),r.uniform(.0047,.013),r.uniform(-1.1,1.1),tone,quality and (q==2 or r.random()<.21))
def shrub(group,xyz,whd,kind='青',variant=0,quality=0,yaw=0.):
 key=kind,quality,variant
 nm='修剪灌木 · '+kind+(' · 近' if quality else ' · 中')+str(1+variant)
 sc=(.5*whd[0],.5*whd[1],whd[2]/1.851)
 if key not in stock:
  b=Mesh()
  clipped_ball(b,Random(27381+6781*variant+376*quality),kind,quality,variant)
  ob=b.emit(nm,group,xyz,yaw);ob.scale=sc
  ob.data['品类']='常绿整形球 · '+kind
  ob.data['叶片']=1777*6 if quality else 722*4
  ob.data['枝梢']=1777 if quality else 722
  stock[key]=ob.data
 else:ob=add_inst(stock[key],nm,group,xyz,yaw,sc)
 uses[key]+=1
 return ob

