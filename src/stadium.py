"""Lingshui, central athletics field. Geometry in metres.
Track dimensions based on the 400 m World Athletics drawing. Centre field and
terraces follow the 2026 overhead and oblique views, rather than the west pitch.
"""
from craft import *
from sport import strip
Q=Frame(463,-509.5,.95,.011)
G=SPORT+'/中心体育场'
H=42.195;R=36.50;W=1.22;Z=.111
def surf():
 if 'EPDM'in mats:return
 for k,c,rough,grain,sc,mm in [
  ('EPDM','3e83a1',.792,.197,.685,1.5),('apronRed','bd5842',.831,.223,.911,2),
  ('stadiumMark','f4f4ea',.634,.107,7.4,.7),('laneGreen','70b7a8',.699,.211,12,1),
  ('sodA','668923',.902,.576,.364,26),('sodB','6c8f29',.902,.58,.364,26),
  ('bleachB','6cadd5',.59,.18,6.5,2),('bleachG','9fcdab',.59,.177,5.29,2),
  ('bleachY','ddbf75',.627,.211,6.71,2),('bleachR','bf4d45',.647,.14,5.66,2),
  ('bleachU','89bdde',.62,.165,7.48,2),('bleachS','e6e2d7',.722,.197,7.411,2)]:
  mat=material(k,c,rough,0,0,grain,sc,mm*.001)
  if k not in ('sodA','sodB','EPDM','apronRed'):continue
  nt=mat.node_tree;n=nt.nodes;wire=nt.links.new
  tex=next(no for no in n if no.type=='TEX_COORD')
  bu=next(no for no in n if no.type=='BUMP')
  no=n.new('ShaderNodeTexNoise');no.location=(-679,-220)
  no.inputs['Scale'].default_value=13.683 if 'sod'in k else 63.87
  no.inputs['Roughness'].default_value=.74
  no.inputs['Detail'].default_value=3
  wire(tex.outputs['Object'],no.inputs['Vector']);wire(no.outputs['Fac'],bu.inputs['Height'])
def send(b,n,t,d=6,info=None):
 ob=Q.put(b,n,G,info=info)
 rec.take(t,d);return ob
def capsule(r):return LineString([(0,-H),(0,H)]).buffer(r,quad_segs=120)
def raised(b,g,z,m):
 lay(b,g,z,m)
