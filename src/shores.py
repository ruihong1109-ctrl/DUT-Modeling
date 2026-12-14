"""Bespoke shoreline components. Soft and hard edges use the same water datum."""
from font_paths import font_path
from lakeside import *
from shapely.wkt import loads as readwkt

def lakestone():
 from monument import lakestone as carve
 carve()
def rock(b,x,y,z,w,d,h,rr,col=None,angle=None):
 i=len(b.v)
 a=angle if angle!=None else rr.uniform(0,2*pi)
 n=rr.randint(5,8)
 c=col or rr.choice(['rock_s','rock_a','rock_l','rock_s','buff','rock_d'])
 pts=[(w*rr.uniform(.74,1.17)*cos(2*pi*j/n),d*rr.uniform(.77,1.16)*sin(2*pi*j/n))for j in range(n)]
 for k,(fraction,hh)in enumerate([(.75,-.79),(1,-.18),(.844,.405),(.434,.6)]):
  for xx,yy in pts:b.v.append((xx*fraction+rr.uniform(-.076,.076)*w,yy*fraction+rr.uniform(-.077,.077)*d,h*(hh+rr.uniform(-.124,.134))))
  if k:
   f=i+n*(k-1)
   for j in range(n):
    u=f+j;v=f+(j+1)%n
    b.face((u,v,v+n,u+n),c)
 b.face(range(i+n-1,i-1,-1),c)
 b.face(range(i+3*n,i+4*n),c)
 place(b,i,x,y,z,a)
 count['rocks']+=1
def angled(b,pg0,y0,y1,zbase,color,angle=.517):
 """Raked front face and a flat back supporting the lettering down to the plinth."""
 i=len(b.v)
 b.extrude(pg0,0,1,color)
 for j in range(i,len(b.v)):
  x,z,d=b.v[j]
  b.v[j]=(x,(1-d)*y1+d*(y0+sin(angle)*z),zbase+z*cos(angle))
