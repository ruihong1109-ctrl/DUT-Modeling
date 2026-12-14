"""凌水 | Blender 4.5.9 • project geometry, materials and in-process capture."""
import sys,os,random,time,datetime,json,hashlib,inspect,functools
from pathlib import Path
from math import *
from collections import defaultdict
ROOT=Path.cwd()
sys.path.insert(0,str(ROOT/'env/geom'))
import bpy,mathutils
from mathutils import Vector,Matrix
import numpy as np
import shapely
from shapely import affinity
from shapely.geometry import Polygon,MultiPolygon,Point,LineString,box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely.prepared import prep
import mapbox_earcut as ear
from scipy import ndimage
from PIL import Image, ImageDraw
from geodata import *
from takes import ease0
from random import Random
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.name='凌水  /  DALIAN UNIVERSITY OF TECHNOLOGY'
s.unit_settings.system='METRIC'
s.unit_settings.scale_length=1
s.render.fps=30
s.render.fps_base=1.0
s.render.image_settings.file_format='JPEG'
s.render.image_settings.quality=96
s.render.resolution_percentage=100
s.render.resolution_x=1600;s.render.resolution_y=1000
s.render.engine='BLENDER_WORKBENCH'
s.view_settings.view_transform='Standard';s.view_settings.exposure=.7
s.display.render_aa='FXAA'
st=s.display.shading
st.light='STUDIO';st.color_type='MATERIAL';st.show_shadows=True;s.display.matcap_ssao_distance=2.0;st.show_cavity=True;st.cavity_type='WORLD'
st.curvature_ridge_factor=1.22;st.curvature_valley_factor=1.25
st.cavity_ridge_factor=.18;st.cavity_valley_factor=.8
st.show_specular_highlight=True;st.show_object_outline=False
st.background_type='WORLD'
s.display.shadow_shift=0.14;s.display.shadow_focus=0.65
s.display.light_direction=(-.45,.53,-.76)
s.world=bpy.data.worlds.new('天光 · 秋日')
s.world.color=(.070,.094,.116)
start=time.perf_counter()
colls={}; mats={};hist=[];count=defaultdict(int)
def col(path):
 if path in colls:return colls[path]
 parent=col(path.rsplit('/',1)[0])if '/'in path else s.collection
 c=bpy.data.collections.new(path.split('/')[-1]);parent.children.link(c);colls[path]=c
 return c
pending=[];tracking=bool(os.getenv('STEP_ARCHIVE'))
def link(ob,path):
 col(path).objects.link(ob)
 if tracking and ob.type=='MESH':pending.append((ob,path))
 return ob
def look(cam,loc,target,lens=48):
 cam.location=loc;cam.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
 cam.data.lens=lens
def camera(n):
 cd=bpy.data.cameras.new(n);cd.clip_start=.13;cd.clip_end=11500;cd.sensor_width=36
 return link(bpy.data.objects.new(n,cd),'00 · 摄影与日光')