def athletics():
 surf()
 rec.chapter('蓝跑道与天然草坪','CENTRAL TRACK',Q.xyz(0,0,0),242,58,162,22,6,.213)
 b=Mesh()
 d=capsule(50.66).union(box(-49.81,-61.1,-35.5,63.9)).union(box(0,-H,50.41,H))
 d=d.union(capsule(52.24).intersection(box(-37,-96,32,96)))
 track=(capsule(R+8*W+1.0)-capsule(R)).union(box(-47.58,-59.51,-R,61.50)).union(box(-47.58,60.418,-40.091,65.79))
 grass=box(-34.19,-51.54,34.19,51.54)
 b.extrude(d,-.43,.43+Z-.035,'base')
 b.extrude(d-track-grass,Z-.036,.036,'apronRed')
 b.extrude(track,Z-.035,.035,'EPDM')
 for j in range(18):
  b.block(0,(j-8.5)*103.08/18,Z-.043,68.38,103.08/18,.066,'sod'+('A' if j%2==0 else 'B'))
 b.extrude(capsule(R)-capsule(R-.056),Z-.005,.052,'sportwhite')
 for i in range(4):
  y=(-1 if i<2 else 1)*H
  a=0 if i==0 else pi if i==1 else -pi if i==2 else 0
  b.cyl((R-.188)*cos(a),y,Z,.061,.012,'iron',12)
 send(b,'中心场 · 八道基层与草皮','按八道尺寸构建蓝色面层和两端的红色半圆区',8,
   {'直道长度 m':2*H,'内缘半径 m':R,'分道宽 m':W,'测量线长度 m':2*pi*(R+.3)+4*H,'资料':'https://tycgzx.dlut.edu.cn/info/1020/4114.htm'})
 b=Mesh()
 def mark(p,m='stadiumMark',width=.05,h=.0023):strip(b,p,width,m,Z+h)
 for j in range(9):
  r=R+W*j
  raised(b,capsule(r+.025)-capsule(r-.025),Z+.002,'stadiumMark')
  for side,lim in [(1,61.47),(-1,49.34)]:
   mark([(-r,side*H),(-r,lim*side)])
 mark([(-R,61.47),(-R-8*W,61.47)])
 mark([(-40.15,65.705),(-47.447,65.705)])
 for y in [-H+4.8,-H,100-H]:
  if y<62:mark([(-R,y),(-R-8*W,y)])
 for j in range(8):
  r=R+j*W
  dm=r+(.3 if not j else .2)
  for side in [1,-1]:
   delta=pi*(dm-(R+.3))*(1 if side==1 else 2)
   theta=(0 if side==1 else pi)+delta/dm
   def polar(ra,t):return ra*cos(t),H*side+ra*sin(t)
   mark([polar(ra,theta)for ra in (r,r+W)],h=.0021)
   for l in [0,W-.12]:
    mark([polar(r+l+.06,theta-.132),polar(r+l+.06,theta-.136)],'ochre',.12)
   for dist in (10.,20.,30.,40.,50.,60.,70.,80.,90.,100.,110.):
    t=theta+dist/dm
    if t>pi+(0 if side==1 else pi):continue
    mark([polar(rr,t)for rr in (r+.045,r+.193)],'laneGreen',.105)
   for m in (0,1):
    t=theta+(.322 if m==0 else 2.449)
    if t>pi+(0 if side==1 else pi):continue
    raised(b,Polygon([polar(r+.442,t),polar(r+.828,t),polar(r+.635,t+(-.007 if m else .007))]),Z+.003,'ochre')
  for yy in [57.805-13.72-9.14*k for k in range(10)]:
   for o in [.1,W-.1]:
    mark([(-r-o+.052,yy),(-r-o-.052,yy)],'ochre',.056)
  for y in (65.06,-H+1.12):
   g=glyph(str(j+1));l,t,r1,u=g.bounds
   g=scale(translate(g,-(l+r1)/2,-(t+u)/2),-.61/(r1-l),-1.19/(u-t),origin=(0.,0.))
   if y>0:g=scale(g,.774,.774,origin=(0.,0.))
   raised(b,translate(g,-(r+W*.5) if y<0 else -40.947-.834*j,y),Z+.0034,'stadiumMark')
 for k in range(44):
  yy=-41.61+k*1.944
  for d in [-1,1]:
   x=d*(R-.196)
   b.block(x,yy,Z-.006,.18,1.865,.011,'slate')
   for j in range(25):b.block(x,yy+(j-12)*.074,Z+.004,.181,.033,.003,'grey')
 send(b,'中心场 · 五厘米白线和径赛编号','以测量线计算起跑前伸数，绘制分道线与道次编号',8)
 b=Mesh()
 for x in [-19,-10,0,10,19]:
  mark([(x,-52.074),(x,-68.15)],'mark',.056)
 for y in [-52.074,-56.35,-67.205]:
  mark([(-19,y),(19,y)],'mark',.054)
 for x in [-12.42,-9.38,-6.36,20.8]:
  mark([(x,52.25),(x,66.754)],'mark',.047)
 for y in (52.25,55.13,63.71,66.754):
  mark([(-12.42,y),(20.8,y)],'mark',.047)
 b.cyl(-24.72,54.1,Z,.997,.008,'tdust',56)
 b.cyl(-24.72,54.1,Z+.008,.96,.002,'grainlight3',56)
 for j in range(5):
  x=5.4+1.306*j
  b.block(x,56.321,Z,1.304,3.91,.64,'poolblue')
  b.block(x,56.321,Z+.627,1.289,3.91,.087,'blue',top='court_sky')
  for u in (-1,1):b.block(x+u*.628,56.321,Z+.712,.027,3.909,.007,'enamel')
 for x in (1.57,14.43):
  b.block(x,54.938,Z,1.11,.65,.088,'silver');b.cyl(x,54.938,Z+.048,.036,2.23,'silver')
 for x in (25.94,):
  for i in range(9):
   a=pi*.245+i*pi*1.51/8
   p=(x+3.357*sin(a),-56.17+3.357*cos(a),Z)
   b.cyl(*p,.05,4.74,'frame',7)
   if i:
    b.beam((*p[:2],Z+4.74),(*old[:2],Z+4.74),.041,'frame')
    for k in range(1,12):
     px,py,pz=mid(old,p,k/12)
     b.cyl(px,py,pz,.006,4.707,'meshgreen',4)
    for k in range(1,23):
     a1=Z+.211*k
     b.beam((*p[:2],a1),(*old[:2],a1),.008,'meshgreen')
   old=p
  b.cyl(x,-56.17,Z,1.217,.009,'grainlight5',48)
 send(b,'中心场 · 内场训练区','按航拍定位跳高垫、落地区和训练围网',6)
 b=Mesh()
 def goal(x,y,ang):
  k=len(b.v)
  # Portable practice frame with slightly slack net; upright coordinates touch the apron.
  w=2.5;h=2.001
  for dr in [-1,1]:
   u=w*dr
   b.cyl(u,0,-.005,.048,h+.005,'enamel',12)
   b.tube((u,.014,h),(u,1.529,.028),.031,'sportwhite',9)
   b.tube((u,0,.026),(u,1.53,.026),.025,'white',9)
   b.tube((u,0,h),(u,.66,h),.025,'sportwhite',8)
   b.tube((u,.66,h),(u,1.529,.027),.026,'sportwhite',9)
   for j in range(1,15):
    z=.027+(h-.027)*j/15
    b.beam((u,.01,z),(u,1.53-.87*j/15,z),.0068,'net')
   for j in range(1,12):
    y0=1.53*j/12
    b.beam((u,y0,.023),(u,y0,.023+(h-.023)*min(1,(1.53-y0)/.87)),.0059,'net')
  for y0,z0,r in [(0,h,.049),(.66,h,.02),(1.53,.027,.027)]:
   b.tube((-w,y0,z0),(w,y0,z0),r,'enamel',10)
  for u in np.linspace(-w+.125,w-.125,39):
   d=1-(u/w)**2
   b.beam((u,0,h),(u,.66,h-d*.056),.006,'net')
   b.beam((u,.66,h-d*.056),(u,1.53,.038),.006,'net')
  for j in range(16):
   t=j/16
   p=[(u,.66+t*.87,h-t*(h-.038)-.056*(1-(u/w)**2)*(1-t)) for u in np.linspace(-w,w,9)]
   for a,c in zip(p,p[1:]):b.beam(a,c,.006,'enamel')
  place(b,k,x,y,Z,ang)
 goal(.2,52.22,0)
 goal(2.93,-52.11,pi)
 goal(-20.82,-86.661,-.428+pi)
 send(b,'中心场 · 移动球门','布设三组训练球门和带自然垂度的球网',7)
 rec.take('检查内场高差和弯道外侧净距',7,True,True)

