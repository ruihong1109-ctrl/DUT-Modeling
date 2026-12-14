"""East teaching wing and the suspended garden. Coordinates are shared with hcplan.
The court-front wall is a circular bow in plan. The soffit, scuppers, cap, hedge, 
boards and glazed rails refer to a common centreline."""
from hcadmin import *
wing='05 · 教学翼'
podium='06 · 开放门廊'
skywalk='07 · 二层花园'
room='08 · 阶梯教室'
wcx=-53.874
wlim=23.193
radius=139.694
def wy(x):return 26.062+sqrt(max(1,radius**2-(x-wcx)**2))-radius
def theta(x):return -asin((x-wcx)/radius)
def forewall(b,x,y,z,w,h,n,frame='hcFrame'):
 glazedjoint(b,x,z,w,h,y,n,4,side=.074,glass=['hcG1','hcG5','hcG2'])
 for d in [-1,1]:
  leaf_door(b,x+1.177*d,y-.154,z+.016,2.11,2.813,side=frame,panel='hcG3')
def multislit(b,w,h,stocks,z=4.526,t=16.384,extras=(),sill=5.198,wid=.819,depth=.366,glass=hcG,physical=False):
 pts=[rectangle(x,sill,wid,h)for x in stocks]+list(extras)
 punched(b,w,t-z,pts,'hcGrey',depth,z,detail=1 if physical else 0,limits=rectangle(0,8.2,w+.118,3.251))
 for k,x in enumerate(stocks):
  framed(b,x,sill,wid,h,hcr.sample(glass,5),depth*.759,'hcFrame',1,(.182,.313,.426,.553,.699,.794,.936),'hcCap',cap=False)
  b.block(x,.129,sill+h-.229,wid,.378,.23,'hcHeader')
  b.block(x,.122,sill-.009,wid+.047,.699,.075,'hcMullion')
  if physical:
   for j in range(11):
    b.block(x+wid*(j-5)/11,-.013,sill+h-.206,wid/11-.005,.061,.203,'hcHeader'+str(hcr.randrange(6)))
  if k%7==5:
   for h0 in [sill+h*.431,sill+h*.795]:
    for d in [-1,1]:b.block(x+d*(wid/2-.063),depth*.759-.079,h0,.043,.076,1.178,'hcMullion')
    b.block(x,depth*.759-.081,h0+1.167,wid-.088,.061,.058,'hcMullion')
 b.block(0,.046,t-.267,w+.053,.241,.077,'hcCop')
 b.block(0,.177,t-.197,w+.071,.558,.327,'hcCap',top='hcStone')
