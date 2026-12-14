"""Lingxi Library in the west academic quarter.
Measurements reconstructed from the building register, frontal photographs,
aerial views and the library's six published floor diagrams. Local -Y faces
the east forecourt; X points to the north wing.
"""
from masonry import *
from shapely.affinity import rotate
from math import pi
import urban
Q=Frame(-690.7,243.5,27.4,radians(77.1))
G=WEST+'/令希图书馆 · 2010'
src='https://lib.dlut.edu.cn/gqgk/gsbj1/lxtsggsbj.htm'
front='https://lib.dlut.edu.cn/en/About_the_library/Library_Introduction.htm'
F=-30.04;A=33.61;hole=17.468
L=4.969;D=4.241;TOP=28.32;S=F+9.557
dark='lxB'
def lgm():
 if 'lxDark'in mats:return
 urban.walls()
 brickkit('lxB','8f362a 893027 963b2d 8b3029 90342c 923932 8f352c 83342a 943831 913329'.split(),'ac7663',.2395,.0711,.0068)
 for k,c,r,m in [('lxDark','19242d',.386,.427),('lxGrip','343c42',.313,.324),('lxStone','d8d5ce',.641,.029),('lxShade','25333e',.286,.619),('lxTread','bcb8b1',.54,.063),('lxTrim','989189',.561,.172),('lxBand','363942',.281,.411),('lxJoint','61656a',.541,.089),('lxCopper','954734',.411,.297),('lxWall','996255',.689,.119),('lxCeiling','a5b0ba',.389,.217),('lxSilver','9aa4aa',.28,.695),('lxEntry','dfdcd5',.443,.189),('lxPillar','7c3027',.577,.082),('lxBack','3d4247',.534,.179)]:
  material(k,c,r,m,0,.149,5.73,.0023)
 for j,c in enumerate(['254358','395664','496375','4e7185','5d8091','375465','4c6774','467193','446577','687f8d','869ba9','213c50']):
  material('lxReflection'+str(j),c,.146,.467,0,.039,1.617,.00039,True)
 material('lxRing','ecf4f6',.436,.177,.19)
 material('lxCobalt','174882',.327,.471)
 material('lxWarm','f5cf8c',.42,.081,1.487)
 # Tinted thin sheet with the head of a shelf, true floor slab or light fitting behind it.
 for k,tint,f in [('lxLobby','9dbbd1',.329),('lxUltra','83a3be',.567),('lxBlue','749dbd',.703)]:
  m=material(k,tint,.087,.762,.0,0,1,.0,True)
  nt=m.node_tree;nn=nt.nodes;wire=nt.links.new
  pr=nn.get('Principled BSDF');out=nn.get('Material Output');out.location=(666,101)
  tr=nn.new('ShaderNodeBsdfTransparent');tr.location=(-89,398)
  tr.inputs[0].default_value=(.841,.926,.969,1)
  mx=nn.new('ShaderNodeMixShader');mx.location=(286,122)
  fres=nn.new('ShaderNodeLayerWeight');fres.location=(-701,581);fres.inputs['Blend'].default_value=.361
  amp=nn.new('ShaderNodeMath');amp.operation='MULTIPLY_ADD';amp.location=(-447,613)
  amp.inputs[1].default_value=.531 if f<.5 else .281;amp.inputs[2].default_value=f
  wire(fres.outputs['Fresnel'],amp.inputs[0]);wire(amp.outputs[0],mx.inputs[0])
  wire(tr.outputs[0],mx.inputs[1]);wire(pr.outputs[0],mx.inputs[2]);wire(mx.outputs[0],out.inputs['Surface'])
def send(b,n,txt,g='建筑',pic=front,t=7):
 ob=Q.put(b,'令希 · '+n,G+'/'+g,info=info('544330661'))
 if ob:
  metres(ob);ob['照片及图纸']=pic
 rec.take(txt,t)
 return ob
def baseplan(level):
 # The stepbacks of levels 2–5 are read on the library plan, with north on the left of the sheet.
 if level==1:
  body=unary_union([box(-63.74,-24.51,63.74,5.842),box(-33.61,-30.04,33.61,6.11),box(-11.28,5.338,11.28,17.716)])
 else:
  body=unary_union([box(-A,S,A,14.878),box(-A,-30.04,-hole,-20.13),box(hole,-30.04,A,-20.13),box(-A,14.615,-14.888,35.661),box(14.888,14.615,A,35.661),
   box(-19.178,14.751,19.178,24.036)])
  if level==6:body=body-box(-10.71,F,10.71,-14.072)
 for d in [-1,1]:
  def mirror(p):return scale(p,d,1,origin=(0,0))
  if level<6:body=unary_union([body,mirror(box(48.072,-27.526,63.74,14.846)),mirror(box(33.3,-24.498,48.282,5.842))])
  if level>1:
   body=body.union(mirror(box(10.318,14.612,18.89,33.184)))
   body=body.union(mirror(box(16.504,-28.875,18.14,-20.194)))
   if level in [3,4]:
    body=body-mirror(Polygon([(33.016,-10.442),(48.132,-10.442),(48.089,-.229),(33.016,5.793)]))
   if level>2:
    body=body-mirror(Polygon([(3.05,-9.063),(3.05,9.797),(15.663,6.696),(17.541,-9.063)]))
    # Extend a landing from the central crossing to both lift doors. Follow
    # the side of the core with a small return, clear of the light well.
    body=body.union(mirror(box(2.913,-7.571,9.562,-5.019)))
    body=body.union(mirror(box(2.972,-5.296,4.41,6.629)))
 if level==1:body=body-box(-20.,F-.01,20.,-20.63)
 return body.buffer(0).simplify(.009)
