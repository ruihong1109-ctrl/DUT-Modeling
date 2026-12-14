"""Flowering trees of the south wall. Photographs show pink double blossoms
among green crowns. Use a double-flowered crabapple habit as a visual proxy.
The same branch skeleton is carried over to the summer version."""
from arbor import *
from treeform import Plant,normalize,matname
import season
class Malus(Plant):
 def __init__(self,detail,variant,spring):
  super().__init__('cherry',max(1,detail),variant)
  self.spring=spring
 def terminals(self):
  super().terminals()
  self.pink=[]
  if not self.spring:return
  R=self.nr
  self.blades=[(*u[:6],u[6]*.869,u[7]*.862,u[8]-.763)for u in self.blades if R.uniform()<.461]
  base=[];tip=[]
  for line,rs,col,k in self.limbs:
   if col!='twig':continue
   t=R.random()
   if t<.03:continue
   for j in range(3 if self.detail==1 else 4):
    f=R.uniform(.401,.996)if j else 1.
    ii=(len(line)-1)*f;u=min(int(ii),len(line)-2)
    p=mid(line[u],line[u+1],ii-u)
    a=j*2.399+R.uniform(0,1.466)
    L=R.uniform(.017,.093)
    q=(p[0]+L*cos(a),p[1]+L*sin(a),p[2]+R.uniform(.006,.079))
    base.append(p);tip.append(q)
  self.foot=np.asarray(base)
  self.petal=np.asarray(tip)
 def flowers(self):
  if not self.spring:return
  R=self.nr;N=len(self.foot);n=10 if self.detail>1 else 9
  self.hits['flower']=N
  if not N:return
  up=normalize(self.petal-self.foot)
  across=normalize(np.cross(up,[0,0,1]))
  normal=normalize(np.cross(across,up))
  def twig(pts,axes,aa,bb,d1,d2,rad1,rad2,c,n=3):
   rows=[]
   for p,rad in [(d1,rad1),(d2,rad2)]:
    for j in range(n):rows.append(p+rad*(cos(j*tau/n)*aa+sin(j*tau/n)*bb))
   self.patch(np.stack(rows,1),[(i,(i+1)%n,(i+1)%n+n,i+n)for i in range(n)],self.get(c))
  twig(self.foot,up,normal,across,self.foot,self.petal,.0029,.0018,trname('twig'))
  O=self.petal;size=R.uniform(.031,.068,(N,1))*(.873 if self.detail>1 else 1.114)
  twig(O,up,normal,across,O,O+size*.482*up,size*.112,size*.043,matname('gold')+'4',4)
  # A double whorl. Outer edges spread and cup, a shallow notch divides each blade.
  pinkindex=[self.get(matname('pink')+str(j))for j in range(6)]
  t=np.repeat(R.random(N)*tau,n)+np.tile(np.arange(n)*tau/5.21,N)+R.uniform(-.171,.171,N*n)
  base=np.repeat(O,n,axis=0);rise=np.repeat(up,n,axis=0)
  radial=np.repeat(normal,n,axis=0)*np.cos(t)[:,None]+np.repeat(across,n,axis=0)*np.sin(t)[:,None]
  tangent=np.cross(rise,radial)
  level=np.tile(np.arange(n)//5,N)[:,None]
  sz=np.repeat(size,n,axis=0)*R.uniform(.81,1.139,(N*n,1))
  e=sz*(radial*(1.-level*.243)+rise*(.327+level*.419))
  side=sz*.608*tangent
  fold=sz*rise
  shapes=[base,base+.464*e-.762*side+.031*fold,base+.972*e-.599*side+.133*fold,base+.889*e+.021*fold,base+e+.513*side+.151*fold,base+.498*e+.727*side+.021*fold]
  fc=[(0,1,2,3),(0,3,4,5)]
  if self.detail>1:
   shapes.append(base+.529*e-.076*fold)
   fc=[(0,1,6),(1,2,3,6),(6,3,4,5),(0,6,5)]
  val=np.repeat(R.uniform(2.656,4.861,N),n)+R.uniform(-1.021,1.11,N*n)
  color=np.take(pinkindex,np.clip(np.rint(val),0,5).astype(int))
  self.patch(np.stack(shapes,1),fc,color,True)
forms={}
def crabapple(q,x,y,z,h,w,rseed,yaw,group,level=1,v=0):
 level=max(1,level)
 xyz=q.xyz(x,y,z);turn=q.a+yaw;r=Random(rseed)
 variance=r.uniform(.97,1.055);size=(w/5.4*variance,w/5.4/variance,h/5.6)
 versions=[]
 for spring in [True,False]:
  key='crabapple_%d_%d_%d'%(level,v,int(spring))
  nm='海棠 · '+('重瓣盛花'if spring else '枝叶')+' '+str(v+1)
  if key not in forms:
   data=Malus(level,v,spring).result()
   me=realize(data,'cherry',level,v,key)
   me.name=nm;me['生长期']='花期' if spring else '绿叶'
   me['说明']='依南门春景照片配植的粉花小乔木，采用重瓣海棠树形作近似。'
   forms[key]=me
   rec.inst-=1
  ob=add_inst(forms[key],nm,group+'/'+('重瓣花' if spring else '绿叶期'),xyz,turn,size)
  season.switch(ob,'spring',spring)
  versions.append(ob)
 versions[0]['对应季相']=versions[1].name;versions[1]['对应季相']=versions[0].name
 pits.append((*xyz,'cherry',h,w,level,versions[0].name));trees['cherry']+=1
 return versions

