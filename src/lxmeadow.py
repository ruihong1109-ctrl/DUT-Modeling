"""The first 30 cm of the dolly back from the lawn of Lingxi Library.
Widths are SI. The near pappus uses the morphology of a common dandelion
(Cummins et al., 2018) as a guide, not a botanical identification of this lawn.
The root points use the exact plane of the hand-laid soil mesh.
"""
from lxcourt import *
from botany import strand,blade,epiphyte
from pointlibrary import SourceSet
from collections import Counter,defaultdict
from mathutils import Vector
g=G2+'/蒲公英与禾草'
morph='https://elifesciences.org/articles/81962'
fruits='https://www.iplant.cn/frps/pdf/80%282%29/031a.PDF'
tag=Counter()
e3=Vector((0,0,1))
e1=Vector((1,0,0))
names=('场外','草地','近景','微距')
def coat():
 if '白绒0' in mats:return
 groundscatter.grassmat()
 for k,p,thin in [('白绒','fefdf2 eeece6 ffffff faf9fa f6f6f2',.394),('瘦果','91632b 82572c a07d4a 664821 b09559',.167),
   ('蒲公英叶','3b6125 3b6521 4f7224 4a7b26 4c8127 769435 83a53c 9daa3a 7a8d2f',.252),
   ('舌状花','e89608 ffb606 ffcf00 ffe01e ffed45 ffd82a ffea2a',.216)]:
  for j,c in enumerate(p.split()):arbor.foliage(k+str(j),c,thin)
 for k,p,t in [('花托','e3d6a1',.077),('花葶','8f9c35',.036),('萼尖','647223',.042),('果喙','e9e6d1',.156),('中脉','a9bf55',.012),('花葶紫','78623a',.032)]:
  arbor.foliage(k,p,t)
def ribbon(b,rings,m):
 i=len(b.v)
 for j,(p,w)in enumerate(rings):
  b.v.extend([tuple(p-w),tuple(p+w)])
  h=i+j*2
  if j:b.face((h-2,h-1,h+1,h),m,True)
def serrated(b,r,start,a,l,w,h,k,tilt=.0):
 # Torn lanceolate leaf folded on a pale midrib. The two sides are independent.
 u=Vector((cos(a),sin(a),0));v=e3.cross(u)
 sag=r.uniform(.011,.044);side=r.uniform(-.13,.13)*l
 def at(t):
  return start+u*(l*t)+v*(side*t*t)+e3*(h*t+4*t*(1-t)*sag)
 n=4+r.randrange(3)
 A=r.random()*3.143
 def edge(ts,d):
  out=[]
  for t in ts:
   ed=sin(pi*max(.001,(t-.07)/.93))**.594 if t>.07 else 0.
   wid=w*(.067+.31*ed+.143*t)
   var=(.84-.38*cos(2*pi*t*n+A+.5*d))
   c=at(t)
   p=c+v*(wid*var*d)+e3*(wid*(.299+d*tilt+.284*cos(9*t+d*2.49)))
   out.append((p,c))
  return out
 m='蒲公英叶'+str(k)
 for d in [-1,1]:
  i=len(b.v)
  for j,(p,c)in enumerate(edge([0.,.039,.097]+[.129+.859*(j+.11*d)/(3*n) for j in range(3*n)]+[1.],d)):
   if j==3*n+3:p=c+v*(d*.000143)
   elif j>=3 and j%3==1:p=p-u*(l*r.uniform(.027,.064))+(p-c)*.193
   b.v.extend((tuple(c),tuple(p)))
   if j:
    q=i+2*j;fc=(q-2,q,q+1,q-1)
    b.face(fc if d==1 else fc[::-1],m,True)
 ts=[i/11 for i in range(12)]
 strand(b,[at(t) for t in ts],[.00068*(1-.943*t)for t in ts],'中脉',4)
def basal(b,r,level):
 n=[4,6,10,14][level]
 for j in range(n):
  a=j*2.39996323+r.uniform(-.251,.251)
  l=r.uniform(.076,.166);w=r.uniform(.011,.028)
  h=r.uniform(.019,.114)*(1.38-.83*j/n)
  key=r.randrange(0,6)
  if level>=2:
   serrated(b,r,Vector((0,0,.001)),a,l,w,h,key,r.uniform(-.45,.45))
  elif level:epiphyte(b,0,0,.001,a,w,l,h,'蒲公英叶'+str(key),.023)
  else:blade(b,0,0,-.006,a,w,l,h+.051,.043,'蒲公英叶'+str(key),2)
