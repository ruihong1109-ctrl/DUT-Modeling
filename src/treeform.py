"""Woody plant architecture in local, metre-based coordinates.
Skeletons and terminal shoots use different random streams. Every leaf, hanging whip
and flower belongs to a shoot. Detail levels keep the same trunk and major branches.
Can generate arrays out of process and reuse the cache when assembling in Blender.
"""
from math import *
from random import Random
from pathlib import Path
import sys,os,json,hashlib,tempfile
import numpy as np
STOCK={
 'plane':(12.,8.2,'悬铃木','patch'), 'broad':(9.,7.,'阔叶乔木','bark'),
 'ginkgo':(10.,5.4,'银杏','furrow'), 'maple':(8.,6.2,'元宝枫','furrow'),
 'redmaple':(4.3,4.3,'红枫','bark'), 'crepe':(4.8,3.2,'紫薇','flaky'),
 'lilac':(3.6,3.3,'紫丁香','bark'), 'willow':(8.5,8.8,'垂柳','furrow'),
 'pine':(6.9,5.9,'黑松','pinebark'), 'cedar':(12.3,6.6,'雪松','pinebark'),
 'cypress':(5.4,1.6,'桧柏','furrow'), 'fir':(13.8,5.6,'水杉','furrow'),
 'magnolia':(5.7,5.5,'白玉兰','flaky'), 'yulan':(5.7,5.5,'玉兰花期','flaky'),
 'gold':(10.,5.4,'银杏秋色','furrow'), 'cherry':(5.6,5.4,'海棠','flaky'),
}
palette={
 'plane':'334621 465c29 59762b 779343 8aa345 9db54a',
 'broad':'2b491c 3a5825 547232 678c3b 84a349 9ca63e',
 'ginkgo':'435922 52642f 637e37 84a040 98ad3c b5bd42',
 'gold':'916d17 b79a1b e1af16 f0bc25 ffcc32 ffe25a',
 'maple':'345122 436632 516f2f 668236 719736 95a84a',
 'redmaple':'4e1920 771e27 8d3026 a23228 bc3d2e c55931',
 'willow':'455c21 59712e 778e3a 87a143 a6b448 b9bf4c',
 'magnolia':'2d4324 355024 465f2b 517334 6f8b42 849944',
 'crepe':'344523 435525 4c6824 738935 899935 90aa38',
 'cherry':'374221 475727 52652a 768b39 889736 9faa52',
 'lilac':'324623 41632e 4c772f 63923f 739143 8ea34c',
 'pine':'172e1c 1d3a20 294322 34522c 456432 5f7739',
 'cedar':'1c3328 1b4131 285338 346645 49784f 67875b',
 'cypress':'193021 234226 325431 3c6537 58783a 65843e',
 'fir':'2a4021 304f24 43622e 578334 6f9039 819e41',
 'yulan':'983e49 c86576 e7aca8 f9dfdd fff1e9 fff9f3',
 'pink':'8a2447 a43157 c23f6b da607e e57891 ee93b1',
 'plum':'572c72 633987 754992 9960ac b273bb c494ca'
}
TAU=pi*2
def pt(p,a,l,h):return p[0]+l*cos(a),p[1]+l*sin(a),p[2]+h
def shift(p,q):return p[0]+q[0],p[1]+q[1],p[2]+q[2]
def sub(p,q):return p[0]-q[0],p[1]-q[1],p[2]-q[2]
def scale(p,t):return p[0]*t,p[1]*t,p[2]*t
def unit(p):return scale(p,1./max(1.e-6,hypot(*p)))
def mix(p,q,t):return tuple(x*(1-t)+y*t for x,y in zip(p,q))
def point(arr,f):
 k=min(.99999999,max(0.,f))*(len(arr)-1);i=int(k)
 return mix(arr[i],arr[i+1],k-i)
def normalize(A):
 return A/np.maximum(1.e-7,np.linalg.norm(A,axis=-1,keepdims=True))
