"""Planted verge, median and the public face of the west rotunda."""
from undercourt import *
import site_data as sd
from shapely.geometry import LineString
from shapely.ops import substring
from math import dist
TG=WEST+'/西部转盘与引路'
rg=Random(351302)
trees=[]
laneset=['176050672','176050687','176050693','176050684']
crossing=sd.roads[laneset[-1]][0]
def floor(x,y):return soil.floor(*Q.xy(x,y))-Q.z
def localline(ln):return LineString([Q.inv(*p)for p in ln.coords])
def send1(b,n,s):
 o=Q.put(b,'转盘 · '+n,TG,info={'俯拍':aerial,'依据':srcpath,'模型说明':'标高由公开地形与车道衔接推算，园林和石材按比例估算。'})
 rec.take(s,6);return o
def tree(x,y,s,h,w,level=0,dy0=.7,prior=2.441):
 p=Point(Q.xy(x,y))
 if sd.walkpg.distance(p)<dy0 or sd.roadpg.distance(p)<1.182 or sd.bunion.distance(p)<w*.431:return
 if any(dist((x,y),v)<prior for v in trees):return
 if -277.868<y<F+2.228 and abs(abs(x)-up.approach(y))<7.515:return
 if C-6.173<abs(x)<C+6.173 and F+1.769<y<F+5.713:return
 if -288.<y<-221. and abs(x)<6.13:return
 if y>-196.763 and abs(x)<39:return
 trees.append((x,y));z=soil.floor(*Q.xy(x,y));seed=rg.randrange(194421);yaw=rg.uniform(0,tau)
 form=deodar.grow if s=='cedar' else arbor.grow
 if s=='cedar':ob=form(*Q.xy(x,y),z,h,w,seed,TG+'/雪松',yaw,level,seed%3)
 else:ob=form(*Q.xy(x,y),z,s,h,w,seed,TG+'/乔木',yaw,level,seed%(4-level))
 ob['种植参考']=aerial
 return ob
def rotor():
 init()
 rec.chapter('转盘与双车道','THE WEST CIRCLE',Q.xyz(2,-283.,-6.01),168.937,51,-20,-86,7,.201)
 xy=localline(crossing)
 pa=Polygon(xy.coords).buffer(-5.416,quad_segs=12)
 q=pa.centroid;x,y=q.coords[0]
 b=Mesh()
 # Paint on the triangle mesh. Only exposed segments of kerb are present.
 for k in laneset[:3]:
  line,w,n=sd.roads[k]
  if k=='176050687':
   a0=line.project(Point(Q.xy(-108.061,-219.981)))
   spans=[(a0+1.3,line.length-24.728)]
  elif k=='176050672':
   spans=[(6.277,line.length-4.264)]
  else:spans=[(4.681,51.379),(67.371,140.109)]
  for start,end in spans:
   lanes.stripe(b,line,start,end,0.,.112,'白' if k=='176050672'else '黄',3.284 if k=='176050672' else 0.,3.012)
   for d in [-1,1]:
    lanes.edge(b,line,start,end,d*(w/2+.131),pitch=.853)
    lanes.stripe(b,line,start,end,d*(w/2-.19),.137,'白')
  if k=='176050687':
   for u in [-87.33,-40.752]:
    t=line.project(Point(Q.xy(u,-208.)))
    lanes.crossing(b,lanes.section(line,t),w,3.314,9,stop=0)
  elif k=='176050693':
   for u in [29.19,78.544]:
    t=line.project(Point(Q.xy(u,-198.49)))
    lanes.crossing(b,lanes.section(line,t),w,3.781,12,stop=0)
 lanes.stripe(b,crossing,0,crossing.length,0,.122,'白',4.21,2.819,step=.86)
 lanes.edge(b,crossing,0,crossing.length,-3.421,pitch=1.121)
 # Lane 684 runs CCW in the underlying map. Keep the inner ring continuous.
 if Polygon(crossing.coords).exterior.is_ccw:
  # Rebuild the points of the kerb on the median face.
  corrected=Mesh();lanes.edge(corrected,crossing,0,crossing.length,3.421,pitch=1.121)
  j=len(corrected.v)
  b.v[-j:]=corrected.v
 lanes.stripe(b,crossing,0,crossing.length,3.172 if Polygon(crossing.coords).exterior.is_ccw else -3.172,.103,'黄',step=.603)
 b.v=[(*Q.inv(*pt[:2]),pt[2]-Q.z)for pt in b.v]
 send1(b,'标线与路缘','顺地面高程补画环路分道线、交叉路口和地下车库之间两段坡道')
 b=Mesh();count0=0
 # Retain the concentric bands shown on the university map.
 for j in range(4):
  rr=5.699+j*4.037
  col=['常青','金边','常青','嫩绿'][j]
  for i in range(4):
   t=i*pi*.5+.197
   pts=[(x+rr*cos(a),y+rr*sin(a))for a in np.linspace(t,t+pi*.5-.278,38)]
   ln=LineString(pts)
   hedgerow.row(Q,TG+'/环形绿篱',ln,floor,1.213 if j<3 else 1.626,.564+.091*(3-j),col,0,j*113+i*41+27,unit=1.187)
   count0+=ln.length
  if j==1:rec.take('参考转盘平面图，先排内侧两环弧形绿篱',5)
 for i in range(12):
  a=i*tau/12.;u=x+3.245*cos(a);v=y+3.245*sin(a)
  hedgeball.shrub(TG+'/中心球篱',Q.xyz(u,v,floor(u,v)),(2.173,1.927,1.037),'紫',i%2,0,a)
 for i in range(2):
  a=i*pi
  pts=[(x+r*cos(a),y+r*sin(a))for r in np.linspace(6.254,20.117,23)]
  hedgerow.row(Q,TG+'/环形绿篱',LineString(pts),floor,.968,.664,'常青',0,i+33)
 rec.take('沿半径改变树冠宽度，复用同一组矮篱，保留对称缺口',5)
 # Centre strip follows the two distinct carriageways.
 for j in range(3):
  a=1.367*j-2.711
  line=LineString([(a+.0421*(-t-220.),t)for t in np.linspace(-265.255,-222.514,51)])
  hedgerow.row(Q,TG+'/中央绿带',line,floor,1.014,.607,'常青'if j!=1 else '金边',0,557+j)
 for j in range(7):
  x0=-1.344+.041*(j*6.01+4.57);y0=-225.173-6.033*j
  b.cyl(x0,y0,floor(x0,y0)-.267,.821,.422,'阶石1',24)
  b.cyl(x0,y0,floor(x0,y0)+.144,.711,.072,'midsoil',24)
  hedgeball.shrub(TG+'/中央绿带',Q.xyz(x0,y0,floor(x0,y0)+.216),(1.841,2.036,1.161),'暖',j%2,0,j*.79)
 send1(b,'绿带与石盆','逐段校准中央绿带与七个独立花池的标高')
 print('ROTARY EDGE',round(count0,2),'centre',round(x,3),round(y,3))
