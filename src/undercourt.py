"""Entrance below Lingxi library and first two parking aisles. Pitches, level
changes and inner span inferred from winter photo, vehicle scale and topography."""
from lxcourt import *
import underplan as up,lanes
from architecture import sign
import streetcars
from math import hypot,atan2,cos,sin,pi,tau
from botany import strand
from shapely import segmentize
from collections import Counter
srcpath='https://gach.dlut.edu.cn/info/1077/8874.htm'
srcled='https://xszx.dlut.edu.cn/info/1007/3751.htm'
srcev='https://xszx.dlut.edu.cn/info/1007/1681.htm'
D=up.E-Q.z;F=up.A;C=up.sep;G=WEST+'/令希广场地下车库 · 局部'
top=D+3.834
south=F+10.642;north=south+33.89
rowkey=[south+9.192,south+24.698]
def save0(b,n,s,part='地下',link0=srcled,t=5):
 ob=Q.put(b,'中心车库 · '+n,G+'/'+part,info={'外观参考':link0,'形体依据':aerial,'位置说明':'东侧一对入口与邻近车道，地下部分是参考照片构造的示意局部。'})
 rec.take(s,t);return ob
shine='地库 · 泛白'
light0='地库 · LED'
rubber0='地库 · 护角'
floor0='地库 · 抛光地坪'
blue0='地库 · 蓝带'
mark0='地库 · 白线'
grey0='地库 · 墙裙'
wall0='地库 · 墙面'
asph='地库 · 车道'
def init():
 lgm();dye();lanes.coat()
 if shine in mats:return
 for n,c,r,m,g,mm,f in [(shine,'e2e4e6',.436,.121,.0,.2,.0),(light0,'eceffe',.221,.019,4.261,.03,.0),(floor0,'777674',.326,.153,.0,.313,.27),(blue0,'2476b2',.39,.116,.0,.263,.12),(grey0,'6d7174',.492,.059,.0,.226,.28),(wall0,'e1e1de',.625,.027,.0,.192,.37),(rubber0,'161b1e',.733,.012,.0,.173,.24),(mark0,'e8e5d8',.496,.039,.0,.128,.31),(asph,'6e6d6a',.781,.033,.0,.231,1.58)]:
  material(n,c,r,m,g,mm,8.614,f*.001)
