"""Real ginkgo blades on the asphalt in front of the 7th dormitory.
The broad underlayer, curled top leaves and individual detached leaves share
a fan-shaped template. Motion is baked into Blender actions, at actual 30 fps.
"""
from residence import QG,xg,zz7,streetZ,D7
from arbor import foliage
from hardscape import *
from season import switch
from treeform import leaf_template
from rig import curves
from mathutils.bvhtree import BVHTree
TILE=1.803
group=D7+'/04 · 满地金黄'
def autumn_materials():
 if '散叶0'in mats:return
 for idx,col in enumerate(['896226','a97825','c4902b','b98b13','c8b028','d9a523','edbb30','f1c549','f9d354','fdda51','ffdf76','f0af19','d19224','f4e397','ad9830']):
  foliage('散叶'+str(idx),col,.143)
 for idx,col in enumerate(['785128','c77e1f','c49218','f0cf58','f8d861','ffe0a3','fff0ad']):
  foliage('细脉'+str(idx),col,.06)
def petal(b,x,y,a,length,width,curve,shade,detail,z=0):
 # The innermost, lowest point of a horizontal folded leaf rests on z.
 i0=len(b.v)
 kind=2 if detail else 1
 coords,tris=leaf_template('gold',kind)
 c,h=cos(a),sin(a)
 rise=length*curve
 low=min(w for t,u,w in coords)
 c0='散叶'+str(shade)
 for t,u,w in coords:
  dx=(t-.58)*length;dy=u*width
  b.v.append((x+dx*c-dy*h,y+dx*h+dy*c,z+(w-low)*rise))
 for tri in tris:b.face([i0+j for j in tri],c0,True)
 if detail<2:return
 # The taper of the petiole and the fan of ridges keep the veins on the blade.
 rib='细脉'+str(max(1,min(6,round(shade*.46))))
 start=b.v[i0+1]
 stem=tuple((1.-.495)*v+.495*w for v,w in zip(start,b.v[i0]))
 end=(start[0]-.236*length*c,start[1]-.236*length*h,z+.0008)
 b.tube(end,stem,.00071,rib,5,.00089)
 centre=np.array(b.v[i0])
 for t in range(3,15):
  p=np.array(b.v[i0+t])
  if detail<3 and t%2:continue
  f=np.array(b.v[i0+(t+1 if t!=14 else 13)])
  i=len(b.v);off=np.array([0.,0.,.00016])
  b.v.extend([centre+off,p+off,p*.978+f*.022+off,centre*.916+f*.084+off])
  b.face((i,i+1,i+2,i+3),rib)
def mulch(b,r,k,close):
 # Avoid an even dusting. One partially stratified bed and smaller windrows.
 a0=r.uniform(-pi,pi);x0=r.uniform(-.711,.51);y0=r.uniform(-.67,.699)
 n=r.randrange(24,28)
 count0=0
 for j in range(n):
  for i in range(n):
   x=((i+r.uniform(-.014,.98))/n-.5)*TILE
   y=((j+r.uniform(-.013,.98))/n-.5)*TILE
   if r.random()<.073:continue
   l=r.uniform(.074,.131)
   t=a0+r.uniform(-3.,3.24)
   cl=r.choice([0,1,1,2,2,3,3,4,5,5,6,6,8,9,11,12,14])
   petal(b,x,y,t,l,l*r.uniform(.829,1.082),r.uniform(.199,.408),cl,1 if close or r.random()<.27 else 0,.000072)
   count0+=1
 # Localised heavier cover. Natural leaf curl lifts the margins.
 for i in range(r.randrange(449,679)):
  x=r.uniform(-.5,.5)*TILE;y=r.uniform(-.5,.5)*TILE
  if hypot(x-x0,y-y0)<.391 and r.random()<.731:continue
  length=r.uniform(.067,.127)
  aa=r.uniform(-pi,pi) if r.random()>.383 else a0+r.uniform(-.647,.616)
  shade=r.choice([2,3,4,5,5,6,6,6,7,7,8,8,9,10,11,12,13,14])
  xtra=2 if close and r.random()<.163 else 1 if close or r.random()<.66 else 0
  petal(b,x,y,aa,length,length*r.uniform(.822,1.114),r.uniform(.295,1.17),shade,xtra,.00016)
  count0+=1
 count['落叶组内叶片']+=count0
 return count0
