"""Buildings framing the eastern forecourt of Lingxi Library.
The short end faces are picked out from the winter aerial. The west-facing
entrance of Zhihua follows the university's completion photograph."""
from lxcourt import *
from shapely.geometry.polygon import orient
from architecture import sign,railing
from shapely.affinity import translate
from math import cos,sin,pi,tau,hypot,atan2,dist,ceil
import math,site_data as sd
import urban
t1='544330659';t2='544330660'
orig='https://news.dlut.edu.cn/info/1261/89104.htm'
orig2='https://news.dlut.edu.cn/info/1261/88734.htm'
renov='https://news.dlut.edu.cn/info/1292/160305.htm'
TG=WEST+'/图书馆东侧两翼'
red='lxB';frame0='lxGrip';cap0='lxSilver';sill='lxStone'
def footprint(k):
 pg=sd.bldg[k][0]
 return orient(Polygon([Q.inv(*p)for p in pg.exterior.coords],[[Q.inv(*p)for p in loop.coords]for loop in pg.interiors]),1.)
def wing(b,k,n,txt,src0,t=6):
 name=sd.bldg[k][1]['name']
 md=info(k,'西部建筑，按学校楼宇档案和冬季斜拍重建。开间、层高和进深按图片和轮廓估算。')
 md['外观参考']=src0;md['模型层数']=6
 md['参考编号']=k
 ob=Q.put(b,name+' · '+n,TG+'/'+name,info=md);metres(ob)
 rec.take(txt,t)
 return ob
def basics(k):
 lgm();dye()
 urban.walls()
 if '西综 · 冷白涂层'not in mats:
  material('西综 · 冷白涂层','e6e7e2',.573,.131,.0,.216,31.893,.00114)
  material('阳台 · 压花板','b7ae91',.496,.418,.0,.227,5.338,.00047)
  material('阳台 · 深色栏杆','37393a',.412,.651,.0,.274,21.114,.00032)
  material('知化楼 · 乳白灯箱','f0f3f4',.513,.031,.534)
  material('知化楼 · 门楣','194578',.426,.281,.213)
  material('实验排风 · 低反射钢','a8aaa7',.396,.637,.0,.227,9.983,.00132)
 nm=sd.bldg[k][1]['name']
 z=23.627 if k==t1 else 24.619
 rec.chapter(nm,'TEACHING BLOCK II'if k==t1 else 'ZHIHUA BUILDING',Q.xyz(-82.454 if k==t1 else 85.783,-148.438,11.16),113.719,24,-116 if k==t2 else -26,52 if k==t2 else -50,7,.233)
 b=Mesh()
 p=footprint(k)
 # An internal core stops behind each window. All outer brick jambs have depth.
 inner=p.buffer(-.554,join_style=2)
 b.extrude(p.buffer(.216,join_style=2),-2.755,3.143,'eastBase','阶石2')
 b.extrude(p,-.038,.558,red)
 b.extrude(inner,.291,z-.441,'sdark')
 b.extrude(p,z-.202,.217,red,'roof')
 b.extrude(p-p.buffer(-.268,join_style=2),z+.011,.693,red)
 b.extrude(p.buffer(.074,join_style=2)-p.buffer(-.321,join_style=2),z+.692,.102,'lxSilver')
 if k in urban.loaded:raise ValueError('duplicate wing '+k)
 urban.loaded.add(k)
 wing(b,k,'基础、中庭与压檐','取地图轮廓，沿中庭逐边恢复檐口，给六层立面留出窗洞深度',orig if k==t1 else orig2)
 return p,z
