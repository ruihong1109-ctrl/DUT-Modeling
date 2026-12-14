"""Student Arts Centre. Building form based on Tianjin University AATU photographs, 2019.
Local +X points to the south. Mingde Road is at approximately y = -29 m.
Elevations are relative to the western foyer, about 3.24 m above the street."""
from hardscape import *
CULTURE='1381605740'
CU=CENTRE+'/学生文化中心'
cref='https://www.aatu.com.cn/project/post/301/'
cq=Frame(444.94,114.735,20.453,-pi/2+.01147)
cw=18.304
drumxy=(31.804,28.614)
dxmusic=15.512
def lens_oval(delta=0):
 return affinity.scale(Point(*drumxy).buffer(1.,quad_segs=40),20.213+delta,10.831+delta,origin=drumxy)
def club_outline():
 p=box(-93.602,4.254,-24.061,26.237)
 for m in [-80.84,-57.94,-35.041]:
  a0=m-8.413;end=m+8.413
  p=p.union(box(a0,25.161,end,39.15)).union(Point(m,39.15).buffer(8.413,quad_segs=9))
 return p
club=club_outline()
cg=Random(94235)
def cu(m,note,action,g,hold=False,bevel=0,seconds=7):
 a=info(CULTURE,'取形于设计院 2019 年竣工实景。建筑主体依公开地图，场地与台基按学校所述南北轴长 282 米、东西轴长 52 米控制，幕墙划分和各层高程依照片推定。')
 a['建筑师资料']=cref
 o=cq.put(m,'文化中心 · '+note,CU+'/'+g,info=a,bevel=bevel)
 rec.take(action,seconds,hold,hold)
 return o
def culture_palette():
 for n,c in {'porphyryorange':'c25732','copperorange':'c9613d','terracottaorange':'ae442b','lightorange':'ce693e','saturated':'ad351e','wineglass':'752b28','redglass':'98332c','oxblood':'782623','balcony':'77756a','pumice':'d7d6cf','curvegrey':'8d908e','bronzesilver':'838579','bridgeglass':'506b77','transom':'34434a','inkglass':'1e2f38','eggblue':'2a5366','sapph':'183354','artframe':'262b2e','cu_glass':'265164','cu_dark':'153342','cu_light':'678b8c','cu_bleach':'8ba5aa'}.items():
  glass=n in ('cu_glass','cu_dark','bridgeglass','wineglass','cu_light','cu_bleach','redglass','eggblue','inkglass','sapph','oxblood')
  material(n,c,.151 if glass else .47,.392 if glass else .089,0,.083,1.365,.007 if not glass else .001,glass)
 material('cu_cove','ffdb91',.329,.16,4.118)
 material('cu_bowl','fff4ce',.392,.106,4.283)
 material('cu_lobby','f6da9a',.392,.046,.52)
 material('cu_amber','f4c48b',.462,.102,1.64)
 # Transparent single-surface glazing for the central vestibule. The rooms are actually behind the panels.
 m=material('cu_lowiron','9bafb8',.087,.815,.0,0,1,.0,True)
 nt=m.node_tree;nn=nt.nodes;link0=nt.links.new
 pr=nn.get('Principled BSDF');out=nn.get('Material Output');out.location=(614,40)
 trans=nn.new('ShaderNodeBsdfTransparent');trans.location=(-67,362)
 trans.inputs['Color'].default_value=(.917,.957,.968,1)
 mix=nn.new('ShaderNodeMixShader');mix.location=(323,111);mix.inputs[0].default_value=.376
 fres=nn.new('ShaderNodeLayerWeight');fres.location=(-754,686)
 fres.inputs['Blend'].default_value=.329
 math0=nn.new('ShaderNodeMath');math0.operation='MULTIPLY_ADD';math0.inputs[1].default_value=.719;math0.inputs[2].default_value=.066;math0.location=(-474,631)
 link0(fres.outputs['Fresnel'],math0.inputs[0]);link0(math0.outputs[0],mix.inputs[0])
 link0(trans.outputs[0],mix.inputs[1]);link0(pr.outputs[0],mix.inputs[2]);link0(mix.outputs[0],out.inputs['Surface'])
 m.surface_render_method='DITHERED'
def cu_panels(b,x,y,z,w,h,a=0,dt=0,unit=(2.37,.89),off=True,prefix='ivoryboard',joint=.016,seed=1):
 j=len(b.v);n=round(w/unit[0]) or 1;m=round(h/unit[1])or 1
 rr=Random(seed);dh=h/m;pitch=w/n
 b.block(0,.034,0,w,.134,h,'paneljoint')
 for row in range(m):
  o=0 if row%2 or not off else .47*pitch
  for col in range(-1 if o else 0,n):
   u=max(0.,col*pitch+o);v=min(w,(col+1)*pitch+o)
   if v-u<.027:continue
   u+=.5*(joint-w);v-=.5*(joint+w)
   color=prefix+str(rr.randrange(8))
   if dt:b.block((u+v)*.5,-.046,row*dh+joint*.5,v-u,.042,dh-joint,color)
   else:
    z1=row*dh+joint*.5;z2=z1+dh-joint
    b.poly([(u,-.064,z1),(v,-.064,z1),(v,-.064,z2),(u,-.064,z2)],color)
   count['panel_cassettes']+=1
 place(b,j,x,y,z,a)
def cu_coping(b,pts,z0,h,cap='pumice',body='pumice',dt=1,unit=(2.27,.895),prefix='ivoryboard'):
 for p,q in zip(pts,pts[1:]):
  x,y=mid(p,q);a=atan2(q[1]-p[1],q[0]-p[0])
  L=math.dist(p,q)
  u,v=move2(x,y,a,0,.414)
  b.block(u,v,z0,L+.132,.898,h,body,a,cap)
  cu_panels(b,x,y,z0,L,h,a,dt,unit,prefix=prefix)
def glassline(b,p,q,z,h,n,cl='cu_lowiron',edge='transom',split=.5,bar=.052,solid=False):
 j=len(b.v);dist=math.dist(p,q);pitch=dist/n
 if solid:b.block(0,.226,z,dist,.21,h,'artframe')
 for i in range(n):
  xx=i*pitch-dist*.5;u=xx+pitch
  col=cl if type(cl)==str else cg.choice(cl)
  b.poly([(xx,0,z),(u,0,z),(u,0,z+h),(xx,0,z+h)],col)
 for i in range(n+1):b.block(i*pitch-dist*.5,.025,z,bar,.172,h,edge)
 for t in (0,split,1):
  b.block(0,-.008,z+t*(h-bar),dist+.026,.187,bar,edge)
 count['panels']+=2*n
 place(b,j,*mid(p,q),0,atan2(q[1]-p[1],q[0]-p[0]))
def glassband(b,pts,z,h,cl='cu_lowiron',edge='transom',sep=1.7,split=.5,thick=.062,solid=False):
 for p,q in zip(pts,pts[1:]):glassline(b,p,q,z,h,max(1,round(math.dist(p,q)/sep)),cl,edge,split,thick,solid)
def cu_led(b,p,q,r=.045):
 b.beam(p,q,.11,'frame',.136)
 b.beam((p[0],p[1]-.057,p[2]+.011),(q[0],q[1]-.057,q[2]+.011),.027,'cu_cove',r)
