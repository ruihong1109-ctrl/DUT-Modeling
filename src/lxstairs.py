"""The two stair groups and the sign at the Lingxi Library.
The public photographs show the sizes of the landings, staggered joints, raised
flower beds and globe lights. Dimensions of the treads are inferred in metres.
"""
from font_paths import font_path
from lingxi import *
from paving import tessellate,splitstones
from shapely.affinity import translate
import hedgerow,hedgeball
pict='https://chemeng.dlut.edu.cn/info/1007/27294.htm'
late='https://www.dlut.edu.cn/ggfw.htm'
g='广场/台阶与标志'
groundZ=.071;dz=.158
foot=-90.413;midfield=-81.359;topstart=F-.717-7.579;porch=F-.717
Z=groundZ+14*dz
assert abs(Z+17*dz-L)<.0001
def coating():
 if '阶石0'in mats:return
 for j,c in enumerate('bdbbb8 c4c1be bcb7b3 c1bfbd c8c7c2 b9b6b7 c4c3c1 c7c4c2'.split()):
  material('阶石'+str(j),c,.616,.011,.0,.337,29.16,.00173)
 for nm,c,r,m in [('阶石条纹','878784',.691,.022),('芝麻灰','999aa1',.676,.053),('麻面银白','c9c9ce',.521,.032),('麻面米黄','d3cbbd',.584,.032),('花岗石勾缝','747576',.617,.011),('标牌 · 底漆','cac6bf',.418,.226),('翼灯底','636763',.33,.379)]:
  material(nm,c,r,m,0.,.27,25.347,.00182)
 material('标牌 · 白色烤漆','f4f3e9',.332,.396,.233,.028,9.18,.00023)
 material('标牌 · 珐琅蓝','103d83',.207,.388,.198)
 material('令希 · 乳白灯罩','ffecd5',.314,.174,1.393)
def tread(b,y,z,x0,x1,dd,row,rr):
 # Concrete support, independent riser and nosing stones. Row index shifts the joints.
 w=x1-x0;mm=round(w/1.178);dx=w/mm;shift=(row%2)*.5
 b.block(.5*(x0+x1),y+dd*.5+.015,-.151,w,dd-.026,z+.138,'花岗石勾缝')
 for r in range(-1 if shift else 0,mm):
  u=max(x0,x0+(r+shift)*dx);v=min(x1,x0+(r+1+shift)*dx)
  xx=(u+v)/2;ww=v-u
  b.block(xx,y+.031,z-dz-.007,ww-.006,.056,dz-.044,'阶石'+str(rr.randrange(8)))
  # In the reference, each nosing shows a narrow shadow below the daylight edge.
  paver(b,xx,y+dd*.5-.008,z,ww,dd+.02,'阶石'+str(rr.randrange(8)),.005,.004,.062,2)
  for v in [.04,.072]:
   b.block(xx,y+v,z-.005,ww-.037,.011,.006,'阶石条纹')
  count['lx_nosing']+=1
def flights(b,y,z,spans,levels,run,landing):
 rr=Random(8472+int(z*36));num=0
 for k,steps in enumerate(levels):
  for j in range(steps):
   z+=dz
   for x0,x1 in spans:tread(b,y,z,x0,x1,run,num,rr)
   y+=run;num+=1
  if k+1<len(levels):
   for x0,x1 in spans:
    w=x1-x0;x=(x0+x1)/2
    b.block(x,y+landing*.5,-.131,w,landing,z+.004,'concrete')
    pave_rect(b,x,y+landing*.5,z,w,landing,'grainlight',(1.178,.49),2,stagger=0,grout='lxJoint',seed=4404)
   y+=landing
 return y,z
def upwall(b,x,ymin,ymax,w,zmin,zmax,direction=1,seed=793):
 # Rising front edge of a stone stair parapet.
 rise=(zmax-zmin)/(ymax-ymin);x0=x-w/2;x1=x+w/2
 pg=Polygon([(ymin,-.18),(ymax,-.18),(ymax,zmax-.083),(ymin,zmin-.083)])
 j=len(b.v)
 solid_xz(b,pg,-x1,w,'lxTrim');place(b,j,0,0,0,pi/2)
 n=round((ymax-ymin)/1.214);rr=Random(seed)
 def top(y):return zmin+(y-ymin)*rise
 for i in range(n):
  a=ymin+(ymax-ymin)*i/n+.004;u=ymin+(ymax-ymin)*(i+1)/n-.004
  b.beam((x,a,top(a)-.055),(x,u,top(u)-.055),w+.073,'阶石'+str(rr.randrange(8)),.113)
  for d in [-1,1]:
   xg=x+d*(.5*w+.013)
   b.beam((xg,a,top(a)-.279),(xg,u,top(u)-.279),.052,'麻面银白',.362)
   b.beam((xg,a,top(a)-.657),(xg,u,top(u)-.657),.052,'阶石'+str(rr.randrange(8)),.362)
