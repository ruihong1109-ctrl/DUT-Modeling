"""Bearded iris, botanical study for the violet flower bed of Bochuan Library.

The photograph resolves the shape and colour of the bed, not a cultivar.
The form follows a tall garden iris: three upright standards, three falls,
three style arms, anthers, papery paired spathes, branching scape and fans.
All geometry in metres, with fine ribbing on the blade, seamed margins and
short hairs along the pale median of each fall. No external sprites or maps.
"""
from bccourt import Q,G,flowers,eastgarden,soil0,front,prom,surface_finish
from kernel import *
from botany import strand,blade,Variants,place,tilted
from arbor import foliage
from pointlibrary import SourceSet
from math import *
from collections import defaultdict
from mathutils import Vector
from shapely.geometry import Point,LineString
from shapely import contains_xy
from lxmeadow import hold
from random import Random
folder=G+'/南广场与水池/鸢尾花圃'
flora='https://www.htu.edu.cn/bhy/2012/0515/c5592a64991/page.htm'
petalref='https://www.maltawildplants.com/IRID/Iris_germanica.php'
z0=.141
stem='鸢尾 · 花茎';edge='鸢尾 · 叶缘';ochre='鸢尾 · 苞衣';gilt='鸢尾 · 绒尖'
leaf='鸢尾 · 绿叶';blue='鸢尾 · 落瓣';upright='鸢尾 · 旗瓣';signal='鸢尾 · 喉斑';rib='鸢尾 · 细脉'
throat='鸢尾 · 淡黄';bristle='鸢尾 · 须毛';pollen='鸢尾 · 花粉'
petals='鸢尾 · 花被';beard='鸢尾 · 须带'
def palette_iris():
 if stem in mats:return
 for prefix,codes,density in [
 (leaf,'1e411c 325024 385728 405c24 527832 628435 699041 4a6f38 839f49 8c9e46 456c30 749749 3e5f33 5a7934 5d8547',.234),
 (blue,'321147 3a165c 511a6b 4d1871 542478 5e2088 462575 4f2379 562894 4e1b7e 47286f 412674',.281),
 (upright,'874eb8 8b4cba 994abe 853ec1 6d35b2 9154c1 963cb7 893bb6 b052bd ae5fca 894eb2 793cbb',.314)]:
  for k,c in enumerate(codes.split()):foliage(prefix+str(k),c,density)
 for name,c,t in [(stem,'7c9443',.142),(edge,'a4b459',.187),(ochre,'b89657',.307),(gilt,'ffe690',.18),
  (rib,'412172',.257),(signal,'c2aade',.336),(throat,'fff3bb',.302),(bristle,'ede8df',.33),
  (pollen,'e7b530',.11),(beard,'eee5e0',.3),('鸢尾 · 苞叶','9e8b4f',.241),
  ('鸢尾 · 芽衣','7d6544',.256),('鸢尾 · 暗脉','433568',.17),('鸢尾 · 青籽','74853a',.163),
  ('鸢尾 · 根茎','6d4c35',.073),('鸢尾 · 露白','e7dbc2',.26)]:
  foliage(name,c,t)
 # The true-scale silk ridges catch grazing light. A named pigment field drives
 # the fine venation; low-resolution beds use the same palette without extra nodes.
 for prefix in [blue,upright]:
  for j in range(12):
   m=mats[prefix+str(j)];n=m.node_tree.nodes;w=m.node_tree.links.new
   a=next(no for no in n if no.type=='BSDF_DIFFUSE')
   b=next(no for no in n if no.type=='BSDF_TRANSLUCENT')
   attr=n.new('ShaderNodeAttribute');attr.location=(-827,650);attr.attribute_name='花被色变'
   paint=n.new('ShaderNodeMixRGB');paint.location=(-481,603)
   w(a.inputs[0].links[0].from_socket,paint.inputs[1])
   present=n.new('ShaderNodeMath');present.operation='GREATER_THAN';present.inputs[1].default_value=.0004;present.location=(-628,792)
   w(attr.outputs['Fac'],present.inputs[0]);w(attr.outputs['Color'],paint.inputs[2]);w(present.outputs[0],paint.inputs[0])
   w(paint.outputs[0],a.inputs[0]);w(paint.outputs[0],b.inputs[0])
   cc=next(no for no in n if no.type=='TEX_COORD')if any(no.type=='TEX_COORD'for no in n)else n.new('ShaderNodeTexCoord')
   cc.location=(-1480,-292)
   noise=n.new('ShaderNodeTexNoise');noise.location=(-1123,-288)
   noise.inputs['Scale'].default_value=918.;noise.inputs['Detail'].default_value=3.2;noise.inputs['Roughness'].default_value=.711
   w(cc.outputs['Object'],noise.inputs['Vector'])
   bump=n.new('ShaderNodeBump');bump.location=(-577,-177)
   bump.inputs['Strength'].default_value=.383;bump.inputs['Distance'].default_value=.000069
   w(noise.outputs[0],bump.inputs['Height']);w(bump.outputs['Normal'],a.inputs['Normal']);w(bump.outputs['Normal'],b.inputs['Normal'])
