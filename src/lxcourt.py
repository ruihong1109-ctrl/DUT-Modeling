"""The forecourt from the winter oblique and spring low viewpoint.
The two side embankments are separate, editable surface patches. Heights are
computed once on a bilinear grid and sampled on the drawn triangle for roots.
"""
from lxstairs import *
from shapely.geometry import MultiPolygon
import arbor,soil,deodar,malus
from groundscatter import Spacing
from botany import Variants
import groundscatter
G2=G+'/东广场'
daylight='https://dutdice.dlut.edu.cn/en/index.htm'
ledge=-118.281
low=-.349;riser=.14
turf=low+.069
horizon=-195.91
def dye():
 coating()
 if '图书馆 · 早春草'in mats:return
 for key,c,a in [('图书馆 · 早春草','65873a',.164),('图书馆 · 深草','416d2e',.152),('图书馆 · 夏草','709548',.221),('图书馆 · 坡草','547439',.251),('图书馆 · 绿池','678b36',.322),('图书馆 · 树穴','493424',.184)]:
  m=material(key,c,.844,.024,.0,.619,6.041,.0112)
  no=next(n for n in m.node_tree.nodes if n.type=='TEX_NOISE')
  no.inputs['Detail'].default_value=5.491;no.inputs['Roughness'].default_value=.735
  # Soil value varies on both the foot and the ten-foot scale.
  nt=m.node_tree;n=nt.nodes;wire=nt.links.new
  a0=n.get('Principled BSDF');a0.inputs['Specular IOR Level'].default_value=.118
  a0.inputs['Metallic'].default_value=.0
  a0.location=(522,118);n.get('Material Output').location=(813,120)
  f=a0.inputs['Base Color'].links[0].from_socket
  tex=n.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=a;tex.inputs['Detail'].default_value=4.83
  tex.inputs['Roughness'].default_value=.625;tex.location=(-685,-422)
  wire(no.inputs['Vector'].links[0].from_socket,tex.inputs['Vector'])
  ramp=n.new('ShaderNodeValToRGB');ramp.location=(-388,-409)
  for k,code in enumerate(((.435,.504,.514,1.),(1.431,1.365,1.051,1.))):
   el=ramp.color_ramp.elements[k];el.color=code;el.position=.235+k*.478
  wire(tex.outputs['Fac'],ramp.inputs[0])
  mix=n.new('ShaderNodeMixRGB');mix.location=(190,192);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.746
  wire(f,mix.inputs[1]);wire(ramp.outputs['Color'],mix.inputs[2]);wire(mix.outputs[0],a0.inputs['Base Color'])
def deck(b,n,act,source=aerial,t=6):
 ob=Q.put(b,'令希广场 · '+n,G2,info={'布置参考':source,'说明':'花木、座凳和步道尺寸由照片估测。'})
 rec.take(act,t);return ob
def sloping(b,x0,x1,y0,y1,grade,col,step=.703):
 # Compact, manifold skirt. Normalised on an upward-facing patch.
 nx=ceil((x1-x0)/step);ny=ceil((y1-y0)/step)
 dx=(x1-x0)/nx;dy=(y1-y0)/ny
 i0=len(b.v);zz=np.empty((ny+1,nx+1))
 for j in range(ny+1):
  for k in range(nx+1):
   x=x0+dx*k;y=y0+dy*j;z=grade(x,y);zz[j,k]=z
   b.v.append((x,y,z))
   if j and k:
    p=len(b.v)-1;q=p-nx-1
    b.face((q-1,q,p-1),col,True);b.face((p-1,q,p),col,True)
 verts=[i0+k for k in (list(range(nx))+[nx+j*(nx+1)for j in range(ny)]+[ny*(nx+1)+nx-k for k in range(nx)]+[(ny-j)*(nx+1)for j in range(ny)])]
 bot=min(zz.min()-.421,-.294);start=len(b.v)
 for a in verts:b.v.append((*b.v[a][:2],bot))
 for k,v in enumerate(verts):
  l=(k+1)%len(verts);b.face((v,start+k,start+l,verts[l]),'mulch')
 b.face(tuple(reversed(range(start,start+len(verts)))),'midsoil')
 def truth(x,y):
  u=(x-x0)/dx;v=(y-y0)/dy
  if u<-.0001 or u>nx+.0001 or v<-.0001 or v>ny+.0001:raise RuntimeError(('bad plant',x,y,x0,x1,y0,y1))
  i=max(0,min(nx-1,int(u)));j=max(0,min(ny-1,int(v)))
  u-=i;v-=j
  a=zz[j,i];bb=zz[j,i+1];c=zz[j+1,i];d=zz[j+1,i+1]
  return (a*(1.-u-v)+bb*u+c*v) if u+v<=1. else d*(u+v-1.)+bb*(1.-v)+c*(1.-u)
 return truth
