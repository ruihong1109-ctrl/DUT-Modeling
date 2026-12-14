"""Open vase habit on young deciduous trees. Generated independently from
the larger roadside tree stock. Suitable for planting pits beside a building."""
from treeform import *
class Vase(Plant):
 def broad(self):
  r=self.rng;u=r.uniform
  p=self.base(1.35,.111,.036,.858,False)
  c=u(-pi,pi)
  for j in range(6):
   a=c+j*2.4+u(-.34,.273)
   q=pt(p,a,u(.573,1.566),u(3.063,4.712))
   fork=self.fork(p,q,.063,.028,-.122,.047,6,None,11)
   for k in range(4):
    theta=a+(k-1.54)*1.06+u(-.216,.179)
    base=point(fork,[.625,.798,1.,.912][k])
    tip=pt(base,theta,u(.971,1.654),u(1.25,2.118))
    arm=self.fork(base,tip,.033,.012,-.261,.064,5,None,7)
    for n in range(4):
     angle=theta+2.399*n
     start=point(arm,.463+.178*n)
     end=pt(start,angle,u(.545,1.264),u(.427,.864))
     small=self.fork(start,end,.011,.004,-.054,.087,4,None,6)
     self.shoot(small,u(.528,1.22),angle,u(.917,1.346),.089)
 def leaves(self):
  self.blades=[(*v[:6],v[6]*.643,v[7]*.618,v[8]+.536)for v in self.blades]
  super().leaves()
def grow(x,y,z,h,w,seed,group,yaw,level=2):
 import arbor
 from kernel import add_inst
 index=(seed//11)%2
 key='杯形幼树_'+str(level)+'_'+str(index)
 if key in arbor.family:me=arbor.family[key]
 else:
  me=arbor.realize(Vase('broad',level,index).result(),'broad',level,index,key)
  me.name='阔叶幼树 · 杯形树冠 '+str(index+1)
  me['种类']='阔叶幼树'
  arbor.rec.inst-=1
 ob=add_inst(me,'阔叶幼树 · %04d'%(arbor.trees['broad']+1),group,(x,y,z),yaw,(w/7.,w/7.,h/9.))
 arbor.trees['broad']+=1
 arbor.pits.append((x,y,z,'broad',h,w,level,ob.name))
 return ob

