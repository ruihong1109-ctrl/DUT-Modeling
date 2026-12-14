"""Secondary landmarks read from the main axis and eastern paths.
Keep measured plan outlines separate from interpreted floor heights and equipment.
"""
from masonry import *
import urban,soil,architecture as arch,site_data as sd
from halls import conditioner
from random import Random
from math import *
from shapely.geometry.polygon import orient
from dataclasses import replace
from collections import Counter
import math
root=CENTRE+'/教学中轴'
history='https://dangan.dlut.edu.cn/'
hexref='https://mba.dlut.edu.cn/info/1156/1387.htm'
skyref='https://news.sina.cn/gn/2021-04-17/detail-ikmyaawc0176227.d.html'
haiuref='https://news.dlut.edu.cn/info/1022/127164.htm'
airref='https://news.dlut.edu.cn/info/1011/133585.htm'
deepref='https://jjc.dlut.edu.cn/info/1085/4757.htm'
ink='https://me.dlut.edu.cn/info/1063/3532.htm'
brackets='https://me.dlut.edu.cn/info/1164/11736.htm'
def palette0():
 urban.walls()
 if '普蓝折板'in mats:return
 for name,code,mt in [('普蓝折板','283b50',.42),('深海屋面','3b4e56',.48),('口沿','6d7e81',.47),('翼墙瓷砖','d9d5c6',.069),('教学预制板','c6b79f',.022),('基座暖灰','a6a39a',.037),('上檐淡米','e8e4d8',.046),('色带砂岩','bf9d85',.02),('收口石','887367',.09),('低铁蓝玻','22364a',.412),('校史馆门','552c23',.119),('校史砂岩','bda789',.09),('粗麻石','8e8076',.047)]:
  material(name,code,.34 if mt>.2 else .669,mt,0,.166,6.527,.006)
 brickkit('广场面砖','c8c3b4 d9d8cc cfc9bc dedccf e0dbce e4dfd9 e3ddd3 e4ded6'.split(),'b4ada7',.207,.206,.009)
def local(k,a=.0,base=None):
 p,d=bldg[k]
 x,y=base or p.centroid.coords[0]
 q=Frame(x,y,ground(k),a)
 pg=affinity.rotate(affinity.translate(p,-x,-y),-a,(0,0),use_radians=True)
 return q,[orient(g,1.) for g in parts(pg)]
def start(k,q,h,d,en,turn=-51.,dx=0.,dy=0.):
 palette0()
 rec.chapter(bldg[k][1]['name'],en,q.xyz(dx,dy,h*.47),d,29.,turn,41.,6,.236)
def elem(k,b,q,tag,n,ref,op,zone=root,extra=None):
 name=bldg[k][1].get('name','')
 data=arch.info(k,'按公开照片调整体量与开窗，设备、层高和立面分格依可见尺度估计。')
 data.update({'参考编号':k,'外观参考':ref,'模型层数':n})
 if extra:data.update(extra)
 ob=metres(q.put(b,name+' · '+tag,zone+'/'+name,info=data))
 rec.take(op,6)
 return ob
def body(b,q,pg,H,m,roof='zinc',base=.387):
 low=min(min(soil.floor(*q.xy(*v))for v in pg.exterior.coords)-q.z-1.011,-.413)
 b.extrude(pg.buffer(.079,join_style=2),low,base-low,'基座暖灰','stone')
 b.extrude(pg,base-.012,H-base+.012,m,roof)
def drip(b,pg,H,top='上檐淡米',rise=.676,of=.126):
 b.extrude(pg-pg.buffer(-.249,join_style=2),H-.017,rise,top)
 b.extrude(pg.buffer(of,join_style=2)-pg.buffer(-.346,join_style=2),H+rise-.026,.158,'pewter','silver')
def machine(b,x,y,z,n,dir0=0,tone='alpine2'):
 idx=len(b.v);L=n*1.234
 for s in [-.37,.37]:b.block(0,s,z,L+.34,.194,.266,'基座暖灰')
 for j in range(n):
  u=(j-(n-1)/2)*1.234
  b.block(u,0,z+.264,1.083,.911,1.253,tone,top='tin')
  b.cyl(u,0,z+1.509,.398,.043,'midgrey',12)
  b.cyl(u,0,z+1.535,.104,.038,'tin',8)
  for t in range(-3,4):b.block(u+t*.096,0,z+1.55,.029,2*sqrt(.398**2-(t*.096)**2),.019,'tin')
  for v in range(8):b.block(u,-.462,z+.434+.123*v,.896,.023,.048,'pewter')
  b.tube((u+.31,.427,z+.487),(u+.31,.833,z+.522),.051,'silver',6)
  b.tube((u+.31,.833,z+.522),(u+.31,.833,z+.174),.047,'pewter',6)
 b.block(0,.833,z+.061,L+.18,.18,.18,'aluframe')
 place(b,idx,x,y,0.,dir0)