def cu_plinth():
 g='01 · 台基与明德路'
 rec.chapter('明德路上的大台阶','ARTS CENTRE  /  FORECOURT',cq.xyz(6.685,1,1.445),134,34,-111,57,7,.541)
 b=Mesh()
 # The long axis terminates at the cross streets. Support the terraces with stepped foundations.
 b.block(.05,23.634,-11.317,246.373,48.551,11.168,'stonecold',top='pavers')
 b.block(1.528,23.437,-.677,250.583,49.38,.677,'greystone',top='pumice')
 b.extrude(box(-39.51,-20.29,54.33,.28)-box(-14.864,-20.6,18.166,-14.561),-5.76,5.696,'base',top='jointpale')
 b.block(-76.901,-5.35,-3.55,85.54,10.71,3.564,'stonecold',top='pavers')
 b.block(77.42,-3.866,-9.68,91.68,7.776,9.697,'grey',top='pavers')
 cu(b,'沿街高差与地下基座','沿明德路逐段找平，先架起中央入口台基',g)
 b=Mesh()
 # broad stair with lit guides
 top=.031;toe=-3.234;rise=top-toe
 w=32.98;n=20;xc=1.65;run=7.212
 y0=-21.783
 for j in range(n):
  y=y0+(j+.5)*run/n;z=toe+rise*(j+1)/n
  b.block(xc,y,-3.456,w,run/n+.016,z+3.456,'curvegrey',top='greystone')
  b.block(xc,y-run/(2*n)-.013,z-.036,w,.041,.035,'pumice')
  for dx in (-11.44,-3.74,3.74,11.44):
   if j in [9,10]:continue
   b.block(xc+dx,y-.026,z-.009,.203,.243,.017,'frame')
   b.block(xc+dx,y-.032,z+.008,.158,.183,.014,'cu_cove')
   b.block(xc+dx,y-.208,z-.127,.132,.026,.093,'cu_cove')
  for k in range(24):b.block(xc+(k-11.5)*(w/24),y,z-.002,.013,run/n,.004,'concrete')
 for f in (-1,1):
  b.beam((xc+f*w*.5,y0,toe),(xc+f*w*.5,y0+run,top),.224,'stonecold',.236)
 cu(b,'二十级入口踏步与嵌灯','按入口照片复原宽阶、前缘和分列的嵌入灯',g)
 b=Mesh()
 # Front retaining walls taper towards the paving. The two reveals fold down into benches.
 for side,x0,x1 in [(-1,-39.52,-14.84),(1,18.14,54.34)]:
  x=(x0+x1)*.5;w=x1-x0
  b.block(x,-18.74,-4.921,w,4.162,4.914,'stonecold',top='pavers')
  b.block(x,-20.43,-.103,w,1.406,.396,'stone',top='pumice')
  cu_panels(b,x,-20.787,-.953,w,1.312,dt=1,unit=(1.19,.407))
  def blockedge(t0,t1,z1,z2,dep,mat):
   n0=len(b.v)
   b.block((t0+t1)*.5,-21.741+dep,z1,t1-t0,.623,z2-z1,mat)
   for j0 in range(n0,len(b.v)):
    xx,yy,zz=b.v[j0];b.v[j0]=(xx,yy+.336*(zz-toe),zz)
  blockedge(x0,x1,-3.463,-.766,.11,'curvegrey')
  n=max(1,round(w/1.136))
  for k in range(n):
   a=x0+w*k/n;u=x0+w*(k+1)/n
   lower=-2.316 if (2<=k<n*.52 or k>=n*.71) else -2.874
   blockedge(a+.006,u-.006,lower,-.734,-.282,'greystone')
   if lower>-2.7:
    blockedge(a+.017,u-.017,-3.32,lower-.037,-.068,'curvegrey')
   y=-21.741-.598+.336*(lower-toe)
   cu_led(b,(a+.011,y,lower-.043),(u-.011,y,lower-.043),.052)
  if side>0:stair_rail(b,(x0+.051,-19.981,.246),(x1-.081,-19.981,.246),1.124,'iron')
 cu(b,'倾斜挡墙与线性灯槽','分块干挂台阶两侧的斜石墙，压入凹凸灯带',g)
 b=Mesh()
 # The floor is cut into slabs. Long joint rows follow the bent entrance front.
 pave_rect(b,6.333,-7.137,.035,92.22,14.79,'grainlight',(.908,.559),1,stagger=.5,seed=8125)
 for c,w in [(-27.101,24.513),(36.25,36.064)]:
  pave_rect(b,c,-17.02,.038,w,4.937,'grainlight',(.826,.571),1,rule=lambda x,y,i,j:'grainlight'if i%9 else 'graindark',seed=524)
  bed(b,box(c-w/2+.312,-19.778,c+w/2-.353,-16.241),.388,'grass','pumice',.414,.201,1)
  hedge(b,c,-18.175,.318,w-1.123,2.058,.687,m='hedge')
 for side in (-1,1):
  for j in range(4):
   specimen(cq,side*(18.29+4.774*j)+.774,-18.077,.34,'crepe',3.52,2.227,zone=CU)
 cu(b,'错缝铺石与平台花坛','对接门前错缝石板、盲缝和两侧临街树池',g)
 b=Mesh()
 for x0,y0,z0 in [(39.81,-15.14,0),(-31.54,-14.27,0)]:
  for j in range(3):
   bench(b,x0+j*4.35,y0,.04,pi,2.73,'cedar',False)
 for xx in [-39.345,41.73,-13.557,14.737]:
  yy=-23.823;h=elev(*cq.xy(xx,yy))-cq.z
  b.cyl(xx,yy,h-.124,.173,.326,'stone',8)
  b.cyl(xx,yy,h+.075,.062,3.417,'artframe',10,.043)
  b.cyl(xx,yy,h+3.44,.116,.37,'anodized',18,.321)
  b.cyl(xx,yy,h+3.789,.328,.057,'cu_bowl',18,.355)
  b.cyl(xx,yy,h+3.823,.344,.046,'stonecold',18,.29)
 # Secondary steps to the longitudinal path, lower than the central terrace.
 for d0 in [-1,1]:
  x0=-47.93 if d0<0 else 62.53;aa=pi*.5*d0
  zz=elev(*cq.xy(x0,-12.989))-cq.z
  stepbase(b,x0,-13.477,zz-.083,6.13,8.711,-zz+.118,max(3,ceil(-zz/.156)),a=aa)
 cu(b,'林下长凳、庭灯和侧梯','布置庭院灯和木凳，按地势增加平台两端的侧梯',g,True)
 exclude(cq,box(-125,-23,125,49.09))


