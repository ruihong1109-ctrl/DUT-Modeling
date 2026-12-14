"""The north ponds. Each point of a petal carries a pigment value in linear RGB.
A separate rig for the two hero blooms, all other petals live on linked stems.
Dimensions are illustrative and inferred from photographs, in metres."""
from arbor import *
from motion import action
from magnolia import basis
from valley import lotus as westpond,donorpond as eastpond
from collections import Counter
waterstats=Counter()
HERO=(-141.947,179.417,5.86)
PALE=(-165.365,174.024,5.86)
watercolors='荷脉 · 花色'
coro='荷 · 绢瓣'
def toolkit():
 if coro in mats:return
 m=material(coro,'f6c1d0',.522)
 n=m.node_tree.nodes;wire=m.node_tree.links.new
 p=n.get('Principled BSDF');p.location=(266,134)
 p.inputs['Sheen Weight'].default_value=.157
 p.inputs['Specular IOR Level'].default_value=.18
 c=n.new('ShaderNodeVertexColor');c.layer_name=watercolors;c.location=(-777,257)
 uv=n.new('ShaderNodeTexCoord');uv.location=(-1190,-200)
 tex=n.new('ShaderNodeTexNoise');tex.location=(-885,-171)
 tex.inputs['Scale'].default_value=1036.;tex.inputs['Detail'].default_value=2.331
 wire(uv.outputs['Object'],tex.inputs['Vector'])
 noise=n.new('ShaderNodeMixRGB');noise.location=(-222,217);noise.blend_type='MULTIPLY';noise.inputs[0].default_value=.077
 wire(c.outputs['Color'],noise.inputs[1]);wire(tex.outputs[0],noise.inputs[2]);wire(noise.outputs[0],p.inputs['Base Color'])
 bump=n.new('ShaderNodeBump');bump.location=(-203,-126)
 bump.inputs['Strength'].default_value=.231;bump.inputs['Distance'].default_value=.000073
 wire(tex.outputs[0],bump.inputs['Height']);wire(bump.outputs['Normal'],p.inputs['Normal'])
 trans=n.new('ShaderNodeBsdfTranslucent');trans.location=(279,-271)
 wire(noise.outputs[0],trans.inputs['Color']);wire(bump.outputs['Normal'],trans.inputs['Normal'])
 mix=n.new('ShaderNodeMixShader');mix.location=(646,185);mix.inputs[0].default_value=.318
 wire(p.outputs[0],mix.inputs[1]);wire(trans.outputs[0],mix.inputs[2])
 out=n.get('Material Output');out.location=(900,116);wire(mix.outputs[0],out.inputs[0])
 for k,c in {
 '莲梗':'57743d','梗刺':'657847','萼底':'536533','莲萼':'79803f','莲芯':'f5c738','莲丝':'fc9422','麦黄':'f3ad29',
 '绒黄':'ffe496','嫩莲蓬':'e4cd51','莲孔':'d98717','芽尖':'ffe476','蕊尖':'fff0bd','莲青':'adbd49','未熟':'7a8c2d','叶脉':'8b9a4b','黄斑':'a49a4d','锈点':'765e43','水斑':'596737','菌斑':'3a412a',
 }.items():material('荷 · '+k,c,.538,.013,0,.171,169.3,.00043)
 for k,clr in enumerate('496c45 4e794e 396043 639154 65833c 6b8942 649144 779c48 698e55 4e7b60 608463 496835 517d4c 577354 7d9430'.split()):
  m=material('碧叶'+str(k),clr,.45,.0,0,.32,16.47,.00109)
  pr=m.node_tree.nodes.get('Principled BSDF')
  pr.inputs['Sheen Weight'].default_value=.162
  pr.inputs['Specular IOR Level'].default_value=.235
 for i,c in enumerate('fe93b9 ed78a4 e89fbf fff4ee f8ede6 fcfdfa fff7e4 fce2e3 ed94be d7598d f5b3c1 f5cacf fffcee d8af66 dd93a2 e686a1 9c5c4f c52c71'.split()):
  foliage('莲瓣'+str(i),c,.302)
 m=material('荷 · 滚珠','f3fdff',.026)
 p=m.node_tree.nodes.get('Principled BSDF')
 p.inputs['Transmission Weight'].default_value=.995;p.inputs['IOR'].default_value=1.333
