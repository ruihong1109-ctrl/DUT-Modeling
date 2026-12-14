import bpy,os,time
s=bpy.context.scene
s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='METAL';p.refresh_devices()
for d in p.devices: d.use=d.type=='METAL'
s.cycles.device='GPU'
s.cycles.samples=12
s.cycles.use_denoising=True
s.cycles.max_bounces=4
s.eevee.taa_render_samples=12
s.display.render_aa='FXAA'
for eng in ['BLENDER_WORKBENCH','CYCLES','BLENDER_EEVEE_NEXT']:
 s.render.engine=eng
 for i in range(3):
  s.camera.location.z+=.05
  s.render.filepath=os.path.abspath('preview/test_'+eng+'.png')
  t=time.time(); bpy.ops.render.render(write_still=True)
  print('PERF',eng,i,time.time()-t,flush=True)
