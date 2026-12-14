"""镜头表 • 36 mm horizontal gate, coordinates in metres.
The live offline renderer & final editable camera share the same path evaluator.
"""
from math import *
import json,os,sys
from dataclasses import dataclass
from pathlib import Path
FPS=30
RG={}
def anchor(name,x,y,z,a=0):
 RG[name]=(x,y,z,a)
anchor('global',0.,0.,0.)
anchor('arts',444.94,114.735,20.453,-pi/2+.01147)
anchor('music',444.94+15.512*sin(.01147),114.735-15.512*cos(.01147),20.453,-pi/2+.01147)
anchor('hc',17.751,265.982,10.517,-pi/2+.1261)
def world(frame,p):
 x,y,z,a=RG[frame];u,v,w=p
 return x+cos(a)*u-sin(a)*v,y+sin(a)*u+cos(a)*v,z+w
def relative(frame,p):
 x,y,z,a=RG[frame];u=p[0]-x;v=p[1]-y
 return cos(a)*u+sin(a)*v,-sin(a)*u+cos(a)*v,p[2]-z
def mid(p,q,t=.5):
 return tuple((1.-t)*i+t*j for i,j in zip(p,q))
def eased(t,a=.238):
 # C2 at half time. The ends can have speed, allowing flowing cuts.
 return t-a*sin(2*pi*t)/(2*pi)
def bezier(p,q,t,m=None):
 z=mid(p,q,t)
 if m is None:return z
 return tuple(v+4*t*(1-t)*(u-h)for v,u,h in zip(z,m,mid(p,q)))
def add(p,q):return tuple(x+y for x,y in zip(p,q))
def unit(v):
 d=hypot(*v)
 return tuple(x/d for x in v)
def coord(p,q):return unit([b-a for a,b in zip(p,q)])
registry={}
@dataclass
class Track:
 name:str
 seconds:float
 focus:str
 a:tuple
 b:tuple
 lens:float
 c:tuple
 d:tuple
 end:float=0
 frame:str='global'
 look:str='day'
 keep:tuple=()
 m:tuple=None
 n:tuple=None
 gain:float=0.
 stop:float=0.
 dist:float=0.
 end_dist:float=0.
 clip:float=.084
 speed:float=.225
 light:float=0.
 start:int=0
 samples:int=24
 pan:bool=False
 season:str='summer'
 radius:float=0.
 mist:float=0.
 drop:tuple=()
 dome:int=0
 lens_rot:float=0.
 fplane:tuple=None
 rack:tuple=None
 def __post_init__(self):
  assert self.name not in registry and self.frame in RG
  registry[self.name]=self
  if self.end==0:self.end=self.lens
 @property
 def count(self): return round(self.seconds*FPS)
 def pose(self,t):
  u=eased(t,self.speed)
  eye=bezier(self.a,self.c,u,self.m)
  if self.pan:
   r=unit(bezier(coord(self.a,self.b),coord(self.c,self.d),u,coord(self.m or mid(self.a,self.c),self.n)if self.n else None))
   gaze=add(eye,[i*((1-u)*dist(self.a,self.b)+u*dist(self.c,self.d))for i in r])
  else:
   gaze=bezier(self.b,self.d,u,self.n)
  focal=self.lens**(1-u)*self.end**u
  dof=(1-u)*self.dist+u*(self.end_dist or self.dist) if self.dist else dist(eye,gaze)
  if self.fplane is not None:
   dof=sum((k-x)*v for k,x,v in zip(self.fplane,eye,coord(eye,gaze)))
  if self.rack is not None:
   # Interpolate optical power for a steady focus pull away from a specific point
   # on a near subject. Tracking the anterior surface keeps the fine hairs clear.
   axis=coord(eye,gaze)
   x,y,z,front,ta,tb=self.rack
   near=max(.041,sum((k-p)*v for k,p,v in zip((x,y,z),eye,axis))-front)
   u1=max(0.,min(1.,(t-ta)/(tb-ta)));f=u1**3*(10.-15.*u1+6.*u1*u1)
   dof=1./((1.-f)/near+f/dof)
  return world(self.frame,eye),world(self.frame,gaze),focal,dof
 def here(self,index,offset=0.):
  return self.pose((index+.5+offset)/self.count)
 def timeline(self,i):
  # The same integer shutter centre drives both the camera and animated scene.
  return self.start+i if self.start else None