def panel(b,x,z,w,h,r,n=2,frame=frame0,depth=.301,arch=0,sill0=True):
 # Window sections with a narrow opening casement and a head transom.
 tint='skyPane'+str(r.randint(2,14))
 b.block(x,depth+.094,z,w,.085,h,tint)
 for side in [-1,1]:b.block(x+side*(w/2-.049),depth,z,.103,.157,h,frame)
 for v in [z,z+.767*h,z+h-.084]:b.block(x,depth,v,w,.148,.078,frame)
 for i in range(n-1):b.block(x+(i+1)*w/n-w/2,depth-.029,z,.071,.101,h,frame)
 if arch:
  b.block(x,depth-.053,z+.393*h,w,.148,.071,frame)
  b.block(x,depth-.058,z+.394*h,w,.053,.412,'lxBand')
 if sill0:b.block(x,depth-.163,z-.052,w+.034,.391,.068,cap0)
def airtray(b,x,z,w):
 metal='阳台 · 深色栏杆'
 width=w+0.259
 b.block(x,-.389,z-.144,width,.853,.154,'alpine')
 for side in [-1,1]:
  b.block(x+side*width*.469,-.39,z,.078,.784,.861,'阳台 · 压花板')
  b.block(x+side*width*.468,-.41,z+.857,.092,.819,.066,metal)
 b.block(x,-.777,z,width,.061,.485,'阳台 · 压花板')
 for i in range(6):b.block(x,-.816,z+.05+i*.077,width-.13,.025,.022,'lxTrim')
 for j in range(12):
  xx=x+(j-5.5)*width/12.37
  b.block(xx,-.819,z,.021,.057,.852,metal if j%3==0 else '阳台 · 压花板')
 for h in [.516,.834]:b.block(x,-.799,z+h,width+.056,.079,.064,metal)
 b.block(x,-.291,z+.038,1.065,.377,.551,'alpine2')
 b.tube((x-.234,-.478,z+.313),(x-.234,-.502,z+.313),.222,'lxGrip',15)
 for j in range(4):b.block(x-.234,-.521,z+.185+j*.079,.412,.052,.024,'alpine')
def sweep(b,p,w,h,holes,where=0.,thick=.594):
 shape=box(-w*.5,.375,w*.5,h)
 if holes:shape=shape-unary_union(holes)
 solid_xz(b,shape,where,thick,red)
def basicrow(b,w,z,level,r,door=0,courtyard=False):
 holes=[];edge=.826
 N=max(1,round((w-2*edge)/3.073));pitch=(w-edge*2)/N
 for j in range(N):
  x=(j-(N-1)*.5)*pitch;ww=min(2.317,pitch*.618)
  if ww<.641:continue
  for f in range(level):
   d=(z-.411)/level
   a=.397+d*f+.861;h=2.414
   if f==0 and door and abs(x)<3.593:continue
   holes.append(rectangle(x,a,ww,h))
   panel(b,x,a,ww,h,r,2,frame0,.213 if courtyard else .267)
 if door:
  n=4;s=6.127
  holes.append(rectangle(.0,.384,s,3.433))
  for i in range(n):
   x=(i-1.5)*s/n
   panel(b,x,.398,s/n,3.399,r,1,sill0=False)
   b.block(x+.464,.083,1.262,.057,.067,1.026,'lxSilver')
  b.block(0,-1.407,3.874,7.728,3.368,.331,frame0)
  for j in [-1,1]:b.block(j*3.419,-2.497,.044,.24,.297,3.831,cap0)
  for j in range(3):
   b.block(0,-(4.011-.37*j)/2.,-.921,7.749,4.011-.37*j,1.053+.132*j,'阶石2')
 sweep(b,None,w,z,holes)
