"""Sight lines through the eastern glass. The 2015 reference for room 202
was followed by the 2018 change from 375 to 83 workstations. Loose furniture
is interpretive. The core and slabs follow the six diagrams in lingxi.py."""
from lingxi import *
from botany import Variants
G1=G+'/室内'
photo='https://lib.dlut.edu.cn/jb/info/2008/1135.htm'
update='https://news.dlut.edu.cn/xjnry/yxfc_content.jsp?urltype=news.NewsContentUrl&wbnewsid=52319&wbtreeid=1022'
def finishes():
 if '书库 · 浅榉'in mats:return
 for j,c in enumerate('675644 748796 6b7979 374c52 486696 616e87 32526e 667894 859591 bdbea9 d5cabc a8ac96 cda357 8f4b37 753b38 a88468 434857 6d8589'.split()):
  material('令希书脊'+str(j),c,.559,.016,0,.096,31.32,.00041)
 for col,n,r,m in [('d7ae77','浅榉',.366,.017),('712f1c','樱桃',.453,.021),('735338','侧板',.458,.116),('26354a','蓝布',.628,.023),('7a2b33','绯红',.543,.022),('d4d4bf','白釉',.233,.088),('181c1d','终端',.534,.146),('273039','工作屏',.137,.298),('343e3f','椅背',.519,.171),('939d9c','格栅',.338,.453),('dad7cc','矿棉',.772,.013)]:
  material('书库 · '+n,col,r,m,0,.144,18.39,.00081)
 material('书库 · 灯箱','f5dfbb',.311,.141,1.806)
 material('书库 · 教室灯','fff4dc',.401,.147,1.573)
 material('书库 · 阅读灯','ffe3bd',.306,.091,3.181)
 material('书库 · 读卡口','7dfbc9',.354,.014,1.23)
def task_area(x,y,z,w,h,power=131.,shade=(1.,.77,.532),dy=.21):
 lamp=bpy.data.lights.new('阅览区 · 面光','AREA')
 lamp.energy=power;lamp.color=shade;lamp.shape='RECTANGLE'
 lamp.size=w;lamp.size_y=h
 ob=bpy.data.objects.new(lamp.name,lamp);link(ob,G1+'/灯具')
 ob.location=Q.xyz(x,y,z)
 ob.rotation_euler=(Vector(Q.xyz(x,y+dy,z-2.704))-ob.location).to_track_quat('-Z','Y').to_euler()
 return ob
def litdeck(b,x,y,z,w,h,nx,ny,lights=True,cool=False):
 # n x m ceiling system, service provision along the two long sides.
 dx=w/nx;dy=h/ny;bottom=z+3.507
 b.block(x,y,bottom+.03,w,h,.116,'书库 · 矿棉')
 for i in range(nx+1):b.block(x+(i-nx*.5)*dx,y,bottom+.009,.019,h,.028,'书库 · 格栅')
 for j in range(ny+1):b.block(x,y+(j-ny*.5)*dy,bottom+.014,w,.021,.029,'书库 · 格栅')
 for i in range(1,nx-1,3):
  for j in range(1,ny-1,4):
   a=x+(i+.5-nx*.5)*dx;v=y+(j+1-ny*.5)*dy
   b.block(a,v,bottom-.007,dx-.016,2*dy-.041,.057,'lxSilver')
   b.block(a,v,bottom-.027,dx-.094,2*dy-.138,.042,'书库 · 教室灯'if cool else'书库 · 灯箱')
   for d in [-1,1]:b.block(a+d*.138*dx,v,bottom-.031,.016,2*dy-.112,.049,'lxSilver')
 if lights:
  lightcol=(1.,.806,.633)if cool else(1.,.738,.471)
  task_area(x,y,bottom-.056,w*.864,h*.814,3.747*w*h,lightcol)
