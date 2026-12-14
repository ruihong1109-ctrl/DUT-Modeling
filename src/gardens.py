"""Plant the architectural site schedules. Keep stump transforms in metres and
one shared nursery per species, age, season and level of detail."""
from hardscape import planted
from kernel import *
import soil,arbor,hashlib
from collections import Counter,defaultdict
from shapely.geometry import Point
applied=set()
def hcsite(x,y,z,k,h,w):
 from haichuan import hc,hcfoot,entry,grove1,grove2,greenbeds,longbed,hcoct,hcorner
 from hcgarden import glevel
 u,v=hc.inv(x,y);p=Point(u,v)
 # Trees registered in beds use the top of the soil, not the kerbstone.
 zone='内庭'
 if hcfoot.distance(p)<.24 or hcorner.distance(p)<.32:zone='超界'
 elif longbed.contains(p):z=hc.z+float(glevel(u,v))+.078
 elif k in ('ginkgo','plane') and v>=-9.0 and v<28.0 and -90<u<0:
  top=max(-.137,float(glevel(u,v))+.134 if entry.contains(p)or -82.5<u<-81.9 else -.137)
  z=hc.z+top-.002
 elif 10<u<18 and 14<v<37:z=hc.z-1.685
 elif v>69.99 and v<70.03:z=10.354
 elif u<-145 and -20.5<v<-17.5:z=hc.z+.819
 elif min(grove1.distance(p),grove2.distance(p))<.003 and -94.817<u<-11.484 and -34.243<v<2.597:
  z=hc.z-.138
 elif entry.contains(p):zone='铺装'
 elif -7<v<26 and -85<u<-22.84:z=hc.z-.137
 elif abs(u)<20.8 and -23<v<17 and hcoct.distance(p)<3.86:z=hc.z-.457
 else:
  z=soil.floor(x,y);zone='边坡'
 return u,v,z,zone
def school(only=None):
 by=defaultdict(list)
 for i,row in enumerate(planted):
  if i in applied:continue
  if only and row[7]!=only:continue
  by[row[7]].append((i,row))
 for zone,rows in by.items():
  summarize=Counter();use=[]
  target=np.mean([f[:3]for _,f in rows],axis=0)
  target[-1]+=3
  rec.chapter(zone.split('/')[-1]+'的庭荫','THE CAMPUS GARDEN',target,126,32,-136,46,max(1,ceil(len(rows)/18)),.21)
  def batch():
   if len(use):rec.take('依树池和土面落位，校对 '+str(len(use))+' 株乔木的高度、冠幅与枝叶朝向',5)
   use.clear()
  for i,f in rows:
   x,y,z,k,h,w,key,group,yaw=f
   seed=int(hashlib.blake2s((k+' %.3f %.3f'%(x,y)).encode(),digest_size=4).hexdigest(),16)
   r=Random(seed);a=yaw+r.uniform(-pi,pi)
   u,v=x,y;z0=z;detail=1
   if '海川' in zone:
    u,v,z,g=hcsite(x,y,z,k,h,w)
    print('HCROW',k,round(u,3),round(v,3),round(z-10.517,3),round(w,2),g,round(z-z0,3))
    if g in ['超界','铺装']:continue
    if -86<u<-20 and -12<v<27:detail=2
   elif '文化' in zone:
    detail=2 if k in ('crepe','maple','lilac')else 1
   dist=min([hypot(x-x1,y-y1)for x1,y1,z1,m,h1,w1,d,n in arbor.pits],default=50.)
   if dist<.94:
    print('TREE_COLLISION',zone,k,u,v,dist,flush=True)
    continue
   if k=='broad' and '海川' in zone:
    import saplings
    ob=saplings.grow(x,y,z,h,w,seed,group+'/乔木与庭荫',a,detail)
   else:ob=arbor.grow(x,y,z,k,h,w,seed,group+'/乔木与庭荫',a,detail,key)
   ob['种植面 m']=float(z);ob['树高 m']=float(h);ob['冠幅 m']=float(w)
   applied.add(i);use.append(ob);summarize[k]+=1
   if len(use)>=18:batch()
  batch()
  print('GARDEN',zone,len(rows),sum(summarize.values()),dict(summarize),flush=True)
 arbor.stats_trees()
