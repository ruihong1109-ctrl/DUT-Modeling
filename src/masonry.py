"""Openings, coursed bricks and arches. Every wall is a profile extruded normal to its plane.
Coordinates are in metres. -Y points out of the façade, sides face left and right."""
from hardscape import *
from functools import lru_cache
brickkits={}
def brickkit(prefix,swatch,mortar='938d84',w=.24,h=.074,gap=.0071,rough=.726):
 """Near surfaces use separate bricks, upper storeys use an equivalent, metre-scaled brick shader."""
 if prefix in brickkits:return
 brickkits[prefix]=(w,h,gap,len(swatch))
 for j,code in enumerate(swatch):material(prefix+str(j),code,rough,.019,0,.132,24.61,.0037)
 material(prefix+'grout',mortar,.796,.01,0,.07,12.3,.0016)
 m=material(prefix,swatch[0],rough,.015)
 nt=m.node_tree;n=nt.nodes;link0=nt.links.new
 p=n.get('Principled BSDF');p.location=(362,121);n.get('Material Output').location=(675,153)
 coord=n.new('ShaderNodeTexCoord');coord.location=(-1106,51)
 texture=n.new('ShaderNodeTexBrick');texture.location=(-817,243);texture.offset=.5;texture.offset_frequency=2;texture.squash=1.;texture.squash_frequency=2
 texture.inputs['Color1'].default_value=(*srgb(swatch[0]),1)
 texture.inputs['Color2'].default_value=(*srgb(swatch[-1]),1)
 texture.inputs['Mortar'].default_value=(*srgb(mortar),1)
 for key,val in [('Scale',1.),('Mortar Size',gap*.5),('Mortar Smooth',.65),('Bias',.063),('Brick Width',w),('Row Height',h)]:texture.inputs[key].default_value=val
 link0(coord.outputs['UV'],texture.inputs['Vector'])
 no=n.new('ShaderNodeTexNoise');no.location=(-791,-251)
 no.inputs['Scale'].default_value=14.42;no.inputs['Detail'].default_value=3.4;no.inputs['Roughness'].default_value=.73
 link0(coord.outputs['Object'],no.inputs['Vector'])
 ramp=n.new('ShaderNodeValToRGB');ramp.location=(-517,-239)
 for j,r in enumerate([.628,1.123]):
  ramp.color_ramp.elements[j].color=(r,r,r,1)
  ramp.color_ramp.elements[j].position=[.128,.802][j]
 link0(no.outputs[0],ramp.inputs[0])
 mix=n.new('ShaderNodeMixRGB');mix.location=(-166,188);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.757
 link0(texture.outputs['Color'],mix.inputs[1]);link0(ramp.outputs[0],mix.inputs[2]);link0(mix.outputs[0],p.inputs['Base Color'])
 relief=n.new('ShaderNodeBump');relief.location=(-222,-132)
 relief.inputs['Strength'].default_value=.49;relief.inputs['Distance'].default_value=.0026
 link0(no.outputs[0],relief.inputs['Height'])
 face=n.new('ShaderNodeBump');face.location=(69,-104);face.invert=True
 face.inputs['Strength'].default_value=.527;face.inputs['Distance'].default_value=.0042
 link0(texture.outputs['Fac'],face.inputs['Height']);link0(relief.outputs[0],face.inputs['Normal']);link0(face.outputs[0],p.inputs['Normal'])
def metres(ob,always=False):
 # Use the face's horizontal tangent as U, and local height as V.
 if not ob or ob.type!='MESH':return ob
 me=ob.data
 if not always and all(m.name not in brickkits for m in me.materials):return ob
 if me.uv_layers.get('砌筑 · 米'):return ob
 n=len(me.loops);nv=len(me.vertices);nf=len(me.polygons)
 points=np.empty(nv*3,dtype='f');me.vertices.foreach_get('co',points);points=points.reshape((-1,3))
 idx=np.empty(n,dtype=np.int32);me.loops.foreach_get('vertex_index',idx)
 xyz=points[idx]
 normal=np.empty(3*nf,dtype='f');me.polygons.foreach_get('normal',normal)
 lengths=np.empty(nf,dtype=np.int32);me.polygons.foreach_get('loop_total',lengths)
 norm=normal.reshape((-1,3))
 div=np.maximum(np.linalg.norm(norm[:,:2],axis=1),.001)
 tx=-norm[:,1]/div;ty=norm[:,0]/div
 vertical=np.abs(norm[:,2])<.82
 uv=np.empty((n,2),dtype=np.float32)
 uv[:,0]=np.repeat(np.where(vertical,tx,1.),lengths)*xyz[:,0]+np.repeat(np.where(vertical,ty,0),lengths)*xyz[:,1]
 uv[:,1]=np.where(np.repeat(vertical,lengths),xyz[:,2],xyz[:,1])
 layer=me.uv_layers.new(name='砌筑 · 米',do_init=False)
 layer.data.foreach_set('uv',uv.ravel())
 return ob