def axis(b,r,h,level,drift=(0,0)):
 pts=[]
 d=Vector((*drift,0))
 bow=Vector((r.uniform(-.018,.018),r.uniform(-.013,.013),0))
 n=[2,4,8,16][level]
 for j in range(n+1):
  t=j/n
  pts.append(e3*(h*t-.021*(1-t))+(3*t*t-2*t*t*t)*d+sin(t*pi)*(1.-t*t)*bow)
 strand(b,pts,[.00246*(1-.38*t+.09*t**8)for t in np.linspace(0.,1.,n+1)],'花葶' if r.random()>.217 else '花葶紫',[4,5,8,12][level])
 return pts[-1]
def centre(b,r,p,level,yellow=False):
 b.sphere(*p,.00441,.00441,.00361 if yellow else .00404,'舌状花2' if yellow else '花托',*( [(6,3),(8,4),(12,8),(22,13)][level]))
 n=[0,7,15,23][level]
 for j in range(n):
  a=j*2.3999+r.uniform(-.096,.096)
  size=r.uniform(.0083,.0138);w=.00127*r.uniform(.51,1.5)
  u=Vector((cos(a),sin(a),0));v=e3.cross(u)
  end=size*r.uniform(.351,.933)
  ribbon(b,[(p-e3*.0019+u*.0011,v*.00029),(p+u*.00441-e3*.0037,v*w),
     (p+u*end-e3*(size*.733),v*(w*.684)),(p+u*(end*.928)-e3*size,v*.000064)],'萼尖'if j%3 else '蒲公英叶5')
def yellow(b,r,p,level):
 centre(b,r,p,level,True)
 for row in range([2,3,4,5][level]):
  t=row/5.;n=max(6,round((1.-.42*t)*[9,14,19,29][level]))
  for j in range(n):
   a=(j+.5*row)*tau/n+r.uniform(-.063,.063)
   u=Vector((cos(a),sin(a),0));v=e3.cross(u)
   l=r.uniform(.014,.018)*(1.-t)
   h=r.uniform(.0033,.0041)+sin(pi*t*.97)*.00423
   w=r.uniform(.00049,.00113)*(1.56 if level<2 else 1.)
   tip=p+u*(l+.00226)+e3*h
   m='舌状花'+str(r.choice([4,5,6,3,3,4]if row<2 else[0,1,2,3]))
   ribbon(b,[(p+u*.0016,v*.00031),(p+u*(l*.393+.0011)+e3*(h*.266),v*(w*.613)),
     (tip-e3*.00061-u*.0006,v*w),(tip,v*(w*.816))],m)
   if level==3:
    for d in [-2,-1,0,1,2]:
     pos=tip+v*(.301*w*d)
     b.poly([tuple(pos-v*.000193),tuple(pos+v*.000195),tuple(pos+u*.000291+e3*.000273)],m)
def wisp(b,r,p,tip,normal,width,m):
 side=normal*width*.5
 b.poly([tuple(p-side),tuple(tip-side*.642),tuple(tip+side*.633),tuple(p+side)],m,True)
def full_seed(b,r,p,u,v,w,m,level):
 start=p+u*.00353;end=start+u*r.uniform(.00362,.00432)
 q=end+u*r.uniform(.00961,.01123)
 # The narrow 'neck' and beak are centred on the fruit; the apical disc
 # is the attachment point for every bristle in this individual tuft.
 if level==3:
  strand(b,[start,start.lerp(end,.22),start.lerp(end,.658),start.lerp(end,.815),end],
    [.000226,.000461,.000582,.00035,.000171],m,7)
  for j in range(6):
   a=j*tau/6
   side=cos(a)*v+sin(a)*w
   z=sin(a)*v-cos(a)*w
   rib=start.lerp(end,.618)+side*.000548
   ribbon(b,[(start.lerp(end,.132)+side*.000348,z*.000059),(rib,z*.00009),(end-u*.00036+side*.00029,z*.000041)],'瘦果4')
   for k in range(3):
    s=rib+u*(k*.000264)-side*(k*.000047)
    b.poly([tuple(s-z*.000143),tuple(s+z*.000143),tuple(s+side*.000195+u*.000249)],m,True)
  b.tube(end,q,.000097,'果喙',5,.000061)
  b.tube(q-.000252*u,q+.000098*u,.000155,'白绒2',6,.000207)
 else:
  b.tube(start,end,.000617,m,4,.000234)
  b.tube(end,q,.000116,'果喙',3,.000087)
 return q
