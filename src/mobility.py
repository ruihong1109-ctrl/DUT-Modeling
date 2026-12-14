"""Campus street furniture and vehicles. Tyres rest in local XY at z=0."""
from hardscape import *
def vehicle_materials():
 if 'cycleiron' in mats:return
 for k,c,rough,metal in [
 ('cycletire','181c20',.771,.011),('cycleiron','273239',.284,.649),('cyclealloy','a6aaa9',.304,.714),
 ('cyclepedal','242427',.437,.297),('cyclered','b53f2b',.242,.338),('cycleblue','146584',.214,.516),
 ('cyclesage','678275',.297,.48),('cycleivory','efe3ce',.31,.56),('cycleleather','462e21',.483,.159),
 ('cyclenight','18253a',.317,.433),('powderblue','77becc',.308,.44),
 ('rubberside','29282b',.76,.028),('rims','d5d4cf',.264,.714),('blackpaint','242831',.236,.578),
 ('pearlpaint','e8e9e6',.234,.422),('greypaint','636771',.205,.583),('redpaint','882c2e',.242,.537),
 ('bluepaint','294463',.184,.542),('tealpaint','2c504e',.301,.413),('lampclear','eff3ef',.142,.459),
 ('rearled','ab1c1b',.223,.238),('plateblue','315895',.41,.133),('carwindow','273543',.113,.528)]:
  material(k,c,rough,metal,0.,glass=k.endswith('paint')or k in ['carwindow','lampclear'])
def torus(b,c,R,r,mat,a=0,n=26,rings=5,span=None):
 # In its local XZ plane, perpendicular to the axle.
 x,y,z=c;u,v=(0.,tau)if span==None else span
 i=len(b.v)
 for j in range(n+int(span!=None)):
  t=u+(v-u)*j/n
  for k in range(rings):
   ang=tau*k/rings
   radius=R+r*cos(ang)
   b.v.append((x+radius*cos(t),y+r*sin(ang),z+radius*sin(t)))
 for j in range(n):
  i2=i+j*rings;i3=i+((j+1)%(n if span is None else n+1))*rings
  for k in range(rings):
   l=(k+1)%rings
   b.face((i2+k,i2+l,i3+l,i3+k),mat,True)
 if a:
  for j in range(i,len(b.v)):
   u0,v0,h=b.v[j];b.v[j]=(*move2(x,y,a,u0-x,v0-y),h)
