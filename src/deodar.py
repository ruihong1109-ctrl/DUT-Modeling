"""Broad, layered Himalayan cedar habit at Lingshui. Whorls give way to
alternate branches; the leader bends at the crest. Reusable down to the sprays."""
from treeform import *
class Deodar(Plant):
 def spire(self):
  r=self.rng;u=r.uniform
  p=self.base(1.396,.207,.096,.951,False)
  leader=self.fork(p,pt(p,.734,.194,9.692),.19,.022,0.,.009,17,None,10)
  tip=leader[-1];yaw=u(0,tau)
  end=pt(tip,yaw,.773,.328)
  t=self.fork(tip,end,.0431,.012,.216,.039,6,'twig',5)
  self.shoot(t,.282,yaw,1.,.051)
  for j in range(6):self.shoot(leader[-6:],u(.346,.631),yaw+j*1.382,.681,.031)
  for k in range(16):
   f=(k+.261)/16.24
   ang=yaw+k*2.397
   for j in range(4 if k<13 else 3):
    a=ang+j*1.571+u(-.231,.336)
    start=point(leader,min(.997,f+u(-.016,.025)))
    reach=(1-.53*f-.295*f**3)*u(3.675,5.466)
    descent=u(-.273,.095) if f<.47 else u(.025,.334)
    end=pt(start,a,reach,reach*descent)
    arm=self.fork(start,end,.022+.073*(1-f)**1.11,.006,-.115*reach,.054,6,None,7)
    self.shoot(arm,u(.344,.589),a,.957,.017)
    n=7 if f<.78 else 5
    for i in range(n):
     z=i/(n-1.)
     theta=a+(-1)**i*u(.692,1.313);base=point(arm,.319+.581*z)
     lng=min(1.743,reach*(1.-z*.743)*u(.347,.536))
     dst=pt(base,theta,lng,lng*u(-.243,.119))
     sh=self.fork(base,dst,.0193,.0047,.024*lng,.068,4,None,5)
     self.shoot(sh,u(.319,.514),theta,.858,.038)
 def terminals(self):
  # Arrange short sprays on the upper side, with pendulous terminal shoots.
  rng=self.tw;u=rng.uniform
  for branch,radius,a,weight,boost in self.shoots:
   for j in range(8):
    s=point(branch,.05+.131*j);angle=a+(-1)**j*u(.573,1.646)
    L=radius*u(.573,1.173)
    p=pt(s,angle,L*.57,L*u(.018,.426));t=pt(s,angle,L,L*u(-.434,.015))
    self.path([s,p,t],[.008,.005,.002],'twig',3,1)
    for k in range(8):
     v=point([s,p,t],(k+.5)/8);theta=angle+(-1)**k*u(.053,1.252)
     l=u(.133,.386);w=l*u(.215,.624)
     val=1.511+k*.273+u(-1.367,.99)+s[2]*.04
     self.blades.append((*v,theta,u(-.352,1.074),u(-.57,.439),l,w,val))
 def leaves(self):
  super().leaves()
def grow(x,y,z,h,w,seed,group,angle=0.,level=1,variant=0):
 import arbor
 from kernel import add_inst
 key='垂梢雪松_'+str(level)+'_'+str(variant)
 if key in arbor.family:me=arbor.family[key]
 else:
  me=arbor.realize(Deodar('cedar',level,variant).result(),'cedar',level,variant,key)
  me.name='雪松 · 水平轮生 '+str(variant+1);me['种类']='垂梢雪松'
  arbor.rec.inst-=1
 ob=add_inst(me,'雪松 · 横枝 %04d'%(arbor.trees['cedar']+1),group,(x,y,z),angle,(w/6.6,w/6.6,h/12.3))
 arbor.trees['cedar']+=1;arbor.pits.append((x,y,z,'cedar',h,w,level,ob.name))
 return ob