def coords(p,az):
 return Vector(p),Vector((cos(az),sin(az),0)),Vector((-sin(az),cos(az),0)),Vector((0.,0.,1.))
def pigment(b,idx,n,m,name,fall,ph):
 # Real linear RGB at the vertices. The pale beard field narrows smoothly
 # into the deep purple median. A single strip of geometry holds the colour.
 if not hasattr(b,'paint'):b.paint=[]
 t=np.arange(n+1)[:,None]/n;v=np.linspace(-1.,1.,m+1)[None,:]
 base=np.array(mats[name].diffuse_color[:3]);white=np.array(srgb('efe4f3'))
 cloud=1+.24*np.sin(19.669*v+ph+1.784*t)+.13*np.cos(31.142*v-4.126*t)
 if fall:
  pale=.684*np.exp(-((v/(.41+.43*(1-t)))**2+(t/.409)**2)*1.881)
  pale+=.553*np.exp(-((v/.16)**2+((t-.19)/.241)**2)*1.183)
  pale+=.236*np.exp(-((v/.733)**2+((t-.343)/.129)**2)*1.231)
  veins=.39+.61*np.sin(25.159*v+2.676*t*np.sign(v)+np.cos(7.614*t+ph))**2
  pale*=veins
  mask=(1.019-.369*t)*cloud*(1.+.179*(np.abs(v)**8))
 else:
  pale=.318*np.exp(-((v/.333)**2+(t/.401)**2))
  pale+=.08*np.exp(-((v-.57*np.sin(t*4.788+ph))/.232)**2)*np.sin(t*3.14159)
  mask=(.531+.517*t)*cloud*(1.+.189*np.abs(v)**3)
 dark=(1-np.clip(pale,.0,.91))[...,None]*base*mask[...,None]
 col=dark+np.clip(pale,.0,.91)[...,None]*white
 b.paint.append((idx,col.reshape((-1,3))))
def tints(b,me):
 if not getattr(b,'paint',None):return
 rgb=np.zeros((len(b.v),4),dtype=np.float32)
 layer=me.color_attributes.new(name='花被色变',type='FLOAT_COLOR',domain='POINT')
 for idx,co in b.paint:
  rgb[idx:idx+len(co),:3]=co
  rgb[idx:idx+len(co),3]=1.
 layer.data.foreach_set('color',rgb.ravel())
 me.update()
def surf(b,pts,nt,nv,mat,sm=True):
 # A ring grows outward, with neighbouring columns ordered left to right.
 start=len(b.v);b.v.extend([tuple(p)for p in pts])
 for i in range(nt):
  for j in range(nv):
   q=start+i*(nv+1)+j
   m=mat((i+.5)/nt,(j+.5)*2/nv-1) if callable(mat) else mat
   b.face((q,q+nv+1,q+nv+2,q+1),m,sm)
def on(p,n,m):
 return [p(j/n,k*2/m-1.)for j in range(n+1)for k in range(m+1)]
