"""Repeated planted borders. Link compact crowns by actual distance along
each path so narrow banding is continuous, even at the ends of an ellipse."""
from kernel import *
from botany import *
from arbor import foliage
from valley import section
from mathutils import Vector
from shapely.geometry import LineString
import hedgeball
from collections import Counter
forms={};quantity=Counter()
palettes={
 '金边':'6d7018 77781e 8e8c1a 919325 a49d17 b5ae21 abaa24 bdc428 c7bc33 cfc73a dccd31 bdcf3d',
 '嫩绿':'244416 304d11 425f12 526d18 598111 61861a 768d16 839d18 889f1c 93af19 a5b52b b5bd36',
 '常青':'192f14 233916 2a4216 39501d 375b18 3e6121 506a1c 536f24 517726 608933 75983e 87a243',
 '红叶':'3c2325 492324 58212b 622934 722e38 823437 943638 983838 a63739 b8444e c24f52 c85c60'}
def dyes(kind):
 if kind+'篱叶0' in mats:return
 for j,c in enumerate(palettes[kind].split()):foliage(kind+'篱叶'+str(j),c,.164)
 m=material(kind+'篱心',palettes[kind].split()[2],.651,.017,.023,.767,44.741,.0036)
 nt=m.node_tree
 via=next(i for i in nt.nodes if i.type=='TEX_NOISE')
 via.inputs['Detail'].default_value=2.94;via.inputs['Roughness'].default_value=.763
def crown(b,kind,detail,k,w,d,h):
 dyes(kind)
 r=Random(36171+k*167+int(w*2015)+len(kind)*661)
 def plane(x,y,z):
  t=1-.068*(abs(y)*2)**6
  ramp=.53-.15*(max(0,z-.78)/.22)**1.82
  return Vector((x*w,(y+.008*cos(21*x+z+2*k))*d*min(1,2*ramp),h*(z*t+.021*sin(16*x-5.3*z+2*k)+.016*cos(7*y-31*x+5*z))))
 # Ellipsoid shoulder with a slight variation around the clipping envelope.
 layers=[(-.049,.328),(.167,.378),(.523,.442),(.8,.448),(.892,.449),(.961,.405),(.993,.367),(1.,.235),(1.,.09),(1.,-.09),(1.,-.235),(.993,-.367),(.961,-.405),(.892,-.449),(.8,-.448),(.523,-.442),(.167,-.378),(-.049,-.328)]
 n=len(layers);m=13
 for i in range(m+1):
  u=i/m-.5
  for j,(t,v)in enumerate(layers):
   b.v.append(tuple(plane(u,v,t)+Vector((.0,r.uniform(-.009,.009),r.uniform(-.007,.007)))))
   a=len(b.v)-1
   if i:
    c=a+1 if j<n-1 else a-j
    b.face((a-n,c-n,c,a),kind+'篱心',True)
 b.face(tuple(range(n-1,-1,-1)),kind+'篱心');b.face(tuple(range(n*m,n*m+n)),kind+'篱心')
 for i in range(4):
  x=(i-1.5)*.202*w;y=r.uniform(-.197,.197)*d
  b.tube((x,y,-.047),(x+.051,y*.83,h*.639),.027,'bark',6,.014)
 nshot=round(w*(1.74*h+d)*(434 if detail else 166))
 for i in range(nshot):
  x=r.uniform(-.5,.5)
  if r.uniform(0.,d+2*h)<d:
   v=r.uniform(-.413,.413);z=r.uniform(.946,.997)
   azimuth=r.uniform(-pi,pi);elevation=r.uniform(.811,1.492)
   lift=2
  else:
   sign=r.choice([-1,1]);v=sign*r.uniform(.402,.448);z=r.uniform(.059,.976)
   azimuth=sign*pi/2+r.uniform(-.463,.469)
   elevation=r.uniform(.076,.781);lift=0
  tip=plane(x,v,z)
  axis=Vector((cos(azimuth)*cos(elevation),sin(azimuth)*cos(elevation),sin(elevation)))
  tip.z+=r.uniform(.012,.043)
  root=tip-axis*.052
  tip+=axis*r.uniform(.035,.067)
  if detail:
   b.tube(root,tip,.0026,'olive',4,.00144)
  tint=r.randint(0,3)+lift+int(z*1.71)+int(1.1+sin(21*x+4*v))
  offset=r.uniform(0,pi)
  for t in range(3 if detail else 2):
   u=[.439,.696,.938][t] if detail else [.506,.931][t]
   p=tuple(root.lerp(tip,u))
   for sg in (0.,pi):
    an=offset+sg+t*(pi/2)+r.uniform(-.281,.282)
    c=kind+'篱叶'+str(min(11,tint+t+r.randrange(4)))
    ln=r.uniform(.027,.047) if detail else r.uniform(.045,.081)
    if detail:
     epiphyte(b,*p,an,ln*r.uniform(.45,.74),ln,r.uniform(-.011,.037),c,.0063)
    else:blade(b,*p,an,ln*.713,ln,r.uniform(.027,.068),.019,c,2)
 return nshot