def ridge(b,x,y,z,w,d,cl='普蓝折板',rise=.221,pitch=.571):
 # Thin roof deck, folded cap and seams. Positive fall away from the ridge.
 for sg in [-1,1]:
  p0=[(x-w*.5,y,z+rise),(x+w*.5,y,z+rise),(x+w*.5,y+sg*d*.5,z),(x-w*.5,y+sg*d*.5,z)]
  b.poly(p0 if sg==1 else p0[::-1],cl)
  b.beam(p0[2],p0[3],.164,'口沿',.18)
  for x0 in (x-.5*w,x+.5*w):
   run=[(x0,y-sg*d/2,z),(x0,y+sg*d/2,z),(x0,y,z+rise)]
   if sg==1:b.poly(run if x0>x else run[::-1],cl)
  for u0 in np.arange(-w/2+.12,w/2,pitch):
   b.beam((x+u0,y,z+rise+.015),(x+u0,y+sg*d*.5,z+.015),.046,cl,.066)
 b.beam((x-w/2,y,z+rise+.043),(x+w/2,y,z+rise+.043),.175,'口沿',.083)
def console(b,w,d,z,deck='上檐淡米',n=3,hang=True):
 b.block(0,-d/2+.035,z,w,d+.171,.293,deck,top='slate')
 b.block(0,-d+.054,z-.048,w+.039,.224,.432,deck)
 for x in np.linspace(-w*.5+.434,w*.5-.434,n):
  if hang:b.beam((x,-.018,z+1.433),(x,-d+.147,z+.232),.043,'silver')
  else:b.cyl(x,-d+.357,.06,.234,z,'基座暖灰',13)
def hexagon():
 k='547580519';q,(p,)=local(k,.02069);H=9.75
 start(k,q,H,47.,'THE SIX SIDES',-63.)
 b=Mesh();body(b,q,p,H,'翼墙瓷砖','slate')
 b.extrude(p.buffer(.63,join_style=2),H-.288,.327,'上檐淡米','slate')
 b.extrude(p.buffer(.683,join_style=2)-p.buffer(.337,join_style=2),H+.013,.193,'stonecold')
 # shallow hip, raised central flat
 outer=p.buffer(.339,join_style=2)
 rr=affinity.scale(outer,.429,.429,origin=(0,0))
 b.extrude(rr,H+.613,.137,'slate')
 po=list(outer.exterior.coords);pr=list(rr.exterior.coords)
 for j in range(len(po)-1):
  b.poly([(*po[j+1],H+.112),(*po[j],H+.112),(*pr[j],H+.731),(*pr[j+1],H+.731)],'slate')
  b.beam((*po[j],H+.133),(*pr[j],H+.738),.103,'pewter',.092)
 elem(k,b,q,'六边坡檐',2,skyref,'按六边轮廓做出两层讲堂，收低屋面和挑檐')
 b=Mesh();r=Random(64424)
 for x,y,w,a in urban.loops(p):
  st=len(b.v)
  pitch=(w-.881)/3
  for j in range(-1,2):
   xx=j*pitch
   b.block(xx,-.109,.399,pitch-.494,.256,8.816,'上檐淡米')
   for level in range(2):
    z=1.06+level*3.272
    ribbon(b,xx,-.252,z,pitch-.715,2.817,4,0,['skyPane2','skyPane7','skyPane10','skyPane9'],'windowwhite',.073,.681,.096,j+level*3+86)
    b.block(xx,-.219,z-.093,pitch-.452,.502,.157,'基座暖灰')
   for sg in [-1.,1.]:
    x0=xx+sg*.396
    b.block(x0,-.251,7.716,.418,.089,1.036,'sdark')
    for m in [-1.,1.]:
     z=8.202+m*.253
     b.block(x0,-.311,z,.433,.074,.052,'上檐淡米')
     b.block(x0+sg*m*.085,-.311,z+.033,.054,.072,.184,'上檐淡米')
     b.block(x0+sg*m*.171,-.311,z+.198,.172,.071,.062,'上檐淡米')
  for u in (-.5,.5):
   b.block(pitch*u,-.133,.187,.553,.449,9.296,'翼墙瓷砖')
   for z in [.522,3.966,7.273,9.221]:b.block(pitch*u,-.213,z,.666,.447,.139,'高光石' if '高光石'in mats else 'silk')
  if y<-7.72 and x>0.:
   ribbon(b,0,-.522,.238,3.144,3.457,4,0,'inset','aluframe',.083,.779,.107,91,False)
   b.block(.0,-.387,.137,3.365,.731,.221,'基座暖灰')
   console(b,4.287,1.749,3.826)
   for i in range(2):b.block(0,-1.227-i*.348,-.367,3.813,1.827,.622-.122*i,'stone')
  place(b,st,x,y,.0,a)
 elem(k,b,q,'三组大窗与回纹',2,hexref,'将六个立面分成三组竖窗，在窗头刻入成对的透气格')
