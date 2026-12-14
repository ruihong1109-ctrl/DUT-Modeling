"""Reusable foliage geometry. Shared meshes, no external textures or add-ons."""
from craft import *
class Variants:
 """Linked mesh library. Each prototype is also a live specimen in the scene."""
 def __init__(self,name,group,n,builder,seed=5279):
  self.name,self.group,self.n,self.builder,self.seed=name,group,n,builder,seed
  self.items=[];self.nr=0
 def put(self,xyz,angle,size=1,key=None):
  if type(size) not in (tuple,list):size=(size,)*3
  if len(self.items)<self.n:
   k=len(self.items);b=Mesh()
   self.builder(b,Random(self.seed+113*k),k)
   o=b.emit(self.name+' · %02d'%(k+1),self.group,loc=xyz,a=angle)
   if not o:raise ValueError(self.name)
   o.scale=size
   self.items.append(o.data)
  else:
   k=self.nr%self.n if key is None else key%self.n
   o=add_inst(self.items[k],self.name+' · %02d'%(k+1),self.group,xyz,angle,size)
  self.nr+=1
  return o
def strand(b,pts,r,m,n=6,closed=True):
 """Continuous tapered tube. Parallel transport avoids kinks between neighbouring sections."""
 axis=None;i=len(b.v);v=[Vector(p) for p in pts]
 for j,p in enumerate(v):
  dir0=(v[min(len(v)-1,j+1)]-v[max(0,j-1)]).normalized()
  if axis is None:axis=dir0.cross(Vector((0,0,1) if abs(dir0.z)<.9 else (0,1,0))).normalized()
  else:axis=(axis-dir0*axis.dot(dir0)).normalized()
  axis2=dir0.cross(axis)
  rad=r[j]if isinstance(r,(list,tuple,np.ndarray))else r
  b.v.extend(tuple(p+(axis*cos(k*2*pi/n)+axis2*sin(k*2*pi/n))*rad)for k in range(n))
  if j:
   base=i+n*(j-1)
   for k in range(n):
    s1=base+k;s2=base+(k+1)%n
    b.face((s1,s2,s2+n,s1+n),m,True)
 if closed:
  b.face(range(i+n-1,i-1,-1),m);b.face(range(len(b.v)-n,len(b.v)),m)
def blade(b,x,y,z,a,w,r,h,bend,m,n=3):
 i=len(b.v);c,s=cos(a),sin(a)
 for j in range(n+1):
  t=j/n;half=w*.5*(1-.52*t*t if j<n else .015)
  u=r*(.46*t+.54*t*t);xx=x+c*u;yy=y+s*u;zz=z+t*(h-bend*t)
  b.v.extend([(xx+s*half,yy-c*half,zz),(xx-s*half,yy+c*half,zz)])
  if j:
   a0=i+2*j;b.face((a0-2,a0,a0+1,a0-1),m,True)
def epiphyte(b,x,y,z,a,w,r,h,m,sag=.035,tip=None):
 """A curved leaf folded along the midrib, useful for both leaves and petals."""
 i=len(b.v);c,s=cos(a),sin(a)
 for t,wt,tw in [(0,.032,0),(.34,.43,.51),(.7,.47,.89),(1,.016,.61)]:
  half=w*wt;xx=x+c*r*t;yy=y+s*r*t;zz=z+t*h+4*t*(1-t)*sag
  h1=zz+w*.127*tw
  b.v.extend([(xx+s*half,yy-c*half,h1),(xx,yy,zz),(xx-s*half,yy+c*half,h1)])
 for l in range(3):
  k=i+3*l
  for j in (k,k+1):b.face((j,j+3,j+4,j+1),tip if tip and l==2 else m,True)
def linktube(b,x,y,z,a,h,w,r,c='bark'):
 p=(x,y,z)
 q=(x+cos(a)*w,y+sin(a)*w,z+h)
 b.tube(p,q,r,c,5,.52*r)
 return q
def grasscolours():
 for i,c in enumerate(['545b2b','6e8234','889c44','9aaf51','718444','819536','98994a','72834b','a5b65a','839450','93a149','668441','b4b970','a68444','c9b571','b09862','8e784a','c0a85a','ddc080','d4c683','c6bfa4','ddd1bd','e7dbb2','eadcbb']):
  material('gblade'+str(i),c,.67,.04,.026)
 for i,c in enumerate(['446129','678432','638638','6d8d2e','668334','879e37','9cac43','bac773','58692c','91a044','528035','3b692e']):
  material('gplant'+str(i),c,.65,.011,.018,.13,10,.004)
def tuft(b,rr,k,sparse=False):
 colours=[rr.randrange(8),rr.randrange(12),rr.randrange(8),rr.randrange(12),rr.randrange(13,17)]
 for j in range(46 if sparse else 98):
  a=rr.uniform(-pi,pi);r=rr.random()**.51*.481
  x,y=cos(a)*r,sin(a)*r
  a+=rr.uniform(-1.37,1.37);hh=rr.uniform(.143,.377)
  blade(b,x,y,-.077,a,rr.uniform(.009,.023),rr.uniform(.027,.23),hh,hh*rr.uniform(.12,.59),'gblade'+str(rr.choice(colours)),2)