# The two posts on the inner edge of each sash are deliberately independent
# of the cladding. The deep reveals are most visible from the southern forecourt.
def cu_sashes(b,x,y,z,w,h,n,angle=0,opening=.756,shade=.414,dh=2.314,low=.81,seed=33,wide=True):
 j=len(b.v);pitch=w/n;ww=pitch*opening;r=Random(seed)
 b.block(0,.641,0,w,.652,h,'pumice')
 cu_panels(b,0,0,0,w,low,dt=1,unit=(2.367,.67))
 if h-dh-low>.04:cu_panels(b,0,0,low+dh,w,h-dh-low,dt=1,unit=(2.367,.676))
 for i in range(n+1):
  t=1 if i==0 else -1 if i==n else 0
  xx=(i-n*.5)*pitch;t0=(pitch-ww)*(.5 if t else 1)
  xp=xx+t*t0*.5
  b.block(xp,.236,low,t0,.474,dh,'pumice')
  cu_panels(b,xp,0,low,t0,dh,dt=1,unit=(1.667,.728))
  if i==n:break
  x0=xx+pitch*.5
  b.block(x0,.24,low,ww,.29,dh,'artframe')
  d0=.212 if not wide else .11
  for s0 in [-1,1]:
   b.block(x0+s0*(ww/2-.036),.028-.5*shade,low,.072,.287+shade,dh,'anthracite')
   b.block(x0+s0*(ww/2-.036),-.111-shade,low,.026,.032,dh,'pewter')
  b.block(x0,.018,low-.041,ww+.12,.527,.065,'metal'if 'metal'in mats else 'anodized')
  ribbon(b,x0,.191,low+.028,ww-.122,dh-.076,2 if not wide else 3,panel=['inkglass','sapph','cu_dark','eggblue','cu_glass'],edge='artframe',bar=.057,split=.762,deep=.109,seed=r.randint(0,10000))
  if wide and r.random()<.238:hinged(b,x0,.002,low+dh*.404,(ww-.305)/3,dh*.344,.276,'cu_glass','iron')
 place(b,j,x,y,z,angle)
def cu_door(b,x,y,z,w=3.778,ang=0,h=2.489,n=4):
 st=len(b.v);pitch=w/n
 for k in range(n+1):
  xx=(k-n*.5)*pitch
  b.block(xx,0,0,.094,.156,h,'anodized')
  if k<n:
   b.block(xx+.5*pitch,0,0,pitch-.066,.168,.136,'silver')
   xt=xx+(.794 if k%2==0 else .206)*pitch
   for t in [.799,1.562]:b.tube((xt,-.073,t),(xt,-.209,t),.018,'inox',8)
   b.cyl(xt,-.203,.638,.024,1.076,'anodized',10)
 b.block(0,0,h-.128,w+.161,.21,.139,'anodized')
 b.block(0,-.097,0,w+.19,.223,.027,'iron')
 place(b,st,x,y,z,ang)
def cu_north():
 g='02 · 北端门楼与社团翼'
 rec.chapter('社团翼和通廊','CLUBS  /  STUDIOS',cq.xyz(-66.14,10.5,8.25),146,29,190,-48,7,.34)
 b=Mesh()
 # Volume of the north entrance, open on the street side and at roof level.
 b.block(-118.321,23.58,-.016,9.493,48.11,22.768,'stone',top='tar')
 b.block(-105.572,32.82,.022,18.563,28.193,17.221,'pumice',top='tar')
 b.block(-108.29,24.148,21.135,29.612,48.644,1.633,'stone',top='pewter')
 b.block(-94.55,24.22,.007,2.221,48.57,21.167,'pumice')
 b.block(-103.403,29.24,17.077,10.878,9.743,4.086,'graphite')
 glassband(b,[(-113.895,18.695),(-95.658,18.695)],.031,16.884,['cu_glass','cu_dark'],'frame',1.44,.547,solid=True)
 for k in range(1,4):
  b.block(-104.14,18.414,4.232*k,20.317,.647,.645,'silver')
 b.block(-105.23,7.78,4.867,21.622,22.36,1.397,'pumice',top='pavers')
 for xx in [-114.473,-95.94]:b.block(xx,-2.286,.011,1.711,1.691,21.364,'panelcream')
 cu(b,'北口挑空大框','用两侧落地墙和屋顶梁围出北端挑空门楼',g)
 b=Mesh()
 for xx,w in [(-122.107,2.06),(-113.223,1.826),(-94.55,2.32)]:cu_panels(b,xx,-.545,0,w,21.61)
 cu_panels(b,-108.304,-.55,21.103,29.696,1.657)
 cu_panels(b,-123.123,24,.015,49.051,22.767,-pi/2,unit=(2.717,.795))
 for z in [.013,4.638,9.273]:cu_sashes(b,-117.66,-.601,z,8.565,4.632,3,opening=.687,shade=.129,dh=3.028,low=.818,wide=False)
 cu_panels(b,-117.69,-.604,13.906,8.525,7.182)
 for xx in [-114.488,-95.928]:
  cu_panels(b,xx,-3.155,.025,1.718,21.197)
  cu_panels(b,xx-1.86,1.865,5.51,5.598,11.122,pi/2)
 stair_rail(b,(-113.91,-3.26,6.257),(-95.591,-3.26,6.257),1.133,'silver',.164)
 cu_panels(b,-105.536,-3.432,4.867,20.355,1.39)
 cu(b,'北门楼的暗色挑窗','分出竖向三列深窗、上部留空和挑台栏杆',g)
 b=Mesh()
 b.extrude(club,.012,16.143,'stone','roof')
 b.block(-59.55,3.033,5.56,68.09,5.082,10.644,'panelcream')
 b.block(-57.826,6.922,0,64.541,7.67,5.61,'inkglass')
 b.block(-58.81,2.211,5.141,69.813,4.57,.685,'pumice')
 for xx in [-89.451,-81.274,-72.545,-63.962,-55.46,-47.11,-38.39,-29.725]:
  b.block(xx,.62,.018,1.027,1.342,6.18,'grey')
  for z in np.arange(.148,5.63,1.282):b.block(xx,.62,z,1.058,1.372,.027,'anodized')
  b.beam((xx,.71,5.143),(xx,5.63,5.143),.427,'pumice',.762)
 # Dark continuous base with a corner entry framed by a blue reveal.
 glassband(b,[(-93.611,1.184),(-47.19,1.184)],.041,5.134,['cu_glass','cu_dark','eggblue'],'artframe',1.373,.638,.084,True)
 glassband(b,[(-47.24,1.094),(-47.24,-1.754),(-25.165,-1.754),(-25.165,10.635)],.046,5.268,'cu_glass','transom',1.487,.598,.082,True)
 for xx in [-87.82,-71.48,-62.74,-43.681,-38.444,-33.11,-27.867]:
  cu_door(b,xx,1.02 if xx<-47.1 else -1.883,.031,3.941,h=2.743)
 b.block(-36.133,-2.024,3.764,22.64,2.661,.724,'silver')
 b.block(-46.798,-2.032,0,1.057,2.699,4.496,'sapph')
 b.block(-25.348,3.585,3.769,2.273,13.788,.731,'pumice')
 b.block(-25.22,9.972,.029,2.541,1.046,4.44,'indigo')
 cu_panels(b,-36.127,-3.364,3.785,22.69,.679,dt=1)
 for y in (.432,5.47):cu_door(b,-25.044,y,.056,3.517,pi/2,2.736)
 cu(b,'转角玻璃雨篷','退让首层，折转玻璃门斗，叠放蓝灰色入口框',g)
 b=Mesh()
 cu_sashes(b,-59.48,.034,5.8,68.217,3.989,16,opening=.816,shade=.633,dh=2.656,low=.478,seed=993)
 cu_sashes(b,-59.48,.034,9.789,68.217,4.058,16,opening=.779,shade=.531,dh=2.421,low=.425,seed=934)
 cu_panels(b,-24.712,.034,5.373,1.401,8.967,dt=1)
 cu_panels(b,-58.811,-.088,13.824,69.6,.77,dt=1)
 ribbon(b,-58.936,.342,14.601,68.955,1.977,50,panel=['cu_glass','cu_dark','inkglass'],edge='frame',split=.88)
 for u in range(9):b.block(-93.164+8.575*u,.146,14.367,.668,.643,2.199,'pumice')
 cu(b,'双排方窗与深遮阳板','每排开十六组窗洞，增加窗台、窄扇和向外伸出的竖板',g)
 b=Mesh()
 # End elevation towards the entrance. A ribbon window peels round the corner.
 for z,h in [(5.403,1.441),(9.102,5.879),(14.981,1.695)]:cu_panels(b,-23.953,22.929,z,45.74,h,pi/2,1 if z<10 else 0)
 ribbon(b,-23.978,23.47,6.833,45.166,2.282,33,pi/2,['cu_glass','cu_dark'],'transom',split=.753)
 for yy in [8.724,17.327,26.963,36.315]:grille(b,-23.577,yy,6.852,1.788,2.244,pi/2,.102,.049,.19,'midgrey','artframe','recess')
 cu_panels(b,-23.971,31.969,.03,30.092,5.399,pi/2)
 # North wing / east side fenestration.
 # The May 2023 orthophoto resolves three separate, round-ended rear bays.
 for m in [-80.84,-57.94,-35.041]:
  for d in [-1,1]:
   for j in range(4):cu_sashes(b,m+d*8.513,32.664,.043+4.029*j,12.938,4.024,3,d*pi/2,.667,.213,2.283,.814,677+j)
  arc=[(m+8.619*cos(pi*k/15),39.15+8.619*sin(pi*k/15))for k in range(16)]
  for j in range(4):
   z=.022+4.027*j
   glassband(b,arc,z+.814,2.361,['cu_dark','inkglass','cu_glass'],'frame',1.162,.732,.063,True)
   for p,q in zip(arc,arc[1:]):
    b.beam((*p,z+.402),(*q,z+.402),.648,'pumice',.84)
    b.beam((*p,z+3.604),(*q,z+3.604),.648,'pumice',.877)
    b.cyl(*p,z+.673,.091,2.732,'pumice',8)
 for xx in [-69.39,-46.49]:
  for j in range(4):
   ribbon(b,xx,26.277,.578+4.022*j,6.101,2.581,4,pi,['cu_glass','eggblue'],'transom',.064,.663)
  for x0 in [xx-2.712,xx+2.712]:b.block(x0,33.238,.014,.456,14.133,16.144,'pumice')
 cu_panels(b,-108.15,48.58,.015,29.89,22.829,pi)
 cu(b,'东立面与门厅端窗','转过门厅侧面，通窗之间布置竖向百叶，补齐东侧幕墙',g)
 b=Mesh()
 b.extrude(club,16.119,.46,'silver','tin')
 # Central rooflight in two slopes with white purlins. Small matching rooflights above the studio pods.
 for m in [-80.84,-57.94,-35.041]:
  c=Point(m,39.15).buffer(7.87)
  b.extrude(c,17.316,.239,'pumice','tin')
  for yy in np.arange(31.582,46.84,.572):
   dx=sqrt(7.884**2-(yy-39.15)**2)
   b.block(m,yy,17.552,2*dx,.049,.046,'anodized')
  b.block(m,35.404,17.569,6.816,4.732,.38,'pumice',top='bridgeglass')
  for u in range(6):b.block(m-3.37+u*1.351,35.411,17.938,.058,4.728,.065,'silver')
  b.block(m,35.417,17.941,6.793,.062,.075,'silver')
 for x,y in [(-108.526,38.38),(-34.411,28.546)]:vents(b,x,y,17.32,4)
 cu(b,'社团翼采光顶和机房','抬高狭长采光带，沿压型金属板收好边缝',g,True)