def fanleaf(b,r,lv,p,a,L,w,reach,bank,main,age=.0):
 # Equitant fan, slight keeling and flat outer margin. The leaf tips curve
 # under their own weight and acquire a curled semitransparent pointed apex.
 p,X,Y,Z=coords(p,a)
 r0=r.uniform(.78,1.047);c=r.uniform(.31,.53);f=r.uniform(0,tau);s=r.uniform(-1.,1.)
 def pose(t,v):
  half=w*.5*(.734+.336*sin(t*pi*.79))*min(1.,.011+3.99*(1-t)**.829)
  bend=.17*t+.83*t**1.813
  sh=sin(2.32*t+f)-sin(f)
  x=reach*bend+.005*sh;y=bank*t**1.71+.0096*sin(pi*t)*s
  fold=w*(.173-.077*t)*(1-abs(v))+.00048*cos(24*v)*sin(pi*t)
  z=L*(t-.057*t**3-.211*age*t**4)
  twist=1.437+bank*11.4*t+.514*s*t*t+.176*sin(f+t*7.39)
  valley=Z*(.0061*s*v*t**6)
  return p+X*(x+fold*cos(twist)-half*v*sin(twist))+Y*(y+half*v*cos(twist)+fold*sin(twist))+Z*z+valley
 n,m=[(4,2),(7,2),(12,4),(19,6)][lv]
 surf(b,on(pose,n,m),n,m,main)
 if lv>=2:
  # Narrow translucent strands along the leaf edge and a midrib.
  for v0,w0,col in [(-1.,.000413,edge),(1.,.000413,edge),(.0,.000349,leaf+str(r.randrange(6,10)))]:
   if lv==2 and v0<.2:continue
   path=[pose(i/n,v0) for i in range(n+1)]
   strand(b,path,[w0*(1.-.827*(i/n)**4)for i in range(n+1)],col,3,False)
 if lv>=3:
  for v in [-.61,-.36,.44,.739]:
   pp=[pose(i/n,v)+X*.00008 for i in range(n+1)]
   strand(b,pp,.000115,leaf+str(r.choice([5,6,10,11,12])),3,False)
def foliage_fan(b,r,k,lv,ht=.59,rot=0.,p=(.0,.0,-.017)):
 a=r.uniform(-.44,.44)+rot
 start,X,Y,Z=coords(p,a)
 n=(7,8,9,10)[lv]+k%3
 if lv>0:
  b.sphere(*p,.0245,.05,.022,'鸢尾 · 根茎',9,5)
  strand(b,[start-X*.049+Z*.005,start,start+X*.037+Z*.024],[.017,.022,.013],stem,7)
 for i in range(n):
  alt=(1 if i%2 else -1)
  t=(i+.564)/n
  base=start+X*alt*t*.027+Y*(i-n*.5)*.0026
  c=leaf+str(r.choice([2,4,5,6,8,7,10,11,12,13,14,3,2,1])if t<.85 else r.choice([0,1,2,9,4,6]))
  L=ht*(1.137-.48*t**1.84)*r.uniform(.873,1.142)
  reach=r.uniform(.182,.268)*(t**1.074+.038)
  fanleaf(b,r,lv,base,a+(pi if alt<0 else 0.)+r.uniform(-.204,.204),L,r.uniform(.032,.056),reach,r.uniform(-.061,.061),c,t**3*.776)
 if lv>=2:
  for i in [-1,1]:
   fanleaf(b,r,1,start+X*.03*i,a+(pi if i<0 else 0.),.231,.039,.106,.012,ochre,1.12)
def spathe(b,r,lv,p,a,l,w,c,lean=.013,shrink=.03):
 p,X,Y,Z=coords(p,a)
 d=r.uniform(.71,1.31);spin=r.uniform(-.44,.46)
 def grad(t,u):
  v=1.366*u+spin*t
  q=w*.51*(.511+.571*sin(t*pi*.978))*max(.036,1.-t**5)
  return p+X*(q*cos(v)+lean*t*t)+Y*q*sin(v)+Z*l*(t+.047*u*t**2)
 n,m=((3,2),(5,3),(9,5),(11,7))[lv]
 surf(b,on(grad,n,m),n,m,lambda t,u:ochre if abs(u)>.85 or (t>.694 and shrink>0)else c)