def shot(*a,**kw):return Track(*a,**kw)
# Teaching and light. Keep just rooms contributing to the view in static indoor shots.
shot('arcade',4.5,'海川楼 · 连拱',(-115.784,-.519,2.463),(-145.311,-.519,3.663),33.419,
    (-119.354,-.519,2.529),(-145.311,-.519,5.408),29.739,
    m=(-117.527,-.519,2.449),frame='hc',look='gallery',speed=.225,
    keep=('10 · 架空连廊','09 · 北侧实验翼','03 · 教师办公楼','13 · 停车与北街','01 · 山海与场地'),
    stop=6.74,dist=6.438,end_dist=5.212,gain=.151,samples=23)
shot('class',4.5,'海川楼 · 案例教室',(-21.437,36.212,2.283),(-16.143,42.864,1.816),18.15,
    (-16.497,36.219,2.646),(-16.497,43.342,1.796),19.896,frame='hc',keep=('08 · 阶梯教室',),gain=-.17,stop=5.8,m=(-19.153,35.626,2.528),speed=.295,samples=19)
shot('court',6,'海川楼 · 共享中庭',(-100.7465,10.007,1.64),(-100.7465,40.6,7.49),19.94,
    (-100.7465,21.988,3.425),(-100.7465,42.719,13.546),17.833,
    frame='hc',look='atrium',keep=('03 · 教师办公楼','04 · 共享中庭'),m=(-100.7465,16.399,2.309),speed=.3,gain=.081,pan=True,samples=19)
shot('lantern',7.5,'八角楼 · 天光',(6.219,-6.219,15.615),(-.949,.949,17.822),14.166,
    (2.202,-2.246,17.539),(.065,-.063,28.235),15.842,
    frame='hc',look='oculus',keep=('01 · 八角楼',),m=(4.405,-4.325,16.245),speed=.272,pan=True,gain=-.039,samples=20)
shot('ivory',4.5,'音乐厅 · 琴键',(21.275,25.371,2.773),(24.204,27.739,1.941),53.352,
    (23.036,24.132,2.579),(24.497,28.067,2.067),46.173,
    frame='music',keep=('音乐厅',),gain=-.234,stop=2.93,dist=2.989,end_dist=3.354,m=(22.012,24.518,2.593),samples=20)
shot('hall',6,'学生文化中心 · 礼堂',(97.093,12.673,2.913),(80.956,24.199,7.353),15.918,
    (99.051,22.36,5.392),(76.252,22.36,6.962),20.078,
    frame='arts',keep=('礼堂',),samples=23,gain=-.214,speed=.33,m=(98.379,17.198,3.816),pan=True)
shot('balcony',4.5,'学生文化中心 · 楼座',(71.942,32.001,11.391),(101.216,20.79,5.916),23.789,
    (73.81,25.769,10.714),(102.61,21.901,6.101),21.89,frame='arts',keep=('礼堂',),gain=-.25)


# Spring. Heights are relative to the teaching hall's front elevation.
anchor('teach',132.87,-76.03,4.45,.01489)
anchor('seven',-114.593,-123.574,15.817,1.6725727)
anchor('axis',262.,-253.4,3.65,radians(.63))
shot('flower',4.5,'白玉兰 · 二馆前',(12.984,-14.062,4.479),(13.483,-12.602,4.981),76.514,
     (14.083,-14.102,4.731),(13.705,-12.643,4.921),83.2,
     frame='teach',season='spring',look='morning',m=(13.569,-14.288,4.592),stop=6.3,dist=1.649,end_dist=1.57,clip=.032,speed=.423,samples=17)
shot('star',4.5,'白玉兰 · 枝头',(10.507,-14.072,5.486),(11.661,-12.912,5.736),81.921,
     (11.686,-14.214,5.214),(11.542,-12.949,5.742),75.461,frame='teach',season='spring',look='day',gain=-.008,m=(11.054,-14.305,5.379),stop=5.27,clip=.028,samples=17)
shot('canopy',6,'第二教学馆',(8.986,-13.991,2.056),(7.835,-3.584,9.331),26.28,
     (3.812,-17.835,2.567),(.658,-1.124,7.051),22.49,
     frame='teach',season='spring',look='morning',gain=-.106,m=(6.996,-16.525,2.147),n=(3.257,-2.668,8.143),stop=6.542,speed=.263,samples=16)
