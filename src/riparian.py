"""Landscape details of Lingshui Lake, Xiuyuan Bridge and the perimeter tracks.
The west bank is purposely open at its toe, and tree cover starts at the upper path.
Guessed individual tree positions follow the spacings and view corridors of the school photos.
"""
from shores import *
from arbor import grow,STOCK,stats_trees,pits
from botany import *
from hardscape import constrain
from valley import offset
import soil
RIP=LAND+'/湖岸与坡地'
A0=Frame(*bridge_origin,10.69,bridge_yaw)
zero=Frame(0.,0.,0.)
keepdry=unary_union([lakehard,lakerun.buffer(2.58),stairs,at(box(-14.92,-.796,14.92,7.44),-104.5,165.81,.431),A0.pg(box(-49,-9.83,63,10.27)),at(box(-11.89,-10.11,11.89,15.77),-176.2,111.27,pi*.5+.376),white.buffer(1.52)])
shelter=[]
def riverside():
 from topiary import Clipset
 from dining import refect
 r=Random(962943)
 rec.chapter('东岸的树影','PLANE TREES',(-68.41,102.647,9.2),153,34,127,59,8,.257)
 constrain(keepdry.union(box(-213,3.,-60,178)).union(Polygon([(-220.,58.),(-168.,9.),(-170.,-2.),(-133.,-23.),(-123.,-3.),(-213.,172.)])))
 # Preserve the plazas at the north shore and the island. All roots are evaluated against the TIN.
 for j in range(25):
  t=3.4+j*(west_run.length-5)/25
  if 4<t<111 or t>west_run.length-31:continue
  shelter.append((offset(west_run,t,2.4),1.57 if not j%3 else .74))
 for ln in (west_bank,up_bank):
  for t in np.arange(8.1,ln.length,16.34):shelter.append((offset(ln,t,1.25),.477))
 local=[]
 def plant(x,y,kind,h,w,lod=0,margin=.53,zone='坡地混合林',minroad=.47,view=None):
  p=Point(x,y)
  if waters.distance(p)<.337 or keepdry.distance(p)<.048:return
  if refect.distance(p)<max(1.173,.415*w):return
  if roadpg.distance(p)<minroad or bunion.distance(p)<max(1.074,w*.59):return
  if any((x-c)**2+(y-d)**2<(.305*(w+size)+margin)**2 for c,d,size in local):return
  if any(hypot(x-c,y-d)<gap for (c,d),gap in shelter):return
  z,n=soil.hit(x,y)
  if z<watz(x,y)+.061 or n[2]<.716:return
  if kind=='willow' and lakerun.distance(p)<w*.443+2.37:
   # Train the flanks of short weeping crowns clear of the walk.
   if h<6.71:return
   w=min(w,max(2.273,(lakerun.distance(p)-1.12)*1.22))
  # Crown and abutment clearance on the outside of the west arch. Move only
  # the two affected cedars, leaving all other choices on the same random seed.
  if zone=='西岸 · 生活区'and kind=='cedar':
   if abs(x+228.35)<.16 and abs(y-170.57)<.16:x,y=-227.186,165.974
   if abs(x+216.99)<.16 and abs(y-172.59)<.16:x,y=-216.139,169.217
  if x==-129.14 and y==185.812:x,y=-130.893,190.373
  z,n=soil.hit(x,y)
  yaw=r.uniform(-pi,pi)
  ob=grow(x,y,z-.047,kind,h,w,r.randrange(847116),RIP+'/'+zone,yaw,lod,r.randrange((3,2,2)[lod]))
  ob['地表高程']=z
  if view:ob['分区参考']=view
  local.append((x,y,w))
  return ob
 # Tall columnar plane trees with umbrella-like crowns alternate between the path
 # and Xiūqí Road. At the lake they thin around the benches and the return bend.
 for i in range(22):
  t=125.61+i*7.562+r.uniform(-.31,.27)
  x,y=offset(west_run,t,3.69+r.uniform(-.29,.42))
  plant(x,y,'plane',r.uniform(11.755,15.486),r.uniform(6.371,8.969),1,zone='修齐路 · 悬铃木',minroad=.931,view='https://news.dlut.edu.cn/info/1022/119284.htm')
 rec.take('让修齐路的行道树随道路弯曲，避开座椅和灯杆',7)
 for i,t in enumerate([112.4,128.1,144.27,151.59,159.04,169.41,177.91,185.8,192.5,203.,211.27,219.27,237.49,246.449,258.271,281.64]):
  x,y=offset(west_run,t,r.uniform(-3.043,-2.824))
  plant(x,y,'plane' if i not in (0,4,8,12)else 'ginkgo',r.uniform(8.971,12.816),r.uniform(4.272,6.149),1,zone='东岸 · 行道树',view='https://news.dlut.edu.cn/info/1022/159115.htm')
 for t in [123.2,164.57,227.4,267.19]:
  x,y=offset(west_run,t,-3.254)
  plant(x,y,'willow',r.uniform(6.759,8.92),r.uniform(4.761,6.86),1,zone='东岸 · 垂柳')
 for t,x0,k,h,w in [(294.5,2.98,'pine',5.94,4.722),(301.08,3.4,'plane',11.26,7.3),(307.,4.12,'pine',6.771,5.71),(323.78,3.211,'crepe',4.94,3.31),(279.,-2.98,'maple',5.21,4.13)]:
  plant(*offset(west_run,t,x0),k,h,w,1,zone='南弯')
 rec.take('在低矮的岸线上增补小叶银杏、柳树和回弯处的黑松',7)
 # Upper and lower levels of the lawn. Concentrate the taller species to the west.
 rec.chapter('西岸的林下坡道','NATIVE GROVES',(-168.57,67.83,10.37),190.4,28,-4.,29,8,.34)
 for x,y,k,h,w,d in [
 (-138.87,39.854,'willow',8.576,7.73,1),(-149.51,74.962,'willow',9.153,8.421,1),
 (-151.74,78.78,'crepe',4.127,3.6,1),(-134.02,20.977,'willow',7.114,6.846,1),
 (-128.68,9.693,'willow',7.446,7.546,1),(-165.48,89.579,'pine',5.13,4.073,1),
 (-186.43,131.967,'ginkgo',6.611,4.62,1),(-186.91,141.31,'ginkgo',6.377,4.518,1),(-184.69,149.751,'ginkgo',6.479,4.268,1),
 (-195.94,127.09,'pine',6.137,4.713,1),(-179.63,97.276,'broad',10.712,8.13,1),
 (-191.842,156.164,'willow',8.753,7.228,1),(-152.56,88.46,'willow',9.378,8.917,1)]:
  plant(x,y,k,h,w,d,zone='西岸 · 近水')
 rec.take('把垂柳留在近水处，字形草坡前栽下三株小银杏',7)
 for j in range(22):
  t=1.25+6.728*j+r.gauss(0,.39)
  x,y=offset(west_bank,t,3.79+r.uniform(.003,1.47))
  if 38<t<53 or 103<t<122:continue
  k=r.choice(['broad','plane','fir','maple','pine','cherry','willow','crepe'])
  h,w,*_=STOCK[k]
  plant(x,y,k,h*r.uniform(.855,1.33),w*r.uniform(.742,1.01),1 if t>29.1 else 0,zone='西岸 · 林缘')
 for j in range(48):
  t=r.uniform(.17,up_bank.length*.903)
  x,y=offset(up_bank,t,r.choice([r.uniform(3.374,6.183),r.uniform(-7.496,-2.906)]))
  if y>=126.:continue
  k=r.choice(['maple','broad','fir','broad','ginkgo','cedar','crepe','pine','fir'])
  h,w,*_=STOCK[k];sc=r.uniform(.88,1.387)
  plant(x,y,k,h*sc,w*sc,1 if k in ['pine','cedar','fir']and y>29 else 0,zone='西岸 · 缓坡')
 rec.take('区分草坡深浅，沿林缘和步道种植两层高矮乔木',7)
 for t in range(146,196,3):
  x,y=offset(up_bank,t,2.711+r.random()*.84)
  k='cypress' if t%9 else 'pine'
  plant(x,y,k,3.361+r.random()*1.542,1.794 if k=='cypress'else 3.764,1,zone='西岸 · 字形绿篱上方')
 for j in range(320):
  x=r.uniform(-326,-122);y=r.uniform(-45.,201.73)
  if x>-162 and y>10 or x>-216 and y>69:continue
  k=r.choice(['ginkgo','cedar','fir','plane','plane','pine','broad','maple','broad'])
  h,w,*_=STOCK[k];scl=r.uniform(.861,1.43)
  plant(x,y,k,h*scl,w*scl,0,zone='西岸 · 生活区',minroad=1.384)
 rec.take('在生活区补常绿树和行道树，避开修远路桥头',6)
 rec.chapter('湖畔的四季层次','BOTH BANKS',(-120,119,11.59),241,29,-102,38,7,.254)
 for t,o,k in [(4.34,-2.918,'maple'),(12.8,-3.05,'cherry'),(24.93,-3.51,'pine'),(45.38,-2.918,'crepe'),(46.77,2.891,'redmaple'),(109.412,3.7,'pine'),(116.29,7.5,'ginkgo')]:
  x,y=offset(west_run,t,o)
  h,w,*_=STOCK[k];plant(x,y,k,.844*h,.816*w,1,zone='北岸 · 荷塘')
 for x,y,k,h,w in [(-159.637,178.563,'cherry',4.876,5.013),(-142.397,194.427,'pine',5.624,5.63),
 (-144.514,189.123,'maple',6.272,4.836),(-149.64,184.434,'willow',8.318,7.216),(-129.14,185.812,'redmaple',4.33,4.728),
 (-133.827,189.094,'broad',7.33,6.272),(-116.949,182.833,'cherry',4.607,4.159),(-113.269,178.532,'maple',5.8,5.4),
 (-58.35,191.846,'maple',6.27,4.76),(-48.94,196.243,'ginkgo',9.744,6.679),
 (-169.681,166.13,'redmaple',4.41,4.87),(-186.37,171.552,'pine',4.66,4.933),
 (-157.87,192.28,'crepe',5.01,4.871),(-135.,194.6,'broad',8.188,8.01)]:
  plant(x,y,k,h,w,1,zone='北岸 · 荷塘')
 rec.take('在北岸荷池外侧补植海棠和松树，留出捐赠墙正面',7)
 for x0,y0,h1,w1,tot in [(-163.,228.,74.,26.,80),(-88.,236.,76.,23.,65),(-247.,211.,59.,62.,141),(-203.,297.,90.,135.,154),(-277.,-46.,137.,113.,78),(-55.,-45.,94.,45.,76)]:
  for j in range(tot):
   x,y=x0+r.uniform(-.5,.5)*h1,y0+r.uniform(-.5,.5)*w1
   if x>-40 and y>241:continue
   if y<0 and x<-78 and x>-142:continue
   k=r.choice(['ginkgo','cedar','fir','plane','maple','plane','pine','broad','maple'])
   h,w,*_=STOCK[k];sc=r.uniform(.851,1.434)
   plant(x,y,k,h*sc,w*sc,0,zone='远岸 · 林冠',minroad=1.231)
 rec.take('把远岸树冠接向修远路和周边坡地',7,True,True)
 stats_trees()
 print('LOOP TREES',len(local),flush=True)

