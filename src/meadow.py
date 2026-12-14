"""Groundcover and flowering perennials. Every corolla, blade and culm is editable.
A planting may reference a few individual specimen meshes or a group of plugs.
"""
from paving import *
from arbor import foliage
from collections import Counter
from functools import lru_cache
herbs=Counter()
def dyes():
 if '麦冬0'in mats:return
 for name,cols in {
  '麦冬':'182b13 2f481f 3b591f 49662a 566e2f 647d3a 859144 928b45',
  '花叶':'284326 315134 3b5821 547737 5b862b 7d9a41 749128 9ca957 afba6b 859245',
  '玉簪':'a99fa6 e9e6ed fdfbfa f5fff6 e3f5d6 fffef8 e5d6ed',
  '鸢尾':'452c84 42389c 5840a3 584fba 6f61cd 795ecc 8491ee a89de0 b0b4fc e3d9fa',
  '花芯':'ffc34f ffdda4 ffcc77 f9c241 e8b637 e9a820 f4de80 ebcaa7',
  '蓝花':'312262 382687 453c9a 484ba6 5558b5 5540ac 694ec1 6f7ad2 9169d3 8684db c2bce7',
  '绣球':'313688 5451a7 5a67bb 6975d6 637de0 878ce6 8784d5 a9a2f7 c6c9ff e2d6fc',
  '粉花':'872c43 b14463 b13049 cc4669 d25674 e46681 dc4d92 e685a3 f69dba ffc2da',
  '秋瓣':'c23a16 e3661f f59224 f7a512 f9bc2d eed24b fce686 fef2a1 fffbef',
 }.items():
  for ix,c in enumerate(cols.split()):foliage(name+str(ix),c,.197 if name in ('麦冬','花叶')else .263)
 material('花柄','879644',.67)
 material('绣球枝','5f6941',.74)
def pt(x,y,z,a,along=0,side=0,lift=0):
 return (x+cos(a)*along-sin(a)*side,y+sin(a)*along+cos(a)*side,z+lift)
def rosette(b,r,x,y,z,scale=1.,high=False):
 # Narrow, arching strap leaves of dwarf mondo grass. Long leaves spread low
 # over a crown of short upright, paler shoots. Width varies along each blade.
 start=r.uniform(-pi,pi)
 for j in range(r.randint(33,46)if high else r.randint(15,25)):
  t=r.betavariate(1.7,1.3)
  a=start+j*2.399963+r.uniform(-.32,.32)
  length=scale*(.107+.093*t)*r.uniform(.681,1.094)
  out=.078+.598*t
  m='麦冬'+str(r.choice([0,1,1,2,3,4,4,5,6] if t<.76 else [0,1,2,3,5,7]))
  width=r.uniform(.0041,.0092)*scale
  if high:
   twist=r.uniform(-.17,.194);n=6;i=len(b.v)
   for k in range(n+1):
    u=k/n
    dist0=length*(.021+out*u**1.613);dh=length*(u*(1.227-.124*t)-u*u*(.052+.783*t))
    v=r.uniform(.882,1.077)*width*.5*(1-.36*u)*(1 if k<n else .032)
    for sg in [1,-1]:b.v.append(pt(x,y,z-.014,a+u*twist,dist0,v*sg,dh))
    if k:
     ix=i+2*k;b.face((ix-2,ix-1,ix+1,ix),m,True)
  else:blade(b,x,y,z-.014,a,width*1.449,length*out,length*1.1,length*(.135+.67*t),m,3)
 herbs['矮麦冬丛']+=1
def clump(b,r,k,nx=4,ny=5,pitch=.247,detail=0):
 dyes()
 for iy in range(ny):
  for ix in range(nx):
   x=pitch*(ix-(nx-1)*.5+r.uniform(-.144,.143)+(iy%2-.5)*.287)
   y=pitch*(iy-(ny-1)*.5+r.uniform(-.126,.126))
   rosette(b,r,x,y,.0,r.uniform(.787,1.111),detail>0)
def groundcover(group,n=4,detail=0):
 return Variants('麦冬 · 丛植',group,n,lambda b,r,k:clump(b,r,k,detail=detail),732)