def bud(b,r,lv,p,az,length=.069,kind=3,opening=.0):
 p,X,Y,Z=coords(p,az)
 for j in range(3):
  u=az+tau*j/3.+.116
  spathe(b,r,lv,p-Z*.012,u,length*(.69-j*.067),.024+j*.0016,stem,r.uniform(.004,.011))
 start=p+Z*.011
 for j in range(3):
  a=az+j*tau/3.
  def shape(t,u):
   v=a+u*1.27+t*.978
   R=.011*(.431+.58*sin(pi*min(.98,1.026*t)))*(1.-.924*t**5)+.013*t**4*opening
   return start+Vector((R*cos(v),R*sin(v),(.867*t-.061*u*u*t)*length))+X*(.01*t*t)
  n,m=((3,2),(5,3),(10,5),(13,7))[lv]
  surf(b,on(shape,n,m),n,m,lambda t,u:blue+str(kind) if t>.423 else '鸢尾 · 苞叶' if t<.24 else ochre)
def fall(b,r,lv,p,a,k,openfactor,sc=1.):
 p,X,Y,Z=coords(p,a)
 f=r.uniform(0.,tau);fo=r.uniform(0.,tau);w0=r.uniform(.972,1.107)*sc
 lean=r.uniform(-.193,.193);bend=r.uniform(.92,1.071)*openfactor
 def shape(t,v):
  # Emerge narrow, flare at the shoulder and then hang down. The dark
  # signal veins follow the bending surface all the way into the throat.
  w=.0231*(.139*(1.-t)**.51+1.071*sin(pi*min(.9997,t**1.696))**.438)*w0
  side=w*v
  x=sc*(.0551*sin(1.844*t)+.0021*t**5)*bend
  z=sc*(.0148*sin(4.287*t)-.0349*t**1.718+.0071*t*(1.-openfactor))
  c=cos(2.61*t);s=sin(2.61*t)
  fr=max(0.,(t-.31)/.69)**1.154
  pleat=(.00072*sin(v*14+t*5+f)+.00064*cos(v*12.6-t*13.+fo)+.00113*sin(v*5.+f+.6*t))
  sur=w0*(.00597*v*v*sin(5.86*t)+pleat*(.733+fr+1.412*abs(v)**2)*sin(pi*t*.781))*min(1.,(1.-t)*11.+.05)
  sur+=w0*(.00053*sin(31*t+v*24+f)+.00036*cos(61.*t-15*v+fo))*v**4*sin(pi*t)**.428
  side+=sin(1.76*t)*.0021*lean+v*.0027*fr*sin(4.3*t+fo)
  return p+X*(x+s*sur)+Y*side+Z*(z+c*sur+side*lean)
 def mat(t,v):
  if lv<2 and .023<t<.55 and abs(v)<(.658-1.114*t):
   return throat if abs(v)<.138 and t<.262 else signal
  return blue+str(k)
 n,m=((5,4),(9,6),(18,16),(44,39))[lv]
 if lv>=2:pigment(b,len(b.v),n,m,blue+str(k),True,fo)
 surf(b,on(shape,n,m),n,m,mat)
 if lv<1:return
 # Parallel, converging ink-like capillary marks in the pale throat.
 for d in [-1,1]:
  for j in range([0,1,4,7][lv]):
   ph=r.uniform(0,tau);xx=r.uniform(.442,.634)
   def vein(t,v):
    w=.0171*(1-.632*t);u=.073+t*xx
    v0=(.027+.076*j+.211*t+.021*sin(ph+14*t)+v*w)*d
    return shape(u,v0)+(Z*cos(u*2.617)+X*sin(u*2.617))*.000168
   nn=[0,4,10,16][lv]
   surf(b,on(vein,nn,1),nn,1,blue+str((k+1)%12))
 # Short white hairs have golden tips near the origin of the fall.
 if lv==1:
  strand(b,[shape(.109+.064*i,.0)+Z*.0013 for i in range(6)],[.0009,.0014,.0013,.0011,.00077,.00044],gilt,4)
  return
 nhairs=(51 if lv==2 else 174)
 for j in range(nhairs):
  q=(j+r.random())/nhairs;t=.066+.391*q
  v=r.uniform(-1.,1.)*.215*(1.-.7*q)
  root=shape(t,v)
  nrm=(shape(t+.0007,v)-shape(t-.0007,v)).cross(shape(t,v+.002)-shape(t,v-.002)).normalized()
  tip=root+nrm*r.uniform(.0016,.0037)*(.999-.399*q)+X*r.uniform(.00012,.00068)+Y*r.uniform(-.00053,.00053)
  midp=root.lerp(tip,.649)
  b.tube(root-nrm*.00036,midp,.000163,bristle,4,.000143)
  b.tube(midp,tip,.000162,pollen if q<.348 else gilt if q<.52 else bristle,4,.000094)
  count['iris_beards']+=1