shot('timber',6,'一馆与二馆',(11.257,-15.406,1.632),(13.108,-9.613,5.575),25.396,
     (6.447,-18.555,1.917),(1.883,-5.211,5.474),25.47,
     frame='teach',season='spring',look='day',pan=True,m=(9.373,-17.386,1.598),n=(8.581,-4.71,6.637),stop=4.922,speed=.385,samples=16)


shot('april',4.5,'二馆 · 玉兰',(11.012,-14.893,5.282),(11.456,-13.057,5.799),91.173,
     (11.827,-14.912,5.886),(11.361,-13.123,5.794),87.387,
     m=(11.454,-14.899,5.55),n=(11.412,-13.078,5.796),
     frame='teach',season='spring',look='day',gain=.075,stop=6.1,clip=.019,samples=19,speed=.337)
shot('white',4.5,'二馆 · 春光',(11.644,-14.113,4.614),(11.349,-13.089,5.773),75.6,
     (10.733,-14.009,4.451),(11.387,-13.135,5.837),84.84,
     m=(11.131,-14.324,4.57),n=(11.363,-13.051,5.788),
     frame='teach',season='spring',look='morning',gain=.07,stop=8.71,clip=.018,samples=18)
shot('wings',6,'二馆 · 春光',(9.681,-15.835,2.415),(11.743,-8.692,5.751),26.446,
    (3.904,-24.18,2.319),(.641,-3.942,6.087),23.691,frame='teach',season='spring',look='morning',pan=True,
    m=(7.621,-19.884,2.524),n=(6.369,-4.791,6.491),gain=-.12,stop=5.216,speed=.414,samples=16)


anchor('lane',*world('seven',(0,-16.324,0)),1.6725727+.008131)
shot('ochre',7.5,'西山 · 银杏路',(25.324,-.567,1.337),(4.573,-.138,2.913),32.108,
    (13.741,.214,2.315),(-7.797,.167,3.418),29.487,
    frame='lane',season='autumn',start=102,look='morning',pan=True,gain=.032,stop=4.72,dist=13.486,end_dist=15.125,speed=.149,samples=15)
shot('leaves',4.5,'西山 · 叶落',(22.58,-1.953,.294),(19.739,-1.393,.134),51.126,
    (20.982,-2.311,.551),(17.779,-1.135,.421),47.658,
    frame='lane',season='autumn',start=35,look='morning',pan=True,gain=.076,stop=4.7,clip=.036,speed=.322,samples=17)
shot('beneath',6,'西山 · 银杏廊',(9.271,-2.084,2.227),(15.841,1.011,7.745),25.962,
    (15.257,-1.693,1.236),(26.341,2.477,3.714),26.876,
    frame='lane',season='autumn',start=19,look='morning',pan=True,gain=.034,stop=6.529,speed=.194,samples=16)


shot('fan',4.5,'西山 · 落叶',(19.533,-1.924,.27),(16.974,-1.262,.397),53.78,
    (18.264,-2.202,.195),(16.972,-1.166,.144),46.862,
    frame='lane',season='autumn',start=38,look='morning',gain=.095,stop=4.879,clip=.025,speed=.237,m=(18.749,-2.181,.224),n=(16.916,-1.356,.265),samples=16)
shot('cycle',4.5,'西山 · 自行车',(16.718,3.614,.843),(13.642,5.474,.721),55.176,
     (14.957,2.118,.663),(9.184,6.205,1.379),45.376,frame='lane',season='autumn',start=223,look='morning',
     m=(16.021,2.656,.761),n=(12.428,5.033,.922),gain=.088,stop=3.03,speed=.267,samples=16)


shot('wheels',4.5,'西山 · 单车',(14.028,4.168,.838),(11.488,6.282,.653),53.593,
    (11.756,3.117,.954),(8.067,6.439,1.182),46.727,frame='lane',season='autumn',start=233,look='morning',
    m=(12.975,3.651,.836),n=(9.992,6.166,.784),gain=.118,stop=3.526,speed=.268,samples=15)