def litter():
 autumn_materials()
 rec.chapter('银杏 · 扇叶铺地','FALLEN LEAVES',QG.xyz(17,0,.63),13.4,43,-49,61,6,.32)
 # Capture close enough that the material variation and the individual blade folds are visible.
 q=QG
 rec.view=lambda u:(q.xyz(24.781-u*2.414,-.566,1.591+u*.591),q.xyz(20.-u*2.25,.25,.344+u*.223),34.)
 rack={};tt=[];tot=0
 r=Random(36863)
 for xidx in range(-30,31):
  x=xidx*TILE
  for yidx in range(-1,2):
   y=yidx*TILE;turn=r.randrange(4)*pi*.5
   near=12.<x<25.41
   # Five independent variations; central and outer strips vary separately.
   k=r.randrange(4 if near else 7);var=(k,near);name='银杏落叶 · '+('近' if near else '中')+str(k+1)
   if var not in rack:
    b=Mesh()
    n=mulch(b,Random(k*5842+4371+384*near),k,near)
    o=b.emit(name,group,q.xyz(x,y,zz7),q.a+turn);o.data['落叶数']=n
    rack[var]=o.data,n
   else:
    me,n=rack[var];o=add_inst(me,name,group,q.xyz(x,y,zz7),q.a+turn)
   switch(o,'autumn',True,'autumn');tt.append((x,y,turn,var,o));tot+=n
  if xidx in [-6,10,13,30]:rec.take(['用带裂口和茎的扇形叶片制作不同的落叶层','沿车道铺设落叶，交错各组的纹理','增加近处叶面折痕与叶柄','避开路缘，在车道尽端收口'][[-6,10,13,30].index(xidx)],5,True,True)
 b=Mesh();n=0
 for j in range(2846):
  side=r.choice([-1,1]);u=r.random();xx=r.uniform(-54.746,54.91);yy=side*(2.976+2.36*u**1.71)
  if (3.132<abs(yy)<4.615 and (min(abs(xg-xx))<.747 or (side==-1 and abs(xx+.125)<.75)))or (side==1 and abs(xx)<3.522 and yy>4.23):continue
  l=r.uniform(.067,.112)
  petal(b,xx,yy,r.uniform(-pi,pi),l,l*r.uniform(.82,1.15),r.uniform(.387,.958),r.randrange(1,14),1,streetZ+.00026)
  n+=1
 ob=q.put(b,'人行道 · 零散的银杏叶',group);ob.data['落叶数']=n;switch(ob,'autumn',True,'autumn')
 count['落叶']=tot+n;print('FOLIAGE',tot,n,len(rack),flush=True)
 rec.take('在人行路补散落的叶片，留下树池与台阶的边界',7,True,True)
 return tt
def sampletips(ob,x,y):
 d=ob.data;verts=d.vertices
 # A one-sided view of the crown, selecting the lower ends of real petioles.
 v=np.empty((len(verts),3),np.float32);verts.foreach_get('co',v.ravel())
 v=v*np.array(list(ob.scale))
 a=ob.rotation_euler.z-QG.a
 xx=x+cos(a)*v[:,0]-sin(a)*v[:,1];yy=y+sin(a)*v[:,0]+cos(a)*v[:,1];zz=v[:,2]+ob.location.z-QG.z
 mask=(np.abs(yy)<2.477)&(zz<8.94)&(zz>2.719)
 indices=np.where(mask)[0]
 if len(indices)<1:return np.empty((0,3))
 sel=indices[-min(15000,len(indices)):]
 return np.column_stack((xx[sel],yy[sel],zz[sel]))