def matname(k):return '冠叶 · '+k
def trname(k):return '树皮 · '+k
def leaf_template(kind,lod):
 """Longitudinal coordinate, lateral displacement and folded/blade height.
 All close leaves are small folded meshes. No images or billboard planes."""
 if lod==0:
  return ([(0,0,0),(.51,-.51,.083),(1,0,.012),(.65,.445,-.064)],[(0,1,2,3)])
 if lod==1:
  # Two broad folded faces read as a curved hexagon from the camera.
  if kind in ('gold','ginkgo'):
   return ([(0,0,0),(.359,-.09,.003),(.701,-.511,.093),(.984,-.228,.121),(.861,.004,.017),(.945,.279,.098),(.73,.512,.113),(.344,.105,.021)],[(0,1,2,4,6,7),(2,3,4),(4,5,6)])
  if kind in ('plane','maple','redmaple'):
   return ([(0,0,0),(.27,-.103,.021),(.397,-.485,.116),(.588,-.263,.048),(.747,-.382,.103),(1.,0,-.076),(.689,.349,.077),(.528,.27,.026),(.442,.491,.095),(.232,.168,.046)],[(0,1,3,7,9),(1,2,3),(3,4,5,6,7),(7,8,9)])
  return ([(0,0,0),(.271,-.413,.127),(.68,-.398,.09),(1,0,-.132),(.622,.414,.088),(.29,.396,.117),(.471,0,-.033)],[(0,1,2,3,6),(0,6,3,4,5)])
 if kind in ('ginkgo','gold'):
  edge=[(0,0,0),(.324,-.038,0),(.542,-.323,.1),(.773,-.532,.198),(.918,-.454,.217),(.984,-.297,.184),(1.,-.103,.115),(.871,.012,.064),(.912,.089,.102),(.968,.161,.097),(.924,.382,.16),(.798,.512,.14),(.685,.463,.085),(.498,.282,.065),(.321,.039,.006)]
  centre=(.662,0,-.013)
 elif kind in ('maple','redmaple','plane'):
  if kind=='plane':
   edge=[(0,0,0),(.197,-.082,0),(.251,-.273,.05),(.422,-.512,.072),(.496,-.294,.029),(.748,-.371,.068),(.718,-.185,.069),(.872,-.138,.061),(1,0,-.023),(.863,.161,.046),(.72,.162,.042),(.774,.382,.061),(.479,.271,.032),(.418,.499,.11),(.272,.301,.052),(.216,.093,.022)]
  else:
   edge=[(0.,0,0),(.283,-.024,0),(.223,-.31,.04),(.452,-.211,.04),(.667,-.512,.081),(.634,-.101,0),(.794,-.151,.018),(1.,0,.011),(.798,.102,.026),(.644,.091,.022),(.639,.506,.083),(.431,.216,.028),(.219,.342,.088),(.286,.037,.029)]
  centre=(.515,0,-.012)
 else:
  return ([(0,0,0),(.322,-.458,.16),(.32,0,0),(.33,.432,.121),(.69,-.454,.071),(.693,0,-.025),(.681,.435,.032),(1,0,-.121)],[(0,1,2),(0,2,3),(1,4,5,2),(2,5,6,3),(4,7,5),(5,7,6)])
 # centreline fan with the cut-out stems modelled separately where necessary
 n=len(edge)
 return [centre]+edge,[(0,j+1,(j+1)%n+1)for j in range(n)]
