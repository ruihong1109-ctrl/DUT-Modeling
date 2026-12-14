"""Set the existing window wall under the roof, with a brick apron sloping to the path.
Coordinates are local to the north entrance. The original 1,476-step stream stays unchanged.
"""
import os,hashlib,math,datetime,json
from pathlib import Path
import numpy as np,bpy
from capture_stream import field,Archive,matrix
from facade_utils import Mesh,material
import northgrade
D=bpy.data
u='https://news.dlut.edu.cn/info/1026/128464.htm'
PANEL=-5.572
GAP=1.217
YC=3.947
SLAB=.169
SHIFT=1.211
WALL=1.1595+SHIFT
def apron(x,y):
 # Match the finished platform to the descending path and to the lower curb.
 edge=np.clip(((-np.asarray(x))-4.93)/.7,0,1)
 k=np.clip((np.asarray(y)-2.985)/(6.438-2.985),0.,1.)
 end=northgrade.grade(np.asarray(x),6.438)+.134
 correct=.1415+(end-.1415)*k
 orig=northgrade.grade(x,y)+.134
 return edge*correct+(1-edge)*orig
def resurface(x,y):
 return apron(x,y)-northgrade.grade(x,y)-.134
def verge(y):
 return np.interp(y,[6.439,7.381,9.440,11.499,13.558],[-12.823,-12.823,-12.647,-11.162,-9.583])
def original(s,now):
 objs=[]
 def seal(ob,a,desc):
  me=ob.data
  assert me.users==1 and len(a)==len(me.vertices) and np.isfinite(a).all()
  me.vertices.foreach_set('co',np.ascontiguousarray(a,'f').ravel());me.update()
  ob['总装修订']=desc;ob['补校对照']='36:42:00';ob['出处']=u
  objs.append(ob)
 ob=s.objects['北门 · 侧柱和门房']
 m=field(ob.data.vertices,'co','f',3).astype('d')
 assert len(m)==800
 assert np.allclose(m[360:368].mean(0),[-11.116,-.771,1.6375],atol=.00001)
 # Bring the wall and its sashes forward. Embed jambs into the wall behind the tiles.
 for idx in (360,368):
  f=m[idx:idx+8]
  f[f[:,1]>0,1]+=SHIFT
 for idx in (528,640):m[idx:idx+56,1]+=SHIFT
 for idx in (424,456):m[idx:idx+16,1]-=2.465+.2885-WALL+.008
 for idx in (408,440):m[idx:idx+16,1]+=.048
 # Supporting substructure on both sides of the threshold.
 assert abs(m[352:360,2].max()-.142)<.0001
 seal(ob,m,'对齐门房窗外皮与檐口，窗面留在柱外，避免方柱遮挡玻璃。')
 ob=s.objects['北门 · 通道与蓝色横杆']
 m=field(ob.data.vertices,'co','f',3).astype('d')
 assert len(m)==1268
 for j in range(6):
  r=m[624+24*j:648+24*j]
  x=-5.213-j*1.179
  assert abs(r[:,1].mean()-2.114)<.0001 and abs(r[:,0].mean()-x)<.0001
  r[:,2]-=northgrade.grade(r[:,0],r[:,1])
  r[:,2]+=SLAB-.142
  r[:,1]+=YC-2.114;r[:,0]+=PANEL-j*GAP-x
  assert r[:,1].min()>3.15 and r[:,2].min()<=SLAB
 seal(ob,m,'按现场图把金属面板排在檐口前方，底座下沿同坡面基础相接。')
 ob=s.objects['北门 · 步砖 · 东']
 m=field(ob.data.vertices,'co','f',3).astype('d')
 x,y,z=m.T;sel=(x<-4.93)&(x>=-12.94)&(y>2.956)&(y<=6.4393)
 z[sel]+=resurface(x[sel],y[sel])
 assert sel.sum()>2500
 seal(ob,m,'红砖顶面沿坡道从门槛逐渐下降，与东侧原路人行铺地相接。')
 ob=s.objects['北门 · 临坡挡墙和栏杆']
 m=field(ob.data.vertices,'co','f',3).astype('d')
 x,y,z=m.T;sel=(x<-9.0)&(y<13.57)
 assert sel.sum()>250
 x[sel]+=verge(y[sel])+9.583
 seal(ob,m,'人行平台由宽变窄，临坡挡墙向路缘收拢。')
 bpy.context.view_layer.update()
 capdir=now/'realigned';capdir.mkdir(exist_ok=True)
 cap=Archive(capdir)
 obs=[]
 for i,o in enumerate(objs):
  cap.obj(o,'10 · 北部教学区/北门与研教楼前街/'+o.users_collection[0].name,i+1,matrix(o))
  x=field(o.data.vertices,'co','f',3)
  obs.append(dict(name=o.name,mesh=o.data.name,vertices=len(x),action=o['总装修订'],ref=u,sha=hashlib.sha256(x.tobytes()).hexdigest(),when=datetime.datetime.now().isoformat()))
 for f in (cap.refs,cap.index,cap.bin):f.close()
 (capdir/'script.py').write_bytes(Path(__file__).read_bytes())
 (capdir/'changes.json').write_text(json.dumps(obs,ensure_ascii=False,indent=2))
 print('ALIGNMENTS',len(obs),'CONFORMED VERTICES',int(sel.sum()),flush=True)
 return obs