def chemistryfront(b,w,z,r):
 holes=[]
 # Four tiers of small projecting pale balconies above two doors. The
 # paired end bays step back either side of the long projecting brick panel.
 nums=[-26.331,-22.797,*[(i-4.5)*3.683 for i in range(10)],22.797,26.331]
 for j,x in enumerate(nums):
  for i in range(5):
   if i==0 and abs(x)<16.01:continue
   h=2.636 if i==0 else 2.854
   y=1.023 if i==0 else 5.746+4.463*(i-1)
   holes.append(rectangle(x,y,1.921,h))
   panel(b,x,y,1.921,h,r,2)
   if i>0:airtray(b,x,y-.104,1.921)
 for side in [-1,1]:
  x=side*19.933
  holes.append(rectangle(x,.526,1.111,21.319))
  for j in range(5):panel(b,x,.552+j*4.231,1.119,4.212,r,1)
  # Vertical side reveals.
  for a in [-1,1]:b.block(x+a*.683,-.233,.274,.282,.53,23.173,red)
  x=side*9.62;w0=9.271
  holes.append(rectangle(x,.372,w0,4.184))
  for j in range(6):
   xx=x+(j-2.5)*w0/6.
   panel(b,xx,.416,w0/6.,4.132,r,1,frame0,.191,sill0=False)
   b.block(xx-.362,-.041,1.381,.051,.096,.893,cap0)
   b.block(xx-.362,.029,1.456,.05,.126,.049,cap0)
   b.block(xx-.362,.029,2.154,.05,.126,.049,cap0)
 sweep(b,None,w,z,holes)
 b.block(0,-.146,.429,9.648,.322,4.028,'lxShade')
 b.block(-9.624,-1.331,4.039,13.122,3.073,.334,'lxGrip')
 for j in range(8):
  b.block(-9.624+(j-3.5)*1.622,-1.52,4.363,1.563,2.963,.046,'lxBlue')
  b.block(-9.624+(j-4)*1.622,-1.472,4.374,.066,2.984,.127,'lxGrip')
 for j in range(3):b.block(-9.624,-.12-j*1.373,4.393,13.112,.087,.084,'lxGrip')
 b.block(9.661,-1.679,4.031,14.013,3.973,.689,'西综 · 冷白涂层')
 b.block(9.697,-3.659,4.097,10.174,.109,.554,'知化楼 · 门楣')
 sign(b,'大连理工大学    化工学院',9.701,-3.719,4.384,6.647,.263,'知化楼 · 乳白灯箱',.008)
 sign(b,'化工学院',15.779,-3.68,4.401,1.681,.322,'lxDark',.014)
 # Narrow, jointed arc over the central colonnade.
 def arcfront(s):return (1.253+s*3.841,-4.351-.874*(1.-s*s))
 pts=[arcfront(u)for u in np.linspace(-1,1,49)]
 b.extrude(Polygon([*pts,(5.094,.121),(-2.588,.121)]),3.944,.868,sill)
 for u in np.linspace(-1,1,16)[:-1]:
  a,c=arcfront(u+.0011),arcfront(u+.1323)
  ang=atan2(c[1]-a[1],c[0]-a[0])
  for i in range(2):
   b.block((a[0]+c[0])*.5,(a[1]+c[1])*.5-.028,3.952+.421*i,dist(a,c)-.004,.086,.416,'西综 · 冷白涂层',ang)
 for x in [-2.,-.36,1.29,2.98,4.591,15.902]:
  b.cyl(x,-3.021,.426,.311,3.644,sill,16)
  for k in range(4):b.cyl(x,-3.021,.556+k*.871,.318,.019,'lxTrim',16)
 b.block(.913,-3.297,.271,6.039,3.433,.541,'lxStone')
 # The steps sweeping into the lawn rise from its lower level.
 for i in range(6):
  run=7.249-i*.459
  shape=Point(0,48.112).buffer(48.112+run,quad_segs=126).intersection(box(-19.62,-10.32,19.62,.113))
  b.extrude(shape,-.763,.539+i*.125,'阶石4','阶石2')
 for side in [-1,1]:
  x0=side*18.96
  b.block(x0,-1.807,-.51,.234,4.0,1.19,'阶石3')
  railing(b,(x0,-3.7,.626),(x0,.013,.626),.953,'lxGrip',1.239)