def fourwalls():
 g=POND+'/荷花池与捐赠墙'
 q=Frame(-181.12,179.15,6.598,.694)
 rr=Random(1852)
 rec.chapter('彩虹桥下的捐赠墙','DONOR WALL',q.xyz(0,.05,1.07),15.33,22,-76,33,8,.55)
 # Dimensions and counts fitted to photographs of the completed donation wall.
 for i,c in enumerate(['36757b','38736d','4d9289','67a79b','5a817d','669187']):material('lakeglass'+str(i),c,.19,.21,.013,.126,3.72,.031,True)
 for i,c in enumerate(['cbcdc4','c4c6c0','b7c8c5','bbc7c3','d8d9cc','caccc4']):material('sandglass'+str(i),c,.25,.24,.015,.06,6,.018,True)
 for i,c in enumerate(['bd1d32','edbe0c','4687bc','659f31']):material('donor'+str(i),c,.29,.33)
 b=Mesh()
 b.block(0,.032,-.74,8.7,1.518,.951,'greystone',top='whitegranite')
 b.block(0,-.724,.013,8.579,.069,.191,'base')
 tight_text(b,'DALIAN UNIVERSITY OF TECHNOLOGY HONOR WALL',0,-.774,.117,7.29,.152,'brass',.023)
 for i in [-1,1]:
  b.block(i*3.963,-.777,.112,.45,.035,.019,'bronze')
  b.block(i*4.33,.021,-.037,.105,1.585,.281,'stone')
 b.block(0,0,.201,8.816,1.594,.056,'curb',top='greystone')
 q.put(b,'捐赠墙 · 石台和英文铭条',g)
 rec.take('用校友会概念图和完工近照一起定位石台、铭文和字母',7)
 a=.517;h=1.725;z0=.255;foil=-.561
 I=unary_union([box(-.791,0,.791,.246),box(-.61,.227,.61,h-.242),box(-.79,h-.252,.79,h)]).buffer(.061).buffer(-.061)
 D=box(-.788,0,.788,h).buffer(-.204).buffer(.204).union(box(-.788,0,.39,h))-box(-.16,.693,.16,1.057)
 U=(box(-.778,0,.778,h).buffer(-.216).buffer(.216).union(box(-.778,.64,.778,h))-(Point(0,h-.273).buffer(.156).union(box(-.156,h-.273,.156,h+1))))-box(-.106,.808,.106,.943)
 T=unary_union([box(-.858,h-.857,.858,h),box(-.537,0,.537,h-.721)])
 for d,shape in enumerate([I,D,U,T]):
  b=Mesh();x=(d-1.5)*2.081;color='donor'+str(d)
  # Moulded sidewalls have an open central aperture on D and U.
  angled(b,shape,foil+.037,.629,z0,color,a)
  inner=shape.buffer(-.046,join_style='mitre')
  rim=shape-inner
  def enamel(p,z,deep,metal):
   start0=len(b.v);b.extrude(p,z,deep,metal)
   for j in range(start0,len(b.v)):
    xx,zz,yy=b.v[j]
    b.v[j]=(xx,-yy,zz)
  i0=len(b.v)
  enamel(rim,-.045,.073,color)
  enamel(inner,-.04,.026,'frame' if d in (0,3)else 'greystone')
  # Water-green glass bricks or frosted panels laid out individually, cut to the letter.
  rows=(19,18,27,17)[d];pitch=(.131,.094,.109,.139)[d];dz=h/rows
  plaques=[]
  if d==1:
   for j in [-1,1]:
    for k in [-1,0,1]:
     plaques.append(box(.348*j-.161,.876+k*.228-.103,.348*j+.161,.876+k*.228+.103))
    plaques.append(box(-.159,.876+j*.275-.077,.159,.876+j*.275+.077))
  if d==3:
   for j in [-1,1]:
    for k in [-1,0,1]:
     plaques.append(box(.243*j-.187,.956+k*.397-.14,.243*j+.187,.956+k*.397+.14))
  tiles=inner-unary_union(plaques).buffer(.011)if plaques else inner
  style='lakeglass'if d in (0,3)else 'sandglass'
  pieces=0
  for r in range(rows):
   for k in range(-11,12):
    u=(k+(.467 if r%2 and d!=1 else 0))*pitch;v=r*dz
    if abs(u)>.971:continue
    pa=box(u-pitch*.5+.003,v+.0025,u+pitch*.5-.003,v+dz-.0025)
    if not tiles.contains(pa):pa=pa.intersection(tiles)
    if pa.area<.00048:continue
    enamel(pa,-.017,.034,style+str(rr.randrange(6)));pieces+=1
    if d in (1,2) and pa.area>.8*pitch*dz and r>1:
     b.block(u,-.019,v+dz*.54,pitch*rr.uniform(.46,.73),.004,.0049,'zinc')
     if d==1:b.block(u,-.019,v+dz*.29,pitch*.41,.004,.0024,'zinc')
  for pa in plaques:
   enamel(pa,-.023,.067,color if d==3 else 'silver')
   enamel(pa.buffer(-.014),.043,.012,'podgold' if d==3 else 'pewter')
   u,v=pa.centroid.coords[0]
   for off in [-.025,.037,.051]:
    b.block(u,-.057,v+off,.157 if off<0 else .109,.009,.0054,'bronzed' if d==3 else 'graphite')
   if d==3:b.block(u,-.062,v-.114,.132,.027,.048,'donor3')
  if d==0:
   for xx in (-.273,.273):
    for k in range(3):
     z=.357+.506*k
     b.tube((xx,-.011,z),(xx,-.076,z),.243,color,44)
     b.tube((xx,-.073,z),(xx,-.083,z),.221,'podgold',44)
     b.tube((xx,-.079,z),(xx,-.088,z),.198,'bronze',44)
     for l,wd in enumerate([.118,.157,.091]):b.block(xx,-.09,z+.038-l*.042,wd,.004,.006,'bronzed')
  tilted(b,i0,(0,0,0),'X',-a)
  place(b,i0,0,foil,z0)
  place(b,0,x,0,0)
  q.put(b,'捐赠墙 · '+('I','D','U','T')[d]+' 区',g,info={'构造图':'https://alumni.dlut.edu.cn/info/1004/12152.htm','完工图':'https://xygzc.dlut.edu.cn/info/1034/11028.htm','模型分块数':pieces,'处理方式':'玻璃砖和铜牌按图推定，铭牌文字以纹线简化。'})
  count['glassblocks']+=pieces
  rec.take('用模压侧板和切边玻璃砖组成 '+('I','D','U','T')[d]+' 区，嵌装铭牌',7)
 b=Mesh()
 ln=curve([q.xy(-5.39,-.36),q.xy(-4.64,-1.45),q.xy(-2.16,-1.83),q.xy(1.94,-1.83),q.xy(5.34,-1.42),(-171.02,185.16),(-163.53,189.85),(-157.32,191.45)])
 for t in np.arange(0,ln.length,.518):
  x,y,a=section(ln,t)
  pg0=at(box(-.162,-.64,.162,.64),x,y,a)
  if waters.distance(pg0)<.51:continue
  zz=elev(x,y)
  b.block(x,y,zz-.166,.338,1.3,.212,'greystone',a,'whitegranite')
 b.emit('捐赠墙 · 间隔步石',g,origin=q.xyz(0,0,.069))
 rec.take('按完工图沿岸安放间隔石板，留出牡丹花床',7)
 b=Mesh()
 for x0,y0 in [(-182.07,174.79),(-165.7,189.48)]:
  parksmalllight(b,x0,y0,elev(x0,y0),2.476)
 b.emit('捐赠墙 · 立灯',g,origin=q.xyz(0,0,.014))
 rec.take('沿荷花池岸布置两组锥形低灯',7,True,True)
