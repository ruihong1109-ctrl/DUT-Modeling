"""Haichuan Building, in local construction coordinates, west front at -Y."""
from masonry import *
from hcplan import *
from finishes import *
hc=Frame(*anchor,turn)
HC=NORTH+'/海川楼'
coreid='1381605723'
hcsrc='https://www.archdaily.com/zh/925099/da-lian-li-gong-da-xue-guan-li-yu-jing-ji-xue-bu-lou-zhe-jiang-da-xue-jian-zhu-she-ji-yan-jiu-yuan'
hcr=Random(17931)
hcG=['hcG5','hcG2','hcG1','hcG3','hcG5','hcG1','hcG4','hcG0','hcG4','hcG2']
hcD=['hcG0','hcG1','hcG5','hcG3']
B='海川楼 · '
def hcmat():
 brickkit('hcGrey',['c4c1b5','bcb9b2','b7b5af','b5b4ae','bebcb7','b8b5a9','b6b4b1','a9a8a0'],'8e8b82',.236,.072,.007)
 brickkit('hcHeader',['bdbab1','c0bdaf','b5b2aa','b7b5ad','c3bfb8','aca99f'],'7f7c75',.241,.068,.0078)
 for i,c in enumerate(['253849','395065','4d6676','334656','5a7285','233444','7898ac']):
  material('hcG'+str(i),c,.138,.533,0,.114,1.787,.0006,True)
 for i,c in {'hcFrame':'252d34','hcCop':'3d3833','hcBronze':'6f5741','hcReveal':'8a847b','hcStone':'c3bfae','hcSoffit':'d6d2c5','hcCap':'97948b','hcBasalt':'827a70','hcClay':'59504e','hcIron':'343335','hcCupola':'654f4c','hcCap2':'6e5451','hcLiner':'68564e','hcRoof':'c8c6bc','hcTeak':'ac7446','hcThin':'d5d0ba','hcMullion':'485059','hcBorder':'c3b298','hcLight':'e1dace','hcLetter':'4d4743'}.items():
  metal=i in ['hcFrame','hcCop','hcBronze','hcClay','hcIron','hcCupola','hcCap2','hcMullion']
  material(i,c,.302 if metal else .582,.523 if metal else .049,0,.17,4.27 if metal else 11.134,.0015 if metal else .0038)
 material('hcWarm','ffeac6',.412,.071,2.31)
 for key,clr in {'hcWalnut':'482320','hcDoor':'74362a','hcDoorGap':'271b19','hcSilk':'dddccd','hcCord':'5d5146','hcLinen':'dedbcf','hcFelt':'857a64','hcMantle':'343437'}.items():
  material(key,clr,.5,.061,0,.118,7.23,.0014)
 # Single-ply transmission for the lantern and the terrace handrail.
 trans=material('hcClear','6286a9',.148,.373,glass=True)
 nn=trans.node_tree.nodes;wire=trans.node_tree.links.new
 p=nn.get('Principled BSDF');out=nn.get('Material Output');out.location=(521,110)
 transparent=nn.new('ShaderNodeBsdfTransparent');transparent.location=(-91,458)
 transparent.inputs[0].default_value=(.87,.922,.982,1)
 mix=nn.new('ShaderNodeMixShader');mix.location=(249,157);mix.inputs[0].default_value=.173
 wire(transparent.outputs[0],mix.inputs[1]);wire(p.outputs[0],mix.inputs[2]);wire(mix.outputs[0],out.inputs['Surface'])
def register(b,name,g,what=None,hold=False,dur=6):
 a=info(coreid,'依据浙大院公开总图、楼层平面、剖面、立面及竣工照片重建，局部尺寸、标高与不可见部位为比例推定。')
 a['建筑设计']=hcsrc;a['项目名称']='大连理工大学管理与经济学部楼'
 o=hc.put(b,B+name,HC+'/'+g,info=a);metres(o)
 if what:rec.take(what,dur,hold,hold)
 return o
def hc_spout(b,x,z,length=.38):
 # Square copper scupper. Four folded flanges around the open throat.
 b.block(x,-.024,z,.39,.134,.499,'hcBronze')
 b.block(x,-.096,z+.089,.261,.011,.286,'hcCop')
 for d in [-1,1]:
  b.block(x+d*.143,-length*.5,z+.081,.03,length,.301,'hcCop')
  b.block(x,-length*.5,z+.234+d*.146,.316,length,.032,'hcCop')
  b.block(x+.132*d,-length,z+.059,.042,.076,.349,'hcBronze')
 b.block(x,-length,z+.063,.304,.073,.045,'hcBronze')
 b.block(x,-length,z+.383,.316,.073,.028,'hcBronze')
 count['scupper']+=1