def houmin():
 k='300180515';q,(p,)=local(k,-1.56255)
 h=3.771;H=h*5+.424
 start(k,q,H,88.,'HOUMIN',-63.)
 b=Mesh();body(b,q,p,H,'广场面砖','普蓝折板')
 drip(b,p,H,'上檐淡米',.648)
 ridge(b,0.,.0,H+.016,59.26,16.412,'普蓝折板',.313)
 for x in [-17.,3.61,18.1]:machine(b,x,.0,H+.301,4 if x<18. else 2)
 for t in np.arange(-21.,26.,4.64):
  b.cyl(t,5.941,H+.091,.297,.716,'alpine2',10)
  b.cyl(t,5.941,H+.799,.436,.11,'pewter',10)
 elem(k,b,q,'蓝色屋顶与机组',5,skyref,'沿五层楼板压出深蓝色折板屋面，补出风口和三组换热器')
 b=Mesh();r=Random(7834)
 for x,y,w,a in urban.loops(p):
  idx=len(b.v)
  for lv in range(5):
   z=.396+lv*h
   b.block(0,-.086,z+h-.141,w+.126,.319,.184,'上檐淡米')
   if w<31.:
    for s0 in [-1.,1.]:
     ribbon(b,s0*4.,-.102,z+.973,3.61,1.946,4,0,'skyPane2','frame',.066,.675,.082,lv)
   else:
    ribbon(b,0,-.067,z+.834,w-1.081,2.164,54,0,['skyPane2','skyPane4','skyPane3','skyPane8'],'aluframe',.06,.681,.103,101+lv)
    b.block(0,-.175,z+.737,w-.73,.391,.122,'上檐淡米')
    if lv:
     for xx in np.linspace(-27.061,26.9,14):
      if r.random()<.65:conditioner(b,xx,-.263,z,.913,'h1mat',0)
  if w>30 and y<0:
   st=len(b.v)
   b.block(0,-.226,.268,7.425,.716,3.863,'上檐淡米')
   ribbon(b,0,-.556,.388,5.82,3.531,6,0,'skyPane2','tin',.078,.779,.126,73,False)
   console(b,8.234,2.858,4.23,'上檐淡米',3,False)
   for j in range(3):b.block(0,-1.486-j*.325,-.465,8.165,3.116,.899-j*.137,'stone',top='pavers')
   place(b,st,6.641,0.,0.)
  place(b,idx,x,y,0.,a)
 elem(k,b,q,'长窗与门廊',5,skyref,'校对朝向庭院的长窗，添加入口挑篷和墙上空调机组')
def haiyu():
 k='1381605733';q,(p,)=local(k,.02114);h=3.836;H=6*h+.533
 start(k,q,H,138.,'HAIYU',-126.)
 base=box(-34.84,-19.48,51.302,4.497)
 wing=box(-34.834,4.497,-7.267,33.79)
 b=Mesh()
 body(b,q,base,H,'广场面砖');body(b,q,wing,11.216,'广场面砖')
 drip(b,base,H,'上檐淡米',.843);drip(b,wing,11.216,'上檐淡米',.816)
 b.block(-6.064,-1.116,H-.012,28.513,6.914,2.47,'翼墙瓷砖',top='zinc')
 b.block(25.417,-5.78,H-.013,13.574,8.916,4.118,'翼墙瓷砖',top='zinc')
 for x,y,w,d,z in [(-6.064,-1.116,28.513,6.914,2.47),(25.417,-5.78,13.574,8.916,4.118)]:
  b.block(x,y,H+z-.011,w+.33,d+.36,.216,'pewter',top='zinc')
  for side in [-1,1]:b.cyl(x+(w*.5-.666)*side,y-d*.5-.024,H,.071,z,'tin',8)
 for xx in np.arange(-17.742,7.,4.143):grille(b,xx,-4.62,H+.927,1.012,.857,bg='inset')
 grille(b,25.36,-10.391,H+.281,3.662,2.398,bg='inset')
 machine(b,-21.,23.,11.217,5)
 for t in (-10.57,-10.21):b.tube((-28.,t,H+.144),(32.,t,H+.144),.071,'tin',7)
 for xx in np.arange(-27.,32.,3.78):b.block(xx,-10.4,H-.028,.22,.94,.148,'基座暖灰')
 elem(k,b,q,'教学塔与后厅',6,haiuref,'按竣工前后对照，保留海宇楼六层主体、低翼与两座屋面机房')
 b=Mesh();r=Random(3278)
 # Sky reflection is darker on the banded, deeply recessed strip windows.
 for x,y,w,a in urban.loops(orient(base,1)):
  idx=len(b.v)
  if w>40.:
   for f in range(6):
    z=.581+h*f
    n=57
    ribbon(b,.0,-.073,z+(.143 if f==0 else .911),w-1.319,(3.421 if f==0 else 1.944),n,0,['skyPane2','skyPane1','skyPane3','低铁蓝玻'],'frame',.057,.0,.119,199+f,True)
    if f:b.block(0,-.166,z+.827,w-.249,.448,.136,'上檐淡米')
    for u in np.linspace(-w*.5+.521,w*.5-.521,15):
     b.block(u,-.113,z-.011,(.624 if not f else .151),(.512 if not f else .227),h+.022,'翼墙瓷砖')
     if f and f<5 and (y>0 or abs(u-12.683)>11.36) and r.random()<.72:
      conditioner(b,u+.729,-.312,z+.113,1.,'h1mat',1)
   for j in range(1,6):b.block(0,-.211,j*h+1.262,w+.105,.377,.112,'上檐淡米')
  else:
   b.block(0,-.08,.201,w-.049,.237,H-.179,'广场面砖')
   if x<0.:
    ribbon(b,-.63,-.191,.843,10.918,17.55,7,0,'低铁蓝玻','frame',.108,.0,.126,61,False)
    for m0 in range(1,5):b.block(-.63,-.329,.586+3.56*m0,10.973,.136,.174,'alpine2')
    for j in [-1,1]:
     b.cyl(-.63+j*5.669,-.482,.036,.326,18.108,'上檐淡米',12)
    for m0 in (1,3):
     z=.433+h*m0
     b.block(1.652,-1.11,z,2.86,2.163,.269,'sdark')
     for sg in [-1,1]:b.block(1.652+sg*1.432,-1.084,z,.079,2.147,1.199,'sdark')
     for i in range(5):b.block(1.652,-2.098,z+.251*i+.168,2.929,.123,.096,'frame')
    b.block(-.713,-.671,18.212,14.784,1.773,1.116,'广场面砖')
   for f in [5]:ribbon(b,.0,-.179,h*f+1.652,w-.964,1.737,15,0,'skyPane2','frame',.06,.0,.112,119,False)
  place(b,idx,x,y,0.,a)
 elem(k,b,q,'横向窗带与西侧门',6,haiuref,'逐层压入连续窗带、玻璃转角和两座挑台，按墙面布置室外机')
 b=Mesh()
 for x,y,w,a in urban.loops(orient(wing,1)):
  if y<4.61:continue
  st=len(b.v)
  ribbon(b,0,-.082,.921,w-1.344,4.042,max(8,round(w/1.244)),0,'低铁蓝玻','frame',.094,.614,.124,341)
  ribbon(b,0,-.076,7.324,w-1.344,2.496,max(8,round(w/1.024)),0,'低铁蓝玻','frame',.076,.613,.116,821)
  for xx in np.linspace(-w/2+1.417,w/2-1.417,6):b.block(xx,-.287,.047,.736,.723,5.129,'上檐淡米')
  place(b,st,x,y,0.,a)
 # Outer suspended rectangular screen with openings, not signage glazing.
 sx=20.177;sy=-19.478;st=len(b.v)
 panel=box(-10.276,6.714,10.276,18.954)-box(-8.825,8.474,5.484,10.827)-box(.678,11.71,1.854,14.948)
 solid_xz(b,panel,-1.26,1.216,'alpine')
 b.block(.0,-.717,6.48,20.721,1.536,.389,'alpine2')
 for j in range(1,8):
  z=6.714+j*1.53
  for line in lines(panel.intersection(LineString([(-10.276,z),(10.276,z)]))):
   x0,_,x1,_=line.bounds
   b.block((x0+x1)*.5,-1.263,z,x1-x0,.021,.023,'lace')
 for j in range(1,11):
  xx=-10.276+20.552*j/11
  for line in lines(panel.intersection(LineString([(xx,6.714),(xx,18.954)]))):
   _,z0,_,z1=line.bounds
   b.block(xx,-1.263,z0,.023,.024,z1-z0,'lace')
 ribbon(b,0.,-.487,.631,11.523,3.824,10,0,'低铁蓝玻','silver',.081,.756,.123,48,False)
 console(b,16.351,4.178,4.591,'alpine',4,False)
 for i in range(5):b.block(0,-2.221-i*.383,-1.51,17.414,4.632,2.166-i*.153,'stone',top='pavers')
 place(b,st,sx,sy,0.,0.)
 elem(k,b,q,'白色悬屏与入口',6,haiuref,'切出白色外挂墙上的横窗和窄洞，补低翼两层高窗、石阶与雨篷')