def fluffs(b,r,p,level,loss=0.):
 n=[33,79,131,167][level]
 phi=r.uniform(-pi,pi)
 for j in range(n):
  t=(j+.407)/n
  z=1.-t*1.927;a=j*2.3999632+phi+r.uniform(-.063,.063)
  f=sqrt(1.-z*z)
  u=Vector((cos(a)*f,sin(a)*f,z))
  v=Vector((-sin(a),cos(a),0));w=u.cross(v)
  if loss and r.uniform(-.042,.924)+.184*sin(a+.593)-.296*z<loss:continue
  m='瘦果'+str(r.randrange(5))
  if level>=2:q=full_seed(b,r,p,u,v,w,m,level)
  else:
   q=p+u*r.uniform(.0164,.01965)
   root=p+u*.00346
   if level:wisp(b,r,root,root+u*.0047,w,.00096,m)
   wisp(b,r,root+u*.00426 if level else root,q,v,.00028 if level else .000478,'果喙')
  count=[5,11,27,100][level]
  rot=r.uniform(-pi,pi)
  for k in range(count):
   angle=rot+(k+r.uniform(-.247,.247))*tau/count
   rad=cos(angle)*v+sin(angle)*w
   lat=u.cross(rad)
   dr=r.uniform(.096,.434)
   l=r.uniform(.00639,.00843)
   final=q+l*(cos(dr)*rad+sin(dr)*u)+lat*r.uniform(-.000426,.000426)
   col='白绒'+str(r.choice([0,1,2,2,2,2,3,4]))
   if level==3:
    # A real cross-section instead of a view-facing flake. High curvature
    # close to attachment, taper as the pappus spreads out into the air.
    c=q+l*.319*(rad*cos(.276+dr)+u*sin(.276+dr))
    w1=r.uniform(.0000071,.0000092)
    strand(b,[q,c,final],[1.28*w1,w1,.716*w1],col,3,False)
   elif level==2:
    c=q+(final-q)*.432+u*.000251
    ribbon(b,[(q,lat*.000061),(c,lat*.000045),(final,lat*.000011)],col)
   elif level==1:wisp(b,r,q,final,lat,.000309,col)
   else:wisp(b,r,q,final,lat,.00109,col)
   tag['hair_l'+str(level)]+=1
  tag['fruit_l'+str(level)]+=1
def plant(b,r,level,yel=False,loss=0.,h=None):
 basal(b,r,level)
 height=h or r.uniform(.158,.242)
 a=r.uniform(0,tau);l=r.uniform(.003,.049)
 p=axis(b,r,height*(.823 if yel else 1.),level,(l*cos(a),l*sin(a)))
 if yel:yellow(b,r,p,level)
 else:centre(b,r,p,level);fluffs(b,r,p,level,loss)
 return p


root=(-.08457,-144.665)
pivot=(-.0571,-144.69235,-.0217)
def mainstem():
 # Separate steps in the construction recording are geometry actually added to this plant.
 rec.chapter('一株蒲公英','TARAXACUM',Q.xyz(root[0],root[1],-.138),.514,21,-39,38,5,.195)
 r=Random(64398)
 def view(t):return Q.xyz(.146*cos(1.53*t+.429)-.065,root[1]-.391+.239*t,-.164+.186*t),Q.xyz(pivot[0],pivot[1],-.143+.123*t),29.+32*t
 rec.view=view
 def part(b,name,act):
  ob=b.emit('蒲公英 · '+name,g+'/近景植株',Q.xyz(*root,turf),Q.a)
  ob['果形参考']=morph;ob['草坪参考']=daylight
  rec.take(act,6)
  return ob
 b=Mesh();basal(b,r,3)
 part(b,'地面莲座','先将倒向叶基的裂片和淡色中脉铺在草坪上')
 b=Mesh()
 p=axis(b,r,pivot[2]-turf,3,(pivot[0]-root[0],pivot[1]-root[1]))
 part(b,'花葶','从莲座叶心抽出单一花葶，末端向上回正')
 b=Mesh();centre(b,r,p,3)
 part(b,'花托与总苞','在球形花托下方反卷外层总苞片')
 b=Mesh();fluffs(b,r,p,3)
 ob=part(b,'瘦果、果喙与冠毛','按近照逐粒装上褐色瘦果，细喙顶端展开白色冠毛')
 ob['瘦果']=tag['fruit_l3'];ob['冠毛']=tag['hair_l3'];ob['冠毛参考直径 μm']=16.3
 print('HERO DANDELION',ob['瘦果'],ob['冠毛'],len(b.f),flush=True)
 rec.take('从侧面看冠毛与花托之间的间隙',8,True,True)
