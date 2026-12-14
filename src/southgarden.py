"""Mixed crowns, the planted verge and the low steel fence at the south entrance."""
from font_paths import font_path
from stonegate import gate,gp
from arbor import *
import soil,malus,hedgerow,deodar
from meadow import groundcover
def ground(x,y):return soil.floor(*gate.xy(x,y))-gate.z
def line_fence():
 b=Mesh();L=43.51;n=21;v=8.475
 for j in range(n+1):
  x=(j-n*.5)*L/n
  z=ground(x,v)
  b.block(x,v,z-.14,.182,.179,1.893,'southMesh')
  b.block(x,v,z+1.713,.241,.227,.091,'midgrey')
  b.sphere(x,v,z+1.817,.069,.069,.073,'southMesh',8,5)
  b.block(x,v,z-.046,.327,.382,.339,'stonecold')
  if j==n:continue
  dz=ground(x+L/n,v);b.beam((x,v,z+.075),(x+L/n,v,dz+.075),.272,'stonecold',.29)
  for h in [.325,1.541]:
   b.beam((x,v,z+h),(x+L/n,v,dz+h),.051,'southMesh',.063)
  for t in range(1,14):
   u=x+L/n*t/14;w=z+(dz-z)*t/14
   b.block(u,v,w+.276,.027,.029,1.382,'southMesh')
   b.cyl(u,v,w+1.655,.032,.083,'southMesh',6,.003)
 gate.put(b,'水杉林 · 矮墙栏杆',gp+'/围栏')
 rec.take('沿树列安放小石墩和深灰竖向栏杆',4)
def southgarden():
 r=Random(9523);q=gate
 rec.chapter('水杉与春日繁花','METASEQUOIA   /   SOUTH',q.xyz(0,6.007,4.541),58.447,23,-69,-37,10,.283)
 line_fence()
 spots=[]
 def sprout(k,u,v,ht,wi,level=1,var=None):
  if any(dist((u,v),p)<1.843 for p in spots):
   a,b=u,v
   for j in range(1,125):
    uu,vv=a+sqrt(j)*.342*cos(j*2.4),b+sqrt(j)*.342*sin(j*2.4)
    if all(dist((uu,vv),p)>=1.844 for p in spots):
     u,v=uu,vv;break
  spots.append((u,v))
  x,y=q.xy(u,v);z=soil.floor(x,y)
  if k=='cedar':return deodar.grow(x,y,z,ht,wi,r.randrange(109726),gp+'/南门树阵',r.uniform(-pi,pi),level,var)
  return grow(x,y,z,k,ht,wi,r.randrange(109726),gp+'/南门树阵',r.uniform(-pi,pi),level,var)
 for ix in range(3):
  for j in range(5):
   u=-18.04-ix*3.267-j*1.984+r.uniform(-.389,.385)
   v=5.2+ix*7.09+j*6.1+r.uniform(-.462,.442)
   if ix and j<1:continue
   h=15.58 if not ix and not j else 16.307 if not ix and j==1 else r.uniform(14.287,18.971)
   sprout('fir',u,v,h,h*.337,1 if j<2 else 0,ix%3)
 rec.take('按现场照片在入口西侧成排种下高出树冠的水杉',6)
 for j,u in enumerate([-18.263,-14.352,-9.046,-4.553,1.337,6.262,11.114,15.566,19.384]):
  h=[11.657,12.231,9.744,10.009,7.497,8.168,8.627,8.345,7.351][j]
  sprout('cedar',u,10.991+r.uniform(-.612,1.126),h,h*r.uniform(.787,.988),1,j%3)
 for j in range(9):
  x=(j-4)*5.55
  sprout('broad',x+r.uniform(-.75,.61),15.459+r.random()*1.539,r.uniform(6.136,8.937),r.uniform(6.70,9.131),1 if j in [1,5,7] else 0)
 for j in range(11):
  x=(j-5)*4.09
  if abs(x)<5:continue
  sprout('plane',x+r.uniform(-.714,.57),26.219+r.random()*1.955,r.uniform(6.956,11.539),r.uniform(5.268,8.417),0)
 sprout('ginkgo',20.218,4.512,8.845,5.421,1)
 rec.take('错开雪松长枝与后排阔叶林，留出旗杆和楼顶的空隙',6)
 for j,(x,y,h,w,mode)in enumerate([(-17.251,2.615,5.385,4.543,1),(-14.646,2.493,6.142,5.206,1),(-11.492,3.703,6.565,6.757,0),(-8.877,4.115,6.479,5.658,1),(-6.413,3.845,6.038,5.543,0),(-3.127,4.484,5.839,5.606,0),(-.292,4.123,6.335,6.597,1),(2.89,4.511,5.884,5.821,1),(5.638,4.081,6.415,6.342,0),(8.913,4.226,6.311,6.391,0),(11.295,3.684,5.807,5.084,1),(13.849,2.352,5.832,5.013,1),(16.844,2.365,5.48,4.621,1)]):
  if mode:
   spots.append((x,y))
   malus.crabapple(q,x,y,ground(x,y),h,w,81+7*j,r.uniform(-pi,pi),gp+'/海棠',1 if j!=6 else 2,j%3)
  else:
   sprout(r.choice(['magnolia','maple','broad']),x,y,h,w,2 if j==8 else 1,j%2)
  if j in [3,8,12]:rec.take(['依西侧照片拟合第一排粉花树和绿叶小乔木','伸展开重瓣花冠，按同一株形构建花期与绿叶期','让两端花枝向路侧伸展，校名保持完整可见'][[3,8,12].index(j)],4)
 for j in range(10):
  sprout('maple',r.uniform(-.4,.4)+(j-4.5)*4.15,6.817+r.uniform(-.603,.581),r.uniform(4.425,6.057),r.uniform(4.769,5.642),1)
 for x in [-15.361,15.361]:
  hedgerow.run(q,gp+'/林缘矮篱',x,6.228,ground,10.44,.565,.698,'常青',0,seed=int(x*100))
 rec.take('树下增加遮挡和低矮常青篱，复核两排树的地面标高',5)
 exclude(q,box(-23.616,-7.359,23.615,23.782))
 stats_trees()