def paint(b,o):
 if not o or not hasattr(b,'hues'):return
 data=np.ones((len(b.v),4),dtype=np.float32)
 data[list(b.hues.keys()),:3]=np.array(list(b.hues.values()),dtype=np.float32)
 prop=o.data.color_attributes.new(watercolors,'FLOAT_COLOR','POINT')
 prop.data.foreach_set('color',data.ravel())
def hm(n):return '荷 · '+n
def disc(b,r,center,axis,lotus,detail=2,pod=False):
 # Convex fresh carpel, widening suddenly towards a dimpled table.
 x,y,z=basis(axis,r.uniform(-pi,pi));o=Vector(center)
 rd=.02081 if lotus else .00767
 if pod and detail==2:
  from seedhead import receptor
  receptor(b,o,x,y,z)
  return
 if pod:rd=.02941
 n=(13,29,53)[detail];base=len(b.v)
 rings=[(-.004,.214),(.004,.531),(.014,.89),(.018,.966),(.0193,.988),(.0212,.933),(.0216,.691),(.02183,.275),(.0218,.052)]
 core=hm('莲青' if pod else ('嫩莲蓬' if lotus else '麦黄'))
 def pos(t,i,rad):
  a=tau*i/n
  ripple=1+.021*sin(10.*a)+.008*sin(13.*a)
  return o+rad*rd*ripple*(cos(a)*x+sin(a)*y)+t*(.55 if not lotus else 1.)*z
 for j,(h,rad)in enumerate(rings):
  for i in range(n):
   b.v.append(tuple(pos(h,i,rad)))
   if j:
    q0=base+(j-1)*n+i;q1=base+(j-1)*n+(i+1)%n
    b.face((q0,q1,q1+n,q0+n),core if j<5 or pod else hm('莲芯'),True)
 b.face(range(base+8*n,base+9*n),core)
 if lotus:
  for j in range(22):
   ang=2.399963*j;u=rd*.816*sqrt(j/22.)
   tip=o+u*(x*cos(ang)+y*sin(ang))+z*(.02181-.000636*u/rd)
   if detail:
    ht=.0009 if pod else .00187+.000346*sin(ang*4.53)
    b.tube(tip-z*.00044,tip+z*ht,.00233 if pod else .00172,hm('未熟'if pod else '莲芯'),10,.0018 if pod else .00115)
    b.sphere(*(tip+z*ht),.00149 if pod else .00111,.00149 if pod else .00111,.000536,hm('萼底' if pod else '莲孔'),12,6)
    if not pod:
     for m in range(6):
      phi=ang+tau*m/6
      w=tip+ht*z+.000925*(x*cos(phi)+y*sin(phi))
      b.sphere(*(w+.00019*z),.000247,.000341,.000277,hm('芽尖'),5,4)
   else:b.sphere(*tip,.00137,.00138,.00107,hm('莲孔'),5,3)
 if pod:return
 n=164 if lotus and detail==2 else 103 if detail==2 else 56 if detail==1 else 21
 for j in range(n):
  a=2.399963*j
  v=x*cos(a)+y*sin(a);u=x*(-sin(a))+y*cos(a)
  radius=rd*r.uniform(1.082,1.468)
  h=r.uniform(.0173,.02477)*(1.058 if not lotus else 1)
  start=o+rd*(.477 if lotus else .547)*v+z*.0006
  q=o+v*radius+z*h+u*r.uniform(-.003,.003)
  if detail==2:
   mid0=.5*(start+q)-z*r.uniform(.0008,.0031)+.00146*u
   strand(b,[start,mid0,q],[.00048,.000316,.000393],hm('莲丝'),5)
   p=q+(.00109 if lotus else .00176)*v+.00376*z
   b.tube(q,p,.000684,hm('麦黄'),8,.000781)
   b.tube(p,p+.002367*z-.00114*v,.000791,hm('蕊尖' if lotus else '麦黄'),7,.000208)
   if lotus and detail==2:
    b.tube(p+.00035*u,p-.00297*z+.000327*u-.000682*v,.000362,hm('绒黄'),6,.000295)
   if not j%4:b.sphere(*p,.000744,.000941,.00116,hm('绒黄'),6,4)
  else:
   b.tube(start,q,.000719,hm('莲丝'),4)
   b.sphere(*q,.001394,.00131,.00219,hm('麦黄'if j%2 else '绒黄'),5,3)