def hold(lib,b,name,group=g):
 ob=b.emit(name,group);me=ob.data;lib.append(me,name)
 if tracking and pending and pending[-1][0]==ob:pending.pop()
 bpy.data.objects.remove(ob,do_unlink=True)
 return len(me.polygons)
def spread():
 rec.chapter('东广场 · 花与果','DANDELION FIELD',Q.xyz(.249,-143.59,-.095),2.07,39,-16,48,5,.138)
 rec.view=lambda t:(Q.xyz(.067+.628*t,-145.217-.615*t,.072+.556*t),Q.xyz(.2,-144.3,-.09),38.173-8*t)
 r=Random(8803)
 sets=defaultdict(list);values={};area=0.;total=0
 lib=SourceSet('凌水 · 蒲公英')
 for lv,n in [(0,6),(1,6),(2,5),(3,2)]:
  for j in range(n):
   key=lib.n
   flag=j==0 or (lv==0 and j==1)
   b=Mesh()
   tip=plant(b,Random(15171+lv*5485+j*184),lv,flag,0. if j<n-1 else (.468 if lv!=3 else .061),.175 if flag else .237 if lv==3 else None)
   faces=hold(lib,b,'蒲公英 · '+names[lv]+(' · 金黄'if flag else' · 白絮')+' %02d'%j)
   sets[lv,int(flag)].append(key)
   values[key]=(tip,faces)
 pts=defaultdict(list);used=Spacing(.412)
 used.record(*root,.093)
 def put(x,y,level,yellow=False,sc=1.,turn=None,ht=None,j=None):
  nonlocal total
  if used.conflict(x,y,.064*sc):return
  used.record(x,y,.075*sc)
  which=sets[level,int(yellow)]
  key=r.choice(which)if j==None else which[j%len(which)]
  rot=r.uniform(-pi,pi)if turn is None else turn
  tip,faces=values[key]
  # Keep each seed head spherical. Growth varies in the stem before instancing.
  fac=sc if ht is None else min(1.204,max(.721,sc*.345+ht/tip.z*.655))
  pts[level].append((Q.xyz(x,y,turf),key,rot+Q.a,(fac,fac,fac)))
  tag['plants_l'+str(level)]+=1;total+=faces
 put(.1261,-144.528,3,False,.849,.324,.213)
 put(.2489,-144.396,3,True,1.046,-1.639,.169)
 put(-.316,-144.198,2,False,1.059,.912,.292)
 put(.417,-144.047,2,False,1.141,2.901,.166)
 put(.012,-144.103,2,True,.871,1.72,.134)
 put(-.559,-143.742,2,False,.943,.25,.198)
 put(.617,-143.29,2,False,1.193,-.73,.289)
 put(.85,-144.02,2,False,1.237,.33,.236)
 put(.227,-143.123,2,False,.913,.226,.181)
 put(-.181,-143.492,2,False,1.086,1.822,.234)
 for j in range(2486):
  x=r.uniform(-15.,15.);y=r.uniform(-151.139,-125.906)
  d=y+144.975
  if abs(x)<.371 and d<1.1:continue
  val=sin(.791*x+1.843*cos(y*.319))*cos(y*.914+.516*sin(x*.25))+.843*sin(x*1.347+y*.693)
  region=(-3.131<d<21.4 and abs(x)<2.17+.689*abs(d))
  if r.random()>(.781 if region else .422)+.145*val:continue
  lv=0
  if region and d<10.354:
   lv=2 if abs(x)<2.061 and -.574<d<3.796 else 1
  if x*x+d*d<1.37:continue
  if -1.15<x<1.15 and -.222<d<.63:continue
  put(x,y,lv,r.random()<.138,r.uniform(.693,1.148),ht=r.uniform(.102,.273))
 for level,line in [(3,'定下两株陪衬的侧向和花期'),(2,'用另外五个花型把过渡带的果序错开'),(1,'把花梗较短的植株穿插在高茎之间'),(0,'沿整个东广场中央草坪分散远处的花簇')]:
  ob=lib.stand('蒲公英 · '+names[level],g,pts[level])
  ob['草坪参考']=daylight
  ob['备注']='点代表一株花的基部，form 选择花型，turn 保存方向，shape 决定株高和冠幅。'
  rec.take(line,6)
 print('DANDELION NURSERY',lib.n,total,dict(tag),flush=True)