def cu_orbit(x,y,r,z,n=48,phase=0):
 return [(x+r*cos(phase+2*pi*k/n),y+r*sin(phase+2*pi*k/n),z) for k in range(n)]
def cu_lum(b,x,y,z,r=.112):
 b.cyl(x,y,z-.013,r*1.33,.022,'palealum',12)
 b.cyl(x,y,z-.024,r,.015,'cu_cove',12)
def cu_tree():
 g='03 · 树状支撑与空中连廊'
 rec.chapter('一柱开花','CANOPY  /  BRIDGE',cq.xyz(-6.17,4.75,7.51),49,22,197,-48,8,.247)
 b=Mesh()
 # Stepped plinth with a narrow return and stairs on both sides.
 x=-8.013;y=.48
 b.block(x,2.213,.018,9.57,10.88,1.458,'stonecold',top='greystone')
 for j in range(4):
  n=7 if j%2==0 else 8;w=9.57/n
  for k in range(n):
   b.block(x+(k-(n-1)*.5)*w,-3.254,.027+j*.356,w-.012,.089,.344,'greytiles'+str(cg.randrange(8)))
 steps(b,x,-6.66,.009,9.631,3.458,1.469,9,'pavers')
 for d in [-1,1]:
  u=x+6.471*d
  stepbase(b,u,-3.296,.028,3.482,6.812,2.463,16,hand=False)
  stair_rail(b,(u+d*1.694,-3.288,.14),(u+d*1.694,3.521,2.509),1.113,'frame')
  b.beam((u+d*1.67,-3.38,.146),(u+d*1.67,3.521,2.493),.185,'stonecold',.242)
 stepbase(b,x,1.978,1.448,9.562,2.368,1.045,7,hand=False)
 b.extrude(box(-23.489,4.266,4.901,22.181)-box(.266,17.17,5.11,22.36),.026,2.463,'curvegrey','pavers')
 b.block(-8,4.351,1.476,9.583,.059,1.014,'stone',top='pavers')
 for d in (-1,1):b.block(x+d*6.471,4.23,.018,3.493,1.436,2.476,'stone',top='pavers')
 b.block(-8,7.579,.039,16.573,6.569,2.458,'stone',top='greystone')
 glassline(b,(-23.851,16.745),(3.917,16.745),2.486,2.357,17,'cu_glass','frame',.912,solid=True)
 for xx in [-19.27,-2.827]:cu_door(b,xx,16.679,2.487,4.773,h=2.226)
 for side in [-1,1]:
  stair_rail(b,(x+side*8.175,3.485,2.493),(x+side*8.175,6.548,2.493),1.074,'frame',.157)
  stair_rail(b,(x+side*12.094,4.27,2.493),(x+side*14.806,4.27,2.493),1.061,'frame',.17)
 stepbase(b,-20.126,-1.617,.03,5.583,5.912,2.46,16,hand=True)
 b.cyl(x,y,1.421,1.047,.247,'curvegrey',48,.948)
 b.cyl(x,y,1.656,.738,.132,'anodized',48,.576)
 for x0,y0,_ in cu_orbit(x,y,.794,1.648,14):b.cyl(x0,y0,1.648,.047,.103,'frame',6)
 cu(b,'主柱石台和分流梯','从两侧绕开柱脚，砌筑渡廊下方的阶梯与石台',g)
 b=Mesh()
 for i in range(5):
  z=1.718+i*1.711
  b.cyl(x,y,z,.465,1.721,'anodized',56)
  b.cyl(x,y,z+.016,.468,.023,'frame',56)
  if i%2==0:b.cyl(x,y,z+.048,.479,.026,'silver',56)
 # Flared spun-metal shell in four courses. Each panel has a fine vertical return.
 for lo,hi,r0,r1 in [(10.23,10.881,.465,.542),(10.881,11.643,.542,.709),(11.643,12.497,.709,1.029),(12.497,13.165,1.029,1.459)]:
  b.cyl(x,y,lo,r0,hi-lo,'silver',64,r1)
  b.rail(cu_orbit(x,y,r1,hi,64),.016,'pewter',5,True)
  for p,q in zip(cu_orbit(x,y,r0,lo,12),cu_orbit(x,y,r1,hi,12)):b.tube(p,q,.008,'pewter',5)
 cu(b,'金属柱身及渐变截面','旋制四道弧面包板，收出柱顶的第一圈支座',g)
 b=Mesh()
 # Three tiers, braced in triangles. These are open, not an opaque closed cone.
 rings=[]
 for j,(r,z) in enumerate([(1.462,13.135),(2.104,14.326),(3.013,15.404),(4.391,16.544)]):
  orb=cu_orbit(x,y,r,z,24,(j%2)*pi/24)
  rings.append(orb)
  b.rail(orb,.074 if j<3 else .125,'anodized',9,True)
  if j:
   for k,p in enumerate(orb):
    last=rings[-2]
    for m in [k,(k+(1 if j%2 else -1))%24]:
     b.tube(p,last[m],.056+.007*j,'anodized',10)
    b.sphere(*p,.106,.106,.098,'aluframe',9,5)
    if j==3:b.cyl(*p,.138,.153,'pewter',12)
  if j>0:
   cu(b,'开敞格构 · %d'%j,'接入第 %d 圈斜撑和环梁，保留杆件间的透空'%j,g,seconds=5);b=Mesh()
 # Two boxed routes. The upper bar lines up with the open-air roof terrace.
 b=Mesh()
 for z,h in [(4.794,1.278),(9.824,1.724)]:
  b.extrude(box(-24.148,8.36,4.437,20.202)-box(.273,17.095,4.57,20.33),z,h,'pumice','pavers')
  cu_coping(b,[(-24.072,8.28),(4.4,8.28)],z,h,unit=(1.876,.536))
  for j in range(15):
   x0=-22.978+j*1.867
   for y0 in [9.761,12.74,15.707]:cu_lum(b,x0,y0,z,.125)
   b.block(x0,12.726,z-.006,.016,8.346,.013,'curvegrey')
  for j in range(3):b.block(-9.84,9.81+j*2.92,z-.008,28.486,.018,.012,'curvegrey')
 for k in range(4):
  b.block(-22.517+7.435*k,19.803,4.732,.683,.778,11.89,'white')
 glassband(b,[(-23.92,18.887),(.21,18.887)],6.072,3.763,['cu_glass','eggblue'],'frame',solid=True)
 cu(b,'连廊上下缘与灯具','让两道折板从北端伸向音乐厅，把廊下筒灯嵌入底板',g)
 b=Mesh()
 m=6
 for k in range(m):
  x0=-24.008+k*(28.258/m);x1=x0+28.258/m
  for xx in [x0,x1]:
   b.tube((xx,8.46,6.083),((x0+x1)*.5,8.46,9.862),.036,'inox',10)
   b.block(xx,8.429,6.08,.174,.196,.172,'frame')
  b.cyl((x0+x1)*.5,8.427,9.682,.093,.147,'pewter',10)
 glassband(b,[(-24.01,8.338),(4.265,8.338)],6.032,1.109,'cu_lowiron','silver',1.358,.945,.037)
 b.tube((-24.043,8.368,7.153),(4.342,8.368,7.153),.033,'silver',8)
 cu(b,'V 形斜拉杆与通透护栏','在空廊前缘架起六对斜杆，收好玻璃栏板扶手',g,True)