def hatch(b,x,z,w,h):
 # Perforated screens below the windows on alternate octagonal faces.
 b.block(x,.258,z,w+.013,.198,h,'hcG1')
 for k in range(6):
  b.block(x+(k-2.5)*w*.198,.087,z,.085,.137,h,'hcSoffit')
 for j in range(9):
  b.block(x,.084,z+j*h/8,w,.131,.092,'hcLight')
def oct_facade(b,index):
 angle=index*pi/4
 start=len(b.v)
 length=2*16.567*tan(pi/8)
 # Ground arcade. One aperture and two glazed or perforated side lights per facet.
 pts=[arched(0,0,4.628,4.611,.797),rectangle(-4.395,.19,2.257,3.773),rectangle(4.395,.19,2.257,3.773)]
 punched(b,length+.003,5.265,pts,'hcGrey',.699,detail=2,seed=501+index)
 # Protect the base from splash, trim around each opening.
 solid_xz(b,rectangle(0,0,length-.032,1.188)-unary_union(pts),-.037,.092,'hcStone')
 fanarch(b,0,-.09,.013,4.628,4.596,.792,'hcHeader',1,.208,.197,.071)
 for d in [-1,1]:
  x=4.395*d
  if index%2==1:hatch(b,x,.224,2.247,3.721)
  else:
   framed(b,x,.193,2.257,3.758,hcD,.421,'hcFrame',3,(.726,),cap=False)
   b.block(x,.102,3.614,2.144,.218,.292,'hcCap')
  b.block(x,-.046,4.031,2.339,.081,.108,'hcHeader')
 if index==7:tight_text(b,'A',0,-.316,5.264,.447,.467,'hcLight',.081)
 if index==0 or index==6 or index==2:
  archglass(b,0,.028,4.622,4.551,.767,.594,'hcG1',6,3,'hcFrame')
  b.block(0,-.17,-.151,4.81,1.102,.176,'hcCap',top='hcStone')
  if index!=6:
   steps(b,0,-1.824,-.495,5.273,1.227,.512,3,'hcStone')
   b.block(0,-.321,-.816,5.273,.711,.829,'hcBasalt',top='hcStone')
   b.block(0,-1.231,-1.017,5.269,1.28,.481,'hcStone')
   for i in range(4):
    b.block(0,-.671-.406*i,.019-.17*i,5.245,.036,.011,'hcCap')
 else:
  # Open return of the arcade with a second recessed arch.
  for d in [-1,1]:
   b.block(2.407*d,1.165,.019,.332,2.084,4.723,'hcGrey')
   b.block(2.374*d,1.248,.022,.441,2.056,.987,'hcStone')
  archglass(b,0,.014,4.631,4.597,.779,2.211,'hcG0',6,3,'hcMullion')
 # Upper apertures have radial brick headers and deep reveals. The centre is split in two.
 holes=[]
 for d in [-1,1]:
  holes.append(rectangle(d*1.087,5.458,1.654,7.791))
  for v in [3.584,4.771]:holes.append(rectangle(v*d,5.458,.848,7.791))
 punched(b,length+.002,10.703,holes,'hcGrey',.628,z=5.265)
 b.block(0,-.131,5.005,11.098,.31,.51,'hcCap')
 b.block(0,-.121,5.492,11.076,.321,.038,'hcStone')
 for d in [-1,1]:
  framed(b,d*1.087,5.475,1.659,7.778,hcG,.546,'hcFrame',2,(.193,.419,.573,.801,.937),'hcReveal',cap=False)
  b.block(d*1.087,.073,12.876,1.651,.283,.349,'hcHeader')
  for k in range(9):
   v=d*1.087+(k-4)*.18
   b.block(v,-.066,12.866,.173,.122,.334,'hcGrey'+str(hcr.randrange(8)))
  for x in [3.584*d,4.771*d]:
   framed(b,x,5.449,.848,7.782,hcr.sample(hcG,5),.341,'hcFrame',1,(.301,.409,.581,.781,.932),'hcCap',cap=False)
   b.block(x,.106,8.409,.846,.373,1.381,'hcCap')
   b.block(x,.089,12.905,.845,.219,.309,'hcHeader')
  hc_spout(b,d*5.971,14.916,.481)
 b.block(0,.133,15.794,length+.083,.573,.13,'hcCop')
 b.block(0,.12,15.907,length+.129,.613,.314,'hcCap',top='hcStone')
 b.block(0,.12,16.202,length+.17,.636,.043,'hcStone')
 # Corner fillers close the return; do not cap the doors.
 for d in [-1,1]:
  b.block(d*(length*.5-.251),.326,0,.402,.544,15.806,'hcGrey')
 # Clock the screen to the existing octagon.
 place(b,start,16.567*sin(angle),-16.567*cos(angle),0,angle)
