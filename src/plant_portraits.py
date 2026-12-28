"""Orthographic previews lit on a real ground plane. Only linked meshes from the working master."""
from pathlib import Path
import bpy,math,numpy as np,os,time,sys,json
from mathutils import Vector
sys.path.insert(0,str(Path.cwd()/'src'))
from render_threads import render_threads
import herbarium as h
D=bpy.data;S=bpy.context.scene
def say(*a):print(*a,flush=True)
def stage():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 global S
 S=bpy.context.scene
 S.render.engine='CYCLES'
 if os.getenv('GPU'):
  pref=bpy.context.preferences.addons['cycles'].preferences
  pref.compute_device_type='METAL';pref.get_devices()
  for d in pref.devices:d.use=d.type=='METAL'
  assert any(d.use for d in pref.devices)
  S.cycles.device='GPU'
 S.render.threads_mode='FIXED';S.render.threads=render_threads()
 S.render.resolution_percentage=100;S.render.resolution_x=S.render.resolution_y=int(os.getenv('PX','448'))
 S.render.use_persistent_data=True;S.cycles.samples=int(os.getenv('SS','16'));S.cycles.max_bounces=4
 S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=1
 S.cycles.transparent_max_bounces=6;S.cycles.use_denoising=True
 S.cycles.adaptive_threshold=.038;S.cycles.adaptive_min_samples=5
 S.cycles.use_animated_seed=False;S.cycles.filter_width=1.4
 S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGB';S.render.image_settings.color_depth='8'
 S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.01
 w=D.worlds.new('天光');S.world=w;w.use_nodes=True
 z=w.node_tree.nodes.get('Background');z.inputs[0].default_value=(.78,.87,1.,1.);z.inputs[1].default_value=.73
 c=D.cameras.new('图鉴');c.type='ORTHO';c.clip_start=.001;c.clip_end=1800.
 cam=D.objects.new('图鉴',c);S.collection.objects.link(cam);S.camera=cam
 for du,ang,energy,col in [((-3.,-3.8,7.6),.348,3.95,(1.,.915,.766)),((1.3,3.6,2.4),.261,2.16,(1.,.967,.911))]:
  ld=D.lights.new('光','SUN');ld.energy=energy;ld.color=col;ld.angle=ang
  l=D.objects.new('光',ld);l.rotation_euler=(-Vector(du)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(l)
 gm=D.meshes.new('面')
 gm.from_pydata([(-500.,-500.,0.),(500.,-500.,0.),(500.,500.,0.),(-500.,500.,0.)],[],[(0,1,2,3)])
 gd=D.objects.new('平地',gm);S.collection.objects.link(gd)
 mat=D.materials.new('基底');mat.use_nodes=True;shade=mat.node_tree.nodes.get('Principled BSDF')
 shade.inputs['Roughness'].default_value=.91
 shade.inputs['Specular IOR Level'].default_value=.08
 gm.materials.append(mat)
 return cam,shade
def shoot(row,me,cam,shade):
 i=row['i']
 assert not row['faces']or len(me.polygons)==row['faces'],(i,me.name,len(me.polygons),row['faces'])
 o=D.objects.new(row['name'],me);S.collection.objects.link(o)
 co=np.empty((len(me.vertices),3),np.float32);me.vertices.foreach_get('co',co.ravel())
 hgt=float(co[:,2].max())
 pt=co[co[:,2]>=-.001]
 assert len(pt)>0 and np.isfinite(co).all()
 water=i>=45
 pitch=math.radians(({38:15,39:27,40:28,41:25,42:14,43:18,44:15,45:40,46:34,47:54,48:55}).get(i,10 if i<21 else 15 if i<=30 else 22))
 az=math.radians(({6:20,8:28,13:55,18:38,20:30,31:62,32:-32,42:31,46:-58,48:17}).get(i,28))
 f=Vector((math.sin(az)*math.cos(pitch),-math.cos(az)*math.cos(pitch),math.sin(pitch)))
 q=(-f).to_track_quat('-Z','Y');cam.rotation_euler=q.to_euler()
 b=np.einsum('ij,jk->ik',pt,np.asarray(q.to_matrix()),optimize=False)
 assert np.isfinite(b).all()
 a=b.min(axis=0);c=b.max(axis=0);ext=(c-a)
 mid=Vector(.5*(a+c));cam.data.ortho_scale=float(max(ext[:2])*1.183)
 cam.location=q@mid+f*(max(hgt,cam.data.ortho_scale)*3.3+.15)
 shade.inputs[0].default_value=(.072,.183,.208,1.)if water else (.112,.157,.172,1.)if i in (13,15,19,38)else (.539,.568,.541,1.)
 S.render.filepath=str(h.photo(i).resolve())
 t=time.time();status=bpy.ops.render.render(write_still=True)
 assert status=={'FINISHED'} and h.photo(i).stat().st_size>2000
 D.objects.remove(o,do_unlink=True)
 say('PORTRAIT',i,row['name'],round(time.time()-t,3))
 return dict(row,faces=len(me.polygons),height=hgt,low=float(co[:,2].min()),sha256=h.sha(h.photo(i)),width=cam.data.ortho_scale)
def main(ids):
 start=time.time();todo=h.plan()
 if ids:todo=[r for r in todo if r['i']in ids]
 h.folder().mkdir(exist_ok=True,parents=True)
 cam,shade=stage()
 path=str(Path('build',os.getenv('MASTER','release10')+'.blend').resolve())
 with D.libraries.load(path,link=False)as (src,dst):
  absent=[i['mesh']for i in todo if i['mesh']not in src.meshes]
  assert not absent,absent
  dst.meshes=[i['mesh']for i in todo]
 say('LOADED',len(todo),len(D.meshes),len(D.materials))
 report=[]
 for r in todo:
  try:
   m=D.meshes[r['mesh']]
   report.append(shoot(r,m,cam,shade))
   (h.folder()/'pass.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
  except Exception as e:
   say('FAILED',r,e);raise
 say('PORTRAITS READY',len(report),round(time.time()-start,1))
if __name__=='__main__':main([int(z)for z in sys.argv[sys.argv.index('--')+1:]] if '--'in sys.argv else [])
