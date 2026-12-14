"""Waterbird detailing. Parametric breast and scapular surfaces support feather
tracts, with a separate succession of rings for the continuous neck and head.
All coordinates are in metres, beak pointing along X, resting waterline at z=0.
"""
from motion import *
from valley import curve
import down
from botany import strand
from scipy.interpolate import PchipInterpolator
def feathers():
 if '幼绒0'in mats:return
 for palette,cs in {
 '幼绒':'141217 201c1f 282427 302b2a 352f2d 413833 48423e 65544a',
 '羽缘':'4b4546 4d4744 635955 6c615a 7a6c61 897e73',
 '斑羽':'292623 372e28 4f4135 69523e 74653e 867552 948765 a09076 ad997b',
 '雌鸭':'43382b 715542 47372c 916e46',
 '嘴壳':'a32026 e33238 ee4842 c4282f cf3736 f5ede5 a9848a 4a3c3f',
 '绿头':'07211f 0e332f 0e3e39 104747 145146 245844',
 '虹膜':'622820 d14421 f77241 160e11 f9eee3',
 '胸羽':'322118 472e22 57372a 573c31 644439 855843',
 '覆羽':'424046 535453 686869 828486 968e8a a69c94 b6ada7 c2bcb3 d0cbc4',
 '水禽翅':'23242e 262638 162739 233450 30469c 4354b2 fffdf0'
 }.items():
  for i,c in enumerate(cs.split()):
   key=palette+str(i)
   if palette=='虹膜':material(key,c,.114,.046,.0,.0,1,0,True)
   elif palette=='嘴壳':material(key,c,.284,.017,.0,.238,277.33,.00021,True)
   else:
    m=material(key,c,.664,.0,.0,.471,297.48,.000758)
    p=m.node_tree.nodes.get('Principled BSDF')
    p.inputs['Sheen Weight'].default_value=.0277 if palette not in ('羽缘','覆羽') else .058
    p.inputs['Sheen Roughness'].default_value=.53
    if palette=='绿头':
     p.inputs['Coat Weight'].default_value=.173
     p.inputs['Coat Roughness'].default_value=.238
     p.inputs['Thin Film IOR'].default_value=1.46
     p.inputs['Thin Film Thickness'].default_value=447
def surface(b,sections,m,n=34,sub=4,crown=None):
 # Endpoint-preserving radius interpolation gives an ovoid rather than a chain of spheres.
 ss=np.array(sections);xx=ss[:,0]
 spline=PchipInterpolator(xx,ss[:,1:],axis=0)
 qx=np.interp(np.arange((len(xx)-1)*sub+1)/sub,np.arange(len(xx)),xx)
 c=spline(qx);start=len(b.v)
 for j,(x,v)in enumerate(zip(qx,c)):
  y,z,w,h=v
  for k in range(n):
   a=k*tau/n
   b.v.append((x,y+w*cos(a),z+h*sin(a)))
   if j:
    i=start+(j-1)*n+k;l=start+(j-1)*n+(k+1)%n
    b.face((i,l,l+n,i+n),crown(x,cos(a),sin(a))if crown else m,True)
 b.face(range(start+n-1,start-1,-1),m)
 b.face(range(len(b.v)-n,len(b.v)),m)
 return spline
def covert(b,root,tip,lateral,fall,w,arching,main,edge=None,n=4):
 # Convex feather with a swept tip; first row extends underneath its neighbours.
 base=Vector(root);v=Vector(tip)-base
 if v.length<.001:return
 side=Vector(lateral).normalized();norm=Vector(fall).normalized()
 k=len(b.v);ring=5 if n>4 else 3
 for j in range(n+1):
  t=j/n
  centre=base+v*t+norm*(arching*(4*t*(1.-t)))
  wid=w*(.223+.827*sin(pi*t**1.296)**.502) if n!=8 else w*(.434+.566*sin(pi*t**1.229)**.66)
  for i in range(ring):
   u=2*i/(ring-1)-1.
   dx=(-.127 if n!=8 else -.079)*u*u*(t**1.84)
   b.v.append(tuple(centre+side*(u*wid)+norm*(.106*wid*(1-u*u))+v*dx))
   if i and j:
    a0=k+(j-1)*ring+i-1
    idx=(a0,a0+ring,a0+ring+1,a0+1)
    if v.cross(side).dot(norm)<0:idx=idx[::-1]
    b.face(idx,main,True)
 if edge:
  j0=len(b.v)-ring
  for j in range(ring):
   b.v.append(tuple(Vector(b.v[j0+j])+v*.019-norm*.00048))
  for j in range(ring-1):
   ii=j+j0
   poly=(ii,ii+ring,ii+ring+1,ii+1)
   b.face(poly[::-1] if v.cross(side).dot(norm)<0 else poly,edge,True)