def mypetal(b,r,base,axis,a,rad,reach,rise,width,curl,layer,lotus,detail,bud=False):
 x,y,z=basis(axis,a);o=Vector(base);n=(4,9,31)[detail];m=(2,6,43)[detail]
 sz=math.hypot(reach,rise)
 tilt=r.uniform(-.16,.149)
 cant=r.uniform(-.195,.197)
 flare=r.uniform(-.182,.162)
 phase=r.uniform(0,tau)
 point=.554 if lotus else .711
 if bud:point=.71
 def surface(u,v):
  # Hollow spoon with asymmetric flare and a narrow reflexed tip. Tiny ridges
  # trace longitudinal veins. A red margin propagates inwards from the apex.
  curve=sin(pi*u)
  thick=max(.006,sin(pi*u**(.981 if lotus else .874)))**point
  thick*=(.912+.11*u)
  half=width*.5*thick
  flank=v*half
  bow=.231*width*curve*abs(v)**2.38
  grain=.022*sqrt(abs(v))*sin((7.634*v+.041*sin(pi*u+phase))*tau+.437*phase)*curve
  rib=(.016*cos(3.41*abs(v)*pi)+.373*grain)*curve
  along=rad+reach*u+sz*(.197 if bud else  .091)*sin(pi*u)-bow*(rise/sz)
  lift=rise*u-curl*curve+bow*(reach/sz)+width*(rib+tilt*v*thick*u)
  lift+=sz*.017*sin(u*pi*2.+phase)*curve
  flank+=half*(cant*(1.-u)+flare*u)
  if detail==2 and not bud:
   # The petal shoulder folds outside the filament whorl. The inner petals
   # approach the cone at a steeper angle than the outer petals.
   h=lift-.0046+.00233*layer
   stop=(.0347-.000227*layer if lotus else .0146-.000116*layer)
   let=(.0131 if lotus else .00602)+h*(1.372 if lotus else .665)
   target=min(stop,let)
   if target>0:
    diff=along-target
    along+=.5*(sqrt(diff*diff+.00000212)-diff)
   lift+=.000728*sin(9.*v+phase+6.*u)*curve*abs(v)**3.76
  return o+x*along+y*flank+z*lift
 if detail>=1:
  root=srgb('f8d575' if not bud else '458335');white=srgb(r.choice(('fae8e1','fcf5ec','fff3ec','fcf2f1')))
  hue=srgb(r.choice(['c12e65','ce2465','df4479','bf1b57'])if lotus else r.choice(['e0dbe0','fffdf4','e9f1fc']))
  if not hasattr(b,'hues'):b.hues={}
  def col(t,v):
   yellow=min(1.,max(0.,(t-.04)/(.223 if not bud else .45)))
   pink=min(.976,(.887*t**5.13+.326*abs(v)**3.32+.144*abs(v)**1.2+.138*t)*min(1.,t*2.06))
   if lotus:pink=min(1.,pink+(.394 if bud else .008)*t)
   re=mid(mid(root,white,yellow),hue,pink)
   vein=sin((7.634*v+.041*sin(pi*t+phase))*tau+.437*phase)
   return [max(0.,j*(.962+vein*(.051+.028*abs(v))))for j in re]
 else:
  c=('莲瓣'+str(r.choice([0,2,10,11,1])if lotus else r.choice([3,5,6,12])))
 i0=len(b.v)
 for j in range(n+1):
  t=j/n
  for i in range(m+1):
   v=i*2/m-1.
   p=surface(t,v);ix=len(b.v);b.v.append(tuple(p))
   if detail>=1:b.hues[ix]=col(t,v)
   if i*j:
    qq=ix-(m+1)
    clr=coro if detail>=1 else '莲瓣9' if lotus and j==n else c if j>1 else '莲瓣7' if lotus else '莲瓣6'
    b.face((qq-1,ix-1,ix,qq),clr,True)
 if detail==2:
  # Give the blade a physical edge only where the curvature is visible.
  rim=[i0+i for i in range(m+1)]+[i0+j*(m+1)+m for j in range(1,n+1)]+[i0+n*(m+1)+i for i in range(m-1,-1,-1)]+[i0+j*(m+1)for j in range(n-1,0,-1)]
  for iv,ix in enumerate(rim):
   v=Vector(b.v[ix])
   b.hues[len(b.v)]=b.hues[ix]
   b.v.append(tuple(v+.000131*(x*rise/sz-z*reach/sz)))
  ic=len(b.v)-len(rim)
  for j,val in enumerate(rim):
   j0=(j+1)%len(rim)
   b.face((val,rim[j0],ic+j0,ic+j),coro,True)
 waterstats['花瓣']+=1