def bankbed(b,x,y0,y1,w,z0,z1,edge):
 for d in [-1,1]:upwall(b,x+d*(w-edge)*.5,y0,y1,edge,z0,z1)
 def zz(y):return z0-.105+(z1-z0)*(y-y0)/(y1-y0)
 tilepier(b,x,y0+.103,.01,w-.148,.217,z0-.103,.339,.814,tile='grainlight')
 tilepier(b,x,y1-.114,.001,w-.164,.201,z1-.083,.421,.793,tile='grainlight')
 a=y0+.224;u=y1-.206
 pg=Polygon([(a,-.073),(u,-.073),(u,zz(u)),(a,zz(a))])
 i=len(b.v);solid_xz(b,pg,-x-(w-2*edge)*.5,w-2*edge,'midsoil')
 place(b,i,0,0,0,pi/2)
def lamp(b,x,y,z,h=3.65,heads=5):
 # Upright stainless column, two collars, four curved arms and a crown lamp.
 i=len(b.v)
 b.cyl(0,0,0,.268,.119,'翼灯底',24)
 b.cyl(0,0,.087,.226,.149,'lxSilver',20,.143)
 b.cyl(0,0,.201,.141,.472,'lxSilver',14,.117)
 b.cyl(0,0,.664,.092,h-.674,'lxSilver',18,.058)
 for ht,r in [(.617,.138),(.701,.122),(h-.444,.136),(h-.292,.123)]:b.cyl(0,0,ht,r,.092,'翼灯底',16)
 for j in range(heads):
  tx,ty=0.,0.;z1=h
  if j<heads-1:
   a=tau*j/(heads-1)+.077
   pts=[]
   for k in range(11):
    u=k*.1;r=.093+.536*sin(u*pi*.5)
    pts.append((cos(a)*r,sin(a)*r,h-.386+.258*u**3))
   b.rail(pts,.031,'lxSilver',9)
   tx,ty,z1=pts[-1]
  else:
   b.cyl(0,0,h-.082,.041,.307,'lxSilver',10);z1+=.212
  radius=.187 if j<heads-1 else .212
  b.cyl(tx,ty,z1-.021,.067,.089,'lxGrip',12,.087)
  b.cyl(tx,ty,z1+.064,.102,.027,'lxSilver',12)
  b.sphere(tx,ty,z1+.054+radius,radius,radius,radius,'令希 · 乳白灯罩',16,10)
  count['lx_globes']+=1
 place(b,i,x,y,z)
def binpair(b,x,y,z,ang=0):
 st=len(b.v)
 for i in [-1,1]:
  a=i*.19
  b.block(a,0,.036,.368,.463,.739,'lxGrip')
  b.block(a,-.014,.033,.318,.454,.564,'lxSilver')
  b.block(a,.003,.647,.349,.449,.177,'lxDark')
  b.block(a,.074,.67,.346,.316,.171,'lxSilver')
  b.block(a,-.007,.831,.372,.472,.043,'lxSilver')
  b.block(a,-.249,.463,.088,.023,.061,'lxCobalt' if i==1 else'lxWarm')
 for i in [-1,0,1]:b.block(i*.383,0,-.02,.047,.491,.928,'lxGrip')
 b.block(0,0,.902,.883,.542,.066,'lxSilver')
 b.block(0,0,0,.83,.527,.061,'lxJoint')
 place(b,st,x,y,z,ang)
