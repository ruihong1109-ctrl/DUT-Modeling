"""South forecourt. The name wall and Science Park are two independent structures.
Tower: hotel (12 floors) with eight bays, a glazed core and a projecting open soffit.
Low block: office wing (5 floors). Height/spacing inferred from the photo sets.
"""
from font_paths import font_path
from facadekit import *
import urban,soil
key='219032067'
tower=Frame(649.72,-686.837,ground(key),.01574)
gate=Frame(615.73,-772.221,-5.145,.0125)
sp=AXIS+'/南门 · 科技园大厦'
def palette_tower():
 if 'innBlue0'in mats:return
 for i,c in enumerate('1e4875 345e87 366397 335a8a 2d5986 244772 3a5e83 325581 2d567e'.split()):
  material('innBlue'+str(i),c,.143,.412,0,.084,1.552,.003,True)
 for i,c in enumerate('c9c3bd cbc5c0 c5bfb9 c6bfb6 c7c1ba c9c2b9 c3bfb9 cac5be'.split()):
  material('conference'+str(i),c,.516,.042,0,.064,2.676,.002)
 for i,c in enumerate('984120 8f3020 e45738 c7412e ecd58c'.split()):
  material('weave'+str(i),c,.542,.05,0,.14,22,.003)
 material('innGap','857c74',.46,.078,.0,.118,5.81,.004)
def send(b,label,note,bevel=0,sub='宾馆区'):
 tower.put(b,label,sp+'/'+sub,info=info(key,'2003 · 宾馆区十二层、办公区五层。层高和窗格按影像拟合。'),bevel=bevel)
 rec.take(note,5)
def blue(b,x,y,a,w,z,bays,rows,h,rng,frame='anthracite',inset=.0):
 st=len(b.v)
 b.block(0,.107,z,w,.265,rows*h,frame)
 for i in range(bays):
  u=-w*.5+(i+.5)*w/bays
  for f in range(rows):
   m='innBlue'+str(rng.choice([1,4,5,6,7,8,8,4,2]))
   b.block(u,-.031-inset,z+f*h+.025,w/bays-.049,.041+2*inset,h-.051,m)
  b.block(u-w/bays/2,-.05,z,.036,.144,rows*h,frame)
 for f in range(1,rows):b.block(0,-.055,z+f*h-.016,w,.078,.032,frame)
 place(b,st,x,y,0,a)
def overhang(b,x,y,w,d,z,m='aluframe',spaced=False):
 if not spaced:b.block(x,y,z,w-.18,d-.18,.466,'palealum')
 else:
  for side in [-1,1]:b.block(x+side*(w*.5-.359),y,z,.432,d-.25,.592,m)
  n=max(4,round(d/.842))
  for i in range(n):
   v=y+(i-(n-1)*.5)*d/n
   b.block(x,v,z+.125,w-.135,.417,.315,'curtainwhite')
  b.block(x,y,z+.23,w,d,.077,'white')
 for i in range(4):
  L=w if i%2==0 else d
  dd=(d if i%2==0 else w)*.5
  n=round(L/1.354)
  for j in range(n):
   a=i*pi*.5
   p,q=move2(x,y,a,(j-(n-1)*.5)*L/n,.1-dd)
   b.block(p,q,z-.014,L/n-.014,.223,.628,'whitesilver'+str((i+n+j*3)%8),a)
  p,q=move2(x,y,i*pi*.5,0,.12-dd)
  b.block(p,q,z+.613,L,.32,.085,'highsteel',i*pi*.5)
  b.block(p,q,z-.132,L,.112,.119,'midgrey',i*pi*.5)