def tiers():
 surf()
 rec.chapter('体育场看台','THE OPEN STANDS',Q.xyz(3,-3,1),256,42,112,74,11,.17)
 def sector(b,fun,t,s,rows,base,c,letter=None,end0=False,end1=False,closing=False,front=0):
  # Cross section is swept over the bend. The two half-steps belong to
  # the access aisle, with an independent 35 mm nosing at each riser.
  run=.768;rise=.349;nr=3 if not closing else 5
  r0=front+1.622
  top=base+rise*rows
  last=r0+run*rows
  def plate(a,d,y1,y2,bottom,z,col,topcol=None,n=nr):
   for i in range(n):
    l,r=y1+(y2-y1)*i/n,y1+(y2-y1)*(i+1)/n
    u=len(b.v)
    for hh in [bottom,z]:
     b.v.extend([fun(a,l,hh),fun(d,l,hh),fun(d,r,hh),fun(a,r,hh)])
    b.face((u+4,u+5,u+6,u+7),topcol or col)
    b.face((u,u+3,u+2,u+1),col)
    for j in range(4):
     if (j==0 and i>0)or(j==2 and i<n-1):continue
     f=(j+1)%4;b.face((u+j,u+f,u+f+4,u+j+4),col)
  floor=base-.31
  plate(front,last+.33,t,s,floor,base,'white','grainlight3')
  plate(front+.421,last+.24,t,s,-.38,floor,'concrete')
  if base>1.4:
   for k in range(3):
    xx=t+(s-t)*k/3
    l=xx+.24;rr=xx+(s-t)/3-.22
    plate(front+.286,front+.486,l,rr,.51,1.155,'smoked','grey',1)
    plate(front+.176,front+.491,l-.04,rr+.04,.424,.526,'white',n=1)
    for j in range(24):
     v=l+(rr-l)*j/23
     b.beam(fun(front+.266,v,.49),fun(front+.266,v,1.181),.028,'silver')
    if k==0 or k==2:
     for u in [0,.09]:
      b.beam(fun(front+.242,l,1.193+u),fun(front+.242,rr,1.193+u),.054,'white')
    plate(front+.021,front+.512,xx,xx+.29,-.22,1.561,'white',n=1)
   if end1:plate(front+.021,front+.491,s-.29,s,-.22,1.561,'white',n=1)
  for i in range(rows):
   h=base+i*rise;x=r0+i*run
   u=t+.766;v=s-.766
   plate(x,x+run,u,v,base-.02,h+rise,c,c)
   plate(x-.017,x+.068,u,v,h+rise-.038,h+rise+.002,'bleachU' if c=='bleachB' else c)
   for j in range(1,6):
    l=u+(v-u)*j/6
    b.beam(fun(x+.01,l,h+rise+.001),fun(x+run,l,h+rise+.001),.009,'grey',.003)
   for edge in [(t,u),(v,s)]:
    for k in range(2):
     r=x+k*run*.5
     plate(r,r+run*.5,*edge,base-.02,h+(k+1)*rise/2,'bleachS',n=1)
     plate(r-.01,r+.049,*edge,h+(k+1)*rise/2-.022,h+(k+1)*rise/2+.003,'white',n=1)
  if not end0:
   for off in [-.12,.12]:
    for j in range(rows+1):
     k=r0+run*j;v=base+rise*j
     b.cyl(*fun(k+.04,t+off,v-.022),.029,1.011,'slate',7)
     if j<rows:
      for h in [.506,.988]:
       b.tube(fun(k+.04,t+off,v+h),fun(k+run+.04,t+off,v+h+rise),.031,'pewter',7)
  plate(last,last+.34,t,s,base-.011,top+1.128,'white')
  plate(last-.053,last+.411,t,s,top+1.125,top+1.182,'grey',n=nr)
  if letter:
   p=fun(last-.011,(t+s)*.5,top+.581)
   a=fun(last-.019,(t+s)*.5+.5,top+.581)
   ang=atan2(a[1]-p[1],a[0]-p[0])+pi
   sign(b,letter,*p,.939,.512,'steelblue',.019,ang)
  for k in range(nr):
   a=fun(front+.142,t+(s-t)*k/nr,base);d=fun(front+.142,t+(s-t)*(k+1)/nr,base)
   railing(b,a,d,1.071,'pewter',1.219,.54)
  for l,test in [(t+.119,end0),(s-.118,end1)]:
   if not test:continue
   railing(b,fun(r0,l,base),fun(last,l,top),1.063,'silver',1.237)
   u,v=sorted([l-.117,l+.117])
   for i in range(rows):plate(r0+run*i,r0+run*(i+1),u,v,-.391,base+(i+1)*rise+.014,'white',n=1)
  return last
 b=Mesh()
 for j in range(8):
  def east(x,t,z):
   return x-.0136*max(0,abs(t)-46.35)**2,t,z
  a=-60.08+15.02*j
  sector(b,east,a,a+15.02,11,1.875,'bleachG' if j in (0,1,6,7)else 'bleachB','C%d'%(8-j),j==0,j==7,False,49.42)
 for side in [-1,1]:
  j=len(b.v)
  steps(b,0,0,.098,1.63,3.829,1.777,11,'grainlight3')
  for x in [-.77,.77]:railing(b,(x,0,.14),(x,3.829,1.873),1.06,'silver')
  place(b,j,47.68,side*63.897,0,pi if side>0 else 0)
 send(b,'东看台 · C 区','分色铺设十一级露天看台和看台下跑廊采光带',8)
 for d in [1,-1]:
  def arc(x,t,z):
   a=t/53.
   return x*cos(a),d*H+x*sin(a),z
  for k in range(2):
   b=Mesh()
   for j in range(k*4,(k+1)*4):
    alpha=pi/2*d-1.121+2.242*j/8
    sector(b,arc,alpha*53.,(alpha+2.242/8)*53.,8,.472,
           'bleachB' if j//2%2==0 else 'bleachG',('B'if d>0 else'D')+str(1+j),j==0,j==7,True,51.85)
   send(b,('北'if d>0 else'南')+'弯道 · 观众席 '+str(k+1),('北'if d>0 else'南')+'弯道连续放样，'+('铺设弧段和过道' if k==0 else '收边并安装栏杆'),6)
 b=Mesh()
 def west(x,t,z):return -x,-t,z
 for j in range(6):
  t=-52.56+j*17.52
  rows=[8,11,11,11,11,8][j]
  sector(b,west,t,t+17.52,rows,.71 if j not in (2,3) else .83,'bleachR' if j in (2,3) else'bleachY','A%d'%(j+1),j==0,j==5,False,49.482)
 for side in [-1,1]:
  h=.83+11*.349
  b.block(-59.675,10.43*side,-.214,.526,.55,9.559,'plaster')
  b.beam((-59.711,10.43*side,6.671),(-51.1,10.43*side,8.693),.233,'enamel',.317)
  b.beam((-59.68,10.43*side,6.92),(-62,10.43*side,8.695),.201,'enamel')
 send(b,'西看台和中央区 · A 区','在树荫前分阶搭建西看台和中央主席台',7)
 b=Mesh()
 b.block(-60.992,0,-.651,3.171,22.375,9.461,'white',top='grey')
 gridwall(b,-59.369,0,7.473,21.612,1.125,19,1,pi/2,'silver','smoked',.071)
 for j in [-1,1]:
  b.block(-60.925,j*11.19,-.22,3.378,.294,8.935,'white')
  b.block(-59.213,j*10.54,.03,.34,.376,8.727,'white')
 def arch(x,t,z=0):return x,t,9.151+.213*(1-(t/11.622)**2)+z
 for j in range(60):
  a=-11.62+23.24*j/60;c=a+23.24/60
  b.poly([arch(-62,a),arch(-48.235,a),arch(-48.235,c),arch(-62,c)],'bleachU')
  b.poly([arch(-62,c,-.27),arch(-48.235,c,-.27),arch(-48.235,a,-.27),arch(-62,a,-.27)],'bleachY')
  b.beam(arch(-62,a),arch(-48.235,a),.061,'tileblue')
  for x in [-62,-48.235]:
   b.beam(arch(x,a,-.13),arch(x,c,-.13),.113,'silver',.343)
 for x in np.linspace(-62,-48.235,6):
  for j in range(20):
   a=-11.62+23.24*j/20;c=a+23.24/20
   b.tube(arch(x,a,-.321),arch(x,c,-.321),.061,'sportwhite',7)
   b.tube(arch(x,a,-.991),arch(x,c,-.991),.059,'sportwhite',7)
   for t in [a,c]:b.tube(arch(x,t,-.321),arch(x,(a+c)/2,-.991),.032,'enamel',7)
 for y in [-10.43,10.43]:
  b.beam(arch(-62,y,-.758),arch(-48.235,y,-.758),.238,'white',.35)
 for t in np.linspace(-9.88,9.88,7):
  x,y,z=arch(-48.526,t,-1.08);b.block(x,y,z-.21,.366,.55,.297,'iron')
  b.block(x+.185,y,z-.187,.025,.479,.243,'white')
 for y in [-14.88,-13.15,-11.42]:
  b.cyl(-48.886,y,-.05,.21,.41,'stone')
  b.cyl(-48.886,y,.31,.074,10.117-(abs(y)+13.94)*.006,'silver',9,.055)
  b.sphere(-48.886,y,10.283,.11,.11,.11,'gold')
 send(b,'西侧 · 浅蓝弧面雨篷','将桁架和照明固定在主席台的弧面雨篷下',8)
 rec.take('检查四组看台与跑道的净距',7,True,True)
def stadium():
 athletics();tiers()
