"""Haichuan model dimensions (metres). Use the project site's rotated grid.
Plan registration is based on wings and exterior court in the architects' 1F, 2F and site plans."""
from geodata import *
from shapely import affinity
from math import pi,cos,sin,tan
anchor=(17.751,265.982,10.517)
turn=-pi/2+.1261
def polygon(n,r):
 return Polygon([(r*cos((i*2+1)*pi/n)/cos(pi/n),r*sin((i*2+1)*pi/n)/cos(pi/n))for i in range(n)])
def atsite(pg):
 return affinity.translate(affinity.rotate(pg,turn,(0,0),use_radians=True),*anchor[:2])
def local(x,y):
 x=x-anchor[0];y=y-anchor[1]
 return x*cos(turn)+y*sin(turn),-x*sin(turn)+y*cos(turn)
def world(x,y):
 return anchor[0]+x*cos(turn)-y*sin(turn),anchor[1]+x*sin(turn)+y*cos(turn)
hcoct=polygon(8,16.567)
hcmain=box(-113.677,-9.42,-87.816,66.735)
hcorner=box(-87.949,-2.811,-83.69,9.379)
hcbay=box(-87.904,33.685,7.784,60.104)
hclabs=unary_union([box(-211.367,-16.904,-191.418,13.146),box(-169.83,-16.904,-150.26,13.146),box(-192.02,-11.946,-168.974,6.738)])
hcback=unary_union([box(x-6.379,57.52,x+6.379,63.314) for x in [-38.415,-21.746,-15.853,1.701]]+[box(5.801,40.793,15.106,57.191)])
hcbase=unary_union([hcoct,hcmain,hcorner,hcbay,hclabs,hcback])
hcfoot=unary_union([hcbase,box(-150.42,-9.41,-113.348,7.693),box(-4.819,15.619,4.805,34.412),box(-76.211,24.32,-31.421,34.602)])
platform=Polygon([(-90.,-15.336),(-83,-15.42),(-70,-12.71),(-51,-12.083),(-29,-16.47),(-14.67,-11.477),(-.921,11.077),(4.775,20.231),(4.96,33.574),(-86.59,43.18)])
grounds=unary_union([platform,box(-117,-14.45,-83,70.4),box(-89.87,12.67,12.716,69.064),hcoct.buffer(3.647),hcback.buffer(3.456)])
parking=Polygon([(-127.143,8.299),(-117.282,75.262),(-109.55,83.62),(-75.671,83.618),(-40.817,81.262),(14.551,79.029),(22.634,65.419),(20.921,17.88),(-104.442,18.53)])


# West entrance and side ramps. Trim the bowed apron against two rounded planting islands.
grove1=box(-89.8,-34.8,-72.188,-5.749).buffer(3.67,quad_segs=9)
grove2=box(-34.922,-34.03,-11.242,-4.936).buffer(3.481,quad_segs=10)
entry=Polygon([(-84.19,-8.349),(-82.051,-34.57),(-28.466,-35.06),(-17.412,-17.824),(-18.242,1.42),(-15.636,8.576),(-4.759,16.885),(-4.48,28.262),(-25.088,29.172),(-31.009,26.821),(-74.027,26.365),(-78.44,30.419),(-83.826,30.449),(-84.723,11.989)])
entry=(entry-grove1-grove2).buffer(-1.737,quad_segs=12).buffer(1.737,quad_segs=12)
longbed=affinity.scale(Point(-53.874,2.173).buffer(1,resolution=53),8.941,4.576)
linebeds=[box(-53.874+u-1.086,14.114,-53.874+u+1.086,22.667).buffer(.103)for u in [-17.521,-11.923,-6.169,6.169,11.923,17.521]]
greenbeds=unary_union([longbed,*linebeds])
pgflag=entry-greenbeds

# Planar parking bays and tree strips. Project crossfall 1.1 to 1.3 percent.
stallwidth=2.569
stallrows=[];treeslots=[]
def parking_grade(u,v,lot):
 if lot==0:return 10.196-.012*(v-70.02)
 if lot==1:return 10.106-.013*(u-20.231)
 if lot==2:return 11.212+.011*(u+215.908)
 return 11.231-.011*(v-16.639)
def lay_stalls():
 start=-104.871
 for i,n in enumerate([6,5,5,5,4,6,4,5]):
  if i:treeslots.append((start-.901,70.02))
  stallrows.append((start+.5*n*stallwidth,70.02,n,0.,0))
  start+=n*stallwidth+1.802
 stallrows.extend([(20.231,54.229,6,pi/2,1),(-215.908,-3.724,7,pi/2,2),(-204.147,16.673,5,pi,3),(-163.743,16.639,6,pi,3)])
 treeslots.extend([(-105.827,70.02),(start-.923,70.02)])
lay_stalls()
