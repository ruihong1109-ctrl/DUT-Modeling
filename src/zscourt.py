"""Plaza inlay and entrance bays of the chemistry court. 
Tile, riser and arch dimensions are interpreted from the school's oblique photograph.
"""
from zhishun import *
from shapely import affinity
from masonry import arched,arcpath,brickskin
from architecture import glyph
from paving import patchheight
import mobility
from hardscape import exclude,park_lamp
from random import Random
pale='广场 · 麻面';tawny='广场 · 浅红';dark='广场 · 灰石';soft='广场 · 浅砂'
Zc=.076
Zl=-3.152
TH=149.031;TK=-100.72
arcc=Point(TH,TK)
def ring(r,x=CX,y=CY):return Point(x,y).buffer(r,quad_segs=80)
def cutarc(x,y,r,a,b,rad=0.,n=36):
 p=[(x+r*cos(t),y+r*sin(t))for t in np.linspace(a,b,n+1)]
 q=[(x+rad*cos(t),y+rad*sin(t))for t in np.linspace(b,a,n+1)] if rad else [(x,y)]
 return Polygon(p+q)
def stitle(n,en,x,y,w,z=1.,tilt=43,az=-64,sweep=51,zoom=.17):
 rec.chapter(n,en,M.xyz(x,y,z),w,tilt,az,sweep,8,zoom)
def courtyard():
 tinit();stitle('知顺楼 · 圆场','BANDS OF STONE',CX,CY,83.,1.04,55,-133,66,.319)
 # The three dark rings are split at the axes. The square pavement continues
 # across each change in colour. Cut all partly covered slabs to the curve.
 rings=[ring(17.178)-ring(15.945),ring(12.744)-ring(10.917),ring(9.681)-ring(8.918)]
 break1=box(CX-13.817,CY-.892,CX-7.717,CY+1.113)
 break2=box(CX-.533,CY-14.937,CX+.533,CY+13.922)
 break3=box(CX+7.41,CY-1.918,CX+14.01,CY+2.078)
 bands=unary_union([rings[0], (rings[1]-break1)-break2, (rings[2]-break1)-break3,box(CX-15.997,CY-.686,CX-8.958,CY+.678),box(CX-1.027,CY+8.947,CX+1.049,CY+12.432),box(CX-.927,CY-12.328,CX+1.039,CY-8.945)])
 digits=[]
 for j,c in enumerate('1949'):
  p=glyph(c);l,d,r,t=p.bounds
  p=affinity.translate(p,-.5*(l+r),-.5*(d+t))
  p=affinity.scale(p,1.591/(r-l),3.187/(t-d),origin=(0,0))
  p=affinity.rotate(p,180,(0,0))
  digits.append(translate(p,CX+(1.5-j)*2.119,CY+4.926))
 letters=unary_union(digits)
 b=Mesh()
 b.extrude(ring(24.434),-.641,.694,'jointgrey')
 tessellate(b,ring(22.348)-bands-letters,Zc,.757,.751,['麻面银白','麻面银白',pale,'阶石3'],(CX,CY),detail=1,base=False,pitch=.009)
 sendz(b,'浅石铺面','统一圆场里的方砖排布，按环带和数字边界逐块裁切','中心广场')
 b=Mesh()
 tessellate(b,bands,Zc,.757,.751,[dark,'芝麻灰',dark],(CX,CY),detail=1,base=False,pitch=.009)
 tessellate(b,letters,Zc,.757,.751,dark,(CX,CY),detail=1,base=False,pitch=.009)
 for j in range(3):
  a1=22.348+.684*j;a2=a1+.684;n=round((a1+a2)*pi/.787);da=tau/n
  for i in range(n):
   a=da*(i+(j%2)*.5)
   b.extrude(cutarc(CX,CY,a2-.005,a+.00021,a+da-.00021,a1+.003,2),Zc-.061,.061,RR.choice(['广场 · 深砂','广场 · 深砂','广场 · 浅砂','广场 · 深砂',tawny]))
 sendz(b,'三道拼环与纪年','用灰石补全嵌环、1949 字样和粉色石边带','中心广场')
 # Metal inspection covers at the visible stations on the perimeter.
 b=Mesh()
 for a in [.146,.989,1.772,2.292,2.597,2.902,-2.319,-1.241,-.176]:
  u=CX+20.651*cos(a);v=CY+20.651*sin(a)
  b.cyl(u,v,Zc-.126,.427,.139,'lxGrip',28)
  b.cyl(u,v,Zc+.009,.399,.01,'lxSilver',28)
  for k in range(-5,6):
   l=sqrt(.365**2-(k*.063)**2)
   b.block(u,v+k*.063,Zc+.017,2*l,.009,.004,'阳台 · 深色栏杆')
 sendz(b,'检修盖板','在环形石带内侧落下检修井和防滑凹纹','中心广场')
 exclude(M,ring(30.1))