def chemend(b,w,z,r):
 holes=[]
 for j in range(7):
  x=(j-3)*7.863
  for lev in range(6):
   z1=.634+lev*3.978
   if lev<3:
    h=2.013;ww=5.71
    holes.append(rectangle(x,z1+.811,ww,h))
    panel(b,x,z1+.811,ww,h,r,4,sill0=False)
    b.block(x,-.059,z1+.298,ww+.015,.223,.546,'alpine'if lev==2 or j in [0,5]else'lxPillar')
   else:
    for d in [-1.,1.]:
     xx=x+1.704*d;h=2.472 if lev==3 else 3.496
     z2=z1+(.582 if lev==3 else .114)
     holes.append(rectangle(xx,z2,2.241,h));panel(b,xx,z2,2.241,h,r,2,sill0=False)
     if lev==4:b.block(xx,-.024,z2+h-.033,2.256,.211,.532,'sdark')
 for side in [-1,1]:
  for level in range(6):
   x=side*(w/2-1.521);z1=1.212+level*3.937
   holes.append(rectangle(x,z1,.933,2.218));panel(b,x,z1,.933,2.218,r,1)
  b.block(side*(w/2-.174),-.23,.299,.344,.522,z-.221,'lxPillar')
 sweep(b,None,w,z,holes)
def teachend(b,w,z,r,wide):
 holes=[]
 if wide:
  for j in range(7):
   x=(j-3)*5.076
   for i in range(4):
    h=1.911;z0=1.312+4.533*i
    holes.append(rectangle(x,z0,4.394,h));panel(b,x,z0,4.394,h,r,4,'alpine',.331)
    if j==3:b.block(x,-.052,z0-.707,4.662,.144,.682,'lxBand')
   for k in range(3):
    x1=x+(k-1)*1.314
    holes.append(rectangle(x1,19.594,.753,2.813))
    panel(b,x1,19.594,.753,2.813,r,1,'alpine',.257)
  for i in range(4):
   for d in [-1,1]:
    b.block(d*9.198,-.127,1.053+i*4.533,18.164,.423,.233,'alpine')
  for x in [-17.936,-2.743,2.743,17.936]:
   b.block(x,-.122,.331,.122,.324,17.241,'alpine')
 else:
  for d in [-1,1]:
   for i in range(6):
    x=d*3.85;z1=1.16+i*3.767
    holes.append(rectangle(x,z1,2.256,2.734));panel(b,x,z1,2.256,2.734,r,2,'alpine')
    b.block(x-1.344,-.103,z1,.591,.153,2.717,'alpine')
    if i>3:b.block(x+1.432,-.067,z1-.346,.751,.181,3.397,'alpine')
 for d in [-1,1]:
  for j in range(5):b.block(d*(w*.5-.656),-.173,.293+4.576*j,.074,.282,4.561,'alpine')
 sweep(b,None,w,z,holes)
def floorplan(k):
 p,z=basics(k)
 r=Random(2198+int(k[-3:]))
 b=Mesh();hero=Mesh();outer=len(p.exterior.coords)-1
 reserve=[]
 for x,y,w,a,i in [(x,y,w,a,i)for i,(x,y,w,a)in enumerate(urban.loops(p))]:
  if w<2.78:
   b.block(x,y,.192,w+.031,.595,z-.204,red,a)
   continue
  front=(k==t2 and abs(x-55.73)<1.08 and w>54.531)
  end=(k==t2 and y<-176.7 and w>54.524)
  teaching=(k==t1 and y<-177.55 and w>28.382)
  entry=(k==t1 and abs(x+44.414)<1.4 and w>51.)
  m=hero if front or end or teaching or entry else b
  st=len(m.v)
  if front:chemistryfront(m,w,z,r);reserve.append('知化楼正门')
  elif end:chemend(m,w,z,r);reserve.append('知化楼东端')
  elif teaching:teachend(m,w,z,r,w>36.243);reserve.append('西综二大面'if w>36.243 else'西综二小面')
  else:
   basicrow(m,w,z,6,r,entry,i>=outer)
   if entry:
    reserve.append('西综二入口')
    for j in range(6):
     x0=(j-2.5)*9.033
     for n in range(5):
      m.block(x0,-.061,3.877+3.856*n,6.218,.322,.329,'西综 · 冷白涂层')
  place(m,st,x,y,.0,a)
 print('WESTPAIR',k,reserve,'gross',round(p.area*6,2),flush=True)
 assert len(reserve)==(2 if k==t2 else 3)
 wing(b,k,'庭院窗与侧墙','分开直窗和横窗，内庭一侧逐层补窗楣以及压边',orig2 if k==t2 else orig)
 if k==t2:wing(hero,k,'南入口、外挂阳台与东翼','按改造后门头和乳白色外挂阳台重做南面，东侧按冬季照片分列',renov)
 else:wing(hero,k,'白色线脚和入口','把东翼两组横向带窗与顶层窄窗放回正确的开间',aerial)
 return p,z
