"""Bochuan porch, open undercroft, three stepped flights and double-arm globes.
Each stair has a structural support, a riser and projecting pavers, pitched parapet
covers and a separate return. Dimensions inferred from both views of the entrance."""
from bclobby import *
import lxstairs,hedgerow,hedgeball
g='南侧台阶'
post='书阶 · 灯杆'
wash='书阶 · 暗金线'
whitebulb='书阶 · 磨砂球'
darkcap='书阶 · 深盖板'
slate='书阶 · 夹条'
stone='书阶 · 麻面'
base=-12.321
slopes=[(6,.392,1.205),(10,.349,1.162),(16,.334,0.)]
riser_data=[]
yy=base;nn=0;rests=[]
for na,step,gap0 in slopes:
 for ib in range(na):
  nn+=1;riser_data.append((yy,step,soil0+nn*dz))
  yy+=step
 if gap0:rests.append((yy,yy+gap0,soil0+nn*dz))
 yy+=gap0
porch=yy
assert abs(riser_data[-1][-1]-upper)<.00001
v0,v1,z1=rests[0];v2,v3,z2=rests[1]
v4=porch
width=3.754;half=12.991
def finishes():
 bc_lighting();lxstairs.coating()
 if post in mats:return
 for n,c,r,m,roughness,depth in [(post,'b7b3a7',.263,.762,.13,.00026),(wash,'876b42',.264,.751,.11,.000244),(darkcap,'4a4945',.351,.447,.23,.001),(slate,'73706d',.483,.038,.439,.0011),(stone,'b3b0a9',.632,.086,.411,.00226)]:
  material(n,c,r,m,.0,roughness,32.484,depth)
 material(whitebulb,'ffe8c3',.363,.039,3.548,.068,54.744,.00043)
 for j,c in enumerate('aaa69d b3aea6 bbb5a9 aaa196 b7b1ab b3aead b6ada0 b0abc6'.split()):material(stone+str(j),c,.537,.027,.0,.426,23.752,.0016)
def sweep(b,x,pg,w,m):
 j=len(b.v);solid_xz(b,pg,-x-w/2,w,m)
 place(b,j,0,0,0,pi/2)
def nose(b,start,end,z,deep,j,r,vertical=dz):
 theta=math.atan2(end[1]-start[1],end[0]-start[0])
 w=math.dist(start,end);cx,cy=mid(start,end)
 n=max(1,round(w/1.039));sx=w/n
 cut=.5*(j%2) if w>1.37 else 0.
 i=len(b.v)
 for q in range(-int(cut>0),n):
  a=max(-w*.5,(q+cut)*sx-w*.5);c=min(w*.5,a+sx if not(q<0) else a+.5*sx)
  width0=c-a
  if width0<.027:continue
  x=(a+c)*.5
  b.block(x,.028,z-vertical-.008,width0-.005,.061,vertical-.036,stone+str(r.randrange(7)))
  paver(b,x,.5*deep-.008,z,width0,deep+.019,'阶石'+str(r.randrange(8)),.005,.0047,.051,2)
  for t in [.045,.076]:
   b.block(x,t,z-.003,width0-.047,.011,.004,'阶石条纹')
  b.block(x,.016,z-.051,width0-.009,.029,.011,'麻面银白')
  count['bo_stepstone']+=1
 place(b,i,cx,cy,0.,theta)
def facepanel(b,p,q,w,base_top,final_top,h=1.05,support=.42):
 # Straight or sloping guard in its own local plane. The tiling is set into
 # the face on both sides; beyond the supports the beam is exposed below.
 k=len(b.v);l=math.dist(p,q);a=atan2(q[1]-p[1],q[0]-p[0]);n=max(1,round(l/1.154))
 def z(x):return base_top+(final_top-base_top)*x/l
 def docurve(za,zb,ru,rv,amount):
  return Polygon([(za,z(za)-ru),(zb,z(zb)-ru),(zb,z(zb)-rv),(za,z(za)-rv)])
 core=docurve(0.,l,h+support,.054,0)
 solid_xz(b,core,-w/2,w,slate)
 r=Random(57819+int((base_top+final_top)*173.47))
 for j in range(n):
  u=j*l/n+.003;v=(j+1)*l/n-.003
  cap=docurve(u,v,.097,0.,0)
  solid_xz(b,cap,-w/2-.057,w+.114,'麻面银白')
  for d in [-1,1]:
   pg=docurve(u,v,h+support-.019,.099,0)
   solid_xz(b,pg,(w/2+.002)*d-.019,.037,stone+str(r.randrange(7)))
   for height in [.156,h+support-.113]:
    b.beam((u,d*(w/2+.022),z(u)-height),(v,d*(w/2+.022),z(v)-height),.012,slate,.021)
 place(b,k,p[0],p[1],0.,a)