def zlv(n):return .337 if n==1 else L+(n-2)*D
def core():
 lgm();urban.loaded.add('544330661')
 rec.chapter('令希图书馆的层次','LINGXI  /  FLOOR PLANS',Q.xyz(0,1,10),165,49,-110,49,9,.26)
 b=Mesh()
 for d in [-1,1]:
  x=d*54.8
  b.block(x,-4.21,-.961,17.99,43.818,1.225,'lxTrim')
  b.block(d*12.379,-25.131,-1.474,5.969,10.151,1.551,'grey')
 p=baseplan(1)
 b.extrude(p.buffer(.217,join_style=2),-1.542,1.648,'concrete','lxTrim')
 for d in [-1,1]:b.block(d*24.94,20.215,-1.15,19.115,31.396,1.341,'concrete')
 send(b,'密集书库基础','依据一层馆藏布局划出基础和书库轮廓','楼层与采光井',src)
 levels=[]
 for n in range(1,7):
  b=Mesh();plan=baseplan(n);z=zlv(n)
  levels.append(plan.area)
  b.extrude(plan,z-.311,.311,'concrete','lxStone')
  for d in [-1,1]:
   if n>1:
    b.block(d*6.32,.681,z-.072,5.977,11.616,D+.065,'lxWall',top='lxTrim')
    for i in range(2):
     x=d*(5.331+2.758*i)
     b.block(x,-5.223,z,1.53,.18,2.313,'lxGrip')
     b.block(x,-5.338,z+.023,1.361,.076,2.207,'pewter')
     b.block(x,-5.381,z,.017,.05,2.21,'lxJoint')
   if n<6:
    for x in [21.151,30.811,43.828,58.651]:
     for y in [-18.543,-11.418,4.775]:
      if not plan.contains(Point(d*x,y))or not baseplan(n+1).contains(Point(d*x,y)):continue
      b.block(x*d,y,z,.616,.632,zlv(n+1)-z-.239,'lxStone')
   if n<=5:
    x=d*52.231
    b.block(x,9.514,z,7.737,9.417,(zlv(n+1)-z)-.12,'lxWall')
   if n>2:
    perimeter=[(4.351,6.524),(3.01,6.524),(3.01,9.839),(15.716,6.748),(17.601,-9.111),(3.013,-9.111),(3.013,-7.516),(9.501,-7.516),(9.501,-5.062),(9.139,-5.062)]
    for u,v in zip(perimeter,perimeter[1:]):
     u=(u[0]*d,u[1]);v=(v[0]*d,v[1])
     railing(b,(*u,z),(*v,z),1.172,'lxSilver',1.117,.428)
     b.beam((*u,z+.054),(*v,z+.054),.086,'lxGrip',.121)
     b.poly([(*u,z+.105),(*v,z+.105),(*v,z+1.132),(*u,z+1.132)],'lxLobby')
    for u,v in [((3.08,-5.054),(3.08,6.542)),((3.29,-7.28),(9.365,-7.28)),((3.29,-5.28),(9.365,-5.28))]:
     b.beam((d*u[0],u[1],z-.378),(d*v[0],v[1],z-.378),.211,'lxCeiling',.259)
    for i in range(2):
     x=d*(5.331+2.758*i)
     b.block(x,-5.168,z+2.373,.547,.132,.186,'lxDark')
     b.block(x,-5.239,z+2.431,.103,.022,.051,'lxWarm')
     b.block(x-.897*d,-5.162,z+.907,.114,.132,.368,'lxSilver')
  ob=send(b,'楼板与核心筒 · %dF'%n,['细化一层外文和中文密集书库的楼板','让二层大厅贯通两侧阅览空间','从三层起退让挑空的采光井','延续四层回廊及休息区','封合侧厅，保留中部通高采光井','六层收进主楼，空出两翼屋顶'][n-1],'楼层与采光井',src)
  ob['楼层']=n;ob['模型平面面积 m²']=round(plan.area,2)
 print('LINGXI_FLOORS',np.round(levels,2),round(sum(levels),3),flush=True)
 # The recessed western volume rises from the ground without a floating front.
 b=Mesh()
 b.block(0,19.09,-.393,21.917,10.538,L+.331,'lxB')
 for d in [-1,1]:
  b.block(d*23.818,20.327,-.547,19.107,30.446,L+.313,'lxB')
  b.block(d*12.622,27.242,-.631,4.456,11.106,L+.312,'lxB')
  b.block(d*24.,-9.376,-.016,18.782,40.471,L-.071,'lxB')
  b.block(d*40.855,-9.326,-.021,15.757,27.819,L-.028,'lxShade')
  b.block(d*55.901,-6.492,-.095,14.424,40.714,L-.015,'lxB')
 b.block(0,-12.381,.078,32.7,15.941,L-.145,'lxJoint')
 send(b,'架空层和基座','围合低层书库，给上部两端的阅览室布置基座','楼层与采光井',src)
def opening():
 lgm()
 rec.chapter('红砖立面','RECESSED WINDOWS',Q.xyz(0,F+3,13.83),102,11,-114,38,8,.229)
 for d in [-1,1]:
  b=Mesh()
  title='北' if d>0 else'南'
  # Six slit windows, in three pairs, on each side. The piers continue to grade.
  holes=[];bays=[]
  for fi in range(5):
   for j in range(3):
    for k in (0,1):
     x=d*(22.91+3.669*j+1.531*k)
     z=L+fi*D+.276
     h=3.476 if fi<4 else 3.197
     holes.append(rectangle(x,z,.797,h));bays.append((x,z,.797,h))
  fg=box(min(d*A,d*hole),.118,max(d*A,d*hole),TOP)-unary_union(holes)
  solid_xz(b,fg,F,.658,dark)
  m0=count['clay_bricks']
  brickskin(b,fg,'lxB',2,F,1517+d)
  ob=send(b,title+'侧 · 三对竖窗实砌墙',title+'翼分五层切出三对窄窗，逐皮错缝裁切清水砖','东门立面')
  ob['饰面砖块数']=count['clay_bricks']-m0;ob['洞口数']=len(bays)
  b=Mesh();rr=Random(4353+d)
  for n,(x,z,w,h) in enumerate(bays):
   j=len(b.v)
   v=rr.choice((5,1,2,8,3))
   framed(b,x,z,w,h,['lxReflection'+str(r)for r in (rr.choice([11,0,2]),v,rr.choice((v,7)))],.287,'lxDark',1,(.249,.754),'lxCopper',rr.uniform(.331,1.617)if rr.random()<.425 else 0,False,False,.047)
   b.block(x,.151,z-.021,w+.077,.383,.039,'lxBand')
   b.block(x,-.052,z-.064,w+.034,.036,.076,'lxCopper')
   b.block(x,.059,z+h-.046,w,.146,.051,'lxJoint')
   place(b,j,0,F)
  # The sidewall return is exposed all the way to the atrium curtain wall.
  p0=L-.681
  b.block(d*(hole+.141),(.5*(S+F)),.021,.28,S-F,TOP-.025,'lxB')
  for y,y1 in [(F+.059,-24.427),(5.687,35.778)]:
   b.block(d*(A-.09),.5*(y+y1),-.082,.237,y1-y,TOP+.082,'lxB')
  b.block(d*(A-.069),-9.329,21.341,.232,30.358,TOP-21.341,'lxB')
  for i in range(6):
   b.block(d*(A-.19),-24.382+i*6.007,-.109,.488,.451,22.0,'lxB')
  for i in range(6):
   x=d*(hole+.485)
   b.block(x,S+1.711+i*8.73,.077,.776,.918,TOP-.171,'lxB')
  send(b,title+'侧 · 暗框与细窗台','逐窗安装深色竖框、开启扇横料与砖红滴水边','东门立面')
 b=Mesh()
 lintel=box(-hole,TOP-2.529,hole,TOP)
 solid_xz(b,lintel,F,.619,dark)
 brickskin(b,lintel,dark,2,F,88191)
 b.block(0,F+6.935,TOP-2.525,2*hole,13.048,2.512,'lxB',top='zinc')
 b.block(0,F-.022,TOP-.041,2*A+.082,.313,.143,'lxBand')
 for d in [-1,1]:
  b.block(d*12.379,F+3.411,L-.945,4.339,5.455,21.865,'lxB')
  face=box(d*12.379-2.171,L-.681,d*12.379+2.171,TOP-3.378)
  brickskin(b,face,dark,2,F+.684,5145+d)
  b.block(d*12.379,F+3.48,-.211,4.758,5.9,L+.311,'lxB')
 send(b,'门头横梁和双柱','把门廊双柱从外框后退半步，让缝隙透出玻璃幕墙','东门立面')
 b=Mesh()
 vtop=TOP-2.529
 b.block(0,F+3.952,vtop-.776,hole*2-.1,9.842,.82,'lxJoint',top='zinc')
 for i in range(17):
  x=(i-8)*34.833/17
  b.block(x,F-.982,vtop-.687,34.833/17-.013,.079,.624,'lxCeiling')
  for j in range(5):
   y=F-.003+j*1.944
   b.block(x,y,vtop-.804,34.823/17-.011,1.929,.059,'lxCeiling')
   if j in [1,3] and not i%2:
    b.cyl(x,y,vtop-.828,.143,.03,'lxGrip',16)
    b.cyl(x,y,vtop-.835,.107,.013,'lxRing',16)
 for d in [-1,1]:
  b.block(d*12.386,F+3.428,vtop-1.063,4.428,5.68,.32,'lxB')
  b.block(d*12.41,F+3.428,vtop-.837,4.72,5.86,.114,'lxTrim')
 send(b,'吊顶格板与嵌灯','按开间拆分檐下金属面板和两排嵌灯','东门立面')
 rec.take('复查各层窗台、柱脚与屋面横梁的位置',8,True,True)