def verify(s,now):
 src=now/'realigned'
 assert (src/'script.py').read_bytes()==Path(__file__).read_bytes()
 entries=json.loads((src/'changes.json').read_text())
 assert len(entries)==4
 for m in entries:
  ob=s.objects[m['name']];coords=field(ob.data.vertices,'co','f',3)
  assert len(coords)==m['vertices'] and ob['总装修订']==m['action']
  assert hashlib.sha256(coords.tobytes()).hexdigest()==m['sha']
 x=field(s.objects['北门 · 通道与蓝色横杆'].data.vertices,'co','f',3)
 xs=[]
 for j in range(6):
  q=x[624+j*24:648+j*24]
  x0,y0,z0=q.min(0);x1,y1,z1=q.max(0)
  assert y0>3.2 and abs(.5*(x0+x1)-(PANEL-j*GAP))<.0001
  assert abs(z0-SLAB+.002)<.0001
  xs.append(float(.5*(x0+x1)))
 assert min(abs(v-w) for v,w in zip(xs,xs[1:]))>1.2
 y=field(s.objects['北门 · 侧柱和门房'].data.vertices,'co','f',3)
 for i in [424,456]:
  assert y[i:i+8,1].max()<WALL
 assert abs(y[360:368,1].max()-WALL)<.00005
 print('CHECKED NORTH PORTICO',len(entries),max(xs),min(xs),flush=True)
def detailing(show):
 # Terra-cotta soldier courses and threshold risers meet the wall corners.
 b=Mesh()
 b.block(-11.116,1.72,3.028,4.199,2.819,.091,'旧砂浆')
 for side in (-1,1):
  x=-11.116+side*2.0585
  b.block(x+side*.011,-.155,.144,.025,5.011,.294,'石根')
  for j in range(38):
   z=.437+.069*j
   for i in range(26):
    y=-2.716+i*.196-.098*(j%2)
    a=max(-2.714,y);f=min(WALL+.013,y+.196)
    if f-a<.011:continue
    if side>0 and -1.776<f<-.438 and z<2.514:continue
    b.block(x+side*.003,(f+a)*.5,z,.014,f-a-.004,.065,'浅陶砖 '+str(1+(j*37+i*11+j*i*2)%5))
 # Overdoor member, jamb and narrow soffit drip beneath the inner edge of the fascia.
 b.block(-7.163,2.587,2.803,3.915,.324,.307,'旧砂浆')
 b.block(-7.146,2.603,2.801,3.833,.354,.037,'石根')
 b.block(-9.115,2.954,3.007,9.213,.067,.072,'灰白')
 b.block(-9.114,2.969,2.991,9.143,.041,.018,'铝壳')
 for sg in [-1,1]:
  b.block(-8.923,-1.14+sg*.627,.151,.123,.077,2.422,'乳白')
 b.block(-8.923,-1.14,2.524,.131,1.327,.088,'乳白')
 # Projecting little blue address tile on the right return. Its number cannot be read.
 b.block(-13.046,WALL+.044,1.893,.182,.055,.112,'瓷蓝')
 for dx in (-.064,.064):
  b.tube((-13.046+dx,WALL+.071,1.949),(-13.046+dx,WALL+.078,1.949),.005,'细拉丝',8)
 show(b,'侧墙砖缝与门框','收窄屋檐下方阴影线，向门洞两侧转折的小面砖逐排错开。',bevel=.001)
 b=Mesh()
 # Extend the pavement in front of the gate until the ramp meets the original wall.
 # A cut-brick staggered edge follows each section of the returning steel rail.
 for i in range(6):material('门区 / 红步砖'+str(i),['b26446','ad593f','ba694b','aa5b44','a95840','b76448'][i],.684,.026,0.,.312,31.,.0018)
 rng=np.random.default_rng(4481)
 def piece(x0,x1,y0,y1,top,bottom,material):
  p,q=max(verge(y0)-.087,x0),max(verge(y1)-.087,x0)
  if min(p,q)>x1-.004:return
  p=min(x1-.003,p);q=min(x1-.003,q)
  s0=len(b.v)
  for depth in (bottom,top):
   for xx,yy in [(p,y0),(x1,y0),(x1,y1),(q,y1)]:
    f=float(northgrade.grade(xx,yy))+depth
    b.v.append((xx,yy,f))
  for poly in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:
   b.face([s0+k for k in poly],material)
 y0=6.439
 for row in range(65):
  lo=y0+(13.558-y0)*row/65
  hi=y0+(13.558-y0)*(row+1)/65
  piece(-12.93,-9.528,lo,hi,.116,-.251,'旧砂浆')
  for j in range(17):
   x1=-9.533-(j+.5*(row%2))*.219
   if not j and row%2:piece(x1+.006,-9.532,lo+.003,hi-.003,.134,.078,'红步砖2')
   piece(x1-.213,x1,lo+.003,hi-.003,rng.uniform(.1336,.1343),.078,'红步砖'+str(rng.integers(6)))
 for j in range(12):
  y=2.997+.286*(j+.5);z=apron(-12.911,y)-.018
  b.block(-12.896,y,-1.834,.103,.287,z+1.836,'石根')
  b.block(-12.896,y,z-.016,.112,.284,.051,'乳白')
 # The transition to the older low retaining wall.
 b.block(-12.823,6.903,-2.411,.234,.996,2.196,'石根')
 b.beam((-12.823,6.409,-.162),(-12.823,7.394,-.214),.214,'石根',.116)
 for j in range(6):
  x=PANEL-j*GAP
  b.block(x,YC,SLAB-.316,.302,1.52,.316,'石根')
  for sg in [-1.,1.]:
   b.block(x,YC+sg*.715,SLAB-.043,.296,.089,.049,'乳白')
   for dx in [-.089,.089]:
    b.cyl(x+dx,YC+sg*.726,SLAB+.007,.011,.006,'镀锌',7)
 show(b,'坡道侧壁与石基','檐外平台按地形高差做挡墙，六座石基下端埋入红砖以下。',bevel=.004)