def teachblock():
 rec.chapter('阶梯教室与教学翼','LECTURE ROOMS',hc.xyz(-34.615,44.625,8.162),119.431,32,-79,66,9,.151)
 b=Mesh()
 plate=hcbay.union(hcback)
 b.extrude(plate,-5.089,5.089,'hcCap','hcStone')
 # Continuous gallery. The large ground-floor lecture rooms span two storeys.
 for j in [1,2,3,4]:
  line=plate.buffer(-.676,join_style='mitre')
  if j%2:line=line-box(-44.913,32.148,6.943,47.733)-box(-45.275,49.36,8.209,64)
  if j>=2:line=line-box(-71.073,42.154,-39.911,46.545)
  b.extrude(line,levels[j]-.32,.31,'hcSoffit','hcRoof'if j==4 else 'hcStone')
 b.block(-64.232,42.084,.053,45.962,14.183,8.224,'hcSoffit')
 b.block(-61.398,55.232,.013,49.129,7.393,15.36,'hcSoffit')
 b.block(-19.017,54.738,.068,49.922,8.845,15.512,'hcSoffit')
 b.block(-33.851,40.646,.023,19.216,11.147,7.818,'hcSoffit')
 b.block(-1.116,40.684,.02,14.968,11.492,7.836,'hcLight')
 b.block(-65.268,38.188,8.179,42.637,6.713,7.227,'hcLight')
 b.block(-18.743,40.951,8.179,50.97,11.769,7.242,'hcSoffit')
 register(b,'教学翼 · 四层楼盖与阶梯教室留空',wing,'根据四层平面搭建教学翼，为跨层的阶梯教室和采光井留空')
 b=Mesh()
 # West façade. Thirty-eight full-height slots, including those behind the curved wall.
 x0=-54.006;wid=67.728
 xs=[(i-18.5)*1.622 for i in range(38)]
 multislit(b,wid,9.193,xs,wid=.878,physical=True)
 place(b,0,x0,33.685)
 b.block(-86.952,34.45,4.511,1.632,2.168,11.771,'hcGrey')
 b.block(-22.316,34.279,4.517,2.624,1.281,11.777,'hcGrey')
 roofrail(b,(-87.006,34.219,16.291),(-20.67,34.219,16.291),.599,.147)
 register(b,'教学翼 · 38 道通高窄窗',wing,'切出连续竖窗，逐扇补窗台、立砖过梁和开启扇')
 b=Mesh()
 st=len(b.v)
 multislit(b,18.952,9.185,[(i-4)*1.511 for i in range(9)],wid=.829)
 place(b,st,-6.904,33.681)
 st=len(b.v)
 punched(b,5.383,20.066,[rectangle(0,4.628,1.009,8.636),rectangle(0,16.927,1.067,1.117)],'hcGrey',.866)
 framed(b,0,4.61,1.011,8.666,hcD,.481,'hcFrame',1,(.233,.373,.566,.738),'hcCap')
 framed(b,0,16.934,1.069,1.123,'hcG2',.417,'hcFrame')
 for d in [-1,1]:b.block(2.317*d,2.646,15.612,.719,5.614,4.466,'hcGrey')
 b.block(0,5.131,15.558,5.425,.674,4.514,'hcGrey')
 b.block(0,2.731,20.011,5.631,5.828,.198,'hcStone',top='hcRoof')
 place(b,st,-18.074,33.137)
 b.block(5.136,34.343,0,5.421,1.327,16.363,'hcGrey')
 register(b,'教学翼 · 楼梯塔与南端高窗',wing,'把窄窗带接到高出屋面的楼梯塔，收住南端实墙')
 b=Mesh()
 for j,(x,w)in enumerate([(-80.933,13.905),(-68.28,11.348),(-53.881,17.251),(-40.624,9.334),(-27.814,16.478),(-9.861,19.428)]):
  st=len(b.v);holes=[]
  p=[(k-(max(1,int(w/1.948))-1)*.5)*1.667 for k in range(max(1,int(w/1.948)))]
  if j==2:
   holes=[rectangle(0,-.01,12.692,4.278)]
   forewall(b,0,.452,.051,12.738,4.159,9)
   for d in [-1,1]:
    holes.append(rectangle(d*7.364,.099,1.009,3.124))
    framed(b,d*7.364,.123,1.012,3.116,'hcG1',.372,'hcFrame',1,(.788,),'hcCap')
  elif j==3:
   holes=[rectangle(0,.021,4.726,3.912)]
   forewall(b,0,.533,.039,4.816,3.917,4)
  else:
   holes=[rectangle(u,.312,.79,2.908)for u in p]
   for xx in p:framed(b,xx,.314,.786,2.913,hcD,.43,'hcFrame',1,(.654,.833),'hcReveal')
  punched(b,w+.039,4.556,holes,'hcGrey',.654,0,1 if j==2 else 0)
  place(b,st,x,33.685)
 register(b,'教学翼 · C 区门厅',wing,'在门廊后侧分出入口、长玻璃窗和两扇双开门')
 b=Mesh()
 # Rear classroom bays. The lower arcades and two-storey windows correspond to the east elevation.
 lengths=[(-87.875,-45.108,60.104),(-45.108,-31.886,63.316),(-31.886,-28.15,60.104),(-28.15,-9.531,63.316),(-9.531,-4.642,60.104),(-4.642,8.077,63.316)]
 for k,(u,v,dep) in enumerate(lengths):
  st=len(b.v);x=(u+v)/2;length=v-u
  if not k:
   n=13;pitch=length/n
   pos=[(j-(n-1)/2)*pitch for j in range(n)]
   slotrow(b,length+.024,[(xx,1.426)for xx in pos],n=4,h=16.166)
  elif k%2==0:
   punched(b,length,15.784,[rectangle(0,.193,2.749,13.629)],'hcGrey',.638)
   glazedjoint(b,0,.201,2.799,13.625,.415,3,14,glass='hcG2')
  else:
   value=[-3.619,-2.144,2.144,3.619]
   holes=[rectangle(x0,.193,.933,12.147)for x0 in value]+[rectangle(0,6.351,2.816,7.731),rectangle(0,.12,2.814,4.65)]
   punched(b,length+.006,16.33,holes,'hcGrey',.664)
   for x0 in value:framed(b,x0,.199,.942,12.138,hcG,.459,'hcFrame',1,(.243,.309,.482,.565,.753,.811,.969),'hcCap')
   glazedjoint(b,0,6.354,2.809,7.74,.574,3,7,glass='hcG4',opening=True)
   glazedjoint(b,0,.127,2.826,4.643,.541,3,4)
   for d in [-1,1]:
    b.block((length/2-.207)*d,1.924,.007,.432,3.859,16.264,'hcGrey')
   b.block(0,1.728,15.551,length,3.473,.33,'hcCap',top='hcRoof')
  place(b,st,x,dep,0,pi)
 register(b,'教学翼 · 东侧凸窗和凹槽',wing,'沿阶梯教室轮廓排出三组外凸窗间墙，补足内凹面')
 b=Mesh()
 # South stair and recessed glazing.
 slots=[-2.033,2.033]
 for i,(x,y,w,panes) in enumerate([(7.784,37.317,7.353,[-1.664,.916]),(15.106,49.009,16.398,[]),(7.98,60.132,6.514,[-1.538,.981])]):
  st=len(b.v);holes=[rectangle(t,.421,1.447,13.744) for t in panes]
  punched(b,w+.017,16.263,holes,'hcGrey',.652)
  for t in panes:glazedjoint(b,t,.427,1.447,13.746,.417,2,12,glass='hcG2')
  b.block(0,.127,16.169,w+.151,.476,.246,'hcCap')
  place(b,st,x,y,0,pi/2)
 for d in [-1,1]:
  st=len(b.v)
  holes=[rectangle(j*1.688,.324,.844,8.741)for j in [-1,0,1]]
  punched(b,7.499,16.311,holes,'hcGrey',.688)
  for x0 in [-1,0,1]:framed(b,1.688*x0,.324,.846,8.751,hcG,.544,'hcFrame',1,(.138,.257,.412,.667,.823),'hcCap')
  place(b,st,11.342,48.992+d*8.202,0,pi if d>0 else 0)
 b.block(11.072,49.027,-.296,6.749,14.023,15.982,'hcSoffit')
 b.block(7.589,62.011,0,.93,3.522,16.385,'hcGrey')
 b.block(11.17,49.032,15.651,7.721,16.09,.332,'hcCap',top='hcRoof')
 register(b,'教学翼 · 南端楼梯实墙',wing,'按南立面补楼梯实墙和两边退入的玻璃缝')
 b=Mesh()
 # Classroom daylight slot.
 for st,ed,d,y in [(-71.151,-39.662,.516,42.137),(-71.151,-39.662,.516,46.573)]:
  b.block((st+ed)/2,y,8.124,ed-st,d,8.476,'hcGrey',top='hcStone')
 for x in [-71.03,-39.882]:
  b.block(x,44.319,8.131,.621,4.427,8.474,'hcGrey')
 b.block(-55.438,44.316,16.022,31.665,4.507,.344,'hcG1',top='hcG4')
 for i in range(33):b.block(-71.046+.974*i,44.349,16.345,.062,4.417,.105,'hcMullion')
 for j in range(4):b.block(-55.407,42.246+j*1.412,16.361,31.589,.054,.091,'hcMullion')
 b.block(-14.323,50.107,15.61,15.839,1.866,.307,'hcFrame',top='hcG2')
 for i in range(16):b.block(-21.831+i,50.107,15.851,.054,1.821,.094,'hcFrame')
 parapet(b,-40.077,46.914,15.514,94.903,25.817,'hcCap',.764,.276)
 for k in range(3):
  b.block(-11.21+k*3.27,41.671,15.539,1.802,1.663,.329,'hcCap',top='hcStone')
 register(b,'教学翼 · 纵向采光沟与通风帽',wing,'在中部留采光井，屋面加压顶和两列顶窗',True)