def openflower(b,r,p,axis,lotus=True,detail=1,openness=.973,bud=False,pod=False):
 toolkit()
 i=len(b.v);cx,cy,cz=p
 ang=r.uniform(-pi,pi)
 rad=.00917 if lotus else .00527
 if not bud:disc(b,r,p,axis,lotus,detail,pod)
 if pod:return
 if lotus:
  layers=[(7,.097,.044,.062,.009),(6,.077,.063,.054,.0097),(5,.061,.066,.048,.0104)]
  if bud:layers=[(4,.0021,.067,.032,.00245),(4,.002,.076,.025,.00233)]
 else:
  layers=[(7,.067,.019,.029,.005),(6,.052,.028,.029,.005),(6,.032,.038,.024,.006),(6,.021,.037,.022,.004)]
 for layer,(n,reach,rise,w,curl)in enumerate(layers):
  for i0 in range(n):
   a=tau*(i0+r.uniform(-.084,.083))/n+ang+.457*layer
   factor=r.uniform(.918,1.056)
   finalr=reach*factor*openness
   finalh=rise*factor*r.uniform(.86,1.19)+(1.-openness)*reach*.923
   o=Vector(p)+Vector(axis)*(-.0046+.00233*layer)
   mypetal(b,r,o,axis,a,rad*(1.-.097*layer),finalr,finalh,w*factor,curl*r.uniform(.874,1.183),layer,lotus,detail,bud)
 # Green base and flared calyx cover the joint to the stalk.
 root=Vector(p)-Vector(axis)*.0114
 b.tube(root,Vector(p)+Vector(axis)*.00192,rad*.42,hm('莲萼'),11,rad*1.53)
 for j in range(5):
  a=ang+.21+j*tau/5
  epiphyte(b,*root,a,.023 if lotus else .017,.032 if lotus else .026,.011,hm('萼底'),.0002,hm('莲萼'))
 waterstats['花苞' if bud else '荷花' if lotus else '白睡莲']+=1


def stalk(b,r,p,a,rd,flower=True,detail=1):
 x,y,z=p
 radial=rd*.713
 start=(x+.194*cos(a),y+.253*sin(a),-1.633)
 torsion=r.uniform(-.051,.072)
 path=[start,(x+cos(a)*.083,y+sin(a)*.083,-.321)]
 fac=[rd*1.261,rd*1.042]
 for t in np.linspace(.0,1.,9 if detail>0 else 3):
  f=(1.-t)**1.116
  path.append((x+min(.086,.47*z)*cos(a)*f+torsion*min(1.,2.8*z)*sin(t*pi),y+min(.084,.47*z)*sin(a)*f+.014*min(1.,3.1*z)*sin(pi*t),z*t))
  fac.append(rd*(.938-.237*t))
 strand(b,path,fac,hm('莲梗'),(5,10,18)[detail],False)
 if detail>0:
  for i in range(3,len(path)):
   for j in range(r.randint(2,9)):
    p0=Vector(mid(path[i-1],path[i],r.random()))
    u=r.uniform(0,tau)
    normal=Vector((cos(u)*rd,sin(u)*rd,0.))
    b.tube(p0+.635*normal,p0+normal*1.07+Vector((0.,0.,-.002)),.00058,hm('梗刺'),4,.000139)