def houxing():
 k='R19045796';q,pgs=local(k,.01046);h=3.85;H=6*h+.437
 ref='https://sche.dlut.edu.cn/info/1384/38600.htm'
 start(k,q,H,161.,'HOUXING AND HOUBANG',-68.)
 b=Mesh();r=Random(38531)
 for j,p in enumerate(pgs):
  body(b,q,p,H,'教学预制板','zinc')
  drip(b,p,H,'上檐淡米',.988,.266)
  if not j:
   for x in (-42.36,-1.011,42.38):
    b.block(x,-24.137,H-.014,12.328,7.554,2.31,'翼墙瓷砖',top='slate')
    b.block(x,-24.137,H+2.28,12.67,7.849,.178,'tin',top='slate')
    grille(b,x,-27.983,H+.584,5.353,1.163,bg='sdark')
   for x in [-30.65,-15.991,12.028,29.376]:machine(b,x,-19.294,H,5)
   for y in [-6.836,12.368,25.286]:machine(b,45.99,y,H,5,pi*.5)
   for u0 in (-.238,.238):
    b.tube((-36.89,-15.+u0,H+.311),(44.,-15.+u0,H+.311),.12,'pewter',7)
    b.tube((44.,-15.+u0,H+.311),(44.,31.134,H+.311),.12,'pewter',7)
   for x0 in np.arange(-36.,44.,5.476):b.block(x0,-15.,H-.017,.235,1.027,.273,'基座暖灰')
   for y0 in np.arange(-14.73,31.,5.16):b.block(44.,y0,H-.017,.216,.321,.252,'基座暖灰')
  if j==1:machine(b,-27.,20.,H,6)
  if j==2:machine(b,-7.001,30.,H,4)
 elem(k,b,q,'错位庭院与机房',6,skyref,'保留三段独立轮廓和开口内院，核对六层体量与屋顶排风管')
 b=Mesh()
 for ii,p in enumerate(pgs):
  for x,y,w,a in urban.loops(p):
   if w<2.437:continue
   main=w>100. and y<-26.
   st=len(b.v)
   count0=max(1,round((w-.985)/3.998))
   pitch=(w-.985)/count0
   if pitch<1.38:continue
   for j in range(count0):
    u=(j-(count0-1)*.5)*pitch
    if main and abs(u)<11.:continue
    feature=main and abs(abs(u)-39.33)<3.767
    for lv in range(6):
     z=.277+h*lv
     ww=pitch*(.647 if lv!=5 else .609)
     if lv<1 and j%4==1:ww*=.887
     ribbon(b,u,-.084,z+.733,ww,2.382,2,0,['skyPane1','skyPane2','skyPane3','skyPane6','skyPane4'],'aluframe',.078,.719,.176,r.randrange(53))
     b.block(u,-.191,z+.619,ww+.316,.446,.123,'上檐淡米')
     if lv and lv<5 and j%3 in (0,1) and w>10 and r.random()<.713:conditioner(b,u+.326,-.285,z-.182,1.,'h1mat',0)
    if j%2==0 or main:
     b.block(u-pitch*.5,-.212,.189,.486,.628,H-.064,'上檐淡米')
    if feature:
     b.block(u,-.41,H+.021,pitch+.429,1.223,.781,'上檐淡米')
   for lv in [1,5,6]:b.block(0,-.129,h*lv+.237,w+.228,.449,.239,'上檐淡米')
   place(b,st,x,y,0.,a)
 elem(k,b,q,'暖色墙身和浅色竖肋',6,'https://sche.dlut.edu.cn/info/1384/29870.htm','以学院合影中的瓷砖墙、深色玻璃和白框为参照，调整开间与空调外机')
 b=Mesh();st=len(b.v)
 b.block(.0,-1.371,.126,21.461,2.974,H+3.63,'教学预制板',top='slate')
 for side in (-1,1):
  b.block(9.901*side,-3.412,.273,1.748,1.166,H+2.957,'教学预制板')
  b.block(9.901*side,-3.478,H+3.123,2.035,1.467,.591,'上檐淡米')
  for j in range(5):
   zz=2.617+j*4.274
   ribbon(b,side*7.789,-2.956,zz,1.524,2.617,1,0,'skyPane2','aluframe',.081,.721,.144,j,False)
 archpg=arched(0.,9.421,11.956,14.949,3.815)
 solid_xz(b,archpg,-3.101,.426,'低铁蓝玻')
 fanarch(b,0.,-3.525,9.421,11.956,14.949,3.815,'广场面砖',2,.211,.733,.278,True,65)
 radius,c,_=arcparams(11.956,24.37,3.815)
 for u in np.arange(-5.5,5.7,1.221):
  top=c+sqrt(radius**2-u**2)
  b.block(u,-3.228,9.465,.121,.307,top-9.459,'silk')
 for j,zz in enumerate(np.arange(9.42,24.,1.744)):
  half=5.986 if zz<20.545 else sqrt(radius**2-(zz-c)**2)
  b.block(0,-3.251,zz,2*half,.462,.472 if j%2==0 else .104,'上檐淡米')
 b.block(.0,-1.687,H+3.441,22.18,3.636,.534,'上檐淡米',top='pewter')
 ribbon(b,0,-2.983,3.277,11.529,4.33,12,0,'skyPane2','aluframe',.093,.713,.142,162,False)
 for j in [-1,1]:
  b.block(j*5.335,-4.876,3.173,.98,1.01,5.596,'教学预制板')
  for i in range(3):b.block(j*5.335,-5.411,5.461+.521*i,.538,.118,.433,'gold')
  b.block(j*5.335,-5.466,7.391,.224,.446,.697,'warmstrip')
  b.block(j*7.714,-5.572,1.487,2.018,5.823,2.611,'教学预制板')
 b.block(0,-4.643,8.579,17.943,4.126,.713,'上檐淡米',top='slate')
 b.block(0,-5.293,-1.046,17.427,5.381,4.337,'基座暖灰',top='pavers')
 for j in range(20):
  b.block(0.,-8.1-.338*j,-2.217,17.739,.356,5.508-.159*j,'基座暖灰',top='pavers')
 for x0 in (-5.418,5.418):
  for j in range(0,20,4):b.cyl(x0,-8.1-.338*j,3.222-.159*j,.041,1.014,'tin',8)
  b.tube((x0,-8.1,4.221),(x0,-14.539,1.199),.052,'silver',8)
 place(b,st,-4.761,-31.733,.0,0.)
 elem(k,b,q,'中央弧窗与台阶',6,ref,'用航拍和学院正门合影复核拱形高窗、双柱挑篷和上行石阶')