def arcadia(b,dx,z,xlo,xhi,depth,ht,m,top=None):
 n=max(2,ceil((xhi-xlo)/.482))
 a=np.linspace(xlo,xhi,n+1)
 side=[(float(x),wy(float(x))+dx)for x in a]
 b.extrude(Polygon(side+[(x,y+depth)for x,y in side[::-1]]),z,ht,m,top)
def bow(b,st):
 for i in range(st,len(b.v)):
  x,y,z=b.v[i];b.v[i]=(x+wcx,y+wy(x+wcx),z)
def hslogo(b,x,y,z,r,a=0):
 from semcrest import crest
 crest(b,x,y,z,r,a)
def podiumwall():
 rec.chapter('开放门廊的圆弧','THE BOWED WALL',hc.xyz(wcx,26.791,6.852),67.531,12,174,67,6,.192)
 b=Mesh()
 front=[(x,wy(x))for x in np.linspace(wcx-wlim,wcx+wlim,83)]
 area=Polygon([*front,(wcx+wlim,34.32),(wcx-wlim,34.32)])
 b.extrude(area.buffer(.442),-5.32,5.354,'hcCap','hcStone')
 b.extrude(area.buffer(-.186,join_style='mitre'),3.441,.989,'hcSoffit','hcStone')
 b.extrude(area.buffer(-.193,join_style='mitre'),7.733,.446,'hcLight','hcRoof')
 b.extrude(area.buffer(-.799,join_style='mitre'),4.383,3.352,'hcSoffit')
 for d in [-1,1]:
  b.block(wcx+d*(wlim-.356),28.989,3.41,.719,9.821,6.041,'hcGrey')
  b.block(wcx+d*(wlim-.371),28.981,9.391,.805,10.031,.323,'hcCap',top='hcStone')
  b.block(wcx+d*(wlim-.412),29.31,.008,.743,9.358,3.478,'hcGrey')
  b.block(wcx+d*(wlim-1.378),29.31,.008,2.47,9.351,3.478,'hcGrey')
 register(b,'C 区 · 曲面平台与挑檐',podium,'取平面弓高和两端进深，先做曲面平台与下部梁板')
 b=Mesh()
 wide=2*wlim
 holes=[rectangle(0,-.112,23.652,3.376)]+[rectangle(d*15.63,-.112,3.564,3.376)for d in [-1,1]]
 holes+=[rectangle(0,4.938,2.237,2.229)]
 st=len(b.v)
 for u,v in zip(np.linspace(-wlim,wlim,86),np.linspace(-wlim,wlim,86)[1:]):
  pg=box(u,0,v,9.492)-unary_union(holes)
  solid_xz(b,pg,0,.762,'hcGrey')
  solid_xz(b,pg.intersection(box(u,0,v,.793)),-.038,.129,'hcStone')
 profile=rectangle(0,.764,wide,2.938)-unary_union(holes)
 brickskin(b,profile,'hcGrey',2,seed=781)
 b.block(0,.564,4.93,2.31,.133,2.364,'hcGrey')
 for x0,width in [(-15.63,3.564),(0,23.652),(15.63,3.564)]:
  for i in range(round(width/.076)):
   n=round(width/.076)
   b.block(x0+width*((i+.5)/n-.5),-.029,3.258,width/n-.004,.192,.252,'hcHeader'+str(hcr.randrange(6)))
 bow(b,st)
 register(b,'C 区 · 下部洞口与首层实体面砖',podium,'按入口实景划分中央大洞口和两侧小洞口，首层逐块切砖')
 b=Mesh()
 arcadia(b,-.102,9.227,wcx-wlim,wcx+wlim,.479,.153,'hcCop')
 arcadia(b,-.156,9.336,wcx-wlim,wcx+wlim,1.08,.315,'hcCap','hcStone')
 for i in range(8):
  for d in [-1,1]:
   x=wcx+(i-3.5)*6.109+d*.446
   st=len(b.v);hc_spout(b,0,8.034,.339)
   place(b,st,x,wy(x)-.013,0,theta(x))
 b.block(wcx,wy(wcx)+.164,4.96,2.093,.151,2.176,'hcStone')
 hslogo(b,wcx,wy(wcx)+.019,6.034,.887)
 tight_text(b,'C',wcx-wlim+.597,wy(wcx-wlim)-.116,4.192,.528,.64,'white',.079)
 register(b,'C 区 · 弧线压顶和十六个泄水口',podium,'沿同一圆弧装上十六个方形落水口，加学院圆形标识')
 b=Mesh()
 for y in [25.977,31.397]:
  for x in [-15.63,-9.396,-3.132,3.132,9.396,15.63]:
   u=wcx+x;v=y+(wy(u)-25.478 if y<30 else 0)
   b.cyl(u,v,.033,.398,3.522,'hcSoffit',32)
   b.cyl(u,v,.042,.422,.494,'hcStone',32)
   b.cyl(u,v,3.221,.407,.163,'hcCap',32,.532)
   b.cyl(u,v,3.347,.526,.163,'hcStone',32)
   for z in [.553,1.334,2.119,2.892]:b.cyl(u,v,z,.402,.009,'hcCap',32)
 for x in range(-21,22,3):
  for v in [28.064,32.31]:
   b.cyl(wcx+x,v,3.382,.13,.088,'hcIron',9)
   b.cyl(wcx+x,v,3.358,.097,.036,'hcWarm',9)
 for x in [-15.631,-7.954,0.,7.954,15.631]:
  hcfill(podium,'C 区 · 半室外照明',wcx+x,29.335,3.235,3.324,162,(1,.783,.491))
 register(b,'C 区 · 内外圆柱和暖灯',podium,'沿廊内外各设六根圆柱，分出柱础和柱头的石材接缝')
 b=Mesh()
 pave_rect(b,wcx,29.873,.043,43.927,7.792,'grainlight',(.848,.68),1,seed=498)
 for d in [-1,1]:
  x0=wcx+d*(wlim-4.3)
  b.block(x0,29.151,.043,3.131,8.569,3.487,'hcGrey')
  b.block(x0,29.151,.043,3.186,8.573,.69,'hcStone')
 for d in [-1,1]:
  x0=wcx+d*12.764
  b.block(x0,28.956,.043,1.89,7.27,3.51,'hcGrey')
  b.block(x0,28.956,.043,1.923,7.293,.64,'hcStone')
 register(b,'C 区 · 门廊隔墙和灰石席纹',podium,'补齐两侧短墙和门廊铺石，为进出穿行保留净空',True)