def standard(b,r,lv,p,a,k,openfactor=1.,sc=1.):
 p,X,Y,Z=coords(p,a)
 f=r.uniform(0,tau);g=r.uniform(0,tau);lean=r.uniform(-.154,.156)
 w0=sc*r.uniform(.891,1.127);height=sc*r.uniform(.958,1.088)
 def pose(t,v):
  s=sin(pi*t**1.167)
  w=.02569*w0*(.121*(1.-t)**.375+.919*s**.715)
  fp=abs(v)**2*(.00311*sin(19*t+f)+.001538*sin(42*t+g))
  u=abs(v)*.71+.212
  fl=(.00289*sin(8*v+5.931*t+f)+.0009*sin(18*v-7.514*t+g))*u*t
  x=sc*(.0293*sin(2.912*t)*openfactor+.0049*t-.0075*v*v*s)+min(1.,(1.-t)*9.1)*(fl+fp*t)
  x+=.00072*sin(47.478*t+19.57*v+f)*v**4*sin(pi*t)**.61
  y=v*w+lean*.0293*t**2+.0069*sin(4.849*t+g)*t*t
  z=height*(.0704*t-.0093*t**6-.00192*v*v*t**2)+.00174*sin(8*v+f)*t**3
  return p+X*x+Y*y+Z*z
 n,m=((5,3),(8,5),(17,14),(38,31))[lv]
 if lv>=2:pigment(b,len(b.v),n,m,upright+str(k),False,g)
 surf(b,on(pose,n,m),n,m,upright+str(k))
 if lv>=2:
  for j in range(-4,5):
   def seam(t,v):
    u=.057+.853*t;vv=.107*j+t*.079*j+v*.0041*(1.-.868*t)+.032*sin(16.4*t+j*1.11)
    return pose(u,vv)+X*.000177
   surf(b,on(seam,n,1),n,1,blue+str(k) if j else signal)
def stylearm(b,r,lv,p,a,k):
 p,X,Y,Z=coords(p,a)
 strip=lambda t,v:p+X*(.0353*t)+Y*.00737*v*(.566+.593*sin(2.551*t))+Z*(.00543+.0283*sin(t*1.987)-.004*v*v*sin(1.492*t))
 n,m=((3,2),(5,3),(9,4),(12,6))[lv]
 surf(b,on(strip,n,m),n,m,signal)
 for d in [-1,1]:
  u=strip(.967,.41*d)
  def lip(t,v):
   return u+X*.0064*t+Y*(d*.004*t+.00405*v*(1.-t**3))+Z*(.00673*t+.00097*sin(9*v+4*t)*t)
  surf(b,on(lip,4,2),4,2,upright+str(k))
 if lv>=1:
  start=p+X*.0042+Z*.0022
  joint=strip(.442,.0)-Z*.0043
  tip=strip(.817,0.)-Z*.0037
  b.tube(start,joint,.000609,throat,6,.00063)
  b.tube(joint,tip,.000711,gilt,6,.000862)
