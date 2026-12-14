"""夏至 | an Oriental scarlet settled on the near edge of a lotus seed head.
Everything between rest() and settle() is expressed in mm. Body length 42 mm,
hindwing length about 32 mm. The tiny closed tubes are real wing veins, not cards.
The wetland species is a visual allusion, not a campus biological survey.
"""
from botany import *
from motion import action
from magnolia import basis
ORIGIN=(.46,.534,.568)
AXIS=(.17,-.214,.961)
head0=Vector((-5.91,0.,5.79))
def red(t):return '红蜻 · '+t
def silk(palette,opacity):
 m=material(red(palette[0]),palette[1],.116,.13)
 nt=m.node_tree;nodes=nt.nodes;wire=nt.links.new
 p=nodes.get('Principled BSDF');o=nodes.get('Material Output')
 if 'Thin Film Thickness' in p.inputs:
  p.inputs['Thin Film Thickness'].default_value=422.
  p.inputs['Thin Film IOR'].default_value=1.469
 p.inputs['Coat Weight'].default_value=.52;p.inputs['Coat Roughness'].default_value=.063
 tr=nodes.new('ShaderNodeBsdfTransparent');tr.location=(4,431)
 tr.inputs['Color'].default_value=(.962,.975,.969,1.)
 grazing=nodes.new('ShaderNodeFresnel');grazing.location=(-451,636)
 grazing.inputs[0].default_value=1.47
 a=nodes.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.location=(-113,650)
 a.inputs[1].default_value=.68;a.inputs[2].default_value=opacity
 wire(grazing.outputs[0],a.inputs[0])
 mix=nodes.new('ShaderNodeMixShader');mix.location=(409,286)
 wire(tr.outputs[0],mix.inputs[1]);wire(p.outputs[0],mix.inputs[2]);wire(a.outputs[0],mix.inputs[0])
 o.location=(742,220);wire(mix.outputs[0],o.inputs[0])
def toolkit():
 if red('锦') in mats:return
 for t,col in [('锦','c72519'),('甲','d92f13'),('暗棱','5c1217'),('绯','c32016'),('橙','d95312'),('浅棱','ffb966'),('触须','4a2821'),('腿','713221'),('翅脉','56342d'),('浅脉','a77046'),('翅痣','d29743'),('眼底','5c1b1a'),('眼','94181c'),('红裙','b11513'),('金毡','e98732'),('毛','f9c577'),('红绒','d14827'),('额','cc3c32')]:
  eye=t in ('眼底','眼','额')
  m=material(red(t),col,.126 if eye else .342 if t not in ('翅脉','浅脉') else .288,.053,.0,.113 if eye else .19,17913 if eye else 3581,.0000049 if eye else .0000134)
  p=m.node_tree.nodes.get('Principled BSDF')
  p.inputs['Coat Weight'].default_value=.312 if eye else .112
  p.inputs['Coat Roughness'].default_value=.049 if eye else .144
 silk(('薄翼','d4e6d4'),.016);silk(('浅琥珀','e8a445'),.243)
