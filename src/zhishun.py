"""Curved chemical engineering complex north of Zhihua.
A thin annular colonnade hides part of the roof equipment. Number of plant
units and concealed routes are illustrative, based on visible outlines.
"""
from westpair import *
from shapely import segmentize
from collections import Counter
import numpy as np
import soil
from math import pi,tau,sin,cos
import lanes
G=WEST+'/知顺楼与圆形广场'
M=Frame(Q.x,Q.y,31.30,Q.a)
K='1381605720'
ref='https://news.dlut.edu.cn/info/1261/152105.htm'
CX=202.143;CY=-96.156
centre=Point(CX,CY)
record=footprint(K)
RR=Random(172902)
countz=Counter()
white='西综 · 冷白涂层'
silver='实验排风 · 低反射钢'
ht=21.177;dz=4.183
def tinit():
 lgm();dye()
 if white not in mats:
  material(white,'e6e7e2',.573,.131,.0,.216,31.893,.00114)
  material('阳台 · 压花板','b7ae91',.496,.418,.0,.227,5.338,.00047)
  material('阳台 · 深色栏杆','37393a',.412,.651,.0,.274,21.114,.00032)
 if silver not in mats:material(silver,'a8aaa7',.396,.637,.0,.227,9.983,.00132)
 for k,c,r,g in [('广场 · 赤陶','a5513a',.586,.21),('广场 · 浅红','c28a77',.619,.346),('广场 · 浅砂','c9bdb4',.576,.273),('广场 · 灰石','858279',.649,.208),('广场 · 麻面','dbd4cb',.691,.288),('广场 · 深砂','b9aca1',.644,.195),('广场 · 钢灰','53606c',.436,.217)]:
  if k not in mats:material(k,c,r,.037,.0,g,18.13,.00196)
def sendz(b,n,s,sub='楼群',url=renov):
 md=info(K,'参照修缮航拍、斜视图及占地轮廓重建。楼顶设备、细部尺度和楼间空间由影像估测。')
 md['立面与屋顶']=url;md['学校记录']=ref;md['模型层数']=5
 ob=M.put(b,'知顺 · '+n,G+'/'+sub,info=md);metres(ob)
 rec.take(s,6);return ob
def bez(a,b,c,s):
 return tuple(x*(1.-s)**2+2*y*s*(1.-s)+z*s*s for x,y,z in zip(a,b,c))
def soften(pg):
 paths=[];pts=list(pg.exterior.coords)[:-1]
 turns={1,2,3,4,5,6,7,8,45,46,47,48,49,50,51,52}
 for j,b in enumerate(pts):
  a,c=pts[j-1],pts[(j+1)%len(pts)]
  if j not in turns:paths.append(b);continue
  paths.extend([bez(mid(a,b),b,mid(b,c),s)for s in np.linspace(.0,1.,4)])
 return orient(Polygon(paths).buffer(0),1.)