def swan_back(b,k=0):
 r=Random(11290+119*k)
 m='幼绒2'
 body=surface(b,[(-.557,0,.076,.003,.007),(-.495,0,.062,.069,.042),(-.406,0,.059,.109,.098),
 (-.281,0,.046,.163,.143),(-.16,0,.033,.188,.178),(-.021,0,.02,.192,.162),
 (.091,0,.012,.173,.132),(.196,0,.011,.143,.094),(.274,0,.017,.094,.071),
 (.319,0,.043,.061,.048),(.346,0,.048,.007,.01)],m,36,4)
 down.coat(b,body,k,covert)
 # Short overlapping tail fans taper down almost to the waterline.
 for j in range(15):
  t=(j-7)/7.;y=.097*t
  covert(b,(-.312,y,.11),(-.571+.051*abs(t),y*1.03,.084+.012*cos(j)),(.156*t,1.,0.),(0,0,1),.027,.046,'幼绒'+str(r.randrange(4)),'羽缘1',5)
 wings=len(b.v)
 ss=[(-.443,.009,.126,.051,.018),(-.369,.061,.131,.09,.053),(-.247,.087,.135,.098,.095),
    (-.148,.096,.124,.102,.117),(-.06,.101,.104,.101,.125),(.041,.102,.083,.086,.101),
    (.15,.082,.055,.068,.049),(.209,.072,.031,.019,.009)]
 spline=PchipInterpolator(np.asarray(ss)[:,0],np.asarray(ss)[:,1:],axis=0)
 def shell(x,a,s,offset=0.):
  y,z,w,h=map(float,spline(x))
  return np.array((x,s*(y+cos(a)*(w+offset)),z+sin(a)*(h+offset)))
 for s0 in [-1,1]:
  surface(b,[(x,y*s0,z,w,h)for x,y,z,w,h in ss],m,22,3)
  # Five offset rows seen from the water and five across the upper scapular area.
  for row in range(11):
   a=-.74+row*.313
   for j in range(18):
    x=.16-.029*j-.014*(row%2)+r.uniform(-.008,.008)
    length=.078+.023*(1+sin(a))+.015*r.random()
    x0=min(.195,x+.55*length);x1=max(-.432,x-.519*length)
    phi=a+r.uniform(-.077,.086)
    root=shell(x0,phi,s0,-.011)
    tip=shell(x1,phi-.054,s0,.006+.005*r.random())
    norm=(0,cos(a)*s0,sin(a));side=(0,-sin(a)*s0,cos(a))
    shade=r.choice([0,1,1,2,2,2,3,3,4,4,5])
    if x>0.:shade=min(5,shade+1)
    edge='羽缘'+str(r.randrange(1,5)) if -1.<a<2.51 else None
    covert(b,root,tip,side,norm,.018+r.random()*.009,.007,'幼绒'+str(shade),edge,5)
  down.whitebar(b,spline,s0,k,covert)
  down.taper(b,r,k,s0,covert)
 return wings,len(b.v)
def eye(b,x,y,z,sw):
 for sg in [-1,1]:
  iris='虹膜1' if sw else '虹膜0'
  p=(x,y*sg,z)
  b.sphere(*p,.0107,.00521,.01021,'虹膜3',16,9)
  b.sphere(x+.00022,(y+.00244)*sg,z+.00016,.00939,.00354,.00938,iris,18,10)
  if sw:b.sphere(x+.0003,(y+.00321)*sg,z+.00005,.00816,.00317,.00804,'虹膜2',20,11)
  b.sphere(x+.00039,(y+.00439)*sg,z+.00042,.00563,.00223,.00588,'虹膜3',14,8)
  b.sphere(x+.0026,(y+.00627)*sg,z+.00246,.00113,.00067,.00113,'虹膜4',7,5)