class Plant:
 def __init__(self,kind,detail=1,variant=0):
  self.kind=kind;self.detail=detail;self.variant=variant
  self.h,self.w,self.label,self.bark=STOCK[kind]
  tag={'gold':'ginkgo','yulan':'magnolia'}.get(kind,kind)
  self.pattern=tag
  seed=10973+773*variant+713*list(STOCK).index(tag)
  self.rng=Random(seed);self.tw=Random(seed+251)
  self.nr=np.random.default_rng(seed+19)
  self.limbs=[];self.shoots=[];self.blades=[];self.spray=[];self.pink=[];self.ribbon=[]
  self.hits={};self.asset={};self.slots=[];self.vertices=[];self.starts=0
  self.indices=[];self.slots_i=[];self.widths=[];self.smooth=[]
 def get(self,m):
  if m not in self.asset:self.asset[m]=len(self.slots);self.slots.append(m)
  return self.asset[m]
 def path(self,pts,r,mat=None,steps=6,minlod=0):
  if minlod>self.detail:return pts
  self.limbs.append((pts,r,mat or self.bark,steps))
  return pts
 def fork(self,start,to,thick,end,arc=0.,bend=.113,n=4,col=None,sides=6,lowest=0):
  # Interpolated branch with a drooping chord and a slight upward terminal bend.
  rng=self.rng;pts=[]
  L=dist(start,to)
  for j in range(n+1):
   t=j/n
   v=mix(start,to,t)
   b=4*t*(1-t)
   dx,dy,dz=(b*rng.uniform(-bend,bend)*L for i in range(3))
   pts.append((v[0]+dx,v[1]+dy,v[2]+b*arc+dz*.48))
  if thick>.024 and n>=3:
   # Cut the sharp corners before growing twigs from this centreline.
   # Keep both endpoints, so the branches and all daughter shoots stay connected.
   pts=[pts[0]]+[v for j in range(1,n)for v in (mix(pts[j],pts[j-1],.29),mix(pts[j],pts[j+1],.29))]+[pts[-1]]
   n=len(pts)-1
  self.path(pts,[thick*(1-(j/n)**1.12)+end*(j/n)**1.12 for j in range(n+1)],col,sides,lowest)
  return pts
 def shoot(self,path,radius,hint=-5,weight=1.,boost=0):
  self.shoots.append((path,radius,atan2(path[-1][1]-path[0][1],path[-1][0]-path[0][0])if hint==-5 else hint,weight,boost))
 def base(self,z,r,drift=.124,crown=1.,white=False):
  rng=self.rng;angle=rng.uniform(-pi,pi)
  # The bark/lime boundary is part of the trunk rather than a loose tube.
  knee=min(1.04,z*.54)
  v=pt((0,0,0),angle,drift,z)
  p0=(0,0,-.314);root=(0.,0.,-.018)
  spine=[p0,root,pt(mix(root,v,.069),angle+1.9,.03,.0),mix(root,v,.21),pt(mix(root,v,knee/z),angle+1.87,.041,0),pt(mix(root,v,.681),angle-.36,.09,0),pt(mix(root,v,.873),angle+.713,.041,0),v]
  if self.pattern=='ginkgo':
   spine=[p0,root,pt(mix(root,v,.074),angle+.287,.012,.0),mix(root,v,.211),pt(mix(root,v,knee/z),angle+1.176,.026,0),pt(mix(root,v,.614),angle+.113,.037,0),pt(mix(root,v,.844),angle+.795,.016,0),v]
  radii=[1.333*r,1.428*r,1.161*r,1.*r,.965*r,.894*r,.827*r,crown*r]
  if white:
   self.path(spine,radii,'painted',15)
  else:self.path(spine,radii,None,15)
  for j in range(6 if r>.1 else 4):
   a=angle+j*2.399;d=rng.uniform(1.72,2.96)
   self.fork(pt(mix(root,v,.107),a,.372*r,.157*r),pt(root,a,r*d,-.099),r*.631,r*.068,-r*.167,.084,4,'lime'if white else None,7,1)
  return v
 def plane(self):
  # Pollard on the historic avenues: a squat base, flaring shoulder forks,
  # then long shoots reaching the high canopy over the road.
  r=self.rng;u=r.uniform
  q=self.base(u(2.409,2.851),u(.237,.338),u(.067,.431),.98,True)
  n=4+self.variant%2
  yaw=u(-pi,pi)
  for j in range(n):
   a=yaw+j*TAU/n+u(-.238,.238)
   endpoint=pt(q,a,u(1.125,2.326),u(.821,1.947))
   limb=self.fork(q,endpoint,u(.113,.176),.109,-.253,.073,5,None,10)
   elbow=limb[-2]
   # One weathered pollard cut near the fork.
   cut=self.fork(limb[-1],pt(limb[-1],a+.114,.124,.241),.128,.116,.01,.043,2,'knot',9,1)
   for k in range(3):
    a1=a+(k-1)*u(.67,1.426)+u(-.176,.171)
    length=u(.654,2.168)
    h=u(3.118,5.272)
    if k==1:h*=1.067
    e=pt(endpoint,a1,length,h)
    wand=self.fork(endpoint if k!=1 else elbow,e,.066,.029,-.333,.041,5,None,7)
    for s in range(5):
     a2=a1+s*2.399+u(-.444,.444)
     p=point(wand,.453+.134*s)
     y=pt(p,a2,u(.596,1.556),u(.774,2.238) if s!=4 else u(1.061,2.446))
     subl=self.fork(p,y,.031,.011,-.114,.054,3,None,5,1)
     self.shoot(subl,u(.653,1.138),a2,u(.771,1.15),.142)
   centre=self.fork(elbow,pt(elbow,a+pi,u(.366,.911),u(4.744,6.449)),.063,.017,-.156,.059,5,None,6)
   for k in range(4):
    theta=a+2.111*k
    start=point(centre,.56+k*.144)
    edge=pt(start,theta,u(.638,1.395),u(.976,2.56))
    self.shoot(self.fork(start,edge,.024,.008,-.157,.058,4,None,5,1),u(.752,1.193),theta,1.13,.161)
 def gingko(self):
  # Strong central leader, angled whorls and a rather open lower storey.
  r=self.rng;u=r.uniform
  q=self.base(u(2.073,2.461),u(.104,.15),.109,.86,True)
  tip=(q[0]+u(-.418,.421),q[1]+u(-.341,.577),9.837)
  leader=self.fork(q,tip,.092,.007,.021,.012,15,None,10)
  theta=u(-pi,pi)
  for j in range(26):
   t=.0322*j;start=point(leader,t)
   theta+=u(2.047,2.701)
   depth=(1-t**1.456)*u(1.224,2.494)
   end=pt(start,theta,depth,min(9.96-start[2],u(1.236,2.672)))
   arm=self.fork(start,end,.043*(1.-.587*t),.012,-.348,.057,5,None,6)
   self.shoot(arm,u(.291,.498),theta,.836)
   for k in range(3):
    p=point(arm,.247+k*.232)
    a=theta+(-1)**k*u(.692,1.331)
    p1=pt(p,a,depth*u(.177,.663),min(10.123-p[2],u(.674,1.746)))
    k0=self.fork(p,p1,.017,.005,-.137,.083,3,None,5,1)
    self.shoot(k0,u(.352,.627),a,.991)
  self.shoot(leader[-2:],.411,theta,1.11)
 def broad(self):
  kind=self.kind
  r=self.rng;u=r.uniform
  h=self.h;W=self.w;small=kind in ('lilac','crepe')
  multi=kind in ('magnolia','yulan','cherry','lilac','crepe','redmaple')
  degree=(6 if multi else 5)
  ry=.254 if kind not in ('lilac','crepe')else .153
  p=self.base(h*(u(.084,.161)if multi else u(.218,.303)),.023*W,.116,.927,kind in ('maple','broad'))
  startangle=u(-pi,pi)
  for i in range(degree):
   angle=startangle+i*2.399+u(-.289,.218)
   out=u(.141,.268) if i else .0581
   # Scaffold forks.
   end=pt(p,angle,W*out,h*(u(.209,.383) if i else .324))
   limb=self.fork(p,end,W*.0124,W*.0074,-.024*h,.108,5,None,8)
   for j in range(3):
    a=angle+(j-1)*u(.733,1.617)
    v=point(limb,[.629,1.,.831][j])
    reach=u(.128,.198)*W
    goal=pt(v,a,reach,h*u(.111,.224))
    if not i:goal=pt(v,a,reach*.623,h*u(.203,.258))
    shoot=self.fork(v,goal,.008*W,.0039*W,-.017*h,.089,4,None,6)
    for k in range(4 if small else 5):
     angle2=a+2.399*k+u(-.25,.343)
     z=point(shoot,.343+.154*k)
     low=u(.062,.159)*W
     length=u(.053,.185)*h
     if not i:length=u(.093,.193)*h
     v2=pt(z,angle2,low,length)
     tip=self.fork(z,v2,.00381*W,.00139*W,-h*.012,.08,3,None,5,1)
     self.shoot(tip,u(.078,.178)*W,angle2,u(.81,1.18),.096)
 def willow(self):
  r=self.rng;u=r.uniform
  root=self.base(u(1.3,1.93),u(.255,.329),u(.19,.578),1.0)
  angle=u(0,TAU)
  for j in range(5):
   a=angle+TAU*j/5.+u(-.281,.261)
   tip=pt(root,a,u(.94,1.855),u(2.123,3.021))
   arm=self.fork(root,tip,.141,.073,-.362,.094,6,None,9)
   for k in range(4):
    a1=a+u(-1.317,1.317)
    start=point(arm,.457+k*.181)
    end=pt(start,a1,u(.68,2.317),u(.998,2.811))
    limb=self.fork(start,end,.066,.024,.305,.057,4,None,7)
    for j2 in range(3):
     q=point(limb,.559+j2*.217)
     a2=a1+(j2-1)*1.391
     p=pt(q,a2,u(.663,1.648),u(.156,1.287))
     v=self.fork(q,p,.022,.009,.303,.049,4,None,5,1)
     self.shoot(v,u(.557,1.053),a2,.56)
     for k2 in range(7):
      start=point(v,.231+k2*.127)
      aa=a2+u(-1.801,1.801);h=min(start[2]-u(.529,1.739),u(1.826,5.793))
      run=u(.136,.893);twist=u(-.26,.247)
      tendril=[start]
      for m in range(1,8):
       f=m/7.;end=pt(start,aa+twist*f,run*(1.-(1.-f)**3),.271*f*(1-f)-f**1.466*h)
       tendril.append((end[0]+.067*sin(f*5.16),end[1]+twist*f,end[2]))
      self.ribbon.append((tendril,aa))
 def pine(self):
  # Horizontal, irregular cloud-pruned branches. The smaller forks carry radial
  # clusters of needles and upright buds.
  r=self.rng;u=r.uniform
  yaw=u(-pi,pi)
  q=self.base(.912,.184,.376,.977)
  trunk=self.fork(q,pt(q,yaw,1.269,4.394),.178,.035,.087,.093,9,None,11)
  for j in range(12):
   t=j/12.
   a=yaw+j*2.399+u(-.352,.352)
   p=point(trunk,.071+.921*t)
   radial=u(2.122,3.181)*(1.-t**1.941*.526)
   end=pt(p,a,radial,u(.069,.571))
   arm=self.fork(p,end,.089-.052*t,.032-.015*t,-.223,.09,5,None,7)
   for k in range(4):
    v=point(arm,.246+.251*k)
    facing=a+(u(.57,1.441)*(-1)**k if k<3 else .0)
    v2=pt(v,facing,u(.411,1.379),u(.041,.312))
    tip=self.fork(v,v2,.029,.012,-.12,.082,3,None,5,1)
    self.shoot(tip,u(.827,1.342),facing,1.81,.01)
 def spire(self):
  conical=self.kind=='cypress';r=self.rng;u=r.uniform
  W=self.w;h=self.h
  q=self.base(.39 if conical else u(1.839,2.986),W*(.046 if conical else .027),.064,.977,not conical and self.kind=='fir')
  leader=self.fork(q,pt(q,.421,.213,h-q[2]),W*(.04 if conical else .024),.009,0.,.006,12,None,9)
  angle=u(0,TAU);levels=21 if conical else 17
  for j in range(levels):
   t=j/levels
   start=point(leader,t)
   for k in range(4 if conical else 6):
    a=angle+j*2.399+TAU*k/(4 if conical else 6)+u(-.187,.18)
    L=W*(1.-t**(2.1 if conical else .767))*u(.267,.493)
    end=pt(start,a,L,min(h*1.052-start[2],h*u(.143,.268)if conical else h*u(-.034,.061)))
    tip=self.fork(start,end,W*.0051,.006,(-.222 if not conical else -.086)*(1.-t),.029,4,None,5,1)
    self.shoot(tip,u(.171,.216) if conical else (.246+L*.257),a,1.237,.0)

 def terminals(self):
  r=self.tw;u=r.uniform;kind=self.kind;lod=self.detail
  width,height=self.w,self.h
  conifer=kind in ('fir','cypress','pine','cedar')
  small=kind in ('lilac','crepe')
  blossom=kind in ('lilac','crepe','cherry')
  gink=kind in ('gold','ginkgo')
  # shoot, leaf pitch, characteristic blade length and aspect
  lf,aspect={
   'plane':(.223,.981),'broad':(.197,.684),'maple':(.176,.867),'redmaple':(.108,.968),
   'ginkgo':(.123,1.027),'gold':(.123,1.027),'magnolia':(.168,.522),'yulan':(.142,.72),
   'lilac':(.102,.528),'crepe':(.088,.514),'cherry':(.127,.562),'willow':(.189,.271),
   'pine':(.213,.272),'cedar':(.19,.375),'fir':(.191,.311),'cypress':(.142,.311)
  }[kind]
  high=lod>=2
  for cid,(path,radius,facing,amount,boost) in enumerate(self.shoots):
   # Higher shoots tilt into the light, low ones arch outward.
   count=(4,8,13,19)[lod]
   if kind in ('pine','cedar','fir'):count+=(1,3,5,7)[lod]
   if gink:count+=(0,1,5,6)[lod]
   if kind=='yulan':count=(3,6,10,12)[lod]
   if small:count-=1
   if kind=='willow':count=(4,8,11,12)[lod]
   for j in range(count):
    f=(j+.3)/count*.932+.048
    tip=j==count-1
    theta=facing+(u(-.3,.3) if tip else (j*.5+r.random()*.2)*pi+u(-.29,.29))
    start=point(path,f)
    reach=radius*u(.36,1.11)*(1.08 if kind=='plane'else 1.)
    lift=radius*u(-.42+boost,.923+boost)
    if conifer:lift=radius*u(-.016,.407)
    if kind=='pine':lift=radius*u(-.053,.169)
    if kind=='cypress':lift=u(.131,.468)
    if kind=='willow':lift=radius*u(-.725,.091)
    if kind=='yulan':lift=lift*.89+radius*.276
    if gink:lift+=radius*.196
    end=pt(start,theta,reach,lift)
    mid0=pt(mix(start,end,.5),theta+pi*.5,reach*u(-.174,.144),-reach*u(-.073,.148))
    pos=[start,mid0,end]
    if kind=='yulan' and high:
     tt=pt(mix(start,mid0,.591),theta+pi*.5,reach*.063,.023*lift)
     rr=pt(mix(mid0,end,.477),theta-pi*.5,reach*.044,.046*lift)
     pos=[start,tt,mid0,rr,pt(end,theta,-.033,-.049),end]
     self.path(pos,[.0103,.0089,.0077,.0064,.0048,.0049],'twig',6 if lod==3 else 4,1)
    elif high or kind=='yulan':self.path(pos,[.0077,.0043,.00196],'twig',4 if high else 3,1)
    elif lod==1:self.path([start,end],[.007,.0023],'twig',3,1)
    # Stars and seeds.
    if kind=='yulan':
     if r.random()<.815:
      self.pink.append((end,theta,u(.087,.151),u(.14,1.),'yulan'))
     if r.random()<.512:
      low=pt(mid0,theta+1.414,.168,u(.081,.228))
      self.path([mid0,low],[.0041,.0021],'twig',4,1)
      self.pink.append((low,theta-.55,u(.052,.133),u(.06,.782),'yulan'))
     continue
    if blossom and r.random()<(.334 if kind!='cherry' else .24):
     self.pink.append((end,theta,u(.055,.091),.93,'plum'if kind=='lilac'else 'pink'))
    col=u(-.91,.729)+1.19+start[2]/height*2.13
    m=max(3,round(amount*u(.92,1.25)*(4,8,13,15)[lod]))
    if kind=='willow':m=round(m*2.061)
    if kind=='cypress':m=max(4,round(m*1.12))
    if gink:m=round(m*(1.17,1.035,1.035,1.119)[lod])
    if conifer and high:
     for k in range((4,6)[lod-2]):
      v=point(pos,.17+.83*(k+.5)/(4,6)[lod-2])
      self.spray.append((v,theta,col,u(.062,.153)if kind=='pine' else u(.071,.162)))
    # Sun leaves are on shorter shoots. Shaded leaves are broader.
    for k in range(m):
     f1=(k+.731)/m;v=point(pos,.018+.982*f1)
     alpha=theta+(k+.472)*2.39996+u(-.377,.376)
     elev=u(-.82,.81)+.33*f1
     if conifer:elev=u(-.082,1.231)
     if kind=='willow':elev-=.59
     if kind=='plane':elev-=.083
     if gink:elev-=.082
     twist=u(-.844,.843)
     length=lf*(4.07,1.987,1.077,.921)[lod]*u(.677,1.218)*((.639,.612,.707,.811)[lod] if gink else 1.)
     if conifer:length*=(1.217 if not high else .941)
     if kind=='redmaple':length*=1.048
     if small:length*=1.35
     if kind=='willow':length*=1.16
     base=col+u(-1.32,1.39)+(.36 if kind=='gold'else 0.)
     self.blades.append((v[0],v[1],v[2],alpha,elev,twist,length,aspect*length*u(.802,1.127),base))
  if kind=='willow':
   for k,(path,facing)in enumerate(self.ribbon):
    if (lod==0 and k%4!=0) or (lod==1 and k%2):continue
    if lod>0:self.path(path,[.0071-.0051*j/7 for j in range(8)],'olive',3,1)
    m=round((1.+path[0][2]-path[-1][2])*(1.89,4.246,9.317,14.18)[lod])
    for j in range(m):
     q=point(path,(j+.5)/m);a=facing+j*2.399+u(-.127,.131)
     length=lf*u(.754,1.254)*(4.331,2.321,1,.984)[lod]
     self.blades.append((*q,a,u(-1.34,-.443),u(-.84,.95),length,length*(.39 if lod==0 else .192),u(1.314,4.796)))
 def push(self,pts,faces,slot,smooth=True):
  pts=np.asarray(pts,dtype='f')
  if not len(pts):return
  self.vertices.append(pts)
  fc=np.array(faces,dtype=np.int32)
  self.indices.append(fc.reshape(-1)+self.starts)
  self.widths.append(np.full(len(fc),fc.shape[1],dtype=np.int32))
  self.slots_i.append(np.full(len(fc),slot,dtype=np.int32)if np.ndim(slot)==0 else np.asarray(slot,dtype=np.int32).reshape(-1))
  self.smooth.append(np.full(len(fc),smooth,dtype=np.bool_))
  self.starts+=len(pts)
 def patch(self,pts,faces,slot,smooth=True):
  # Equal-topology parametric patches are batched for rapid Blender loading.
  nverts=pts.shape[1]
  first=self.starts
  self.vertices.append(np.asarray(pts.reshape((-1,3)),dtype='f'))
  if not isinstance(faces,np.ndarray):
   widths=np.array([len(t)for t in faces],dtype=np.int32)
   fix=np.array([u for t in faces for u in t],dtype=np.int32)
  else:
   widths=np.full(len(faces),faces.shape[1],dtype=np.int32);fix=faces.ravel()
  self.indices.append((fix[None,:]+np.arange(len(pts),dtype=np.int32)[:,None]*nverts+first).ravel().astype(np.int32))
  self.widths.append(np.tile(widths,len(pts)))
  if np.ndim(slot)==0:self.slots_i.append(np.full(len(pts)*len(faces),slot,dtype=np.int32))
  elif np.ndim(slot)==1:self.slots_i.append(np.repeat(slot,len(faces)).astype(np.int32))
  else:self.slots_i.append(np.asarray(slot,dtype=np.int32).ravel())
  self.smooth.append(np.full(len(pts)*len(faces),smooth,dtype=np.bool_))
  self.starts+=len(pts)*nverts
 def knit(self):
  """Variable radius, slightly fluted stems and lateral shoots with a transported ring frame."""
  buckets={}
  for pts,r,mat,sides in self.limbs:
   if self.detail==0:
    if r[0]<.019 and mat not in ('twig',):continue
    if len(pts)>3:pts=pts[::len(pts)//2][:2]+[pts[-1]];r=r[::len(r)//2][:2]+[r[-1]]
    sides=min(sides,5)
   elif self.detail==1:sides=max(3,round(sides*.764))
   elif self.detail==3:sides=max(5,round(sides*1.29))
   buckets.setdefault((len(pts),sides,mat=='painted'),[]).append((pts,r,self.get(trname(self.bark if mat=='painted' else mat))))
  for (l,n,painted),rows in buckets.items():
   pts=np.array([a[0]for a in rows]);r=np.array([a[1]for a in rows]);slots=np.array([a[2]for a in rows])
   tangent=normalize(np.diff(np.concatenate([pts[:,:1,:],pts,pts[:,-1:,:]],1),axis=1)[:,:-1,:]+np.diff(np.concatenate([pts[:,:1,:],pts,pts[:,-1:,:]],1),axis=1)[:,1:,:])
   dirs=tangent[:,0];u=normalize(np.cross(dirs,np.where((abs(dirs[:,2])<.88)[:,None],[[0.,0.,1.]],[[1.,0.,0.]])))
   axes=[]
   for j in range(l):
    z=tangent[:,j,:]
    u=normalize(u-np.sum(u*z,-1)[:,None]*z);v=np.cross(z,u);axes.append((u,v))
   basis=np.transpose(np.array(axes),(2,0,1,3))
   angle=TAU*np.arange(n)/n;perp=basis[:,:,0,None,:]*np.cos(angle)[None,None,:,None]+basis[:,:,1,None,:]*np.sin(angle)[None,None,:,None]
   rads=r[:,:,None,None]*(self.nr.uniform(.943,1.072,(len(pts),1,n,1))if n>=6 else 1)
   result=pts[:,:,None,:]+perp*rads
   fc=[]
   for j in range(l-1):
    for k in range(n):
     a=j*n+k;b=j*n+(k+1)%n
     fc.append((a,b,b+n,a+n))
   fc.append(tuple(range(n*l-n,n*l)))
   if n>4:fc.append(tuple(range(n-1,-1,-1)))
   if painted:
    slots=np.repeat(slots[:,None],len(fc),axis=1)
    slots[:,:n*(4 if l==8 else 1)]=self.get(trname('lime'))
    if n>4:slots[:,-1]=self.get(trname('lime'))
   self.patch(result.reshape((len(pts),l*n,3)),fc,slots)
 def leaves(self):
  if not self.blades:return
  kind=self.kind;lod=self.detail
  data=np.array(self.blades)
  idx=[self.get(matname(kind)+str(k)) for k in range(6)]
  self.hits['leaf']=len(data)
  frac=self.nr.random(len(data))
  # At ordinary near distances, lobed leaves are intermixed with folded silhouettes.
  # The closest level keeps the full species-specific outline throughout.
  if lod==2:
   indexes=[(2,frac<.37),(1,frac>=.37)]
  else:indexes=[(lod,slice(None))]
  for detail,sel in indexes:
   T=data[sel]
   if not len(T):continue
   a,el,tw,L,W,tone=T[:,3:].T
   ps=T[:,:3]
   along=np.column_stack((np.cos(a)*np.cos(el),np.sin(a)*np.cos(el),np.sin(el)))
   side=np.column_stack((-np.sin(a),np.cos(a),np.zeros(len(T))))
   normal=np.cross(along,side)
   up=np.cos(tw)[:,None]*normal-np.sin(tw)[:,None]*side
   across=np.cos(tw)[:,None]*side+np.sin(tw)[:,None]*normal
   u,v=leaf_template(kind,detail)
   axes=np.stack((along*L[:,None],across*W[:,None],up*W[:,None]),axis=1)
   co=ps[:,None,:]+np.matmul(np.array(u)[None,:,:],axes)
   slots=np.take(idx,np.clip(np.rint(tone).astype(int),0,5))
   self.patch(co,v,slots,True)
   if detail==3 and kind in ('plane','maple','redmaple','ginkgo','gold','magnolia','broad'):
    # A narrow raised midrib from the petiole to the distal lamina.
    # Ribbons follow the same folded mesh, avoiding detached detail planes.
    lighter=np.take(idx,np.clip(np.rint(tone+1.236).astype(int),0,5))
    target=8 if kind in ('maple','redmaple')else 9 if kind=='plane' else 8
    if kind in ('plane','maple','redmaple','ginkgo','gold'):
     rib=co[:,[1,0,target]]
    else:rib=co[:,[0,2,5,7]]
    n=len(rib[0])
    half=np.linspace(.009,.0021,n)[None,:,None]*(W[:,None]*across)[:,None,:]
    b=rib+.00036*up[:,None,:];vtx=np.stack([b-half,b+half],2).reshape((len(b),2*n,3))
    self.patch(vtx,[(j,j+2,j+3,j+1)for j in range(0,2*(n-1),2)],lighter)
 def needles(self):
  if not self.spray:return
  key=self.kind
  n=(8 if key=='pine'else 6) if self.detail==2 else 12
  T=np.repeat(np.array([(*p,a,col,L)for p,a,col,L in self.spray]),n,axis=0)
  R=self.nr;origin=T[:,:3]
  length=T[:,5]*R.uniform(.55,1.39,len(T))
  theta=T[:,3]+R.uniform(-2.883,2.842,len(T))
  el=R.uniform(-.188,1.458,len(T))
  side=np.column_stack((-np.sin(theta),np.cos(theta),np.zeros(len(T))))*length[:,None]*(.083 if key=='pine'else .107)
  along=np.column_stack((np.cos(theta)*np.cos(el),np.sin(theta)*np.cos(el),np.sin(el)))*length[:,None]
  slot=np.clip(np.rint(T[:,4]+R.uniform(-1.326,1.572,len(T))).astype(int),0,5)
  slots=np.take([self.get(matname(key)+str(i))for i in range(6)],slot)
  self.patch(np.stack((origin,origin+along*.32-side*.51,origin+along,origin+along*.32+side*.49),1),[(0,1,2,3)],slots,False)
  self.hits['needle']=len(T)
 def flowers(self):
  if not self.pink:return
  colour=self.pink[0][-1]
  yd=colour=='yulan'
  lod=self.detail;R=self.nr
  self.hits['flower']=len(self.pink)
  # Nine unequal tepals in three overlapping whorls. The inner whorl is more upright.
  k=(4 if lod==0 else 6 if lod==1 else 9) if yd else (5 if lod==0 else 12)
  data=np.repeat(np.array([(*p,a,size,op)for p,a,size,op,key in self.pink]),k,axis=0)
  n=len(data);nr=np.arange(n)%k
  theta=data[:,3]+nr*TAU/(3 if yd else 5)+np.floor(nr/(3 if yd else 5))*.954+R.uniform(-.141,.13,n)
  h=data[:,4]*R.uniform(.88,1.122,n)*(1.77 if lod==0 else 1.12 if lod==1 else 1.)
  start=data[:,0:3]
  tilt=data[:,5]
  a=data[:,3]+.344
  incline=(.124+.491*tilt)*np.sin(data[:,3]*3.56)
  up=normalize(np.column_stack((np.cos(a)*incline,np.sin(a)*incline,np.ones(n))))
  if not yd:
   incline=R.uniform(-1.237,1.151,n)
   up=normalize(np.column_stack((np.cos(theta)*incline,np.sin(theta)*incline,np.ones(n))))
   start=start+up*h[:,None]*R.uniform(.046,.614,n)[:,None]
  forward=normalize(np.cross(up,np.column_stack((-np.sin(theta),np.cos(theta),np.zeros(n)))))*-1
  side=np.cross(up,forward)
  opacity=R.uniform(.864,1.103,n)*(1.-np.floor(nr/3)*.207 if yd else .902)
  tlist=np.array([0,.109,.224,.361,.525,.68,.785,.876,.955,.98,.995,1.]) if lod==3 and yd else np.array([0,.176,.38,.674,.832,.951,1.])if lod>=2 and yd else np.array([0,.433,.762,1.])if lod>=1 else np.array([0,.477,1.])
  struts=[-.5,-.28,0,.28,.5] if lod==3 and yd else [-.5,0,.5] if lod>=2 else [-.5,.5]
  side0=R.uniform(-.073,.088,n)
  spread=tilt*opacity
  co=[]
  for t in tlist:
   width=(.041+sin(pi*(t**1.559))**.564)*(.576 if yd else .582)
   centre=h*(.238*(1-t)*t+(1.214*spread+.081)*t**1.394)
   height=h*((1.0+.228*spread)*t-.834*spread*t**2.489)
   for j in struts:
    xi=centre-h*.276*width*j*j
    yi=h*(j*width+side0*t*t)
    zi=height+h*(.322*j*j*width+.035*np.sin(5.76*t+theta)*t+.066*j*np.sin(theta*3.416)*t*t)
    co.append(start+xi[:,None]*forward+yi[:,None]*side+zi[:,None]*up)
  co=np.stack(co,axis=1);fc=[];cols=[]
  ids=[self.get(matname(colour)+str(j)) for j in range(6)]
  for i in range(len(tlist)-1):
   for j in range(len(struts)-1):
    c=i*len(struts)+j
    fc.append((c,c+len(struts),c+len(struts)+1,c+1))
    if yd and lod>=2:
     tone=4.788-(3.686*(1-np.clip(tlist[i]/.347,0.,1.))**1.23)*(1.-.458*abs(struts[j]+struts[j+1]))
     jitter0=.464*np.sin(theta*9.886)+R.uniform(-.289,.367,n)
    else:tone=(4.47 if i else 2.17) if yd and lod else 3.218;jitter0=R.uniform(-.93,1.318,n)
    cols.append(np.take(ids,np.clip(np.rint(tone+jitter0).astype(int),0,5)))
  self.patch(co,fc,np.stack(cols,axis=1),True)
  if yd and lod>=2:
   # Three sepals, a central column and a ring of anthers for the nearest buds.
   N=len(self.pink);p=start[::k];normal=up[::k]
   forward=forward[::k];side=side[::k];L=h[::k,None]
   def circlepatch(d0,d1,r0,r1,color,num):
    u=[]
    for dr,radius in [(d0,r0),(d1,r1)]:
     for j in range(num):
      a0=j*TAU/num
      u.append(p+L*(dr*normal+radius*(cos(a0)*forward+sin(a0)*side)))
    f=[(j,(j+1)%num,num+(j+1)%num,j+num)for j in range(num)]
    f.append(tuple(range(num,2*num)))
    self.patch(np.stack(u,1),f,color)
   circlepatch(-.051,.073,.044,.086,self.get(trname('knot')),6)
   circlepatch(.051,.322,.071,.022,self.get(matname('yulan')+'1'),6)
   for j in range(3):
    a0=j*TAU/3
    axis=(cos(a0)*forward+sin(a0)*side)
    s2=(-sin(a0)*forward+cos(a0)*side)
    v=[p,p+L*(.093*axis+.057*s2+.061*normal),p+L*(.107*axis-.069*s2+.067*normal),p+L*(.169*axis+.156*normal)]
    self.patch(np.stack(v,1),[(0,1,3),(0,3,2)],self.get(trname('olive')))
   if lod==3:
    for j in range(13):
     a0=j*TAU/13
     axis=cos(a0)*forward+sin(a0)*side
     s2=-sin(a0)*forward+cos(a0)*side
     H=R.uniform(.137,.218,(N,1))*L
     v=[p+.061*L*normal,p+H*normal+L*(.088*axis-.018*s2),p+H*normal+L*(.092*axis+.018*s2),p+H*normal+L*(.111*axis+.072*normal)]
     self.patch(np.stack(v,1),[(0,1,2),(1,2,3)],self.get(matname('gold')+'3'))
 def result(self):
  {'plane':self.plane,'ginkgo':self.gingko,'pine':self.pine,'fir':self.spire,'cypress':self.spire,'cedar':self.spire,'willow':self.willow}.get(self.pattern,self.broad)()
  self.terminals()
  # Reserve this outward-facing twig for a separate 3D close-up cluster.
  focus0=None
  if self.kind=='yulan' and self.detail==3 and self.variant==0:
   focus0=np.asarray(self.pink.pop(1323)[0])
  self.knit();self.leaves();self.needles();self.flowers()
  self.hits['branch']=len(self.limbs)
  v=np.concatenate(self.vertices)
  diam=np.sqrt(np.prod(np.ptp(v[:,:2],axis=0)))
  high0=float(v[:,2].max());v[:,2]*=self.h/high0;v[:,:2]*=self.w/float(diam)
  idx=np.concatenate(self.indices);widths=np.concatenate(self.widths);slots=np.concatenate(self.slots_i);smooth=np.concatenate(self.smooth)
  assert np.all(np.isfinite(v)) and idx.max()<len(v) and idx.min()>=0
  assert len(idx)==widths.sum() and len(slots)==len(widths)==len(smooth)
  assert max(slots)<len(self.slots)
  scale=np.array([self.w/float(diam)]*2+[self.h/high0])
  buds=np.array([(*p,a,size,op)for p,a,size,op,k in self.pink])
  if len(buds):buds[:,:3]*=scale[None,:]
  origin=focus0*scale if focus0 is not None else np.zeros(3)
  return dict(v=v,attachment=origin,idx=idx,w=widths,mi=slots,sm=smooth,m=np.array(self.slots),bud=buds,note=np.array(json.dumps(self.hits)))
def geomkey(kind,lod,variant):return kind+'_'+str(lod)+'_'+str(variant)
def signature():return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:9]
def cache(kind,lod,variant):
 k=geomkey(kind,lod,variant)
 path=Path('build/nursery')/signature()
 path.mkdir(exist_ok=True,parents=True)
 f=path/(k+'.npz')
 if not f.exists():
  d=Plant(kind,lod,variant).result()
  temp=f.with_suffix('.'+str(os.getpid())+'.npz')
  np.savez(temp,**d);temp.replace(f)
  print('ASSET',k,len(d['v']),len(d['w']),d['note'],flush=True)
  return d
 return dict(np.load(f,allow_pickle=False))
if __name__=='__main__':
 import time
 args=sys.argv[1:]
 species=args[0].split() if args else list(STOCK)
 start=time.perf_counter()
 for k in species:
  for d in list(map(int,args[1])) if len(args)>1 else [0,1,2]:
   for variant in range(int(args[2]) if len(args)>2 else 1):
    q=cache(k,d,variant)
    print('BBOX',k,d,variant,np.round(np.ptp(q['v'],axis=0),2))
 print('SEC',round(time.perf_counter()-start,3))