def archive():
 k='1381605738';q,(p,)=local(k,1.56948);h=4.216;H=h*3+.481
 start(k,q,H,84.,'THE UNIVERSITY ARCHIVES',-139.,-24.71,.0)
 b=Mesh();body(b,q,p,H,'校史砂岩','slate')
 drip(b,p,H,'校史砂岩',.631)
 sty=replace(urban.order(k,bldg[k][0],bldg[k][1]),floors=3,storey=h,finish='校史砂岩',frame='frame',sill='基座暖灰',entrance=False,pitch=3.834,width=.48,window=.597)
 urban.skin(b,p,q,sty,Random(93),1,lambda x,y,w,a,j:(y>10 and x<0))
 elem(k,b,q,'馆舍与折墙',3,history,'沿旧建筑折角搭建馆舍，调整门前突出部和三层暖灰色石材')
 b=Mesh();st=len(b.v)
 b.block(0,-.161,.186,13.611,.587,15.232,'校史砂岩')
 b.block(0,-.395,15.218,14.319,1.024,.409,'粗麻石',top='slate')
 b.block(0,-.493,13.828,13.872,.691,.152,'翼墙瓷砖')
 for z in [2.98,6.218,9.312,12.319]:b.block(.0,-.451,z,13.656,.104,.05,'收口石')
 for s0 in [-1,1]:
  b.block(s0*4.819,-.456,.148,.441,.371,13.589,'教学预制板')
  b.block(s0*4.113,-.611,2.357,.677,.077,.733,'gold')
 ribbon(b,0,-.482,5.13,6.019,8.098,6,0,['skyPane10','skyPane5','skyPane9'],'windowwhite',.071,.0,.084,84,False)
 for i in range(1,6):
  z=5.11+1.354*i
  for j in (-.262,.0):b.block(.0,-.664,z+j,6.036,.109,.074,'windowwhite')
 ribbon(b,.0,-.489,.992,6.53,3.047,8,0,'inset','校史馆门',.158,.707,.286,17,False)
 for j in [-1,1]:
  for u in (.131,1.495,1.77,3.147):b.cyl(j*u,-.866,1.815,.022,.65,'gold',8)
 b.block(.0,-1.627,4.013,9.763,2.661,.361,'粗麻石',top='pavers')
 for z in (4.373,5.102):b.block(0,-2.844,z,9.652,.277,.156,'教学预制板')
 for x in np.linspace(-4.712,4.712,7):b.block(x,-2.857,4.394,.251,.296,.842,'粗麻石')
 for i in range(-5,6):
  xx=.788*i
  b.block(xx,-2.856,4.766,.075,.237,.248,'教学预制板')
  b.block(xx,-2.863,4.704,.643,.251,.069,'教学预制板')
 arch.sign(b,'校 史 馆',0.,-.541,14.513,5.073,.856,'silver',.143)
 b.block(0,-1.912,-.627,12.337,3.437,1.616,'粗麻石',top='pavers')
 # Determine real bottom elevation at the western staircase toe.
 cx=-25.116;cy=12.457
 toe=soil.floor(*q.xy(cx,cy+8.163))-q.z
 steps=max(7,round((.991-toe)/.153));rise=(.991-toe)/steps
 for j in range(steps):b.block(0,-3.797-.341*j,min(-2.14,toe-.63),11.96,.362,.99-j*rise-min(-2.14,toe-.63),'基座暖灰',top='pavers')
 place(b,st,cx,cy,0.,pi)
 elem(k,b,q,'档案馆正门',3,history,'按正面近照恢复校史馆金属字、通高细窗、石栏和西侧门阶')