def squarebay(b,x,z,r,back=False):
 # Deep jamb and sill courses leave the glazing recessed 19 cm from the stone face.
 fr='aluframe';w=1.942;h=1.978
 b.block(x,-.109,z-.051,w+.148,.268,h+.128,'inset')
 b.block(x,-.257,z-.001,w,.113,h+.01,'anodized')
 b.block(x,-.314,z+.04,w-.083,.023,h-.096,'tallglass'+str(r.choice([0,1,2,3,5,6,6,8])))
 for u in [-.926,.172,.926]:b.block(x+u,-.343,z,.044,.069,h,fr)
 b.block(x,-.34,z+1.552,w,.072,.037,fr)
 # Curtains occasionally partly drawn behind the panes.
 if r.random()<.562:
  sd=r.choice([-1,1]);wid=r.uniform(.127,.516)
  b.block(x+sd*(.921-wid*.5),-.329,z+.053,wid,.011,1.44,'curtain'+str(r.choice([4,5,9,12,15])))
 b.block(x,-.386,z-.104,w+.202,.483,.146,'highsteel')
 for i in (-1,1):b.block(x+i*(w/2+.058),-.264,z-.04,.091,.531,h+.14,'conference'+str(r.randrange(8)))
def hotelwalls(b,x,y,a,r,back=False):
 st=len(b.v);n=8;pitch=4.067;fz=3.514;z0=3.243;cx=6.068
 # Nine visible courses of windows above the low plinth. Each is subdivided into stone joints.
 for f in range(10):
  for k in range(n):
   u=cx+(k-(n-1)*.5)*pitch
   z=z0+f*fz
   def block(dx,dz,w,h):b.block(u+dx,-.279,z+dz,w-.021,.504,h-.024,'conference'+str(r.randrange(8)))
   block(0,.0,pitch,.742);block(0,2.799,pitch,.715)
   for sd in (-1,1):block(sd*1.5335,.742,1.,2.057)
   squarebay(b,u,z+.785,r,back)
   if k and f!=9:
    for dx in [-.137,.125]:b.block(u-pitch/2+dx,-.551,z-.072,.142,.098,.151,'inox')
 for sd in (-1,1):
  b.block(cx+sd*(pitch*4+.515),-.235,z0,.926,.713,fz*10,'conference1')
  b.block(cx+sd*(pitch*4+.893),-.535,z0,.079,.178,fz*10,'stonecold')
 b.block(cx,-.055,z0+10*fz,34.451,1.2,.391,'aluframe')
 blue(b,cx,-.017,0,32.36,z0+10*fz+.32,24,2,1.231,r)
 for k in range(9):b.block(cx+(k-4)*4.067,-.418,38.621,.528,.971,2.684,'aluframe')
 place(b,st,x,y,0,a)