def cu_column(b,x,y,z,top,r=.461,m='silver',n=28):
 b.cyl(x,y,z,r,top-z,m,n)
 for h in np.arange(z+.06,top-.04,1.624):
  b.cyl(x,y,h,r+.002,.019,'pewter',n)
 b.cyl(x,y,z,r+.049,.071,'anodized',n)
 b.cyl(x,y,top-.058,r+.042,.068,'pewter',n)
def cu_hall():
 g='04 · 折线门厅'
 rec.chapter('折线上的玻璃门厅','THE FOYER',cq.xyz(18,9.31,5.067),64,18,154,45,8,.41)
 # The glass leans into the hall in three sawteeth. Trim around the drum on the east.
 b=Mesh()
 front=[(4.327,8.28),(29.88,-2.957),(59.392,-2.957)]
 curtain=[(4.421,14.077),(4.421,8.824),(12.78,8.824),(12.78,5.224),(21.213,5.224),(21.213,1.52),(29.725,1.52),(29.725,-2.281),(60.874,-2.281)]
 casing=[(4.421,14.079),(4.421,8.28),(29.88,-2.957),(59.392,-2.957)]
 line=LineString(front)
 outline=Polygon(front+[(59.392,16.72),(4.327,16.72)])
 glass=Polygon(curtain+[(60.874,16.683),(4.421,16.683)])
 b.extrude(glass,.006,.046,'pumice','cream')
 b.extrude(outline,10.43,1.019,'base','greystone')
 b.extrude(outline-glass.buffer(-.081,join_style='mitre'),3.97,3.058,'base','pumice')
 b.block(46.629,8.613,4.839,27.362,17.21,1.348,'stone',top='pumice')
 for x in [4.897,13.198,21.553,30.179,38.31,46.387,54.478]:
  for y in ([9.414,15.682]if x<13 else [6.137,12.832]if x<21 else [2.403,10.723]if x<30 else [-1.648,7.402]):
   cu_column(b,x,y,.027,10.449,.508,'pumice')
 cu(b,'两层共享大厅的楼板','根据折面的位置给通高门厅留空，按跨距落柱',g)
 b=Mesh()
 # Upper gallery, balustrades and orange walls behind the entrance.
 for v,w,d in [(12.164,14.764,5.242),(27.04,14.977,5.259)]:
  b.block(v,13.725,4.58,w,d,1.539,'pumice',top='pavers')
  glassline(b,(v-w/2,11.182),(v+w/2,11.182),6.116,1.096,10,'cu_lowiron','anodized',.947,.044)
  b.block(v,11.126,7.221,w,.088,.046,'teak')
  for k in range(6):cu_lum(b,v+(k-2.5)*2.402,12.467,4.576)
 wallpg=box(3.83,15.225,59.012,17.784)
 b.extrude(wallpg,0,10.523,'porphyryorange','pumice')
 for xx in [5.191,9.012,14.669,21.377,27.171,34.869,44.199,51.16]:
  b.block(xx,15.057,.01,.322,.642,10.43,'terracottaorange')
 for xx in [8.111,16.165,25.217,33.661,42.389]:
  leaf_door(b,xx,14.912,.052,2.047,2.579,side='wood',panel='cedar',glass=False)
 b.block(4.92,13.414,.048,.341,4.13,10.378,'jadeglass')
 cu(b,'入口回廊与内墙','沿橙色墙面接通夹层，看得见玻璃后方的室内',g)
 b=Mesh()
 for x,y,r in [(10.03,11.119,2.082),(18.217,8.04,2.11),(26.244,6.15,2.526),(34.112,2.598,2.62),(44.511,2.611,2.569)]:
  a=4.81 if x>31 else 10.421
  b.cyl(x,y,a-.062,r+.073,.082,'curvegrey',48)
  b.cyl(x,y,a-.091,r,.04,'cu_amber',48)
  b.cyl(x,y,a-.102,r-.236,.03,'pumice',48)
  for ri,n in [(r+.937,14),(r-.741,7)]:
   for pt in cu_orbit(x,y,ri,a-.109 if ri<r else a, n):
    if glass.covers(Point(pt[0],pt[1])):cu_lum(b,*pt,.094)
 cu(b,'灯池与天花','复刻共享大厅天花的同心圆灯池和筒灯',g,seconds=5)
 b=Mesh()
 for lo,ht in [(.053,3.937),(3.99,3.008),(6.998,3.432)]:
  glassband(b,curtain[:9],lo,ht,'cu_lowiron','transom',1.543,.621,.059)
  glassband(b,curtain[8:],lo,ht,['cu_glass','cu_dark','cu_glass','eggblue'],'artframe',1.45,.573,.057,True)
 for j in [1,3,5]:
  p,q=curtain[j:j+2]
  for fac in [.433,.867]:
   zz=2.497
   for k in range(3):
    xx,yy=mid(p,q,(k+1)*.25)
    yy-=.084
    zz=(3.938 if fac>.55 else 6.932)
    for a in [-1,1]:
     for d in [-1,1]:
      b.tube((xx,yy+.057,zz),(xx+.146*a,yy,zz+d*.127),.013,'anodized',6)
      b.sphere(xx+.146*a,yy,zz+d*.127,.034,.037,.034,'frame',7,4)
 cu(b,'折面幕墙与点驳爪','在三道退折处穿插竖向幕墙和固定玻璃的驳接件',g)
 b=Mesh()
 for k in [1,3,5,8]:
  x,y=mid(curtain[k],curtain[k+1]) if k!=8 else (35.774,-2.281)
  cu_door(b,x,y-.14,.059,4.53,h=2.442,n=4)
  b.block(x,y-.915,.035,5.631,1.613,.022,'curvegrey')
  for j in range(29):b.block(x,y-1.67+j*.052,.054,5.579,.023,.01,'frame')
 cu_door(b,4.317,11.374,.05,3.252,-pi/2,n=3)
 cu(b,'玻璃门和拉手','给玻璃门逐扇加金属框、门槛、拉手和刮泥垫',g)
 b=Mesh()
 for z,h in [(3.928,3.122),(10.354,1.568)]:
  cu_coping(b,casing,z,h,unit=(1.849,.573))
  # Wrap solid horizontal bands around the projecting wedge without cutting into the clear glazing.
  for p,q in zip(front,front[1:]):
   L=math.dist(p,q);ang=atan2(q[1]-p[1],q[0]-p[0])
   for s0 in np.arange(1.318,L-.192,2.794):
    xx,yy=move2(*p,ang,s0,.589)
    cu_lum(b,xx,yy,z-.005)
 for i in range(5):
  xx=29.684+i*7.236
  b.block(xx,-2.47,7.039,1.324,.946,3.361,'graphite')
 for xx in np.arange(43.782,60.43,4.037):cu_column(b,xx,-3.691,.03,3.944,.386,'anodized',20)
 cu(b,'错缝浅色石板腰带','沿两道转折的腰带逐块排板，嵌入挑檐照明',g)
 b=Mesh()
 for x in [5.95,14.364,22.62,30.875,39.126,47.428,55.641]:
  f=8.28-(min(x,29.88)-4.327)*11.237/25.553
  for y in [f+.913,9.387,17.666]:
   if y-(f+.913)<.89 and y!=f+.913:continue
   if lens_oval(.535).covers(Point(x,y)):continue
   cu_column(b,x,y,11.422,16.722,.485,'anodized')
 for x in [32.248,40.418,48.965,56.731]:
  b.block(x,12.82,11.413,7.014,6.227,.078,'greystone')
  for j in range(20):b.block(x,9.908+j*.304,11.485,6.996,.032,.032,'anodized')
 cu(b,'露台银柱与格栅','露台挑空一层，按采光井位置补上屋面支柱',g,True)