def offshore():
 k='1381605735';q,(p,)=local(k,.03549);H=20.327
 start(k,q,H,147.,'DEEP SEA ENGINEERING',-59.)
 b=Mesh();body(b,q,p,H,'duskBrick','深海屋面')
 drip(b,p,H,'口沿',.794,.123)
 r=Random(156)
 for x,y,w,a in urban.loops(p):
  st=len(b.v)
  for zz in [1.527,7.238,14.311]:
   ribbon(b,0,-.176,zz,w-1.354,2.399,round(w/1.369),0,['skyPane2','低铁蓝玻','skyPane5'],'frame',.073,.67,.14,131,False)
   b.block(0,-.239,zz-.148,w+.417,.714,.251,'基座暖灰')
  for xx in np.linspace(-w*.5+.108,w*.5-.108,round(w/6.629)+1):
   b.block(xx,-.177,.138,.741,.613,H-.059,'duskBrick')
  b.block(0,-.289,H-1.481,w+.289,.806,1.587,'普蓝折板')
  place(b,st,x,y,0.,a)
 elem(k,b,q,'地上三层',3,deepref,'落实三层实验大厅及深色长窗，分开外装完成状态和设备调试状态')
 b=Mesh();ridge(b,0.,0.,H+.169,63.733,94.748,'深海屋面',1.672,.627)
 # Roof seams perpendicular to the ridge with a broad folded cap.
 for sg in [-1.,1.]:
  b.beam((-31.916,sg*.299,H+1.827),(31.916,sg*.299,H+1.827),.61,'alpine2',.112)
  for x in np.arange(-31.22,31.116,1.253):
   b.beam((x,sg*.302,H+1.863),(x,sg*47.3,H+.199),.093,'口沿',.087)
  for i in range(7):
   t=47.14-7.212*i
   z=H+1.868-1.672*t/47.374
   for x in [-27.038,27.038]:b.block(x,t*sg,z-.084,1.926,1.947,.274,'深海屋面',top='口沿')
 elem(k,b,q,'压型金属屋面',3,deepref,'按十一月现场照片换成完工的深色金属屋面，补屋脊和竖向折边',extra={'节点日期':'2026年11月简报，屋面和装修完成'})
def finish():
 hexagon();houmin();haiyu();houxing();archive();offshore()