def inner():
 init()
 rec.chapter('令希 · 车库框架','THE LOWER LEVEL',Q.xyz(0,F-13.,2.63),102,37,-76,32,7,.21)
 rec.view=lambda t:(Q.xyz(-C+1.8*t,F-21.181+t*19.78,D+1.749),Q.xyz(-C,F+2.461,D+1.882),24.33)
 # 22.064 above the project's datum. The main ground continues overhead.
 b=Mesh();pad=box(-35.522,south-.227,35.522,north+.224)
 mouths=unary_union([box(C*d-5.822,F-.742,C*d+5.822,south+.007)for d in [-1,1]])
 slab=pad|mouths;walls=slab-slab.buffer(-.318,join_style=2)
 walls=walls-(unary_union([box(d*C-5.462,F-1.27,d*C+5.462,F+.752)for d in [-1,1]]))
 b.extrude(slab,D-.562,.562,grey0,floor0)
 b.extrude(walls,D-.005,top-D+.031,wall0)
 b.extrude(walls.buffer(.018,join_style=2),D,.771,grey0)
 b.extrude(walls.buffer(.022,join_style=2),D+.767,.159,'路漆 · 黄')
 b.extrude(pad,top,.299,'lxCeiling')
 for sg in [-1,1]:
  b.block(C*sg,(south+F)/2,top,11.654,south-F+.081,.297,'lxCeiling')
 save0(b,'底板与外墙','沿地面三角网的开口设置车道，并把车库顶板收在道路和草地下')
 b=Mesh()
 for j,x in enumerate([-33.47,-20.871,-12.523,-4.174,4.174,12.523,20.871,33.47]):
  for i,y in enumerate([south+.651,south+5.656,south+12.73,south+21.159,south+28.232,north-.641]):
   b.block(x,y,D,.66,.65,top-D,wall0)
   b.block(x,y,D,.673,.666,.815,grey0)
   b.block(x,y,D+.811,.674,.667,.197,blue0 if i>=4 and 1<=j<=5 else'路漆 · 黄')
   b.block(x,y,top-.684,.823,.83,.691,'lxCeiling')
   for d in [-1,1]:
    for k in [-1,1]:
     s=x+d*.331;t=y+k*.326
     b.block(s,t,D+.087,.069,.074,.675,rubber0)
     for it in range(3):
      b.beam((s-.033,t+k*.041,D+.112+it*.217),(s+.033,t+k*.041,D+.182+it*.217),.062,'路漆 · 黄',.013,up=(0.,1.,0.))
   if i in (4,5) and 1<=j<=5:
    tight_text(b,'D',x,y-.329,D+1.672,.329,.532,'coral',.004)
    for sg in [-1,1]:tight_text(b,'D',x+sg*.332,y,D+1.672,.309,.526,'coral',.004,sg*pi/2)
  b.block(x,(south+north)/2,top-.437,.431,north-south,.442,'lxCeiling')
 for y in [south+.631,south+5.656,south+12.73,south+16.941,south+21.159,south+28.232,north-.641]:
  b.block(0,y,top-.481,70.587,.436,.482,wall0)
 save0(b,'立柱与护角','还原柱网、灰色墙裙和斜纹护角，D 区单独使用蓝色腰线')
 rec.view=lambda t:(Q.xyz(-23.386+17.623*t,rowkey[0]-.284,D+1.592),Q.xyz(9.12+t*9.71,rowkey[0],D+1.268),24.217)
 b=Mesh()
 for j,y in enumerate(rowkey):
  for k in range(9):
   x=(k-4)*7.8117
   b.block(x,y+.521,top-.689,7.81,.57,.184,'zinc')
   b.block(x,y+.842,top-.718,7.78,.078,.124,'lxSilver')
   b.block(x,y+.197,top-.718,7.78,.078,.124,'lxSilver')
   for side in [-1,1]:
    xx=x+side*3.56
    b.block(xx,y+.521,top-.781,.074,.894,.065,'lxGrip')
    for ss in [-1,1]:b.cyl(xx,y+.521+ss*.402,top-.772,.012,.778,'lxGrip',7)
   for g in range(2):
    yy=y-1.621+g*.311
    b.tube((x-3.905,yy,top-.674),(x+3.905,yy,top-.674),.063,'lxGrip',12)
    b.tube((x-2.711,yy,top-.674),(x-2.641,yy,top-.674),.081,'iron',12)
  for k in range(16):
   x=(k-7.5)*4.185
   for d in [-1,1]:
    v=y+d*2.156
    for g in [-1,1]:b.cyl(x+g*.692,v,top-.758,.011,.766,'frame',6)
    b.block(x,v,top-.848,1.636,.154,.096,'silver')
    b.tube((x-.765,v,top-.861),(x+.765,v,top-.861),.034,light0,14)
    if k%2==j:
     lamp=bpy.data.lights.new('中心车库 · 长灯','AREA')
     lamp.energy=49.75;lamp.color=(.889,.962,1.);lamp.shape='RECTANGLE';lamp.size=1.586;lamp.size_y=.291
     ob=link(bpy.data.objects.new(lamp.name,lamp),G+'/灯具')
     ob.location=Q.xyz(x,v,top-.917);ob.rotation_euler.z=Q.a
  for x in [-15.715,11.324]:
   for d in [-1.,1.]:
    b.cyl(x,y+1.638*d,D+2.914,.014,.932,'frame',8)
   b.block(x,y,D+2.63,.122,3.881,.501,'标牌 · 珐琅蓝')
   for sg in [-1,1]:
    sign(b,'出  口',x+.062*sg,y,D+2.889,1.122,.236,light0,.0053,sg*pi*.5)
    n0=len(b.v)
    tight_text(b,'P',-.0,-.061,D+2.899,.173,.228,light0,.005)
    place(b,n0,x,y-sg*1.216,0,sg*pi/2)
 save0(b,'天花管线与照明','让风管跨过车道，挂起长灯和蓝色方向牌，核查灯下净高',link0=srcled)