def bladeleaf(b,r,x,y,z,rad,rot,high,detail=1,dew=False):
 dark=r.randint(0,13)
 c='碧叶'+str(dark)
 n=(36 if high else 28,72,150)[detail];rings=(4,9,29)[detail]
 tilted_at=r.uniform(.056,.205) if high else r.uniform(.0021,.01)
 phase=r.uniform(-pi,pi);freq=r.randint(3,7);uneven=r.random()
 sag=rad*(r.uniform(.134,.294) if high else .0212)
 stalk(b,r,(x,y,z+.001),rot,.0066 if high else .0042,False,detail)
 def local(a,u):
  radius=u*rad*(1+.0193*sin(7*a+phase)+.028*sin(freq*a+rot)+.015*sin(3*a))
  lift=sag*u**1.271+tilted_at*radius*cos(phase-a)
  lift+=(.0981*sin(freq*a-phase)+.0344*cos(9*a+rot)+.021*sin(4*a))*u**2.721*rad*(1 if high else .219)
  lift+=.00173*sin(23.*a+phase)*u**3.1
  return (x+radius*cos(a),y+radius*sin(a)*.946,z+lift)
 start=len(b.v);b.v.append((x,y,z))
 span=tau if high else tau-r.uniform(.159,.314)
 for i in range(n+1):
  a=rot+span*i/n
  for j in range(1,rings+1):
   b.v.append(local(a,j/rings))
   if i:
    ix=len(b.v)-1
    if j==1:b.face((start,ix-rings,ix),c,True)
    else:b.face((ix-1-rings,ix-rings,ix,ix-1),c,True)
 if detail:
  # Ribs along the surface with progressively thinner secondary branches.
  for j in range(18 if high else 11):
   a=rot+span*j/(18 if high else 11)
   def line(a1,a2,f1,f2,width,rough=0.,segments=12):
    # Narrow strips sit just above the blade's central surface.
    i=len(b.v)
    for j in range(segments+1):
     t=j/segments
     w=width*(1.-t*.966)
     u=f1+t*(f2-f1)
     at=a1*(1-t)+a2*t+rough*sin(pi*t)
     if not high:at=max(rot+.018,min(rot+span-.018,at))
     e=w/(rad*max(.036,u))
     for sig in [-1,1]:
      xx,yy,zz=local(at+e*sig,u)
      b.v.append((xx,yy,zz+(.00047 if detail==2 else .000731)))
     if j:
      l=i+2*j;b.face((l-2,l,l+1,l-1),hm('叶脉'),True)
   line(a,a,.016,.997,.000837,segments=22 if detail==2 else 8)
   if detail==2 and (high or j>0):
    for k in range(1,6):
     u=.046+.137*k
     for sign0 in [-1,1]:
      line(a,a+sign0*.196,u,min(.972,u+.296),.000257,sign0*.024,9)
  b.sphere(x,y,z+.000341,.006,.006,.00129,hm('叶脉'),7,4)
  for i in range(39 if detail==2 else 11):
   a=rot+span*r.random();u=sqrt(r.random());rad0=r.uniform(.00077,.00321)
   v=local(a,u);b.sphere(*v,rad0,rad0*.78,.000753,hm(r.choice(['黄斑','菌斑','水斑'])),6,3)
  if dew:
   for i in range(21):
    a=rot+span*r.random();u=sqrt(r.random())*.855
    if i==0:u=.091
    xx,yy,zz=local(a,u)
    size=r.uniform(.000733,.00241) if i else .0059
    b.sphere(xx,yy,zz+.397*size,size,size,.886*size,hm('滚珠'),15 if i<2 else 9,9 if i<2 else 6)
 waterstats['荷叶' if high else '浮叶']+=1
def sway(ob,b,z,arm,phase,amplitude):
 ob.shape_key_add(name='无风',from_mix=False)
 pts=np.asarray(b.v,dtype=np.float32)
 # Rotate around the base of the stalk with a clamped, quadratic bend.
 floor=np.clip((pts[:,2]+.061)/(max(z,.16)+.061),0.,1.)
 dir0=np.array([cos(arm),sin(arm),0.],dtype=np.float32)
 for i in range(2):
  k=ob.shape_key_add(name=('微风','侧向回弹')[i],from_mix=False);k.slider_min=-1.;k.slider_max=1.
  delta=amplitude*(1 if not i else .39)
  if not i:vector=dir0
  else:vector=np.array([-dir0[1],dir0[0],0.],dtype=np.float32)
  p=pts+delta*(floor**1.63)[:,None]*vector[None,:]
  p[:,2]+=-.318*(delta**2/max(z,.16))*floor-.015*(np.dot(pts,vector))*floor**2
  k.data.foreach_set('co',p.ravel())
  for u in range(81):
   t=tau*u/80
   mag=.788*sin(t*3.+phase)+.171*sin(t*7.+.711)+.033*sin(9.*t+.1267)if not i else .64*sin(4.*t+phase+.966)+.35*sin(6.*t-.238)
   k.value=mag;k.keyframe_insert('value',frame=1+5*u)
  k.value=0.
 action(ob.data.shape_keys,'荷塘 · 微风下的花梗','BEZIER',True)