def lower():
 b=Mesh();rr=Random(129731);w=half;back=-4.407
 # The broad first six steps return on both the east and west sides.
 for j in range(6):
  y,dep,z=riser_data[j]
  w=half-j*dep
  b.block(0.,(y+back)*.5+.012,-.23,2*w-.033,back-y-.009,z+.214,'花岗石勾缝')
  nose(b,(-w,y),(w,y),z,dep,j,rr)
  for d in [-1,1]:
   b.block((w-.021)*d,y+dep*.5,z-dz-.007,.053,dep-.005,dz-.041,stone+str((j+d)%5))
  nose(b,(w,y+dep),(w,back),z,dep,j,rr)
  nose(b,(-w,back),(-w,y+dep),z,dep,j,rr)
 # Both edges stop at an ashlar plinth with a narrow dark cap.
 b.block(.0,back+.04,-.11,w*2,.1,z+.116,stone)
 k=half-6*.392
 landing=box(-k,v0,k,back)-box(-8.811,v1+.066,8.811,back+.148)
 tessellate(b,landing,z1,.941,.609,'grainlight',center=(0.,v0),detail=2,grout=slate,pitch=.005)
 o=send(b,'第 1 至 6 级 · 东西回步','从最低一级大台阶展开三面踏步，每块面石的前缘留两道防滑槽',g)
 o['第一段级数']=6;o['踏步高 m']=dz;o['基准完成面']=soil0
 b=Mesh()
 for j in range(6,16):
  y,dep,z=riser_data[j]
  w=8.765
  b.block(.0,(y+back)*.5+.013,.504,2*w,back-y-.019,z-.522,'花岗石勾缝')
  nose(b,(-w,y),(w,y),z,dep,j,rr)
 b.block(.0,(v2+v3)*.5,.162,17.657,v3-v2+.04,z2-.217,'concrete')
 pave_rect(b,0,(v2+v3)*.5,z2,17.661,v3-v2,'grainlight',(.953,.571),2,grout=slate,seed=6723)
 # The cheeks step inward around a resting place on either side.
 for d in [-1,1]:
  x=8.973*d
  facepanel(b,(x,v1-.016),(x,v2+.011),.405,z1+1.146,z2+1.146,1.14,.276)
  facepanel(b,(x,v2),(x,v3+.241),.405,z2+1.146,z2+1.146,1.14,.276)
  facepanel(b,(d*(width+.31),v3+.078),(x,v3+.078),.314,z2+1.146,z2+1.146,1.14,.226)
  # Base of the canted guard completely underbuilt to the tread level.
  poly=Polygon([(v1,.128),(v3+.273,.128),(v3+.273,z2-.221),(v2,z2-.117),(v1,z1-.077)])
  sweep(b,x,poly,.38,stone)
  b.block(6.479*d,v3+.174,.063,5.013,.226,z2-.131,stone)
  x1=d*10.157
  facepanel(b,(x1,v0-.164),(x,v1+.091),.394,z1+.719,z1+1.146,.771,.508)
  facepanel(b,(x1,v0-.128),(x1,v1+.171),.389,z1+.723,z1+.784,.684,.461)
  b.block(x1,v0+.291,.116,.428,1.192,1.421,stone)
  b.block(x1,v0+.003,.061,.479,.441,1.628,stone)
  b.block(x1,v0+.003,1.672,.537,.473,.102,'麻面银白')
 ob=send(b,'第 7 至 16 级 · 两道翼墙','沿中段砌筑十级踏步，给侧墙放样斜压顶和外折转角',g,poolpic)
 ob['第二段级数']=10;ob['中间平台标高']=z2