def plane(b,x,y,z,w,h,cl):
 b.poly([(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h)],cl)
def curtain(b,x,y,z,w,n,level,profile='lxBlue',opens=(),omit=(),h=D,seed=31,night=False,three=True):
 """The continuous dark band conceals the end of the floor plate.
    Steel pressure plate, cap and rubber seal are separate from the thin glass.
    At an open sash there is no glass left in the plane of the facade."""
 rng=Random(seed+level*479);dx=w/n;high=z+h
 bottom=z+.052;top=high-(.883 if level>1 else .638)
 for i in range(n+1):
  u=x-w/2+i*dx
  if not (i in omit and i-1 in omit):
   b.block(u,y+.059,z,.077,.21,h,'lxDark')
   b.block(u,y-.048,bottom,.036,.039,top-bottom,'lxGrip')
  if i==n:continue
  a=u+dx/2
  if i not in omit:
   rows=[bottom,bottom+1.146,top-.933,top]if three and top-bottom>2.51 else[bottom,top]
   for k,(v,v1) in enumerate(zip(rows,rows[1:])):
    col=profile
    if profile=='lxBlue' and rng.random()<.098:col='lxUltra'
    b.block(a,y+.01,v-.021,dx-.028,.097,.044,'lxDark')
    if k==1 and i in opens:
     j=len(b.v)
     plane(b,a,y-.076,v+.022,dx-.068,v1-v-.047,'lxLobby')
     for p in [-1,1]:b.block(a+p*(dx-.101)/2,y-.076,v+.013,.047,.079,v1-v-.031,'lxDark')
     for f in [v+.016,v1-.079]:b.block(a,y-.076,f,dx-.064,.079,.055,'lxGrip')
     ang=rng.uniform(.142,.329)
     tilted(b,j,(a,y-.076,v1-.047),'X',-ang)
     for p in [-1,1]:
      xc=a+p*(dx*.5-.089)
      b.beam((xc,y+.024,v+.217),(xc,y-.076-(v1-v)*.571*sin(ang),v+.419),.021,'lxSilver',.017)
     count['lx_open']+=1
    else:plane(b,a,y,v+.005,dx-.029,v1-v-.01,col)
    count['panels']+=1
   b.block(a,y-.007,top-.029,dx-.029,.141,.047,'lxDark')
  if i in omit and level==2:continue
  b.block(a,y+.066,top,dx-.003,.218,high-top,'lxBand')
  b.block(a,y-.057,top+.014,dx-.02,.062,high-top-.021,'lxShade')
  for v in [z-.016,top-.017,high-.03]:b.block(a,y-.063,v,dx,.073,.042,'lxDark')
def handdoors(b,x,y,z,width,n,h=2.548,shields=True):
 dx=width/n
 b.block(x,y+.029,z-.007,width+.104,.457,.024,'lxSilver')
 for i in range(n):
  u=x-width/2+dx*i;xx=u+dx/2
  for d in [-1,1]:
   a=xx+d*(dx-.083)*.5
   b.block(a,y,z+.019,.062,.091,h-.02,'lxDark')
   b.block(a,y-.043,z+.056,.026,.027,h-.089,'lxGrip')
  plane(b,xx,y,z+.033,dx-.087,h-.071,'lxLobby')
  b.block(xx,y,z+h-.114,dx-.156,.123,.106,'lxGrip')
  b.block(xx,y,z+.023,dx-.11,.124,.141,'lxSilver')
  if shields:b.block(xx,y-.059,z+1.054,dx-.134,.019,.076,'lxCobalt')
  xx+=.326*dx*(-1 if i%2 else 1)
  for d in [-1,1]:
   b.cyl(xx,y+d*.159,z+.608,.021,1.143,'inox',12)
   for height in [.686,1.665]:b.tube((xx,y,z+height),(xx,y+d*.16,z+height),.018,'lxSilver',10)
 b.block(x,y,z+h,width+.111,.185,.133,'lxDark')
 for d in [-1,1]:b.block(x+d*width/2,y,z,.113,.193,h,'lxDark')