def banks():
 g=POND+'/亲水岸线'
 rec.chapter('驳岸、石堰和浅滩','THE WATER EDGE',(-121,105,6),239,53,-31,23,7,.13)
 rr=Random(4226)
 b=Mesh()
 for ln in [LineString([(-123,23),(-114.5,22.4),(-103,21.9),(-93.95,21.6),(-83.4,20.7)]),LineString([(-146.3,70.3),(-140.4,69.6),(-133.5,69.92),(-127.04,69.4)])]:
  for t in np.arange(.04,ln.length,.941):
   x,y,a=section(ln,t)
   if waters.distance(Point(x,y))>.53:continue
   rock(b,x,y,5.927,.78,rr.uniform(.37,.78),rr.uniform(.37,.59),rr,'rock_l',a)
   if rr.random()<.64:rock(b,x+rr.uniform(-.3,.3),y-.67,5.786,.52,.37,.39,rr,'buff',a)
 b.emit('浅滩 · 两道横向叠石',g,origin=(-116,42,6.2));rec.take('按航拍位置横置两道石堰，错开石缝',7)
 from riprap import surround
 surround()
 b=Mesh();pts=[(-136,156),(-124,160.4),(-107,165.7),(-77.6,173.2),(-69.3,134),(-72,85),(-72.66,59.55),(-136,42),(-155,89),(-92,27),(-67,21)]
 for x,y in pts:
  pt=nearest_points(edges,Point(x,y))[0]
  for k in range(rr.randint(5,14)):
   pp=nearest_points(edges,Point(pt.x+rr.gauss(0,2),pt.y+rr.gauss(0,1.36)))[0]
   rock(b,pp.x,pp.y,5.882,rr.uniform(.34,.78),rr.uniform(.32,.65),rr.uniform(.4,.85),rr)
 b.emit('不规则驳岸 · 零星岸石',g,origin=(-122,81,5.861));rec.take('逐组安放岸石，露出部分水下岩面',6)
 b=Mesh()
 # A narrow strip of sand connects the bank top to the lake through the triangulated shore.
 for ln in lines(waters.intersection(box(-187,-4,-56,177)).boundary):
  for a,c in zip(ln.coords,ln.coords[1:]):
   if math.dist(a,c)<.16 or edges.distance(Point(mid(a,c)))>.1:continue
   if a[1]<.1 or c[0]<-186:continue
   aa=atan2(c[1]-a[1],c[0]-a[0])
   xx,yy=move2(*mid(a,c),aa,0,.33)
   sig=1 if not waters.contains(Point(xx,yy))else -1
   q1=move2(*a,aa,0,.36*sig);q2=move2(*c,aa,0,.36*sig)
   b.poly([(*a,5.892),(*c,5.892),(*q2,6.017),(*q1,6.017)],rr.choice(['rock_a','rock_s','stonebrick','rock_a']))
 b.emit('自然岸线 · 水边沙砾',g,origin=(-120,78,5.91))
 rec.take('以细窄沙砾层衔接湖水和两边草坡',7)
