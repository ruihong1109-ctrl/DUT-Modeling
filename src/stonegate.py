"""Lingshui • stone wall. Six raised characters, real joints, a cobble slope,
rising steps and an interlocking shell pattern cut at the pavement's limits."""
from paving import *
from innovation import gate,innovation
from pointlibrary import SourceSet
from mathutils import Quaternion
import season,soil
gp=AXIS+'/南门 · 校名石'
GATE_REF='https://www.dlut.edu.cn/xxgk/lrld/dldx.htm'
W=20.368
rl=10.184
def send(b,name,note,bevel=0,details=None,n=5):
 ob=gate.put(b,name,gp,bevel=bevel,info=details or {'参考':GATE_REF,'位置':'南门校名石广场'})
 rec.take(note,n);return ob
def colours():
 if 'graniteDUT0'in mats:return
 for i,c in enumerate('d9d4cc ddd9d3 dcd9d1 d6d3cf dbd8ce dedad6 d7d5d2 d9d6d3 d9d5cc ddd9d2'.split()):
  m=material('graniteDUT'+str(i),c,.398,.054,0,.112,2.16,.0028)
  nt=m.node_tree;n=nt.nodes;wire=nt.links.new;main=n.get('Principled BSDF')
  no=n.new('ShaderNodeTexNoise');no.location=(-672,-219);no.inputs['Scale'].default_value=248
  no.inputs['Roughness'].default_value=.751;no.inputs['Detail'].default_value=3.662
  wire(n.get('Texture Coordinate').outputs['Object'],no.inputs[0])
  ramp=n.new('ShaderNodeValToRGB');ramp.location=(-421,-421);ramp.color_ramp.interpolation='EASE'
  for j,(u,v) in enumerate([(.292,.061),(.411,.972),(.621,1.048),(.717,1.41)]):
   e=ramp.color_ramp.elements[j]if j<2 else ramp.color_ramp.elements.new(u)
   e.position=u;e.color=(v,v,v,1)
  wire(no.outputs[0],ramp.inputs[0])
  mix=n.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.location=(-112,111);mix.inputs[0].default_value=.821
  wire(main.inputs['Base Color'].links[0].from_socket,mix.inputs[1]);wire(ramp.outputs[0],mix.inputs[2])
  main.location=(194,0);n.get('Material Output').location=(538,0)
  wire(mix.outputs[0],main.inputs['Base Color'])
  bump=n.new('ShaderNodeBump');bump.location=(-78,-251)
  bump.inputs['Strength'].default_value=.384;bump.inputs['Distance'].default_value=.000747
  wire(main.inputs['Normal'].links[0].from_socket,bump.inputs['Normal'])
  wire(no.outputs[0],bump.inputs['Height']);wire(bump.outputs[0],main.inputs['Normal'])
 for i,c in enumerate('dac8ac cabdaa d7c9b6 b8aea2 a59d8d b8a18e b3aba0 cbbb9e d0bfa7 8c887f c4baaa d6ccb8 ccb59b c9b8a2 d6c8bd b7a997 b5aa95 837b6f bbaa95 ad9882 e2d3be bfac96 e2d1b7 847971 ada28e'.split()):
  material('southPebble'+str(i),c,.589,.028,0,.435,29.426,.0017)
 material('southMetal','57372f',.324,.696,0,.204,4.746,.00084)
 material('southPlinth','6e615e',.594,.034,0,.263,22.91,.00081)
 material('southSand','89776a',.743,.006,0,.415,13.32,.016)
 material('southMesh','2c4147',.314,.234)
def wall():
 b=Mesh()
 rec.chapter('南门的六个字','LINGSHUI   /   SOUTH GATE',gate.xyz(0,0,1.788),37.5,19,-124,71,15,.238)
 b.block(0,.596,-.867,W+.092,1.496,1.933,'concrete')
 b.block(0,.542,.969,W-.276,1.028,1.97,'southPlinth')
 b.block(0,.535,1.488,W-.056,.996,1.467,'jointlight')
 b.block(0,.541,1.373,W-.137,.982,.085,'inset')
 send(b,'校名墙 · 台身','把基座埋入地面，留出深灰色勒脚和石材接缝',.009)
 b=Mesh()
 for i in range(15):
  x=(i-7)*W/15
  b.block(x,.537,1.445,W/15-.004,1.097,1.544,'graniteDUT'+str((i*7+3)%10))
 send(b,'校名墙 · 浅麻面板','按照片比例等分浅色花岗岩，细磨每个外露边缘',.0054)
 # Width, height and baseline of the six characters differ. Preserve the actual strokes.
 cut=[84,119,155,189,220,253,284]
 g=wordmark()
 assert g is not None
 for j,(letter,x,w,h,z)in enumerate(zip('大连理工大学',[-6.502,-3.853,-1.289,1.342,3.924,6.589],[1.143,1.089,1.061,.767,1.142,1.046],[1.209,1.361,1.039,.49,1.221,1.327],[2.187,2.231,2.212,2.094,2.179,2.208])):
  b=Mesh();shape=g.intersection(box(cut[j],-52,cut[j+1],2))
  lettermesh(b,shape,x,-.011,z,w,h,'southMetal',.071)
  gate.put(b,letter+' · 南门题字 '+str(j+1),gp+'/铜字',bevel=.0045,info={'轮廓':'大连理工大学官网校名标识','字高估计':h,'单字':letter,'定位':'南门'})
  rec.take('安装金属字「'+letter+'」，按字形调整中线和字距',3)