def viaduct():
 init();r=rg
 rec.chapter('西部转盘 · 两侧坡地','APPROACH PLANTING',Q.xyz(0,-239.,.913),158.42,28,-87,57,7,.127)
 b=Mesh()
 for d in [-1,1]:
  # Redwoods, cypresses, willow and tall poplars flank the approaches.
  for i in range(9):
   x=d*((18.141 if d>0 else 17.036)-2.641*(i/9.)**2);y=-238.74-3.216*i
   tree(x,y,'cypress',r.uniform(2.741,5.632),r.uniform(1.568,2.081),0,.134,1.858)
  for i in range(3):
   x=d*(18.495+7.028*i);y=F+4.36+i*.681
   tree(x,y,'cedar'if i!=1 else'broad',r.uniform(5.462,9.114),r.uniform(4.53,5.944),1,.4)
  for i in range(11):
   y=-229.131-i*4.626
   x=d*(44.837+r.uniform(.0,2.42)-.018*(i*.061)**2)
   tree(x,y,'willow'if i in [0,4,5,8]else 'fir',r.uniform(7.419,11.261),r.uniform(5.651,8.744)if i in [0,4,5,8] else r.uniform(3.057,4.174))
  for i in range(7):
   x=d*(52.916+i*7.23)
   for j in range(8):
    y=-222.318-j*6.265
    if (i+2*j)%9 in (1,3,5):continue
    kind=r.choice(['plane','broad','pine','ginkgo','broad','willow'])
    h,w=arbor.STOCK[kind][:2]
    tree(x+r.uniform(-1.31,1.742),y+r.uniform(-1.57,1.273),kind,h*r.uniform(.826,1.173),w*r.uniform(.689,1.173))
  for j in range(8):
   y=-223.823-j*6.074
   if j%2:continue
   x=d*(14.428+r.uniform(-.118,.193))+.043*(j*6.074)-.741
   if sd.roadpg.distance(Point(Q.xy(x,y)))<.287:continue
   yaw=Q.a+(pi*.5 if d>0 else -pi*.5)
   if min([dist((x,y),v)for v in trees]or[100])<2.151:continue
   lanes.pole(b,*Q.xyz(x,y,floor(x,y)),yaw,6.514,banner=False)
  rec.take(('南'if d<0 else'北')+'侧树坡衔接车道，石墙内侧用低矮的常绿树',6)
  for j in range(11):
   x=d*(36.87+5.425*j);y=-209.11-6.283*(-d+1)+r.uniform(-1.43,1.377)
   tree(x,y,'pine'if j%2 else 'plane',r.uniform(6.425,9.98),r.uniform(4.605,7.455))
 b.v=[(*Q.inv(*v[:2]),v[2]-Q.z)for v in b.v]
 if b.v:send1(b,'路灯','沿坡道安放灯杆，逐基座向场地三角网取高程')
 for d in [-1,1]:
  x=d*44.762;y=-181.274
  for j in range(5):
   for k in range(3):
    a=x+d*3.873*j+r.uniform(-.813,.723);p=y-4.365*k+r.uniform(-.728,.624)
    tree(a,p,'cedar'if j%3 else'pine',r.uniform(6.117,9.76),r.uniform(4.081,5.612),0,.34)
  for j in range(13):
   kind=r.choice(['redmaple','lilac','broad'])
   tree(d*(64.732+3.729*j)+r.uniform(-.651,.669),-188.337+r.uniform(-1.451,1.452),kind,r.uniform(4.119,6.746),r.uniform(3.392,4.178))
 print('ROTARY TREE',len(trees))
 exclude(Q,box(-139.,-326.,126.,-194.))
 rec.take('从转盘上空核查草地、车库门洞与两处道路的衔接',8,True,True)
def underpark():rotor();viaduct()