def study_chair(b,r,x,y,z,a,color):
 # Seat centre is set back from the desk; the near edge tucks slightly under it.
 j=len(b.v)
 for d in (-1,1):
  for t in (-1,1):
   b.tube((d*.207,t*.197,.012),(d*.177,t*.166,.436),.015,'lxGrip',7)
   b.cyl(d*.207,t*.197,0,.018,.023,'书库 · 终端',7)
  b.beam((d*.179,-.168,.375),(d*.179,-.233,.773),.021,'lxGrip',.03)
 b.block(0,0,.402,.428,.416,.036,'书库 · 椅背')
 b.block(0,0,.434,.421,.398,.047,color)
 # The upholstered back has three facets wrapped on the seat.
 for k in [-1,0,1]:
  b.block(k*.136,-.219+abs(k)*.018,.588,.141,.043,.247,color,k*.249)
 b.block(0,-.234,.594,.384,.028,.043,'lxGrip')
 place(b,j,x,y,z,a)
def computer(b,x,y,z,a,busy=False):
 j=len(b.v);case='书库 · 终端'
 b.block(0,0,.0,.236,.167,.026,case)
 b.block(0,.024,.023,.072,.044,.218,case)
 b.block(0,.007,.126,.492,.057,.313,case)
 b.block(0,-.024,.155,.461,.009,.264,'书库 · 工作屏')
 b.block(.181,-.031,.135,.009,.004,.004,'书库 · 读卡口')
 if busy:
  b.block(0,-.03,.186,.308,.005,.207,'lxSilver')
  for i in range(7):b.block(-.022,-.033,.209+.023*i,.156,.005,.004,'lxGrip')
 b.block(-.044,-.31,.003,.37,.136,.019,case)
 for k in range(4):b.block(-.044,-.35+k*.028,.021,.357,.019,.008,'lxGrip')
 b.sphere(.239,-.304,.026,.033,.052,.022,case,7,4)
 place(b,j,x,y,z,a)
def groupdesk(b,r,k,pc=0):
 # 4-place desk, cable tray, 4 seats and optional electronic learning terminals.
 coat='书库 · 浅榉' if k%3 or pc else '书库 · 樱桃'
 for d in [-1,1]:
  for t in [-1,1]:
   b.block(d*1.067,t*.531,0,.057,.061,.733,'lxGrip')
   b.block(d*1.067,t*.531,0,.067,.069,.031,'书库 · 终端')
  b.block(d*1.057,0,.677,.091,1.147,.062,'lxSilver')
  b.block(0,d*.513,.652,2.173,.04,.074,'lxGrip')
 b.block(0,0,.46,2.159,.243,.103,'书库 · 格栅')
 for t in [-1,1]:
  b.block(t*.938,0,.544,.022,.16,.187,'书库 · 格栅')
 b.block(0,0,.731,2.358,1.271,.042,coat)
 b.block(0,0,.774,2.012,.071,.037,'lxGrip')
 if not pc:
  b.block(0,0,.811,.03,.035,.319,'lxSilver')
  b.block(0,0,1.113,1.842,.079,.043,'lxSilver')
  b.block(0,0,1.101,1.803,.067,.023,'书库 · 阅读灯' if k%3 else'lxTrim')
 for i in range(4):
  d=1 if i<2 else -1;xx=.576*(-1 if i%2 else 1)
  a=pi if d>0 else 0
  if pc==3 and i==3:continue
  study_chair(b,r,xx+d*r.uniform(-.051,.042),d*r.uniform(.774,.929),0,a+r.uniform(-.079,.079),('书库 · 蓝布'if k%3 else'书库 · 绯红')if pc else '书库 · 椅背')
  if i<pc:computer(b,xx,.188*d,.774,a,k==1 and i==2)
  elif r.random()<.613:
   ang=r.uniform(-.31,.41)
   b.block(xx,.313*d,.773,.16,.244,.032,'令希书脊'+str(r.randrange(18)),ang)
   b.block(xx,.313*d,.777,.158,.245,.024,'lxStone',ang)
   if r.random()<.55:b.cyl(xx+.286,.26*d,.773,.033,.203,'lxSilver',9)