def portico():
 tinit()
 stitle('广场 · 红砖拱门','MASONRY ARCH',CX,CY-1.331,20.637,4.137,15,-125,48,.241)
 b=Mesh()
 # A small red gate set slightly to the east of the courtyard centre.
 # Deep returns on both jambs, a vaulted lintel, coping and expressed corbels.
 d=8.635;w=7.099;h=8.247;y0=CY-1.477
 for side in [-1,1]:
  st=len(b.v)
  e=w/2-.929
  profile=Polygon([(-w/2,.0),(w/2,.0),(w/2,7.781),(2.845,7.781),(0,h),(-2.845,7.781),(-w/2,7.781)])
  hole=arched(0,-.01,3.485,5.772,.793,36)
  body=profile-hole
  solid_xz(b,body,-.782,1.567,red)
  # A real alternating brick bond on the visitor side.
  brickskin(b,body,red,1,-.783,seed=1279+side)
  outer=arched(0,-.02,3.486,5.762,.793,36,dr=.593)
  band=(outer-hole).intersection(box(-2.394,4.703,2.394,6.59))
  solid_xz(b,band,-.975,.262,white)
  solid_xz(b,band,.729,.131,white)
  for sx in (-1,1):
   x=sx*e
   b.block(x,0,-.345,1.949,1.884,.712,'广场 · 深砂')
   b.block(x,.0,.307,1.895,1.829,2.13,red)
   b.block(x,.0,2.423,2.026,1.939,.211,white)
   b.block(x,.0,2.628,1.761,1.733,h-2.677,red)
   b.block(x,.0,7.931,1.835,1.826,.256,white)
   b.block(x,.0,8.152,1.734,1.674,.17,'麻面米黄')
   for xo in [x-.613,x+.613]:
    b.block(xo,-.896,2.615,.129,.124,5.577,'lxB')
  for sx in [-1,1]:
   # The school's ground photograph shows a broad pale panel above each pier.
   u=sx*2.613
   b.block(u,-.943,6.252,1.008,.163,1.832,white)
   b.block(u,-1.033,6.431,.763,.051,1.518,'阶石1')
   for i in [-1,0,1]:b.block(u+i*.227,-1.079,6.753+.053*abs(i),.067,.053,.952,'麻面银白')
   b.beam((0,-.043,8.286),(sx*2.822,-.043,7.84),1.636,white,.193)
  place(b,st,CX+d*.5*side,y0,Zc,side*pi/2)
 b.extrude(box(CX-d*.5-.976,y0-w*.5-.096,CX+d*.5+.976,y0+w*.5+.096)-box(CX-d*.5+1.037,y0-w*.5+1.812,CX+d*.5-1.037,y0+w*.5-1.812),Zc-.287,.289,'阶石3')
 sendz(b,'双面拱门','挖出两道通透的拱券，正立面错缝砌砖，压住浅色石边','中心广场')
 b=Mesh()
 for s0 in [-1,1]:
  st=len(b.v)
  facade=rectangle(.0,0,d-1.514,7.885)
  hole=arched(0,-.02,4.474,5.941,.869)
  solid_xz(b,facade-hole,-.635,1.312,red)
  outer=arched(0,-.02,4.474,5.941,.869,dr=.371)
  solid_xz(b,(outer-hole).intersection(box(-2.831,4.768,2.831,6.571)),-.724,.188,white)
  b.block(0,.0,7.856,d-1.361,1.45,.277,white)
  for x in [-2.991,2.991]:
   b.block(x,0,.031,1.384,1.408,2.381,red)
   b.block(x,0,2.423,1.507,1.531,.211,white)
  place(b,st,CX,y0+2.644*s0,Zc,pi if s0>0 else 0)
 b.block(CX,y0,Zc+7.51,d-1.453,w-1.737,.434,'麻面银白')
 b.block(CX,y0,Zc+7.93,d-1.63,w-1.848,.064,'阶石0')
 sendz(b,'侧拱与屋面','添加连向侧街的拱口、四角石帽和顶部收边','中心广场')
 rec.take('绕过拱门，从斜上方检查内院地面和门洞',6,True,True)