def zf():
 k='1381605716'
 q,(p,)=local(k,-.19755)
 src='https://news.dlut.edu.cn/info/1261/88754.htm'
 start(k,q,33.238,169.,'ZHIFANG',-49.)
 # The school lists ten storeys. Visible elevation bands at the south
 # are paired, with a large two-storey podium. Keep ten actual courses of
 # glazing, making every second spandrel and the podium deeper.
 H0=7.928;dh=3.533;H=H0+8*dh+.358
 b=Mesh()
 body(b,q,p,H,'campusBrick','tar')
 drip(b,p,H,'campusBrick',1.174)
 for sg in [-1,1]:
  for t in np.arange(-39.,41.,5.437):
   for x,y in [(t,sg*41.465),(sg*42.213,t)]:
    b.block(x,y,H,3.479,3.241,.234,'基座暖灰',top='zinc')
    b.block(x,y,H+.22,3.461,3.119,.079,'上檐淡米')
  machine(b,sg*41.627,-18.874,H,6,pi*.5)
  machine(b,sg*42.018,13.225,H,6,pi*.5)
  b.block(sg*10.45,41.428,H,6.914,9.016,2.432,'campusBrick',top='pewter')
  grille(b,sg*10.45,36.865,H+.37,4.912,1.356,bg='frame')
 elem(k,b,q,'环形院墙和屋顶机组',10,src,'按机械学院口字形院落保留内庭，计入校方资料中的十层',WEST,{'层高说明':'校方资料为十层。上下部楼层对应与屋面构件按照片估计。'})
 b=Mesh();r=Random(38161)
 for x,y,w,a in urban.loops(p):
  st=len(b.v)
  if w<3:continue
  outer=w>79;front=outer and y<-45
  nn=2*round((w-1.42)/4.12);step=(w-1.38)/nn
  for j in range(nn):
   xx=(j-(nn-1)*.5)*step
   for lv in range(8):
    z=H0+.283+dh*lv
    h=dh-.944 if lv%2==0 else dh-.549
    urban.lightbay(b,r,xx,z+.049,step*.562,h,'frame','frame',.154,'new',1)
    if lv%2==0:
     b.block(xx,-.047,z+h+.075,step*.562,.141,.766,'alpine2')
   if j%2==0:
    u=xx+step*.5
    if abs(u)<10.234 and front:continue
    frame=abs(u)<w*.317 and not outer or abs(u)<w*.384 and outer
    if frame:
     ribbon(b,u,-.102,.566,1.59*step,H0-.995,3,0,'skyPane4','frame',.068,.615,.117,79+j)
     for z0 in (2.367,4.44,5.261,6.427):b.block(u,-.239,z0,step*1.618,.168,.081,'frame')
    else:
     for sg in [-1,1]:
      for lev in [0,1]:urban.lightbay(b,r,u+sg*step*.5,.918+lev*3.859,step*.551,2.939,'frame','frame',.153,'new',1)
  place(b,st,x,y,.0,a)
 elem(k,b,q,'成对竖窗和双层通高窗',10,'https://me.dlut.edu.cn/info/1058/14916.htm','按学院合影分出底层高窗和成对竖窗，加入玻璃之间的银色窗槛墙',WEST)
 b=Mesh();st=len(b.v)
 b.block(0,-.163,.028,22.184,.438,8.129,'campusBrick')
 ribbon(b,.0,-.526,1.187,19.82,6.414,18,0,'低铁蓝玻','aluframe',.102,.46,.148,110,False)
 for sg in [-1,1]:
  b.block(sg*10.19,-1.74,.234,.914,3.994,5.172,'campusBrick')
  b.block(sg*9.73,-3.871,1.011,.167,.331,4.621,'tin')
 b.block(0,-2.21,5.057,22.118,4.766,.385,'tin',top='slate')
 for j in range(9):b.block(0,-3.447-j*.364,-1.737,23.739,7.322,2.912-.135*j,'stone',top='pavers')
 place(b,st,0,-50.442,0.,0.)
 elem(k,b,q,'南向门廊',10,brackets,'校正通廊进深、外露柱和入口台阶',WEST)
 b=Mesh()
 import hardscape,arbor
 hardscape.exclude(q,box(-24.621,-24.433,24.621,24.433))
 # Matched to the several curved rows of seats on the graduation photographs.
 # The rings descend to the court centre without cutting through the base TIN.
 b.cyl(0.,0.,-.813,17.845,.906,'pavers',96)
 for j in range(6):
  a=8.964+j*1.168
  ring=Point(.0,.0).buffer(a+1.169,quad_segs=32)-Point(.0,.0).buffer(a,quad_segs=32)
  b.extrude(ring,-.243,.336+j*.151,'stone',top='pavers')
  ribbon0=Point(0.,0.).buffer(a+.061,quad_segs=32)-Point(0.,0.).buffer(a,quad_segs=32)
  b.extrude(ribbon0,.091+j*.151,.009,'基座暖灰')
 b.cyl(.0,.0,.092,.767,.038,'pewter',24)
 # Outer apron and ramped access breaks meet peripheral grade.
 for j in range(5):
  a=15.965+j*.449
  ring=Point(0,0).buffer(a+.453,quad_segs=32)-Point(0,0).buffer(a,quad_segs=32)
  b.extrude(ring,-.461,.551+(4-j)*.151,'stone',top='pavers')
 for i in range(44):
  theta=tau*i/44
  b.block(18.637*cos(theta),18.637*sin(theta),-.313,1.356,1.254,.389,'基座暖灰',theta,top='pavers')
 ring=Point(.0,.0).buffer(25.635,quad_segs=48)-Point(.0,.0).buffer(23.319,quad_segs=48)
 b.extrude(ring,-.13,.173,'stone',top='slate')
 for dia in [23.51,25.467]:
  lip=Point(.0,.0).buffer(dia,quad_segs=48)-Point(.0,.0).buffer(dia-.093,quad_segs=48)
  b.extrude(lip,.039,.012,'curb')
 for theta in [-1.24,.441,1.476,3.469]:
  for j in range(5):
   t=17.373+j*.351
   b.block(t*cos(theta),t*sin(theta),-.184,.38,2.706,.76-j*.117,'基座暖灰',theta,top='pavers')
 for j in range(16):
  theta=tau*j/16+.038
  if j%4==0:continue
  u,v=21.545*cos(theta),21.545*sin(theta)
  hh=r.uniform(5.23,8.28)
  arbor.grow(*q.xyz(u,v,-.021),'ginkgo',hh,hh*.556,r.randrange(79587),WEST+'/知方楼/环形庭树',r.random()*tau,0,j%3)
  b.extrude(Point(u,v).buffer(.921,quad_segs=9),-.197,.244,'stone','土'if '土'in mats else 'moss')
 elem(k,b,q,'庭院同心石阶',10,'https://me.dlut.edu.cn/info/1063/5597.htm','对照毕业典礼俯拍，补环形台阶、外圈齿状石块、步道和树池',WEST)