shot('walk',7.5,'西山 · 银杏路',(25.721,-.776,1.773),(8.026,-.07,3.57),30.3,
     (14.818,.443,2.616),(-2.851,.108,5.039),26.3,frame='lane',
     m=(20.382,-.267,1.866),n=(2.159,-.141,4.131),season='autumn',start=16,look='morning',
     gain=.124,pan=True,stop=4.122,dist=10.691,end_dist=11.758,speed=.129,samples=14)


shot('pedals',3.,'西山 · 单车',(10.491,3.837,.562),(13.416,6.048,.611),44.743,
    (11.517,3.581,.924),(13.728,6.111,.849),48.831,frame='lane',season='autumn',start=181,look='morning',gain=.23,stop=3.476,speed=.261,samples=16)
shot('rack',3.,'西山 · 单车',(-13.527,3.417,.741),(-17.142,6.049,.477),44.711,
    (-14.672,2.954,1.073),(-18.214,6.147,.855),40.248,frame='lane',season='autumn',start=96,look='morning',gain=.138,stop=3.823,speed=.263,samples=16)


# Close focus, summer in the small lily ponds on the north shore.
anchor('lily',-165.365,174.024,5.86)
anchor('june',-141.947,179.417,5.86)
pink=('荷花池 · 近景','荷花池','=荷花池与莲花池 · 水面','亲水岸线','沿水芦苇')
snow=('莲花池 · 近景','莲花池','=荷花池与莲花池 · 水面','亲水岸线')
shot('lotus',4.5,'荷花池 · 初绽',(-.283,-.726,.869),(.021,.012,.621),65.613,
      (.236,-.606,.94),(-.011,.019,.626),69.859,frame='june',m=(-.036,-.709,.894),n=(.0014,.017,.628),start=127,look='morning',stop=11.134,
      gain=.002,clip=.0131,keep=pink,samples=19,speed=.387)
shot('whitelily',4.5,'白睡莲',(.287,-.501,.216),(-.015,.014,.038),52.173,
     (-.14,-.392,.367),(.011,.008,.037),73.281,frame='lily',m=(.073,-.489,.267),n=(.004,.019,.031),start=25,look='day',
     stop=11.812,gain=-.079,clip=.0071,keep=snow,samples=18,speed=.327)
shot('scarlet',3.,'莲蓬 · 红蜻',(.25,.344,.752),(.466,.52,.5982),112.126,
     (.394,.312,.662),(.466,.524,.597),104.25,frame='june',m=(.3184,.309,.717),n=(.467,.523,.597),start=8,look='morning',gain=-.126,
     speed=.296,stop=35.819,clip=.00267,keep=pink,samples=23,fplane=(.4577,.5186,.59396))
shot('petal',4.5,'荷花池 · 花脉',(.337,-.549,.965),(-.014,.02,.617),62.107,
     (-.19,-.56,.826),(.008,.008,.623),66.122,frame='june',m=(.079,-.621,.919),n=(.001,.018,.626),start=46,look='day',stop=13.25,
      gain=.021,clip=.0131,keep=pink,samples=19,speed=.279)


# Lingshui Lake. Matching the near shoreline and the camera to the flock's time.
shot('cygnus',6.,'凌水湖 · 黑天鹅',(-86.137,76.202,6.346),(-88.303,79.277,6.309),59.124,
     (-83.649,78.597,6.509),(-86.712,81.063,6.386),55.28,
     m=(-84.913,77.367,6.361),n=(-87.415,80.128,6.317),start=698,look='summer',dome=1,
     gain=.044,stop=3.907,dist=3.716,end_dist=3.987,speed=.083,samples=19)
shot('flock',6.,'凌水湖 · 同游',(-91.548,65.11,6.613),(-97.562,75.924,6.43),48.744,
     (-85.204,67.052,7.436),(-94.218,76.75,7.216),40.844,
     m=(-88.156,65.762,6.918),n=(-95.886,76.249,6.773),start=264,look='summer',dome=1,
     mist=.219,gain=.036,stop=6.771,speed=.127,samples=16)
shot('glide',6.,'水鸟 · 低飞',(-97.52,71.414,6.388),(-98.271,75.522,6.257),71.416,
     (-93.778,72.587,6.744),(-95.143,76.12,6.301),58.357,
     m=(-95.58,71.966,6.48),n=(-96.645,75.759,6.265),start=49,look='summer',dome=1,
     gain=.058,stop=3.834,speed=.027,samples=19)