def towerhotel():
 q=tower;r=Random(63082);b=Mesh()
 rec.chapter('南门后的科技园','SCIENCE PARK',q.xyz(-22,9,16.87),185,21,-102,36,19,.43)
 # Floor footprints reference the surveyed outline. The tower and podium share a plinth.
 g=bldg[key][0];gf=affinity.rotate(affinity.translate(g,-q.x,-q.y),-q.a,(0.,0.),use_radians=True)
 b.extrude(gf,-1.431,1.994,'stonecold','grey')
 b.block(4.72,11.01,.49,48.881,21.976,2.904,'paneljoint',top='tar')
 b.block(4.719,11.01,3.21,48.876,21.966,37.925,'innGap',top='roof')
 b.block(-14.749,9.279,.34,10.101,17.297,46.516,'conference2',top='roof')
 send(b,'宾馆 · 核心筒和裙房','从南门后方放样科技园，升起十二层宾馆和西北侧楼梯间')
 for rear in [0,1]:
  b=Mesh()
  if rear:hotelwalls(b,11.21,22.006,pi,r,True)
  else:hotelwalls(b,0,0,0,r)
  send(b,'宾馆 · '+('背面'if rear else '南立面')+'成组方窗','沿每层八开间布置凹窗，逐块拼接石板和窗下滴水')
 b=Mesh()
 blue(b,-14.603,-.002,0,10.516,.419,7,36,1.283,r)
 blue(b,26.243,-.009,0,5.887,.47,4,32,1.271,r)
 blue(b,-15.815,22.011,pi,7.813,.419,6,32,1.273,r)
 blue(b,25.896,22.011,pi,6.626,.467,5,32,1.269,r)
 for sd in (-1,1):
  x=29.192 if sd>0 else -19.815;a=sd*pi*.5
  st=len(b.v)
  b.block(0,-.141,.231,21.897,.355,41.039,'conference6')
  for i in [-1,1]:
   dx=8.932*i
   blue(b,dx,-.327,0,3.982,3.341,3,29,1.297,r)
   b.block(6.399*i,-.434,3.231,.49,.467,37.941,'aluframe')
  for j in range(10):
   for i in range(4):
    t=len(b.v);squarebay(b,(i-1.5)*3.038,4.071+3.514*j,r)
    place(b,t,0,-.267,0)
   b.block(0,-.385,3.411+3.514*j,12.361,.14,.071,'palealum')
  if sd<0:
   b.block(-1.571,-.113,39.67,14.44,.61,7.083,'curtainwhite')
   blue(b,-.922,-.434,0,12.83,43.059,8,2,1.751,r)
   b.block(-1.311,-.657,42.791,14.12,1.902,.279,'highsteel')
  place(b,st,x,11.013,0,a)
 for j in range(5):
  b.block(-9.53,-.769,42.256+j*.976,.89,1.499,.138,'highsteel')
 send(b,'宾馆 · 蓝玻璃幕墙和白色挑板','按塔楼照片还原蓝色玻璃楼梯间、短遮阳板和侧翼窗列')
 b=Mesh()
 # Alternating exposed cross-beams within the projecting silver soffit.
 overhang(b,7.473,10.665,44.694,25.212,41.179)
 overhang(b,-15.084,9.591,14.889,22.171,46.684,spaced=True)
 b.block(-8.526,1.077,45.27,.591,4.352,6.953,'palealum')
 b.block(-8.542,1.064,52.17,.706,4.423,.187,'highsteel')
 for j in range(2):
  b.beam((-8.68,1.235+j*.79,51.747),(-10.363,1.235+j*.79,47.322),.153,'aluframe')
 b.cyl(-9.516,1.118,47.226,.084,9.478,'silver',10,.029)
 b.cyl(-9.516,1.118,47.177,.216,1.422,'inox')
 for j in range(3):
  for i in range(4):
   x=-4.121+6.205*i;y=5.404+5.171*j
   b.block(x,y,41.516,4.77,3.012,.456,'aluframe')
   b.block(x,y,41.964,4.518,2.971,1.437,'palealum')
   for d in [-1,1]:
    b.cyl(x+d*1.024,y,43.398,.901,.061,'frame',24)
    for rr in np.arange(.105,.9,.139):b.rail([(*xy,43.48)for xy in circle(x+d*1.024,y,rr,18)],.011,'silver',5,True)
 send(b,'宾馆 · 双层飞檐和机房','加装两组银灰色挑檐，核对格栅下口和避雷针相对高度')