def plantergrass(b,x,y,z,l,h,rr):
 for k in range(int(l*20)):
  u=x+rr.uniform(-l/2,l/2);v=y+rr.uniform(-.184,.184)
  a0=rr.uniform(-pi,pi);height=rr.uniform(.51,1)*h
  for j in range(18):
   a=rr.uniform(-pi,pi);r=rr.uniform(.153,.373)*h
   blade(b,u,v,z-.027,a,rr.uniform(.021,.049),r,height*rr.uniform(.741,1.307),height*rr.uniform(.19,.613),'gblade'+str(rr.randrange(0,14)))
  a=a0;r=rr.uniform(.071,.236)*h
  s0=(u,v,z);s1=(u+cos(a)*r,v+sin(a)*r,z+height)
  s2=(u+cos(a)*r*1.7,v+sin(a)*r*1.7,z+height*1.112)
  if rr.random()<.728:
   b.tube(s0,s1,.008,'gblade12',4,.005)
   b.tube(s1,mid(s1,s2),.012,'gblade15',5,.026)
   b.tube(mid(s1,s2),s2,.026,'gblade'+str(rr.randrange(16,24)),5,.002)
def roofgarden():
 if 'gblade0'not in mats:grasscolours()
 for j,c in enumerate(['54433b','55463b','655246','554138','5a4a42','4e433e','735647']):
  material('hcBoard'+str(j),c,.391,.072,0,.346,8.793,.002)
 rec.chapter('一条弯曲的屋顶花园','TERRACE  /  IN DETAIL',hc.xyz(wcx,28.843,9.611),36.911,10,-78,33,6,.281)
 def viewpoint(t):
  xx=wcx-19.755+17.891*t
  return hc.xyz(xx,wy(xx)+3.762,10.241-.249*t),hc.xyz(xx+24.329,28.018,11.221),19.261+3.46*t
 rec.view=viewpoint
 rr=Random(916);b=Mesh()
 l=wcx-wlim+.858;r=wcx+wlim-.858
 # Towards the court an inaccessible maintenance strip runs between the rail and the parapet.
 arcadia(b,.761,8.176,l,r,1.681,.152,'jointgrey')
 for j in range(39):
  x0=l+(r-l)*j/39+.008;x1=l+(r-l)*(j+1)/39-.008
  arcadia(b,.795,8.321,x0,x1,1.155,.111,'hcCap','hcStone')
  arcadia(b,1.965,8.312,x0,x1,.227,.094,'hcCap','hcStone')
 for j in range(36):
  x0=l+(r-l)*j/36;x1=l+(r-l)*(j+1)/36
  for dx in [2.24]:
   glassrail(b,(x0,wy(x0)+dx),(x1,wy(x1)+dx),8.342,1.102,'hcIron','hcTeak',False)
   b.block(x0,wy(x0)+dx,8.298,.071,.078,1.119,'hcFrame',theta(x0))
   b.block(x0,wy(x0)+dx,8.296,.153,.178,.062,'hcFrame',theta(x0))
   b.block(x0,wy(x0)+dx,9.441,.069,.085,.022,'hcTeak',theta(x0))
 register(b,'平台 · 玻璃护栏和石质维修道',skywalk,'沿曲线接合玻璃，支座固定在石材槽内，顶部加木扶手')
 b=Mesh()
 # Each strip is a separate board with a mitred end where the boundary turns.
 z=8.374;pitch=.148;n=round((r-l)/pitch);pitch=(r-l)/n
 b.extrude(box(l,26.853,r,30.456),8.174,.141,'hcIron')
 for j in range(n):
  a=l+j*pitch+.003;v=l+(j+1)*pitch-.003
  y0=wy(a)+2.376;y1=wy(v)+2.376
  c='hcBoard'+str(rr.randrange(7))
  b.extrude(Polygon([(a,y0),(v,y1),(v,30.535),(a,30.535)]),8.183,z-8.183,c,c,bottom=False)
  for y2 in [(y0+y1)*.5+.074,30.449]:
   for x2 in [a+.029,v-.029]:b.cyl(x2,y2,z,.006,.004,'hcIron',6)
  count['terrace_boards']+=1
 for y in [32.174,33.349]:
  b.block(wcx,y,8.16,r-l,.148,.217,'hcStone')
 for i in range(3):
  st=len(b.v);w=42.449;d=3.523 if i==0 else 1.944
  if i==0:b.block(wcx,31.853,8.196,w,d,.126,'gravel')
 register(b,'平台 · 横向木板和紧固件',skywalk,'木板按弧形边线独立截断，板端加两排紧固件')
 b=Mesh()
 for x0 in [l+4.813,l+14.026,l+26.467,l+37.907]:
  length=5.679
  tilepier(b,x0,30.647,8.226,length,.298,.424,.135,.362,tile='graindark')
  b.block(x0,30.647,8.719,length+.106,.471,.067,'hcCap',top='hcStone')
 for i in range(81):
  x0=rr.uniform(l+.378,r-.378);v=rr.uniform(32.348,33.17)
  for j in range(13):
   x=x0+rr.uniform(-.185,.185);y=v+rr.uniform(-.16,.16);rad=rr.uniform(.023,.078)
   b.sphere(x,y,8.325,rad,rad*.857,rad*.659,rr.choice(['chalk','pale','hcStone','hcThin']),5,3,True,.347,rr)
 for k in range(8):
  t=l+.463+(r-l-.971)*k/8
  b.block(t+2.745,31.542,8.228,5.366,1.85,.134,'base',top='moss')
 register(b,'平台 · 石凳与白色卵石',skywalk,'分段砌矮墙，压石板，在窗下留一条白色卵石带')
 b=Mesh()
 for x,y,l0,h in [(l+8.661,31.136,4.621,.306),(l+15.6,31.578,7.836,.477),(l+23.326,31.074,3.621,.391),(l+31.421,31.122,5.773,.317),(l+39.887,31.633,6.516,.415)]:
  hedge(b,x,y,8.317,l0,.947,h,rr=rr,tuft=.064)
  for it in range(round(67*l0)):
   u=x+rr.uniform(-l0*.497,l0*.497);v=y+rr.uniform(-.459,.459)
   b.sphere(u,v,8.316+h-rr.uniform(.036,.064),.107,.086,.089,rr.choice(['gblade4','gblade7','gplant4','gplant5','gplant0']),5,3,True,.683,rr)
   for j in range(4):
    a=rr.uniform(-pi,pi)
    blade(b,u,v,8.295+h,a,rr.uniform(.063,.128),rr.uniform(.043,.158),rr.uniform(.094,.133),rr.uniform(.036,.062),'gplant'+str(rr.randrange(11)),2)
 for x0,height,length in [(l+1.783,.778,2.732),(l+6.621,.573,1.979),(l+19.882,.761,2.146),(l+24.814,.719,2.861),(l+34.377,.67,3.378),(l+39.79,.812,2.74)]:
  plantergrass(b,x0,31.652,8.344,length,height,rr)
 register(b,'平台 · 狼尾草和低绿篱',skywalk,'按照片在玻璃栏后补低灌木、成片细叶与弯曲花穗')
 b=Mesh()
 for x0 in [l+2.464,r-2.437]:
  b.block(x0,31.947,8.152,3.617,3.491,.228,'hcStone')
  for d in [-1,1]:glassrail(b,(x0+1.736*d,30.235),(x0+1.736*d,33.696),8.393,1.068,'hcIron','hcTeak',False)
  glassrail(b,(x0-1.753,30.219),(x0+1.753,30.219),8.393,1.068,'hcIron','hcTeak',False)
  leaf_door(b,x0,33.625,8.339,1.677,2.726,side='hcFrame',panel='hcG1')
 for x0 in [l,r]:
  b.block(x0,29.18,8.212,.48,7.673,1.126,'hcGrey',top='hcStone')
  b.block(x0,29.18,9.269,.584,7.758,.164,'hcCap',top='hcStone')
 register(b,'平台 · 两端的退台玻璃与侧门',skywalk,'在平台两端围出门区，用矮女儿墙和扶手接住高差',True)