def upperdeck():
 b=Mesh();r=Random(167112)
 # Structural stair waist between two cross-beams, not infilled earth.
 sweep(b,0,Polygon([(v3-.093,z2-.472),(v4+.047,upper-.462),(v4+.047,upper-.061),(v3-.093,z2-.058)]),2*width,'concrete')
 for j in range(16,32):
  y,dep,z=riser_data[j]
  b.block(.0,y+dep*.5+.013,z-dz-.138,2*width,dep-.017,dz+.119,'花岗石勾缝')
  nose(b,(-width,y),(width,y),z,dep,j,r)
 b.block(.0,(v4+4.979)*.5,upper-.457,12.954,4.979-v4+.034,.414,'concrete')
 pave_rect(b,0,(v4+4.97)*.5,upper,12.911,4.97-v4,'grainlight',(.97,.596),2,grout=slate,seed=927)
 b.block(0.,v4+.284,upper-.753,12.891,.471,.411,stone)
 b.block(.0,v3-.035,.081,8.084,.48,z2-.117,stone)
 for d in [-1,1]:
  for y in [4.691,1.801]:
   x=(6.297 if y>4. else 5.857)*d
   if y<=4.:
    b.block(x,y,.071,.541,.633,upper-.501,stone)
    b.block(x,y,.064,.654,.735,.487,slate)
    b.block(x,y,.518,.697,.789,.103,'阶石3')
   b.block(x,y,upper-.807,.817,.839,.436,stone)
  b.block(d*6.16,3.118,upper-.712,.562,3.71,.401,stone)
  x=d*(width+.189)
  facepanel(b,(x,v3-.047),(x,v4+.031),.388,z2+1.152,upper+1.163,1.159,.49)
  # Outer buttress follows the stair slope while the platform remains open below.
  x2=d*6.293
  facepanel(b,(x-d*.042,v4+.126),(x2,v4+.126),.297,upper+1.163,upper+1.163,1.163,.552)
  facepanel(b,(x2,v4-.046),(x2,4.672),.337,upper+1.163,upper+1.163,1.163,.572)
  for y in [2.377,3.748]:
   for ix in range(3):
    xx=d*(1.132+ix*1.787);b.cyl(xx,y,upper-.482,.094,.055,extr,12)
    b.cyl(xx,y,upper-.486,.082,.022,whitebulb,12)
  light(d*3.264,3.143,upper-.562,4.516,1.816,198.,(1.,.724,.472),n='下穿门廊 · 顶灯',grp=g)
 # Entrance to the ground floor, do not raise a step higher than the threshold.
 rise=(first-soil0)/4;run=.335
 for j in range(4):
  z=soil0+(j+1)*rise;y=4.482-(4-j)*run
  b.block(0.,y+run*.5,.023,4.718,run+.003,z-.042,stone)
  nose(b,(-2.369,y),(2.369,y),z,run,j,r,rise)
 ob=send(b,'第 17 至 32 级 · 门前悬挑','用倾斜的混凝土底板托住上段，在门前平台下面留出一层通道',g,flowers)
 ob['第三段级数']=16;ob['二层完成面 m']=upper;ob['下穿入口级数']=4;ob['外台阶石块']=count['bo_stepstone']
 rec.take('从东侧检查上、下两处分开的通道和两道斜栏板',6,True,True)

def globes(b,x,y,z,h=3.173,heads=2,boost=1.,yaw=0.,bracket=1.):
 i=len(b.v)
 b.cyl(0,0,0,.163,.062,darkcap,23)
 b.cyl(0,0,.049,.14,.188,post,24,.079)
 for a in [0,pi*.5,pi,pi*1.5]:
  b.cyl(cos(a)*.134,sin(a)*.134,.054,.014,.037,wash,6)
 b.cyl(0,0,.21,.073,h-.211,post,24,.047)
 for v in [.249,h-.314,h-.15,h-.071]:
  b.cyl(0,0,v,.078 if v<.36 else .061,.044,wash,17)
 twigs=[]
 for d in [-1,1]:
  pts=[(0.,0.,h-.363),(.014*d,0.,h-.177),(.046*d,0.,h-.089),(.119*d,0.,h-.035),(.216*d,0.,h-.019),(.612*d*bracket,0.,h-.019)]
  strand(b,pts,[.034,.031,.028,.028,.024,.022],post,10)
  twigs.append((pts[-1][0],0.,h-.019))
 if heads>2:
  b.cyl(0.,0.,h-.081,.033,.43,post,14)
  twigs.append((0.,0.,h+.324))
 for xx,yy,zz in twigs:
  radius=.213 if heads>2 and not xx else .197
  b.cyl(xx,yy,zz-.038,.061,.112,post,12,.078)
  b.cyl(xx,yy,zz-.011,.097,.074,post,12,.144)
  b.cyl(xx,yy,zz+.038,.146,.024,wash,16)
  b.sphere(xx,yy,zz+.164,radius,radius,radius*.949,whitebulb,26,14)
  b.cyl(xx,yy,zz+.141,radius+.017,.026,post,26)
  b.cyl(xx,yy,zz+.137,radius+.006,.035,wash,26)
  b.cyl(xx,yy,zz+.331,.057,.021,post,12)
  b.sphere(xx,yy,zz+.367,.021,.023,.036,wash,10,7)
  count['bo_globes']+=1
 b.cyl(0,0,h-.053,.054,.134,post,15,.04)
 place(b,i,x,y,z,yaw)
 ob=light(x,y,z+h-.168,1.359,.29,88.4*boost,(1.,.789,.541),offset=(0.,-.36,-2.41),n='广场 · 双臂地灯',grp=g)
 ob['罩数']=heads
