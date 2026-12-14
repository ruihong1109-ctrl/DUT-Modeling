"""Offline cloth cache converted to native Blender geometry and shape keys.
The stars subdivide the same sheet of cloth as the red field."""
from stonegate import gate,gp
from paving import *
from motion import animatemesh
import triangle,soil
def fabric():
 # The grid has 30 by 20 divisions. Small stars are rotated toward the large star.
 points=[(x/1.5,y/1.5)for y in range(31) for x in range(46)]
 polys=[];segments=[]
 for i,(x,y)in enumerate([(5,5),(10,2),(12,4),(12,7),(10,9)]):
  a=atan2(5-y,5-x) if i else -.5*pi
  r=1 if i else 3
  ps=[]
  for k in range(10):
   d=r*((3.-sqrt(5))*.5 if k%2 else 1.)
   ps.append((x+d*cos(a+k*pi*.2),y+d*sin(a+k*pi*.2)))
  polys.append(Polygon(ps))
 art=unary_union(polys)
 points=[p for p in points if not art.boundary.distance(Point(p))<.017]
 for poly in polys:
  cur=list(poly.exterior.coords)
  for i,(p,q) in enumerate(zip(cur,cur[1:])):
   count=ceil(dist(p,q)/.39);n=len(points)
   for j in range(count):
    points.append(mid(p,q,j/count))
    segments.append([len(points)-1,len(points) if i<9 or j<count-1 else n-9*count])
 out=triangle.triangulate({'vertices':np.array(points),'segments':np.array(segments)},'pcQ')
 uv=out['vertices'];faces=out['triangles']
 test=uv[faces].mean(axis=1)
 inside=shapely.contains_xy(art,*test.T)
 yellow=uv[faces[inside]]
 surf=np.abs(np.linalg.det(yellow[:,1:,:]-yellow[:,:1,:])).sum()*.5
 assert abs(surf-art.area)<.000181,(surf,art.area)
 # Embed all of the inlay vertices in the solved grid, then bake once.
 xy=np.clip(uv*1.5,[0.,0.],[45,30])
 i,j=np.floor(xy).astype('i').T;i=np.minimum(44,i);j=np.minimum(29,j)
 u,v=(xy[:,0]-i)[None,:,None],(xy[:,1]-j)[None,:,None]
 samples=np.fromfile('build/hoist.bin','f').reshape((-1,31,46,3))
 loc=(samples[:,j,i]*(1.-u)+samples[:,j,i+1]*u)*(1.-v)+(samples[:,j+1,i]*(1.-u)+samples[:,j+1,i+1]*u)*v
 assert np.isfinite(loc).all()
 b=Mesh();b.v=loc[0].tolist()
 for k,f in enumerate(faces):b.face(f,'flagStar'if inside[k]else 'flagRed',True)
 print('FLAG',len(faces),len(uv),len(samples),int(inside.sum()),'AREA',surf,flush=True)
 return b,loc
def poles():
 global poles0
 poles0=(.743,41.273)
 g=gp+'/旗台'
 x,y=poles0
 z0=soil.floor(*gate.xy(x,y))
 q=Frame(*gate.xy(x,y),z0,gate.a)
 rec.chapter('南门旗台','SOUTH COURT',q.xyz(0,0,11.324),23.4,14,-112,42,6,.084)
 b=Mesh()
 b.block(0,0,-.642,13.216,4.141,.823,'grainlight2')
 b.block(0,0,.181,12.887,3.809,.162,'grainlight1')
 b.block(0,0,.343,12.551,3.458,.159,'grainrose0',top='grainlight0')
 for j in (-1,0,1):
  u=j*4.446;h=17.936-(.138 if j else 0.)
  b.block(u,0,.471,.94,.91,.253,'grainlight1')
  b.block(u,0,.712,.66,.65,.124,'inox')
  b.cyl(u,0,.837,.234,.214,'silver',20,.128)
  b.cyl(u,0,.892,.121,h-.876,'silver',20,.073)
  b.cyl(u,0,h-.15,.104,.156,'inox',18)
  b.sphere(u,0,h+.102,.151,.151,.137,'silver',16,9)
  for side in [-1,1]:b.tube((u+.031,-.126+side*.017,1.24),(u,-.089+side*.009,h-.04),.005,'chalk',6)
  b.block(u,-.12,1.21,.089,.091,.279,'midgrey')
 q.put(b,'三座旗杆 · 基座、升索、球顶',g,bevel=.0035)
 rec.take('依科技园旧照保留三根升旗杆和平台',4)
 for mat,c in [('flagStar','ffdc47'),('flagRed','ca091a')]:
  m=material(mat,c,.796,.008,0,.094,65,.00023)
  b0=m.node_tree.nodes.get('Principled BSDF');b0.inputs['Sheen Weight'].default_value=.086
 b,states=fabric()
 fo=Frame(*q.xyz(0,0,17.747),q.a)
 ob=fo.put(b,'南门 · 五星红旗',g,info={'布面尺寸':'3.6 × 2.4 m','动力学':'三侧自由、旗杆侧固定。按重力、风压、织物抗伸、抗弯与接触计算，逐帧写入形态键。','模拟帧率':30,'计算子步':19})
 animatemesh(ob,[(i+1,state)for i,state in enumerate(states)],repeat=False)
 rec.take('在同一片旗面切出五颗星，烘焙风力下的褶皱和下垂',8)
def flags():poles()