# Two generations of the laboratory. The public visit and the floating energy event.
anchor('tank',25.7,91.965,8.5,.03943)
tankset=('船模拖曳水池','01 · 山海与场地')
shot('basin',6.,'船模拖曳水池',(.038,-69.584,1.761),(.013,-45.86,4.724),21.937,
   (.008,-55.677,.921),(.103,-33.338,3.369),21.93,
   m=(.011,-62.429,1.261),n=(.027,-39.802,3.928),frame='tank',dome=1,look='coast',start=13,keep=tankset,
   speed=.154,gain=1.472,samples=18,pan=True)
shot('renew',4.5,'浮式风机 · 水池试验',(-1.912,-35.396,2.178),(.119,-31.93,1.239),31.347,
   (.347,-35.99,1.471),(.211,-31.971,1.183),32.891,frame='tank',dome=1,look='coast',start=193,keep=tankset,
   m=(-.847,-35.813,1.791),n=(.133,-31.942,1.177),speed=.152,gain=1.493,stop=2.712,samples=19)
shot('wind',4.5,'海上风能 · 水池试验',(1.548,-35.719,1.04),(.189,-31.953,1.087),31.112,
   (-.499,-35.874,2.891),(.115,-31.951,1.048),32.632,frame='tank',dome=1,look='summer',start=130,keep=tankset,
    m=(.538,-35.986,1.975),n=(.161,-31.975,1.082),speed=.259,gain=1.424,stop=2.763,samples=19)
shot('windtip',3.,'风机叶轮',(-.496,-34.257,1.267),(.163,-32.019,1.326),62.85,
   (.512,-34.069,1.447),(.171,-32.019,1.32),69.294,frame='tank',dome=1,look='summer',start=283,keep=tankset,
   speed=.314,gain=1.42,stop=3.145,clip=.045,samples=18,fplane=(.188,-32.044,1.336))


# Xiuqi Road. The first seat by the old trees, before entering the School.
anchor('book',-18.20310609175,-61.79720771831,7.14945117,-1.20946896)
shot('openbook',4.5,'修齐路 · 书型座椅',(4.178,-.842,1.213),(.109,-.247,.634),33.854,
    (3.511,-2.889,1.069),(.249,-.319,.613),38.082,
    frame='book',m=(4.077,-1.929,1.112),n=(.223,-.314,.636),look='coast',dome=1,
    speed=.312,gain=.018,stop=2.383,dist=3.248,end_dist=3.642,samples=16)
shot('leafbench',4.5,'书页 · 曲面',(2.921,-.287,.851),(.671,-.321,.64),25.236,
    (3.179,-2.028,1.12),(.5,-.283,.682),34.08,frame='book',m=(3.218,-1.146,.913),look='morning',dome=1,
    speed=.331,gain=.123,stop=2.217,dist=1.992,end_dist=2.65,samples=16)
shot('parklight',4.5,'书页 · 午后',(2.664,-2.183,1.351),(.412,-.136,.718),28.271,
    (4.067,-2.014,1.081),(.114,-.451,.681),36.846,frame='book',m=(3.348,-2.247,1.218),look='day',dome=1,
    speed=.267,gain=.041,stop=2.101,dist=2.672,end_dist=3.346,samples=17)


shot('pronaval',4.5,'船舶工程学院',(-27.963,-14.538,10.417),(-16.387,4.701,14.836),21.842,
    (-27.074,-5.283,9.995),(-16.936,4.175,13.443),22.715,
    m=(-27.993,-9.717,10.281),n=(-16.641,4.478,14.096),pan=True,
    look='coast',dome=1,mist=.129,speed=.162,gain=.071,samples=16,stop=6.67)
shot('quay',4.5,'船舶工程学院',(-28.217,-9.176,10.501),(-16.163,5.214,14.241),24.816,
    (-27.567,1.714,10.007),(-17.179,4.126,12.392),27.659,
    m=(-28.493,-3.579,10.247),n=(-16.953,4.078,13.494),pan=True,
    look='summer',dome=1,mist=.124,speed=.152,gain=.071,samples=17,stop=5.13)