def parked():
 init()
 rec.chapter('中心车库 · D 区','SEVEN CHARGING POINTS',Q.xyz(-5.111,north-6.9,D+1.59),21.1,12,-96,32,7,.211)
 rec.view=lambda t:(Q.xyz(-10.521+9.321*t,north-4.941,D+1.576),Q.xyz(-4.073+7.721*t,north-.18,D+1.516),24.269)
 b=Mesh();rr=Random(11503);dx=8.348/3
 slots=[(i-7)*dx for i in range(15)]
 # Two paired rows, broken at the drive-through passages.
 for i,y in enumerate(rowkey):
  for k in range(14):b.block(-26.+4.*k,y,D+.001,2.321,.1,.0039,'路漆 · 黄')
  for d in [-1,1]:
   s=y+d*3.507;stop=y+d*7.641
   b.block(0,s,D+.001,dx*15,.071,.0037,mark0)
   for j,x in enumerate(slots):
    b.block(x-dx*.5,y+d*6.194,D+.001,.081,5.311,.0042,mark0)
    if j==14:b.block(x+dx*.5,y+d*6.194,D+.001,.081,5.311,.0042,mark0)
    for w in [-.641,.641]:
     b.block(x+w,stop,D,.568,.131,.101,rubber0)
     for u in [-.171,.171]:b.block(x+w+u,stop,D+.096,.083,.079,.01,'路漆 · 黄')
    # Charger stalls stop against the far wall. Leave the equipment visible.
    if i==1 and d==1 and 3<=j<=9:continue
    if rr.random()<.27:continue
    style=rr.randrange(3)
    car=streetcars.carmodel(style)
    gap=car.wb*.5+car.bias+.065+.018+(.202*car.radius-.010201)**.5
    q=Frame(*Q.xyz(x,stop-d*gap,D),Q.a+(pi if d<0 else 0.))
    streetcars.setcar(q,style,G+'/停车位',rr.choice(['blackpaint','bluepaint','pearlpaint','greypaint','wintergrey']),0)
  for k in [-1,1]:
   for a in [-15.721,1.113,14.717]:
    p=len(b.v)
    b.block(0,0,D+.0016,2.751,.154,.004,mark0)
    b.extrude(Polygon([(1.31,-.314),(2.251,0.),(1.31,.314)]),D+.001,.006,mark0)
    place(b,p,a,y+k*1.788,0,0 if k<0 else pi)
 save0(b,'地坪与停车位','按轮距放置挡轮器，布置六十个车位，车轮落在同一水平面')
 b=Mesh();y=north-.129
 b.block(-2.77,y,D+.219,21.97,.071,3.075,wall0)
 b.block(-2.77,y-.039,D+1.131,21.97,.028,.208,blue0)
 b.block(-2.77,y-.059,D+1.032,21.97,.024,.048,'silver')
 for i,x in enumerate(slots[3:10]):
  z=D+1.447
  b.block(x,y-.09,z-.211,.267,.151,.426,'silver')
  b.sphere(x,y-.179,z,.122,.097,.209,shine,14,10)
  b.cyl(x,y-.265,z+.035,.024,.078,'blueglass',10)
  b.block(x+.333,y-.117,z-.196,.091,.119,.115,rubber0)
  # Gravity draws the free loop lower than the coiled runs.
  cord=[(x,y-.132,z-.148),(x-.019,y-.159,z-.475),(x+.017,y-.183,z-.839),(x+.211,y-.195,z-.946),(x+.473,y-.212,z-.832)]
  for a in np.linspace(-.711,4*pi+.83,83):cord.append((x+.307+.196*cos(a),y-.212-.007*a,z-.619+.245*sin(a)))
  cord.extend([(x+.388,y-.236,z-.318),(x+.343,y-.191,z-.171)])
  b.rail(cord,.014,rubber0,7)
  b.tube((x+.343,y-.191,z-.171),(x+.34,y-.369,z-.238),.029,rubber0,12)
  b.block(x+.342,y-.341,z-.281,.089,.063,.131,grey0)
 for j in range(4):
  x=(j-1.5)*5.29-2.834
  v=north-2.413
  for g in [-1,1]:b.cyl(x+g*.587,v,top-.688,.013,.697,'lxGrip',7)
  b.block(x,v,top-.736,1.63,.164,.074,'iron')
  b.tube((x-.741,v,top-.773),(x+.741,v,top-.773),.038,light0,17)
  lamp=bpy.data.lights.new('中心车库 · 充电区','AREA')
  lamp.energy=36.454;lamp.color=(.975,.939,.823);lamp.shape='RECTANGLE';lamp.size=1.56;lamp.size_y=.155
  ob=link(bpy.data.objects.new(lamp.name,lamp),G+'/灯具')
  ob.location=Q.xyz(x,v,top-.823);ob.rotation_euler.z=Q.a
 save0(b,'七组壁挂充电桩','对照修缮照片补七个壁挂主机，逐一绕出垂落与盘起的电缆','D 区',srcev)
 rec.take('对照蓝色标带复查 D 区车位与混凝土柱的间距',7,True,True)

