"""A removable seasonal planting for the Lingshui wall. The red bedding
plants in the summer photo are approximated by Salvia splendens. Stepped
trays sit over the cobbles. Each crown is a linked, individually editable mesh.
"""
from meadow import *
from stonegate import gate,gp
from season import switch
from botany import Variants
from arbor import foliage
from mathutils import Vector
DATA='https://news.dlut.edu.cn/zhxw/2741.htm'
def colour():
 if '花穗0'in mats:return
 dyes()
 for j,c in enumerate('6b1116 911819 991b26 a92325 b91613 ca1415 e52322 ef3526 f13921 fb5533 f26a26'.split()):
  foliage('花穗'+str(j),c,.172)
 for j,c in enumerate('2a3314 394518 6e7619 7e7521 813023 57301b'.split()):
  foliage('草花叶'+str(j),c,.11)
def labiate(b,origin,ang,tilt,length,r,mat,near):
 # Upper/lower lips separate on the last row, joined to a tapering throat.
 t=Vector((cos(ang)*cos(tilt),sin(ang)*cos(tilt),sin(tilt)))
 right=Vector((-sin(ang),cos(ang),0));vertical=t.cross(right);p=Vector(origin)
 a=len(b.v);n=5 if near else 4
 for u,w in ((.0,.124),(.494,.166),(.846,.155),(1.,.274)):
  for j in range(n):
   theta=j*tau/n
   ln=u if u<1 else u+.163*sin(theta)**2
   elev=.117*u*u
   b.v.append(tuple(p+length*(ln*t+(cos(theta)*right+.734*sin(theta)*vertical)*w+elev*vertical)))
 for k in range(3):
  for j in range(n):
   x=a+j+k*n;y=a+(j+1)%n+k*n
   b.face((x,y,y+n,x+n),mat,True)
def specimen_salvia(b,r,k,near=0):
 red=r.choice([3,4,5,4,3,4]);branch_count=6 if near else 4
 h=r.uniform(.229,.285)
 for j in range(branch_count):
  a=2.399*j+r.uniform(-.51,.71)
  reach=r.uniform(.063,.095) if j else .018
  tip=h*r.uniform(.653,.926)if j else h
  l0=tip*.477
  p=(0,0,-.061);knee=(reach*cos(a),reach*sin(a),l0)
  mid0=mid(p,knee,.629)
  top=(reach*1.238*cos(a),reach*1.238*sin(a),tip)
  b.tube(p,knee,.00432,'草花叶5',5,.00228)
  b.tube(knee,top,.0023,'草花叶4',4,.0011)
  for i in range(4):
   u=.401+.198*i
   for sd in [-1,1]:
    theta=a+(.431+i*1.142)*sd
    base=mid(p,knee,u)
    L=r.uniform(.073,.112)*(1.-.041*i)
    broadleaf(b,r,base,theta,L,.428*L,.023,'草花叶'+str(r.choice([0,0,1,1,2,3,4])),n=3,fold=.128,smooth=.547)
  j0=r.randrange(8)
  for m in range(7 if near else 5):
   fraction=m/(7 if near else 5)
   for i in range(3):
    theta=a+j0+m*1.225+i*tau/3
    u=fraction+r.uniform(.006,.067)
    base=mid(knee,top,u)
    ln=(1.-u*.412)*r.uniform(.035,.053)
    idx=min(10,red+r.randrange(-1,3)+round(u*1.71))
    name='花穗'+str(idx)
    if near:
     broadleaf(b,r,base,theta,ln*.624,.36*ln,.023,name,n=3,smooth=.1)
    labiate(b,base,theta,.478+.61*u,ln,r,name,near)
  b.sphere(*top,.0067,.0067,.0123,'花穗'+str(red+3),5,3,True)
def nursery(group,near=0,n=9):
 colour()
 return Variants('一串红 · '+('近景'if near else '花带'),group,n,lambda b,r,k:specimen_salvia(b,r,k,near),18191)
def flowertrays():
 q=gate;g=gp+'/夏季 · 花台'
 rec.chapter('石墙前的夏日花带','SALVIA',q.xyz(-1.125,-1.383,.95),10.396,26,-115,39,8,.156)
 b=Mesh();r=Random(7591)
 rows=[]
 n=11;d=.202
 for j in range(n):
  y=-2.427+d*j
  span=(12.439-j*.216)
  level=.281+max(0,y+2.35)*.417
  # Vertical braces bear on the grading. The fronts of the pots sit within the trays.
  b.block(0,y,level-.056,span*2,d-.003,.097,'darksoil',top='midsoil')
  b.block(0,y-d/2,level-.154,2*span,.021,.217,'mulch')
  for sd in [-1,1]:
   b.block(sd*span,y,level-.116,.024,d+.009,.197,'mulch')
  m=round(2*span/.185)
  for i in range(m):
   x=2*span*((i+.5)/m-.5)
   b.cyl(x,y,level-.046,.058,.103,'mulch',7,.085)
   b.cyl(x,y,level+.047,.071,.011,'midsoil',7)
   rows.append((x,y,level+.058,i,j))
 ob=q.put(b,'季节性花展 · 斜坡上的阶梯托架',g,info={'外观参考':DATA,'说明':'活动花盆按照片估排。夏季可见，春季收起。'})
 switch(ob,'summer')
 rec.take('在石坡前搭设夏季花台，逐排校准花盆底面',4)
 lib=nursery(g+'/一串红',0,11);lib2=nursery(g+'/一串红',1,4)
 for i0,(x,y,h,i,j)in enumerate(rows):
  f=r.uniform(.919,1.112);hh=r.uniform(.891,1.113)
  hh*=.832 if j==10 else .895 if j in [0,9]else 1.
  a=lib2 if j==0 and abs(x)<4.831 else lib
  plant=a.put(q.xyz(x,y,h),r.uniform(-pi,pi),(f,f,hh),r.randrange(a.n))
  switch(plant,'summer')
  if i0 in (104,492,1014):rec.take('从根茎到花序，摆放第 '+str(i0+1)+' 盆一串红',4)
 b=Mesh()
 for sd in [-1,1]:
  u=sd*11.46
  for j in range(21):
   x=u+(j-10)*.141
   b.block(x,-2.662,.144,.047,.028,.313,'enamel')
   b.cyl(x,-2.662,.456,.027,.035,'enamel',6,.001)
  for z in (.311,.397):b.block(u,-2.645,z,2.823,.023,.021,'enamel')
 ob=q.put(b,'夏季花展 · 两端的白围边',g,info={'花盆数':len(rows),'外观参考':DATA})
 switch(ob,'summer')
 print('SALVIA',len(rows),'SHARED',len(lib.items)+len(lib2.items),flush=True)
 rec.take('添上白色围边，分别确认花期和夏季的陈设',5)

