"""Entrance square and service grounds. Surfaces are graded to the two lobbies."""
from hcteach import *
from paving import *
cgt='11 · 学院广场'
cgg='12 · 门前花园'
cpr='13 · 停车与北街'
hr=Random(811)
shrub=['darkleaf','juniper','gplant0','gplant3','gplant4','gplant6']
yellow=['hedge','gplant3','gplant5','gplant7','gplant10']
def glevel(x,y):return -.286+np.maximum(0,y-1.4)*.01364+np.minimum(0,y-1.4)*.000643
def court():
 rec.chapter('铺出学院前的石纹','ENTRANCE PLAZA',hc.xyz(-53.627,7.277,1.904),77.418,44,142,51,8,.22)
 exclude(hc,entry.buffer(.913));handwalk(hc,grounds.union(entry))
 for k,c in enumerate(['d6bda3','cfb295','d7b495','d9b698','d5b49b','d3b9a0','d6b59e','d2b99f']):
  material('hcPaver'+str(k),c,.638,.026,0,.271,7.87,.0024)
 for k,c in {'hcBand':'aaa9a4','hcTread':'807973','hcGroove':'75665c','hcDrain':'363334','hcName':'423d3b','hcSign':'d4d1c7','hcSky':'506672','hcBark':'604e42','hcWell':'bbb6aa'}.items():
  material(k,c,.574,.173 if k=='hcName'else .031,0,.19,6.983,.0035)
 b=Mesh()
 for slab in [box(-101,-56,5,1.4),box(-101,1.4,5,37)]:
  g=entry.intersection(slab)
  b.extrude(g,-.572,.548,'hcCap','jointgrey')
 patchheight(b,0,glevel)
 register(b,'广场 · 西入口弧形场地',cgt,'四周接道路和楼前台阶，以折坡衔接门廊标高')
 # The architect's photograph gives 2.2m per band, six warm rows between narrow grey inlays.
 for k in range(3):
  b=Mesh()
  area=pgflag.intersection(box(-90+k*27,-45,-90+(k+1)*27,33))
  def pattern(i,j,x,y):
   if i%8==3:return 'hcBand'
   return 'hcPaver'+str(hr.randrange(8))
  tessellate(b,area,.004,.2778,.588,pattern,(wcx+.139,0),0,lambda i,j,x,y:2 if -10.84<y<7.826 and abs(x)<15.087 else 1,.0,pitch=.0075,base=False)
  patchheight(b,0,glevel)
  register(b,'广场 · 纵带铺砖 %d'%(k+1),cgt,'按铺装带定位玫瑰色石砖，花池边缘单独切砖')
 b=Mesh()
 for i in range(-15,16):
  x=wcx+i*2.2224
  # Narrow flush drainage stripes and the grating at the street edge.
  for ln in lines(LineString([(x,-38),(x,33)]).intersection(pgflag)):
   for a,p in zip(segmentize(ln,.992).coords,list(segmentize(ln,.992).coords)[1:]):
    b.beam((a[0],a[1],.006),(p[0],p[1],.006),.054,'hcTread',.004)
    b.beam((a[0]+.004,a[1],.009),(p[0]+.004,p[1],.009),.011,'hcGroove',.004)
 line=LineString([(-68.391,-34.474),(-38.513,-34.767)])
 for j in range(411):
  x,y,a=section(line,line.length*j/411)
  b.block(x,y,-.064,.074,.421,.071,'hcDrain',a)
  b.block(x,y,.007,.017,.418,.006,'hcCap',a)
 for ln in lines(entry.boundary):splitstones(b,ln,.003,.141,.24,.779)
 patchheight(b,0,glevel)
 register(b,'广场 · 嵌条和截水篦子',cgt,'穿插深色条石，沿街接入有细孔的截水沟')
 b=Mesh()
 for g in [longbed,*linebeds]:
  bed(b,g,.126,'moss','hcStone',.472,.172)
  for ln in lines(g.exterior):splitstones(b,ln,.127,.156,.181,.675)
 patchheight(b,0,glevel)
 register(b,'广场 · 六道长花池和椭圆树岛',cgt,'制作椭圆花池与六条并列的花池，错缝接路缘石')
 b=Mesh()
 for k,t in enumerate([-17.521,-11.923,-6.169,6.169,11.923,17.521]):
  x=wcx+t
  for yy in [15.234,21.517]:
   z=float(glevel(x,yy))+.063
   import hedgerow
   from hedgeball import shrub as ball
   ball(HC+'/'+cgt+'/井旁黄杨',hc.xyz(x,yy,z+.015),(1.844,1.911,1.268),'青',k%2,0,k*2.416+yy)
  for d in [-1,1]:
   hedgerow.run(hc,HC+'/'+cgt+'/井旁黄杨',x+d*.837,18.429,lambda x,y:glevel(x,y)+.078,8.011,.44,.411,'常青',0,pi/2,k*253+d)
  # The low rectangular light wells alternate clipped shrubs.
  y=18.437;h=float(glevel(x,y))
  b.block(x,y,h+.069,1.437,3.999,.509,'hcIron',top='hcSky')
  for d in [-1,1]:
   for i in [-1,0,1]:
    b.block(x+d*.722,y+i*1.286,h+.162,.036,1.236,.373,'hcWell')
   b.block(x+d*.766,y,h+.567,.093,4.159,.067,'hcFrame')
   b.block(x,y+2.017*d,h+.568,1.597,.084,.057,'hcFrame')
  for i in range(3):b.block(x,y+(i-1)*1.295,h+.579,1.427,1.257,.025,'hcSky')
 register(b,'广场 · 灌木球与地下采光井',cgt,'在长花池中安放地下采光井，两头补修剪成球的灌木')
 b=Mesh()
 from semgarden import closeplant
 closeplant(b)
 register(b,'广场 · 树岛植被',cgt,'叠放两圈低篱，按近照分出造型柏和新植阔叶树，给树干加三脚撑')
 b=Mesh()
 y=.62;z=float(glevel(wcx,y))+.078
 # Grey granite ME monogram with separately modelled bevel and round shadow gap.
 from semcrest import gardenword
 gardenword(b)
 for u in [-3.896,3.496]:
  b.block(u,-1.209,.092,.449,.274,.142,'hcIron')
  b.block(u,-1.219,.23,.396,.232,.025,'hcThin')
 place(b,0,wcx,y,z)
 register(b,'广场 · 经管学院石材标志',cgt,'按合影复核院名标志，分出石材字母与两行立体字',True)