# Use the survey ring order here, independent of normal direction.
raw=sd.bldg[K][0]
origpg=Polygon([Q.inv(*p)for p in raw.exterior.coords])
P=soften(origpg)
def courtwall():
 tinit();rec.chapter('知顺楼 · 内院','THE CIRCULAR ENSEMBLE',M.xyz(251,-119,9),316.244,41,-163,47,8,.194)
 assert K not in urban.loaded and P.is_valid
 urban.loaded.add(K)
 b=Mesh()
 edge=P.buffer(.257,join_style=2,mitre_limit=2.27)
 base=P.buffer(-.475,join_style=2)
 # A closed inner skin and returned jambs. The centre of the court is open.
 b.extrude(edge,-3.824,4.143,'eastBase','阶石3')
 b.extrude(P,.191,.432,red)
 b.extrude(base,.351,ht-.51,'lxShade',top='roof')
 b.extrude(P,ht-.231,.243,red,top='lxBack')
 b.extrude(P-P.buffer(-.291,join_style=2),ht+.007,.765,red)
 b.extrude(P.buffer(.054,join_style=2)-P.buffer(-.322,join_style=2),ht+.737,.117,cap0)
 sendz(b,'连续内街与弧院','把楼宇轮廓中的短折线放顺，向内退让出圆形院落和两条内街')
 # Stations are measured along the curved ribbon. Supplied ring may be clockwise.
 runs=list(urban.loops(P))
 print('CHEM WINGS',len(runs),'area',P.area, 'perimeter',P.length,flush=True)
 b=Mesh();hb=Mesh()
 for k,(x,y,w,a)in enumerate(runs):
  st=len(b.v);facing=sin(a)*(CX-x)-cos(a)*(CY-y)
  dist0=hypot(x-CX,y-CY);inside=(facing>0. and dist0<45.)
  circular=(x<254 and y>-121)
  westend=(x<176.24 and y>-98.)
  innerstreet=(234.1<x<330.41 and -166.411<y<-140.)
  off=(.4 if circular else .977)
  if w<2.14:
   b.block(0,.249,.298,w+.132,.612,ht-.291,red)
   place(b,st,x,y,0,a);continue
  N=max(1,round((w-.78)/(3.571 if inside or innerstreet else 3.273)))
  pitch1=(w-.078)/N;holes=[];ew=min(pitch1*.58,1.939)
  for j in range(N):
   u=(j-(N-1)*.5)*pitch1
   balcony=(westend or (inside and y<-89.) or (innerstreet and (k%5 or j%4))) and ew>1.33
   if j in [0,N-1] and w>=48.11 and not inside:
    b.block(u,-.153,.37,1.313,.394,ht-.324,red);continue
   if j==N//2 and (inside and y>-80. or w>34 or westend and w>=13.16) and ew>1.373 and (k%3==1 or w>35):door=True
   else:door=False
   for i in range(5):
    z=.365+i*dz
    if not i and door:
     holes.append(rectangle(u,.342,ew+.27,3.763))
     panel(b,u,.348,ew+.271,3.731,RR,2,'lxGrip',.264,sill0=False)
     b.block(u,-.931,4.011,ew+.851,2.628,.199,'lxSilver')
     for m in range(2):b.block(u,-1.181+m*.259,-.367,ew+1.374,2.391-m*.518,.602+.129*m,'阶石2')
     continue
    clear=i in [3,4] and (inside and y>-79. or j%7 in [3,4]and w>17) and not balcony
    bottom=.331 if clear else .717;hv=3.745 if clear else 2.643
    holes.append(rectangle(u,z+bottom,ew,hv))
    panel(b,u,z+bottom,ew,hv,RR,2 if ew>1.46 else 1,frame0,.24,False,sill0=True)
    if clear and i==3:b.block(u,-.039,z+4.062,ew+.061,.079,.511,'lxBand'if j%3 else 'silver')
    if balcony and i in [1,2,3,4]:
     # Pale projecting screens supported by paired short cantilevers.
     b.block(u,-.323,z+.537,ew+.253,.771,.179,'alpine')
     b.block(u,-.682,z+.697,ew+.247,.064,.629,'阳台 · 压花板')
     for d in [-1,1]:
      b.block(u+.501*(ew+.173)*d,-.31,z+.679,.066,.733,.676,'阳台 · 压花板')
      b.block(u+.461*d,-.291,z+.386,.126,.611,.158,'silver')
     b.block(u,-.717,z+1.277,ew+.317,.089,.066,'阳台 · 深色栏杆')
     countz['阳台']+=1
    countz['窗']+=1
  sweep(b,None,w+.023,ht,holes,thick=.521)
  place(b,st,x,y,0,a)
  # Relieve the curved join with a continuous column at each station.
  if circular:
   u,v=move2(x,y,a,-w/2,-.032)
   b.block(u,v,.383,.129,.531,ht-.387,red,a)
  if len(b.f)>28171:
   sendz(b,'弧形外墙 '+str(k),'顺着外墙切竖窗，沿相邻窗柱调节间距并装入白色小阳台','外立面')
   b=Mesh()
 if b.v:sendz(b,'端面与过厅','在面向广场的门厅处收口，保留五个楼层的窗间墙','外立面')
 rec.take('检查内院弧线、直街与两条长翼的转接位置',8,True,True)