def threshold():
 lgm()
 rec.chapter('入口玻璃的分格','CURTAIN WALL',Q.xyz(0,S-2.,14),49,9,-109,37,12,.208)
 g='东门立面/玻璃幕墙'
 for fi in range(5):
  b=Mesh()
  z=zlv(fi+2);y=S-.143 if fi<4 else -14.229
  w=20.486
  if fi==4:
   b.block(0,S+2.465,z-.671,20.49,5.542,.696,'lxDark')
   b.block(0,S-.396,z-.821,20.512,.229,1.11,'lxShade')
   for j in range(14):b.block((j-6.5)*w/14,S-.525,z-.809,w/14-.009,.078,1.08,'lxBand')
   for i in range(12):
    b.block((i-5.5)*1.709,S+2.817,z-.706,1.699,5.936,.053,'lxBack')
   b.block(0,S+5.672,z-.709,20.486,2.116,.724,'lxBand')
  curtain(b,0,y,z,w,14,fi+2,'lxBlue' if fi<4 else'lxUltra',
          ({1,2,5,6,9,11,12}if fi==3 else {8}if fi==2 else set()),
          {4,5,6,7,8,9} if fi==0 else set(),
          D if fi<4 else 3.718,seed=408)
  for d in [-1,1]:
   # Return around the piers towards the two bays at the front.
   x0=14.5485
   curtain(b,d*(x0+hole)/2,F+1.057,z,hole-x0,2,fi+2,'lxBlue',seed=344+d,h=D if fi<4 else 3.647)
   j=len(b.v)
   a=F+6.052
   curtain(b,0,0,z,y-a,round((y-a)/1.54),fi+2,'lxUltra',seed=227+d,h=D if fi<4 else 3.614)
   place(b,j,d*10.282,(a+y)*.5,0,-d*pi/2)
   # Long return at the outer edge of each shaft, opposite the brick reveal.
   j=len(b.v)
   curtain(b,0,0,z,S-a,3,fi+2,'lxUltra',seed=242+d,h=D if fi<4 else 3.646)
   place(b,j,d*14.457,(a+S)*.5,0,d*pi/2)
   b.block(d*12.403,S+1.991,z-.22,4.303,4.642,D+.242,'lxWall')
   b.block(d*12.409,S-.052,z,4.343,.312,D,'lxJoint')
   if fi==4:
    b.block(d*10.476,(S-14.075)*.5,z,.593,-14.072-S,3.834,'lxGrip')
   if fi<4:b.block(d*15.117,F+5.919,z+D-.491,3.682,9.765,.474,'lxBack')
  ob=send(b,'入口幕墙 · %d层'%(fi+2),['在玻璃两侧留出门框和双柱的位置','将三层楼板藏在深灰横向压板后','安装细横料，在两排灯之间开启一扇窗','让五层的上悬窗向外旋转，补上两侧限位撑','最后一层向中庭后退，留出挑檐阴影'][fi],g)
  ob['净开间 m']=round(w/14,3)
 b=Mesh()
 # Ground floor entry photographed beneath a white, panelled rectangular portal.
 y=S-.986;w=10.045;clear=8.414;H=4.252;v=L+3.138
 b.block(0,y+.464,v,w,1.113,H-3.138,'lxTrim')
 for d in [-1,1]:
  x=d*(w+clear)*.25
  b.block(x,y+.486,L,(w-clear)/2,1.164,3.149,'lxTrim')
  for k in range(4):
   z=L+k*3.138/4
   b.block(x,y-.105,z+.005,(w-clear)/2-.006,.057,3.138/4-.012,'ivoryboard'+str((k+3*d)%8))
   b.block(d*(clear/2-.019),y+.389,z+.005,.056,1.041,.775,'lxEntry')
 dx=w/12
 for i in range(12):
  x=(i-5.5)*dx
  b.block(x,y-.109,v+.002,dx-.01,.077,H-3.146,'ivoryboard'+str((i*7+2)%8))
  b.block(x,y+.405,v-.029,dx-.008,1.076,.047,'lxEntry')
  b.block(x,y+.402,v+H-3.138,dx-.008,1.098,.041,'lxSilver')
 for i in range(4):
  x=(i-1.5)*2.141
  b.cyl(x,y+.346,v-.055,.099,.044,'lxGrip',18)
  b.cyl(x,y+.346,v-.058,.081,.008,'lxWarm',18)
 send(b,'暖白石材门套','逐片拼装门楣面石，收进门洞的内侧墙',g,'https://www.dlut.edu.cn/ggfw.htm')
 b=Mesh()
 a=S-.383
 handdoors(b,0,a,L,3.381,4)
 for d in [-1,1]:
  # A second, offset line of doors at the far end of the vestibule.
  for j in range(2):
   x=d*(1.746+.614+j*1.223)
   plane(b,x,a,L,1.23,3.12,'lxBlue')
   b.block(x,a-.012,L+1.053,1.231,.031,.071,'lxCobalt')
   for z in (L+.015,L+1.961,L+3.037):b.block(x,a,z,1.238,.128,.056,'lxGrip')
   b.block(x+d*.606,a,L,.08,.177,3.126,'lxDark')
  b.block(d*4.29,S+1.617,L,.098,4.178,3.119,'lxGrip')
  b.block(d*3.53,S+3.718,L,1.846,.142,3.117,'lxStone')
  b.block(d*5.004,S-.308,L,1.354,.444,.669,'lxGrip')
  b.block(d*5.004,S-.312,L+.664,1.417,.453,.044,'lxSilver')
  for i in range(4):b.block(d*(4.509+.334*i),S-.537,L+.029,.287,.019,.586,'lxBack')
  b.block(d*9.197,S-.352,L,.18,.172,2.264,'lxSilver')
  b.block(d*9.199,S-.356,L+2.127,1.283,.16,.161,'lxSilver')
  b.block(d*7.057,S-.202,L+1.054,5.215,.033,.054,'lxRing')
 # Transom and mullions above the moving leaves.
 handdoors(b,0,S+3.722,L,5.211,6,2.58)
 for i in range(4):
  x=(i-1.5)*.846
  plane(b,x,a,L+2.607,.851,.521,'lxUltra')
  b.block(x-.401,a,L+2.605,.047,.127,.524,'lxDark')
 b.block(0,S+3.733,L+2.681,5.364,.153,.48,'lxGrip')
 b.block(0,S+1.515,L+3.108,8.62,4.52,.381,'lxStone')
 for i in range(3):
  b.block((i-1)*2.356,S+1.724,L+3.097,1.216,.269,.045,'lxWarm')
 b.block(-4.62,y-.151,L+1.088,.523,.067,.736,'lxCobalt')
 for i in range(7):b.block(-4.62,y-.192,L+1.614-.056*i,.368 if i else .173,.015,.017,'lxRing')
 send(b,'门斗、门钹与防撞条','安装四樘外门、六樘内门与双面拉手',g,'https://www.dlut.edu.cn/ggfw.htm')
 b=Mesh()
 # Continuous pedestrian deck under the portico. Stone piers stand on a foundation.
 a=F-.717;c=S+.03
 b.block(0,(a+c)*.5,-.178,34.965,c-a,L+.026,'lxJoint')
 b.block(0,S-.382,L-.412,21.41,1.047,.37,'lxEntry')
 pave_rect(b,0,(a+c)*.5,L,34.971,c-a,'grainlight',(.793,.515),2,stagger=0,seed=67)
 for d in [-1,1]:
  for i in range(3):
   x=d*(6.254+1.28*i)
   b.cyl(x,S-1.058,L,.031,1.051,'lxSilver',12)
   b.cyl(x,S-1.058,L,.151,.061,'lxGrip',16)
   b.sphere(x,S-1.058,L+1.045,.059,.059,.059,'lxSilver',10,5)
  b.tube((6.251*d,S-1.058,L+.837),(8.812*d,S-1.058,L+.837),.021,'lxCobalt',10)
 send(b,'入口平台和排队栏杆','用独立石板对齐室内外的完成面，补齐门侧栏杆',g)
 rec.take('复核幕墙、砖柱和门套的前后关系',9,True,True)