def sidebed(d):
 # The northern edge stops just short of the facade.
 pts=[(10.883,-4.617),(17.343,-4.617),(18.023,-4.019),(18.023,-.619),(17.591,-.383),(11.797,-.383),(10.923,-1.131)]
 return Polygon([(d*x,y)for x,y in pts])
def porches():
 b=Mesh()
 for d in [-1,1]:
  x=6.513*d
  y=v3+.079
  # Small lamps are set on the short flat parapets. Poles do not extend
  # below the slab into the service passage.
  globes(b,x,y,z2+1.145,1.301,2,.687,0.,.923)
  pc=sidebed(d)
  bed(b,pc,.374,'midsoil',stone,.446,.146,1)
  lxstairs.binpair(b,d*13.857,-5.143,soil0,0.)
  for p in [0.,1.]:
   hedgerow.run(Q,G+'/'+g+'/修剪绿篱',d*(14.271+.206*p),-3.836+1.132*p,.326,5.849,p*.221+1.052,1.19+p*.137,'金边'if p==0. else '常青',1,0,24181+d*53+int(p))
  for k in range(5):
   hedgeball.shrub(G+'/'+g+'/修剪绿篱',Q.xyz(d*(12.243+k*1.154),-1.394,.326),(1.209,1.273,1.314+k*.068),'青',k%3,0,.351*d+k)
 send(b,'两盏壁顶灯与南侧花槽','把双球灯落实到短墙压顶，按照片在灰色石槽里修剪金边绿篱',g,flowers)
 b=Mesh()
 # Downlights concealed inside the headwall and the door recess.
 for j in range(-4,5):
  x=j*2.759
  b.cyl(x,2.934,8.618,.089,.237,iron,14)
  b.cyl(x,2.934,8.615,.081,.059,whitebulb,18)
 for d in [-1,1]:
  for x in (8.61,11.073):
   light(d*x,3.184,8.524,1.931,1.329,44.3,(1.,.735,.514),offset=(0.,-.863,-3.47),n='门廊 · 洗柱',grp=g)
  light(d*27.694,a2-.695,3.602,1.272,.331,37.5,(1.,.72,.503),n='侧门 · 顶灯',grp=g)
 # Low-intensity grazers reveal the five fixed metal signs.
 for i in range(5):
  x=(i-2)*2.802
  b.block(x,-.651,21.314,.627,.093,.127,iron)
  b.block(x,-.339,21.308,.061,.699,.049,iron)
  b.block(x,-.664,21.426,.532,.087,.021,'伯川灯1')
  light(x,-.726,21.471,.624,.051,2.774,(1.,.845,.574),offset=(0.,.665,.787),n='门楣 · 泛光',grp=g)
 send(b,'檐下小灯','把灯具藏进横框下方的凹槽，复核夜景馆名可读性',g,flowers)
 rec.take('正面核对九个方窗、三组台阶与首层门廊',7,True,True)
def bcstairs():
 finishes()
 rec.chapter('伯川 · 三十二级台阶','SOUTH STAIRS',Q.xyz(0.,-4.332,2.284),32.27,15,-56,-51,7,.181)
 lower();upperdeck();porches()