def orientflag(b,x,y,z,a=0):
 j=len(b.v)
 b.block(0,0,0,1.061,.32,4.844,'hcSign',top='hcStone')
 b.block(0,0,-.274,1.2,.437,.331,'hcStone')
 hslogo(b,0,-.178,4.224,.366)
 sign(b,'大连理工大学',0,-.166,3.641,.951,.14,'indigo',.028)
 for i,ch in enumerate('经济管理学院'):
  sign(b,ch,.066,-.166,3.316-.366*i,.327,.331,'indigo',.029)
 for d in [-1,1]:b.block(d*.274,-.17,1.289,.013,.022,2.215,'indigo')
 place(b,j,x,y,z,a)
def postsupport(b,x,y,z,ht=2.533):
 for d in range(3):
  az=1.047+d*2.094;a=(x+.974*cos(az),y+.974*sin(az),z)
  c=(x+.134*cos(az),y+.134*sin(az),z+ht)
  b.tube(a,c,.038,'timber',6,.034)
 for z0 in [z+ht-.121,z+ht-.046]:b.cyl(x,y,z0,.143,.05,'hcIron',12)
def sidebeds():
 rec.chapter('校门花园与低处路口','APPROACH AND GARDEN',hc.xyz(-40.802,-6.819,4.883),121.551,36,220,49,5,.264)
 b=Mesh()
 pad=box(-85.024,-12.412,-22.838,27.526)
 behind=pad-entry-hcfoot
 for g in parts(behind):
  if g.area>.032:b.extrude(g,-.91,.773,'hcStone','grass')
 for pool in [grove1,grove2]:
  g=pool.intersection(box(-94.817,-34.243,-11.484,2.597))-entry
  b.extrude(g,-1.751,1.613,'hcCap','grass')
  kerb(b,g,-.13,.241,.164,'hcStone')
  exclude(hc,g)
 for t in [(-83.937,-8.271,10.22),(-82.157,-2.734,8.94),(-82.134,11.796,10.467),(-82.119,16.713,10.418),(-82.126,21.087,9.853),(-84.47,24.532,10.249),(-20.87,5.162,9.777),(-16.311,-7.647,8.822),(-22.267,16.563,9.381),(-11.36,17.075,9.521)]:
  x,y,h=t
  z=float(glevel(x,y))+.134 if entry.contains(Point(x,y))or -82.5<x<-81.9 else -.137
  z=max(z,-.137)
  specimen(hc,x,y,z-.073,'ginkgo'if x<-14 else 'plane',h,hr.uniform(3.181,5.247),zone=HC)
  size=1.019 if not (-23<x<-15) else .876
  island=(-82.5<x<-81.9)
  if not island:bed(b,box(x-size,y-size,x+size,y+size),z+.046,'moss','hcStone',.438,.136,mod=1)
  postsupport(b,x,y,z)
  # Shrubs around the tree openings conceal the root collars.
  for k in range(0 if island else 6):
   a0=k*pi/3
   clipped_shrub(b,x+.741*cos(a0),y+.724*sin(a0),z-.041,.841,.757,.548,shrub,hr,0)
 for i in range(4):
  for d in [-1,1]:
   x=wcx+d*(22.288+3.398*i);y=-14.583-4.036*i
   if not entry.contains(Point(x,y)):
    specimen(hc,x,y,-.162,'pine'if i%2 else'plane',hr.uniform(7.331,10.87),hr.uniform(4.58,6.161),zone=HC)
 for y in [-29.,-22.1,-15.931,-9.47]:
  for x in [-76.078,-87.754,-31.711,-21.241]:
   u=x+hr.uniform(-1.017,1.133)
   if y>-10 and x<-86:u=-86.087
   if y==-15.931 and x in (-76.078,-31.711):continue
   if y==-29. and x in (-87.754,-21.241):continue
   specimen(hc,u,y,-.206,'maple' if y>-21 else 'plane',hr.uniform(7.003,9.47),hr.uniform(3.648,5.581),zone=HC)
 register(b,'两翼花池和树撑',cgg,'给广场两端铺土，按实景排下银杏、黑松和三角支撑')
 b=Mesh()
 from semgarden import periphery
 periphery()
 for x0,y0,z0,w,h in [(-83.039,-1.363,-.227,2.331,1.243),(-82.76,8.219,-.181,2.315,1.376),(-82.877,14.202,-.181,2.117,1.234),(-80.714,-3.265,-.189,2.175,1.168),(-34.547,-3.316,-.182,2.174,1.686)]:
  from hedgeball import shrub as ball
  z1=max(-.139,float(glevel(x0,y0))+.134) if x0<-76 else -.138
  ball(HC+'/'+cgg+'/路角绿球',hc.xyz(x0,y0,z1),(w,w,h),'青',int(w*100)%2,0,y0)
 for x0,y0 in [(-72.379,-25.316),(-35.549,-26.121),(-70.064,-14.122),(-37.127,-8.922)]:
  specimen(hc,x0,y0,-.221,'redmaple',4.218,4.607,zone=HC)
 for x0 in [-70.282,-37.784]:
  park_lamp(b,x0,-31.115,-.329,4.16,m='palealum')
 orientflag(b,-35.672,-31.867,-.167,-.22)
 b.block(-72.818,-32.44,-.382,1.148,.219,2.332,'indigo',top='silver')
 for d in [-1,1]:b.cyl(-72.818+.429*d,-32.374,-.551,.052,2.531,'silver',9)
 for i,tx in enumerate(['凌水校区','经济管理学院','海川楼','修齐路']):sign(b,tx,-72.818,-32.554,1.644-.338*i,.956,.139,'white',.025)
 register(b,'临街小灌木和路牌',cgg,'沿花池轮廓种植低矮色块，补上直立院名牌与路牌')
 b=Mesh()
 # Footpath around the octagon with a grade drop towards the eastern terrace.
 g=hcoct.buffer(3.863,join_style='mitre')-hcoct.buffer(.014,join_style='mitre')
 g=g.intersection(box(-24,-24,24,16.028))-entry
 g=g.union(box(-7.083,-28.42,7.069,-16.65)).union(box(16.782,-4.149,22.481,4.086))
 tessellate(b,g,-.457,.662,.432,'grainlight',stagger=.5,detail=1,pitch=.011)
 b.extrude(g,-3.16,2.579,'hcCap','hcStone')
 b.block(0,-24.389,-1.277,14.429,8.875,.811,'hcCap')
 b.extrude((hcoct.buffer(3.89,join_style='mitre')-hcoct.buffer(3.773,join_style='mitre')).intersection(box(9.505,6.16,23,16.098)),-2.35,1.88,'hcGrey','hcStone')
 for d in [-1,1]:
  park_lamp(b,5.012*d,-19.78,-.441,3.728,m='anodized')
  clipped_shrub(b,4.615*d,-17.536,-.451,2.679,1.72,1.082,shrub,hr,1)
  for p in [Point(8.186*d,-17.296),Point(17.485,7.295*d)]:
   specimen(hc,p.x,p.y,-.457,'pine',6.263,3.761,zone=HC)
 exclude(hc,g);handwalk(hc,g)
 register(b,'八角楼前台阶和环形铺地',cgg,'绕正八边形外墙铺小块石材，按转角裁出斜边')
 b=Mesh()
 low=box(13.218,13.773,26.93,37.841)
 circ=Point(20.224,25.081).buffer(2.06,quad_segs=22)
 tessellate(b,low-circ,-1.781,.312,.673,lambda i,j,x,y:'hcBand' if j%4==1 else 'hcPaver4',detail=1)
 bed(b,circ,-1.694,'moss','hcStone',.237)
 for i in range(16):
  a=i*2*pi/16
  clipped_shrub(b,20.224+1.371*cos(a),25.081+1.371*sin(a),-1.762,1.071,1.044,.64,shrub,hr,0)
 clipped_shrub(b,20.221,25.081,-1.761,2.709,2.671,.715,shrub,hr,1)
 for y in [15.168,35.228]:
  p=box(10.01,y-.853,18.321,y+.853)
  bed(b,p,-1.637,'park','hcStone',.472)
  specimen(hc,14.221,y,-1.72,'plane',8.37,3.628,zone=HC)
  park_lamp(b,15.812,y,-1.646,3.641,m='anodized')
  for u in [12.75,13.668,16.756]:clipped_shrub(b,u,y,-1.696,1.226,1.26,1.096,shrub,hr,1)
 exclude(hc,low);handwalk(hc,low)
 register(b,'南侧路口的小花池',cgg,'在南侧台阶下接横向条纹和一圈灌木，四周留出通道',True)