# Lateral wings. The uppermost connector is set back and only its clerestory shows.
wingX=48.072;outsideX=63.74;eastY=-27.526;stepY=-24.498;wingTop=23.515
def sidewell(b,p,q,z,height,n=5,levels=5,door=0,narrow=True,seed=17,plain=False):
 rng=Random(seed);d=math.dist(p,q);r=atan2(q[1]-p[1],q[0]-p[0]);o=len(b.v)
 holes=[];table=[]
 for lv in range(1,levels+1):
  if lv==1 and door:
   holes.append(rectangle(0,-.228,door,3.794));continue
  if plain or n==0:continue
  dx=(d-min(2.865,d*.134))/n
  for k in range(n):
   xx=(k-(n-1)*.5)*dx;ww=min(dx*.613,.81 if narrow else 1.708)
   h=3.218 if narrow else 2.549
   a=zlv(lv)+(.302 if narrow else .891)
   if lv==1:a+=.167
   table.append((xx,a,ww,h))
   holes.append(rectangle(xx,a,ww,h))
 pg=rectangle(0,z,d,height-z)-unary_union(holes)
 solid_xz(b,pg,0,.335,'lxB')
 if door:
  b.block(0,.287,-.063,door+.02,.277,3.702,'lxGrip')
  handdoors(b,0,.083,.178,door-.238,2,2.641)
  b.block(0,.076,2.946,door-.171,.089,.536,'lxReflection3')
  for i in range(2):b.block(0,-.178-.316*i,.002,door+1.213, .405,.177-.071*i,'lxTread')
  b.block(0,-.742,3.606,door+1.232,2.186,.168,'lxBand')
  b.block(0,-.742,3.774,door+1.302,2.3,.081,'lxSilver')
  for d0 in [-1,1]:
   x=d0*(door+.721)/2
   b.tube((x,-1.614,3.771),(x,.017,4.578),.023,'lxSilver',8)
 for xx,a,ww,h in table:
  cl=rng.choice([1,2,3,4,5,6,8,9,0])
  framed(b,xx,a,ww,h,['lxReflection'+str(cl),'lxReflection'+str(rng.choice((cl,cl,2,6)))],.147,'lxDark',1 if narrow else 2,(.24,.782)if narrow else(.71,),'lxCopper',rng.uniform(.25,1.496)if rng.random()<.126 else 0,False,False,.056)
  b.block(xx,.039,a-.058,ww+.078,.272,.069,'lxCopper')
 b.block(0,.141,height-.057,d+.049,.479,.115,'lxBand')
 for x in [-.5*d+.257,.5*d-.257]:
  b.cyl(x,-.093,.278,.073,height-.423,'lxCopper',9)
  for i in range(levels*2+1):b.block(x,-.073,z+.744+2.064*i,.178,.193,.039,'lxBand')
  b.tube((x,-.093,.331),(x,-.241,.15),.073,'lxCopper',9)
 place(b,o,*mid(p,q),0,r)
