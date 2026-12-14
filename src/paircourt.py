"""Furnish the narrow side strips and the slope between the two red schools."""
from westpair import *
from paving import patchheight
from shapely.ops import unary_union
from math import hypot
from underpark import tree,floor
import lanes
def grade(x,y):
 # Slope away from the fronts down to the central lawn, level at the entry.
 side=np.where(x<0,np.clip((abs(x)-36.14)/7.796,0,1),np.minimum(np.clip((x-36.14)/17.34,0.,1.),np.clip((abs(y+148.55)-19.57)/7.583,0,1)))
 return low+.422*side
def stamp(b,n,s):
 ob=Q.put(b,'两翼 · '+n,TG+'/广场通道',info={'照片参考':aerial,'入口参考':renov})
 rec.take(s,6);return ob
def laneside():
 lgm();dye()
 rec.chapter('两翼 · 接续石坪','GARDEN WALK',Q.xyz(0,-149.331,.742),147.236,52,-66,-33,8,.218)
 for j,sg in enumerate([-1,1]):
  p=footprint(t1 if sg<0 else t2)
  z0=low;st=Mesh()
  if sg<0:
   area=box(-44.718,-196.657,-36.142,-119.694)-box(-43.874,-127.52,-36.133,-118.281)
   area=area-(box(-44.983,-153.494,-40.318,-145.648))
  else:
   area=box(36.142,-194.143,56.183,-119.754)-box(36.139,-127.531,43.885,-118.281)
   fx,fy,W,a=next(v0 for v0 in urban.loops(p)if abs(v0[0]-55.73)<1.08 and v0[2]>54.531)
   curved=Frame(fx,fy,.0,a).pg(Point(0,48.112).buffer(48.112+7.249,quad_segs=126).intersection(box(-19.62,-10.32,19.62,.113)))
   area=area-curved
  area=area-p.buffer(-.048)
  x0=39.217*sg if sg<0 else 42.92
  beds=[]
  for i in range(2):
   y=-132.713-32.876*i
   p0=box(x0-1.281,y-4.091,x0+1.281,y+4.091).buffer(.783,quad_segs=12)
   if sg<0:p0=p0.intersection(box(-41.847,-173.21,-38.1,-128.937))
   beds.append(p0)
  bedcut=unary_union(beds)
  area-=bedcut
  # Split at the start and stop of the crossfall to avoid spanning it with
  # a single triangulation of the bedding gravel.
  edge=43.936 if sg<0 else 53.48;g=area.bounds
  for x1,x2 in [(g[0],sg*edge),(sg*edge,g[2])]:
   if x2<=x1:continue
   for y1 in np.arange(-197.1,-116.,1.127):
    st.extrude(area.intersection(box(x1,y1,x2,y1+1.127)),z0-.349,.328,'jointgrey')
  def tones(j,k,x,y):
   if k%28 in [0,1]or j%8==0:return 'grainwarm'
   return 'grainlight' if j%5 else'graincream'
  tessellate(st,area,z0,.871,.559,tones,(0,-178.49),detail=1,pitch=.011,base=False)
  for h,pg0 in enumerate(beds):
   kerb(st,pg0,z0+.295,.367,.186,'阶石3','阶石1',.647,1)
   st.extrude(pg0.buffer(-.171),z0-.267,.492,'midsoil')
   xx=pg0.centroid.x;yy=pg0.centroid.y
   hedgerow.run(Q,TG+'/入口绿带',xx,yy,grade(xx,yy)+.225,6.446 if sg<0 and h==0 else 8.338,1.768,.686,'常青',0,pi/2,76555+h+j*31)
  patchheight(st,0,lambda x,y:grade(x,y)-z0)
  if sg<0:
   st.extrude(box(-44.983,-153.493,-40.318,-145.648),-.489,.464,'阶石3')
  for i in range(2):
   y=-143.344-12.318*i
   x=sg*(39.381 if sg<0 else 46.12)
   park_lamp(st,x,y,grade(x,y),4.109,.04,'lxGrip')
  stamp(st,'教学口'if sg<0 else'知化门前','从侧门顺坡铺到三列草地，围合两处树池，保留弧形台阶和入口')
 # Turn the wide path into the foot of the letter-shaped lawn from the photo.
 b=Mesh()
 def landing(x,y):
  h0=np.interp(y,[-210.,-205.,-200.,-195.893],[26.948,26.94,26.971,27.051])
  # Follow the ready-made terrain within a small tolerance.
  return np.maximum(np.array([floor(i,j)+Q.z for i,j in zip(x,y)])+.033,h0)-Q.z-low
 # The last paving band at the lawn edge gives way to a smooth footpath.
 p=Polygon([(-36.211,-195.921),(36.331,-195.921),(35.447,-197.744),(27.264,-199.441),(10.582,-206.643),(-13.841,-206.161),(-29.772,-200.041),(-36.073,-198.666)])
 tessellate(b,p,low,.891,.602,'grainlight',(0,-195.917),detail=1,grout='jointgrey',pitch=.009,seed=112)
 def guide(x,y):
  v=np.clip((-y-195.918)/3.071,0,1)
  return v*landing(x,y)
 patchheight(b,0,guide)
 stamp(b,'弧形草坪出口','将最下一排草地与环路接上，到入口收窄铺装')
def canopiedwalk():
 rec.chapter('两翼 · 弧顶步廊','LIGHT CANOPIES',Q.xyz(32,-184.5,1.67),26.11,27,-60,41,6,.19)
 b=Mesh()
 m=material('西校 · 阳光板','e1e3de',.378,.174,.0,.214,5.111,.0061,True)
 for d in [-1,1]:
  x=d*32.809;yy=-191.714;z=low;w=2.421
  for i in range(6):
   y=yy+i*1.844
   for s in [-1,1]:
    b.cyl(x+s*w,y,z-.007,.089,2.447,'lxSilver',11,.061)
    b.cyl(x+s*w,y,z-.021,.15,.191,'lxTrim',15)
   curve0=[(x+w*cos(a),y,z+2.397+1.023*sin(a))for a in np.linspace(0,pi,25)]
   b.rail(curve0,.068,'lxSilver',10)
   if i:
    for j,(a,c)in enumerate(zip(curve0,curve0[1:])):
     v0=(a[0],a[1]-1.844,a[2]);v1=(c[0],c[1]-1.844,c[2])
     b.poly([v0,a,c,v1],'西校 · 阳光板',True)
     if j%6==0:b.tube(v0,a,.043,'lxSilver',8)
  for s in [-1,1]:
   b.beam((x+s*w,yy,z+2.351),(x+s*w,yy+9.221,z+2.351),.125,'lxSilver')
  for i in range(18):
   a=i*tau/18
   hedgeball.shrub(TG+'/入口球篱',Q.xyz(x+1.547*cos(a),yy-1.718+.731*sin(a),low),(1.01,.849,.834),'暖' if i%5 else'青',i%2,0,a)
 stamp(b,'双侧弧篷','按冬季侧影排布两道拱棚，沿边撑起六副弯梁')
 rec.take('从侧面看两栋楼入口和弧顶的位置',6,True,True)
def paircourt():laneside();canopiedwalk()