def shelves(b,r,k):
 # One pair of book bays shares uprights. Dimensions are indicative.
 for d in [-1,0,1]:b.block(.926*d,0,0,.032,.57,2.246,'书库 · 侧板')
 b.block(0,0,.018,1.886,.523,.099,'书库 · 侧板')
 b.block(0,0,2.199,1.891,.58,.065,'书库 · 樱桃')
 b.block(0,0,.116,1.856,.021,2.093,'lxTrim')
 for j in range(6):
  z=.124+j*.343
  b.block(0,0,z-.011,1.872,.553,.023,'lxTrim')
  for d in [-1,1]:
   for a in [-1,1]:
    x=.463*a-.434;end=x+.877-r.uniform(.023,.183)
    while x<end-.03:
     w=min(end-x,r.uniform(.022,.061));h=r.uniform(.161,.304);dep=r.uniform(.141,.22)
     yy=d*(.254-dep/2+r.uniform(-.032,.011))
     b.block(x+w/2,yy,z+.012,w-.0017,dep,h,'令希书脊'+str(r.randrange(18)))
     if r.random()<.764:b.block(x+w/2,yy+d*dep/2,z+.057,w-.0037,.002,.025,'lxStone')
     x+=w
 # Signs are restrained marks placed on the end of the row, without inventing titles.
 for d in [-1,1]:
  b.block(d*.951,0,1.568,.023,.434,.277,'lxCobalt')
  b.block(d*.966,.016*d,1.746,.012,.286,.025,'lxRing')
def frontroom():
 finishes()
 rec.chapter('令希 · 从门厅到中庭','VESTIBULE',Q.xyz(0,-8.,7),21,9,-14,37,6,.229)
 rec.view=lambda t:(Q.xyz(1.127+t*2.945,-16.141+t*.485,6.676+.18*t),Q.xyz(-1.437,-6.46,6.477+t*.274),24.19)
 g='室内/二层门厅'
 b=Mesh()
 pave_rect(b,0,-10.583,L+.012,20.393,16.13,'grainlight',(.595,.595),1,grout='lxTrim')
 for d in [-1,1]:
  b.block(d*9.71,-12.081,L,.613,.705,4.099,'lxB')
  for y in [-15.874,-12.081,-9.297]:
   b.block(d*10.103,y,L,.58,.669,3.796,'lxB')
 b.block(0,-8.98,L+.012,6.256,.082,.002,'lxSilver')
 send(b,'门厅地砖和红砖柱','依照电子学习区照片给门厅分隔浅色地砖，砌筑落地柱',g,photo)
 b=Mesh()
 litdeck(b,0,.511,L,6.073,19.712,10,31,True,True)
 litdeck(b,0,13.665,L,32.816,6.476,52,10,True,False)
 for d in [-1,1]:
  for i in range(5):
   x=d*(5.219+i*2.283)
   b.block(x,16.836,L,.131,.148,3.512,'lxGrip')
   b.block(x,16.836,L+2.715,2.283,.129,.076,'lxGrip')
   b.block(x,16.86,L,2.283,.072,2.712,'lxLobby')
  b.block(d*9.181,-7.307,L,.476,3.877,2.518,'lxStone')
  b.block(d*9.17,-7.537,L+2.466,.531,4.236,.112,'lxGrip')
  for i in range(3):task_area(d*7.014,-8.19,11.271+i*5.528,5.52,1.51,216.,(1.,.865,.688),.779)
 litdeck(b,0,-14.736,L,20.197,10.608,34,18,True,True)
 for d in [-1,1]:
  for i in range(3):b.block(d*9.146,-16.387+3.471*i,L,.466,.514,3.568,'lxStone')
 for i in range(9):
  x=(i-4)*1.025
  b.block(x,-10.164,L+.009,.196,1.427,1.044,'lxSilver')
  b.block(x,-10.16,L+1.002,.197,1.369,.084,'lxGrip')
  b.block(x,-10.659,L+1.083,.128,.208,.023,'lxDark')
  b.block(x,-10.691,L+1.114,.067,.048,.011,'书库 · 读卡口')
  b.block(x,-10.866,L+.182,.121,.047,.659,'lxGrip')
  for d in ([-1,1]if 0<i<8 else([1] if not i else [-1])):
   b.block(x+.273*d,-10.176,L+.252,.351,.048,.719,'lxUltra')
 send(b,'入口吊顶与通道','在门斗后的转换区装入格栅灯与八条入馆通道',g,photo)
 b=Mesh()
 for d in [-1,1]:
  xc=d*7.138
  b.block(xc,-9.926,L,3.517,1.177,.897,'书库 · 樱桃')
  b.block(xc,-9.926,L+.891,3.64,1.279,.064,'lxStone')
  for i in [-1,1]:
   computer(b,xc+i*.815,-9.937,L+.955,pi)
   study_chair(b,Random(131),xc+i*.815,-8.853,L+.012,pi,'书库 · 蓝布')
  b.block(xc,-10.523,L+.218,2.553,.054,.042,'lxSilver')
  for i in range(8):
   b.block(xc+(i-3.5)*.370,-10.542,L+.32,.026,.061,.405,'书库 · 侧板')
 send(b,'门厅咨询台','在两侧布置值班桌和电脑，中央留出通往北厅和南厅的过道',g,src)
 rec.take('核对正门、门厅和楼板的关系',8,True,True)