def stacks():
 lgm()
 rec.chapter('双翼阅览室','READING ROOMS',Q.xyz(0,-.817,11),162,25,-122,75,13,.242)
 for d in [-1,1]:
  name='南' if d<0 else '北';g=name+'翼'
  b=Mesh();xc=(wingX+outsideX)*.5*d
  fg=rectangle(xc,-.115,outsideX-wingX,wingTop+.115)
  xx=d*(wingX+4.613)
  holes=[]
  for n in range(1,6):
   h=2.459;w=5.767;z=zlv(n)+.796
   holes.append(rectangle(xx,z,w,h))
  profile=fg-unary_union(holes)
  solid_xz(b,profile,eastY,.429,'lxB')
  before=count['clay_bricks'];brickskin(b,profile,dark,2,eastY,6871+d)
  b.block(xc,eastY+.178,wingTop-.047,outsideX-wingX+.078,.483,.091,'lxBand')
  ob=send(b,name+'厅东山墙','从'+name+'侧实墙切除各层的横百叶洞口',g)
  ob['饰面砖块数']=count['clay_bricks']-before
  b=Mesh()
  for n in range(1,6):
   z=zlv(n)+.796
   b.block(xx,eastY+.328,z,w,.158,h,'lxBack')
   x=xx+2.14*d
   b.block(x,eastY+.166,z,1.426,.049,h,'lxReflection7')
   b.block(x-.652*d,eastY+.041,z,.079,.143,h,'lxDark')
   for k in range(8):
    zz=z+.126+k*(h-.277)/7
    o=len(b.v)
    b.block(xx,eastY-.069,zz-.042,w,.311,.073,'lxBand')
    b.block(xx,eastY-.224,zz-.041,w,.039,.066,'lxCopper')
    b.block(x,eastY-.245,zz-.05,1.395,.03,.093,'lxGrip')
    tilted(b,o,(xx,eastY-.02,zz),'X',.208)
    count['lx_fins']+=1
   for i in range(5):
    b.block(xx+((i-2)*1.401),eastY+.021,z,.039,.246,h,'lxDark')
  send(b,name+'厅百叶','让水平遮阳片向外排水，在窄边单独设竖向通气窗',g)
  b=Mesh()
  sx=d*(wingX+A)/2;w=wingX-A
  for n in range(1,5):
   z=zlv(n)
   y=stepY-.125
   high=zlv(n+1)
   curtain(b,sx,y,z,w,10,n,'lxUltra',({7}if n==4 and d>0 else ()),(),high-z,seed=5572+d)
   # Bright light on stepped, partially opening sashes at the side galleries.
   if n in [2,3,4]:
    for i in range(10):
     if i%2==n%2 or (i==7 and n==4):continue
     x=sx+(i-4.5)*w*.1
     b.block(x,y+.226,z+1.212,w*.1-.143,.042,1.09,'lxStone')
   z0=z-.077
   b.block(sx,y+.17,z0,w,.402,.237,'lxBand')
   for j in range(10):
    b.block(sx+(j-4.5)*w*.1,y-.109,z0,w*.1-.014,.109,.231,'lxShade')
  y=stepY+3.647
  curtain(b,sx,y,zlv(5),w,10,5,'lxUltra',(),(),3.055,seed=6671+d,three=False)
  b.block(sx,stepY+.743,zlv(5)-.329,w,2.01,.515,'lxGrip')
  b.block(sx,stepY+1.46,zlv(5)+.92,w,3.292,.089,'lxDark')
  b.block(sx,stepY+1.518,zlv(5)-.041,w,3.307,.972,'lxShade')
  b.block(sx,stepY+3.381,zlv(5)-.374,w,1.529,.507,'lxDark')
  b.block(sx,y+.133,zlv(5)+2.665,w,.638,.753,'lxShade')
  for j in range(12):b.block(sx+(j-5.5)*w/12,y-.222,zlv(5)+2.702,w/12-.018,.177,.649,'lxBand')
  # Side of the stair and service core, visible obliquely from the plaza.
  x=d*wingX;y=eastY
  for i in range(4):
   yc=y+1.036+1.482*i
   b.block(x-d*.073,yc,19.279,.175,.617,2.573,'lxGrip')
   b.block(x-d*.158,yc,19.41,.056,.465,2.308,'lxReflection6')
  b.block(x+d*.121,(eastY+stepY)/2,-.166,.254,stepY-eastY+.022,wingTop+.136,'lxB')
  b.block(x+d*.143,-9.717,20.611,.339,30.029,wingTop-20.627,'lxB')
  for i in range(5):b.block(x+d*.15,stepY+.37+i*7.411,.047,.434,.727,21.214,'lxB')
  send(b,name+'厅连廊','将连廊幕墙退到端墙后面，收低五层窗带',g)
  b=Mesh()
  cornerroom(b,d)
  p=(d*(outsideX+.028),14.869);q=(d*(wingX-.014),14.869)
  p=q;q=(p[0],5.91)
  sidewell(b,*( (p,q)if d>0 else(q,p) ),-.121,wingTop,3,5,0,True,422+d)
  p=q;q=(d*(A-.006),5.91)
  sidewell(b,*( (p,q)if d>0 else(q,p) ),-.157,21.139,5,5,0,False,4144+d)
  # Lintels along both atria are carried on aligned perimeter columns.
  for x in [wingX+2.683,outsideX-2.509]:
   for y in [-22.143,-14.303,-6.463,1.377,9.217]:
    b.block(d*x,y,.037,.61,.694,21.103,'lxStone')
  send(b,name+'侧阅览室外缘','看西北角的照片，重做四层宽窗、五层窄窗和转角百叶',g,'https://news.dlut.edu.cn/info/1022/143385.htm')
  b=Mesh()
  for n in [3,4]:
   z=zlv(n)
   pts=[(d*33.12,-10.416,z),(d*48.105,-10.416,z),(d*48.056,-.221,z),(d*33.12,5.788,z)]
   for p,q in zip(pts,pts[1:]):railing(b,p,q,1.15,'lxSilver',1.321,.487)
  # Exterior service doorway towards the front.
  o=len(b.v)
  b.block(0,.061,0,2.642,.249,3.53,'lxBand')
  handdoors(b,0,-.116,.147,2.358,2,2.614)
  b.block(0,-.711,3.471,3.881,1.717,.161,'lxGrip')
  b.block(0,-.817,.019,2.912,2.101,.159,'lxTread')
  place(b,o,d*(A+2.327),stepY-.316,0,0)
  send(b,name+'厅内院栏杆和侧门','沿阅览区挑空楼板的斜边架设栏杆',g,src)
 b=Mesh()
 for d in [-1,1]:
  p=(d*(A+.016),35.729);q=(d*14.878,35.729)
  sidewell(b,*( (p,q)if d>0 else(q,p) ),-.158,TOP,7,6,0,True,941+d)
  p=q;q=(p[0],33.282)
  sidewell(b,*( (p,q)if d>0 else(q,p) ),-.149,TOP,1,6,0,True,157+d)
  p=q;q=(d*10.303,33.282)
  sidewell(b,*( (p,q)if d>0 else(q,p) ),-.173,TOP,2,6,2.079,True,345+d)
  p=q;q=(p[0],24.107)
  sidewell(b,*( (p,q)if d>0 else(q,p) ),-.152,TOP,3,6,0,True,644+d)
  # End bays of the western facade have the same facing brick and grey caps.
  for j in range(5):
   x=d*(16.477+j*3.876)
   b.block(x,35.483,.235,.144,.158,TOP-.296,'lxB')
 b.block(0,24.077,-.152,20.737,.634,L+.149,'lxB')
 for n in range(2,7):
  j=len(b.v);curtain(b,0,0,zlv(n),20.626,13,n,'lxBlue',seed=8171)
  place(b,j,0,24.148,0,pi)
 b.block(0,24.011,zlv(6)+D-.11,21.182,.331,TOP-zlv(6)-D+.102,'lxB')
 b.block(0,24.107,TOP-.079,21.171,.482,.148,'lxBand')
 send(b,'西立面与两侧疏散口','按西面平面转折做两座楼梯间和中央窗墙','西立面及屋面',src)
 rec.take('复核主楼和东西两翼逐层退台的位置',7,True,True)


def fins(b,x,z,w,h):
 b.block(x,-.013,z,w,.053,h,'lxDark')
 b.block(x,-.046,z+.067,w-.124,.033,h-.141,'lxReflection2')
 for j in range(8):
  zz=z+.051+j*(h-.125)/7
  s=len(b.v)
  b.block(x,-.154,zz,w,.298,.058,'lxGrip')
  b.block(x,-.301,zz-.006,w,.023,.064,'lxBand')
  tilted(b,s,(x,-.133,zz),'X',.178)
  count['lx_fins']+=1
 for k in range(4):b.block(x+(k-1.5)*(w-.143)/3,-.124,z,.036,.143,h,'lxDark')
