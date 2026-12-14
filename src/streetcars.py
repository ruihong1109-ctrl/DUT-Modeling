"""Original, unbadged vehicles for the court and streets. Local heading +Y.
The same body and wheels are shared between car parks. Curved wheel arches,
profile splines, individual rims and recessed daylight openings are modelled in metres.
"""
from mobility import *
from scipy.interpolate import PchipInterpolator
from dataclasses import dataclass
from mathutils import Vector, Quaternion
from collections import Counter
import soil
def enamel():
 vehicle_materials()
 if 'coach' in mats:return
 material('coach','d5dad3',.274,.432)
 for name,c,rr,metal in [('inktrim','171e29',.374,.33),('doorjoint','192130',.281,.16),('lampRed','b81919',.211,.31),('lampIce','d8ecff',.192,.333),('lampAmber','e2820b',.191,.31),('evgreen','76b795',.377,.278),('asphaltblue','1c3950',.219,.619),('wheeldust','73777a',.642,.221),('wintergrey','7b7e7d',.244,.617)]:
  material(name,c,rr,metal)
 for k in ['pearlpaint','blackpaint','greypaint','tealpaint','redpaint','bluepaint','carwindow','wintergrey','asphaltblue','lampRed','lampIce']:
  s0=mats[k].node_tree.nodes['Principled BSDF']
  s0.inputs['Coat Weight'].default_value=.713
  s0.inputs['Coat Roughness'].default_value=.117 if k!='carwindow' else .057
@dataclass
class Style:
 model:str
 length:float
 width:float
 height:float
 wb:float
 radius:float
 bias:float
 ratio:float
 n:int
def carmodel(k):
 return [Style('三厢',4.676,1.809,1.435,2.737,.321,-.012,1.0,5),
  Style('旅行',4.524,1.837,1.599,2.691,.343,-.017,1.,6),
  Style('长轴距',4.873,1.849,1.479,2.821,.338,.009,1.,7)][k]
