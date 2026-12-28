"""Golden hour and daytime looks for the campus film."""
import bpy,math,os
from mathutils import Vector
from math import sin,cos,pi,radians
def design(s,mode='day'):
 sky=s.world;sky.use_nodes=True
 nt=sky.node_tree;nt.nodes.clear()
 new=nt.nodes.new;wire=nt.links.new
 out=new('ShaderNodeOutputWorld');out.location=(620,100)
 col=new('ShaderNodeBackground');col.location=(385,100)
 wire(col.outputs[0],out.inputs[0])
 coord=new('ShaderNodeTexCoord');coord.location=(-1010,30)
 sep=new('ShaderNodeSeparateXYZ');sep.location=(-765,70);wire(coord.outputs['Normal'],sep.inputs[0])
 elev=new('ShaderNodeMath');elev.operation='MULTIPLY_ADD';elev.inputs[1].default_value=-1.1;elev.inputs[2].default_value=.3;elev.location=(-562,121)
 wire(sep.outputs['Z'],elev.inputs[0]);ramp=new('ShaderNodeValToRGB');ramp.location=(-305,117)
 wire(elev.outputs[0],ramp.inputs[0]);ramp.color_ramp.interpolation='EASE'
 for e in list(ramp.color_ramp.elements)[1:]:ramp.color_ramp.elements.remove(e)
 if mode=='eve':
  cols=[(0,(.27,.22,.22)),(.27,(1.66,.86,.52)),(.335,(2.4,1.32,.80)),(.52,(.73,.87,1.2)),(1,(.16,.34,.67))]
  az,el,amp,light,world=200,16,5.5,(1,.58,.32),.67
 elif mode=='morning':
  cols=[(0,(.25,.21,.18)),(.29,(2.1,1.55,1.18)),(.365,(1.57,1.47,1.4)),(.62,(.54,.88,1.22)),(1,(.19,.39,.81))]
  az,el,amp,light,world=-40,27,5.6,(1,.78,.54),.76
 else:
  cols=[(0,(.22,.24,.22)),(.26,(1.37,1.4,1.45)),(.34,(1.5,1.56,1.69)),(.62,(.53,.91,1.4)),(1,(.22,.59,1.06))]
  az,el,amp,light,world=-128,39,5.0,(1,.86,.692),.85
 for i,(x,c) in enumerate(cols):
  elmt=ramp.color_ramp.elements.new(x) if i else ramp.color_ramp.elements[0]
  elmt.position=x;elmt.color=(*c,1)
 if mode=='gallery':az,el,amp,light,world=-158,21.8,7.191,(1.,.864,.673),.762
 if mode=='galleryB':az,el,amp,light,world=-172,18.91,8.921,(1.,.892,.735),.773
 if mode=='atrium':az,el,amp,light,world=-108,48.5,5.571,(1,.913,.82),.851
 if mode=='oculus':
  az,el,amp,light,world=-116,39.82,8.278,(1,.908,.77),.711
  for elmt,v in zip(ramp.color_ramp.elements,[(.24,.25,.28),(1.57,1.61,1.78),(1.74,1.82,2.01),(.413,.783,1.39),(.119,.327,.911)]):elmt.color=(*v,1)
 col.inputs[1].default_value=world
 wire(ramp.outputs[0],col.inputs['Color'])
 ob=bpy.data.objects.get('秋日 · 主日光')
 if not ob:
  lamp=bpy.data.lights.new('日照 | Sun',type='SUN');ob=bpy.data.objects.new('秋日 · 主日光',lamp)
  coll=bpy.data.collections.get('00 · 摄影与日光') or s.collection;coll.objects.link(ob)
 lamp=ob.data;lamp.energy=amp;lamp.color=light;lamp.angle=radians(.535 if mode in ('atrium','oculus','gallery','galleryB') else 2.8 if mode=='day' else 3.5)
 lamp.use_shadow=True;lamp.shadow_filter_radius=1.35;lamp.use_shadow_jitter=True
 lamp.shadow_maximum_resolution=.16
 v=Vector((cos(radians(az))*cos(radians(el)),sin(radians(az))*cos(radians(el)),sin(radians(el))))
 ob.location=v*900;ob.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.2 if mode=='day' else .33
 s.view_settings.gamma=1.
def engine(s,eng='CYCLES',samples=16):
 s.render.engine=eng
 if eng=='CYCLES':
  p=bpy.context.preferences.addons['cycles'].preferences
  try:
   if os.getenv('CPU_ONLY'):
    s.render.threads_mode='FIXED';s.render.threads=int(os.getenv('CPU_ONLY','3'));s.cycles.denoising_use_gpu=False
    raise ValueError('Use CPU for a small image proof')
   p.compute_device_type='METAL';p.refresh_devices()
   for d in p.devices:d.use=d.type=='METAL'
   s.cycles.device='GPU'
  except:s.cycles.device='CPU'
  s.cycles.samples=samples;s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2
  s.cycles.use_denoising=True;s.cycles.denoising_use_gpu=not bool(os.getenv('CPU_ONLY'));s.cycles.denoising_quality='BALANCED'
  s.cycles.denoising_prefilter='FAST';s.cycles.sample_clamp_indirect=3;s.cycles.use_adaptive_sampling=True
  s.cycles.adaptive_threshold=.055
  s.cycles.use_animated_seed=False;s.cycles.blur_glossy=.65
  # Opt out of retaining Cycles data between frames on memory-constrained runs.
  cache=os.getenv('DUT_PERSISTENT_DATA','1').strip().lower()
  if cache not in ('1','true','yes','on','0','false','no','off'):
   raise ValueError('DUT_PERSISTENT_DATA must be 0 or 1')
  s.render.use_persistent_data=cache in ('1','true','yes','on')
 else:
  ee=s.eevee;ee.taa_render_samples=samples;ee.use_fast_gi=True;ee.fast_gi_method='AMBIENT_OCCLUSION_ONLY'
  ee.fast_gi_distance=5.9;ee.fast_gi_resolution='2';ee.fast_gi_quality=.66;ee.fast_gi_ray_count=4;ee.fast_gi_step_count=12
  ee.shadow_pool_size='1024';ee.shadow_resolution_scale=1;ee.shadow_ray_count=2;ee.shadow_step_count=6;ee.use_raytracing=False
def pos(cam,loc,target,lens=48,clip=.8):
 cam.location=loc;cam.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
 cam.data.lens=lens;cam.data.clip_start=clip;cam.data.clip_end=9930
def setup(s,w=1600,h=900):
 s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100
 s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=97