def cornerroom(b,d):
 # The photograph behind Fenglin Shujing resolves two different ranks
 # of openings and the return of the corner louvres.
 front=eastY+.038;rear=14.869;outer=outsideX+.028
 j0=len(b.v)
 a=(front+rear)/2;l=rear-front;dx=(l-5.454)/11
 r=Random(762+d);holes=[];bays=[]
 for n in range(1,6):
  z=zlv(n)+(.721 if n<5 else .541)
  h=2.734 if n<5 else 3.112
  for k in range(11 if n<5 else 20):
   x=d*(-l/2+1.253+(k+.5)*dx*(1. if n<5 else .5))
   w=2.196 if n<5 else .842
   holes.append(rectangle(x,z,w,h));bays.append((x,z,w,h,n))
  fins(b,d*(l/2-(1.752 if n<5 else 3.743)),z+.019,(3.607 if n<5 else 7.49),h-.181)
 solid_xz(b,rectangle(0,-.153,l,wingTop+.153)-unary_union(holes),0,.319,'lxB')
 for x,z,w,h,n in bays:
  cl='lxReflection'+str(r.choice((2,2,8,5,0,1,11,5,1)))
  framed(b,x,z,w,h,[cl,'lxReflection3'],.208,'lxDark',2 if n<5 else 1,(.731,) if n<5 else(.193,), 'lxCopper',r.uniform(.141,1.679)if r.random()<.24 else 0,False,False,.055)
  b.block(x,.024,z-.056,w+.051,.385,.067,'lxGrip')
  if n<5:
   for k in range(3):b.block(x,-.036,z+.169+k*.128,w+.019,.067,.043,'lxGrip')
 b.block(0,.103,wingTop-.045,l+.122,.423,.088,'lxBand')
 b.cyl(-d*(l*.5-.568),-.076,.11,.071,wingTop-.166,'lxCopper',10)
 place(b,j0,d*outer,a,0,d*pi/2)
 o=len(b.v);w=outer-wingX
 x0=d*1.971;holes=[rectangle(x0,-.086,3.117,3.664)];bays=[]
 for n in range(1,6):
  z=zlv(n);fins(b,-d*(w/2-2.627),z+.842,5.337,2.501)
  if n>1:
   for x in [-.866,1.163,3.184,5.216]:
    holes.append(rectangle(d*x,z+.41,.849,3.113));bays.append((d*x,z+.41))
 solid_xz(b,rectangle(0,-.171,w,wingTop+.171)-unary_union(holes),0,.341,'lxB')
 for x,z in bays:framed(b,x,z,.849,3.113,'lxReflection4',.173,'lxDark',1,(.655,),'lxCopper')
 b.block(x0,.209,.107,3.165,.299,3.484,'lxGrip')
 handdoors(b,x0,-.041,.268,2.915,3,2.631)
 b.block(x0,.028,3.021,3.076,.083,.542,'lxReflection5')
 b.block(x0,-1.013,3.529,5.298,2.372,.208,'lxTread')
 b.block(x0,-.468,.076,4.527,1.156,.204,'lxTrim')
 b.block(x0,-1.213,.043,4.754,.417,.132,'lxTrim')
 for k in range(6):
  for j in range(3):
   b.block(x0+(k-2.5)*.858,-.422-j*.718,3.475,.836,.699,.096,'lxStone')
 for t in [-1,1]:b.tube((x0+t*2.312,-1.927,3.716),(x0+t*2.312,.031,4.989),.027,'lxSilver',9)
 b.block(0,.156,wingTop-.059,w+.057,.403,.108,'lxBand')
 place(b,o,d*(outer+wingX)/2,rear,0,pi)
# Roof compound, not a flat cap over the atrium.
aerial='https://www.dlut.edu.cn/?lailu=www.0dh.cn'
def pump(b,x,y,z,c=2):
 for d in [-1,1]:b.block(x+d*.937,y,z, .278,1.659,.226,'concrete')
 b.block(x,y,z+.226,2.498,1.571,1.185,'lxSilver')
 for d in [-1,1]:
  b.block(x,y+d*.796,z+.356,2.365,.042,.923,'lxGrip')
  for i in range(11):b.block(x,y+d*.824,z+.377+i*.085,2.334,.059,.033,'lxSilver')
 for i in range(c):
  x0=x+1.126*(i-.5*(c-1))
  b.cyl(x0,y,z+1.414,.531,.088,'lxGrip',18)
  for line in [.156,.311,.423,.517]:
   b.rail([(a,b0,z+1.503)for a,b0 in circle(x0,y,line,20)],.014,'lxSilver',5,True)
  for j in range(3):b.block(x0,y,z+1.51,1.043,.025,.024,'lxSilver',j*pi/3)
  b.cyl(x0,y,z+1.507,.114,.029,'lxSilver',10)
