"""Low clover, broadleaf litter and mixed grasses for the ground-level takes."""
import arbor,soil,meadow
from groundscatter import *
from botany import strand,Variants,blade
def dyes():
 if '读书草0' in mats:return
 grassmat();meadow.dyes()
 for base,colors in [('读书草','1d370d 2f4b1b 2c501b 325c1c 517027 5e8223 719232 87a037 819d36 a59945 937742 b69858'),('林被','534324 614b2f 807143 af893f ae7733 918039 685326 5f4331 8c8644'),('三叶','2c521a 386319 456d29 4b762a 699333 79a331 85aa41 c9c755'),('金盏','cc680d d77715 ec9c19 f2ae09 fdbf1c ffd137 fddd6e ffe594'),('芬芳','f8eaca f5f2de f7eff9 fff4ea fdfde8 fcf7f9 e6dfcd d7c9b5'),('针蓝','494299 6257ac 6957b1 7d6cb9 7567c4 756bc9 7468ba 9b91d4')]:
  for i,c in enumerate(colors.split()):arbor.foliage(base+str(i),c,.218)
 material('林被 · 脉络','97753d',.75)
def mote(b,r,k):
 # 22 cm wide tuft of fine fescue mixed with occasional tan blades
 dyes()
 sway=r.uniform(-pi,pi)
 for j in range(113):
  a=j*2.399;d=.281*sqrt(r.random())
  x,y=d*cos(a),d*sin(a)
  h=r.uniform(.027,.083)
  m0=r.choice([0,1,2,3,3,4,5,6,7,8,9])
  for i in range(r.randint(3,6)):
   u=sway+r.gauss(.0,1.046)
   v=h*r.uniform(.611,1.419);rr=r.uniform(.011,.071)
   blade(b,x+r.uniform(-.012,.012),y+r.uniform(-.013,.013),-.013,u,r.uniform(.0023,.00575),rr,v+.014,rr*r.uniform(.333,.795),'读书草'+str(m0+r.randrange(3)),3)
def seedling(b,r,k):
 dyes()
 for j in range(11):
  a=2.399*j+r.uniform(-.251,.251)
  x,y=.08*cos(a)*r.uniform(.33,1.42),.11*sin(a)*r.uniform(.31,1.1)
  p=(x,y,-.011)
  v=move2(x,y,a,r.uniform(.01,.042),.0)
  t=(*v,r.uniform(.044,.128))
  b.tube(p,t,.00091,'三叶3',4,.00078)
  mat='三叶'+str(r.randrange(1,6));vein='三叶'+str(r.randrange(4,7))
  for i in range(3):
   a1=a+tau*i/3+r.uniform(-.18,.18)
   length=r.uniform(.016,.027);w=length*r.uniform(.31,.492)
   st=len(b.v)
   for u in (0,.21,.394,.459,.562,.731,.93,1.):
    z=length*(.12*u+.331*sin(2.038*u))
    for vv in (-1,0,1):
     dy=w*vv*(.019+sin(pi*u**1.419))**.524
     b.v.append(meadow.pt(*t,a1,u*length,dy,z+abs(dy)*.23))
    if u>0:
     for jj in (0,1):
      kk=len(b.v)-6+jj;b.face((kk,kk+3,kk+4,kk+1),vein if .44<u<.491 else mat,True)
  if j==2 and k%2:
   p1=(*v,t[2]+.048)
   b.tube(t,p1,.00091,'三叶4',5)
   b.sphere(*p1,.0091,.0091,.0083,'芬芳7',9,6)
   for j2 in range(39):
    z=.0127*sqrt(j2/39)
    rho=.012*sqrt(1.-(z/.013)**2)
    q=meadow.pt(*p1,2.399*j2,rho,.0,z-.002)
    b.tube(p1,q,.00131,'芬芳'+str(r.randrange(6)),5,.00271)