def solid_xz(b,pg,y,depth,m,skin=None):
 # Sweep an elevation into the wall. Keep the actual hole right through the wall thickness.
 n=len(b.v)
 b.extrude(pg,0,depth,m,skin)
 for j in range(n,len(b.v)):
  x,z,d=b.v[j];b.v[j]=(x,y+depth-d,z)
def rectangle(x,z,w,h):return box(x-w/2,z,x+w/2,z+h)
def arcparams(w,top,sag):
 r=((w/2)**2+sag*sag)/(2*sag)
 return r,top-r,asin(min(1.,w*.5/r))
def arcpath(x,top,w,sag,n=40,dr=0):
 r,c,a=arcparams(w,top,sag)
 return [(x+(r+dr)*sin((2*j/n-1)*a),c+(r+dr)*cos((2*j/n-1)*a))for j in range(n+1)]
def arched(x,z,w,h,sag,n=36,dr=0):
 top=arcpath(x,z+h,w,sag,n,dr)
 return Polygon([(top[0][0],z),*top,(top[-1][0],z)])
def brickskin(b,pg,prefix,details=1,y=0,seed=85):
 if not details or pg.is_empty:return
 pitch,rise,gap,ncolors=brickkits[prefix]
 rr=Random(seed);l,d,r,t=pg.bounds
 # In the central field, regular courses need no Boolean. Only the border tiles are cut.
 k0=int(floor(d/rise));k1=int(ceil(t/rise))
 j0=int(floor(l/pitch))-1;j1=int(ceil(r/pitch))
 j,k=np.meshgrid(np.arange(j0,j1),np.arange(k0,k1))
 xx=(j.ravel()+.5+.5*(k.ravel()%2))*pitch;zz=(k.ravel()+.5)*rise
 du=(pitch-gap)*.5;dv=(rise-gap)*.5
 shapely.prepare(pg)
 masks=np.asarray([contains_xy(pg,xx+i*du,zz+j*dv)for i in [-1,1]for j in [-1,1]],dtype='b')
 ok=np.sum(masks,axis=0)
 for x,z in zip(xx[ok==4],zz[ok==4]):
  col=prefix+str(rr.randrange(ncolors));offset=rr.uniform(.013,.018)
  if details>1:b.block(x,y-offset*.5+.001,z-dv,du*2,offset+.002,2*dv,col)
  else:b.poly([(x-du,y-offset,z-dv),(x+du,y-offset,z-dv),(x+du,y-offset,z+dv),(x-du,y-offset,z+dv)],col)
 count['clay_bricks']+=int((ok==4).sum())
 edge=(ok>0)&(ok<4)
 for x,z in zip(xx[edge],zz[edge]):
  g=pg.intersection(box(x-du,z-dv,x+du,z+dv))
  if g.area<.000119:continue
  col=prefix+str(rr.randrange(ncolors));solid_xz(b,g,y-.014,.016,col)
  count['clay_bricks']+=1
def punched(b,w,h,holes,mat,depth=.658,z=0,detail=0,limits=None,seed=84):
 # Plumb reveals and a running bond around all of the apertures.
 profile=rectangle(0,z,w,h)
 if holes:profile=profile-unary_union(holes)
 solid_xz(b,profile,0,depth,mat)
 if detail:
  region=profile if limits is None else profile.intersection(limits)
  if not region.is_empty:brickskin(b,region,mat,detail,0,seed)
 return profile
