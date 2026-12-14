"""Upright nursery stock of the Xiuqi Road landscape, grafted on a clear stem.
A separate branch algorithm is shared by white and purple cultivar variants.
"""
import arbor as ar, soil, season
from kernel import *
from treeform import Plant,STOCK,geomkey,signature,matname,cache
from craft import place
from botany import strand
class Nursery(Plant):
 def base(self,z,r,drift=.124,crown=1.,white=False):
  # Photographed stock has a clean narrow trunk all the way up to its ties.
  a=self.rng.uniform(-pi,pi)
  self.path([(0,0,-.294),(0,0,-.031),(0,0,.117),(.014,.006,.382),(.003,-.001,1.063),(.0,.0,1.522),(.009,.013,1.958),(.033,.045,2.291)],[.157,.131,.096,.083,.078,.073,.069,.067],None,15)
  for j in range(5):
   t=a+j*2.399
   self.fork((.027*cos(t),.027*sin(t),.093),(.383*cos(t),.383*sin(t),-.156),.039,.016,.031,.064,4,None,7,1)
  return (.033,.045,2.291)
def materialset():
 if '护树 · 墨绿' in mats:return
 for i,c in enumerate('71193b 9d3256 cc5586 e681a7 f2abbe ffdbdc'.split()):
  ar.foliage(matname('紫玉兰')+str(i),c,.292)
 for key,c in {'护树 · 墨绿':'235944','护树 · 绑扎':'3b7660','护树 · 衬垫':'6f8b7a','护树 · 竹竿':'b9a878','护树 · 节':'94865e','护树 · 切面':'deca94'}.items():
  material(key,c,.67,.012,.0,.211,13.74,.0012)
def nurserykey(var,summer,purple,lod):
 kind='magnolia'if summer else'yulan'
 key='graft_'+geomkey(kind,lod,var)+('_purp'if purple and not summer else '')
 if key in ar.family:return ar.family[key]
 path=Path('build/nursery')/signature()
 path.mkdir(exist_ok=True,parents=True)
 f=path/(key+'_'+hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:9]+'.npz')
 if f.exists():
  data=dict(np.load(f,allow_pickle=False))
 else:
  data=Nursery(kind,lod,var).result()
  if not summer and purple:data['m']=np.array([x.replace(matname('yulan'),matname('紫玉兰')) for x in data['m'].tolist()])
  np.savez(f,**data)
 me=ar.realize(data,kind,lod,var,key)
 me.name='苗圃 · '+('绿叶'if summer else '紫玉兰'if purple else'白玉兰')+' · %02d'%(var+1)
 me['种类']='高干玉兰'if summer else'紫玉兰'if purple else'白玉兰'
 return me
def plant(x,y,h,w,a,seed,purple,tag,lod=1,catalog='',n=0):
 materialset();r=Random(seed);v=seed%3
 z=soil.floor(x,y)
 text='紫玉兰'if purple else'白玉兰'
 objs=[]
 for k,summer in enumerate((True,False)):
  kind='magnolia'if summer else'yulan'
  l=(lod if summer else min(1,lod))
  me=nurserykey(v,summer,purple,l)
  key='graft_'+geomkey(kind,l,v)+('_purp'if purple and not summer else '')
  sc=w/5.5
  o=add_inst(me,text+' · %02d'%n+(' 叶期'if summer else' 花期'),tag+('/夏 · 绿叶'if summer else'/春 · 玉兰'),(x,y,z-.019),a,(sc,sc,h/5.7))
  if me.users==1:rec.inst-=1
  o['树种']=text;o['地表高程']=z
  if catalog:o['分区参考']=catalog
  if n:o['树阵编号']=n
  season.switch(o,'spring',not summer)
  ar.trees[kind]+=1
  ar.pits.append((x,y,z-.019,kind,h,w,l,o.name))
  objs.append(o)
 for j in range(2):objs[j]['对应季相']=objs[1-j].name
 return objs[0]
def sling(b,x,y,z,ht=1.337,rd=.069,ang=0.,reach=1.45,legs=4,detail=1):
 materialset()
 # The collar and four braces have individual heights to touch uneven ground.
 # Local cylinders for the padded collar. The wire wraps around each cane.
 b.cyl(x,y,z+ht-.169,rd+.022,.223,'护树 · 墨绿',19,rd+.026)
 for t in (-.165,-.141,-.02,.027,.048):
  b.cyl(x,y,z+ht+t,rd+.031,.014,'护树 · 绑扎',24)
 for j in range(legs):
  yaw=ang+tau*j/legs
  ux,uy=cos(yaw),sin(yaw)
  px,py=x+reach*ux,y+reach*uy
  hi=(x+(rd+.012)*ux,y+(rd+.012)*uy,z+ht-.066+(.044 if j%2 else 0))
  base=(px,py,soil.floor(px,py)-.093)
  b.tube(base,hi,.031,'护树 · 竹竿',9,.025)
  if detail:
   for t in (.131,.332,.566,.803):
    b.tube(mid(base,hi,t-.004),mid(base,hi,t+.004),.034-.006*t,'护树 · 节',10)
   b.tube(mid(base,hi,.984),hi,.035,'护树 · 绑扎',11,.034)
  b.tube(base,(px,py,base[2]+.269),.032,'护树 · 节',7,.029)
  b.cyl(px,py,base[2]+.264,.028,.002,'护树 · 切面',9)
  b.tube(mid(hi,base,.046),hi,.034,'护树 · 衬垫',10)
  if detail:
   for t in (.037,.026,.013):
    b.tube(mid(hi,base,t),mid(hi,base,t-.005),.038,'护树 · 绑扎',10)
   b.tube((x+ux*rd,y+uy*rd,z+ht-.093),mid(hi,base,.028),.009,'护树 · 墨绿',6)
 count['支撑竹竿']+=legs