shot('arcview',4.5,'海涵楼圆厅',(-6.976,208.914,10.124),(-.931,203.119,11.661),18.312,
    (-3.511,209.649,10.232),(.167,203.357,12.448),17.716,
    m=(-5.383,209.389,10.071),n=(-.539,203.267,12.093),pan=True,
    look='summer',dome=1,speed=.236,gain=.128,samples=19,stop=5.15)
shot('halo',4.5,'海涵楼圆厅',(-4.933,209.462,10.079),(-1.367,204.318,14.733),18.221,
    (-6.839,205.161,10.246),(.694,203.116,12.139),16.884,
    m=(-6.401,207.483,10.237),n=(-.621,203.821,13.429),pan=True,
    look='coast',dome=1,speed=.233,gain=.152,samples=18,stop=6.82)


shot('rotunda',4.5,'海涵楼圆厅',(-2.851,205.703,9.926),(-2.486,205.282,17.02),15.762,
    (-5.71,208.94,10.365),(-.06,202.481,11.759),17.715,pan=True,
    m=(-4.344,207.376,10.176),n=(.027,202.451,15.783),look='summer',dome=1,
    speed=.594,gain=.028,samples=20,stop=6.78)
shot('naval',4.5,'船舶工程学院',(-28.261,-12.513,10.311),(-16.202,5.072,14.39),21.911,
    (-26.291,-2.034,9.975),(-17.506,4.135,12.755),25.871,
    m=(-28.083,-6.893,10.197),n=(-16.532,4.753,13.79),pan=True,look='coast',dome=1,
    speed=.217,gain=.061,samples=16,stop=6.332)


# Bridge from the lotus pond. Cut to the stone steps and travel back from the pavilion.
anchor('rainbow',-199.45,189.01,10.728,atan2(22.5,84.5))
anchor('amphi',-104.5,165.81,5.86,.431)
anchor('sign',-72.14903873994797,12.018950309815294,6.815,0.)
shot('redbridge',4.5,'修远路桥',(34.192,-28.154,-3.496),(6.124,-4.668,5.011),28.163,
   (25.991,-27.641,-1.246),(7.618,-6.437,4.612),23.468,
   m=(30.156,-28.711,-2.459),n=(7.006,-5.679,4.794),frame='rainbow',pan=True,look='summer',dome=1,
   samples=15,start=709,gain=-.118,speed=.19,mist=.317,stop=9.287)
shot('steps',3.,'凌水湖 · 亲水坐阶',(12.63,-2.379,1.627),(-1.169,4.113,1.41),28.352,
   (9.425,-2.019,2.881),(-3.902,4.997,2.439),29.134,
   m=(11.014,-2.137,2.094),n=(-2.619,4.449,1.888),frame='amphi',pan=True,look='day',dome=1,
   start=157,gain=-.063,mist=.338,speed=.179,stop=7.391,samples=16,dist=7.734,end_dist=11.54)
shot('lakewide',6.,'凌水湖',(-93.339,70.343,11.456),(-158.228,163.712,13.69),39.119,
   (-72.357,56.571,28.436),(-139.593,141.917,10.075),28.972,
   m=(-82.659,63.094,18.632),n=(-147.412,152.821,11.893),
   start=592,look='coast',dome=1,mist=.401,speed=.204,gain=.046,samples=16)
def from_sign(a,r,side,h,center):
 return (r*sin(a),-r*cos(a),h),(side*cos(a),side*sin(a),center)
a,b=from_sign(.788,15.62,1.788,1.557,1.292)
c,d=from_sign(.849,12.305,1.64,1.673,1.238)
m,n=from_sign(.818,14.023,1.731,1.613,1.245)
shot('lakesign',4.5,'凌水湖名石',a,b,78.654,c,d,64.4,frame='sign',m=m,n=n,
   start=1255,look='summer',dome=1,mist=.327,gain=-.092,speed=.262,samples=15,stop=15.89,fplane=(.116,-.221,1.265))

shot('hcarch',6.,'海川楼 · 广场',(-40.175,-18.919,4.593),(-69.167,8.673,5.767),27.47,
   (-52.747,-12.169,1.698),(-54.821,6.427,2.841),38.242,
   m=(-45.937,-15.439,2.793),n=(-60.428,6.975,4.422),
   frame='hc',look='day',dome=1,mist=.341,speed=.205,pan=True,stop=7.1,fplane=(-53.874,.52,1.351),samples=20)