def zsfirst():westchem();courtyard();portico()
def arcade():
 stitle('知顺楼 · 文化墙','HISTORY WALK',CX+11,CY+22.928,45.341,2.163,17,-98,38,.179)
 b=Mesh()
 # Set each arch on a chord rather than a tangent, so the joints meet around the ring.
 for segment,(r,n,a0,da)in enumerate([(29.217,9,.186,.117),(28.789,5,1.814,.116)]):
  for j in range(n):
   a=a0+j*da
   x=CX+r*cos(a);y=CY+r*sin(a);st=len(b.v)
   w=2*r*math.tan(da/2)
   post=rectangle(0.,.012,w+.065,3.591)
   outline=arched(0,.001,w-.72,2.961,.473,24)
   hole=arched(.0,-.01,w-1.061,2.677,.421,24)
   solid_xz(b,post-outline,-.083,.571,red)
   solid_xz(b,outline-hole,-.169,.692,white)
   for side in [-1,1]:
    u=side*(w/2-.139)
    b.block(u,.0,.0,.311,.651,3.913,white)
    b.block(u,.0,3.778,.352,.69,.143,'麻面米黄')
   b.block(0,.179,3.553,w+.163,.736,.151,white)
   solid_xz(b,hole,.314,.145,'广场 · 深砂')
   # Alternating brushed metal panels and pale render, left unlettered.
   b.block(0,.262,.342,w-1.232,.092,1.943,'lxBand'if j in [4,6]else'阶石0')
   for d in range(6):
    b.block(0,.191,.677+.194*d,w-1.883-(d%3)*.147,.033,.036,'芝麻灰')
   place(b,st,x,y,Zc,a-pi/2)
  for i in range(n//3):
   a=a0+(i*3+1)*da
   line=LineString([(CX+(r-1.04)*cos(t),CY+(r-1.04)*sin(t))for t in np.linspace(a-da*.93,a+da*.93,14)])
   pg=line.buffer(.821,cap_style=2)
   b.extrude(pg,Zc-.218,.393,'阶石0','midsoil')
   kerb(b,pg,Zc+.264,.211,.133,white,'阶石2')
   hedgerow.row(M,G+'/内院植栽',line,Zc+.175,1.292,.837,'常青',0,297+i+23*segment)
  sendz(b,'拱廊 '+str(segment+1),'沿圆场外侧逐段安放花池和带白边的浅拱，不虚构模糊的铭文','中心广场')
  b=Mesh()
 for i,(a,r,h,w,k)in enumerate([(-.653,24.941,8.175,6.054,'plane'),(-.893,23.181,4.111,3.231,'lilac'),(-.398,23.431,4.317,3.594,'crepe')]):
  x=CX+r*cos(a);y=CY+r*sin(a)
  b.cyl(x,y,Zc-.284,1.321,.546,'广场 · 钢灰',28,1.469)
  b.cyl(x,y,Zc+.229,1.396,.053,'midsoil',28)
  arbor.grow(*M.xyz(x,y,Zc+.276),k,h,w,771+i,G+'/内院植栽',.82*i,1,i%3)
  for j in range(9):
   t=tau*j/9
   hedgeball.shrub(G+'/内院植栽',M.xyz(x+.924*cos(t),y+.924*sin(t),Zc+.274),(.791,.769,.417),'紫',j%2,0,t)
 sendz(b,'树池与小乔木','按实景中一高两低的树冠安放树池，补植紫叶灌木','中心广场')
def walks():
 stitle('知顺楼 · 内街','WALKS BETWEEN THE WINGS',244,-135,143.,6.917,49,-61,-49,.213)
 # South fan stair meets the upper plaza on a raised square gallery.
 platform=box(TH-.021,TK-7.261,184.772,TK+13.713)
 p0=unary_union([ring(34.738),box(159.43,-115.647,223.136,-75.812),box(216.821,-160.884,245.842,-112.438),box(232.361,-166.986,350.246,-127.334),box(326.816,-164.893,352.736,-116.346),box(187.351,-151.833,240.77,-101.231),platform,box(TH-.031,TK-6.51,TH+9.234,TK+19.662)])
 p0=p0-P.buffer(-.071)-ring(24.409)
 # Clip against the narrowing wing to the east.
 p0=p0-box(145.,-146.,179.761,TK-7.169)
 # Match the photo's warmer band at every third cross-street.
 b=Mesh();areas=[]
 for k,(x0,x1)in enumerate([(145.,190.),(190.,239.),(239.,293.),(293.,356.)]):
  pg=p0.intersection(box(x0,-211,x1,-28))
  b.extrude(pg,-3.741,.0+.349+3.448,'广场 · 深砂')
  def tone(i,j,x,y):
   if x>231 and (i+1)%15 in (1,2):return '广场 · 浅红'
   return RR.choice(['阶石0','阶石3','阶石2','阶石6','广场 · 浅砂'])
  tessellate(b,pg,Zc,.744,.744,tone,(0,0),detail=1,base=False,pitch=.008)
  sendz(b,'沿楼步道 '+str(k+1),'把方石铺到墙根和连桥底下，补齐进出单元门的小路','人行与踏步')
  b=Mesh();areas.append(pg)
 exclude(M,p0.buffer(.52))
 for x,y in [(241.374,-145.451),(275.123,-147.177),(284.417,-159.87),(309.697,-148.331),(338.79,-146.736)]:
  if p0.contains(Point(x,y)) and P.distance(Point(x,y))>2.32:
   park_lamp(b,x,y,Zc,4.22,.59,'lxGrip')
 for i in range(12):
  x=265.671+i*2.722;y=-154.343
  b.block(x,y,Zc-.181,2.669,.201,.194,'广场 · 深砂')
  b.cyl(x-1.232,y,Zc,.029,.076,'lxGrip',10)
 sendz(b,'内街灯具与排水槽','沿内街布置齐平排水盖板，在楼间空地安装路灯','人行与踏步')
 # Tiled bays for bicycles, out of the through route.
 bank=mobility.cycle_bank(G+'/自行车棚',3,True)
 for j in range(2):
  mobility.bikepark(bank,M,281.781+22.471*j,-145.961,Zc,-pi/2,11 if j else 14,.823,1171+j)
 rec.take('在靠墙处固定两组车架，按车位复用三种车架和辐条',6,True,True)
def stairfan():
 stitle('知顺楼 · 扇形台阶','TERRACED ENTRANCE',TH-3.618,TK,55.,-.347,32,-122,35,.193)
 b=Mesh();rise=(Zc-Zl)/21
 r0=5.666;r1=9.547;r2=12.24;r3=16.553
 # Half-circular entries. Stone treads have radial joints and a continuous
 # riser bed, resting on a common apron below the plaza grade.
 b.extrude(box(TH-17.644,TK-18.772,TH+.0,TK+18.821),Zl-.987,.987,'广场 · 深砂','阶石1')
 b.extrude(cutarc(TH,TK,r0,pi/2,pi*1.5,0,64),Zl-.152,Zc-Zl+.089,'广场 · 深砂')
 tessellate(b,cutarc(TH,TK,r0,pi/2,pi*1.5,0,64),Zc,.743,.743,['阶石1','阶石3','阶石6'],detail=1)
 sendz(b,'上平台','把圆场南侧的半圆平台同外街相接','人行与踏步')
 def arc(r,a):return TH+r*cos(a),TK+r*sin(a)
 for j,(ra,rb,num,off)in enumerate([(r0,r1,10,0),(r2,r3,11,10)]):
  b=Mesh()
  for k in range(num):
   z=Zc-(off+k+1)*rise
   inside=ra+(rb-ra)*k/num
   outside=ra+(rb-ra)*(k+1)/num
   b.extrude(cutarc(TH,TK,outside,pi/2,1.5*pi,inside-.004,128),Zl-.264,z-Zl+.219,'广场 · 深砂')
   n=round(inside*pi/1.029)
   for i in range(n):
    a=pi/2+pi*i/n;c=a+pi/n
    b.extrude(cutarc(TH,TK,outside+.013,a+.00037,c-.00037,inside+.003,4),z-.069,.069,'阶石'+str(RR.randrange(8)))
    b.extrude(cutarc(TH,TK,outside-.038,a+.00037,c-.00037,outside-.049,3),z-.003,.006,'阶石条纹')
  # Radial stone cheek walls with a returned handrail.
  for a in [pi/2+.067,pi-.577,pi+.577,1.5*pi-.067]:
   rail=[]
   for k in range(num):
    r=ra+(rb-ra)*(k+.5)/num;x,y=arc(r,a);z=Zc-(off+k+1)*rise
    if not k or k==num-1 or k%3==0:
     b.cyl(x,y,z-.101,.039,1.012,'lxSilver',9)
    rail.append((x,y,z+.912))
   b.rail(rail,.051,'lxSilver',9)
  if j==0:
   z=Zc-num*rise;landing=cutarc(TH,TK,r2,pi/2,pi*1.5,r1,128)
   b.extrude(landing,Zl-.363,z-Zl+.271,'广场 · 深砂')
   tessellate(b,landing,z,.633,.637,['阶石0','阶石1','麻面米黄'],detail=1)
  sendz(b,'弧阶 '+str(j+1),'沿不同半径分割踏面，保留共同的步高、扇形平台和中间扶手','人行与踏步')
 b=Mesh()
 for r,fl in [(3.731,Zc),(r1+.382,Zc-10*rise),(r2-.437,Zc-10*rise),(r3+.446,Zl)]:
  for a,c in [(pi/2+.266,pi-.684),(pi-.375,pi+.375),(pi+.684,1.5*pi-.266)]:
   pg=cutarc(TH,TK,r+.143,a,c,r-.139,34)
   b.extrude(pg,fl-.124,.641,'广场 · 深砂')
   b.extrude(pg.buffer(.043),fl+.495,.099,white)
 for i in range(5):
  x=TH+2.781+i*4.934;y=TK-7.194
  b.block(x,y,-3.513,.746,.744,4.677,soft)
  b.block(x,y,1.114,.823,.823,.153,white)
  b.cyl(x,y,1.248,.367,.054,'midsoil',12)
  hedgeball.shrub(G+'/台阶绿化',M.xyz(x,y,1.291),(.724,.704,.563),'青',i%2,0,i*.879)
 b.block(TH+12.621,TK-7.194,-3.612,20.34,.344,4.44,'广场 · 深砂')
 b.block(TH+12.621,TK-7.194,.795,20.433,.447,.11,'麻面米黄')
 sendz(b,'弧形坐缘','沿上下平台布置弧形石凳、挡墙和独立花座','人行与踏步')
 rec.take('从校道一侧复核台阶落差和石栏之间的通行空间',6,True,True)
 print('CHEM FAN',rise,21,round(Zc-Zl,4),flush=True)
def zsfull():zsfirst();walks();arcade();stairfan()

def ramparts():
 stitle('入口 · 高低街','SIDE STREET',159.415,-119.338,56.,2.512,31,-72,47,.242)
 b=Mesh()
 # Recessed lower street, a red projecting tower and a glazed lobby.
 y0=-125.198;x0=155.691
 base=unary_union([box(132.7,-118.019,179.791,TK-7.105),box(138.501,-133.84,161.042,-108.201),box(149.091,-121.847,174.911,-110.18)])-P
 base-=box(130.633,TK-18.782,TH,TK+18.828)
 tessellate(b,base,Zl,.782,.441,['阶石3','阶石7','阶石4','阶石0'],detail=1,pitch=.008)
 b.block(TH-.581,-118.617,Zl-.431,1.18,1.629,.418,'阶石2')
 sendz(b,'落差与侧街','沿东侧单独铺设下层地坪，给入口玻璃罩与停放区留出标高','人行与踏步')
 b=Mesh();st=0
 b.block(.0,3.21,Zl-.764,7.426,6.907,9.991,red)
 b.block(.0,2.619,6.032,7.647,5.996,.286,white,top='lxBack')
 b.block(.0,1.344,6.294,7.463,3.269,.367,red)
 for j in range(5):
  z=Zl+(j+1)*.1481
  b.block(.0,-4.407+.189*j,Zl-.281,7.4-.079*j,4.237-.378*j,z-Zl+.281,'阶石2',top='阶石1')
 z=Zl+.7405
 b.block(0,-1.309,z-.347,6.986,2.476,.347,'阶石4')
 for j in range(6):
  u=(j-2.5)*1.077
  panel(b,u,z,1.078,3.091,RR,1,frame0,-2.667,0,False)
  panel(b,u,z+3.111,1.078,1.986,RR,1,frame0,-2.667,0,False)
  for side in [-1,1]:
   if j in [1,2,3,4]:b.cyl(u+.413*side,-2.766,z+.773,.017,.681,'lxSilver',8)
  b.block(u,-.436,z+5.098,1.068,.091,2.529,'skyPane8')
  b.block(u-.503,-.501,z+5.091,.078,.122,2.522,'lxSilver')
 b.block(0,-1.526,z+5.093,6.767,3.012,.211,white,top='lxSilver')
 for side in [-1,1]:
  b.block(3.241*side,-1.341,z,.129,2.564,5.093,'skyPane8')
  for j in range(4):b.block(3.247*side,-.221-j*.781,z,.143,.083,5.192,'lxSilver')
  b.block(3.519*side,-1.901,Zl-.442,.373,4.488,1.517,'广场 · 深砂')
  railing(b,(3.591*side,-6.418,Zl+.107),(3.591*side,-4.654,z),.884,'lxSilver',.964)
 place(b,st,x0,y0,.0,-pi/2)
 sendz(b,'侧门玻璃厅','按入口侧面照片增加突出墙外的双层玻璃雨棚和五级小台阶','入口')
 b=Mesh();x=174.718
 # Down from the plaza, with turned cap and a low guard along the side.
 d=.319;dzs=(Zc-Zl)/21
 for j in range(21):
  y=TK-7.181-d*(j+.5);z=Zc-(j+1)*dzs
  b.block(x,y,Zl-.281,3.939,.331,z-Zl+.257,'广场 · 深砂')
  for side in [-1,1]:b.block(x+.9845*side,y,z-.091,1.963,.328,.091,'阶石2')
 for side in [-1,1]:
  x1=x+side*1.941
  p=(x1,TK-7.211,Zc-.112);q=(x1,TK-13.725,Zl-.05)
  b.beam(p,q,.346,'广场 · 深砂',.453)
  railing(b,p,q,1.07,'lxSilver',1.031)
 for j in range(6):
  x=153.883+j*2.579
  b.block(x,-111.693,Zl-.161,2.181,1.527,.471,soft,top='midsoil')
  hedgerow.run(M,G+'/入口窄篱',x,-111.693,Zl+.302,2.128,1.277,.813,'常青',0,.0,900+j)
  if j in [0,3,5]:arbor.grow(*M.xyz(x,-111.693,Zl+.302),'cypress',7.73+.275*j,2.503+.049*j,357+j,G+'/入口窄篱',.774*j,1)
 for j in range(8):
  x=160.579+j*1.311
  for u in [x-.493,x+.493]:
   b.cyl(u,-115.519,Zl-.061,.04,.723,'lxSilver',8)
  b.tube((x-.493,-115.519,Zl+.632),(x+.493,-115.519,Zl+.632),.041,'lxSilver',8)
 for i in range(3):
  x=TH+.167;y=TK+6.724+4.086*i
  b.block(x,y,Zl-.162,.621,.653,4.553,soft)
  b.block(x,y,1.186,.689,.711,.092,white)
 for i in range(2):railing(b,(TH+.113,TK+6.724+4.086*i,Zc),(TH+.113,TK+10.81+4.086*i,Zc),1.106,'lxSilver',1.02)
 b.block(TH+.149,TK-6.407,Zl-.155,.527,1.962,4.366,'广场 · 深砂')
 b.block(TH+1.511,TK-7.209,Zl-.183,3.046,.527,4.394,'广场 · 深砂')
 bank=mobility.cycle_bank(G+'/入口车架',4,True)
 mobility.bikepark(bank,M,165.684,-114.451,Zl,-pi/2,12,.886,8367)
 sendz(b,'东侧小梯与车架','折向下层的窄梯保留相同步高，车位依附墙脚并设半高绿篱','入口')
 for j in range(2):
  b=Mesh();x=184.649+j*3.166;y=-117.16
  # Keep the planters entirely clear of the outer pavement ring.
  for k in range(3):
   xi=x+k*.581;yi=y-2.351*k
   if P.distance(Point(xi,yi))<1.931 or centre.distance(Point(xi,yi))<24.581:continue
   b.cyl(xi,yi,Zc-.187,.963,.453,'阶石2',18,1.083)
   b.cyl(xi,yi,Zc+.233,.97,.057,'midsoil',18)
   arbor.grow(*M.xyz(xi,yi,Zc+.282),'cypress'if j else'maple',6.227+RR.random()*1.934,2.073 if j else 3.697,375*j+97*k,G+'/入口窄篱',RR.random()*tau,1)
  if b.v:sendz(b,'侧院植栽 '+str(j+1),'将常绿乔木栽入石池，留出环形步道','入口')
 b=Mesh()
 # Slender planting beds interrupt the retaining wall on both cheeks of the steps.
 for g in [-1,1]:
  bound=box(132.75,-118.338,148.846,-83.041)-arcc.buffer(16.982,quad_segs=60)
  bound=bound.intersection(box(136.,TK+(12.27 if g>0 else -17.341),148.897,TK+(17.37 if g>0 else -12.27)))
  if bound.area<1.:continue
  b.extrude(bound,Zl-.061,.372,soft,top='midsoil')
  kerb(b,bound,Zl+.364,.433,.149,white,'阶石1')
  ir=0
  for u in np.arange(136.21,148.413,1.28):
   for v in np.arange(TK+g*12.68,TK+g*17.11,g*1.15):
    if not bound.buffer(-.653).contains(Point(u,v)):continue
    hedgeball.shrub(G+'/台阶绿化',M.xyz(u,v,Zl+.301),(1.731,1.581,.751+.137*RR.random()),'暖',ir%2,0,.794*ir);ir+=1
 sendz(b,'弧阶两翼','用白边低池收住两侧挡土墙，逐个安放灌木球','入口')
 rec.take('从侧街回到台阶下方，核对拱门全高和两层庭院的衔接',6,True,True)
def zscourt():zsfull();ramparts()