def parterres():
 lawns=[box(-15.239,-151.299,15.239,-125.734), box(-15.239,-176.636,15.239,-154.16)]
 for d in [-1,1]:
  x=24.381*d
  lawns.extend([box(x-5.835,-151.299,x+5.835,-125.734),box(x-5.835,-176.636,x+5.835,-154.16)])
 cap=unary_union([box(-15.239,-183.329,15.239,-179.426),Point(0,-183.329).buffer(15.239,quad_segs=43).intersection(box(-15.239,horizon+.317,15.239,-183.29))])
 lawns.append(cap)
 return lawns
def pavestones():
 dye()
 rec.chapter('令希馆东广场','GARDEN AXIS',Q.xyz(0,-128.065,0),131,54,-112,44,8,.142)
 n0=count['paver'];m0=count['paver_cut']
 # Stones run across the foot of the staircase. Dark borders continue down the axis.
 b=Mesh()
 pave=box(-43.869,ledge,43.869,foot+.003)
 oc=unary_union([box(-25.292,-112.162,-1.131,-104.127),box(1.131,-112.162,25.292,-104.127)])
 def shade(i,j,x,y):
  if abs(x)>34.112:return 'grainwarm'
  if abs(abs(x)-31.403)<.61 or abs(abs(x)-15.448)<.394:return 'graindark'
  if j%24 in (0,1,21,23):return 'grainlight'
  return 'graincream' if abs(x)>15.32 else 'grainlight'
 b.extrude(pave,-.616,.462,'lxTrim')
 tessellate(b,pave-oc,groundZ,.887,.574,shade,(0,foot),0.,1,0.,'花岗石勾缝',.009,2389)
 for p in parts(oc):
  bed(b,p,groundZ+.065,'图书馆 · 夏草','阶石1',.181,.141,1)
 deck(b,'入口前石坪','缩放航拍图，依照中线把入口石坪与近处的两块绿地接起来')
 b=Mesh()
 # Three full-width granite risers and the two side approaches.
 dx=.483
 rr=Random(487)
 for j in range(3):
  y=ledge+(j-3)*dx;z=low+riser*(j+1)
  for k in range(69):
   x=(k-34)*1.044
   b.block(x,y+dx/2+.013,low-.213,1.044,dx-.026,z-low+.164,'jointgrey')
   b.block(x,y+.018,z-riser-.006,1.037,.044,riser-.043,'阶石'+str(rr.randrange(8)))
   paver(b,x,y+dx/2-.004,z,1.044,dx+.015,'阶石'+str(rr.randrange(8)),.005,.003,.059,2)
 for d in [-1,1]:
  j0=len(b.v)
  b.block(d*40.005,ledge-4.617,low-.679,7.726,9.234,.574,'lxTrim')
  pave_rect(b,d*40.005,ledge-4.617,low,7.726,9.234,'grainlight',(.873,.568),1,seed=8+d)
  for i in range(j0,len(b.v)):
   x,y,z=b.v[i];b.v[i]=(x,y,z+(groundZ-low)*max(0.,min(1.,(y-ledge+9.234)/9.234)))
  b.beam((d*36.08,ledge-9.236,low+.044),(d*36.08,ledge,groundZ+.034),.122,'阶石3',.162)
  # A continuous retaining edge joins the narrow side of the ramp to the last tread.
  r=[(ledge-9.234,low-.036),(ledge,groundZ-.037),(ledge,low-.311),(ledge-9.234,low-.311)]
  j0=len(b.v)
  for x in [36.018,36.142]:
   for y,z in r:b.v.append((d*x,y,z))
  for I in [(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]:
   b.face(tuple(j0+i for i in (I if d>0 else I[::-1])),'阶石4')
 deck(b,'草坪到广场的三级踏步','将两侧平缓的坡道带过草坪，逐块拼装中间三级踏步',daylight)
 b=Mesh()
 fields=parterres()
 court=box(-36.141,horizon,36.141,ledge-dx*3)
 def inlay(i,j,x,y):
  if 30.112<abs(x)<31.113 or j%46 in (0,1):return 'graindark'
  if 15.<abs(x)<18.66 or abs(x)>32:return 'graincream'
  return 'grainlight'
 tessellate(b,court-unary_union(fields),low,.891,.568,inlay,(0,-178.49),0,1,0,'jointgrey',.009,288)
 deck(b,'三列草坪的步道','沿中央和两翼分别铺筑石板，边角按草坪弧线裁切')
 b=Mesh()
 for i,pg in enumerate(fields):
  b.extrude(pg,turf-.198,.198,'midsoil','图书馆 · 早春草'if i!=6 else'图书馆 · 夏草')
  kerb(b,pg,turf+.028,.207,.132,'阶石2','麻面银白',.885,1)
 for d in [-1,1]:
  for j in range(5):
   x=d*32.136;y=-123.947-j*16.021
   park_lamp(b,d*35.764 if j==4 else x,y,low,4.341,.0,'lxGrip')
  for j in range(3):binpair(b,d*35.696 if j==2 else d*32.979,-123.933-j*32.042+(1.457 if j==2 else 0.),low,d*pi/2)
 deck(b,'大草坪、庭灯与垃圾桶','按冬季照片的断口安放庭灯，在尽头做弧形草坪')
 b=Mesh()
 # Drainage channels cross the edge of the path, the slots have a recessed bed.
 for i in range(72):
  x=(i-35.5)*1.013
  b.block(x,foot-1.053,groundZ-.007,1.008,.164,.014,'lxJoint')
  for j in range(11):b.block(x+(j-5)*.091,foot-1.053,groundZ+.006,.051,.142,.003,'lxDark')
  for d in [-1,1]:b.block(x,foot-1.053+d*.085,groundZ-.004,1.013,.014,.015,'lxSilver')
 for d in [-1,1]:
  for u in [-94.712,-113.116]:
   x=d*30.538
   b.block(x,u,groundZ-.004,.52,.57,.103,'lxTrim')
   b.block(x,u,groundZ+.031,.263,.266,1.194,'lxJoint')
   b.block(x,u,groundZ+1.057,.287,.296,.093,'lxRing')
   b.block(x,u,groundZ+1.169,.337,.331,.101,'lxGrip')
 deck(b,'排水箅和低位灯','在平台最低侧设置窄缝截水沟和两对低位灯',daylight)
 print('LX_COURT',count['paver']-n0,count['paver_cut']-m0,'m²',round(sum(pg.area for pg in fields)),flush=True)
 rec.take('核查回形步道和中央草坪之间的高差',7,True,True)
def greenbelt(x,y):
 u=abs(x)
 def clamp(f):return max(0.,min(1.,f))
 v=clamp((66.-u)/33.8);v=v*v*(3.-2*v)
 rise=clamp((y+86.)/13.)*clamp((-31.48-y)/11.14)
 f=rise*v
 return .088+f*(1.918+.192*sin(u*.317)+.156*cos(y*.513))+.083*sin(x*.318+1.214)*sin(y*.521)*min(1.,f*6)
def group(d):return G2+('/北花坡'if d>0 else '/南花坡')
def planting():
 dye()
 rec.chapter('图书馆东面的花坡','PLANTED EMBANKMENTS',Q.xyz(0,-55,4),131,21,-109,43,9,.229)
 r=Random(543917);sites=0
 for d in [-1,1]:
  g=group(d);wside='北' if d>0 else '南'
  b=Mesh();x1,x2=sorted([d*27.542,d*76.486])
  field=sloping(b,x1,x2,-81.391,-33.728,greenbelt,'图书馆 · 坡草')
  x1,x2=sorted([d*32.443,d*76.486])
  tongue=sloping(b,x1,x2,-90.417,-81.391,greenbelt,'图书馆 · 坡草')
  x1,x2=sorted([d*43.868,d*76.486])
  footbed=sloping(b,x1,x2,-111.337,-90.417,greenbelt,'图书馆 · 夏草')
  def check(x,y):return footbed(x,y)if y<-90.417 else tongue(x,y)if y<-81.391 else field(x,y)
  # From a head-on photograph the outer gallery is recessed behind mature cedars.
  Q.put(b,'令希 · 入口缓坡 · '+wside,g)
  rec.take('顺着'+wside+'侧挡墙给草坡放坡，先栽高大的雪松',6)
  used=Spacing()
  def put(x,y,kind,h,w,lv=1,force=False):
   nonlocal sites
   x=x*d;rc=max(.673,.292*w)
   if not force and used.conflict(x,y,rc):return
   used.record(x,y,rc)
   z=check(x,y)
   a=r.random()*tau;seed=r.randrange(781544)
   if kind=='deodar':ob=deodar.grow(*Q.xyz(x,y,z),h,w,seed,g,Q.a+a,lv,r.randrange(3))
   elif kind=='blossom':ob=malus.crabapple(Q,x,y,z,h,w,seed,a,g,max(1,lv),r.randrange(2))[1]
   else:ob=arbor.grow(*Q.xyz(x,y,z),kind,h,w,seed,g,Q.a+a,lv)
   ob['落根面']='令希 · 入口缓坡 · '+wside;sites+=1
   return ob
  for x,y,h,w in [(31.741,-46.264,9.722,6.634),(36.317,-39.147,10.563,7.151),(30.946,-63.813,8.935,6.664),
       (35.752,-55.493,9.898,7.827),(39.368,-48.365,9.74,7.451),(46.37,-39.141,9.821,6.151),
       (46.682,-61.734,10.663,8.458),(54.429,-54.442,9.687,6.628),(63.779,-45.746,11.141,8.168),
       (66.518,-56.801,12.482,6.753),(55.199,-77.416,10.807,7.526),(68.956,-35.994,9.512,6.571)]:
   put(x+r.uniform(-.741,.764),y+r.uniform(-1.179,1.243),'deodar',h*r.uniform(.885,1.132),w*r.uniform(.96,1.07),1)
  rec.take('依次调整'+wside+'侧雪松的冠幅、主干和最低层枝条',6)
  for x,y,kind,h,w in [(42,-66,'ginkgo',9.762,5.788),(39,-72,'maple',7.719,6.3),(33,-75,'deodar',8.849,6.934),
      (54,-66,'maple',7.34,6.394),(48,-79,'blossom',5.639,5.47),(54,-85,'blossom',4.381,4.294),
      (39,-85,'blossom',5.662,6.207),(44,-84,'lilac',3.441,3.824),(58,-89,'ginkgo',8.652,5.99),
      (50,-91,'blossom',4.929,4.869),(68,-85,'blossom',5.629,5.198),(65,-76,'redmaple',4.946,4.931),
      (61,-71,'ginkgo',9.047,5.689),(66,-68,'deodar',7.132,6.864),(70,-78,'plane',10.813,7.985),
      (61,-96,'maple',7.735,7.08),(51,-105,'blossom',4.701,5.521),(49,-98,'redmaple',4.381,4.981),(58,-106,'broad',8.012,6.471),
      (45,-52,'ginkgo',8.833,6.17),(42,-43,'broad',8.117,5.997),(47,-48,'lilac',4.217,4.006),
      (33,-83,'cypress',5.048,2.467),(37,-78,'ginkgo',8.571,5.198),(35,-69,'lilac',4.772,3.988),
      (45,-87,'blossom',5.446,5.219),(55,-97,'ginkgo',8.298,5.099),(63,-99,'maple',7.781,6.743),
      (42,-75,'maple',7.452,7.927),(39,-80.422,'blossom',4.736,5.837),(57,-70,'ginkgo',9.834,6.173),(51,-66,'ginkgo',8.363,5.817)]:
   put(x+r.uniform(-.525,.785),y+r.uniform(-.57,.812),kind,h*r.uniform(.933,1.116),w,min(1,int(x<60)))
  for j in range(22):put(r.uniform(28.9,57.6),r.uniform(-60.2,-36.4),'cypress',r.uniform(3.661,6.497),r.uniform(1.29,2.68),0)
  rec.take('在'+wside+'面花坡间植银杏、海棠与少量紫叶树',6)
  for x,y,w,h in [(31.051,-80.065,3.436,2.784),(30.197,-75.911,2.468,1.601),(33.784,-87.457,2.203,1.937),(36.924,-84.695,3.554,2.774),(29.163,-72.632,2.743,2.719),(30.374,-67.429,3.893,2.71),(40.339,-87.799,2.879,2.449)]:
   x*=d
   if used.conflict(x,y,w*.228):continue
   used.record(x,y,w*.339)
   hedgeball.shrub(g,Q.xyz(x,y,check(x,y)),(w,w*.989,h),'青',int(x)%3,1,r.random()*tau)
  for j in range(188):
   y=r.uniform(-88.4,-40.5)
   x=r.uniform(34.457 if y<-81 else 28.768,60.414)*d
   w=r.uniform(.927,2.461);h=w*r.uniform(.488,.813)
   if used.conflict(x,y,w*.294):continue
   used.record(x,y,w*.29)
   kind=r.choice(['青','暖','青','青'])
   hedgeball.shrub(g,Q.xyz(x,y,check(x,y)),(w,w*r.uniform(.734,1.01),h),kind,j%3,0,r.random()*tau)
  rec.take('用不同尺度的整形灌木补足冠下的低层绿化',5)
  # Low pole luminaire, pale granite block at the foot of the bed.
  b=Mesh()
  for i in range(3):
   x=d*(37.22+11.529*i);z=check(x,-88.067)
   tilepier(b,x,-88.067,z-.068,1.127,1.144,1.118,.331,.473,tile='grainlight')
   park_lamp(b,x,-88.067,z+1.135,2.891,r.uniform(-.08,.08),'lxGrip')
  Q.put(b,'令希 · 花坡路径灯 · '+wside,g)
  rec.take('给坡脚的石灯座压上石材盖板',5)
 print('LX_PLANTING',sites,len(arbor.family),dict(arbor.trees),flush=True)
 rec.take('核查校名标识和两翼树荫的相对高度',7,True,True)
def lxcourt():
 pavestones();planting()