def corolla(b,r,lv,p,a,k,opening=1.,sc=1.):
 p,X,Y,Z=coords(p,a)
 strand(b,[p-Z*.057,p-Z*.043,p-Z*.031,p-Z*.022,p-Z*.012,p,p+Z*.0014],[.0039,.0065,.0061,.0033,.004,.0093,.0077],'鸢尾 · 青籽',max(5,lv*5))
 for j in range(3):spathe(b,r,lv,p-Z*.069,a+j*tau/3.,.044+r.uniform(-.003,.006),.0214,stem,.0082+j*.00153)
 index=len(b.v)
 for j in range(3):
  theta=a+j*tau/3.+r.uniform(-.053,.053)
  fall(b,r,lv,p,theta,k,opening,r.uniform(.95,1.03))
  standard(b,r,lv,p,theta+pi*.333,k,opening)
  stylearm(b,r,lv,p,theta,k)
 for axis in ['X','Y']:tilted(b,index,p,axis,r.uniform(-.126,.184))
 if sc!=1.:
  for k in range(index,len(b.v)):b.v[k]=tuple(p+sc*(Vector(b.v[k])-p))
def plantform(b,r,lv,k,flowering=True,openflower=True,twice=False):
 # Z=0 growth collar. The terminal flower sits on its ovary, and pairs
 # of secondary branches end in buds at slightly different levels.
 az=r.uniform(-.53,.64)
 ht=r.uniform(.54,.691)
 foliage_fan(b,r,k,lv,ht,az)
 if not flowering:
  return
 tall=r.uniform(.687,.861)
 x0=r.uniform(-.095,.08);y0=r.uniform(-.06,.07);ph=r.uniform(-.021,.019)
 def pt(t):
  return Vector((x0*t**1.44+ph*sin(4.27*t),y0*t**1.522+ph*.78*t,.0+(t*tall if t>0 else -.033)))
 n=[5,8,12,15][lv]
 strand(b,[pt(j/n)for j in range(n+1)],[.0067-.00276*j/n for j in range(n+1)],stem,5+lv*2)
 top=pt(1.)
 for j in range(2):
  base=pt(.453+.178*j)
  theta=az+pi*j+r.uniform(-.57,.57)
  fanleaf(b,r,min(2,lv),base,theta,.171-.032*j,.0178,.071,.0116,leaf+str(r.choice([4,6,8,10,12])))
 for j in range(1 if lv==0 else 2):
  d=az+pi*(1-j)+r.uniform(-.913,.83)
  delta=Vector((cos(d),sin(d),0))
  t=.675+j*.157
  root=pt(t)
  offset=r.uniform(.086,.149)if not j else r.uniform(.036,.093)
  shoulder=pt(t+.062)+delta*(offset*.387)
  z=(.826+.061*j)*tall
  at=pt(t+.161)+offset*delta;at.z=z
  arm=[root,shoulder,at-Vector((0.,0.,.04))-delta*.0074,at]
  strand(b,arm,[.0036,.0034,.00316,.003],stem,5+lv)
  for u in range(2):spathe(b,r,lv,root,d+u*pi,.066-.014*u,.023,leaf+str(6+u),.022)
  if twice and j==0 and openflower:
   corolla(b,r,min(2,lv),at+Vector((0.,0.,.056)),d+.84,(k+1)%12,.891,.834)
  else:bud(b,r,lv,at,d,r.uniform(.051,.068),k%12,r.random()*.317)
 if openflower:
  corolla(b,r,lv,top+Vector((0.,0.,.056)),az+.771,k%12,r.uniform(.833,1.057),r.uniform(.839,1.136))
 else:bud(b,r,lv,top,az,.079,k%12,.36)
