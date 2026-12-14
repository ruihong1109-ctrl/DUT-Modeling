"""Finish the fully populated Blender scene. No external scripts required on reopening."""
from pathlib import Path
import sys,os,bpy,time,math,collections
from mathutils import Vector
sys.path.insert(0,str(Path.cwd()/'src'))
from production_rig import *
from stillpoints import STILLS
import readcampus,navlayers,plant_fit,final_north,guides_scene,herbarium,build_trace,stillscene
s=bpy.context.scene
t0=time.time()
def stamp(k):say('PHASE',k,round(time.time()-t0,2))
def bookmarks(s):
 parent=D.collections.get('00 · 摄影与日光')
 c=D.collections.new('取景参考');parent.children.link(c)
 for j,(nm,p,q,l)in enumerate(STILLS,1):
  key='A%02d · %s'%(j,nm)
  o=D.objects.new(key,D.cameras.new(key));c.objects.link(o)
  light.pos(o,p,q,l,.073 if j==8 else .35 if j<10 else 1.8)
  o.data.display_size=.35 if j<11 else 5.
  o.data.passepartout_alpha=1.
  o['用途']='取景参考，相机独立于影片时间标记。'
  if j==12:
   o.rotation_euler=(0.,0.,0.)
   o.data.type='ORTHO';o.data.sensor_fit='HORIZONTAL'
   o.data.ortho_scale=2140.
   o['俯视说明']='上北下南。选择“总图 · 正北俯视”场景，直接渲染覆盖 2140 m × 2140 m 的校园总图。'
  if j in (1,2,3):
   o['视角参考']='2021 年与 2023 年公开实景，后续局部可能不同。'if j<3 else '2025 年北门路域整治后的实景。'
 if len(c.objects)!=12:raise ValueError('Bookmark count')
def native(s):
 s.name='凌水 · 大连理工大学'
 s.frame_start=1;s.frame_end=5400;s.frame_step=1;s.use_preview_range=False
 s.render.fps=30;s.render.fps_base=1.
 s.sync_mode='FRAME_DROP'
 s.unit_settings.system='METRIC';s.unit_settings.scale_length=1.
 s.unit_settings.length_unit='METERS'
 s.render.engine='CYCLES'
 s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
 s.render.pixel_aspect_x=1;s.render.pixel_aspect_y=1
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
 s.render.image_settings.color_depth='8';s.render.image_settings.compression=18
 s.render.use_motion_blur=True;s.render.motion_blur_position='CENTER';s.render.motion_blur_shutter=.415
 s.render.use_file_extension=True;s.render.use_overwrite=False;s.render.use_placeholder=False
 s.render.filepath='//凌水渲染/镜头_'
 s.render.use_persistent_data=False
 s.cycles.samples=48;s.cycles.preview_samples=12;s.cycles.max_bounces=4
 s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2
 s.cycles.transparent_max_bounces=8;s.cycles.use_light_tree=True
 s.cycles.use_denoising=True;s.cycles.denoising_quality='HIGH'
 s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_min_samples=6
 s.cycles.sample_clamp_indirect=3;s.cycles.adaptive_threshold=.034
 s.cycles.filter_width=1.55;s.cycles.pixel_filter_type='BLACKMAN_HARRIS'
 s.cycles.blur_glossy=.65;s.cycles.use_animated_seed=False
 # CPU is portable. The owner can choose Metal or CUDA in their own preferences.
 s.cycles.device='CPU';s.render.threads_mode='AUTO'
 s.display.render_aa='8'
 s.view_layers[0].name='凌水 · 校园'