def bridge(b,p,q,z,w=4.129,h=3.821,posts=2,bend=0.,topbeam=False):
 # Glazed gallery, filled floors and a small parapet. Post bases sit on the street.
 L=dist(p,q);dx=atan2(q[1]-p[1],q[0]-p[0]);st=len(b.v)
 def xy(x):return bend*4.*(x/L)*(1.-x/L)
 n=max(4,ceil(L/2.151))
 for j in range(n):
  u,v=j*L/n,(j+1)*L/n
  pp,qq=(u,xy(u)),(v,xy(v))
  W=dist(pp,qq);a=atan2(qq[1]-pp[1],qq[0]-pp[0]);sub0=len(b.v)
  b.block(0,0,z-.39,W+.117,w,.402,red,top='lxTrim')
  b.block(0,0,z+h-.353,W+.139,w+.126,.353,red,top='lxBack')
  for sg in [-1,1]:
   y=sg*(w/2-.141)
   b.block(0,y,z,W+.104,.273,.711,red if topbeam else 'lxBand')
   b.block(0,y,z+.692,W+.016,.079,h-1.33,'skyPane7')
   for d in [-1,0,1]:b.block(W*d/2,y,z+.643,.074,.149,h-.981,frame0)
   b.block(0,y,z+h-1.074,W+.086,.15,.086,frame0)
   b.block(0,y,z+h-.691,W+.071,.321,.364,red)
  place(b,sub0,*mid(pp,qq),0,a)
 for j in range(posts):
  x=(j+1)*L/(posts+1)
  for sg in [-1,1]:
   y=xy(x)+sg*(w/2-.382)
   b.block(x,y,-.317,.794,.752,z+h+.326,red)
   b.block(x,y,.0,.933,.9,.612,'阶石2')
   b.block(x,y,z-.596,1.113,.961,.654,red)
 place(b,st,p[0],p[1],.0,dx)
def links():
 tinit();rec.chapter('知顺楼 · 连桥','UPPER GALLERIES',M.xyz(263.35,-144.93,9.327),109.471,31,-124,51,6,.191)
 b=Mesh()
 bridge(b,(239.832,-117.869),(219.146,-156.123),4.553,4.132,3.719,4,2.786)
 bridge(b,(258.322,-141.837),(257.618,-168.831),12.937,4.483,4.315,2,.0,True)
 bridge(b,(316.443,-139.281),(316.216,-168.284),12.937,4.517,4.317,2,.0,True)
 bridge(b,(344.815,-124.038),(347.06,-135.176),8.737,4.257,4.197,1,.0,True)
 sendz(b,'四座过街廊','在两条内街上用玻璃连廊衔接两翼，跨度较长处补上落地柱','高架连廊')
 b=Mesh();x=253.684;y=-146.187
 # Exposed rounded stair core visible next to the high gallery.
 h0=.438;r0=.619;r1=2.094;gap=.5243
 b.cyl(x,y,-.674,2.317,h0+.674,'阶石1',36)
 b.cyl(x,y,h0-.022,r0+.032,5*dz+.041,'lxCeiling',32)
 a0=pi/2+gap;span=tau-2*gap;da=span/26
 def pos(a,r):return x+r*cos(a),y+r*sin(a)
 def wedge(a,c,n=4):
  return Polygon([pos(t,r1)for t in np.linspace(a,c,n+1)]+[pos(t,r0)for t in np.linspace(c,a,n+1)])
 for i in range(5):
  z=h0+dz*i
  if i:b.extrude(wedge(pi/2-gap,a0,9),z-.226,.226,'阶石3')
  if i<4:
   rail=[]
   for j in range(26):
    a=a0+j*da;t=z+(j+1)*dz/26
    b.extrude(wedge(a-.004,a+da,2),t-.187,.187,'阶石2',top='阶石3')
    xx,yy=pos(a+.032,1.971)
    b.cyl(xx,yy,t-.031,.023,.978,'lxSilver',7)
    rail.append((xx,yy,t+.931))
   b.rail(rail,.039,'阳台 · 深色栏杆',8)
  # Each floor connects to the wing via a short passage at the landing.
  b.block(x,y+3.23,z-.241,2.297,2.886,.241,'silver',top='阶石3')
  for sg in [-1,1]:
   u=x+sg*1.087
   b.block(u,y+3.239,z-.011,.144,2.779,.814,red)
   b.block(u,y+3.239,z+.79,.099,2.779,dz-1.013,'skyPane8')
   for j in range(4):b.block(u,y+1.951+.861*j,z,.123,.116,dz-.102,'lxSilver')
  edge=Point(x,y).buffer(2.284,quad_segs=12)-Point(x,y).buffer(2.107,quad_segs=12)
  b.extrude(edge-box(x-1.04,y+1.724,x+1.04,y+2.41),z-.138,.195,'lxSilver')
  for k in range(32):
   a=k*tau/32
   if abs(a-pi/2)<.435:continue
   xx,yy=pos(a,2.208)
   b.block(xx,yy,z-.032,.448,.032,dz-.047,'skyPane9',a+pi/2)
   b.cyl(*pos(a+pi/32,2.222),z-.067,.047,dz+.019,'lxSilver',8)
 b.block(x,y+3.23,h0+dz*5-.198,2.333,2.887,.217,'alpine')
 b.cyl(x,y,21.34,2.438,.353,'alpine',36);b.cyl(x,y,21.693,2.174,.17,'lxBack',36)
 sendz(b,'玻璃楼梯间','把转折处的竖向圆筒补成独立玻璃楼梯间','高架连廊')