def fanfield(b):
 rng=Random(73269)
 pitch=1.544
 R=pitch/sqrt(2)
 dy=pitch/2
 left,right=-15.44,15.44
 low,high=-7.094,-5.082
 split=[-9.264,-4.632,0,4.632,9.264]
 zone=box(left,low,right,high)-unary_union([box(x-.103,low-.05,x+.103,high+.05) for x in split])
 shapely.prepare(zone)
 b.block(0,(low+high)/2,-.207,right-left,high-low,.273,'jointgrey')
 cnt=0
 # Successive circle arcs meet the prior row tangentially at the centre of each valley.
 def half_angle(t):
  if t>=sqrt(2-sqrt(2)):return asin(min(1,sqrt(.5)/t))
  return pi*.25+asin(t*.5)
 for k in range(-2,4):
  for i in range(-11,12):
   u=pitch*(i+(k%2)*.5);v=low+dy*k
   if u+dy<left or u-dy>right or v>high or v+R<low:continue
   for band,(a,c) in enumerate(zip([.001,.121,.232,.352,.463,.564,.673,.76536686473,.848,.919],[.121,.232,.352,.463,.564,.673,.76536686473,.848,.919,1.])):
    m=half_angle((a+c)*.5);n=max(2,round(m*(a+c)*R/.131))
    t1=half_angle(a);t2=half_angle(c)
    off=.454 if band%2 else 0
    for h in range(-1 if off else 0,n):
     j1=max(-1,(h+off)*2/n-1);j2=min(1,(h+off+1)*2/n-1)
     def p(t,k):return u+R*t*sin(k),v+R*t*cos(k)
     base=[p(a,j2*t1),p(c,j2*t2),p(c,j1*t2),p(a,j1*t1)]
     pg=Polygon(base)
     if not zone.intersects(pg):continue
     pg=pg.buffer(-.00292,join_style=2)
     if not zone.covers(pg):pg=pg.intersection(zone)
     if pg.is_empty or pg.area<.0002:continue
     color=('grainrose'if band>=8 else 'graincream')+str(rng.randrange(6))
     z=.083+rng.uniform(-.000614,.000611)
     b.extrude(pg,z-.057,.057,color)
     cnt+=1
 for x in split:
  for j in range(5):paver(b,x,low+(j+.5)*(high-low)/5,.083,.205,(high-low)/5,'graindark'+str(rng.randrange(6)),.005,.003,.052,2)
 return cnt
def tiling():
 rec.chapter('南门广场的铺装','FAN PAVING',gate.xyz(0,-4.843,.244),12.44,48,-118,56,8,.22)
 b=Mesh();cnt=fanfield(b)
 send(b,'广场 · 扇形抱鼓砖','按相邻圆弧的交线切砖，拼出 '+str(cnt)+' 块扇形花纹石砖',0,{'弧砖块数':cnt,'接缝米':.00584})
 b=Mesh()
 zone=box(-15.44,-5.082,15.44,1.321)-box(-10.336,-2.982,10.336,1.821)
 tessellate(b,zone,.083,.386,.35,'grainlight',center=(0,-5.082),detail=2,pitch=.00453)
 b.block(0,-7.103,-.152,30.83,.226,.193,'concrete')
 for j in range(36):paver(b,(j-17.5)*.858,-7.167,.082,.858,.147,'grainlight2',.008,.006,.147,2)
 send(b,'广场 · 灰麻方砖和侧石','依次补齐灰色方砖、切角和靠车道的压边石')
 b=Mesh()
 b.block(0,-2.743,-.092,20.746,.982,.304,'jointgrey')
 for j in range(39):
  x=(j-19)*.531
  b.block(x,-3.122,.056,.524,.159,.167,'graincream'+str((j+3)%6))
  for k in range(3):
   paver(b,x,-3.043+k*.286,.234,.531,.286,'grainwarm'+str((j+4*k)%6),.005,.004,.077,2)
 for side in [-1,1]:
  b.block(side*11.353,-2.782,-.067,2.124,.922,.294,'jointgrey')
  for j in range(4):
   x=side*(10.3545+(j+.5)*.525)
   for k in range(3):
    paver(b,x,-3.043+k*.286,.231,.525,.286,'grainwarm'+str((j+2*k)%6),.007,.004,.068,2)
 send(b,'广场 · 台基踏面','逐块垫高临近卵石的一级踏步，保留连续落脚面',.0023)