def reading():
 from shapely import affinity
 finishes()
 g=G1+'/电子学习区与阅览室'
 rec.chapter('令希 · 电子学习区','E-LEARNING AREA',Q.xyz(41,-9,7.2),20,8,45,34,8,.141)
 rec.view=lambda t:(Q.xyz(46.739-3.844*t,-19.219+1.282*t,6.635+.26*t),Q.xyz(39.4+3.559*t,-7.696,6.11),25.273)
 # Supply a dedicated grid below the first-floor slab. Arbitrate against supporting columns.
 b=Mesh()
 litdeck(b,41.034,-13.474,L,14.64,20.931,24,35,True,True)
 litdeck(b,55.459,-12.848,L,14.331,21.896,23,37,True,True)
 litdeck(b,48.283,1.838,L,29.53,8.109,49,14,True,True)
 for x in [36.625,51.947]:
  for y in [-22.807,-14.676,-6.911,1.476]:
   b.block(x,y,L,.619,.614,3.532,'lxStone')
 # Rear frames highlighted by the clerestory windows.
 for i in range(13):
  x=34.811+2.139*i
  b.block(x,5.578,L,2.137,.097,2.128,'书库 · 樱桃')
  b.block(x,5.61,L, .043,.169,3.531,'lxGrip')
 send(b,'202 · 顶棚与隔断','参考原有红木隔断和灯盘，调整阅览区的进深',g.split(G+'/')[-1],photo)
 b=Mesh()
 for i in range(51):b.block(48.125+(i-25)*.592,-9.076,L,.011,30.507,.001,'lxTrim')
 for i in range(51):b.block(48.286,-9.076+(i-25)*.607,L,30.022,.011,.0015,'lxTrim')
 Q.put(b,'令希 · 格砖拼缝',g)
 rec.take('用六十厘米左右的格砖对齐桌组',5)
 pc=Variants('令希 · 电子阅览桌',g,4,lambda b,r,k:groupdesk(b,r,k,4),2640)
 desk=Variants('令希 · 阅读桌',g,6,lambda b,r,k:groupdesk(b,r,k),7136)
 rr=Random(6613);work=0
 # Small electronic area to the back, general reading near the windows.
 # 20 tables x 4 terminals and an accessible open seat on the 21st table.
 for i in range(5):
  for j in range(4):
   x=[35.231,38.624,41.873,46.058,49.494][i]
   y=-7.643+3.329*j
   pc.put(Q.xyz(x,y,L+.0016),Q.a,1.,rr.randrange(4));work+=4
  if i==2:rec.take('搭建电脑、键盘与四人阅览桌，给桌脚留出走线空间',6)
 b=Mesh();groupdesk(b,rr,2,3)
 ob=b.emit('令希 · 三台终端与预留座位',g,loc=Q.xyz(54.779,-4.314,L+.0016),a=Q.a);work+=3
 ob['调整资料']=update;ob['电子学习区终端数']=work
 rec.take('依据 2018 年空间调整记录，在一侧设置 83 台电脑',7)
 for x in [34.814,39.038,41.955,46.061,49.227,54.306,57.041,61.746]:
  for y in [-21.961,-18.562,-15.159,-11.759]:
   if x>59.812 and y<-19.994:continue
   if x>47. and x<50. and y<-20.:continue
   desk.put(Q.xyz(x,y,L+.0016),Q.a,1.,rr.randrange(6))
 rec.take('把靠窗一带让给普通阅览座席，桌面加上灯杆和插座',7)
 rec.take('复查过道与坐席间距',6,True,True)
 rec.chapter('令希 · 书库','OPEN STACKS',Q.xyz(6,-14,12),16,6,-7,13,8,.097)
 rec.view=lambda t:(Q.xyz(-5.646+3.613*t,-19.417,10.792+.233*t),Q.xyz(2.942+.183*t,-13.24,10.313+.413*t),22.951)
 sh=Variants('令希 · 双面木书架',G1+'/开架区',7,shelves,637)
 for level in range(2,7):
  z=zlv(level)
  b=Mesh()
  if level in (3,4,5):
   litdeck(b,0,-14.879,z,20.106,10.781,32,18,True,False)
   for x in [-8.168,-5.524,-2.763,2.763,5.524,8.168]:
    desk.put(Q.xyz(x,-18.633,z),Q.a,1.,rr.randrange(6))
    for y in [-15.362,-13.454,-11.546]:
     sh.put(Q.xyz(x,y,z),Q.a+pi*.5,1.,rr.randrange(7))
   rec.take('排布第%d层开架书库，保留玻璃窗边的阅读桌'%level,5)
  if level==6:
   litdeck(b,0,-11.623,z,20.111,4.573,34,8,True,True)
   for x in [-8.046,-4.537,4.537,8.046]:
    desk.put(Q.xyz(x,-12.187,z),Q.a,1.,rr.randrange(6))
  for d in [-1,1]:
   for x in [21.236,23.169,25.102,27.035,28.968,30.901]:
    for j in range(3):
     y=8.413+1.915*j
     sh.put(Q.xyz(d*x,y,z),Q.a+pi*.5,1.,rr.randrange(7))
   if level==6:continue
   if not (level==2 and d==1):
    litdeck(b,d*41.038,-17.582,z,14.553,13.001,24,22,True,d<0)
    for x in [35.529,38.717,41.849,46.047]:
     desk.put(Q.xyz(d*x,-21.737,z),Q.a,1.,rr.randrange(6))
     for y in [-18.684,-16.782,-14.88,-12.978]:sh.put(Q.xyz(d*x,y,z),Q.a+pi*.5,1.,rr.randrange(7))
  if b.f:Q.put(b,'令希 · 第 %d 层阅览室灯带'%level,G1+'/灯具')
  rec.take('嵌入第 %d 层的灯具并补齐远处的书架'%level,5)
 print('LX_FURNISHINGS',pc.nr,work,desk.nr,sh.nr,flush=True)
 rec.take('检查入口一侧书架和阅览桌的高度',7,True,True)
def lxreading():
 frontroom();reading()

