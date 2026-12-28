"""Capture snapshots of actual meshes and linked instances while the Blender scene is built.
STEP_ARCHIVE=1 enables the stream. Stored in capture/ under the project root.
Only unique geometry is written. Step boundaries and source positions are logged by Record.take().
"""
import os,sys,time,struct,math,json,collections
from pathlib import Path
import bpy,numpy as np
from mathutils import Vector,Matrix
def field(seq,name,dtype,n=1):
 a=np.empty(len(seq)*n,dtype=dtype)
 if len(a):seq.foreach_get(name,a)
 return a.reshape((-1,n)) if n>1 else a
def tint(material):
 if not material:return 0xaaaaaa
 c=np.clip(material.diffuse_color[:3],0.,1.)
 rgba=np.clip(np.rint(np.where(c>.0031308,1.055*c**(1./2.4)-.055,12.92*c)*255.),0,255).astype(int)
 return int(rgba[0]+256*rgba[1]+65536*rgba[2])
def matrix(ob):
 if ob.parent:
  return matrix(ob.parent) @ ob.matrix_parent_inverse @ ob.matrix_basis
 return ob.matrix_basis.copy()
def plain(mat):
 a=np.array(mat,dtype='f')
 if not np.isfinite(a).all():raise ValueError('Invalid object matrix')
 return a[:3,:].ravel().tolist()
class Archive:
 def __init__(self,folder):
  self.path=Path(folder)
  self.bin=open(self.path/'geometry.bin','wb')
  self.index=open(self.path/'meshes.jsonl','w')
  self.refs=open(self.path/'objects.jsonl','w')
  self.seen={};self.live={}
  self.instances=0;self.generated=0;self.nangles=0;self.triangles=0;self.dat={};self.started=time.time()
 def mesh(self,ob):
  data=ob.data
  fallback=tuple((i,slot.material.name if slot.material else '')for i,slot in enumerate(ob.material_slots))
  key=(data.as_pointer(),len(data.vertices),len(data.polygons),fallback)
  if key in self.seen:return self.seen[key]
  if not len(data.polygons):return None
  slot=len(self.seen)
  self.seen[key]=slot
  co=field(data.vertices,'co','f',3)
  mn=np.min(co,axis=0);mx=np.max(co,axis=0)
  if not np.isfinite(co).all():raise ValueError('Non-finite vertex in '+ob.name)
  # Store a packed two's complement normal per vertex. Flat shaded
  # triangles use exact face normals reconstructed from fragment derivatives.
  normals=np.rint(511*np.clip(field(data.vertices,'normal','f',3),-1,1)).astype(np.int32).view('I')&1023
  shade=normals[:,0]+(normals[:,1]<<10)+(normals[:,2]<<20)
  vertices=np.empty((len(co),4),np.float32)
  vertices[:,:3]=co
  vertices[:,3].view('I')[:]=shade
  # Vertex scratch buffers must not overlap the triangle packing peak.
  del co,normals,shade
  triangles=data.loop_triangles
  nf=len(triangles)
  idx=field(triangles,'vertices',np.int32,3)
  faces=np.empty((nf,4),np.uint32)
  faces[:,:3]=idx
  del idx
  mtx=field(data.polygons,'material_index',np.int32)
  smooth=field(data.polygons,'use_smooth',np.bool_)
  mats=np.array([tint(sl.material)for sl in ob.material_slots] or [0xadadae],dtype=np.uint32)
  color=mats[np.minimum(mtx,len(mats)-1)] | (smooth.astype(np.uint32)<<24)
  del mtx,smooth
  span=field(triangles,'polygon_index',np.int32)
  faces[:,3]=color[span]
  info=dict(id=slot,name=data.name,offset=self.bin.tell(),vertices=len(vertices),faces=len(data.polygons),triangles=nf,lo=mn.tolist(),hi=mx.tolist(),species=data.get('species',''),detail=int(data.get('detail',-1)))
  # Every block is aligned to 16 bytes.
  vertices.tofile(self.bin);faces.tofile(self.bin)
  self.index.write(json.dumps(info,ensure_ascii=False)+'\n')
  self.triangles+=nf;self.dat[slot]=info
  return slot
 def obj(self,ob,group,step,mat,source=None,idx=-1,ref=None):
  o=source if source else ob
  slot=self.mesh(o)
  if slot is None:return
  track=plain(mat);k=ob.name
  entry=dict(step=step,mesh=slot,id=self.instances,name=k,group=group,m=track)
  tag=ob.get('季相','')
  if tag:entry['tag']=tag
  if ob.hide_render and not tag:entry['hidden']=True
  if idx!=-1:entry['idx']=idx
  if ref is not None:entry['replace']=ref
  self.refs.write(json.dumps(entry,ensure_ascii=False,separators=(',',':'))+'\n')
  self.instances+=1
  if idx==-1:self.live[k]=(ob,group,tag,slot,track,self.instances-1)
 def stand(self,ob,group,step,mat):
  me=ob.data;lib=bpy.data.collections[ob['母库']]
  idx=field(me.attributes['form'].data,'value',np.int32)
  az=field(me.attributes['turn'].data,'vector','f',3)[:,2]
  sc=field(me.attributes['shape'].data,'vector','f',3)
  xyz=field(me.vertices,'co','f',3)
  delegates=list(lib.objects)
  for j,frm in enumerate(idx):
   tr=mat @ Matrix.Translation(xyz[j]) @ Matrix.Rotation(float(az[j]),4,'Z') @ Matrix.Diagonal(Vector((*sc[j],1.)))
   self.obj(ob,group,step,tr,delegates[frm],idx=j)
   self.generated+=1
 def step(self,rec,entry,pending,flush=False):
  before=self.instances;nb=self.triangles;t0=time.perf_counter()
  for ob,group in pending:
   if ob.type!='MESH':continue
   m=matrix(ob)
   if ob.get('母库'):self.stand(ob,group,rec.n,m)
   else:self.obj(ob,group,rec.n,m,ref=self.live[ob.name][-1] if ob.name in self.live else None)
  pending.clear()
  if flush:
   # A pass for the very small set of pieces later parented, hidden or reoriented.
   for name,(ob,g,tag,id0,a,num) in list(self.live.items()):
    if name not in bpy.data.objects:continue
    m=matrix(ob)
    if self.mesh(ob)!=id0 or tag!=ob.get('季相','') or np.max(abs(np.asarray(a)-plain(m)))>.00001:
     self.obj(ob,g,rec.n,m,ref=num)
  viewpoint=dict(center=list(rec.t),width=rec.w,el=rec.tilt,az=rec.az,turn=rec.travel,zoom=rec.zoom)
  if rec.view:
   poses=[]
   for j in range(33):
    p,q,l=rec.view(j/32.)
    poses.append([*map(float,p),*map(float,q),float(l)])
   viewpoint['poses']=poses
  entry.update(port=viewpoint,change=self.instances-before,new_triangles=self.triangles-nb,archive_ms=round((time.perf_counter()-t0)*1000,2))
  self.bin.flush();self.refs.flush();self.index.flush()
  if rec.n%50==0 or flush:print('STEP_CAPTURE',rec.n,len(self.seen),self.instances,self.generated,self.triangles,round(self.bin.tell()/1e6,1),'MB',round(time.time()-self.started,2),'s',flush=True)