def wheels(b,k,lod):
 sty=carmodel(k);h=sty.radius;wide=.208+.008*k
 track=sty.width/2-wide/2-.036
 for end in (-1,1):
  y=sty.wb*.5*end+sty.bias
  b.tube((-track,y,h),(track,y,h),.054,'inktrim',7)
  for sg in (-1,1):
   x=sg*track
   def disk(a,d,r,m,n=28):
    b.tube((x+sg*a,y,h),(x+sg*d,y,h),r,m,n if lod else max(8,n//2))
   n=44 if lod else 24
   disk(-wide*.457,wide*.45,h*.943,'cycletire',n)
   torus(b,(x,y,h),h-.049,.049,'cycletire',pi/2,n,7)
   # Profile of a rounded shoulder, with a flat tread and narrow moulding lines.
   for fx in [-.36,.36]:
    torus(b,(x+fx*wide,y,h),h-.023,.023,'cycletire',pi/2,n,9 if lod else 4)
   disk(-wide*.336,wide*.336,h,'cycletire',n)
   face=wide*.489
   for frac in [.743,.877] if lod else [.76]:
    torus(b,(x+sg*wide*.448,y,h),h*frac,.013,'rubberside',pi/2,n,5)
   disk(face-.017,face,h*.701,'inktrim')
   disk(face-.007,face+.001,h*.572,'wheeldust')
   torus(b,(x+sg*(face+.007),y,h),h*.684,.014,'cyclealloy',pi/2,n,5)
   for j in range(sty.n):
    a=tau*j/sty.n
    p0=(x+sg*(face+.006),y,h)
    def pt(a,r,dx=0):
     return (p0[0]+dx*sg,y+h*r*cos(a),h+h*r*sin(a))
    b.beam(p0,pt(a,.45),.028,'cyclealloy',.043,up=(sg,0,0))
    for s0 in (-1,1):
     b.beam(pt(a,.337),pt(a+s0*.201,.67,.004),.019,'rims',.018,up=(sg,0,0))
    if lod:b.tube(pt(a,.143,.018),pt(a,.143,.027),.0081,'graphite',8)
   disk(face+.001,face+.022,.072,'rims',16)
   disk(face+.022,face+.029,.032,'graphite',12)
def spline(data):
 return PchipInterpolator([p[0]for p in data],[p[1]for p in data])
def profile(k):
 st=carmodel(k);y=st.length/2;w=st.width/2
 cabin=[(-.886,.02),(-.783,.104),(-.622,.487),(-.464,.877),(-.338,.962),(-.067,1.),(.112,.928),(.242,.634),(.437,.124),(.526,.034)] if k!=1 else [(-.934,.026),(-.868,.486),(-.769,.87),(-.66,.951),(-.319,.989),(-.008,1.),(.139,.94),(.25,.683),(.445,.142),(.521,.044)]
 taper=spline([(-1.,.741),(-.982,.836),(-.915,.939),(-.711,.994),(-.465,.974),(.057,.969),(.633,1.),(.861,.957),(.971,.864),(1.,.741)])
 belt=spline([(-1.,.679),(-.958,.823),(-.823,.91),(-.576,.929),(-.347,.91),(-.019,.872),(.342,.842),(.716,.793),(.943,.731),(1.,.588)])
 rise=spline(cabin)
 def shape(t):
  v=min(1.,max(t,-1.))
  width=float(taper(v))*w
  base=float(belt(v))*(1.067 if k==1 else 1.)
  r=float(rise(min(max(v,cabin[0][0]),cabin[-1][0])))
  crest=base+(st.height-base-.027)*r
  return v*y,width,base,crest,r
 return shape
def body(b,k,lod):
 st=carmodel(k);L=st.length*.5;w=st.width*.5;h=st.radius
 shape=profile(k)
 def rising(y):
  d=abs(abs(y-st.bias)-st.wb*.5)
  return h+sqrt(max(.0,(h+.047)**2-d*d)) if d<=h+.0471 else .168
 coords=set(np.linspace(-1.,1.,48 if lod else 27))
 for sg in (-1,1):
  cy=sg*st.wb*.5+st.bias
  for t in np.linspace(0.,pi,23 if lod else 11):coords.add((cy+cos(t)*(h+.047))/L)
  for s1 in (-1,1):coords.add((cy+s1*(h+.0475))/L)
 for v in [-.993,-.976,-.913,-.873,-.827,-.804,-.716,-.624,-.59,-.489,-.411,-.374,-.328,-.219,-.189,-.092,-.057,-.013,.011,.057,.093,.15,.212,.388,.433,.462,.924,.973,.994]:coords.add(v)
 data=[shape(t)for t in sorted(coords)]
 ax=st.wb*.5;indices={}
 b.block(0,0,.143,1.174,2*L-.361,.364,'inktrim')
 # The shell curves up around the tyres instead of trespassing through their discs.
 for sg in [-1,1]:
  lower=len(b.v)
  for j,(y,xm,z,roof,alpha) in enumerate(data):
   cut=rising(y)
   d=z-cut
   for dx,height in [(xm*.677,cut+.027),(xm-.034,cut),(xm-.009,cut+.047*d),(xm-.019,cut+.133*d),(xm-.021,cut+.452*d),(xm-.003,cut+.722*d),(xm-.001,z-.057),(xm-.012,z-.021),(xm*.958,z)]:
    b.v.append((dx*sg,y,height))
   if j:
    for g in range(8):
     a=lower+9*(j-1)+g
     fn=(a,a+9,a+10,a+1)
     b.face(fn if sg>0 else fn[::-1],'inktrim' if g==0 else 'coach',g>0)
  for side in (-1,1):
   yy=st.bias+side*ax;rr=h+.046
   P=[]
   for i in np.linspace(pi,0.,23 if lod else 12):
    y=yy+rr*cos(i)
    x=shape(y/L)[1]-.011
    P.append((sg*x,y,h+rr*sin(i)))
   b.rail([(P[0][0],P[0][1],.173),*P,(P[-1][0],P[-1][1],.174)],.022 if k==1 else .014,'inktrim' if k==1 else 'coach',7 if lod else 4)
  b.block(sg*(w-.061),st.bias,.163,.073,st.wb-2*h-.119,.064,'inktrim')
  b.block(sg*(w-.046),st.bias,.211,.056,st.wb-2*h-.119,.039,'wintergrey')
  # Side glazing, separated into three openings by the black centre pillar.
  outer=len(b.v)
  for j,(y,xm,z,roof,alpha) in enumerate(data):
   l0=max(.01,roof-z)
   rr=.958-.199*alpha
   for f,xf in [(0,.958),(.047,.954),(.111,.949),(.756,rr+.092*alpha),(.884,rr+.041*alpha),(.948,rr+.022*alpha),(1.,rr)]:
    b.v.append((xf*xm*sg,y,z+l0*f))
   if j:
    u=(data[j-1][0]+y)/(2*L)
    window=(-.617 if k!=1 else -.776)<u<.382 and alpha>.153
    for g in range(6):
     col='coach'
     if window:
      col=('rims','inktrim','carwindow','carwindow','inktrim','coach')[g]
      if -.112<u<-.061 or -.521<u<-.474 and k==1:col='inktrim'
      if u>.329 and g>3:col='coach'
     a=outer+7*(j-1)+g;f=(a,a+7,a+8,a+1)
     b.face(f if sg>0 else f[::-1],col,True)
  if lod:
   for u in [-.456,-.106,.306]:
    y0,xm,z,roof,alpha=shape(u)
    b.rail([(sg*(xm-.001),y0,z-.053),(sg*(xm+.001),y0,z-.149),(sg*(xm-.017),y0-.032,z-.451),(sg*(xm-.013),y0-.041,.29),(sg*(xm-.005),y0-.046,.218)],.0046,'doorjoint',6)
   for u in [-.39,-.046]:
    y0,xm,z,roof,alpha=shape(u)
    b.sphere(sg*(xm-.004),y0,z-.117,.021,.102,.024,'wintergrey',10,6,True)
  y0,xm,z,roof,alpha=shape(.245)
  p=(sg*xm*.908,y0,z+.023);q=(sg*(xm+.086),y0-.089,z+.134)
  b.tube(p,q,.034,'inktrim',8,.019)
  b.sphere(*q,.118,.073,.063,'coach',12,6)
  b.sphere(q[0],q[1]-.047,q[2],.093,.035,.047,'carwindow',12,6)
 # Cross-car curvature gives a sharply defined shoulder to the windscreen and rear window.
 top=len(b.v);N=23 if lod else 13
 for j,(y,xm,z,roof,alpha) in enumerate(data):
  rr=.958-.199*alpha
  for i in range(N):
   a=i*2/(N-1)-1.
   b.v.append((xm*rr*a,y,roof+.027*(1.-a*a)))
   if i and j:
    u=(y+data[j-1][0])/(2*L);m='coach'
    if ((-.735<u<-.429 if k==0 else -.93<u<-.776 if k==1 else -.735<u<-.429) or .155<u<.427)and 1<i<N-1:m='carwindow'
    if k==2 and -.312<u<.057 and i>=2 and i<N-1:m='asphaltblue'
    a0=top+N*(j-1)+i-1
    b.face((a0,a0+1,a0+N+1,a0+N),m,True)
 # Front and rear fascia: plate recess, lamps, grille and lower splitter.
 for sg in [-1,1]:
  y,x,z,roof,_=shape(sg)
  b.block(0.,y-sg*.042,.165,2*x-.041,.086,roof-.165,'coach')
  for i in range(12):
   a,b1=i/6-1.,(i+1)/6-1.
   b.poly([(a*x,y,.434),(b1*x,y,.434),(b1*x*.952,y,roof+.027*(1-b1**2)),(a*x*.952,y,roof+.027*(1-a**2))],'coach')
  b.block(0.,y-sg*.011,z-.085,2*x-.102,.065,.043,'inktrim')
  if sg==1:
   b.block(0.,y+.031,z-.105,1.02,.044,.022,'rims')
   b.sphere(0,y+.064,z-.064,.048,.012,.038,'wintergrey',11,6)
  b.block(0.,y-sg*.082,.161,2*x+.012,.192,.061,'inktrim')
  b.block(0.,y-sg*.032,.212,2*x+.039,.104,.11,'coach')
  if sg==1:
   b.block(0.,y+.008,.295,1.086,.044,.244,'inktrim')
   for j in range(5):b.block(.0,y+.031,.322+j*.044,1.061-j*.044,.008,.009,'wintergrey')
  b.block(0.,y+sg*.043,.342,.463,.018,.164,'inktrim')
  b.block(0.,y+sg*.054,.353,.437,.009,.143,'plateblue'if k!=1 else 'evgreen')
  for side in [-1,1]:
   # Tapered lamp masks wrap around the fillet. Separate bright ribbon,
   # recessed lens, bronze turn indicator and an outer seam.
   lamp='lampIce' if sg==1 else 'lampRed'
   P=[(.427,y+.027*sg,z-.084,.054),(.48,y+.027*sg,z-.089,.107),(.614,y+.026*sg,z-.065,.126),(.681,y+.003*sg,z-.038,.134),(.766,y-.057*sg,z+.006,.103),(.842,y-.153*sg,z+.071,.069),(.875,y-.296*sg,z+.112,.004)]
   withrim=[]
   for a0,a1 in zip(P,P[1:]):
    def point(item,up,th=.0):
     x0,y0,z0,sz=item
     u=max(0.,min(1.,(x0-.621)/.207))
     return (side*(x0+u*th),y0+sg*th*(1-u),z0+up*sz)
    for l1,l2,m1,t0 in [(-.559,.584,'inktrim',0.),(-.447,.445,lamp,.004),(.193,.375,'lampIce' if sg>0 else 'lampRed',.012)]:
     if a1[0]>.805 and t0>.009:m1='lampAmber'
     b.poly([point(a0,l1,t0),point(a1,l1,t0),point(a1,l2,t0),point(a0,l2,t0)],m1)
    for f in [-.538,.578]:
     b.beam(point(a0,f,-.014),point(a1,f,-.014),.061,'wintergrey',.011)
   if lod:
    b.sphere(.559*side,y+.031*sg,z-.078,.041,.012,.039,'lampIce' if sg==1 else 'lampRed',11,6)
    b.sphere(.636*side,y+.024*sg,z-.063,.036,.012,.038,'lampIce' if sg==1 else 'lampRed',11,6)
   if sg==1:
    b.block(side*(x-.105),y+.014,.256,.145,.028,.065,'inktrim')
    b.block(side*(x-.105),y+.033,.274,.117,.018,.027,'lampIce')
   else:
    b.tube((side*.447,y,.219),(side*.447,y-.055,.219),.047,'rims',9)
    b.tube((side*.447,y-.049,.219),(side*.447,y-.059,.219),.039,'black',9)
 if k==1:
  for sg in (-1,1):
   b.rail([(sg*.512,y,x+.024)for y,x in [(-1.543,1.459),(-1.338,1.576),(-.41,1.61),(.27,1.556)]],.029,'wintergrey',7)
   b.tube((sg*.51,-.392,1.561),(sg*.51,-.392,1.638),.032,'inktrim',7)

shared={};painted=Counter();lots=[]
def setcar(q,k,group,paint,lod=1,normal=None):
 enamel()
 key=(k,lod);sty=carmodel(k);name='停靠 · '+sty.model+' %03d'%(len(lots)+1)
 if key not in shared:
  b=Mesh();body(b,k,lod);wheels(b,k,lod)
  ob=q.put(b,name,group)
  shared[key]=ob.data
  ob.data['轴距 m']=sty.wb
  ob.data['形态']='按同级车尺寸推定，车头与车窗为原创外形'
  ob.data['底盘长 m']=sty.length
 else:ob=add_inst(shared[key],name,group,(q.x,q.y,q.z),q.a)
 # An object override lets the paint differ even though the geometry is linked.
 for ix,m in enumerate(ob.data.materials):
  if m==mats['coach']:
   ob.material_slots[ix].link='OBJECT'
   ob.material_slots[ix].material=mats[paint]
 if normal:soil.hillslope(ob,normal,q.a)
 ob['轮胎半径']=sty.radius;ob['轴距']=sty.wb
 ob['原型']=sty.model
 painted[paint]+=1
 lots.append((q,k,ob.name))
 return ob
def proof():
 b=Mesh();b.block(0,0,-1.276,151,121,1.276,'asphalt')
 for j in range(4):b.block(2.618*(j-1.5),0,0,.097,5.346,.014,'mark')
 b.emit('试拍停车坪',ANIM)
 for k,col in enumerate(('pearlpaint','greypaint','bluepaint')):setcar(Frame((k-1)*2.618,.0,.0,0.),k,ANIM,col)
def park(only=None,lod=1):
 r=Random(73755);nc=0
 for x,y,z,a,zone in carsites:
  if only and zone!=only:continue
  k=r.choice([0,0,0,1,1,2]);color=r.choice(['pearlpaint','pearlpaint','blackpaint','blackpaint','greypaint','pearlpaint','wintergrey','bluepaint','tealpaint','pearlpaint'])
  q=Frame(x,y,z,a)
  sty=carmodel(k)
  if any(hypot(x-c.x,y-c.y)<1.973 for c,_,name in lots):continue
  tilt=None
  if '海川' in zone:
   z0x=zgrid(np.asarray([q.x-.15,q.x+.15,q.x,q.x]),np.asarray([q.y,q.y,q.y-.15,q.y+.15]))
   tilt=Vector((z0x[0]-z0x[1],z0x[2]-z0x[3],.3)).normalized()
  setcar(q,k,zone+'/车辆',color,lod,tilt)
  nc+=1
 print('STREETCARS',nc,len(shared),painted,flush=True)
 return nc