def cu_red():
 g='05 · 橘红圆鼓与东口'
 rec.chapter('音乐厅的圆弧和东门','MUSIC HALL',cq.xyz(14.17,32.3,9.05),105,33,14,69,6,.259)
 b=Mesh()
 x,y=drumxy
 # A ring with a recessed metal cap. Color divisions follow the height of the ribs.
 radius=15.916
 ring=Point(x,y).buffer(radius,quad_segs=30)
 b.extrude(lens_oval()-lens_oval(-.487),11.419,9.673,'terracottaorange','anodized')
 shell=box(.561+dxmusic,17.471,31.849+dxmusic,38.769)
 b.extrude(shell-shell.buffer(-.29,join_style='mitre'),.019,11.485,'porphyryorange','pumice')
 b.extrude(box(-1.78+dxmusic,16.963,33.117+dxmusic,40.821),11.38,.392,'pumice','pumice')
 start=len(b.v)
 b.cyl(x,y,19.751,15.54,.419,'stone',112)
 # Sixty vertical porcelain fins around the drum.
 n=60
 for k in range(n):
  a=2*pi*k/n
  r=radius+.008
  xx=x+r*cos(a);yy=y+r*sin(a)
  # Arc chords, each tile subtending one bay.
  tint=cg.choice(['porphyryorange','copperorange','copperorange','lightorange','porphyryorange','porphyryorange'])
  b.block(xx,yy,11.444,2*r*tan(pi/n)-.021,.124,9.649,tint,a+pi/2)
  xx=x+15.464*cos(a);yy=y+15.464*sin(a)
  b.block(xx,yy,20.157,2*15.464*tan(pi/n),.109,.963,'tin',a+pi/2)
  if k%2==0:
   a1=a+pi/n
   b.block(x+(r+.083)*cos(a1),y+(r+.083)*sin(a1),11.53,.057,.177,9.601,'terracottaorange',a1+pi/2)
  b.block(x+15.718*cos(a),y+15.718*sin(a),21.079,2*15.99*tan(pi/n),.638,.092,'aluframe',a+pi/2)
 for yy in np.arange(-15.25,15.35,.528):
  dx=sqrt(15.47**2-yy**2)
  b.block(x,y+yy,20.16,2*dx,.492,.038,'tin')
 for k in range(3):
  cyl=Point(x,y).buffer(4.42-k*.72,quad_segs=24)
  b.extrude(cyl,20.177+k*.116,.119,'curvegrey','tin')
 for j in range(start,len(b.v)):
  u,v,h=b.v[j];b.v[j]=(x+(u-x)*20.213/radius,y+(v-y)*10.831/radius,h)
 cu(b,'椭圆屋盖、分瓣金属外皮和压顶','按正射影像修正椭圆屋盖长短轴，分成六十个弧面板幅',g)
 b=Mesh()
 # Keep the orange east entrance independent of the drum above. The ground steps down eastwards.
 b.block(-4.221,29.991,.025,38.122,17.267,16.612,'pumice',top='tin')
 b.block(53.764,28.541,.013,12.176,19.371,16.617,'pumice',top='tin')
 b.block(1.69,41.49,-2.792,59.789,13.008,2.773,'stonecold',top='greystone')
 b.block(3.724,40.24,-.366,47.242,2.861,16.994,'porphyryorange')
 b.block(35.779,40.24,-.739,28.152,2.861,17.256,'porphyryorange')
 # Front aligned with the east façade plane at y = 47.68. Level is -2.145 at the street.
 b.block(6.67,45.277,-2.187,50.891,8.059,.217,'pumice')
 b.block(5.28,46.716,16.493,47.669,4.366,1.815,'pumice',top='anodized')
 cu_panels(b,5.724,48.917,16.403,51.592,1.93,pi,1)
 # Gallery on the north side. In the front section a narrow vertical window lights the stair.
 b.block(-23.859,41.28,-2.156,9.253,13.741,18.894,'pumice')
 for j in [-28.231,-19.299]:cu_panels(b,j,48.264,-2.188,2.677,18.862,pi)
 cu_panels(b,-23.671,48.284,-2.178,6.128,18.716,pi)
 ribbon(b,-22.451,48.353,-1.796,1.766,17.211,2,pi,'cu_glass','artframe',.051,.72)
 for z0 in np.arange(-.147,15.336,1.621):
  b.block(-22.452,48.514,z0,1.762,.18,.047,'frame')
 hinged0=len(b.v);hinged(b,0,0,0,1.64,1.444,.28,'bridgeglass','frame')
 place(b,hinged0,-22.451,48.543,11.281,pi)
 cu(b,'东侧柱廊基体','折回东侧入口，用通高竖窗标记楼梯间',g)
 b=Mesh()
 # Interlocking stepped orange panels, documented in the AATU east entrance photograph.
 base=-.007
 for i in range(18):
  xx=-18.724+i*2.767
  gates=[(0,11.53,0),(1,11.53,1),(2,11.53,2),(3,3.671,0),(4,3.671,1),(5,3.671,2),(6,2.397,0),(7,2.397,1),(8,7.486,0),(9,7.486,1),(10,12.44,0),(11,10.381,0),(12,10.381,1),(13,1.046,0),(14,1.046,1),(15,1.046,2),(16,6.264,0),(17,6.264,1)]
  _,rise,form=gates[i]
  for j in range(22):
   z=.742*j-.042
   over=z>=rise
   dk=.042 if over else .188
   if 3<=i<=5 or 8<=i<=9 or 13<=i<=15:dk=.212-dk
   b.block(xx,41.754+dk,z,2.759,.223,.737,cg.choice(['porphyryorange']*5+['copperorange']),pi)
 b.block(-12.842,42.133,0,4.258,.241,2.877,'terracottaorange')
 leaf_door(b,-12.842,42.371,.172,3.735,2.442,pi,'terracottaorange','terracottaorange',False)
 for i in range(3):b.block(-12.842,42.274+.362*i,.104-.054*i,4.671,.4,.072,'grey')
 cu(b,'橙色咬合板与侧门','将墙面拆成带高差的阶梯板块，嵌入同色双扇门',g)
 b=Mesh()
 for k in range(7):
  xx=6.131+3.43*k
  b.block(xx,48.156,-.01,1.243,1.397,16.582,'pumice')
  for j in range(8):b.block(xx,48.156,.141+2.052*j,1.262,1.414,.031,'anodized')
  cu_panels(b,xx,48.896,.024,1.24,16.45,pi,1,unit=(1.23,1.969))
  if k!=6:
   for j in range(8):b.block(xx+1.723,48.239,1.029+2.049*j,2.234,.046,.045,'stonecold')
 for k in range(14):
  xx=-17.415+3.379*k
  b.block(xx,45.23,16.394,.024,7.662,.023,'paneljoint')
  cu_lum(b,xx,45.349,16.402,.119)
 for t in [43.554,45.213,46.823]:b.block(4.192,t,16.391,46.423,.032,.023,'paneljoint')
 cu(b,'临街柱列与成组拉结横档','从东侧楼梯往南排列七根浅色扁柱，分缝做顶棚',g)
 b=Mesh()
 # Extend the east approach in level terraces before meeting the road.
 b.block(3.781,45.017,-2.921,45.296,8.193,2.938,'stone',top='pavers')
 stepbase(b,1.727,53.157,-2.276,39.841,4.112,2.303,14,a=pi)
 b.block(30.123,45,-2.907,8.393,7.663,2.913,'pumice')
 stepbase(b,6.414,45.023,.023,5.265,15.946,7.033,44,a=-pi/2)
 b.block(26.474,44.98,.02,8.305,5.875,7.044,'terracottaorange',top='pumice')
 stair_rail(b,(22.606,47.817,7.061),(29.359,47.817,7.061),1.104,'silver')
 for xx in [-23.991,28.216]:
  z=elev(*cq.xy(xx,51.66))-cq.z
  bed(b,box(xx-3.579,50.481,xx+3.813,52.769),z+.183,'grass','stone',.494)
  hedge(b,xx,51.293,z+.14,6.91,.926,.561)
 for xx in [-16.53,21.24]:
  z=elev(*cq.xy(xx,54.324))-cq.z
  park_lamp(b,xx,54.324,z,3.573)
 cu(b,'东口的落地大阶梯','从入口平台向东退台，按道路标高装配树池和照明',g,True)