def courtroad():
 from groundscatter import blanket
 import lanes
 q=gate;g=gp+'/环路'
 rec.chapter('南门路缘和林下','ARRIVAL COURT',q.xyz(0,-4.819,.646),54.28,29,-128,56,9,.221)
 b=Mesh()
 for key in ['33077852','33126627','33174897']:
  path,width,_=roads[key]
  if key=='33077852':
   t=path.project(Point(q.xy(0,-11.17)))
   lanes.crossing(b,(*q.xy(15.146,-11.23),q.a-.00356),8.16,3.818,10)
   lanes.stripe(b,path,t-16.96,t+12.624,.0,.113,'黄',3.151,3.417,top=.00348,step=.225)
   lanes.stripe(b,path,t-14.828,t+12.127,3.806,.087,top=.00314,step=.241)
   lanes.stripe(b,path,t-19.622,t+20.025,-3.851,.11,top=.00368,step=.238)
   lanes.edge(b,path,t-19.837,t+20.232,-4.192,.158,.102)
   for u in [-13.945,10.318]:
    lanes.drain(b,lanes.section(path,t+u),3.635)
   lanes.lid(b,*q.xy(-17.8,-12.918),.157)
  else:
   if key=='33126627':a,c=path.length-77.4,path.length-7.512
   else:a,c=7.135,78.667
   lanes.marked(b,path,[(a,c)],width,k=key)
   lanes.stripe(b,path,a,c,0,.131,'黄',2.774,2.618)
   if key=='33126627':lanes.crossing(b,lanes.section(path,c-2.03),width,3.32,12)
   for t in np.arange(a+3.036,c-3.852,25.12):
    x,y,angle=lanes.section(path,t)
    u,v=move2(x,y,angle,0,width/2+1.13)
    z=soil.floor(u,v)
    lanes.pole(b,u,v,z,angle,7.34,detail=1)
 b.emit('南门 · 弯道边缘、排水和斑马线',g,origin=q.xyz(0,0))
 rec.take('把车行线、路灯和坡道的排水口贴合地形',6)
 # Small directional placard on the western verge.
 b=Mesh()
 x,y=-18.846,-1.427;z=ground(x,y)
 b.cyl(x,y,z-.187,.05,3.63,'silver',12)
 b.block(x,y-.085,z+2.421,.978,.067,.943,'enamel')
 b.block(x,y-.122,z+2.452,.913,.036,.878,'路漆 · 幕蓝')
 sign(b,'P',x,y-.146,z+2.938,.434,.6,'highsteel',.012,ttc=font_path('Supplemental/Arial Bold.ttf'))
 b.block(x,y-.099,z+1.643,.952,.067,.703,'highsteel')
 b.tube((x,y-.14,z+1.99),(x,y-.157,z+1.99),.294,'redmetal',36)
 b.tube((x,y-.155,z+1.99),(x,y-.161,z+1.99),.237,'highsteel',36)
 b.block(x,y-.163,z+1.946,.37,.011,.082,'frame')
 b.block(x+.112,y-.165,z+2.018,.118,.012,.061,'frame')
 for d in [-1,1]:b.tube((x+d*.108,y-.158,z+1.944),(x+d*.108,y-.174,z+1.944),.041,'frame',12)
 b.beam((x-.19,y-.178,z+2.191),(x+.19,y-.178,z+1.794),.038,'redmetal')
 q.put(b,'西侧树下 · 停车指示牌',g,bevel=.0023)
 rec.take('按春景照片补回树荫下的小路牌',4)
 for side in (-1,1):
  field=box(12.665,1.581,18.963,6.102).union(box(18.786,-3.06,20.384,3.007))
  if side<0:field=affinity.scale(field,xfact=-1,origin=(0,0))
  blanket(q.pg(field),gp+'/草坪',2695+side,.823,.873,0,.841)
  ring=groundcover(gp+'/麦冬',3)
  for j in range(8):
   u=side*(12.943+j*.787);v=5.844+j*.007
   ring.put(q.xyz(u,v,ground(u,v)-.013),q.a+pi*.5,(.754,.808,.756),j%3)
 rec.take('将草坪和麦冬沿围栏根部铺开，绕开石材边缘',5)