def stones():
 # Boundary positions refer to the mortar under the embedded stones.
 low=.189;high=1.078
 outer=[(-12.461,-2.349),(12.461,-2.349),(12.461,2.494),(-12.461,2.494)]
 inner=[(-10.135,-.217),(10.135,-.217),(10.135,1.282),(-10.135,1.282)]
 b=Mesh()
 b.extrude(outer,-.528,.717,'southSand')
 for k in range(4):
  b.poly([(*outer[k-1],low),(*outer[k],low),(*inner[k],high),(*inner[k-1],high)],'southSand')
 b.poly([(*p,high)for p in inner],'southSand')
 send(b,'校名墙 · 斜台','填实墙下的四面缓坡，坡底与花岗石台阶相接')
 # All pebbles are set into this surface. A disk packing on each graded plane
 # leaves a small grout gap. Large stones occupy the toe, small infill last.
 from cobblework import inlay
 rng=Random(6944747)
 total=0
 for k in (1,0,2,3):
  a,b0,c,d=outer[k-1],outer[k],inner[k],inner[k-1]
  yaw=atan2(b0[1]-a[1],b0[0]-a[0]);L=dist(a,b0)
  q=Frame(*a,low,yaw)
  u1,v1=q.inv(*d);u2,v2=q.inv(*c)
  h=hypot(v1,high-low);pitch=atan2(high-low,v1)
  diff_left=sqrt(1+(u1/h)**2);diff_right=sqrt(1+((L-u2)/h)**2)
  cells=defaultdict(list);items=[]
  S=.209;maxr=.097
  size=(u2-u1+L)*.5*h
  for j,(rad,rep) in enumerate([(.081,26),(.061,37),(.047,69),(.033,110),(.022,209),(.015,231)]):
   for i in range(int(size*rep)):
    z=rng.uniform(.0,1)
    r=rad*rng.uniform(.792,1.156)*(1.07-.17*z)
    v=z*h
    if v<r+.001 or v>h-r-.001:continue
    dl=z*u1+diff_left*(r+.0015)
    dr=L+z*(u2-L)-diff_right*(r+.0015)
    if dr<=dl:continue
    u=rng.uniform(dl,dr)
    key=(int(u/S),int(v/S))
    rmax=min(.102,maxr)
    ok=True
    for ix in range(int((u-r-rmax)/S),int((u+r+rmax)/S)+1):
     for iy in range(int((v-r-rmax)/S),int((v+r+rmax)/S)+1):
      if any((uu-u)**2+(vv-v)**2<(.946*(rr+r)+.001)**2 for uu,vv,rr in cells.get((ix,iy),[])):
       ok=False;break
     if not ok:break
    if ok:
     cells[key].append((u,v,r))
     items.append(((u,v,rng.uniform(.036,.187)*r),rng.randrange(25),rng.uniform(-pi,pi),(r,r,r)))
  sites=[(u,v,size[0]) for (u,v,t),i,a,size in items]
  cob=Mesh();ordinal=inlay(sites,L,h,u1,u2,3749+k,cob)
  q=Frame(*gate.xyz(*a,low),gate.a+yaw)
  ob=q.put(cob,'校名墙 · '+'西南东北'[k]+'侧卵石',gp+'/卵石坡',info={'颗数':ordinal,'说明':'按卵石半径加权划分坡面。每块石头独立收角、磨圆、埋入灰浆。'})
  ob.rotation_euler.x=pitch
  rec.take('在'+'西南东北'[k]+'坡由大到小嵌入 '+str(len(items))+' 颗卵石',4)
  total+=len(items)
 print('COBBLES',total,flush=True)
def stonegate():
 colours()
 wall();tiling();stones()
 exclude(gate,box(-20,-7.26,20,15.42))