def zy():
 k='Z09';q,(pg,)=local(k,-.212,(-684.,-106.))
 ref='https://iac.dlut.edu.cn/info/1017/2849.htm'
 start(k,q,24.98,176.,'ZHIYUAN',-53.)
 n=6;H=24.27
 # The clipped courtyard, the short east entrance under the canopy,
 # and the red south range follow the school location map.
 b=Mesh()
 for p in (pg,):
  body(b,q,p,H,'duskBrick','zinc')
  drip(b,p,H,'duskBrick',.886)
 for x in (-47.,-25.,.0,35.):
  machine(b,x,-33.41,H,6)
 for x in (-38.,-12.,16.):
  machine(b,x,30.174,H,6)
 b.block(-56.,4.139,H,9.143,16.057,2.612,'duskBrick',top='slate')
 for y0 in (-39.,34.):
  for x in np.arange(-54.,36.,5.734):
   b.block(x,y0,H,.228,1.065,.387,'stone')
  for dy in (-.267,.267):b.tube((-54.,y0+dy,H+.406),(32.,y0+dy,H+.406),.135,'aluframe',8)
 elem(k,b,q,'六层院落',6,ref,'核对校内楼宇图里知远楼的内院、南翼和东侧通道',WEST)
 b=Mesh();r=Random(64815)
 for x,y,w,a in urban.loops(pg):
  if w<1.733:continue
  nc=max(1,round((w-1.03)/3.622));p=(w-1.03)/nc
  if p<1.241:continue
  st=len(b.v)
  for j in range(nc):
   u=(j-(nc-1)*.5)*p
   for m in range(n):
    z=.248+m*3.968
    if x>35 and w<23 and m==0 and abs(u)<4.17:continue
    urban.lightbay(b,r,u,z+.677,p*.637,2.695,'frame','sdark',.216,'new',1)
    if j%4==0:b.block(u-p*.5,-.09,z,.427,.418,4.04,'duskBrick')
    if x>35. and w<26.:b.block(u-p*.421,-.176,z,.391,.935,3.997,'duskBrick')
  if x>35 and w<23. and w>=9.:
   urban.entrancebay(b,r,7.136,4.021,urban.order(k,bldg[k][0],bldg[k][1]),0.,1)
  place(b,st,x,y,0.,a)
 elem(k,b,q,'开间、门廊和窗套',6,ref,'用红砖立面组织窗套和深窗，单独处理较窄的侧墙',WEST)
 b=Mesh()
 for u in [-11.264,-7.347,7.347,11.264]:
  b.block(u,-2.161,.226,.692,4.718,7.817,'greytiles5')
 b.block(0,-2.158,7.941,23.474,4.817,1.826,'greytiles2',top='stonecold')
 for sg in (-1,1):
  b.block(11.518*sg,-2.381,.188,.845,4.906,9.631,'greytiles6')
 ribbon(b,0,-.822,.732,20.672,7.217,14,0,'低铁蓝玻','tin',.103,.435,.191,45,False)
 arch.sign(b,'材料科学与工程学院',0,-4.592,9.147,12.61,.837,'frame',.123)
 tight_text(b,'SCHOOL OF MATERIALS SCIENCE AND ENGINEERING',0,-4.592,8.378,12.527,.299,'frame',.078)
 for j in range(5):b.block(0,-2.611-.372*j,-1.28,23.67,5.863,2.031-j*.151,'基座暖灰',top='pavers')
 place(b,0,39.,-.981,0.,pi/2)
 elem(k,b,q,'材料学院石门',6,'https://news.dlut.edu.cn/info/1022/131405.htm','依落成现场照片补浅灰色入口、正面横梁和院名字样',WEST)
def west():
 zf();zy()