def stone():
 coating()
 rec.chapter('两段馆前台阶','GRANITE STEPS',Q.xyz(0,-61.172,1.929),85,28,-112,42,8,.218)
 b=Mesh();n0=count['paver']
 spans=[(-27.318,-14.786),(-11.942,11.942),(14.786,27.318)]
 y0,z=flights(b,foot,groundZ,spans,[5,5,4],.37,1.937)
 assert abs(y0-midfield)<1.e-4 and abs(z-Z)<1.e-4,(y0,z)
 ob=send(b,'一级平台前的分段石阶','在前广场分三段砌阶，踏面压住立板，并在边口开两道防滑槽',g,pict)
 ob['高差 m']=round(Z-groundZ,3);ob['踏步级数']=14;ob['单级高 m']=dz
 b=Mesh()
 deck=box(-27.318,midfield,27.318,porch)
 # Side beds use the same cap as the two smaller beds near the top step.
 cut=box(-14.86,topstart,14.86,porch+.01)
 lowbed=unary_union([box(-25.138,-33.545,-16.464,porch+.068),box(16.464,-33.545,25.138,porch+.068)])
 deck=deck-cut-lowbed
 b.extrude(deck,-.149,Z-.084,'lxTrim')
 def band(i,j,x,y):
  if abs(j)%31 in (0,30) or abs(abs(x)-11.351)<.32:return 'grainlight'
  if abs(abs(x)-11.351)<1.416:return 'graindark'
  if 9.37<abs(x)<10.71 or abs(x)>24.193 or j%31 in [1,29]:return 'graincream'
  return 'grainlight'if abs(j)%31<29 else 'grainwarm'
 tessellate(b,deck,Z,.781,.483,band,(0.,midfield),0.,2,0.,'花岗石勾缝',.0081,74251)
 send(b,'二段之间的石坪','把两段楼梯之间的浅色石坪分格，用深色板带收边',g,aerial)
 b=Mesh()
 y1,z=flights(b,topstart,Z,[(-10.164,10.164)],[8,9],.346,1.697)
 assert abs(y1-porch)<1.e-4 and abs(z-L)<1.e-4,(y1,z)
 ob=send(b,'门厅前两跑台阶','按门廊中心留出等宽踏步，校对两端的收口高度',g,pict)
 ob['单级高 m']=dz;ob['踏步级数']=17;ob['门厅标高 m']=Q.z+L
 b=Mesh()
 for d in [-1,1]:
  bankbed(b,13.364*d,foot+.003,midfield-.003,2.844,.977,Z+.367,.358)
  bankbed(b,12.512*d,topstart+.007,porch-.003,4.696,Z+.283,L+.263,.388)
  # The return beside the entrance is stone-faced and has no free-standing tread.
  tilepier(b,19.953*d,porch+.321,.035,10.273,.636,Z+.131,.493,.944,tile='grainlight')
  tilepier(b,20.801*d,-32.117,.044,8.432,2.654,Z+.968,.507,.953,tile='grainlight')
  b.block(d*20.801,-32.087,Z+.988,8.154,2.473,.124,'midsoil')
  # Wing walls and curbs at the lower level.
  tilepier(b,29.876*d,(foot+midfield)*.5,.022,5.019,midfield-foot-.077,Z+1.201,.693,.784,tile='grainlight')
  upwall(b,27.436*d,foot,midfield,.306,.273,Z+.139)
  tilepier(b,d*27.491,(midfield+porch)/2,.021,.347,porch-midfield-.098,Z+.091,.588,.886,tile='grainlight')
  tilepier(b,d*26.217,porch+.275,.008,2.147,.519,Z+.136,.595,.993,tile='grainlight')
  binpair(b,d*13.364,foot-.472,groundZ)
 send(b,'花台、石栏板和两端挡墙','顺着台阶做连续斜压顶，拼接挡墙的花岗石板',g,late)
 b=Mesh()
 for d in [-1,1]:
  lamp(b,d*12.512,topstart+.581,Z+.359,3.54)
  lamp(b,d*24.316,-33.264,Z+1.09,3.265)
  lamp(b,d*25.741,-68.517,Z,3.596)
 send(b,'白球庭灯','根据合影和校景照片搭建前后景的球形路灯',g,late)
 print('LINGXI_STEPS',round((Z-groundZ)/dz),round((L-Z)/dz),count['lx_nosing'],'PAVERS',count['paver']-n0,flush=True)
def hedgework():
 coating()
 rec.chapter('广场绿篱','TERRACED BEDS',Q.xyz(13.462,-81.338,2.918),29.343,23,-54,44,5,.237)
 g1=G+'/广场/叶篱'
 for d in [-1,1]:
  for bx,a,t,w,p,q,color,depth in [(13.364,foot,midfield,2.095,.977,Z+.367,'金边',4),(12.512,topstart,porch,3.809,Z+.283,L+.263,'常青',6)]:
   def grade(x,y):return p-.106+(q-p)*(y-a)/(t-a)
   for j in range(depth):
    x=d*bx+(j-(depth-1)*.5)*w/depth
    hedgerow.run(Q,g1,x,(a+t)*.5,grade,t-a-.611,w/depth*1.059,.561 if depth==4 else .66,color,1 if depth==4 and j in(0,3)else 0,pi*.5,j+31*d)
   rec.take('把金叶篱的根部按坡度埋入下层花台' if depth==4 else '调整门前常绿篱两端的标高与修剪高度',5)
  hedgerow.run(Q,g1,d*20.841,-33.008,Z+1.112,8.021,.568,.361,'嫩绿',0,0,int(553+d))
  for i in range(4):
   x=(17.94+i*1.921)*d
   hedgeball.shrub(g1,Q.xyz(x,-31.856,Z+1.112),(1.8,1.515,[.917,1.26,1.143,.93][i]),'青',i%3,0,i*.958+Q.a)
 rec.take('按照片核对门侧的四丛球柏与绿篱',7,True,True)