def office():
 b=Mesh();r=Random(2381)
 outer=Polygon([(-105.39,24.78),(-78.985,24.79),(-78.985,12.267),(-43.106,12.267),(-43.106,-5.674),(-86.799,-5.674),(-105.935,19.871)])
 b.extrude(outer,.47,19.114,'conference0','zinc')
 b.extrude(outer.buffer(.503,join_style=2),19.366,.618,'curtainwhite','roof')
 b.block(-30.911,19.008,.395,22.235,49.462,13.16,'conference3',top='roof')
 b.block(-30.94,24.442,13.441,22.814,39.602,.392,'aluframe',top='zinc')
 b.block(-30.911,3.69,12.196,22.235,18.957,1.766,'midgrey',top='aluframe')
 overhang(b,-31.156,1.683,23.114,15.953,13.863)
 b.block(-8.621,-2.221,.392,22.259,6.937,13.638,'aluframe',top='roof')
 for sd in [-1,1]:
  x=-30.91+sd*11.13
  facade(b,x,29.271,.86,26.645,7,3,4.116,2.443,2.181,sd*pi*.5,'aluframe',2,col=True)
 facade(b,-30.91,43.821,.86,21.083,6,3,4.116,2.343,2.312,pi,'aluframe',2,col=True)
 # End bay visible on the left. The upper band has a finer spacing than the punched openings.
 for k,(p,q) in enumerate(zip(outer.exterior.coords,list(outer.exterior.coords)[1:])):
  x,y=mid(p,q);a=atan2(p[1]-q[1],p[0]-q[0]);width=dist(p,q)
  if k==3:continue
  n=max(1,round(width/4.25))
  facade(b,x,y,.631,width-.53,n,4,3.826,1.982,2.005,a,'aluframe',2)
  st=len(b.v)
  for i in range(3):
   z=4.44+3.806*i
   b.block(0,-.035,z,width,.146,.086,'grey')
  b.block(0,-.037,15.861,width+.184,.43,.439,'aluframe')
  blue(b,0,-.038,0,width-.336,16.323,n*3,2,1.259,r)
  for i in range(n+1):
   b.block((i-n*.5)*((width-.34)/n),-.182,16.223,.428,.476,3.325,'aluframe')
  b.block(0,-.193,18.885,width,.642,.447,'curtainwhite')
  place(b,st,x,y,0,a)
 b.block(-49.525,.781,19.613,11.184,9.935,4.363,'aluframe')
 blue(b,-49.51,-4.187,0,9.429,20.206,6,1,3.13,r)
 overhang(b,-49.525,.78,12.128,11.369,23.892)
 for i in range(12):
  z=-(i-5.5)*1.004-49.525
  b.beam((z,-4.903,23.953),(z,-4.528,24.883),.068,'silver')
  b.beam((z,-4.528,24.883),(z,6.244,24.883),.066,'silver')
 send(b,'科技园 · 五层办公区和报告厅','补全西侧的五层办公楼、连续顶窗和楼梯间顶棚',0,'办公区')
 b=Mesh()
 gridwall(b,-30.963,-5.884,.5,21.982,11.293,13,4,fr='aluframe',gl='skyglass',sub=.68)
 b.block(-30.91,-6.111,8.055,21.988,.618,3.757,'curtainwhite')
 sign(b,'科技园大厦',-30.963,-6.434,10.142,10.917,1.446,'frame',.168)
 sign(b,'SCIENCE   PARK   BUILDING',-30.903,-6.439,8.897,10.376,.413,'frame',.078,ttc=font_path('Supplemental/Arial.ttf'))
 gridwall(b,-8.674,-5.871,.674,21.422,12.542,12,4,fr='aluframe',gl='glass',sub=.53)
 for i in range(5):b.block(-19.152+i*5.266,-6.083,.43,.89,.823,13.614,'aluframe')
 for x,d in [(-30.88,20.256),(-8.641,20.944)]:
  b.block(x,-6.875,4.18,d,6.885,.592,'aluframe')
  for i in [-1,1]:b.cyl(x+i*d*.431,-9.637,.5,.239,3.723,'silver',14)
  steps(b,x,-11.227,.012,d,1.092,.544,4,'grainlight1')
  b.block(x,-8.018,-.892,d,4.372,1.45,'grey',top='grainlight0')
 sign(b,'国际会议中心',-8.59,-6.028,15.213,16.371,1.837,'gold',.138)
 for j in range(6):b.block(-15.521+2.817*j,-5.871,13.634,.061,.108,2.387,'frame')
 for j in range(2):b.block(-8.471,-5.941,14.627+j*.862,16.431,.081,.057,'frame')
 blue(b,15.72,-.017,0,26.933,.48,15,2,1.678,r)
 send(b,'科技园 · 中央入口和会议中心','沿两栋楼间铺设小尺度台阶和雨篷，校对两组字牌',0,'办公区')
def innovation():
 palette_tower();urban.loaded.add(key);towerhotel();office()