def broadleaf(b,r,p,a,L,W,h,m,n=7,fold=.062,smooth=.38,pointy=0):
 # A cordate lamina. The axial rib sits below the sides on the obverse
 # and secondary veins are stamped as a shallow crimp in the longitudinal profile.
 start=len(b.v);ring=10 if n>=8 else 4 if n>=5 else 2
 twist=r.uniform(-.287,.348);wavelength=r.uniform(5.3,8.1)
 for j in range(n+1):
  t=j/n
  half=max(.004,sin(t*pi)**(.444+pointy*.241))*(1.17-.593*t)*W*.5
  for i in range(ring+1):
   u=i*2/ring-1.
   swell=4*t*(1-t)
   run=L*(t+.054*(1-abs(u))*swell)
   across=u*half
   lift=h*t+L*(smooth*swell*.44)+fold*W*(u*u+.55*abs(u))*(.1+swell)
   if n>=8:lift+=swell*W*.018*cos(((t-abs(u)*.16)**1.229 if t>abs(u)*.16 else .01)*wavelength*tau)
   b.v.append(pt(*p,a+twist*t,run,across,lift))
   if i and j:
    idx=len(b.v)-1;q=idx-ring-1
    b.face((q-1,idx-1,idx,q),m,True)
 if n>=6:
  # A tapered midrib integrated with the exact surface.
  pts=[tuple(Vector(b.v[start+j*(ring+1)+ring//2])+Vector((0,0,.00068)))for j in range(n+1)]
  strand(b,pts,np.linspace(.00259,.00028,n+1),'花叶7',5)
def bell(b,p,a,radius,depth,rise,colour,mouth='玉簪2',n=10):
 # A continuous funnel opening into six pointed lobes.
 along=Vector((cos(a)*depth,sin(a)*depth,rise))
 across=Vector((-sin(a),cos(a),0.));up=along.normalized().cross(across)
 o=Vector(p);origin=len(b.v)
 for j,(t,rad)in enumerate([(0.,.047),(.32,.12),(.579,.25),(.813,.57),(.948,.93),(1.,1.)]):
  centre=o+along*t+up*depth*.148*sin(pi*t)
  for k in range(n):
   theta=tau*k/n
   tip=(1+cos(6*theta))*.5
   scale=1+.144*tip if j==5 else 1.
   v=centre+(up*cos(theta)+across*sin(theta))*rad*radius*scale+along*(.091*tip if j==5 else .0)
   b.v.append(tuple(v))
   if j:
    q=origin+(j-1)*n+k;qq=origin+(j-1)*n+(k+1)%n
    b.face((q,qq,qq+n,q+n),colour if j<4 else mouth,True)
 if n>=12:
  for k in range(6):
   t=k*tau/6
   tip=o+along*1.045+radius*(across*cos(t)+up*sin(t))*.298
   b.tube(o+along*.438,tip,.00059,'玉簪1',4)
   b.sphere(*tip,.00112,.00132,.00249,'花芯4',6,4)
def hosta(b,r,k,detail=1):
 dyes()
 a0=r.uniform(-pi,pi)
 for j in range(13 if detail else 8):
  a=a0+2.4*j+r.uniform(-.127,.146);t=j/13.
  L=r.uniform(.181,.281)*(1.14-.31*t);W=r.uniform(.106,.179)
  lift=r.uniform(.041,.16)+t*.124
  v=pt(0,0,0,a,L*.191,0,.061)
  b.tube((0,0,-.038),v,.0051,'花叶4',6)
  broadleaf(b,r,v,a,L,W,lift,'花叶'+str(r.choice([0,1,2,2,3,3,4])),13 if detail>1 else 7 if detail else 3,.081,.697)
 for j in range(2+k%2):
  a=a0+j*2.536;h=r.uniform(.381,.652)
  stalk=[pt(0.,0.,-.03,a,.128*t**1.547,.022*t,h*t) for t in np.linspace(0.,1.,8)]
  strand(b,stalk,np.linspace(.0053,.0024,8),'花柄',6 if detail else 4)
  for i in range(5 if detail else 3):
   n=3+i;p=stalk[n];ang=a+i*2.39996
   q=pt(*p,ang,.024,.012,.019)
   b.tube(p,q,.0026,'花柄',5)
   bell(b,q,ang,.0267,r.uniform(.061,.099),r.uniform(-.057,-.026),'玉簪1','玉簪3',18 if detail>=2 else 12 if detail else 6)
   epiphyte(b,*p,ang+.381,.015,.044,.007,'花叶5',.012) if detail else None
  for j0 in range(2):
   p=stalk[-1];ang=a+1.6*j0
   b.tube(p,pt(*p,ang,.0444,.0,.021),.0054,'玉簪3',7,.0083)
 herbs['玉簪']+=1
def salvia(b,r,k,detail=1):
 dyes()
 a0=r.uniform(-pi,pi)
 for idx in range(6 if detail else 5):
  a=a0+2.4*idx;w=r.uniform(.036,.201);h=r.uniform(.337,.631)
  n=11
  stalk=[pt(.0,.0,-.036,a,w*(.5*t+.498*t*t),sin(t*pi)*.027,h*t) for t in np.linspace(.0,1.,n+1)]
  strand(b,stalk,np.linspace(.0047,.0019,n+1),'花柄',6 if detail else 3)
  for j in range(2,7):
   for d0 in [-1,1]:
    ang=a+j*pi*.67+d0*pi*.499
    p=stalk[j];size=r.uniform(.052,.096)
    if detail:broadleaf(b,r,p,ang,size,size*.39,r.uniform(-.023,.042),'花叶'+str(r.choice([1,2,3,4,6])),3,.048,.583,1)
    else:blade(b,*p,ang,size*.431,size,.044,.031,'花叶3',2)
  hue=r.choice([1,2,3,4])
  for i in range(12 if detail else 9):
   t=i/(12 if detail else 9);u=7.+4*t;j=int(u)
   p=mid(stalk[j],stalk[min(len(stalk)-1,j+1)],u-j);ang=a+i*1.137
   rd=.0173-.0078*t;colour='蓝花'+str(min(10,hue+r.randint(0,4)+round(t*2.132)))
   if detail:
    b.sphere(*p,rd*.72,rd*.72,.0081,colour,6,4)
    for j0 in range(5 if detail>1 else 3):
     az=ang+j0*tau/(5 if detail>1 else 3)
     u0=pt(*p,az,.008,0.,.001)
     b.tube(p,u0,.0028,'蓝花2',5,.0048)
     blade(b,*u0,az,rd*.93,rd*.766,.0072,.0089,colour,2)
     blade(b,*u0,az+.111,rd*.537,rd*.323,.0097,.0016,'蓝花'+str(hue),2)
     if detail>1:b.sphere(*pt(*u0,az,.003,.001,.0024),.0018,.0018,.0013,'玉簪3',5,3)
   else:b.sphere(*p,rd,rd,.0114,colour,5,3)
 herbs['蓝花鼠尾草']+=1