anchor('south',615.73,-772.221,-5.145,.0125)
shot('stonegate',4.5,'南门校名石',(-2.889,-22.685,1.666),(-.461,0,6.018),27.44,
   (1.416,-15.171,1.294),(.301,0,3.943),22.592,
   m=(-.517,-18.665,1.407),n=(-.158,0,4.929),speed=.333,
   frame='south',look='summer',dome=1,mist=.219,start=8,season='spring',gain=-.079,samples=27)


anchor('axis',262.,-253.4,3.65,.011)
shot('axes',6.,'主楼前广场',(-14.241,-49.718,1.396),(-2.623,.136,10.291),23.513,
   (-.011,-48.63,12.573),(0.,-.416,11.342),21.861,
   m=(-8.114,-50.581,5.521),n=(-1.401,.131,10.957),
   frame='axis',look='summer',dome=1,mist=.288,speed=.356,gain=-.086,samples=28)


shot('arts',6.,'学生文化中心 · 初灯',(12.449,-32.536,-1.551),(-3.998,-.527,7.088),24.12,
   (2.634,-20.683,1.534),(-4.741,1.773,8.683),22.33,
   m=(8.428,-26.776,-.197),n=(-4.247,.488,7.48),
   frame='arts',look='twilight',dome=1,mist=0,speed=.238,gain=.126,samples=42)


anchor('track',463.,-509.5,.95,.011)
shot('track',6.,'中心体育场 · 刘长春体育馆',(-43.572,67.814,1.656),(94,14.915,9.585),35.737,
   (-18.183,15.756,16.794),(103.351,22.918,10.727),35.524,
   m=(-36.927,40.781,6.113),n=(98.133,21.681,10.294),
   frame='track',look='coast',dome=1,mist=0,speed=.139,gain=-.197,samples=32)

anchor('ling',-690.7,243.5,27.4,radians(77.1))
shot('library',6.,'令希图书馆 · 蒲公英',(.001,-144.955,-.05),(-.267,-26.86,7.115),30.13,
   (.025,-149.351,2.639),(.051,-26.13,11.938),25.427,
   m=(.058,-146.153,.639),n=(.135,-26.179,11.294),speed=.324,
   frame='ling',look='vesper',dome=1,mist=0,gain=.666,season='spring',stop=6.49,
   rack=(-.0571,-144.69235,-.0217,.0153,.152,.427),clip=.034,samples=41)


anchor('bo',264.461,-469.163,3.396,.011)
shot('bochuan',4.5,'伯川图书馆 · 花期',(42.163,-19.833,1.367),(10.117,9.739,11.238),16.641,
   (37.976,-24.551,1.827),(5.119,11.489,12.617),16.89,
   m=(40.254,-22.484,1.555),n=(7.625,10.126,12.062),speed=.197,
   frame='bo',look='twilight',dome=1,mist=0,gain=.214,stop=5.137,samples=36)
shot('mirror',3.,'伯川图书馆 · 水镜',(-10.622,-39.226,.412),(-2.784,.127,1.428),14.412,
   (-10.183,-37.927,.684),(-2.454,.61,.955),14.627,
   m=(-10.464,-38.592,.494),n=(-2.683,.261,1.116),speed=.167,
   frame='bo',look='twilight',dome=1,mist=0,gain=.217,stop=8.347,samples=34)


# Long lenses at dawn, matching the soft direction of the stone gate.
# The stadium, the white library and the main building form a continuous axis.
shot('daybreak',7.5,'凌水主校区 · 晨光',(465.883,-787.438,87.674),(272.642,-286.407,45.151),33.297,
     (429.483,-690.866,102.771),(265.566,-273.842,26.917),36.319,
     m=(445.492,-738.731,97.643),n=(268.184,-282.188,34.547),speed=.158,
     look='summer',dome=1,mist=.062,gain=-.143,clip=2.87,samples=36)
shot('closing',7.5,'凌水主校区 · 灯火',(590.244,-583.344,91.632),(263.161,-251.377,31.236),31.771,
     (669.451,-649.431,134.148),(252.772,-218.887,56.67),29.361,
     m=(631.729,-615.179,113.091),n=(256.189,-237.717,41.412),speed=.195,
     look='twilight',dome=1,mist=.066,gain=.146,clip=2.97,samples=39)