def cu_south():
 g='06 · 礼堂外墙与屋顶'
 rec.chapter('礼堂和开敞屋檐','AUDITORIUM  /  SOFFIT',cq.xyz(34.873,13.74,8.12),189,34,224,-102,8,.113)
 b=Mesh()
 # Box the perimeter, keeping a real void for the stalls and the upper circle.
 b.extrude(box(59.134,-1.046,122.891,47.159)-box(62.251,1.274,120.159,43.486),.027,16.669,'curvegrey','pumice')
 b.block(116.057,23.34,.012,11.089,45.122,16.199,'stonecold',top='anodized')
 b.block(61.338,23.498,.027,4.611,45.087,16.417,'stone',top='tin')
 b.block(53.728,18.074,.015,12.005,4.064,16.573,'porphyryorange')
 b.block(41.182,2.516,10.35,26.652,10.909,1.227,'pumice',top='greystone')
 b.block(50.257,8.64,12.131,17.861,22.725,4.561,'pumice')
 b.block(43.927,1.92,11.705,5.371,7.959,4.773,'pumice')
 # West elevation. Below the stone band the entrance apron continues and the side of the volume is glazed in red.
 b.block(87.482,-1.694,4.031,71.093,3.231,12.686,'pumice')
 cu_panels(b,84.219,-3.338,11.718,77.621,4.937,dt=1)
 cu_panels(b,97.926,-3.338,7.011,50.211,4.709,dt=1)
 cu_panels(b,91.286,-3.338,4.018,63.538,2.995,dt=1)
 cu_panels(b,58.937,-3.338,4.024,1.716,3.036,dt=1)
 for i in range(2):
  x=62.924+i*6.816
  ribbon(b,x,-3.458,7.026,6.152,3.238,5,0,['inkglass','cu_glass','eggblue'],'artframe',.057,.613)
  cu_panels(b,x,-3.431,10.271,6.912,1.454,dt=1,unit=(1.886,.563))
  b.block(x+3.41,-3.427,6.973,.727,.489,3.313,'frame')
 glassband(b,[(58.397,-1.918),(85.941,-1.918)],.014,4.161,['sapph','cu_glass','cu_dark'],'artframe',1.262,.61,.08,True)
 for x in [62.176,67.423,72.658,77.882,83.111]:cu_column(b,x,-2.73,.024,4.139,.446,'anodized')
 cu(b,'礼堂上层石墙与条窗','礼堂周边合围，上部延续石板腰线，留出观众厅净空',g)
 b=Mesh()
 # Faceted red spandrels across the lower register.
 for pts in [[(85.928,-1.952),(123.159,-1.952),(123.159,47.827),(101.16,47.827)]]:
  glassband(b,pts,.003,4.259,['redglass','redglass','oxblood','wineglass'],'artframe',1.437,.562,.063,True)
  for u,v in zip(pts,pts[1:]):
   for z in [1.026,3.267]:b.beam((*u,z),(*v,z),.096,'frame',.046)
 cu_panels(b,123.071,22.417,4.012,51.397,14.293,pi/2,0)
 b.block(122.796,22.413,4.019,.582,51.368,13.956,'stone')
 b.block(122.87,22.44,4.021,.368,50.974,.173,'frame')
 b.block(123.323,23.37,-.373,.454,48.932,.781,'pumice',top='silver')
 cu(b,'酒红玻璃与端墙','依据西南视角的红色玻璃，接到阶梯式的南侧台基',g)
 b=Mesh()
 b.block(70.59,45.02,.009,80.382,5.103,16.544,'pumice')
 for j in range(2):
  cu_sashes(b,66.31,47.957,.044+4.519*j,69.883,4.499,17,pi,.756,.466,2.817,.877,375+j)
 cu_panels(b,66.302,48.053,9.027,69.875,7.416,pi)
 cu_panels(b,112.17,48.057,4.057,21.971,12.529,pi)
 cu_panels(b,76.912,48.163,16.41,92.145,1.88,pi)
 b.block(74.022,47.631,16.371,97.792,.803,1.913,'pumice')
 # Ground floors occupied by service corridors. The ground falls towards the south end.
 for lo,hi,yy,z,n in [(45.692,79.139,-7.852,-5.82,10),(79.157,123.171,-7.852,-9.711,14)]:
  w=hi-lo;x=(hi+lo)*.5
  cu_panels(b,x,yy,z,w,-z,unit=(1.71,.654),prefix='greytiles')
  for k in range(n):
   xx=lo+w*(k+.5)/n
   if k%3==0:
    for z in [-3.924,-7.621]:
     zloc=elev(*cq.xy(xx,yy))-cq.z
     if zloc>z+1.01:continue
     grille(b,xx,yy-.168,z,2.304,1.726,0,.153,.054,.236,'pewter','anodized','recess')
  b.block(x,yy-.094,-.268,w,.397,.273,'pumice')
 for k in range(11):
  y=-.175+k*4.312
  cu_panels(b,123.591,y,-9.776,4.308,9.493,pi/2,prefix='greytiles')
  if k not in [0,4,7]:
   ribbon(b,123.766,y,-4.568,3.895,2.893,3,pi/2,['redglass','oxblood','redglass'],'artframe')
   grille(b,123.771,y,-8.123,3.814,1.724,pi/2,.171,.058,.189,'frame','iron','graphite')
 b.block(123.343,21.542,-9.973,.458,47.207,9.767,'base')
 b.block(123.496,21.642,-5.065,.696,48.896,.422,'pumice')
 cu_panels(b,72.013,48.251,-8.886,101.343,8.901,pi,prefix='greytiles')
 for k in range(14):
  xx=37.908+6.112*k
  ribbon(b,xx,48.37,-3.565,4.376,2.538,4,pi,['cu_glass','cu_dark','eggblue'],'artframe')
 cu(b,'东翼窗墙与南端半地下层','顺坡收合台基，半地下层分出采光窗和金属百叶',g)
 b=Mesh()
 # Continuous roof canopy: three openings for the louvred skylight, exposed colonnade, and drum.
 pg=box(-113.672,-4.271,122.999,47.822)
 # The north end is open only as far as the long street beam.
 pg=pg-box(-114.03,-.211,-93.451,48)
 carves=[box(2.66,-2.41,18.929,3.681),box(2.62,6.897,31.429,14.315),box(5.057,12.271,41.533,25.371),box(25.081,-.441,41.426,6.01)]
 carve=lens_oval(.384)
 pg=pg-unary_union(carves+[carve])
 pg=pg-(box(-93.653,24.03,-24.11,48.03)-club.buffer(.216,join_style='mitre'))
 # Raise a parapet just around the cut. Close the soffit and use shallow seams beneath it.
 b.extrude(pg,16.543,.772,'pumice','tin')
 b.extrude(pg-(pg.buffer(-.367,join_style='mitre')),17.28,1.016,'pumice','silver')
 cu_panels(b,4.717,-4.268,16.533,236.617,1.774,dt=1,unit=(2.121,.597))
 b.block(4.663,-4.139,18.296,236.757,.393,.049,'aluframe')
 for x in np.arange(-25.346,48.199,1.707):
  seg=LineString([(x,-4.24),(x,30.251)]).intersection(pg)
  for ln in lines(seg):b.beam((*ln.coords[0],16.539),(*ln.coords[-1],16.539),.018,'curvegrey',.013)
 for y in np.arange(-3.779,22.691,1.411):
  seg=LineString([(-24.057,y),(47.851,y)]).intersection(pg)
  for ln in lines(seg):b.beam((*ln.coords[0],16.54),(*ln.coords[-1],16.54),.019,'curvegrey',.012)
 cu(b,'长风檐和三组采光口','让挑檐与树柱环梁相交，扣出采光口和橘色圆鼓的净空',g)
 b=Mesh()
 for i in range(20):
  x=2.974+i*.827
  b.block(x,.665,17.364,.163,6.331,.438,'anodized')
  b.block(x,.665,17.802,.233,6.34,.051,'palealum')
 for x in [5.95,14.364,22.62,30.875,39.126]:
  # Align girders to the elevated colonnade so no column stops in open air.
  b.beam((x,-3.073,16.998),(x,17.995 if x<31 else 27.361,16.998),.735,'anodized',.871)
 for x in np.arange(4.821,32.662,5.833):
  p=LineString([(x,6.747),(x,30.731)])-carve.buffer(-.595)
  if p.is_empty:continue
  for l in lines(p):b.beam((*l.coords[0],17.093),(*l.coords[-1],17.093),.338,'pumice',.826)
 for x in [28.615,33.09,37.565]:b.block(x,2.754,17.013,.231,6.838,.748,'pumice')
 # Silver ribbed barrel roof above the large hall and two lower skylights.
 for x0,x1,y0,y1,h in [(91.612,122.214,1.018,45.712,1.283),(54.431,89.053,4.839,17.093,.713),(56.682,89.018,30.246,45.601,.724),(-52.987,-23.675,8.617,22.838,.409)]:
  xc=(x0+x1)*.5;yc=(y0+y1)*.5
  b.block(xc,yc,17.232,x1-x0+.429,y1-y0+.422,.327,'anodized')
  for lo,hi,side in [(x0,xc,1),(xc,x1,-1)]:
   for y in np.arange(y0,y1,.467):
    p=(lo,y,17.526+(h if side<0 else 0))
    q=(hi,y,17.526+(h if side>0 else 0))
    b.beam(p,q,.469,'tin',.093)
    b.beam((p[0],p[1],p[2]+.067),(q[0],q[1],q[2]+.067),.049,'anodized',.073)
   for yy in [y0,y1]:
    b.poly([(lo,yy,17.473),(hi,yy,17.473),(hi if side==1 else lo,yy,17.537+h)],'pumice')
  b.block(xc,yc,17.493+h,.441,y1-y0+.426,.137,'aluframe')
 for xx,yy,n in [(77.841,23.93,5),(60.706,21.389,4),(-15.735,34.15,4),(-105.404,28.78,3)]:
  if xx<-100:continue
  vents(b,xx,yy,17.322,n)
 cu(b,'遮阳格栅与礼堂压型板','格栅下面留出透光缝，行政翼与礼堂按各自坡向排金属立缝',g,True)


def culture():
 culture_palette()
 cu_plinth();cu_north();cu_tree();cu_hall();cu_red();cu_south()
 from mingde import forecourt
 forecourt()