def slope_dut():
 g=POND+'/西岸叠台'
 q=Frame(*hedge_origin,7.15,hedge_axis)
 rec.chapter('西山生活区的观景台','WEST BANK',(-183.7,122.3,9.1),85,26,-29,36,9,.235)
 b=Mesh();b.block(0,4.11,-.36,21.39,8.24,.48,'park',top='grass')
 for x,c in zip((-6.74,0,6.74),'DUT'):
  p=glyph(c,font_path('Supplemental/Arial Bold.ttf'))
  l,d,r,t=p.bounds;p=scale(translate(p,-(l+r)*.5,-(d+t)*.5),5.69/(r-l),5.91/(t-d),origin=(0,0))
  p=translate(p,x,4.21);b.extrude(p,.089,.39,'juniper','hedge')
  for ln in lines(p.boundary):
   for t0 in np.arange(.1,ln.length,.27):
    pp=ln.interpolate(t0);b.sphere(pp.x,pp.y,.446,.16,.16,.148,'hedge',6,4,False,.218,rng_l)
 for x in [-10.6,10.6]:b.block(x,4,.02,.24,8.3,.21,'grey')
 for t in (0,8.21):b.block(0,t,.053,21.29,.224,.21,'plaster')
 for i,(x,y,z)in enumerate(b.v):b.v[i]=(x,y,z+.465*y)
 q.put(b,'绿篱 · DUT 字样',g,info={'现场参考':'https://news.dlut.edu.cn/info/1022/159115.htm'})
 rec.take('按草坡倾角修剪 DUT 字形绿篱',8)
 b=Mesh();q=Frame(-176.2,111.27,7.13,pi*.5+.376)
 b.extrude(box(-11.23,-7.45,11.6,9.62).buffer(-2.6,join_style=3).buffer(2.6,join_style=3),-1.66,1.642,'bridge_wall','greystone')
 b.block(0,-7.77,-.666,10.67,4.21,.676,'whitegranite',top='stonebrick')
 for x in np.arange(-4.96,5.,1.93):
  b.block(x,-9.1,-2.69,.31,.45,2.33,'stone')
  b.block(x,-7.79,-2.69,.31,.45,2.33,'stone')
 for y in np.arange(-9.67,-5.97,.2):b.block(0,y,.022,10.55,.191,.049,'deck_3')
 bridge_guard(b,(-5.24,-9.73,.059),(5.24,-9.73,.059),'white','white',1.031,1.34,1)
 for side in [-1,1]:
  bridge_guard(b,(5.24*side,-9.73,.064),(5.24*side,-6.15,.064),'white','white',1.04,1.36,1)
  bridge_guard(b,(10.86*side,-4.56,.035),(10.86*side,7.28,.035),'white','white',1.112,1.44,1)
  bridge_guard(b,(10.86*side,-4.56,.035),(5.24*side,-7.11,.035),'white','white',1.112,1.44,1)
 q.put(b,'西岸 · 低层亲水平台与白栏杆',g);rec.take('在西岸伸出木质平台，埋入支柱和白栏杆',7)
 b=Mesh()
 for j in range(7):
  shell=box(-10.79+j*.23,-5.52+j*.667,10.79-j*.23,7.44).buffer(-2.26).buffer(2.26,quad_segs=1)
  b.extrude(shell,-.062,.087+.17*(j+1),'stonebrick','slate')
  for xx in (-4,4):b.block(xx,-5.21+j*.664,.17*(j+1)+.028,6.06,.59,.036,'warmgrey')
 q.put(b,'西岸 · 第一组扇形座阶',g);rec.take('叠合前七级宽踏步并在转角处切边',6)
 b=Mesh()
 b.block(0,5,.04,18.18,8.43,1.237,'whitegranite',top='pavers')
 for d in [-1,1]:
  b.block(5.9*d,4,1.25,5.81,4.46,.48,'whitegranite',top='park')
  bench(b,d*5.9,1.54,1.274,0,4.52,'deck_3',False)
  for i in [-1,0,1]:b.sphere(5.9*d+1.42*i,4,1.81,1,1.21,.43,'topiary',8,5,False,.23,rng_l)
 steps(b,0,2.11,1.26,4.19,5.11,2.27,14,'stonebrick')
 b.block(0,10.07,.049,5.83,5.78,3.49,'white',top='pavers')
 for side in (-1,1):
  b.block(side*6,10.39,.041,6.54,5.41,3.53,'white',top='grey')
  b.block(side*6,10.39,3.558,5.81,4.67,.352,'ivorytile',top='green')
  bridge_guard(b,(2.97*side,7.69,3.553),(9.15*side,7.69,3.553),'white','white',1.15,1.41,1)
  bridge_guard(b,(9.15*side,7.69,3.55),(9.15*side,12.92,3.55),'white','white',1.16,1.56,1)
  railing(b,(side*2.11,2.28,1.44),(side*2.11,7.07,3.49),1.03,'white')
 q.put(b,'西岸 · 上层观景台与树池',g);rec.take('向西连接上层观景台、长凳与树池',7)
 b=Mesh()
 for side in [-1,1]:
  for k in range(4):
   b.block(side*6.07,13.39+k*.617,-.38,6.91,.649,3.931-.054*k,'whitegranite',top='stonebrick')
  for j in range(3):b.sphere(side*6.12+(j-1)*1.91,11.81,3.96,1.17,.725,.41,'hedge',8,4,False,.25,rng_l)
 bridge_guard(b,(-2.67,12.87,3.52),(2.67,12.87,3.52),'white','white',1.074,1.25,1)
 q.put(b,'西岸 · 林下步道接驳',g);rec.take('连接林下步道和上层平台',7,True,True)
def waterfront():
 banks();slope_dut();fourwalls();lakestone()