def fanarch(b,x,y,z,w,h,sag,base='hcGrey',loops=1,band=.226,depth=.199,edge=.071,side=True,seed=17):
 # Radial header bricks with a narrow joint. Each course is independently editable.
 rr=Random(seed);pitch,rise,gap,n=brickkits[base]
 r,c,da=arcparams(w,z+h,sag)
 for layer in range(loops):
  r0=r+layer*band;r1=r0+band-.006
  N=max(11,round(2*da*(r0+band/2)/edge))
  step=2*da/N;dt=.5*gap/r0
  yy=y-layer*.048
  soffit=[]
  def pos(dist,a):return (x+dist*sin(a),c+dist*cos(a))
  for j in range(N):
   a0=-da+step*j+dt;a1=-da+step*(j+1)-dt
   pg=Polygon([pos(r0,a0),pos(r1,a0),pos(r1,a1),pos(r0,a1)])
   m=base+str(rr.randrange(n))
   solid_xz(b,pg,yy,depth+.05*layer,m)
   count['voussoirs']+=1
  if side:
   z0=c+r0*cos(da);z1=c+r1*cos(da);nz=max(1,round((z0-z)/rise))
   for d in [-1,1]:
    xx=x+d*(r0+r1)*.5*sin(da)
    for j in range(nz):
     dz=(z0-z)/nz
     b.block(xx,yy+.5*depth,z+j*dz+.003,max(.015,(r1-r0)*sin(da)),depth+.05*layer,dz-.006,base+str(rr.randrange(n)))
     count['clay_bricks']+=1
    if z1>z0+.006:solid_xz(b,Polygon([(x+d*r0*sin(da),z0),(x+d*r1*sin(da),z0),(x+d*r1*sin(da),z1)]),yy,depth+.04*layer,base+'2')
def framed(b,x,z,w,h,glass='skyglass',depth=.36,bronze='iron',div=1,hs=(.725,),reveal='stone',shade=0,opening=False,cap=True,bar=.053):
 # Recessed frame. No covering black surface is placed in front of the opening.
 y=depth
 if isinstance(glass,str):glass=[glass]
 b.block(x,y+.073,z,w+.028,.115,h,'recess')
 levels=[0]+[v*h for v in sorted(hs)]+[h]
 for k in range(div):
  xx=x+(k-(div-1)*.5)*w/div
  for j,(z1,z2)in enumerate(zip(levels,levels[1:])):
   tint=glass[(k*11+j)%len(glass)]
   b.block(xx,y+.009,z+z1+.011,w/div-.018,.056,z2-z1-.017,tint)
  if not k and opening:
   d=min(div,1);ht=(levels[1]-levels[0])
   hinged(b,xx,y-.06,z+.057,w/div-.079,ht-.093,.173,glass[0],bronze,.037)
  if k==0 and shade:
   b.block(xx,y-.019,z+h-shade,w/div-.036,.043,shade,'palealum')
   for v in np.arange(.032,shade-.014,.081):b.block(xx,y-.041,z+h-v,w/div-.057,.025,.018,'anodized')
 for i in range(div+1):b.block(x+(i/div-.5)*w,y-.028,z,bar,.114,h,bronze)
 for hi in levels:b.block(x,y-.035,z+hi-bar*.5,w+.032,.125,bar,bronze)
 if cap:
  b.block(x,(y-.056)*.5,z-.039,w+.061,y+.184,.055,reveal)
  b.block(x,-.12,z-.071,w+.054,.034,.044,'pewter')
  b.block(x,.035,z+h-.084,w+.014,.134,.097,reveal)
 count['panels']+=div*(len(levels)-1)
def archglass(b,x,z,w,h,sag,depth=.664,cl='bridgeglass',n=5,rows=4,edge='frame',door=True,edgewidth=.055):
 pg=arched(x,z,w,h,sag)
 solid_xz(b,pg,depth,.054,cl)
 r,c,_=arcparams(w,h+z,sag)
 pitch=w/n
 for j in range(n+1):
  u=(j-n*.5)*pitch;top=c+sqrt(max(0,r*r-u*u))
  b.block(x+u,depth-.038,z,edgewidth,.128,top-z,edge)
 for j in range(rows):
  zz=z+j*(h-sag)/rows
  b.block(x,depth-.047,zz,w+.041,.148,edgewidth,edge)
 b.rail([(v,depth-.026,u)for v,u in arcpath(x,z+h,w,sag,32)],edgewidth*.7,edge,6)
 if door:leaf_door(b,x,depth-.171,z,min(2.31,w*.614),min(h-sag-.132,2.682),side=edge,panel=cl)