def row(q,group,path,z,d,h,kind='常青',detail=0,seed=0,unit=.867):
 length=path.length
 n=max(1,round(length/unit))
 if n==0:return
 r=Random(63373+seed)
 for i in range(n):
  x,y,a=section(path,(i+.5)*length/n)
  z0=float(z(x,y) if callable(z) else z)
  key=(kind,detail,r.randrange(3 if detail else 2))
  nominal=(.87,.521,.57)
  sc=(length/n/nominal[0]*1.067,d/nominal[1]*r.uniform(.989,1.03),h/nominal[2]*r.uniform(.956,1.038))
  xyz=q.xyz(x,y,z0)
  ang=q.a+a+r.choice([pi,0.])
  name=kind+'篱 · '+('近' if detail else '中')+str(key[-1]+1)
  if key in forms:
   ob=add_inst(forms[key],name,group,xyz,ang,sc)
  else:
   b=Mesh()
   count0=crown(b,*key,*nominal)
   ob=b.emit(name,group,xyz,ang);ob.scale=sc
   ob.data['叶片']=count0*(6 if detail else 4);ob.data['分枝']=count0
   forms[key]=ob.data
  quantity[kind]+=1
  # Conform stalks and tips to the specified grade of the soil.
  if callable(z):
   import soil
   delta=.051;dx=(z(x-delta,y)-z(x+delta,y))/(2*delta);dy=(z(x,y-delta)-z(x,y+delta))/(2*delta)
   normal=Vector((q.co*dx-q.si*dy,q.si*dx+q.co*dy,1)).normalized()
   soil.hillslope(ob,normal,ang)
def run(q,group,x,y,z,w,d,h,kind='常青',detail=0,a=0,seed=0):
 path=LineString([move2(x,y,a,-.5*w,0),move2(x,y,a,.5*w,0)])
 row(q,group,path,z,d,h,kind,detail,seed)
def knotted(q,group,base,h=3.7,width=1.61,seed=23571):
 # Garden juniper with tiered, hand-clipped branch ends. The centre of
 # every green tuft lies on a fork growing from the continuous trunk.
 r=Random(seed);b=Mesh();x,y,z=base
 trunk=[(x+.042*sin(2*pi*j/8),y+.072*sin(1.2*j),z+h*(j*.116)-.104)for j in range(10)]
 strand(b,trunk,[.09-.008*i for i in range(10)],'bark',10)
 for j in range(13):
  t=(j+.55)/13;a=2.39996323*j
  m=width*.292*(1.243-.518*t)*r.uniform(.793,1.14)
  start=(t*.816+.006)*9;p=mid(trunk[int(start)],trunk[int(start)+1],start-int(start))
  hinge=(p[0]+m*.47*cos(a),p[1]+m*.47*sin(a),p[2]+.14)
  root=(x+cos(a)*m,y+sin(a)*m,z+h*(.111+t*.739))
  strand(b,[p,hinge,root],[.029,.021,.012],'bark',7)
  sc=(width*r.uniform(.441,.536)*(1.12-.25*t),width*.407,h*r.uniform(.098,.148))
  hedgeball.shrub(group,q.xyz(*root),sc,'青',j%2,0,a+q.a)
 hedgeball.shrub(group,q.xyz(x,y,trunk[-1][2]-.226),(width*.451,width*.483,.491),'青',1,1,q.a)
 q.put(b,'造型桧柏 · 活枝与主干',group)