def portals():
 init()
 rec.chapter('广场下的两座门洞','TWO APPROACHES',Q.xyz(0,F,-2.36),88.51,19,-64,-43,7,.216)
 b=Mesh()
 for d in [-1,1]:
  x=C*d
  # Tie into the underlying garage walls and bear on the central pillar.
  b.block(x,F+.151,top-.315,12.842,1.836,.679,'lxStone')
  for u in [-5.763,.0,5.763]:
   b.block(x+u,F+.163,D-.581,.673,1.481,top-D+.297,'lxEntry')
   b.block(x+u,F-.619,D,.713,.124,top-D-.257,'阶石2')
   b.block(x+u,F-.711,D,.732,.097,.392,'阶石条纹')
   b.block(x+u,F-.616,top-.646,.857,.294,.396,'阶石3')
  # Horizontal stone coursing across the beam is jointed on the masonry module.
  for j in range(14):
   for k in range(2):b.block(x+(j-6.5)*.917,F-.785,top-.311+.331*k,.909,.047,.324,'阶石'+str((j*5+k+3)%7))
  b.block(x,F-.324,top+.337,13.027,1.721,.119,'麻面银白')
  b.block(x,F-.311,top+.443,13.111,1.764,.084,'阶石3')
  for k in [-1,1]:
   xx=x+k*2.891
   b.block(xx,F-.824,top-.296,4.213,.09,.468,'标牌 · 珐琅蓝')
   sign(b,'地下车库',xx,F-.873,top-.061,1.823,.268,'标牌 · 白色烤漆',.006)
   tight_text(b,'P',xx-1.589,F-.873,top-.061,.171,.234,'标牌 · 白色烤漆',.007)
   for j in [-1,1]:
    b.block(xx-1.589+j*.161,F-.877,top-.231,.019,.018,.342,'标牌 · 白色烤漆')
    b.block(xx-1.589,F-.877,top-.068+j*.171,.337,.018,.019,'标牌 · 白色烤漆')
   b.block(xx,F-.111,D+3.265,4.945,.183,.131,'lxSilver')
   for ii in range(23):b.block(xx+(ii-11)*.214,F-.216,D+3.267,.209,.042,.128,'路漆 · 黄'if ii%2 else'iron')
   for u in [-1.96,1.96]:b.cyl(xx+u,F-.129,D+3.375,.018,.182,'iron',7)
  # A narrow verdant strip behind the parapet.
  b.block(x,F+1.127,top+.139,12.169,1.246,.431,'midsoil')
  b.block(x,F+1.761,top+.184,12.193,.116,.423,'阶石3')
  b.block(x,F+.538,top+.411,12.198,.082,.189,'阶石3')
  hedgerow.run(Q,G+'/矮篱',x,F+1.142,top+.57,11.963,1.021,.696,'常青',0,0,1830+d)
  for k in [-1,1]:
   b.block(x+5.998*k,F+1.142,top+.173,.185,1.32,.464,'阶石3')
 save0(b,'门洞、横梁与小字','按航拍图恢复对称门洞、岩石横梁、门额与上方绿篱','入口',aerial)
 for d in [-1,1]:
  b=Mesh()
  # The centreline and two sides use matching y stations, avoiding twists
  # as the service road turns toward the roundabout.
  sta=np.sort(np.unique(np.r_[np.arange(-275.,F-.737,.694),-273.63,-266.,-260.21,-254.722,-249.146,-247.,-243.,F-.742]))
  def path(y0,y1,w1,w2,col,z1,z2,skirt=0.):
   p=[(d*up.approach(y)+x,y,z)for x,y,z in [(w1,y0,z1),(w2,y0,z1),(w2,y1,z2),(w1,y1,z2)]]
   b.poly(p,col)
   if skirt:
    for a,c in zip(p,p[1:]+p[:1]):
     b.poly([(a[0],a[1],a[2]-skirt),(c[0],c[1],c[2]-skirt),c,a],col)
  for i,(y0,y1)in enumerate(zip(sta,sta[1:])):
   z1=up.height(y0)-Q.z;z2=up.height(y1)-Q.z
   path(y0,y1,-5.44,5.44,asph,z1,z2,.341)
   for j in [-1,1]:
    edge=4.655*j
    path(y0,y1,edge-.068,edge+.068,'路漆 · 白',z1+.005,z2+.005)
    path(y0,y1,j*5.18-.381,j*5.18+.381,'阶石3',z1+.127,z2+.127,.397)
   if i%5<3:path(y0,y1,-.054,.054,'路漆 · 黄',z1+.008,z2+.008)
  for j in [-1,1]:
   for n in range(28):
    y=F-1.07-.038*n
    b.block(C*d+2.614*j,y,D+.00039,4.522,.022,.00116,'lxGrip')
   b.block(C*d+2.614*j,F-1.603,D-.003,4.569,1.152,.00352,'lxTrim')
  save0(b,'引道 · '+('北'if d>0 else '南'),'延伸车道到转盘，分段找坡，铺入口截水沟与路缘石','入口',srcpath)
  b=Mesh()
  for sg in [-1,1]:
   rpos=5.754*sg
   def cap(y):return up.bank(y)-Q.z+.184
   # Tapering retaining wall and handrail.
   prev=None;steps0=np.linspace(-273.583,F+.141,54)
   for j,(a,c)in enumerate(zip(steps0,steps0[1:])):
    z=[cap(a),cap(c)];x=[d*up.approach(yy)+rpos for yy in (a,c)]
    bot=[up.height(yy)-Q.z-.531 for yy in (a,c)]
    st=len(b.v)
    for k,y in enumerate([a,c]):
     for u,v in [(-.512,bot[k]),(.512,bot[k]),(.512,z[k]),(-.512,z[k])]:b.v.append((x[k]+u,y,v))
    for t in [(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]:b.face(tuple(st+f for f in t),'阶石'+str((j//3+2)%7))
    path(a+.004,c-.004,rpos-.553,rpos+.553,'麻面银白',z[0]+.088,z[1]+.088,.095)
    if j%2==0:
     pt=x[0],a,z[0]+.084
     b.cyl(*pt,.038,1.047,'lxGrip',11)
     b.cyl(*pt,.099,.052,'lxGrip',12)
     if prev:
      for ht in [.461,.884,1.047]:
       b.tube((*prev[:2],prev[2]+ht),(*pt[:2],pt[2]+ht),.031 if ht<1. else .052,'lxGrip',9)
     prev=pt
  save0(b,'挡墙与扶手 · '+('北' if d>0 else'南'),'沿坡顶安装压顶板和连续三道扶手，连接上方平台','入口',aerial)
 rec.take('核对两侧挡墙与车道的落差，确认地表不穿入车库',7,True,True)
def undercourt():inner();parked();portals()