def patio():
 # Lower terrace continues from the teaching wing toward the octagonal tower.
 b=Mesh()
 b.block(-17.872,30.562,3.986,25.48,6.924,.426,'hcSoffit',top='hcIron')
 for k in range(174):
  b.block(-30.433+.1453*k,30.503,4.393,.139,6.497,.075,'hcBoard'+str(hcr.randrange(7)))
 b.block(-17.834,27.161,4.332,25.533,.346,1.076,'hcGrey')
 b.block(-17.834,27.159,5.343,25.582,.388,.161,'hcStone')
 for v in [-28.7,-22.783,-16.92,-10.88,-5.26]:
  b.block(v,27.275,-.263,.677,.752,4.492,'hcGrey')
  b.block(v,27.28,-.032,.746,.798,.677,'hcStone')
  b.block(v,30.324,3.686,.516,6.019,.472,'hcSoffit')
 for x0 in [-29.02,-6.733]:
  bed(b,box(x0-1.42,27.288,x0+1.419,33.523),4.719,'moss','hcStone',.425)
  hedge(b,x0,30.21,4.671,2.54,5.622,.312,rr=hcr)
  plantergrass(b,x0,29.176,4.694,1.726,.612,hcr)
 leaf_door(b,-11.596,33.569,4.471,2.067,2.72,side='hcMullion',panel='hcG5')
 b.block(-11.586,32.946,4.421,2.7,1.864,.137,'hcStone')
 stepbase(b,-11.586,31.348,4.442,2.706,.771,.131,1,'hcThin',hand=False)
 for x0 in [-25.97,-20.055,-13.32,-8.733]:
  b.cyl(x0,30.191,3.93,.177,.066,'hcWarm',12)
 return b