def services():
 rec.chapter('北侧实验区与慢行道','REAR COURTS',hc.xyz(-111.37,18.18,5.927),260.193,53,165,71,4,.223)
 b=Mesh()
 def strip(points,width,m,lift=.053,lip=False):
  line=curve(points,1.058)
  k0=len(b.v)
  p0=None
  for j in range(len(line.coords)):
   center0=line.coords[j];u,v,a=section(line,line.project(Point(center0)))
   row=[(*move2(u,v,a,0,x0),lift)for x0 in np.linspace(-width/2,width/2,7)]
   if p0 is not None:
    for i in range(6):
     b.poly([p0[i],row[i],row[i+1],p0[i+1]],m)
   p0=row
  drape(b,k0,hc)
  if lip:
   for d in [-1,1]:kerbline(b,line.offset_curve(d*width*.5),hc,.142,.184,'hcCap',unit=1.124)
  exclude(hc,line.buffer(width*.5));handwalk(hc,line.buffer(width*.56))
 # Service drive rises under the connecting bar; keep the open arch path unobstructed.
 strip([(-92.524,-40.229),(-95.485,-32.679),(-104.541,-25.162),(-119.619,-24.923),(-126.518,-19.283),(-128.232,-10.323),(-128.14,-.268),(-128.211,9.471),(-122.183,17.432),(-120.318,24.37),(-118.614,52.667),(-116.118,67.373),(-106.131,74.625),(-95.84,76.031)],5.716,'asphalt',.072)
 strip([(-220.911,-51.651),(-220.921,-38.294),(-219.16,-29.169),(-203.674,-25.137),(-171.684,-25.064),(-136.975,-25.291),(-119.619,-24.923)],5.495,'asphalt',.083)
 strip([(-215.417,-21.218),(-183.143,-21.177),(-155.321,-21.421),(-140.688,-21.392),(-130.552,-18.03)],2.233,'hcStone',.101)
 strip([(-220.927,-41.143),(-152.617,-37.889),(-99.189,-30.479),(-77.872,-30.121),(-68.297,-30.358)],2.711,'path',.096)
 strip([(-38.227,-30.813),(-25.164,-31.661),(-4.099,-35.862),(5.613,-36.764),(16.669,-32.719),(23.741,-23.727),(25.814,-9.526),(26.929,5.736),(27.211,23.38),(27.36,28.701)],3.317,'hcStone',.113)
 strip([(-.027,-36.198),(-.058,-27.881)],9.861,'hcStone',.082)
 strip([(29.18,-53.377),(31.26,-27.18),(31.71,8.857),(31.053,32.826),(28.306,59.691),(21.041,73.84),(-8.07,74.843),(-41.615,76.334)],5.686,'asphalt',.103)
 strip([(30.881,31.087),(40.981,29.657),(46.713,32.014)],5.441,'asphalt',.116)
 register(b,'支路 · 环路和临街步道',cpr,'将实验翼下面的通道接到东西两侧支路，补足校园步道')
 b=Mesh()
 # Retaining course and short ramps join the two floor levels to the crossing.
 for d in [-1,1]:
  for x in [-135.931,-120.327]:
   b.block(x,d*2.397-.519,-.794,7.672,.236,1.664,'hcStone',top='hcCap')
  for j in range(15):
   t=j/15;x=-128.138;v=d*(2.427+4.648*t)-.519
   h=.744+min(0.,elev(*hc.xy(x,v))-hc.z-.61)*t-.053*t
   b.block(x,v,h-.33,5.957,.343,.33,'hcCap',top='hcStone')
 b.block(-180.776,-17.987,.141,8.537,6.743,.536,'hcCap',top='hcStone')
 pave_rect(b,-180.784,-17.918,.714,8.508,6.674,'grainlight',(.66,.846),1,seed=493)
 for x in [-206.028,-198.748,-191.529,-172.553,-165.093,-157.479]:
  loc=box(x-2.577,-20.583,x+2.438,-17.461)
  bed(b,loc,.867,'grass','hcStone',.57)
  specimen(hc,x,-19.222,.786,'plane',hr.uniform(6.184,8.978),hr.uniform(3.442,5.821),zone=HC)
  postsupport(b,x,-19.222,.786)
 for x in [-212,-196,-185,-170,-151,-135,-121,-103]:
  y=-22.033;park_lamp(b,x,y,elev(*hc.xy(x,y))-hc.z,4.543,m='hcCap')
 register(b,'实验区 · 台地和绿带',cpr,'在北侧补窄花坛与庭灯，找平入口石台与支路交界')
 b=Mesh()
 # East parking court. Emit marked bays for later vehicle placement.
 from hardscape import carsites
 for x,y,n,a,lot in stallrows:
  st=len(b.v);w=stallwidth
  for i in range(n):
   u=(i-(n-1)/2)*w
   for j in range(4):b.block(u,(j-1.5)*1.361,-.411,w+.008,1.365,.521,'hcCap',top='hcBasalt')
   b.block(u,-2.567,.112,w,.112,.017,'mark')
   b.block(u,-1.996,.129,1.77,.166,.156,'rubber')
   for d in [-1,1]:b.block(u+.63*d,-1.994,.255,.306,.148,.031,'ochre')
   ax,ay=move2(x,y,a,u,0)
   if hr.random()<.567:
    wx,wy0=hc.xy(ax,ay);carsites.append((wx,wy0,float(parking_grade(ax,ay,lot))+.11,hc.a+a+pi,HC))
  for j in range(n+1):
   for k in range(5):b.block((j-n/2)*w,1.048*(k-2),.115,.103,1.058,.014,'mark')
  place(b,st,x,y,0,a);patchheight(b,st,lambda u,v:parking_grade(u,v,lot)-hc.z)
  exclude(hc,rect(x,y,n*w,5.58,a))
 curb=Mesh()
 for x,y in treeslots:
  z=parking_grade(x,y,0)-hc.z
  b0=len(curb.v)
  bed(curb,box(x-.877,y-2.626,x+.877,y+2.626),.206,'mulch','hcStone',.472,.142,mod=1)
  patchheight(curb,b0,lambda u,v:parking_grade(u,v,0)-hc.z)
  specimen(hc,x,y,z+.158,'plane',hr.uniform(7.23,9.84),hr.uniform(4.37,6.663),zone=HC)
  for d in [-1,1]:
   clipped_shrub(curb,x,y+1.523*d,z+.138,1.307,1.567,.761,shrub,hr,0)
 register(curb,'后场 · 排水坡和树池',cpr,'分开停车位和悬铃木的根域，树池顺停车面横坡落位')
 register(b,'停车场 · 车位和挡车器',cpr,'按总图位置划线，布置挡车器，留出树池和车道',True)
def groundsbuild():
 court();sidebeds();services()