def skull(b,p,dip,sw=True,male=True,ink=False):
 # Beak lamellae, pale subterminal band, nail, nostrils and eye-rings.
 k=len(b.v);color=('幼绒1'if sw else '绿头2'if male else '雌鸭2')
 spline_head=surface(b,[(-.071,0,-.003,.009,.013),(-.05,0,-.001,.035,.034),(-.029,0,.001,.043,.042),
 (.0,0,.003,.052,.053),(.027,0,.001,.05,.05),(.058,0,-.006,.041,.036),(.076,0,-.014,.027,.021),(.081,0,-.018,.007,.012)],color,28,4)
 down.headcap(b,spline_head,sw,male,ink,covert)
 eye(b,.023,.0481,.007,sw)
 mat='嘴壳1' if sw else '幼绒6' if ink else 'ducky'
 crown=lambda x,cos0,sin0:('嘴壳5' if x>.132 and x<.148 else '嘴壳6' if x>.148 else '嘴壳3'if sin0<-.36 else '嘴壳2' if sin0>.81 else mat) if sw else ('嘴壳7' if x>.154 else mat)
 collar=[(.037,0,-.009,.021,.013),(.058,0,-.009,.027,.031),(.074,0,-.011,.029,.032),(.085,0,-.018,.029,.025),(.097,0,-.023,.028,.02),(.124,0,-.029,.022,.016),(.133,0,-.032,.022,.014),(.148,0,-.033,.022,.012),(.156,0,-.035,.017,.009),(.163,0,-.041,.007,.007)]
 if not sw:collar=[(x,y,z*.61+.002,w*(1+.38*(i/len(collar))**2),h*.747)for i,(x,y,z,w,h)in enumerate(collar)]
 surface(b,collar,mat,20,4,crown)
 for d in [-1,1]:
  b.sphere(.104,d*.0224,-.015 if sw else -.009,.0084,.0036,.0041,'虹膜3',10,6)
  strike=[(.082,d*.0276,-.023),(.095,d*.0278,-.029),(.129,d*.0224,-.035),(.148,d*.0211,-.039),(.157,d*.0154,-.042)]
  if not sw:strike=[(x,y*(1.08+.28*i/len(strike)),z*.61+.004)for i,(x,y,z)in enumerate(strike)]
  strand(b,strike,.00102,'虹膜3',5)
  if sw:
   strand(b,[(.019,d*.048,.009),(.036,d*.047,.007),(.055,d*.04,-.0008),(.066,d*.029,-.001)],[.0024,.0031,.0067,.0096],'嘴壳3',7)
  elif not male:
   strand(b,[(-.051,d*.028,.003),(-.019,d*.0475,.011),(.017,d*.05,.009),(.054,d*.042,.009)],[.0062,.0056,.0036,.004],'雌鸭3',6)
 c0=cos(dip);s0=sin(dip)
 for i in range(k,len(b.v)):
  x,y,z=b.v[i]
  b.v[i]=(p[0]+x*c0+z*s0,p[1]+y,p[2]+z*c0-x*s0)
def swan(b,k):
 wings=swan_back(b,k);start=len(b.v)
 r=Random(4795+k*3981)
 # Every ring has the same number of vertices and follows the local tangent.
 # Scale the taper along arc length; slightly tucked throat under the head.
 outlines=[
 [(.239,.032),(.259,.098),(.191,.211),(.102,.364),(.101,.513),(.124,.631),(.149,.697),(.202,.727),(.247,.709)],
 [(.248,.027),(.265,.079),(.264,.177),(.224,.314),(.197,.474),(.17,.637),(.169,.746),(.214,.785),(.264,.776)],
 [(.258,.037),(.262,.124),(.212,.213),(.166,.289),(.161,.443),(.202,.59),(.244,.647),(.291,.651),(.339,.632)]]
 outline=outlines[k%3];neck=curve(outline,.0144)
 pts=[(x,.013*sin((z-.07)*6.47),z)for x,z in neck.coords]
 widths=[.0314+.0615*exp(-u*4.333)+.0116*exp(-(u-.954)**2*289)for u in np.linspace(0,1,len(pts))]
 strand(b,pts,widths,'幼绒1',26)
 down.cervix(b,r,pts,widths,covert)
 skull(b,pts[-1],[.336,.114,.284][k%3])
 return (wings,start,len(b.v),pts[-1])