def roofgear(k,p,z):
 b=Mesh();r=Random(735995)
 if k==t1:
  for x,y,w,d in [(-95.904,-177.461,42.11,11.7),(-52.451,-150.328,13.221,53.13),(-89.95,-121.018,50.193,11.451)]:
   if w>d:
    for i in range(8):b.block(x+(i-3.5)*4.683,y,z+.013,.285,d,.444,'alpine2')
   else:
    for i in range(3):b.block(x+(i-1)*4.737,y,z+.013,.337,d,.361,'alpine2')
  for x,y,w,d,h in [(-51.322,-132.358,12.093,12.213,2.461),(-77.124,-122.541,21.161,6.237,1.968)]:
   b.block(x,y,z,w,d,h,red)
   b.block(x,y,z+h-.04,w+.348,d+.348,.286,'silver',top='roof')
 else:
  for x,y,w,d,h in [(72.1,-130.22,12.016,7.368,2.119),(98.293,-168.8,11.346,7.47,3.439),(107.4,-132.3,9.84,9.62,4.431)]:
   b.block(x,y,z,w,d,h,red)
   b.block(x,y,z+h-.04,w+.348,d+.348,.286,'silver',top='roof')
  for a,(cx,cy,n)in enumerate([(78.181,-171.286,9),(107.741,-151.232,5)]):
   for j in range(n):
    x=cx+3.986*(j-(n-1)*.5)*(a==0);y=cy+3.943*(j-(n-1)*.5)*(a==1)
    if not p.buffer(-1.635).contains(Point(x,y)):continue
    equipment(b,x,y,z+.013,a*pi/2,r)
 wing(b,k,'屋面','照航拍的窄顶梁和屋面设备位置，补上竖井、机座和女儿墙',aerial)
def equipment(b,x,y,z,a,r):
 steel='实验排风 · 低反射钢'
 st=len(b.v);h=r.uniform(1.178,1.683)
 for d in [-1,1]:b.block(d*.529,0,0,.17,2.353,.211,'lxJoint')
 b.block(0,0,.19,1.337,2.091,.887,'lxSilver')
 for j in range(6):b.block(.0,-1.058,.26+.134*j,1.151,.062,.068,'lxGrip')
 b.cyl(0,-.258,1.068,.491,.187,steel,18)
 b.cyl(0,-.258,1.231,.424,.061,'lxGrip',18)
 for j in range(7):
  b.block(.201*sin(j*pi/3.5),-.258+.201*cos(j*pi/3.5),1.282,.156,.367,.024,steel,-j*pi/3.5+.327)
 b.block(.0,.591,.953,.534,.556,h-.168,steel)
 b.block(.0,.591,h+.719,.608,.647,.111,'lxGrip')
 place(b,st,x,y,z,a)
def pair1():roofgear(t1,*floorplan(t1))
def pair2():roofgear(t2,*floorplan(t2))
def westpair():pair1();pair2()

