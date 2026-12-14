"""Individual stone paving fields with true boundary cuts and variable bond patterns.
Each finish can be a top-only face (far distance), a solid tile, or a solid with a bevel course."""
from hardscape import *
def tessellate(b,area,z,dx,dy,spec,center=(0.,0.),a=0.,detail=1,stagger=0.,grout='jointpale',pitch=.009,seed=179,thick=.061,base=True):
 if area.is_empty:return
 st=len(b.v)
 field=affinity.rotate(affinity.translate(area,-center[0],-center[1]),-a,(0,0),use_radians=True)
 if not field.is_valid:field=field.buffer(0)
 l,d,r,t=field.bounds
 if base:b.extrude(segmentize(field,1.448),z-.29,.274,grout,grout,bottom=False)
 # Calculate perimeter intersections separately so the middle of a large field stays cheap.
 rng=Random(seed)
 ju,iu=np.meshgrid(np.arange(math.floor(l/dx)-2,math.ceil(r/dx)+1),np.arange(math.floor(d/dy)-1,math.ceil(t/dy)+1))
 ju,iu=ju.ravel(),iu.ravel()
 cx=dx*(ju+.5+(stagger*iu)%1);cy=dy*(iu+.5)
 hw=.5*(dx-pitch);hh=.5*(dy-pitch)
 shapely.prepare(field)
 eroded=field.buffer(-math.hypot(hw,hh)-.0008,quad_segs=2)
 grown=field.buffer(math.hypot(hw,hh)+.0008,quad_segs=2)
 shapely.prepare(eroded);shapely.prepare(grown)
 full=contains_xy(eroded,cx,cy);partial=contains_xy(grown,cx,cy)&~full
 for i in np.flatnonzero(full|partial):
  x,y=cx[i],cy[i];ix,iy=int(ju[i]),int(iu[i])
  m=spec(ix,iy,x,y) if callable(spec)else spec
  if m is None:continue
  if isinstance(m,(list,tuple)):m=rng.choice(m)
  if m.startswith('grain'):m=m+str(rng.randrange(6))
  amount=detail(ix,iy,x,y)if callable(detail)else detail
  z1=z+rng.uniform(-.00041,.00041)
  if full[i]:paver(b,x,y,z1,dx,dy,m,pitch,min(.0041,min(hw,hh)*.04),thick,amount)
  else:
   piece=box(x-hw,y-hh,x+hw,y+hh)
   if field.contains(piece):paver(b,x,y,z1,dx,dy,m,pitch,min(.0041,min(hw,hh)*.04),thick,amount)
   elif field.intersects(piece):
    cut=field.intersection(piece)
    if cut.area<.000496:continue
    hd=thick if amount>0 else 0
    b.extrude(cut,z1-hd,hd,m)
    count['paver_cut']+=1
 place(b,st,*center,0,a)
def patchheight(b,st,grade):
 if not b.v[st:]:return
 co=np.asarray(b.v[st:],dtype='d')
 co[:,2]+=grade(co[:,0],co[:,1])
 b.v[st:]=co.tolist()
def clipped_walk(pg,z,mat,thickness=.116):
 b=Mesh();b.extrude(segmentize(pg,1.384),z-thickness,thickness,mat);return b
def boxwood():
 if 'boxleaf0' in mats:return
 for i,t in enumerate(['284525','35552a','47662b','537435','628137','73913b','7f993f','88a347','567027']):
  material('boxleaf'+str(i),t,.644,.012,.019,.33,24.837,.003)
 for key,cl in [('boxshade','284926'),('boxbright','496633')]:
  m=material(key,cl,.702,.011,0,.888,17.943,.023)
  tree=m.node_tree
  no=next(a for a in tree.nodes if a.type=='TEX_NOISE')
  no.inputs['Detail'].default_value=3.81;no.inputs['Roughness'].default_value=.632
  ramp=next(a for a in tree.nodes if a.type=='VALTORGB').color_ramp
  ramp.elements[0].position=.349;ramp.elements[1].position=.711
  bm=next(a for a in tree.nodes if a.type=='BUMP')
  bm.inputs['Strength'].default_value=.917
def clipped_shrub(b,x,y,z,w,d,h,material_set,rr,detail=1):
 # Tightly clipped elliptic masses. Anchor every newly oriented leaf to the surface.
 boxwood()
 lite=material_set[0] not in ('darkleaf','juniper','pine')
 b.sphere(x,y,z+h*.425,w*.477,d*.477,h*.522,'boxbright' if lite else 'boxshade',19,13,True,.105,rr)
 n=max(26,round((w+d+h)*(60+detail*95)))
 for i in range(n):
  phi=i*2.39996323;zz=rr.uniform(-.811,1.0);r=math.sqrt(1-zz*zz)
  cx,cy,cz=x+w*.466*r*cos(phi),y+d*.466*r*sin(phi),z+h*(.43+.487*zz)
  s=rr.uniform(.038,.073)*min(w,d,1.35)
  m='boxleaf'+str(rr.choice([2,3,4,4,5,6,7,8]if lite else[0,0,1,1,2,2,3,4,5,8]))
  if detail:
   for j in range(2 if detail==2 else 1):
    a=phi+rr.uniform(-1.154,1.154)
    blade(b,cx,cy,cz,a,s*rr.uniform(.57,1.252),s*(.539+r),s*(1.047+.911*zz),s*.372,m,2)
  else:blade(b,cx,cy,cz,phi,s*1.733,s*1.377,s*(.993+zz),s*.22,m,1)
def splitstones(b,ln,z,w,ht,length,mat='grainlight',gap=.009,seed=482):
 r=Random(seed)
 n=max(1,round(ln.length/length))
 for j in range(n):
  x,y,a=section(ln,(j+.5)*ln.length/n)
  m=mat+str(r.randrange(6))if mat.startswith('grain')else mat
  b.block(x,y,z-ht,ln.length/n-gap,w,ht,m,a)
 count['kerb']+=n