def seed():
 # Three separate live control specimens in the bed. As they grow, the
 # construction log sees the root, the blades and then the floral parts.
 palette_iris()
 rec.chapter('鸢尾 · 花瓣与须毛','IRIS  /  THE FLOWER',Q.xyz(39.921,-20.944,.948),.188,7,-81,49,6,.27)
 x,y=39.921,-20.944;az=.233
 def view(t):return Q.xyz(x+.181-.331*t,y-.391+.207*t,z0+.582+t*.269),Q.xyz(x-.013,y+.013,z0+.724+t*.067),30.773+t*14.67
 rec.view=view
 r=Random(49712)
 def new(b,n,tx,phase='整株'):
  ob=b.emit('鸢尾 · '+n,folder+'/原株',Q.xyz(x,y,z0),Q.a+az)
  tints(b,ob.data)
  ob['依据']=flora;ob['花部']=petalref;ob['取色']=flowers;ob['类群说明']='参考高型有髯鸢尾重建，栽培品种待核。'
  rec.take(tx,6);return ob
 b=Mesh()
 foliage_fan(b,r,4,3,.64,-.313)
 new(b,'抱茎扇形叶','沿根状茎左右排出剑形叶，把叶中脊、细叶脉和卷曲叶缘分开')
 b=Mesh()
 pts=[(.0,.0,-.034),(-.011,.0,.283),(-.033,.017,.482),(-.027,.015,.599),(-.028,.011,.667),(-.023,.021,.732)]
 strand(b,pts,[.0063,.0056,.0048,.0044,.0042,.00397],stem,13)
 for j,i in enumerate([1,2,3,4]):
  theta=-.712+j*2.917
  fanleaf(b,r,2,pts[i],theta,.173-.027*j,.019,.086-.015*j,-.014,leaf+str(5+j))
 for j,p in enumerate([(-.133,.029,.641),(.051,-.008,.682)]):
  base=pts[2+j]
  strand(b,[base,tuple(Vector(mid(base,p,.441))+Vector((0,.0,.004))),tuple(Vector(p)-Vector((0.,.0,.018))),p],[.0041,.0035,.0031,.003],stem,9)
  bud(b,r,3,p,-.32+j*3.14,.071,8,.11)
 new(b,'分叉花葶','顺着茎节分出两枝侧芽，在花蕾外包膜质苞衣')
 P=Vector((-.023,.021,.788));Z=Vector((0,0,1))
 b=Mesh()
 strand(b,[P-Z*.057,P-Z*.043,P-Z*.031,P-Z*.022,P-Z*.012,P,P+Z*.0014],[.0039,.0065,.0061,.0033,.004,.0093,.0077],'鸢尾 · 青籽',16)
 for j in range(3):spathe(b,r,3,P-Z*.069,.241+j*tau/3.,.047,.0224,stem,.012)
 new(b,'子房和花被管','在茎端接上纺锤形子房，收细花被管再向外翻开')
 b=Mesh();angles=[-1.277,.856,2.939]
 for j,a in enumerate(angles):fall(b,r,3,P,a,(3+j)%12,.973,.953)
 ob=new(b,'垂瓣和髯毛','将三枚垂瓣逐渐向下翻折，在浅色喉斑边添细脉和短须毛')
 ob['绒毛数']=3*174;ob['外花被片']=3
 b=Mesh()
 for j,a in enumerate(angles):stylearm(b,r,3,P,a,(3+j)%12)
 new(b,'花柱与花药','在须带之上架起扁平花柱分枝，内侧留一组花丝和花药')
 b=Mesh()
 for j,a in enumerate(angles):standard(b,r,3,P,a+pi/3,(2+j)%12,.986,1.)
 new(b,'旗瓣','在垂瓣之间立起三片旗瓣，沿褶皱向内收尖')
 rec.take('环绕花朵近看花柱、旗瓣和弯下去的外花被',8,True,True)
def single():
 surface_finish();seed()
 b=Mesh();b.extrude(eastgarden,-.352,z0+.352,'草地 · 鸢尾')
 Q.put(b,'种床',folder)

def stock(lib,lv,k):
 art=Mesh()
 f=k%16
 flower=f>3
 bloom=f>=7
 double=f in [11,15] and lv>0
 plantform(art,Random(1339097+k*127+lv*881),lv,k,flower,bloom,double)
 ob=art.emit('鸢尾原型',folder+'/母株')
 tints(art,ob.data)
 lib.append(ob.data,'重花'if double else '开放' if bloom else '含苞' if flower else '抱叶')
 ob.data['形态来源']=flora
 ob.data['颜色参考']=flowers
 ob.data['形态']='高型有髯鸢尾，姿态来自母株曲线，个别叶片轻微扭转。'
 ob.data['花朵']=int(bloom)+int(double)
 if tracking and pending and pending[-1][0]==ob:pending.pop()
 bpy.data.objects.remove(ob,do_unlink=True)
 return len(art.f)