cam=camera('工作相机 | Build');s.camera=cam
class Record:
 def __init__(self):
  self.run=os.environ.get('TAKE','draft')
  self.test=self.run.startswith('draft')
  self.layout=self.run.startswith('layout')
  self.schedule=None
  self.panel=os.getenv('BOARD','normal')
  self.hashes={}
  if os.getenv('USE_LAYOUT'):
   self.schedule=json.loads((ROOT/'build'/(os.getenv('USE_LAYOUT')+'_schedule.json')).read_text())
   self.panel=os.getenv('BOARD','studio')
  if self.panel=='studio':
   s.render.resolution_x=int(os.getenv('WBCOLS','1728'));s.render.resolution_y=round(s.render.resolution_x*10/16)
   s.render.image_settings.quality=97
   s.display.render_aa=os.getenv('WBAA','FXAA')
   s.world.color=(.058,.083,.106)
   st.show_object_outline=False;st.show_specular_highlight=True
   st.cavity_type='BOTH';st.cavity_ridge_factor=.196;st.cavity_valley_factor=.956
   st.curvature_ridge_factor=.483;st.curvature_valley_factor=.891
  self.enabled=self.run!='off'
  self.d=ROOT/'capture'/self.run
  self.d.mkdir(parents=True,exist_ok=True)
  self.files=self.d/'code'
  if self.enabled:self.files.mkdir(exist_ok=True)
  if self.enabled and (self.d/'record.jsonl').exists():raise FileExistsError('Choose a fresh TAKE. Existing build footage preserved.')
  self.stream=None;self.flush_archive=False
  if tracking:
   if not self.enabled:raise ValueError('An archive needs a fresh TAKE')
   from capture_stream import Archive
   self.stream=Archive(self.d)
  self.i=self.ch=self.n=0;self.prev_objs=self.prev_faces=0
  self.facecount=self.meshcount=self.inst=0
  self.chapter('从空场景开始','SCENE', (0,30,0),2850,55,-65,0)
 def chapter(self,name,en,target,width,tilt=40,az=-72,travel=26,steps=12,zoom=.12):
  self.ch+=1;self.view=None;self.name=name;self.en=en;self.t=Vector(target);self.w=width;self.tilt=tilt;self.az=az;self.travel=travel;self.steps=steps;self.part=0;self.zoom=zoom
  print('CHAPTER',self.ch,name,round(time.perf_counter()-start,1),flush=True)
 def take(self,note,frames=5,hold=False,force=False):
  frame=inspect.currentframe().f_back
  while frame.f_back and (frame.f_code.co_filename.endswith('kernel.py') or frame.f_code.co_name in ('hs_send','send','cu','done','register','emit','record','note','put_and_take','complete')) and 'src/'in frame.f_back.f_code.co_filename:frame=frame.f_back
  src=Path(frame.f_code.co_filename).name
  if self.enabled and src not in self.hashes:
   js=Path(frame.f_code.co_filename).read_bytes()
   key=hashlib.sha256(js).hexdigest()[:10]
   filename=Path(src).stem+'_'+key+'.py'
   (self.files/filename).write_bytes(js)
   self.hashes[src]=filename
  self.n+=1
  k=max(1,int(round(frames*float(os.environ.get('SPEED','1')))))
  if self.test:k=int(force or self.part==0 or self.part==self.steps-1 or (self.part%max(self.steps//4,2)==0))
  if not self.enabled or self.layout:k=0
  if self.schedule:
   match=self.schedule[self.n-1]
   assert match[:2]==[self.name,note],(self.n,self.name,note,match)
   _,_,fi,k,nf,length=match
  if os.getenv('ISAMPLE')and self.enabled:
   k=1 if self.n in set(map(int,os.getenv('ISAMPLE').split()))else 0
  if k and self.panel=='studio':
   s.view_settings.exposure=1.153 if self.view else .648
   st.show_shadows=not self.view
  entry=dict(revision=self.hashes.get(src,''),suggested=frames,inside=self.view is not None,fn=frame.f_code.co_name,ch=self.ch,chapter=self.name,en=self.en,step=self.n,part=self.part,action=note,objects=len(s.objects),faces=self.facecount,instances=self.inst,source=src,line=frame.f_lineno,time=datetime.datetime.now().isoformat(timespec='milliseconds'),first=self.i,count=k,hold=hold)
  if self.stream:self.stream.step(self,entry,pending,self.flush_archive)
  hist.append(entry)
  for j in range(k):
   f=min(1,(self.part+(j+.4)/k)/max(1,self.steps))
   length0=self.steps*.427
   travel=self.travel
   if self.schedule:
    f=ease0((fi+j+.5)/nf)
    length0=length
    travel=copysign(min(abs(self.travel),10.6*length0),self.travel)
   a=radians(self.az+travel*(f-.5))
   b=radians(self.tilt-min(5,1.179*length0)*sin(pi*(f-.25)))
   dist=self.w*(1+min(self.zoom,length0*.073)*(.5-f))*1.65
   loc=self.t+Vector((cos(a)*cos(b),sin(a)*cos(b),sin(b)))*dist
   if self.view is not None:
    p,q,le=self.view(f);look(cam,p,q,le);cam.data.clip_start=.086
   else:look(cam,loc,self.t,59.4);cam.data.clip_start=max(.003,dist*.09)
   if j==0:entry['pose']=[list(cam.location),list(cam.rotation_euler),float(cam.data.lens)]
   s.render.filepath=str(self.d/f'{self.i:05}.jpg')
   bpy.ops.render.render(write_still=True)
   self.i+=1
  self.part+=1
  if self.enabled:
   with (self.d/'record.jsonl').open('a') as fp:fp.write(json.dumps(entry,ensure_ascii=False)+'\n')
  if self.n%10==0:print('CAPTURE',self.i,self.n,note,entry['objects'],entry['faces'],flush=True)
rec=Record()
def srgb(c):
 if isinstance(c,str):c=[int(c.lstrip('#')[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(t/12.92 if t<=.04045 else ((t+.055)/1.055)**2.4 for t in c)
def material(name,c,rough=.63,metal=0.,emit=0.,grain=0,scale=.55,bump=0.,glass=False):
 m=bpy.data.materials.new(name);rgb=srgb(c);m.diffuse_color=(*rgb,1);m.use_nodes=True
 nt=m.node_tree;nodes=nt.nodes;wire=nt.links.new
 p=nodes.get('Principled BSDF');p.location=(0,100)
 p.inputs['Base Color'].default_value=(*rgb,1)
 p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
 if emit:
  p.inputs['Emission Color'].default_value=(*rgb,1);p.inputs['Emission Strength'].default_value=emit
 if glass:
  p.inputs['Coat Weight'].default_value=.42;p.inputs['Coat Roughness'].default_value=.085
 if grain or bump:
  tc=nodes.new('ShaderNodeTexCoord');tc.location=(-950,100)
  no=nodes.new('ShaderNodeTexNoise');no.location=(-700,150);no.inputs['Scale'].default_value=scale;no.inputs['Detail'].default_value=4;no.inputs['Roughness'].default_value=.62
  wire(tc.outputs['Object'],no.inputs['Vector'])
  ramp=nodes.new('ShaderNodeValToRGB');ramp.location=(-425,200)
  for i,k in enumerate([1-grain,1+grain]):
   ramp.color_ramp.elements[i].position=[.17,.82][i];ramp.color_ramp.elements[i].color=tuple(max(.0001,x*k)for x in rgb)+(1,)
  wire(no.outputs['Fac'],ramp.inputs['Fac']);wire(ramp.outputs[0],p.inputs['Base Color'])
  if bump:
   bu=nodes.new('ShaderNodeBump');bu.location=(-240,-160);bu.inputs['Strength'].default_value=.34;bu.inputs['Distance'].default_value=bump
   wire(no.outputs[0],bu.inputs['Height']);wire(bu.outputs['Normal'],p.inputs['Normal'])
 mats[name]=m;return m
def palette():
 def fill(line,**opts):
  for it in line.split():
   key,c=it.split('=');material(key,c,**opts)
 fill('porcelain=efeee5 limestone=ded3ba cream=e7ddc8 sandstone=cabb9d white=e4e6e3 chalk=f6f3e9 travertine=d9c5a5 plaster=c9ced1 grey=b2b8b7 stone=98998e concrete=a9a79e base=857e74 warmgrey=ad9f90 tile=d6c9b6 bronze=a9875a',grain=.12,scale=.9,bump=.024)
 fill('brick=a5523e russet=873f31 sienna=ba6044 redtile=874238 clay=ad674e ashbrick=975f50 faded=b37f6c pinkbrick=bb8f80',grain=.23,scale=1.85,bump=.019)
 fill('zinc=818989 slate=576370 darkroof=42505b roof=96968c tar=606566 bluegrey=657787 tileblue=57889e tilegreen=70a39b warmroof=9b8c80',grain=.17,scale=1.5,bump=.028)
 fill('wood=925538 mahogany=68392c cedar=b98455 teak=aa7151 timber=704a36 trunk=5a4836 branch=42372c bark=77614d',grain=.3,scale=2.8,bump=.031)
 fill('iron=2d393e frame=43535b black=222932 pewter=7d8a90 silver=c0cacc inox=dde1db enamel=eeeae0 copper=b48248 gold=d5a257 coral=d94231 vermilion=ce362f red=b5392d midnight=22354b graphite=3b454f indigo=1d466b cyan=337b93',rough=.34,metal=.38)
 fill('glass=427088 skyglass=79a2b3 jadeglass=416668 smoked=2b424f lakeglass=577989 deepglass=213745 blueglass=487497 steelglass=536979 mossglass=4b666b night=1a2b34',rough=.20,metal=.46,glass=True)
 fill('asphalt=666b6d path=c7b9a8 sand=decead pavers=c6c1b7 rose=b99b88 curb=bebeb4 gravel=94918a deck=ad6753 cycle=a85643 track=508d9f trackside=b45b48 court=538e81 courtred=b4614e grass=78955b green=779c47 turf=51884a turflight=69a450 pitch=579463',grain=.27,scale=.75,bump=.018)
 fill('hedge=487231 topiary=638742 juniper=284c39 leaf=4e743d fern=719843 pine=214736 darkleaf=2e5234 fairway=8aa84d moss=637e3a olive=849245 park=77925b forest=366147 field=748d4c forest2=385b3f forest3=526941',grain=.38,scale=.33,bump=.11)
 fill('mark=f6f2dc ochre=e4ae56 butter=f4ca5a petal=c3464c blue=2761a2 sky=68a4ca greenblue=396c76 violet=71436a blossom=d98684 sunshine=f3b83f rubber=24272a navy=254264 pale=ddd8c5 bus=28789b')
 material('lamp','ffdb91',.42,.05,1.5)
 material('lit','ffcf89',.37,.16,.65)
 material('foam','d1ecf2',.22,.12,.12)
 material('water','31716f',.105,.37,0,.34,.42,.09,True)
 material('pool','508f9b',.135,.36,0,.23,1.2,.042,True)
 material('ocean','497587',.35,.29,0,.25,.08,.16)
def parts(g):
 if g.is_empty:return
 if g.geom_type=='Polygon':yield g
 elif hasattr(g,'geoms'):
  for h in g.geoms:yield from parts(h)
def lines(g):
 if g.is_empty:return
 if g.geom_type in ('LineString','LinearRing'): yield g
 elif hasattr(g,'geoms'):
  for h in g.geoms:yield from lines(h)
def circle(x,y,r,n=36):return [(x+r*cos(2*pi*i/n),y+r*sin(2*pi*i/n))for i in range(n)]
def mid(p,q,t=.5):return tuple(a+(b-a)*t for a,b in zip(p,q))
def move2(x,y,a,dx,dy): return (x+cos(a)*dx-sin(a)*dy,y+sin(a)*dx+cos(a)*dy)
def tri(pg):
 rings=[np.asarray(l.coords[:-1],dtype=np.float64)[:,:2] for l in [pg.exterior,*pg.interiors]if len(l.coords)>=4]
 if not rings:return [],[]
 p=np.vstack(rings);ids=np.cumsum([len(k) for k in rings],dtype=np.uint32)
 return p.tolist(),ear.triangulate_float64(p,ids).reshape((-1,3)).tolist()
class Mesh:
 """An editable mesh for a named assembly. Coordinates in metres."""
 def __init__(self):
  self.v=[];self.f=[];self.mi=[];self.slots={};self.smooth=[]
 def idx(self,m):
  if m not in self.slots:self.slots[m]=len(self.slots)
  return self.slots[m]
 def poly(self,pts,m,smooth=False):
  j=len(self.v);self.v.extend(pts);self.f.append(tuple(range(j,len(self.v))));self.mi.append(self.idx(m))
  if smooth:self.smooth.append(len(self.f)-1)
 def face(self,fc,m,smooth=False):
  self.f.append(tuple(fc));self.mi.append(self.idx(m))
  if smooth:self.smooth.append(len(self.f)-1)
 def block(self,x,y,z,w,d,h,m,a=0,top=None):
  # z at bottom
  i=len(self.v);u=w*.5;v=d*.5
  if not a:base=((x-u,y-v),(x+u,y-v),(x+u,y+v),(x-u,y+v))
  else:
   ux,uy=u*cos(a),u*sin(a);vx,vy=-v*sin(a),v*cos(a)
   base=((x-ux-vx,y-uy-vy),(x+ux-vx,y+uy-vy),(x+ux+vx,y+uy+vy),(x-ux+vx,y-uy+vy))
  self.v.extend((r,t,z)for r,t in base);self.v.extend((r,t,z+h)for r,t in base)
  self.f.extend(((i+3,i+2,i+1,i),(i,i+1,i+5,i+4),(i+1,i+2,i+6,i+5),(i+2,i+3,i+7,i+6),(i+3,i,i+4,i+7),(i+4,i+5,i+6,i+7)))
  self.mi.extend([self.idx(m)]*5+[self.idx(top or m)])
 def extrude(self,g,z,h,m,top=None,bottom=True):
  if isinstance(g,(tuple,list)):g=Polygon(g)
  for pg in parts(g):
   if pg.area<.000001:continue
   pg=orient(pg,1.);p,tr=tri(pg)
   i=len(self.v);n=len(p)
   if not n:continue
   self.v.extend((x,y,z+h)for x,y in p)
   for q in tr:self.face((i+k for k in q),top or m)
   if not h:continue
   self.v.extend((x,y,z)for x,y in p)
   if bottom:
    for q in tr:self.face((i+n+k for k in reversed(q)),m)
   j=i
   for r in [pg.exterior,*pg.interiors]:
    l=len(r.coords)-1
    for u in range(l):
     k=j+u;d=j+(u+1)%l;self.face((k+n,d+n,d,k),m)
    j+=l
 def beam(self,p,q,w,m,h=None,up=(0,0,1)):
  a=Vector(p);b=Vector(q);t=b-a
  if t.length<.00001:return
  t.normalize();u=t.cross(Vector(up))
  if u.length<.00001:u=t.cross(Vector((1,0,0)))
  u.normalize();v=t.cross(u);u*=w/2;v*=(h if h!=None else w)/2
  i=len(self.v)
  for r in (a,b):self.v.extend([tuple(r-u-v),tuple(r+u-v),tuple(r+u+v),tuple(r-u+v)])
  self.f.extend(((i+3,i+2,i+1,i),(i,i+1,i+5,i+4),(i+1,i+2,i+6,i+5),(i+2,i+3,i+7,i+6),(i+3,i,i+4,i+7),(i+4,i+5,i+6,i+7)))
  self.mi.extend([self.idx(m)]*6)
 def tube(self,p,q,r,m,n=10,r2=None,smooth=True):
  a=Vector(p);b=Vector(q);t=b-a
  if t.length<.00001:return
  t.normalize();u=t.cross(Vector((0,0,1)if abs(t.z)<.98 else (1,0,0))).normalized();v=t.cross(u);i=len(self.v)
  basis=[u*cos(2*pi*j/n)+v*sin(2*pi*j/n)for j in range(n)]
  self.v.extend(tuple(a+d*r) for d in basis);self.v.extend(tuple(b+d*(r2 if r2!=None else r))for d in basis)
  self.face(range(i+n-1,i-1,-1),m);self.face(range(i+n,i+2*n),m)
  for j in range(n):
   k=i+j;l=i+(j+1)%n;self.face((k,l,l+n,k+n),m,smooth)
 def cyl(self,x,y,z,r,h,m,n=16,r2=None,smooth=True):self.tube((x,y,z),(x,y,z+h),r,m,n,r2,smooth)
 def sphere(self,x,y,z,rx,ry,rz,m,n=10,k=6,smooth=True,jitter=0,rng=random):
  i=len(self.v);self.v.append((x,y,z-rz))
  for j in range(1,k):
   a=pi*(j/k-.5)
   for l in range(n):
    b=pi*(2*l+(j%2)*.5)/n;f=1+(rng.random()-.5)*jitter if jitter else 1
    self.v.append((x+cos(a)*cos(b)*rx*f,y+cos(a)*sin(b)*ry*f,z+sin(a)*rz*f))
  self.v.append((x,y,z+rz));it=len(self.v)-1
  for j in range(n):
   a=i+1+j;b=i+1+(j+1)%n
   self.face((i,b,a),m,smooth)
   for l in range(k-2):self.face((a+l*n,b+l*n,b+(l+1)*n,a+(l+1)*n),m,smooth)
   self.face((a+(k-2)*n,b+(k-2)*n,it),m,smooth)
 def rail(self,points,r,m,n=7,close=False):
  if close:points=points+[points[0]]
  for a,b in zip(points,points[1:]): self.tube(a,b,r,m,n)
 def emit(self,name,group,loc=(0,0,0),a=0,bevel=0,info=None,origin=None):
  if not self.f:return
  me=bpy.data.meshes.new(name)
  if origin is not None:
   self.v=(np.asarray(self.v)-np.asarray(origin)).tolist()
   loc=origin
  me.from_pydata(self.v,[],self.f)
  for m in self.slots:me.materials.append(mats[m])
  me.polygons.foreach_set('material_index',np.asarray(self.mi,dtype=np.int32))
  if self.smooth:
   sm=np.zeros(len(self.f),dtype=np.bool_);sm[self.smooth]=True;me.polygons.foreach_set('use_smooth',sm)
  me.update()
  o=link(bpy.data.objects.new(name,me),group)
  o.location=loc;o.rotation_euler.z=a
  if bevel:
   mod=o.modifiers.new('边缘柔化','BEVEL');mod.width=bevel;mod.segments=2;mod.limit_method='ANGLE';mod.angle_limit=.61;mod.harden_normals=True
  if info:
   for k,v in info.items():o[k]=v
  rec.facecount+=len(self.f);rec.meshcount+=1
  return o
class Frame:
 """2D local-to-world building coordinate system. The main facade faces local -Y."""
 def __init__(self,x,y,z,a=0):
  self.x,self.y,self.z,self.a=x,y,z,a;self.co=cos(a);self.si=sin(a)
 def xy(self,u,v):return (self.x+self.co*u-self.si*v,self.y+self.si*u+self.co*v)
 def xyz(self,u,v,w=0):return (*self.xy(u,v),self.z+w)
 def inv(self,x,y):return ((x-self.x)*self.co+(y-self.y)*self.si,(y-self.y)*self.co-(x-self.x)*self.si)
 def put(self,mesh,name,grp,**kw):return mesh.emit(name,grp,(self.x,self.y,self.z),self.a,**kw)
 def pg(self,p):return affinity.translate(affinity.rotate(p,self.a,(0,0),use_radians=True),self.x,self.y)
def add_inst(mesh,name,group,xyz,a=0,scale=(1,1,1)):
 ob=link(bpy.data.objects.new(name,mesh),group)
 ob.location=xyz;ob.rotation_euler.z=a;ob.scale=scale
 rec.inst+=1
 return ob
def save(path):
 s.camera=cam
 bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/path),compress=True,check_existing=False)
def status():
 if rec.schedule:assert rec.n==len(rec.schedule),(rec.n,len(rec.schedule))
 print('MODEL',len(s.objects),rec.facecount,rec.inst,'TAKES',rec.i,'TIME',time.perf_counter()-start,flush=True)