def teach():
 teachblock();podiumwall();roofgarden()
 rec.chapter('下层平台与边廊','SECOND TERRACE',hc.xyz(-16.989,26.548,5.617),43.131,20,-119,38,1,.159)
 register(patio(),'临庭木平台 · 石座和悬廊',skywalk,'让下层木平台转接到八角楼过街廊',True,11)


sx=-16.497;sy=34.963
def rchair(b,x,y,z,a):
 # Swivel chair. Seat faces +Y. Five wheels lie on the same plane.
 j=len(b.v)
 for k in range(5):
  u,v=.247*cos(k*2*pi/5),.247*sin(k*2*pi/5)
  b.beam((0,0,.113),(u,v,.074),.037,'hcIron',.034)
  b.tube((u-.021,v,.042),(u+.021,v,.042),.041,'hcChair',7)
 b.cyl(0,0,.069,.043,.316,'hcFrame',7)
 b.block(0,.014,.356,.347,.254,.053,'hcFrame')
 b.block(0,.012,.395,.504,.456,.076,'hcChair')
 b.block(0,.017,.468,.482,.436,.034,'hcPad')
 for k in [-1,1]:b.tube((k*.237,-.193,.471),(k*.237,.219,.471),.014,'hcChair',7)
 b.beam((0,-.194,.396),(0,-.33,.715),.142,'hcFrame',.069)
 st=len(b.v)
 b.block(0,-.236,.528,.482,.073,.489,'hcChair')
 b.block(0,-.191,.551,.436,.044,.441,'hcPad')
 b.block(0,-.219,1.002,.429,.067,.032,'hcChair')
 for dx in [-.221,.221]:b.cyl(dx,-.184,.562,.016,.422,'hcChair',9)
 b.tube((-.229,-.205,1.011),(.229,-.205,1.011),.02,'hcChair',9)
 tilted(b,st,(0,-.211,.521),'X',.124)
 for d in [-1,1]:
  b.block(.255*d,-.019,.406,.034,.069,.265,'hcFrame')
  b.block(.25*d,-.033,.662,.057,.267,.031,'hcChair')
 place(b,j,x,y,z,a)
 count['seminar_chair']+=1
def curveunit(b,r,z,t0,t1,c,lev):
 def p(t,s,h):
  return (s*sin(t),c-s*cos(t),z+h)
 def seg(r0,r1,h,k,m):
  pg=Polygon([(sx0,sy0)for sx0,sy0,_ in [p(t0,r0,0),p(t0,r1,0),p(t1,r1,0),p(t1,r0,0)]])
  b.extrude(pg,z+h,k,m)
 seg(r-.167,r+.316,.734,.054,'hcOak')
 seg(r-.136,r+.286,.788,.005,'hcDesk')
 seg(r-.201,r-.147,-.023,.823,'hcOak')
 seg(r-.219,r-.14,.742,.079,'hcEdge')
 seg(r+.314,r+.34,.719,.078,'hcEdge')
 seg(r+.062,r+.248,.569,.036,'hcOak')
 # Recessed edge trim on the modesty panel and gooseneck microphone.
 for dz in [.081,.677]:b.beam(p(t0+.008,r-.206,dz),p(t1-.008,r-.206,dz),.011,'hcEdge',.013)
 for u in [t0+.008,t1-.008]:b.beam(p(u,r-.204,.084),p(u,r-.204,.687),.012,'hcEdge',.009)
 theta0=(t1+t0)/2
 if cos(theta0*31)>.16:
  t2=t0*.191+theta0*.809
  b.cyl(*p(t2,r-.072,.786),.043,.028,'hcChair',9)
  b.tube(p(t2,r-.072,.797),p(t2,r-.044,.979),.008,'hcIron',5)
  b.tube(p(t2,r-.044,.979),p(t2,r+.048,1.052),.008,'hcIron',5)
  b.sphere(*p(t2,r+.048,1.052),.022,.025,.024,'hcChair',7,4)
 b.beam(p(t0,r-.191,0),p(t0,r+.328,0),.035,'hcOak',.059)
 b.beam(p(t0,r-.145,.381),p(t0,r+.318,.381),.032,'hcOak',.728)
 b.beam(p(t1,r-.174,.791),p(t1,r+.309,.791),.021,'hcEdge',.009)
 rchair(b,*p(theta0,r+.741,.0),theta0+hcr.uniform(-.123,.117))