def display(s):
 bpy.context.view_layer.objects.active=None
 for ob in list(bpy.context.selected_objects):ob.select_set(False)
 loc=Vector((431.,-1214.,841.));at=Vector((68.,44.,17.79))
 orientation=(at-loc).to_track_quat('-Z','Y')
 s.cursor.location=(0,0,0)
 for screen in bpy.data.screens:
  for a in screen.areas:
   if a.type=='VIEW_3D':
    sp=a.spaces.active
    sp.clip_start=.121;sp.clip_end=17000.;sp.lens=41.
    sp.overlay.show_overlays=False;sp.show_gizmo=True
    # Preserve factory panel visibility. Toggling hidden region state in
    # background mode allocates unowned handlers for the inactive workspaces.
    sp.shading.type='SOLID';sp.shading.color_type='MATERIAL';sp.shading.light='STUDIO'
    sp.shading.show_shadows=False;sp.shading.show_cavity=True
    sp.shading.cavity_type='WORLD';sp.shading.cavity_ridge_factor=.291;sp.shading.cavity_valley_factor=.817
    sp.shading.show_object_outline=False
    sp.shading.background_type='WORLD'
    sp.camera=s.camera;sp.lock_camera=False
    rv=sp.region_3d
    rv.view_distance=(loc-at).length;rv.view_rotation=orientation;rv.view_location=at
    rv.view_perspective='PERSP'
    if screen.name=='Layout':
     rv.view_camera_offset=(0.,0.);rv.view_camera_zoom=24.;rv.view_perspective='CAMERA'
   if a.type=='DOPESHEET_EDITOR' and a.spaces.active.mode=='TIMELINE':
    a.spaces.active.show_markers=True
   if a.type=='OUTLINER':
    v=a.spaces.active;v.show_restrict_column_render=True;v.show_restrict_column_viewport=True
 for i,c in enumerate(sorted(s.collection.children,key=lambda c:c.name)):c.color_tag='COLOR_%02d'%([5,3,2,5,4,1,1,6,2,7,5,4,8,3][i%14])
def packed(s):
 for i in D.images:
  if i.source=='FILE' and i.users and i.type=='IMAGE':
   if not i.packed_file:i.pack()
   if not i.packed_file:raise RuntimeError(i.name)
   guides_scene.relocate(i)
 for f in D.fonts:
  if f.filepath and f.filepath!='<builtin>' and f.users and not f.packed_file:f.pack()
 assert not len(D.libraries)
 say('RESOURCES',[(i.name,bool(i.packed_file))for i in D.images if i.source=='FILE'])
def assemble():
 bpy.context.preferences.filepaths.save_version=0
 assert len(s.objects)>19500 and len(D.meshes)>1000 and len(s.timeline_markers)<2
 native(s);stamp('SETUP')
 plant_fit.patch(s);plant_fit.notes(s);stamp('PLACEMENTS')
 final_north.add(s);stamp('FINISHES')
 scene_retime(s);stamp('RETIME')
 season_keys(s);stamp('PHENOLOGY')
 cams=camera_rig(s);bookmarks(s);stamp('CAMERAS')
 light_ev=sky_design(s);stamp('ILLUMINATION')
 vesper(s);stamp('GLASS')
 navlayers.index(s);navlayers.sets(s);stamp('NAVIGATION')
 readcampus.install(s);herbarium.catalog(s);build_trace.add(s);guides_scene.load_guides(s);stamp('HANDBOOK')
 s.frame_set(1)
 packed(s);display(s);stamp('PACK')
 assert s.camera==cams[0]
 assert len(s.timeline_markers)==35
 for i in (25,35,4,2,1):
  cut=CUTS[i-1]
  fr=cut[3];s.frame_set(fr)
  cam=cams[i-1]
  say('ANCHOR',i,fr,s.camera.name,round(s.view_settings.exposure,4),round(D.objects['主日光 · 天气随镜头切换'].data.energy,3),math.dist(cam.location,cut[5].here(0)[0]))
  assert math.dist(cam.location,cut[5].here(0)[0])<.001
  assert s.camera==cam,(s.camera.name,cam.name)
  if s.view_settings.bl_rna.properties['exposure'].is_animatable:assert abs(s.view_settings.exposure-light_ev[i-1])<.001
 s.frame_set(1)
 stillscene.add(s);stamp('STILLS')
 path=Path.cwd()/'build'/(os.getenv('OUTPUT_MODEL','release1')+'.blend')
 stamp('KEYFRAME TESTS')
 # File paths for the image sequence and all optional packed textures stay relative.
 result=bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,check_existing=False,relative_remap=False)
 assert 'FINISHED' in result and path.stat().st_size>100000000
 stamp('SAVED')
 say('PACKAGED',path.name,path.stat().st_size,len(s.objects),len(D.collections),len(s.timeline_markers),len(D.cameras),len(D.actions))
if __name__=='__main__':assemble()