def hero(group,lotus):
 centre=HERO if lotus else PALE
 q=Frame(*centre)
 rec.chapter('荷塘 · '+('初绽'if lotus else'水面白莲'),'NELUMBO'if lotus else 'NYMPHAEA',q.xyz(0,0,.593 if lotus else .055),1.04 if lotus else .838,19 if lotus else 33,-101.,18,6,.176)
 r=Random(8233076 if lotus else 5237971);toolkit()
 z0=.593 if lotus else .018
 b=Mesh()
 if lotus:
  foliage0=[(-.178,.177,.212,.212,-1.167,2),(.169,-.162,.123,.156,.561,2),(-.366,.093,.316,.222,.406,1),(.371,.126,.439,.194,2.274,2),(-.141,.36,.625,.227,1.895,1),(.529,-.066,.192,.216,2.989,1),(-.473,-.216,.176,.291,3.46,1),(.06,.526,.384,.228,1.711,1),(-.048,-.484,.126,.183,.162,1),(-.31,-.531,.011,.212,.409,1)]
 else:
  foliage0=[(-.136,.047,.0063,.123,1.144,2),(.124,.169,.0078,.142,-2.719,2),(-.172,-.256,.0059,.147,.869,1),(-.037,.31,.0064,.118,.618,1),(.268,-.073,.0112,.151,-1.681,2),(.119,-.269,.0089,.123,2.169,1),(-.317,.25,.008,.181,-.641,1),(.427,.146,.0054,.115,2.814,1)]
 for x,y,z,rd,u,dt in foliage0:bladeleaf(b,r,x,y,z,rd,u,lotus and z>.06,dt,dt==2)
 q.put(b,('荷塘 · 折叶与水珠' if lotus else '睡莲 · 浮叶与水珠'),group)
 rec.take('使梗底植入淤泥，展开带叶脉的'+('伞形叶' if lotus else '浮叶'),7)
 b=Mesh()
 if lotus:
  for x,y,z,u0,sel in [(.229,.366,.496,-.35,0),(-.373,.473,.694,-.72,1),(.46,.534,.568,.81,2)]:
   stalk(b,r,(x,y,z),u0,.00674,detail=1)
   if sel==2:v0=len(b.v)
   openflower(b,r,(x,y,z),(.17,-.214,.961),True,2 if sel==2 else 1,.814,sel==0,sel==2)
 else:
  for x,y,k in [(-.392,.019,1),(.355,.336,0)]:
   stalk(b,r,(x,y,.019),-.873,.00476,detail=1)
   openflower(b,r,(x,y,.019),(-.043,-.129,.991),False,1,.848)
 ob=q.put(b,'荷塘 · 花苞和莲蓬'if lotus else'白睡莲 · 邻花',group)
 paint(b,ob)
 if lotus:perch=b
 rec.take('在花朵周围错开'+('嫩绿色莲蓬和含苞花蕾' if lotus else '第二组花和嫩梗'),6)
 b=Mesh()
 p=(0.,0.,z0)
 stalk(b,r,p,.044,.00707 if lotus else .00518,detail=2)
 zaxis=Vector((.054,-.346,.931)if lotus else(-.083,-.261,.965)).normalized()
 openflower(b,r,p,zaxis,lotus,2,1.044 if lotus else .984)
 nm='荷花 · 红边粉瓣' if lotus else '睡莲 · 浮水白莲'
 o=q.put(b,nm,group,info={'参考':'https://commons.wikimedia.org/wiki/File:Nelumbo-nucifera-3-_1200.jpg' if lotus else 'https://commons.wikimedia.org/wiki/File:2016_Kwiat_grzybieni_bia%C5%82ych_2.jpg','花型':'按同属植物参考，园内品种和具体花色为艺术推测。','花丝数':164 if lotus else 103,'层数':3 if lotus else 4})
 paint(b,o)
 rec.take('弯折单片花瓣，加入透光与渐色花脉，沿花盘排布花丝',7)
 sway(o,b,z0,.469,1.781 if lotus else .469,.0087 if lotus else .00274)
 rec.take('约束花梗的底部，让梢端在微风中轻轻回弹',6,True,True)
 print('HYDROPHYTE',nm,dict(waterstats),flush=True)
 if lotus:
  import skimmer
  skimmer.attach(group+'/莲蓬 · 红蜻',q,perch,v0)