def oct_high(b,k):
 a=pi*k/4;start=len(b.v);r=13.612;w=2*r*tan(pi/8)
 holes=[]
 for z in [16.43,20.224]:holes.append(rectangle(0,z,3.433,2.923))
 for d in [-1,1]:holes.append(rectangle(3.746*d,16.246,.496,7.354))
 punched(b,w+.006,8.476,holes,'hcGrey',.564,z=15.568)
 for j,z in enumerate([16.428,20.219]):
  framed(b,0,z,3.426,2.919,'hcG1'if k==0 else hcr.sample(hcG,4),.469,'hcFrame',3,(.274,.77),'hcCap',shade=.487 if j and k%3 else 0)
  if j:
   for d in [-1,1]:
    b.block(d*1.173,.398,z+.177,.046,.104,2.051,'hcFrame')
    b.block(d*1.173,.386,z+1.786,1.022,.168,.076,'hcFrame')
  b.block(0,.028,z+2.916,3.459,.152,.724,'hcCap')
 for d in [-1,1]:
  framed(b,3.746*d,16.263,.486,7.331,hcD,.343,'hcFrame',1,(.302,.527,.741),'hcCap',cap=False)
  for z in [16.238,18.816,22.66]:b.block(3.746*d,.082,z,.496,.132,1.083,'hcCap')
 b.block(0,.143,23.792,w+.054,.411,.156,'hcCop')
 b.block(0,.127,23.912,w+.216,.677,.326,'hcCap',top='hcStone')
 place(b,start,r*sin(a),-r*cos(a),0,a)
def oct_roof():
 g='01 · 八角楼'
 b=Mesh()
 ring=polygon(8,13.59)-polygon(8,8.138)
 b.extrude(ring,23.416,.197,'hcLight','hcRoof')
 for j in range(8):
  a=pi*j/4
  for d in [-1,1]:
   x,y=move2(0,0,a,d*3.741,-10.195)
   b.block(x,y,23.612,.021,4.928,.015,'hcCap',a)
 # Copper crown and an open lantern. Every hip rises toward the inner octagon.
 p=list(orient(polygon(8,8.861),1.).exterior.coords)
 q=list(orient(polygon(8,5.121),1.).exterior.coords)
 for j in range(8):
  p1,p2=p[j:j+2];q1,q2=q[j:j+2]
  b.poly([(*p1,23.58),(*p2,23.58),(*p2,24.897),(*p1,24.897)],'hcCupola')
  b.beam((*p1,23.794),(*p2,23.794),.189,'hcIron',.103)
  b.beam((*p1,24.887),(*p2,24.887),.149,'hcCap2',.084)
  for k in range(8):
   u,v=k/8,(k+1)/8
   p0=(*mid(p1,p2,u),24.887);p3=(*mid(p1,p2,v),24.887)
   q0=(*mid(q1,q2,u),28.081);q3=(*mid(q1,q2,v),28.081)
   b.poly([p0,p3,q3,q0],'hcCupola'if hcr.random()<.78 else 'hcCap2')
   b.beam(p0,q0,.036,'hcIron',.061)
   b.beam((*p0[:2],23.612),p0,.038,'hcIron',.038)
   for f in [.321,.661]:b.beam(mid(p0,q0,f),mid(p3,q3,f),.011,'hcIron',.015)
  for f in [.273,.729]:
   u,v=mid(p1,p2,f);b.cyl(u*1.031,v*1.031,23.566,.072,.744,'hcIron',9)
 register(b,'八角楼 · 铜褐折坡屋面',g,'向高处收起八片金属屋面，按坡向铺设立缝和脊线')
 b=Mesh()
 outer=[]
 for j in range(8):
  rear,tip=q[j],q[j+1]
  pt=(*rear,28.09);tt=(*tip,28.09);cen=(*mid(rear,tip),28.09)
  outer.extend([pt,cen])
  b.beam(pt,tt,.139,'hcIron',.147)
 # Fold a triangular daylight lattice. Each lite is clear enough to cast the frame's moving shadow inside.
 inner=[(x*.563,y*.563,28.956)for x,y,z in outer[1::2]]
 for k,p0 in enumerate(inner):
  p1=inner[(k+1)%8];t0=outer[2*k+1];t1=outer[(2*k+2)%16];t2=outer[(2*k+3)%16]
  for s0,t in [(p0,p1),(t0,p0),(t1,p0),(t1,p1)]:b.beam(s0,t,.086,'hcIron',.117)
  for abc in [(t0,t1,p0),(t1,p1,p0),(t1,t2,p1)]:b.poly(abc,'hcClear')
  b.beam(p0,(0,0,29.386),.078,'hcMullion',.082)
  b.poly([p0,p1,(0,0,29.389)],'hcClear')
 register(b,'八角楼 · 三角采光顶',g,'屋脊内侧留空，逐块装上倾斜玻璃和三角形钢格构',True,9)