def planting():
 rec.chapter('伯川 · 弧形花带','THE IRIS BORDER',Q.xyz(38.183,-20.819,1.035),7.51,13,-75,42,6,.177)
 rec.view=lambda t:(Q.xyz(42.281+.381*t,-20.931+1.064*t,1.019+1.831*t),Q.xyz(38.791,-19.281,.741),29.61-8.*t)
 root=Point(39.921,-20.944)
 path=LineString([(37.273,-23.473),(40.177,-21.734),(42.437,-19.782),(43.391,-16.357)])
 palette_iris()
 r=Random(182773);plants=defaultdict(list)
 A=eastgarden.buffer(-.301,quad_segs=3)
 clump=.224;space=clump*.889
 pts=[(x+(j%2)*clump*.5+r.uniform(-.059,.059),y+r.uniform(-.053,.053)) for j,y in enumerate(np.arange(-31.22,-6.04,space))for x in np.arange(16.227,45.122,clump)]
 pts=np.array(pts);select=contains_xy(A,pts[:,0],pts[:,1])
 use=defaultdict(int)
 for x,y in pts[select]:
  xy=Point(x,y);d0=root.distance(xy)
  if d0<.23:continue
  d=path.distance(xy)
  level=3 if d0<.607 else 2 if d<.99 else 1 if d<4.278 else 0
  texture=(sin(x*2.684+y*.814)+.561*sin(y*3.514-x*.38)+.734*cos(13.151*x+.557*y))/2.31
  if r.random()<.017-.011*texture:continue
  n=r.random()
  if n<.284-.187*texture:k=r.randrange(4)
  elif n<.644-.186*texture:k=r.randrange(4,7)
  else:k=r.randrange(7,16)
  # Relative phase prevents tight clusters around the focus plant in the film.
  if d0<.449:k=r.randrange(3)
  turn=.421*sin(2.36*x+.543*y)+r.uniform(0.,tau)
  width0=r.uniform(.826,1.197);height=r.uniform(.833,1.114)+.068*texture
  if d0<.714 and y<-20.81:height*=.762
  if k>6:use['open']+=1+(k in [11,15] and level>0)
  elif k>=4:use['buds']+=1
  else:use['tuft']+=1
  plants[level].append((Q.xyz(x,y,z0),k,turn+Q.a,(width0,width0,height)))
 for lv in (3,2,1,0):
  name=['远处','花带','近处','微距'][lv]
  lib=SourceSet('鸢尾花 · '+name)
  sizes=[stock(lib,lv,k)for k in range(16)]
  ob=lib.stand('鸢尾 · '+name,folder+'/弧形花带',plants[lv])
  ob['细度']=lv;ob['花色依据']=flowers;ob['花部形态']=flora
  ob['类型']='书池东侧花圃。由一套开花、双花、含苞和纯叶母株沿地面排布。'
  ob['分布']=len(plants[lv]);ob['母株数']=16
  ob['相对土标高 m']=z0
  print('IRIS',lv,len(plants[lv]),sum(sizes),sum(sizes[it[1]]for it in plants[lv]),flush=True)
  rec.take(['用轻量母株把颜色和叶丛的深浅接到弧线尽头','沿花带调整花葶密度，在局部留下尚未开放的花蕾','在镜头掠过处散布不同花期的植株，逐株变化叶丛的方向','保留特写范围的叶脉和微小须毛，将母株旁的花蕾压低'][lv],7)
 print('IRIS_TOTAL',dict(use),sum(len(it)for it in plants.values()),flush=True)
 rec.take('查看每株鸢尾是否落在花坛土面，检查花朵的方向变化',7,True,True)
def iris():
 seed();planting()