def bicycle(b,rr,j,detail=True):
 vehicle_materials();col=['cycleblue','cyclesage','cycleiron','cyclered','cycleivory','cyclenight','powderblue'][j%7]
 r=rr.uniform(.309,.347);wc=rr.uniform(.504,.588);z0=.281
 upright=j%3!=1
 uprightbar=(.283,0,.692 if upright else .745)
 tube='cycleiron';rim='cyclealloy'
 for front in [False,True]:
  k=1 if front else -1;cx=k*wc;i0=len(b.v)
  torus(b,(cx,0,r),r-.022,.022,'cycletire',n=56 if detail else 24,rings=10 if detail else 4)
  torus(b,(cx,0,r),r-.048,.0095,rim,n=48 if detail else 16,rings=6 if detail else 4)
  if upright:torus(b,(cx,0,r),r+.018,.014,col,n=28 if detail else 13,rings=7,span=(.29 if front else .34,2.981))
  b.tube((cx,-.067,r),(cx,.067,r),.028,rim,9)
  if detail:
   # Reflective tyre strip, brake track, hub flanges and alternating lacing.
   for side in [-1,1]:
    torus(b,(cx,.021*side,r),r-.026,.00227,'cyclealloy',n=44,rings=4)
    b.tube((cx,.021*side,r),(cx,.031*side,r),.037,rim,14)
    b.tube((cx,.062*side,r),(cx,.078*side,r),.018,'cycleiron',6)
    b.tube((cx,.074*side,r),(cx,.081*side,r),.011,rim,6)
   alpha=rr.uniform(.154,5.818)
   b.tube((cx+(r-.043)*cos(alpha),0,r+(r-.043)*sin(alpha)),(cx+(r-.084)*cos(alpha),0,r+(r-.084)*sin(alpha)),.00465,'cycleiron',5)
   if not front:
    b.tube((cx,-.049,r),(cx,-.065,r),.046,'cyclepedal',13)
    b.tube((cx,-.061,r),(cx,-.068,r),.041,rim,14)
   if upright:
    p=(cx+r*cos(.55),0,r+r*sin(.55));t=2.687 if not front else .493
    for side in [-1,1]:
     v=(cx+(r+.018)*cos(t),.012*side,r+(r+.018)*sin(t))
     b.tube((cx,.048*side,r),v,.0038,rim,5)
  ns=28 if detail else 8
  for i in range(ns):
   a0=(i+.613)*tau/ns;sg=1-2*(i%2)
   p0=(cx+.021*cos(a0+sg*.483),.031*sg,r+.021*sin(a0+sg*.483));p1=(cx+(r-.043)*cos(a0),0,r+(r-.043)*sin(a0))
   if detail:b.beam(p0,p1,.00225,rim,.00224)
   else:b.poly([(cx-.003,.028*sg,r),(cx+.003,-.028*sg,r),p1],rim)
  for s0 in [-1,1]:
   if front:
    strand(b,[(cx,.041*s0,r),(.48,.047*s0,.399),(.373,.047*s0,.641),(.365,0,.682)],.016,col,6)
   else:
    b.tube((cx,s0*.041,r),(-.161,s0*.023,.724),.012,col,6)
    b.tube((cx,s0*.046,r),(-.071,s0*.042,z0),.012,col,6)
 b.tube((-.078,0,z0),(-.181,0,.787),.023,col,8)
 b.tube((-.072,-.087,z0),(-.072,.087,z0),.021,'cyclealloy',10)
 b.tube((-.146,0,.64),(-.201,0,.934),.014,'cyclealloy',8)
 b.tube((-.072,0,z0),(.376,0,.664),.024,col,8)
 b.tube((-.117 if upright else -.165,0,.429 if upright else .722),(.339,0,.781),.021,col,8)
 b.tube((.379,0,.651),(.304,0,.864),.026,col,8)
 b.tube((.339,0,.763),(.283,0,.953),.016,rim,7)
 b.tube((.282,0,.944),(.39,0,.995),.016,rim,6)
 b.tube((.387,-.16,.994),(.387,.16,.994),.015,rim,7)
 for sg in [-1,1]:
  p=(.372,.171*sg,1.007);v=(.286,.273*sg,1.037)
  b.tube((.387,.135*sg,.992),p,.016,rim,7)
  b.tube(p,v,.019,'cyclepedal',7)
  b.tube((.362,.176*sg,1.004),(.311,.242*sg,.988),.006,rim,6)
  b.tube((-.072,sg*.073,z0),(-.072+.12*sg,sg*.086,z0+.073*sg),.012,rim,6)
  b.block(-.072+.12*sg,.128*sg,z0+.073*sg-.011,.061,.097,.022,'cyclepedal')
  b.block(-.04+.12*sg,.132*sg,z0+.073*sg-.007,.006,.061,.013,'ochre')
  if detail:
   strand(b,[p,(.427,.16*sg,.821),(.284,.095*sg,.719),(.122,.04*sg,.658)],.0038,'cycleiron',4)
 b.sphere(-.217,0,.936,.104,.076,.034,'cycleleather',12,5)
 b.sphere(-.122,0,.931,.08,.036,.026,'cycleleather',10,4)
 torus(b,(-.072,-.054,z0),.085,.008,rim,n=32,rings=6)
 b.tube((-.072,-.042,z0),(-.072,-.066,z0),.026,rim,10)
 for j0 in range(5):
  a0=1.256637061*j0
  b.beam((-.072,-.054,z0),(-.072+.086*cos(a0),-.054,z0+.086*sin(a0)),.011,rim)
 for k0 in [-1,1]:b.tube((-wc,-.059,r+.037*k0),(-.073,-.06,z0+.084*k0),.0055,'cycleiron',5)
 # The stand contributes a real third point of support.
 b.tube((-.193,-.032,.306),(-.351,-.187,.012),.008,rim,5)
 b.block(-.342,-.193,0,.075,.037,.018,'cyclepedal')
 if upright:
  b.block(-wc+.043,0,r*2+.031,.397,.121,.03,col)
  for sg in [-1,1]:
   b.tube((-wc,.061*sg,r),(-wc-.113,sg*.049,r*2+.042),.007,rim,5)
  b.tube((.342,0,.805),(.502,0,.815),.012,rim,6)
  b.block(.487,0,.774,.037,.06,.074,'cycleiron')
  for sg in [-1,1]:
   b.tube((wc,sg*.051,r),(.608,.101*sg,.771),.0051,rim,5)
  b.block(.584,0,.762,.183,.262,.027,'cycleiron')
  for h in np.linspace(0.,.216,5 if detail else 3):
   x=.099+h*.111;y=.134+h*.186
   b.rail([(.584+x,y,.779+h),(.584-x,y,.779+h),(.584-x,-y,.779+h),(.584+x,-y,.779+h)],.0055,'cycleiron',4,True)
  for k in range(4):
   for sg in [-1,1]:
    u=k/3*2-1
    b.tube((.584+u*.094,.126*sg,.777),(.584+u*.123,.178*sg,.996),.004,'cycleiron',4)
    b.tube((.584+.094*sg,.126*u,.777),(.584+.123*sg,.178*u,.996),.004,'cycleiron',4)
 count['bike_type']+=1
def cycle_bank(group,n=4,detail=True):
 vehicle_materials()
 return Variants('自行车',group,n,lambda b,rr,j:bicycle(b,rr,j,detail),45713)
def bikepark(bank,q,x,y,z,a,n,step=.788,seed=163,slant=0):
 # The local +Y row faces +X, centred on its midline. Leave the path in front of the bikes clear.
 rr=Random(seed)
 for j in range(n):
  xy=move2(x,y,a,rr.uniform(-.056,.055),(j-.5*(n-1))*step+rr.uniform(-.037,.037))
  bank.put(q.xyz(*xy,z),a+slant+q.a+rr.uniform(-.055,.053),rr.uniform(.942,1.026),rr.randrange(bank.n))