def plantroom():
 tinit()
 rec.chapter('知顺楼 · 屋面','ROOFTOP PLANT',M.xyz(218.66,-110.428,20.691),151.811,42,-164,52,6,.234)
 b=Mesh()
 # Equipment is placed in pairs and instanced down the length of each roof.
 core=P.buffer(-2.014,join_style=2)
 clear=P.buffer(-1.046,join_style=2)
 skip=[]
 for x,y,w,d,h,a in [(166.146,-74.717,9.612,10.729,3.64,-.38),(192.654,-55.19,7.179,8.84,4.861,.026),(230.61,-70.36,7.22,8.184,4.3,.618),(244.986,-112.662,9.34,9.213,4.716,-.1),(170.947,-129.758,7.,6.9,3.12,.319),(228.813,-175.045,7.947,8.284,3.221,.221),(272.065,-174.,7.461,8.619,3.187,.061),(336.481,-172.221,8.415,10.181,4.113,.058),(335.37,-111.53,7.7,9.452,3.819,.013),(295.228,-134.992,6.317,8.16,2.173,.049)]:
  shape=Frame(x,y,0,a).pg(box(-w/2,-d/2,w/2,d/2)).intersection(clear)
  if shape.area<.841:continue
  b.extrude(shape,ht+.009,h,red)
  b.extrude(shape.buffer(.166,join_style=2),ht+h-.116,.274,'silver','lxBack')
  skip.append(shape.buffer(.538))
 sendz(b,'屋面楼梯出口','按照片修正屋顶高低关系，给设备检修留出步道','屋顶')
 b=Mesh();taken=unary_union(skip)
 rows=[]
 for d in [-1,1]:
  rows.append(LineString([(201.345+(45.381+d*2.221)*cos(a),-99.836+(45.381+d*2.221)*sin(a))for a in np.linspace(-.271,2.732,95)]))
  rows.append(LineString([(166.237-1.571*d,-127.511-1.968*d),(227.223,-176.593-2.324*d),(338.3,-172.581-2.344*d)]))
  rows.append(LineString([(245.743,-121.115),(259.43,-135.291+d*2.581),(309.348,-134.88+d*2.471),(319.134,-133.358+d*2.371),(335.336+d*2.281,-109.127),(378.445,-106.232+d*2.431)]))
 for i,path in enumerate(rows):
  for t in np.arange(.866,path.length-1.99,3.016):
   x,y,a=lanes.section(path,t);p=Point(x,y)
   if not core.contains(p)or taken.distance(p)<1.778:continue
   equipment(b,x,y,ht+.013,a,RR);countz['机组']+=1
  if i%3==2:
   sendz(b,'成排设备 '+str(i//3+1),'沿折线与圆弧转动设备基座，避开楼梯间和屋面边线','屋顶')
   b=Mesh()
 # Pale narrow overhangs under a continuous band along the outer face.
 for i,path in enumerate([LineString([(201.31+51.77*cos(a),-99.671+51.77*sin(a))for a in np.linspace(-.241,2.639,49)]),LineString([(170.533,-132.885),(227.62,-183.67),(343.17,-175.976)]),LineString([(260.,-129.655),(301.63,-129.12)]),LineString([(337.23,-102.151),(378.628,-101.245)])]):
  n=int(round(path.length/4.136))
  for j in range(n):
   p,q=tuple(path.interpolate(j*path.length/n).coords[0]),tuple(path.interpolate((j+1)*path.length/n).coords[0])
   u,v=mid(p,q);a=atan2(q[1]-p[1],q[0]-p[0])
   if not P.contains(Point(u,v)):continue
   b.block(u,v,ht+2.639,dist(p,q)+.115,2.413,.181,'阶石0',a)
   b.block(u,v,ht-.008,.414,.711,2.741,white,a)
 sendz(b,'屋面遮檐','补齐航拍里设备外侧连续的浅色混凝土遮檐和支点','屋顶')
 print('CHEM FACADE',countz,flush=True)
 rec.take('从西南侧核查屋顶设备、连廊和庭院的朝向',6,True,True)
def westchem():courtwall();links();plantroom()