def tower_oct():
 g='01 · 八角楼'
 rec.chapter('经管学院的八角楼','HAICHUAN  /  OCTAGON',hc.xyz(0,0,11.672),62.89,32,202,-95,13,.312)
 b=Mesh()
 b.extrude(hcoct,-4.619,4.636,'hcCap','hcStone')
 b.extrude(hcoct.buffer(.061,join_style='mitre'),-.746,.689,'hcCap','hcStone')
 b.extrude(polygon(8,15.943),4.512,.339,'hcStone','hcSoffit')
 b.extrude(polygon(8,16.137)-polygon(8,9.948),13.626,.344,'hcStone','hcSoffit')
 b.extrude(polygon(8,16.227)-polygon(8,13.415),15.432,.217,'hcStone','hcRoof')
 b.extrude(polygon(8,14.091)-polygon(8,10.436),-.014,4.653,'hcIron')
 b.extrude(polygon(8,16.035),.006,.018,'hcStone','hcStone')
 b.extrude(polygon(8,15.756)-polygon(8,13.679),5.098,8.316,'hcFrame')
 b.extrude(polygon(8,12.823)-polygon(8,11.842),16.003,7.647,'hcFrame')
 register(b,'八角楼 · 退台和楼板',g,'沿校园转角定出正八边形，作出台基和两次收分')
 for k in range(8):
  b=Mesh();oct_facade(b,k)
  register(b,'八角楼 · 第 %d 面券窗'%(k+1),g,'砌筑第 %d 面灰砖，沿门洞放射排列拱券砖'%(k+1),dur=4)
 for j in range(2):
  b=Mesh()
  for k in range(j*4,j*4+4):oct_high(b,k)
  register(b,'八角楼 · 收分层 %d'%(j+1),g,'在退台上接两层阅览空间，细分窗扇和水泥压顶')
 oct_roof()