def tuft(b,r,k,lv):
 n=[26,34,55][lv];height=r.uniform(.049,.079)
 lean=r.uniform(-pi,pi)
 addr=r.choice([0,1,2,3])
 for z in range(n):
  a=2.3999632*z+r.uniform(-.11,.11)
  d=.144*sqrt((z+r.random())/n)
  x=d*cos(a);y=d*sin(a)
  h=height*r.uniform(.516,1.363)
  hue=addr+r.randrange(6)
  if r.random()<.061:hue=10
  for i in range([3,4,6][lv]):
   t=lean+r.gauss(0.,1.661)
   col='草茎'+str(hue+r.randrange(4))
   bend=r.uniform(.015,.063)
   wide=r.uniform(.781,1.237)*[.00979,.00507,.00281][lv]
   scale=r.uniform(.591,1.181)
   blade(b,x+r.uniform(-.011,.011),y+r.uniform(-.011,.011),-.013,t,wide,r.uniform(.019,.076)*scale,
        h*scale+.012+bend,bend,col,lv+1)
  if lv>0 and (z*41+103*k)%43==2:
   v=Vector((x,y,-.008))
   u=Vector((cos(a),sin(a),0))
   top=v+u*.028+e3*h*1.39
   end=top+u*.023+e3*.032
   b.tube(v,top,.00054,'草茎7',4,.000381)
   b.tube(top,end,.00042,'草茎9',4,.00028)
   for j in range(9):
    p=top.lerp(end,j/9.)
    for side in [-1,1]:
     q=p+u*.003+e3*.006+u.cross(e3)*(.0037*side)
     b.tube(p,q,.000613,'草茎'+str(r.randrange(8,13)),4,.000279)
def wisps():
 rec.chapter('草丛的层次','MEADOW',Q.xyz(0.,-139.113,-.184),18.143,34,-7,41,5,.11)
 rec.view=lambda t:(Q.xyz(-.16+.611*t,-145.562-.283*t,.16+.329*t),Q.xyz(.162,-142.8,.037+.326*t),27.913)
 r=Random(22591);lib=SourceSet('凌水 · 草丛')
 costs={};total=0;nr=0;sets=defaultdict(list)
 for lv in range(3):
  for j in range(5):
   b=Mesh();tuft(b,Random(619332+8237*lv+j*31),j,lv);key=lib.n
   costs[key]=hold(lib,b,'草丛 · '+names[lv+1]+' %02d'%j)
   sets[lv].append(key)
 for lv,step in [(2,.157),(1,.196),(0,.251)]:
  pts=[]
  for i,y in enumerate(np.arange(-149.13,-125.95,.877*step)):
   d=y+144.975
   for x in np.arange(-14.951+(i%2)*step/2,14.99,step):
    u=x+r.uniform(-.304,.304)*step
    v=y+r.uniform(-.308,.308)*step
    near=abs(u)<1.6+.671*max(0,d)
    dx=hypot(u,d)
    level=2 if dx<=3.153 else 1 if dx<7.561 and near else 0
    if lv!=level:continue
    if lv==0 and not near and r.random()<(.036 if d>-.461 else .149):continue
    if d<-1.261 and r.random()<.116:continue
    turn=Q.a+r.uniform(-pi,pi)
    j=r.choice(sets[lv])
    sc=step*r.uniform(4.631,6.01)
    h=(.87+.118*cos(u*.751+sin(v*1.93))+.089*sin(1.719*u+v*.668))*r.uniform(.666,1.23)
    pts.append((Q.xyz(u,v,turf),j,turn,(sc,sc*r.uniform(.862,1.137),h)))
    total+=costs[j];nr+=1
  ob=lib.stand(['草叶 · 环境','草叶 · 中距','草叶 · 近距'][lv],g,pts)
  ob['布置参考']=daylight;ob['备注']='可复用的细叶草丛单元，根部贴合中央草坪。'
  rec.take(['在远处逐渐降低草茎的密度','将草叶的暖色和草坪冷色交替排列','刻出三段渐弯的长叶和分枝上的草穗'][lv],6)
 print('LX_GRASS',lib.n,nr,total,flush=True)
 rec.take('从蒲公英之间检查台阶和入口的关系',7,True,True)
def lxmeadow():
 coat();mainstem();spread();wisps()