def seminar():
 for i,m in {'hcOak':'88502f','hcEdge':'783d21','hcDesk':'e1d2ba','hcMaple':'bc814f','hcCloth':'d4c0a0','hcCarpet':'9d9c90','hcPad':'39424d','hcChair':'202933','hcScreen':'dddfe0','hcLectern':'95532b','hcCopper2':'bda784'}.items():
  metal=i in ('hcChair','hcScreen','hcCopper2')
  wood=i in ('hcOak','hcEdge','hcLectern')
  mtl=material(i,m,(.495 if wood else .657) if not metal else .449,.134 if metal else .018,0,.273 if wood else .053 if i=='hcScreen' else .124,3.476 if wood else 14.187,.00073)
  if wood:
   nt=mtl.node_tree
   n=nt.nodes.new('ShaderNodeVectorMath');n.operation='MULTIPLY';n.location=(-792,537)
   n.inputs[1].default_value=(7.171,5.918,.58)
   nt.links.new(nt.nodes.get('Texture Coordinate').outputs['Object'],n.inputs[0]);nt.links.new(n.outputs[0],nt.nodes.get('Noise Texture').inputs[0])
  if i in ['hcChair','hcPad']:mtl.node_tree.nodes.get('Principled BSDF').inputs['Sheen Weight'].default_value=.127
 rec.chapter('弧形案例教室','U-SHAPED CLASSROOM',hc.xyz(sx,sy+5.277,1.619),18.186,16,-41,23,8,.271)
 rec.view=lambda f:(hc.xyz(sx-4.486+6.853*f,sy+1.012,2.732-.224*sin(pi*f)),hc.xyz(sx+.368,sy+8.127,1.61),17.44+2.051*f)
 def done(b,cap,note,hold=False):
  place(b,0,sx,sy)
  register(b,'阶梯教室 · '+cap,room,note,hold,7)
 b=Mesh()
 for d in [-1,1]:
  b.block(d*7.427,5.845,0,.156,11.985,5.682,'hcCloth')
  for i in range(11):
   y=.487+1.07*i
   b.block(7.324*d,y,.021,.082,1.061,4.915,'hcLight')
   b.block(7.276*d,y+.523,.016,.077,.028,4.803,'hcEdge')
  b.block(7.314*d,5.821,4.857,.207,11.553,.243,'hcOak')
 b.block(0,11.648,.027,14.984,.241,5.223,'hcOak')
 b.block(0,-.051,.026,14.886,.138,5.211,'hcLight')
 for j in range(49):
  b.block(0,.018,.381+j*.096,14.593,.046,.082,'hcCloth')
 for i in range(9):b.block((i-4)*1.61,.056,.391,.026,.063,4.661,'hcOak')
 b.block(5.885,.211,.478,1.876,.269,2.231,'hcEdge')
 b.block(5.885,.368,.539,1.701,.053,2.077,'hcOak')
 b.block(5.253,.396,1.461,.223,.041,.039,'hcIron')
 b.block(0,5.838,.011,14.814,11.767,.061,'hcCarpet')
 for j in range(25):
  b.block((j-12)*.577,11.493,.289,.573,.091,4.276,'hcOak')
 done(b,'木饰面和吸声板','根据实拍中两幅投影幕的比例，定出讲台背景墙和两侧吸声墙')
 b=Mesh()
 c=7.449
 rings=[3.163,4.57,5.977]
 # Tallest level extends to the exit aisles at the room's back.
 whole=box(-7.329,.008,7.329,10.193)
 for i,r in enumerate(rings[1:]):
  r0=r-.259
  cut=Point(0,c).buffer(r0,quad_segs=35).union(box(-r0,c,r0,12.27))
  pg=whole-cut
  b.extrude(pg,.041,.176*(i+1)+.032,'hcOak','hcCarpet')
  band=(cut.buffer(.034)-cut).intersection(whole)
  b.extrude(band,.047+.176*(i+1),.031,'hcCopper2')
 b.block(0,10.963,.023,14.639,1.546,.052,'hcCarpet')
 for d in [-1,1]:
  for j in range(2):
   b.block(d*(4.756+1.424*j),10.312,.046,1.414,.276,.113+.176*j,'hcCarpet')
   b.block(d*(4.756+1.424*j),10.459,.039,1.42,.028,.121+.176*j,'hcOak')
 done(b,'三级弧形地坪','从前排起逐级抬高，沿弯曲的踏步边缘收金属压条')
 for j,r in enumerate(rings):
  b=Mesh();z=.074+.176*j
  # A gap at each diagonal gives access to the row from the middle of the room.
  for aa,bb in [(-pi*.5,-.811),(-.811,.811),(.811,pi*.5)]:
   aa=aa+(.506/r if aa>-pi*.5 else 0)
   bb=bb-(.506/r if bb<pi*.5 else 0)
   seats=max(1,round((bb-aa)*r/.896));dt=(bb-aa)/seats
   for k in range(seats):
    u=aa+k*dt;v=aa+(k+1)*dt
    curveunit(b,r,z,u,v,c,j)
  for d in [-1,1]:
   for k in range(3):
    y=c+.436+k*.872
    b.block(r*d,y,z-.032,.047,.873,.851,'hcOak')
    b.block((r+.201)*d,y,z+.736,.481,.874,.061,'hcEdge')
    b.block((r+.196)*d,y,z+.787,.446,.833,.017,'hcDesk')
    b.block((r+.193)*d,y+.426,z,.395,.033,.738,'hcOak')
    rchair(b,(r+.835)*d,y,z,d*pi/2+hcr.uniform(-.161,.139))
  done(b,'第 %d 排桌椅'%(j+1),'沿第 %d 道圆弧逐席布置连续课桌、皮椅和五爪脚轮'%(j+1))
 b=Mesh()
 for x in [-3.317,3.317]:
  b.block(x,11.33,1.298,4.123,.169,3.142,'hcIron')
  b.block(x,11.22,1.401,3.912,.062,2.931,'hcScreen')
  b.block(x,11.163,4.334,4.282,.179,.143,'hcIron')
  b.block(x,11.158,1.29,4.137,.061,.034,'hcMullion')
  b.cyl(x+2.059,11.147,1.366,.007,3.012,'hcIron',7)
  for z in [1.348,4.363]:b.block(x,11.102,z,4.121,.052,.015,'hcFrame')
  b.cyl(x,6.031,4.334,.043,.786,'hcThin',7)
  b.block(x,6.04,4.192,.559,.451,.219,'hcLight')
  b.tube((x+.118,6.226,4.271),(x+.118,6.369,4.271),.074,'hcIron',12)
  b.tube((x+.118,6.365,4.271),(x+.118,6.386,4.271),.054,'hcG3',12)
  b.block(x,6.037,4.193,.571,.463,.031,'hcCap')
  for i in range(16):b.block(x+(i-7.5)*.027,5.811,4.226,.018,.019,.115,'hcMullion')
  b.block(x-.238,5.811,4.331,.013,.021,.017,'courtmarker')
 b.block(0,11.329,1.312,2.217,.129,3.096,'silver')
 for z in [1.364,2.864]:b.block(0,11.254,z,2.136,.067,1.462,'hcScreen')
 for d in [-1,1]:
  x=d*6.355
  unitdoor(b,x,11.419,.078,1.437,2.632,0)
  for u in [-.567,.569]:
   b.block(x+u,11.262,.385,.029,.017,2.071,'hcWalnut')
  for v in [.379,2.443]:
   b.block(x,11.262,v,1.152,.017,.032,'hcWalnut')
  b.block(x,11.195,3.851,.289,.294,.737,'hcChair')
  b.block(x,11.031,3.885,.259,.054,.67,'hcFrame')
  for k in range(9):b.block(x,11.002,3.962+k*.067,.224,.009,.019,'hcChair')
  b.block(x,10.987,3.919,.039,.017,.022,'hcThin')
  b.block(x+d*.826,11.415,1.018,.119,.091,.118,'hcLight')
 b.block(0,9.013,.073,1.422,.778,.13,'hcEdge')
 b.block(0,9.034,.186,1.279,.671,.851,'hcOak')
 b.block(0,9.021,.933,1.622,.901,.196,'hcLectern')
 b.block(0,9.061,1.124,1.611,.794,.038,'hcOak')
 sign(b,'大连理工大学经济管理学院',0,8.556,1.038,1.466,.108,'hcIron',.014)
 b.block(0,8.921,1.153,.334,.274,.029,'hcFrame')
 b.block(.442,9.219,1.16,.238,.118,.018,'hcFrame')
 for i in range(5):b.block(.371+i*.038,9.22,1.178,.016,.037,.006,'hcThin')
 b.block(0,9.231,1.163,.457,.127,.017,'hcIron')
 for i in range(13):
  for k in range(4):
   b.block(-.195+.0325*i,9.186+.031*k,1.179,.029,.027,.003,'hcFrame')
 rchair(b,.15,10.164,.079,pi-.179)
 b.cyl(-.62,9.327,1.161,.047,.128,'hcSoffit',16)
 b.cyl(-.62,9.327,1.286,.046,.006,'hcDark',16)
 for i in range(4):
  b.tube((-.62,9.327,1.231),(-.62+.053*cos(i*1.7),9.324+.048*sin(i*1.7),1.39+i*.007),.006,['hcIron','steelblue','hcWalnut','hcIron'][i],7)
 for d in [-1,1]:
  b.block(d*.524,8.687,1.16,.02,.599,.008,'hcEdge')
 b.cyl(0,8.936,1.169,.033,.164,'hcFrame',8)
 st=len(b.v);b.block(0,8.901,1.302,.527,.044,.264,'hcFrame')
 b.block(0,8.938,1.326,.503,.019,.207,'hcG0');tilted(b,st,(0,8.917,1.306),'X',-.315)
 for d in [-1,1]:
  b.tube((d*.584,8.789,1.145),(d*.541,8.811,1.429),.013,'hcIron',6)
  b.tube((d*.541,8.811,1.429),(d*.401,9.014,1.494),.012,'hcIron',6)
  b.sphere(d*.397,9.02,1.495,.026,.049,.026,'hcIron',7,4)
 done(b,'双幕与讲台','装入升降白板、双投影幕和讲台，补上鹅颈话筒与屏幕')
 b=Mesh()
 b.block(0,5.846,5.096,15.18,12.285,.234,'hcCap')
 for j in range(19):
  for k in range(24):b.block((k-11.5)*.601,.306+.6*j,5.051,.598,.597,.053,'hcLight')
 for x in [-5.693,-3.206,0,3.206,5.693]:
  for y in [1.059,3.367,5.794,8.274,10.672]:
   b.block(x,y,5.026,1.203,.366,.063,'hcCap')
   b.block(x,y,5.012,1.133,.281,.038,'hcLed')
 for x in [-3.361,3.361]:
  for y in [3.06,8.794]:hcfill(room,'案例教室 · 漫射光',sx+x,sy+y,4.947,4.54,432,(1,.952,.901))
 for x in [-4.236,4.236]:
  b.block(x,5.341,5.023,.796,.786,.072,'hcThin')
  for j in range(6):b.block(x,5.341,5.018-j*.004,.719-.087*j,.733-.087*j,.011,'hcFrame'if j%2==0 else 'hcCap')
 for j in range(16):b.block(0,.512+j*.603,5.029,14.01,.012,.024,'hcCap')
 for k in range(21):b.block((k-10)*.601,5.818,5.028,.012,10.943,.028,'hcCap')
 for x in [-5.159,-1.187,1.116,5.129]:
  for y in [2.247,6.995,9.576]:
   b.cyl(x,y,5.014,.054,.051,'hcThin',13)
   b.cyl(x,y,4.993,.026,.034,'hcMullion',12)
 for x in [0,-3.216,3.216]:
  for y in [5.176,8.825]:
   b.cyl(x,y,5.002,.084,.058,'hcLight',16)
   b.cyl(x,y,4.989,.059,.021,'hcCap',16)
 b.block(0,5.863,4.903,14.909,.363,.224,'hcLight')
 for d in [-1,1]:
  b.block(d*7.037,5.799,4.679,.554,11.641,.469,'hcLight')
  b.block(0,5.678+d*5.476,4.679,14.147,.481,.469,'hcLight')
 done(b,'声学吊顶和灯带','排吸声吊顶板和灯具，留出投影光路',True)