def oct_court():
 # Tall reading atrium under the octagonal roof. Stage the growing geometry from inside it.
 g='01 · 八角楼/内庭'
 rec.chapter('八角天光','THE OCTAGON  /  TOP LIGHT',hc.xyz(0,0,17.511),23.81,25,214,13,5,.18)
 rec.view=lambda v:(hc.xyz(-6.424,2.118-4.926*v,15.752+2.132*v),hc.xyz(.264,.672,18.054+6.228*v),13.781+.548*v)
 b=Mesh()
 for name,h,l in [('octfloor','b4a993','766e5d'),('octinner','716d66','434448'),('octband','958667','857c6d'),('octplinth','43413e','292725')]:
  aggregate(name,h,l)
 perforate('octmesh','886d5a',.637,.139,.0216)
 perforate('octdarkmesh','64595a',.489,.151,.0193)
 b.extrude(polygon(8,12.923),13.645,.422,'hcLight','octfloor')
 b.extrude(polygon(8,6.134)-polygon(8,5.978),14.067,.014,'octinner')
 b.extrude(polygon(8,5.691),14.067,.014,'octinner')
 for k in range(8):
  a=k*pi/4
  b.beam((0,0,14.080),(6.232*cos(a),6.232*sin(a),14.080),.207,'octband',.007)
  a+=pi/8
  b.beam((0,0,14.083),(6.644*cos(a),6.644*sin(a),14.083),.169,'octband',.008)
 b.cyl(0,0,14.081,.191,.033,'hcBronze',32)
 b.cyl(0,0,14.114,.164,.008,'octinner',32)
 for i in range(9):b.cyl(.15*cos(2*pi*i/9),.15*sin(2*pi*i/9),14.121,.007,.007,'pewter',7)
 register(b,'八角楼 · 拼花石地与内庭台基',g,'按实景中放射的八边形图案拼出中庭石板')
 b=Mesh();r=9.381;w=r*2*tan(pi/8)
 for k in range(8):
  a=k*pi/4;j0=len(b.v)
  punched(b,w+.05,5.475,[rectangle(0,14.282,5.481,3.069)],'hcLinen',.317,14.052)
  b.block(0,.129,14.043,w+.007,.284,.227,'octplinth')
  b.block(0,-.068,19.591,w+.135,.434,.351,'hcSoffit')
  # Clear clearstory with reflecting side lounges.
  b.poly([(-2.69,.13,14.22),(2.69,.13,14.22),(2.69,.13,17.366),(-2.69,.13,17.366)],'hcClear')
  for u in range(7):
   st=(u-3)*.907
   b.block(st,.107,14.248,.049,.073,3.128,'hcMantle')
   if u in [2,3,4]:
    b.block(st,.057,14.237,.023,.053,3.103,'hcMullion')
    for zz in [14.392,17.148]:b.block(st,.042,zz,.147,.043,.061,'hcMantle')
  for v in [14.276,17.316]:b.block(0,.088,v,5.496,.131,.066,'hcFrame')
  b.block(0,1.813,17.383,6.832,3.057,.183,'hcStone')
  b.block(0,2.133,14.064,8.231,3.723,.143,'hcStone')
  for d in [-1,1]:
   b.block(d*3.11,2.084,14.178,.322,3.915,3.497,'hcSoffit')
   foldhandle(b,d*.086,.09,15.618,.019,'hcMantle')
  b.block(0,3.323,14.199,6.456,.14,3.251,'hcSoffit')
  for d in [-1,1]:
   b.block(d*1.961,3.219,14.201,1.837,.161,3.241,'hcLight')
   b.block(d*1.837,3.121,14.205,1.514,.021,.092,'hcMantle')
   if k%3!=1:
    b.block(d*1.876,3.127,14.913,.816,.061,1.191,'hcWalnut')
    b.block(d*1.876,3.084,14.962,.746,.043,1.083,'hcStone')
    for u in range(6):b.block(d*1.881,3.056,15.643+.042*u,.561-.026*(u%3),.021,.014,'hcIron')
  ribbon(b,0,3.172,14.207,2.112,3.087,3,panel=['hcG6','hcG1','hcG6','hcG4'],edge='hcFrame',split=.878,seed=19+k,shade=False)
  b.block(0,3.031,15.826,2.046,.028,1.086,'hcThin')
  for u in [-.363,.363]:b.block(u,3.015,15.811,.035,.026,1.11,'hcMullion')
  for x in [-2.338,2.338]:b.block(x,1.774,14.209,.37,.459,1.962,'hcLight')
  for x in [-1.99,1.99]:
   b.cyl(x,1.038,17.363,.092,.034,'hcWarm',12)
   b.block(x,2.224,14.206,.98,.549,.354,'hcBronze',top='hcLiner')
  place(b,j0,r*sin(a),-r*cos(a),0,a+pi)
 register(b,'八角楼 · 玻璃内门与阅览边廊',g,'围合八面玻璃内门，在后面留出阅读边廊')
 b=Mesh()
 # Dark bronze perforated inner liner. Use physically spaced battens to express each panel.
 for k in range(8):
  a=k*pi/4;start=len(b.v)
  b.block(0,.15,19.956,w+.013,.274,1.594,'hcIron')
  for j in range(8):b.block((j-3.5)*w/8,.294,19.966,w/8-.016,.043,1.549,'octdarkmesh')
  for j in range(3):
   lo=j/3;hi=(j+1)/3
   r0=r-lo*(r-5.065);r1=r-hi*(r-5.065)
   h0=21.544+lo*6.479;h1=21.544+hi*6.479
   for n in range(8):
    u=n*.25-1;v=u+.25
    s0=(r0*tan(pi/8)*u,r-r0,h0);s1=(r0*tan(pi/8)*v,r-r0,h0)
    t0=(r1*tan(pi/8)*u,r-r1,h1);t1=(r1*tan(pi/8)*v,r-r1,h1)
    b.poly([s0,t0,t1,s1],'octmesh')
    b.beam(s0,t0,.011,'hcCord',.014)
    b.beam(s0,s1,.018,'hcCord',.016)
  for d in [-1,1]:
   p=(d*1.437,r-7.364,21.544+(r-7.364)/(r-5.065)*6.479+.023)
   z=21.14 if d>0 else 22.042
   b.tube(p,(*p[:2],z),.008,'hcIron',5)
   b.cyl(*p[:2],z-.234,.127,.268,'hcIron',20)
   for z0 in [z-.193,z-.052,z-.013]:b.cyl(*p[:2],z0,.133,.016,'hcMantle',18)
   b.cyl(*p[:2],z+.018,.059,.082,'hcCord',12)
   b.cyl(*p[:2],p[2]-.1,.055,.114,'hcIron',11)
   b.cyl(*p[:2],z-.253,.089,.028,'hcWarm',12)
  place(b,start,r*sin(a),-r*cos(a),0,a)
 metres(register(b,'八角楼 · 斜面衬板和吊灯',g,'用锥面衬板把天窗接到八面内墙，吊入低位灯具',True),True)
 # Interior cove light for the spill of sky through the top, at the lantern.
 fill=hcfill(g,'八角楼 · 采光顶面光',0,0,27.847,7.973,849)
 fill.data.shape='DISK'
 for i in range(8):
  a=i*pi/4;hcfill(g,'八角楼 · 廊灯',10.852*sin(a),-10.852*cos(a),17.311,2.729,108,color=(1.,.835,.647))