def badge():
 coating()
 rec.chapter('广场上的一册书','LIBRARY SIGN',Q.xyz(-.017,midfield+1.277,Z+.812),14.382,8,-118,37,5,.154)
 y=midfield+.982;white='标牌 · 白色烤漆';blue='标牌 · 珐琅蓝'
 b=Mesh()
 def fix(b):
  place(b,0,-.0,-y,-Z)
  place(b,0,0,y,Z,0,.8211)
 # Independent anchor frames below the two halves. Upper and lower page edges
 # are slightly different curves and cantilever from a short central spine.
 for d in [-1,1]:
  for x in [1.274,2.85,4.044]:
   b.block(x*d,y+.215,Z-.022,.221,.42,.057,'lxGrip')
   b.block(x*d,y+.208,Z,.101,.092,.434,'lxSilver')
   b.beam((d*x,y+.371,Z+.016),(d*x,y+.176,Z+.382),.034,'lxSilver',.027)
   for u in [-1,1]:b.cyl(d*x+.049*u,y+.344,Z+.024,.014,.032,'lxSilver',6)
  def zplane(x):return Z+.139+.194*sin(pi*x/4.737)+.018*x-.0038*x*x
  edge=[(d*x,zplane(x))for x in np.linspace(0,4.827,48)]
  tip=[(d*x,zplane(x)+.131*(1.-x/5.089)+.033)for x in np.linspace(0,4.827,48)]
  profile=Polygon([*edge,*tip[::-1]])
  solid_xz(b,profile,y-.118,.543,white)
  for q0 in [.042,.078]:
   b.rail([(xx,y-.126,zz+q0)for xx,zz in edge[:38]],.007,'标牌 · 底漆',6)
  b.block(d*2.349,y+.116,Z+.361,3.946,.305,.134,white)
  for xx in [1.299,2.335,3.564]:b.block(d*xx,y+.081,Z+.438,.057,.109,.109,white)
 b.block(0,y+.226,Z,.408,.389,.577,'标牌 · 底漆')
 fix(b)
 send(b,'书页底托和埋件','以书脊为中心沿两条弧线做翻开的书页',g,late)
 b=Mesh();rr=.896;c=Z+1.074
 b.tube((0,y+.385,c),(0,y-.097,c),rr+.039,white,108)
 b.tube((0,y-.098,c),(0,y-.116,c),rr+.001,blue,108)
 b.rail([(x,y-.137,z)for x,z in circle(0,c,rr+.015,128)],.021,white,9,True)
 seal(b,0,y-.149,c,rr-.011,0,white,blue,.067)
 fix(b)
 send(b,'圆形校徽浮雕','将学校公开标识的矢量路径转为蓝白浮雕',g,late)
 b=Mesh()
 for j,letter in enumerate('DUT'):
  w=[1.012,.973,1.01][j]
  shape=glyph(letter,font_path('Supplemental/Arial Black.ttf'))
  lettermesh(b,shape,-3.782+1.107*j,y+.155,Z+1.076,w,1.121,white,.226)
 for j,letter in enumerate('图书馆'):
  a=glyph(letter).buffer(.018,quad_segs=3)
  lettermesh(b,a,1.612+1.107*j,y+.152,Z+1.058,1.065,1.124,white,.239)
 # Two slim concealed clips per character attach the lower stroke to the rail.
 for d in [-1,1]:
  for j in range(3):
   for dx in [-.113,.113]:
    xx=d*(1.592+1.106*j)+dx
    b.block(xx,y+.099,Z+.405,.032,.073,.33,white)
 fix(b)
 send(b,'DUT 图书馆','对齐校徽两侧的三枚拉丁字母与图书馆立体字',g,late)
 rec.take('复核灯柱与标识的相对高度',8,True,True)
def lxstairs():
 stone();hedgework();badge()