def roofs():
 rec.chapter('中庭的采光顶','ROOFLIGHT',Q.xyz(0,1,21),116,34,-116,46,7,.296)
 g='西立面及屋面'
 b=Mesh()
 for d in [-1,1]:
  xb=d*55.896
  wing=box(xb-7.799,-27.447,xb+7.799,14.848)
  conn=box(min(d*wingX,d*A)-.092,stepY+3.321,max(d*wingX,d*A)+.092,5.924)
  b.extrude(wing,21.395,.589,'lxStone','roof')
  b.extrude(wing.buffer(-.078,join_style=2)-wing.buffer(-.412,join_style=2),21.951,1.526,'lxB','lxBand')
  b.extrude(conn,20.479,.506,'lxStone','roof')
  b.extrude(conn.buffer(-.186,join_style=2)-conn.buffer(-.478,join_style=2),20.969,.414,'lxTrim','lxBand')
  # Plinths of the stair enclosures.
  b.block(xb,8.527,21.98,4.343,5.173,2.516,'lxB',top='lxBand')
  b.block(xb,8.527,24.49,4.584,5.391,.148,'lxBand')
  b.block(xb-d*.879,5.913,21.982,1.879,.144,2.299,'lxGrip')
  b.block(xb-d*.553,5.848,22.187,.046,.041,1.979,'lxSilver')
  for i in range(10):b.block(xb+d*1.138,5.881,23.176+i*.071,1.261,.136,.032,'lxGrip')
  for k in range(3):pump(b,xb-d*4.731,-5.48+2.383*k,21.981)
  for t in [-1,1]:
   for i in range(7):b.block(xb+t*6.373,-22.27+i*4.876,21.962,.092,.281,.119,'lxSilver')
   b.cyl(xb+t*6.373,-22.27,21.977,.043,.698,'lxSilver',8)
   b.cyl(xb+t*6.373,7.04,21.977,.043,.698,'lxSilver',8)
   b.tube((xb+t*6.373,-22.27,22.021),(xb+t*6.373,7.04,22.021),.039,'lxSilver',8)
 send(b,'侧厅屋面和风机','按航拍区分侧厅、连廊和楼梯间的屋面高差',g,aerial)
 b=Mesh()
 # The service spine and two continuous atria are held open below the skylight.
 roof=unary_union([box(-A,-30.01,A,24.03),box(-A,23.11,-14.816,35.696),box(14.816,23.11,A,35.696),
                   box(-18.15,21.228,-10.338,33.21),box(10.338,21.228,18.15,33.21)])
 rise=26.608
 void=box(-15.938,-12.06,15.938,12.234)
 b.extrude(roof-void,26.06,.548,'lxStone','roof')
 b.extrude(roof.buffer(-.105,join_style=2)-roof.buffer(-.521,join_style=2),26.526,1.732,'lxB','lxBand')
 b.extrude(roof.buffer(.017,join_style=2)-roof.buffer(-.547,join_style=2),28.223,.116,'lxBand','lxGrip')
 for d in [-1,1]:
  b.block(d*25.51,-22.418,rise-.01,3.789,4.821,1.538,'lxB',top='lxTrim')
  b.block(d*25.51,-22.418,rise+1.515,4.159,5.219,.156,'lxBand')
  for j in range(2):
   x=d*(21.505+3.616*j)
   for i in range(3):pump(b,x,6.446+i*3.171,rise-.01)
   b.tube((x+.893,5.312,rise+.418),(x+.893,15.837,rise+.418),.095,'lxGrip',10)
   b.tube((x+.893,15.837,rise+.418),(x+.893,15.837,rise-.023),.095,'lxGrip',10)
  for y in [-8.441,4.617,17.39,28.871]:
   for x in (20.665,29.17):
    b.cyl(x*d,y,rise-.057,.143,.526,'lxGrip',9)
    b.cyl(x*d,y,rise+.466,.228,.114,'lxSilver',10)
 b.block(0,S+2.04,24.996,34.977,9.792,1.073,'lxGrip')
 for j in range(16):
  x=(j-7.5)*2.173
  b.block(x,S+2.611,24.966,2.165,8.737,.078,'lxCeiling')
  for y in [-19.974,-17.793]:
   b.cyl(x,y,24.947,.113,.044,'lxGrip',12)
   b.cyl(x,y,24.931,.089,.019,'lxWarm',12)
 # close an upper slit between the service corridor and setback.
 b.block(0,S+2.769,24.528,20.365,.287,.511,'lxBack')
 send(b,'中央屋面有两处挑空','让屋面沿西侧核心筒转折，悬挑门廊留出灯槽',g,aerial)
 b=Mesh();W=31.627;start=-12.26;end=12.461;nr=30;nc=18
 for d in [-1,1]:
  for t in [-1,1]:
   b.block(d*15.921,t*12.054,26.064,2.156,2.134,TOP-25.476,'lxB')
   b.block(d*15.921,t*12.054,28.841,.69,1.349,2.196,'lxB',top='lxBand')
   b.block(d*15.921,t*12.054,28.495,2.455,2.313,.412,'lxB',top='lxBand')
  b.block(d*15.888,.016,26.049,.587,24.491,4.389,'lxGrip')
  b.block(d*15.919,.117,30.339,.789,25.218,.153,'lxSilver')
  b.block(d*15.917,.077,26.247,.591,24.23,2.494,'lxB')
  b.block(d*15.857,.047,30.396,.718,24.606,.159,'lxCopper')
  i0=len(b.v)
  solid_xz(b,Polygon([(start,30.293),(end,30.293),(.1005,30.961)]),0,.327,'lxBand')
  place(b,i0,15.964*d,0,0,d*pi/2)
  for j in range(nc):
   y=start+(end-start)*(j+.5)/nc
   b.block(d*16.183,y,28.564,.063,(end-start)/nc-.046,1.736,'lxReflection5')
 for i in range(2):
  j0=len(b.v)
  for j in range(nr):
   x=(j+.5-nr*.5)*W/nr
   plane(b,x,0,26.231,W/nr-.018,4.064,'lxBlue')
  for j in range(nr+1):b.block((j-nr*.5)*W/nr,.039,26.031,.046,.154,4.351,'lxGrip')
  for z in [26.093,27.356,28.305,29.363,30.291]:b.block(0,-.012,z,W,.162,.059,'lxGrip')
  place(b,j0,0,[start,end][i],0,i*pi)
 for y in [start,end]:
  b.block(0,y,25.971,W+.083,.168,.296,'lxGrip')
 send(b,'四角砖墩及采光井窗墙','用三十格窄窗和两排砖墩抬起采光顶',g,front)
 b=Mesh()
 def val(i,j):
  x=(i/nr-.5)*W;y=start+(end-start)*j/nc
  return x,y,30.321+.613*(1.-abs(2*j/nc-1.))
 for j in range(nc+1):
  p,q=val(0,j),val(nr,j)
  b.beam(p,q,.103,'lxGrip',.116)
  if j%3==0:
   b.beam((p[0],p[1],p[2]-.965),(q[0],q[1],q[2]-.965),.148,'lxGrip',.183)
   for i in range(nr):
    a=val(i,j);c=val(i+1,j)
    if not i%2:a=(a[0],a[1],a[2]-.961)
    else:c=(c[0],c[1],c[2]-.961)
    b.tube(a,c,.047,'lxSilver',7)
   for i in range(8):
    x=(i-3.5)*3.861
    b.cyl(x,p[1],p[2]-1.285,.023,.344,'lxSilver',7)
    b.cyl(x,p[1],p[2]-1.362,.124,.094,'lxWarm',12)
  if j==nc:break
  for i in range(nr+1):
   b.beam(val(i,j),val(i,j+1),.064,'lxGrip',.082)
   if i<nr:
    pts=[val(i,j),val(i+1,j),val(i+1,j+1),val(i,j+1)]
    b.poly(pts,'lxUltra');count['lx_panes']+=1
 send(b,'双坡玻璃和桁架','逐块拼接玻璃，沿跨向的下弦杆接入中庭灯具',g,aerial)
 rec.take('复核采光顶高度和两翼的通风窗',8,True,True)