def hcfill(g,name,x,y,z,size,power,color=(.859,.927,1.)):
 dl=bpy.data.lights.new(name,'AREA');dl.energy=power;dl.color=color;dl.size=size
 obj=link(bpy.data.objects.new(name,dl),HC+'/'+g);obj.location=hc.xyz(x,y,z);return obj
def hc_bridge():
 g='02 · 过街门廊'
 rec.chapter('灰砖之间的连续拱门','BRICK AND STONE',hc.xyz(.223,26.593,5.809),38.132,29,-48,64,5,.289)
 b=Mesh()
 # In plan the bridge attaches to the east side of the octagon.
 b.block(0,25.167,-3.873,11.327,18.345,3.894,'hcCap',top='hcStone')
 b.block(0,25.142,4.188,10.341,17.781,.652,'hcStone')
 b.block(0,25.113,4.756,9.821,17.682,10.845,'hcSoffit',top='hcRoof')
 b.block(0,25.156,15.535,10.523,17.586,.311,'hcCap',top='hcRoof')
 parapet(b,0,25.16,15.754,10.383,17.69,'hcCap',.504,.376)
 for j in range(59):
  b.block(0,16.548+.292*j,4.031,10.262,.111,.192,'hcClay')
 for u in [-2.991,0,2.991]:
  for t in [20.126,25.157,30.148]:
   b.block(u,t,3.982,.522,.199,.071,'hcWarm')
 register(b,'过街廊 · 上部连桥和金属吊顶',g,'在阶梯教室与八角楼之间架起两层通廊')
 for side in [1,-1]:
  b=Mesh()
  w=17.297;pts=[arched(0,-.11,8.524,3.872,.537)]
  for d in [-1,1]:
   pts.extend([rectangle(d*6.59,-.117,1.892,3.885),rectangle(d*6.474,5.724,1.47,3.052),rectangle(d*6.474,10.361,1.47,2.441)])
  for x in [-2.221,0,2.221]:pts.append(rectangle(x,5.729,1.957,7.091))
  punched(b,w,16.217,pts,'hcGrey',.811,-.011,2 if side==1 else 0,rectangle(0,-.011,17.859,5.247))
  fanarch(b,0,-.047,-.011,8.524,3.782,.537,'hcHeader',1,.186,.224,.078,False)
  for d in [-1,1]:
   x=d*6.474
   framed(b,x,5.724,1.476,3.051,hcG,.314,'hcFrame',2,(.54,.884),'hcCap')
   framed(b,x,10.365,1.468,2.447,hcD,.394,'hcFrame',2,(.773,),'hcCap')
   b.block(x,-.453,9.442,1.907,1.278,1.304,'hcCap',top='hcStone')
   b.block(x,-.467,10.739,1.932,1.271,.046,'hcStone')
   hc_spout(b,4.62*d,13.979)
   b.block(5.033*d,.558,.015,1.443,1.192,.477,'hcStone')
  for x in [-2.221,0,2.221]:
   framed(b,x,5.716,1.963,7.089,hcG,.427,'hcFrame',2,(.245,.484,.606,.804,.927),'hcCap',cap=False)
   b.block(x,.099,12.44,1.931,.216,.356,'hcHeader')
  b.block(0,-.096,5.226,6.664,.329,.527,'hcCap')
  for x0 in [-2.221,2.221]:
   for z0 in [5.814,11.073]:
    for d1 in [-1,1]:
     for d2 in [-1,1]:b.block(x0+.469*d1+.408*d2,.311,z0,.051,.089,1.281,'hcFrame')
     for z1 in [z0,z0+1.265]:b.block(x0+.479*d1,.311,z1,.913,.089,.052,'hcFrame')
  b.block(0,-.038,15.722,w+.01,.345,.397,'hcCap')
  place(b,0,side*5.284,25.13,0,side*pi/2)
  register(b,'过街廊 · '+('南门洞'if side==1 else '北门洞'),g,'把三联窗、红铜泄水口和浅券拱安到廊桥两端')
 b=Mesh()
 for v in [-5.098,5.098]:
  b.block(0,25.131+v,.052,9.437,1.442,4.059,'hcGrey')
  b.block(0,25.131+v,.032,9.486,1.463,.477,'hcStone')
 for y in [17.023,33.33]:
  b.block(0,y,.01,9.849,.762,4.324,'hcGrey')
 # Cut stone steps to the side street. West–east rainwater channels.
 stepbase(b,12.773,25.131,-1.841,17.187,4.084,1.86,11,a=pi/2,hand=False)
 pave_rect(b,6.971,25.142,.031,3.548,17.211,'grainlight',(.72,.459),1,seed=272)
 pave_rect(b,.522,25.151,.032,9.488,8.551,'grainlight',(.818,.547),1,seed=563)
 for d in [-1,1]:
  y=25.132+8.36*d
  b.block(7.426,y,-1.793,3.37,.457,2.183,'hcStone')
  b.beam((8.932,y,.283),(13.015,y,-1.631),.403,'hcCap',.439)
  b.block(13.603,y,-2.088,1.259,.651,.652,'hcCap')
  for k in range(11):
   t=k/11;u=12.649-4.078*t
   b.block(u,y,-1.996,.581,.327,2.172*t+.399,'hcStone',top='hcCap')
 b.block(6.912,25.142,-2.187,3.651,17.342,2.197,'stone')
 b.block(10.825,25.132,-3.496,4.216,17.131,1.599,'hcCap')
 for k in range(11):
  xx=12.771-4.084*k/11;top=-1.841+1.86*(k+1)/11
  for i in range(1,5):
   y=16.82+i*3.329+.26*(k%2)
   b.block(xx-.17,y,top-.006,.379,.016,.017,'hcBasalt')
   b.block(xx+.004,y,top-.164,.014,.016,.164,'hcBasalt')
  b.block(xx-.026,25.132,top-.011,.025,16.293,.018,'hcThin')
 b.block(14.913,25.132,-2.934,4.384,18.587,1.123,'hcBasalt',top='hcStone')
 for i in range(2):b.block(15.238+i*.133,25.132,-1.815,.036,18.594,.018,'hcIron')
 register(b,'过街廊 · 券脚、踏步和压顶石',g,'让两侧券脚连续落地，南侧以石阶接低处的支路',True)
def octtest():
 hcmat();tower_oct();oct_court();hc_bridge()


def haichuan():
 from hcadmin import admin
 from hcteach import teach,seminar
 from hclabs import hclabsbuild
 from hcgarden import groundsbuild
 first=dict(count)
 octtest();admin();teach();seminar();hclabsbuild();groundsbuild()
 print('HAICHUAN', {k:count[k]-first.get(k,0)for k in count if first.get(k)!=count[k]},flush=True)