def waterproof():
 import light
 grasscolours()
 g=LAND+'/荷塘测试'
 b=Mesh();b.block(-155.,174.883,4.542,120.,260.,1.318,'water')
 b.emit('花池 · 分区预览',g)
 hero(g,True);hero(g,False)


def pondarray(pg0,g,where,lotus):
 toolkit()
 variants={};hue=Random(77033 if lotus else 12273)
 def put(xx,yy,az,scale,key,det):
  tag=(key,det)
  nm=('荷塘' if lotus else '睡莲')+' · '+('岸边' if det else '池心')+' %02d'%(key+1)
  if tag not in variants:
   b=Mesh();r=Random((5881 if lotus else 7901)+391*key+det*53)
   spots=[]
   count0=2 if key%4==0 else 1 if key%4!=3 else 0
   for j in range(count0):
    x,y=(r.uniform(-.065,.083),r.uniform(-.061,.069)) if not j else (.478*r.choice([-1,1]),.234)
    z=r.uniform(.35,.73) if lotus else .018
    stalk(b,r,(x,y,z),r.uniform(-pi,pi),.0066 if lotus else .0051,detail=det)
    spots.append((x,y,.121 if lotus else .083))
    axis=Vector((r.uniform(-.164,.1),r.uniform(-.168,.201),.99)).normalized()
    openflower(b,r,(x,y,z),axis,lotus,det,r.uniform(.779,1.064),lotus and key==1,lotus and key==6)
   for idx in range(95):
    if len(spots)>=(11 if lotus else 16):break
    ang0=r.uniform(-pi,pi);rad0=r.random()**.5*(.843 if lotus else .72)
    x,y=rad0*cos(ang0),rad0*sin(ang0)
    rd=r.uniform(.104,.264) if lotus else r.uniform(.081,.167)
    if any(hypot(x-x0,y-y0)<(rd+size)*.946 for x0,y0,size in spots):continue
    h0=lotus and r.random()<.73
    z=r.uniform(.129,.566) if h0 else r.uniform(.004,.012)
    bladeleaf(b,r,x,y,z,rd,r.uniform(0,tau),h0,det)
    spots.append((x,y,rd))
   o=b.emit(nm,g,loc=(xx,yy,5.86),a=az)
   paint(b,o);o.scale=scale
   variants[tag]=o.data
  else:o=add_inst(variants[tag],nm,g,(xx,yy,5.86),az,scale)
  o['莲池分区']='荷塘' if lotus else '白睡莲'
  return o
 valid=pg0.buffer(-1.281);l,d,r,u=valid.bounds;centres=[]
 for i in range(744):
  xx,yy=hue.uniform(l,r),hue.uniform(d,u)
  cp=Point(xx,yy)
  if not valid.contains(cp):continue
  distance=hypot(xx-where[0],yy-where[1])
  if distance<1.416:continue
  if distance>3.87 and pg0.exterior.distance(cp)>3.415 and sin(.427*xx-.21*yy)+cos(.43*xx+.56*yy)<-.244:continue
  sc=hue.uniform(.748,1.132)
  if any((xx-x)**2+(yy-y)**2<.636*(scale+sc)**2 for x,y,scale in centres):continue
  key=hue.randrange(9)
  if distance<3.15 and key>3:key=key%3
  angle=hue.uniform(-pi,pi)
  put(xx,yy,angle,(sc,sc*hue.uniform(.918,1.057),hue.uniform(.787,1.251)),key if distance>3.17 else key%3,int(distance<3.17))
  centres.append((xx,yy,sc))
 print('POND CLUSTERS',g,len(centres),len(variants))
def garden(group):
 # The peony bed beside the inscribed wall is at the north-west corner,
 # adjoining the water lily pond. Only the species and approximate grouping
 # are reconstructed, not a surveyed distribution of individual plants.
 toolkit()
 pondarray(westpond,group+'/莲花池',PALE,False)
 rec.take('铺开浮叶白莲，避让岸石，在水面留出倒影',7)
 pondarray(eastpond,group+'/荷花池',HERO,True)
 rec.take('错落排布高茎荷花、花苞和莲蓬，留出开阔水面',7)
 hero(group+'/荷花池 · 近景',True)
 hero(group+'/莲花池 · 近景',False)