def leaf(b,r,k):
 dyes()
 # These dead leaves are folded along the main vein. The lowest edge
 # lies on the local tangent plane instead of sinking the blade into the path.
 L=r.uniform(.065,.112);W=L*r.uniform(.253,.414)
 z0=r.uniform(.003,.009);p=r.uniform(-.077,.077)
 idx=len(b.v)
 centers=[]
 mat='林被'+str(k%9)
 for j in range(13):
  t=j/12
  z=z0*(1.353*sin(pi*t+.043)+.213*cos(3*pi*t+2*k))
  sw=L*p*sin(pi*t)
  w=W*(.013+sin(pi*t**.837))**.93
  centers.append((L*t,sw,z+.0003))
  for g in [-1,-.38,0,.38,1]:
   y=g*w*r.uniform(.887,1.123)
   b.v.append((L*t,sw+y,z+(g*g)*w*(.27+.142*sin(5.73*t+k))+y*p*5.14))
  if j>0:
   for i in range(4):
    q=len(b.v)-10+i;b.face((q,q+5,q+6,q+1),mat,True)
 strand(b,[(-.022,-.002,centers[0][2]-.0011)]+centers,[.00117,.00112]+[.001012*(1.-j/14) for j in range(12)],'林被 · 脉络',5)
 for j in range(1,10,2):
  for side in [-1,1]:
   e=idx+5*(j+1)+2+side
   strand(b,[centers[j],b.v[e],b.v[e+side+10]],[.00031,.00025,.000083],'林被 · 脉络',4)
 zz=min(d[2]for d in b.v[idx:])
 b.v[idx:]=[(x,y,z-zz+.0003)for x,y,z in b.v[idx:]]
def buttercup(b,r,k,col='金盏',detail=1):
 dyes()
 # Shared mounds of small composite flowers with individual disc florets.
 for j in range((8,14)[detail]):
  a=j*2.399;rad=.153*sqrt(r.random())
  x,y=rad*cos(a),rad*sin(a);h=r.uniform(.184,.435)
  p=(x,y,-.045)
  v=move2(x,y,a,r.uniform(.032,.106),r.uniform(-.033,.033));end=(*v,h)
  n=(*move2(x,y,a,.017,.012),.08)
  strand(b,[p,n,end],[.0031,.0021,.0016],'三叶2',5)
  for i in range(6):
   p1=mid(p,end,.187+.081*i)
   yaw=a+i*2.399
   blade(b,*p1,yaw,.023,r.uniform(.067,.132),r.uniform(.044,.084),.071,'三叶'+str(r.randrange(5)),2)
  roll=r.uniform(-.058,.121)
  for i in range(8+detail*3):
   a0=a+tau*i/(8+detail*3)
   rr=r.uniform(.021,.035)
   mat=col+str(r.randrange(1,8))
   start=len(b.v)
   for t,w in [(0.,.001),(rr*.41,.0045),(rr*.891,.0071),(rr,.0042)]:
    dz=sin(t/rr*1.982)*.011*(.66+.51*sin(a0-a))+t*roll
    for ds in (-w,w):b.v.append(meadow.pt(*end,a0,t,ds,dz))
   for x0 in range(3):
    q=start+2*x0;b.face((q,q+2,q+3,q+1),mat,True)
  b.sphere(*end,.0096,.0096,.0122,'金盏1'if col!='金盏'else '林被0',8,5)
  if detail:
   for kk in range(17):
    d=.009*sqrt(kk/17);t=kk*2.399
    p0=meadow.pt(*end,t,d,.0,.0093)
    b.tube(p0,meadow.pt(*p0,t,.0007,.0,.00175),.0014,'金盏'+str(r.randrange(5)),4,.00166)
 for q in range(45):
  a=q*2.399;v=meadow.pt(.0,.0,-.074,a,r.random()*.12,.0,.0)
  blade(b,*v,a,.023,.16,r.uniform(.12,.27),.112,'三叶'+str(r.randrange(6)),3)
def damp_edge(pg,group,seed=571):
 r=Random(seed)
 a=Variants('草坪 · 高羊茅',group,5,mote)
 d=Variants('草坪 · 三叶草',group,4,seedling)
 b=Variants('林下 · 枯叶',group,9,leaf)
 rule=pg.buffer(-.084);shapely.prepare(rule)
 x,y,w,h=pg.bounds
 for j,yy in enumerate(np.arange(y,h,.313)):
  for i,xx in enumerate(np.arange(x,w,.353)):
   u=xx+r.uniform(-.109,.109);v=yy+r.uniform(-.102,.102)
   if not shapely.contains_xy(rule,u,v):continue
   z,n=soil.hit(u,v)
   if n[2]<.913:continue
   yaw=r.uniform(-pi,pi);side=r.uniform(.813,1.044)
   o=a.put((u,v,z-.0028),yaw,(side,side*r.uniform(.86,1.131),r.uniform(.761,1.144)))
   soil.hillslope(o,n,yaw)
   for lib,ch in [(d,.286),(b,.117)]:
    if r.random()<ch:
     rot=r.uniform(-pi,pi);o=lib.put((u,v,z-.0011),rot,r.uniform(.841,1.219));soil.hillslope(o,n,rot)
 print('UNDERSTORY',a.nr,d.nr,b.nr,flush=True)