def oval(b,p,w,d,h,m,res=24,sgn=0):
 i=len(b.v);b.sphere(*p,w,d,h,red(m),res,res//2)
 if sgn:
  c,s=cos(sgn),sin(sgn)
  for k in range(i,len(b.v)):
   x,y,z=b.v[k]
   b.v[k]=(x,p[1]+(y-p[1])*c-(z-p[2])*s,p[2]+(z-p[2])*c+(y-p[1])*s)
def rest(b,r):
 b.targets=[]
 oval(b,(-.82,0.,5.161),4.114,2.961,3.124,'红裙',32)
 oval(b,(-2.781,0.,5.419),1.974,2.816,2.566,'锦',24)
 oval(b,(1.134,0.,5.916),2.525,2.412,2.016,'甲',24)
 for h in (-1,1):
  oval(b,(-.317,h*2.016,4.781),2.777,1.032,1.637,'锦',23,.326*h)
  oval(b,(1.66,2.026*h,6.751),1.134,.711,.988,'绯',19)
  for k in range(3):
   x=k*1.224-2.597
   pts=[(x+.258,2.113*h,3.362),(x,2.846*h,4.327),(x+.165,2.924*h,5.149),(x+.91,2.561*h,6.378)]
   strand(b,pts,[.053,.083,.097,.066],red('暗棱'),6)
   strand(b,[(u+.108,y,z)for u,y,z in pts],[.023,.049,.047,.038],red('橙'),5)
  for k in range(3):
   x0=-2.43+1.202*k
   oval(b,(x0,h*(2.327-.104*k),3.649),.74,.47,.63,'腿',16)
   # Paired femora, tibiae, three short tarsal segments and the hooks.
   a0=(x0,h*(2.184-.104*k),3.56)
   v0=(x0+(-2.93,-.869,1.068)[k],h*(2.899+.582*k),4.237+.31*k)
   t=((-7.21,-3.16,2.725)[k],h*(2.714+1.497*k),(.507,.473,.796)[k])
   toe=Vector(t)+Vector((-1.561+.347*k,(.81-.51*k)*h,-t[2]))
   # Move out of a depression onto a seed rim where the tibia is short.
   support=[toe+Vector((.386*ii,.386*jj,0)) for ii in range(-4,5)for jj in range(-4,5)]
   toe=max(support,key=lambda v:b.contact(v)-1.017*(v-toe).length)
   toe.z=b.contact(toe)+.017
   b.targets.append([round(v,5) for v in toe])
   t=(t[0],t[1],max(toe.z+t[2],b.contact(t)+.253))
   x1=mid(t,toe,.396);x2=mid(t,toe,.726)
   path=[a0,mid(a0,v0,.561),v0,mid(v0,t,.41),t,x1,x2,toe]
   rad=[.244,.238,.206,.151,.135,.114,.091,.066]
   # Project each tarsal joint up if a developing seed touches the segment.
   path=list(map(Vector,path))
   for idx in (6,5,4,3):
    p1,p2=path[idx],path[idx+1]
    for f in (0.,.31,.619,.871):
     u=p1.lerp(p2,f);hmin=b.contact(u)+.61*rad[idx]
     if u.z<hmin:p1.z+=min(.643,(hmin-u.z)/(1.-f))
   strand(b,path,rad,red('腿'),10)
   for j in range(10):
    xyz=Vector(mid(v0,t,.043+.091*j))
    b.tube(xyz,xyz+Vector((-.38,.18*h,.29)),.051,red('触须'),5,.008)
   for ij in (-1,1):
    p=tuple(toe+Vector((.221,.097*ij,.056)))
    b.tube(p,toe+Vector((-.186,.163*ij,-.198)),.077,red('触须'),6,.012)
   oval(b,v0,.253,.216,.238,'暗棱',12)
 for j in range(188):
  t=r.uniform(.101,pi-.053);a=r.uniform(0,tau)
  v=Vector((cos(a)*cos(t),sin(a)*cos(t),sin(t))).normalized()
  ep=Vector((-.82,0.,5.161))+Vector((4.114*v.x,2.961*v.y,3.124*v.z))
  b.tube(ep-.041*v,ep+r.uniform(.21,.43)*v+Vector((.186,.0,0)),.028,red('毛' if j%5==1 else '红绒'),4,.0023)
 strand(b,[(-4.172,0,7.),(-3.194,0,7.76),(-1.946,0,8.16),(-.696,0,8.306),(1.196,0,7.976),(2.861,0,7.662)],[.13,.16,.216,.223,.188,.097],red('橙'),8)
 # Ten tapered sections of abdomen. The dark median stripe narrows distally.
 vec=Vector((.969,0.,.247)).normalized()
 unit=Vector((0.,1.,0.))
 high=vec.cross(unit)
 base=Vector((1.546,0.,5.731))
 sizes=[1.624,1.831,1.91,1.964,2.079,2.206,2.13,1.888,1.497,1.092,.612]
 steps=[1.862,2.215,3.84,3.379,3.34,3.312,3.567,3.186,2.418,1.267]
 def curve(u):return base+vec*u+high*(.079*u-.00196*u**2)
 at=0.
 for k,delta in enumerate(steps):
  n=32;start=len(b.v)
  for j,(t,scale)in enumerate([(-.032,.919),(.016,.963),(.104,1.03),(.604,1.018),(.964,.991),(1.,.937)]):
   p=curve(at+t*delta);rad=(sizes[k]+(sizes[k+1]-sizes[k])*t)*scale
   for i in range(n):
    phi=tau*(i-.5)/n
    v=p+rad*(unit*sin(phi)+high*cos(phi)*(.916 if k<3 else .686))
    b.v.append(tuple(v))
    if j:
     a=start+(j-1)*n+i;c=start+(j-1)*n+(i+1)%n
     mat='暗棱' if i==0 and k<9 or j==1 else ('红裙' if i>9 and i<23 else ('橙' if k==9 else '绯' if k not in (3,5,8) else '甲'))
     b.face((a,a+n,c+n,c),red(mat),True)
  at+=delta
  if k==9:b.face(range(len(b.v)-1,len(b.v)-n-1,-1),red('橙'))
 tip=curve(at)
 for sigma in (-1,1):
  b.tube(tip+sigma*.248*unit,tip+1.864*vec+.361*unit*sigma+.196*high,.394,red('橙'),12,.096)
def face(b,r):
 oval(b,(-5.349,0.,5.64),1.294,2.283,2.105,'暗棱',26)
 oval(b,(-6.656,0.,5.937),1.765,2.113,1.914,'绯',32)
 for h in (-1,1):
  oval(b,(-6.484,1.626*h,5.873),2.166,1.983,2.408,'眼',42,.192*h)
  oval(b,(-7.073,1.537*h,4.726),1.513,1.737,1.307,'眼底',25)
  oval(b,(-7.766,.592*h,6.749),.621,.561,.608,'额',17)
  oval(b,(-7.922,.791*h,4.707),.671,.612,.671,'锦',20)
  pts=[(-7.,.49*h,6.93),(-7.54,.737*h,7.407),(-7.946,.966*h,7.996),(-8.311,1.255*h,8.313)]
  strand(b,pts,[.103,.089,.036,.019],red('触须'),7)
  for i in range(19):
   q=(-8.717+r.uniform(-.12,.032),h*r.uniform(.172,.839),4.572+r.uniform(-.259,.147))
   b.tube(q,(q[0]-.309,q[1],q[2]-.138),.026,red('毛'),5,.003)
 oval(b,(-8.316,0.,5.413),.926,1.795,1.234,'额',24)
 oval(b,(-8.784,0.,4.731),.473,1.122,.477,'眼底',20)
 oval(b,(-8.016,0.,6.638),.723,1.136,.856,'锦',24)
 for k in range(3):
  oval(b,(-7.674-.167*(k==1),.351*(k-1),7.571+.067*(k==1)),.134,.134,.124,'触须',12)


def wing(b,r,side,back):
 span=31.893 if back else 33.542
 org=Vector((2.176 if back else -.722,1.637*side,7.562 if back else 7.996))
 # The main spars and the corrugations share the same surface.
 def surf(u,v):
  if back:
   width=(1.23+8.213*(1.-exp(-u*25.5))-.102*u-1.871*sin(1.576*u))*(max(0.,1-u**4)**.434)
   x=1.862*u+.293*sin(pi*u)+width*v-.642
  else:
   width=(1.761+5.614*(1.-exp(-u*4.78)))*(max(0.,1.-u**4)**.41)
   x=.62-.873*u-width*(1.-v)
  y=span*u-(.66 if back else .326)*sin(v*pi)*sin(u*pi)**2
  z=.416*sin(pi*u)+(.046 if back else .098)*y+(.492*cos(v*pi*3.61)+.152*sin(v*29.))*sin(u*pi)*.417+.17*(.61-v)
  return tuple(org+Vector((x,y*side,z)))
 def vein(path,rd,colour='翅脉',n=4):
  pts=[surf(*p)for p in path]
  strand(b,pts,[rd*(1.-.416*i/(len(pts)-1)) for i in range(len(pts))],red(colour),n)
 columns=[0,.069,.153,.294,.478,.636,.786,.9,1.]
 # Spread panels and cut a small, long, pigmented pterostigma on each wing.
 part=58
 for a in range(part):
  u=a/part;u1=(a+1)/part
  for j,(v,v1)in enumerate(zip(columns,columns[1:])):
   m='浅琥珀' if u<.148 and back and j>1 else '薄翼'
   if .811<u<.914 and j in (0,1):m='翅痣'
   p=[surf(u,v),surf(u1,v),surf(u1,v1),surf(u,v1)]
   b.poly(p[::-1] if side>0 else p,red(m),True)
 for k,rad in enumerate([.071,.043,.027,.049,.037,.024,.027,.021,.036]):
  vein([(u,columns[k])for u in np.linspace(0,1.,44)],rad,'浅脉' if k in (0,2,5)else '翅脉',5)
 for k in range(len(columns)-1):
  v=columns[k];v1=columns[k+1]
  n=(27,34,31,32,42,37,34,36)[k]
  ins=1 if k in (0,1) else (2 if k in (2,7) else 3)
  def lattice(i,j):
   u=.014+.962*(i+.225*(j%2)+.089*sin(13.73*i+.714*j))/n
   t=(j+(r.uniform(-.139,.139) if j>0 and j<ins else 0.))/ins
   return u,v+(v1-v)*t
  arr=[[lattice(i,j)for j in range(ins+1)] for i in range(n+1)]
  for j in range(1,ins):
   vein([arr[i][j]for i in range(n+1)],.0126,'浅脉' if j%2 else '翅脉',3)
  for i in range(n+1):
   vein(arr[i],.0144 if k>1 else .0187,'翅脉' if k%2 else '浅脉',3)
 vein([(.047,.447),(.115,.609),(.193,.653),(.319,.612),(.441,.534),(.647,.509),(.738,.634),(.941,.771)],.047,'翅脉',6)
 for t in (.428,.817,.914):
  vein([(t,.0),(t+.002,.083),(t+.013,.152)],.061,'翅脉',5)
 oval(b,tuple(org),.674,.661,.53,'金毡',16)
 return org
def attach(group,q,calyx,v0):
 # The contact plane is tangent to the centre of the pod. Ray-cast each
 # tarsus separately so that a seed under it supports the weight properly.
 from mathutils.bvhtree import BVHTree
 toolkit()
 x,y,z=basis(AXIS,.311);p=Vector(ORIGIN)+z*.02163-x*.00549-y*.00624
 def xyz(v):return p+.001*(x*v[0]+y*v[1]+z*v[2])
 def basisxyz(v):return tuple((v-p).dot(k)*1000. for k in (x,y,z))
 top=BVHTree.FromPolygons([basisxyz(Vector(v))for v in calyx.v[v0:]],[tuple(j-v0 for j in k) for k in calyx.f if min(k)>=v0])
 def contact(v):
  loc,n,ix,d=top.ray_cast((v[0],v[1],7.),(0,0,-1.),17.2)
  assert loc is not None
  return loc.z
 r=Random(132751)
 ct=q.xyz(*xyz((7.,0.,7.)))
 rec.chapter('荷塘 · 红蜻','SCARLET SKIMMER',ct,.123,21,-132.,31,5,.086)
 def settle(mesh,name,notes=None,motion=None):
  vs=mesh.v
  mesh.v=[tuple(xyz(v))for v in vs]
  ob=q.put(mesh,red(name),group,info=notes)
  if motion:
   label,fn,angles=motion
   ob.shape_key_add(name='停栖',from_mix=False)
   ks=[]
   for j,sign in enumerate([1,-1]):
    key=ob.shape_key_add(name=label+(' ＋' if j==0 else ' －'),from_mix=False)
    arr=np.array([tuple(xyz(fn(Vector(v),sign)))for v in vs],dtype=np.float32)
    key.data.foreach_set('co',arr.ravel())
    ks.append(key)
   for t,ang in angles:
    for j,key in enumerate(ks):
     key.value=max(0.,ang*(1 if j==0 else -1))
     key.keyframe_insert('value',frame=t)
   action(ob.data.shape_keys,red(name)+' · '+label,'BEZIER',True)
   for k in ks:k.value=0.
  return ob
 b=Mesh()
 b.contact=contact
 rest(b,r)
 body=settle(b,'胸腹与六足',{'体长 mm':42.,'参考':'https://www.science.nus.edu.sg/wp-content/uploads/sites/11/2024/02/fauna_native_garden_hortpark.pdf#page=129','附注':'按红蜻外观作的自然小景，种类与停留位置为艺术推测。','足端承点':str(b.targets)})
 print('SCARLET tarsal contact',b.targets,flush=True)
 rec.take('循莲蓬表面投射六处足端，再连成腹节、钩爪和刚毛',6)
 b=Mesh();face(b,r)
 def turn(v,h):
  return head0+Matrix.Rotation(radians(9.*h),3,'Z')@(v-head0)
 settle(b,'复眼与触角',motion=('环顾',turn,[(1,0),(26,0),(35,-.76),(48,-.745),(71,-.63),(77,.641),(89,.58),(116,.57),(129,0),(179,0),(212,0)]))
 rec.take('分层搭出红色复眼、触角、额和口部',6)
 for j in range(2):
  for hand in [-1,1]:
   b=Mesh();org=wing(b,r,hand,j)
   def flex(v,h):
    return org+Matrix.Rotation(radians(h*hand*(3.141 if j else 3.867)),3,'X')@(v-org)
   d=j*1.413+(.0 if hand==1 else 1.285)
   vals=[(1.,0.),(14+d,.071),(24+d,.122),(28+d,-.174),(35+d,.032),(44+d,.074),(54+d,.042),(63+d,.634),(68+d,-.428),(75+d,.196),(84+d,-.047),(100+d,.028),(131+d,.13),(151+d,.023),(170+d,.081),(191+d,.013),(212.,0.)]
   settle(b,('左' if hand<0 else '右')+('后翅' if j else '前翅'),{'翅长 mm':31.893 if j else 33.542},('翅振',flex,vals))
  rec.take('铺开透明'+('后'if j else'前')+'翅，沿翅脉和翅痣收边',6,j==1,j==1)