def edges():
 # Select the southern foreground strip of the existing triangulation, so
 # paint, tyre shadows and stone curbs all respect precisely the same profile.
 from finishes import aggregate
 from paving import tessellate,patchheight
 road=bpy.data.objects['机动车路网']
 shade=aggregate('深灰沥青 · 南门','696967','393c3d',.782)
 m=road.data;slot=len(m.materials);m.materials.append(shade)
 centres=np.empty(len(m.polygons)*3,dtype='f')
 m.polygons.foreach_get('center',centres)
 x,y,z=centres.reshape(-1,3).T
 mask=(x>556)&(x<707)&(y<-706)
 vals=np.zeros(len(m.polygons),np.int32)
 m.polygons.foreach_get('material_index',vals)
 vals[mask]=slot
 m.polygons.foreach_set('material_index',vals)
 if rec.stream:
  from kernel import pending
  pending.append((road,road.users_collection[0].name))
 b=Mesh()
 # Add occasional joints, kerb ramps and intermediate grass islands.
 q=gate
 for k in (-1,1):
  pg=box(15.441,-7.098,18.382,1.376)
  pg=pg.intersection(Polygon([(15.441,1.376),(18.149,1.376),(18.382,-3.98),(17.536,-5.638),(15.562,-7.098),(15.441,-7.098)]))
  if k<0:pg=affinity.scale(pg,xfact=-1,origin=(0,0))
  st=len(b.v)
  tessellate(b,pg,.081,.412,.381,'grainlight',detail=1)
  patchheight(b,st,lambda u,v:np.asarray([ground(float(i),float(j))for i,j in zip(u,v)])-.072*np.clip((np.abs(u)-15.741)/1.42,0.,1.))
  # finish the boundary with a segmented, dropped curb
  ls=LineString(list(pg.exterior.coords))
  for j in range(22):
   a=ls.interpolate(j/22,normalized=True);c=ls.interpolate((j+1)/22,normalized=True)
   if abs(a.x)<15.45 and abs(c.x)<15.45:continue
   def at(p):return (p.x,p.y,ground(p.x,p.y)-.015-.072*np.clip((abs(p.x)-15.741)/1.42,0.,1.))
   b.beam(at(a),at(c),.077,'grainlight1',.168)
 q.put(b,'环路 · 缘石坡道',gp+'/环路')
 rec.take('补齐两侧路缘石和降坡，令黄色路漆顺应沥青表面',6)