def fallpath(P,r,start,side,landing=None):
 # Vertical quadratic drag. Horizontal velocity lags the wind as a leaf separates.
 x,y,z=P;g=9.80665
 vt=r.uniform(.965,1.526)
 w=r.uniform(4.1,7.44);phase=r.uniform(-pi,pi);yaw=r.uniform(-pi,pi)
 vx=r.uniform(-.081,.493);vy=-side*r.uniform(.011,.214)
 lean=r.uniform(.134,.286);radius=r.uniform(.083,.244);spin=r.choice([-1,1])*r.uniform(1.737,4.887)
 def position(t):
  tm=t-.231*(1.-exp(-t/.231))
  g1=w*tm+phase
  dx=radius*(sin(g1)-sin(phase))
  dy=radius*.711*(cos(g1*.86)-cos(phase*.86))
  return (x+vx*tm+dx,y+vy*tm+dy)
 def ang(t):
  k=w*t+phase
  return (lean*1.39*cos(k*.611)+.211*sin(k),.615*sin(k+.158),yaw+spin*t+.573*sin(k))
 def when(h):return vt/g*acosh(exp((z-zz7-h)*g/vt**2))
 end=when(.004)
 pt=position(end)
 if abs(pt[1])>2.574:return
 for k in range(3):
  height=max(.000061,landing(*pt,ang(end)[2]) if landing else .004)
  end=when(height);pt=position(end)
  if abs(pt[1])>2.57:return
 after=ceil(30.*end)
 times=np.minimum(np.arange(after+1,dtype=float)/30,end)
 path=[];angles=[]
 for t in times:
  h=z-vt**2/g*log(cosh(g*t/vt))
  # The curl rotates to rest during the last few centimetres.
  u=max(0.,min(1.,(h-zz7-height)/.135));u=u*u*(3-2*u)
  roll,pitch,rot=ang(t)
  path.append(QG.xyz(*position(t),max(h,zz7+height)));angles.append((u*roll,u*pitch,rot+QG.a))
 return path,angles,end
def drifting(trees,tt):
 cache={};q=QG
 tileids={(round(x/TILE),round(y/TILE)):(x,y,t,k,o)for x,y,t,k,o in tt}
 def support(x,y):
  i=round(x/TILE);j=round(y/TILE)
  if (i,j)not in tileids:return 0
  x0,y0,t,k,o=tileids[i,j]
  if k not in cache:cache[k]=BVHTree.FromPolygons([v.co for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons])
  dx,dy=move2(0,0,-t,x-x0,y-y0)
  hit=cache[k].ray_cast(Vector((dx,dy,.164)),Vector((0,0,-1)),.24)
  z=0. if hit[0] is None else hit[0].z
  if hypot(x-13.582,y+1.46)<.385:z=max(z,.021)
  return z
 rec.chapter('银杏 · 落叶','DRIFT',q.xyz(15,0,2.3),28.,26,-86,19,4,.28)
 rec.view=lambda u:(q.xyz(24.19-u*1.929,-1.317,.918+u*.542),q.xyz(15.-u*2.03,-.456,1.746+u*.526),39.)
 r=Random(837672)
 leaves=Variants('飘落的银杏叶',group+'/风中',9,lambda b,r,k:petal(b,0,0,0,.114,.113,r.uniform(.476,.947),r.choice([4,6,7,8,9,10,11]),3),721)
 total=0
 for ob,j,side,x,y,z in trees:
  if x>24 or x<-29:continue
  sel=sampletips(ob,x,y)
  if not len(sel):continue
  n=3 if x<0 else 6 if x<17 else 5
  for i in range(n):
   p=sel[r.randrange(len(sel))]
   first=r.randint(-101,225)
   if x>14 and i in (1,4):
    first=round(97-p[2]*21)+r.randint(-36,21)
   size=r.uniform(.791,1.144)
   oi=leaves.put(q.xyz(*p),q.a,size,r.randrange(9))
   co=[tuple(o.co*size)for o in oi.data.vertices[:17]]
   def landing(x,y,a):
    return max(support(*move2(x,y,a,dx,dy))-dz for dx,dy,dz in co)+.000112
   for retry in range(7):
    result=fallpath(p,r,first,side,landing)
    if result:break
   assert result
   path,angles,end=result
   switch(oi,'autumn',True,'autumn');oi['起始帧']=first;oi['着地帧']=first+len(path)-1
   oi['母树']=ob.name;oi['实际落差']=path[0][2]-path[-1][2]
   curves(oi,'秋风 · '+str(total+1),{'location':path,'rotation_euler':angles},first)
   total+=1
   assert abs(angles[-1][0])+abs(angles[-1][1])<.0001
 s.frame_set(1)
 count['风中银杏']=total;print('FALL',total,flush=True)
 rec.take('从真实树梢取起点，按空气阻力计算落叶轨迹，在叶层表面停下',8,True,True)