def mallard(b,k):
 male=k in (2,5);dark=k in (4,5)
 body=['胸羽1','胸羽4','覆羽6','幼绒2']if male else ['雌鸭0','斑羽1','斑羽3','斑羽5']
 if dark:body=['幼绒0','幼绒1','幼绒2','幼绒4']
 # Grey flanks, a very dark tail with a pale rim, and a warm chest.
 xs=[(-.453,0,.118,.007,.009),(-.387,0,.073,.094,.073),(-.321,0,.038,.143,.099),(-.247,0,.021,.175,.139),
 (-.11,0,.028,.191,.174),(.041,0,.021,.191,.167),(.164,0,.018,.154,.143),(.256,0,.021,.142,.131),(.328,0,.038,.069,.079),(.352,0,.054,.006,.008)]
 def tone(x,cos0,sin0):
  if x<-.319:return '幼绒1'if male else body[1]
  if x>.145:return body[1]
  return body[2]
 main=surface(b,xs,body[2],30,3,tone)
 down.coat(b,main,k,covert,True,male,dark)
 for j in range(9):
  v=(j-4)/4.
  covert(b,(-.258,.081*v,.078),(-.467+.047*v*v,.104*v,.122),(.078*v,1,.0),(0.,0.,1.),.034,.019,body[0],'覆羽8'if male and not dark else body[2],4)
 if male:
  for i in range(3):
   y=(i-1)*.019
   strand(b,[(-.26,y,.151),(-.322,y,.155),(-.366,y,.184),(-.371,y,.198),(-.352,y,.217),(-.335,y,.22)],[.011,.013,.011,.0081,.005,.0017],'幼绒1',6)
 wings=len(b.v);r=Random(17912+k)
 for sg in [-1,1]:
  down.sailduck(b,sg,r,male,dark,body,covert,surface)
 i0=len(b.v)
 outline=curve([(.183,.073),(.181,.122),(.174,.173),(.211,.241),(.231,.276),(.242,.277)],.017)
 pts=[(x,0,z)for x,z in outline.coords]
 for j,(a0,a1,m) in enumerate([(0,8,body[1]),(7,9,'swanwhite'if male and not dark else body[0]),(8,len(pts),'绿头1'if male else body[1])]):
  v=pts[a0:a1]
  if len(v)<2:continue
  strand(b,v,[.084-.037*((a0+i)/len(pts)) for i in range(len(v))],m,15)
 i=len(b.v);skull(b,(.0,0.,.0),.173,False,male,dark)
 origin=np.asarray(pts[-1])
 b.v[i:]=list(map(tuple,np.asarray(b.v[i:])*1.45+origin))
 return ((wings,i0),i0,len(b.v),pts[-1])
def bends(ob,indices,k,fps):
 # The head and bill rotate as a unit. Blend towards the breast with a C1
 # falloff along the length of the neck. Wing lift and wake are independent.
 (lo,hi),start,end,point=indices
 ob.shape_key_add(name='游姿 · 原位',from_mix=False)
 base=np.empty((len(ob.data.vertices),3),np.float32)
 ob.data.vertices.foreach_get('co',base.ravel())
 def smooth(t):
  t=np.maximum(0.,np.minimum(1.,t))
  return t*t*(3.-2.*t)
 def bend(name,V,period,phase,style=0):
  key=ob.shape_key_add(name=name,from_mix=False)
  key.data.foreach_set('co',V.astype('f').ravel());key.slider_min=-1.
  for j in range(33):
   v=sin(tau*j/32+phase)
   if style==1:v=.5+.5*v
   if style==2:v=.677*sin(tau*j/32+phase)+.243*sin(tau*3*j/32+phase*.843)
   key.value=v;key.keyframe_insert('value',frame=1+round(period*fps)*j/32)
  key.value=0
 x,y,z=base[start:end].T
 swan=k in (0,1,6)
 a0,b0,h0=point
 w=smooth((z-.091)/(h0-.188))
 for a in [0,1]:
  v=base.copy()
  if a==0:
   t=(.31 if swan else .46)
   dx=x-(a0-.105);dy=y-b0
   v[start:end,0]+=w*((cos(t)-1)*dx-sin(t)*dy)
   v[start:end,1]+=w*(sin(t)*dx+(cos(t)-1)*dy+.023)
   bend('随行回望',v,7.134+.621*k,k*2.849,2)
  else:
   t=.211 if swan else .141
   dx=x-a0;dz=z-h0
   v[start:end,0]+=w*((cos(t)-1)*dx+sin(t)*dz+.035)
   v[start:end,2]+=w*(-sin(t)*dx+(cos(t)-1)*dz-.026)
   bend('轻轻低头',v,4.639+.117*k,k*3.891,1)
 v=base.copy()
 w=smooth((v[lo:hi,2]-.102)/.156)
 v[lo:hi,2]+=w*.012;v[lo:hi,1]*=1+w*.071
 v[:end,2]+=np.clip(v[:end,2]*12.,.0,1.)*.0043
 bend('浮沉与理翅',v,1.652+.071*k,k*1.224)
 v=base.copy()
 # Wavelets move backwards with respect to the flock's forward motion.
 v[end:,2]+=.00146*np.sin(base[end:,0]*27.)-.00113
 v[end:,0]-=.013
 bend('尾迹',v,.787+.04*k,k*2.017,1)
 action(ob.data.shape_keys,ob.name+' · 颈羽与涟漪','LINEAR',True)

