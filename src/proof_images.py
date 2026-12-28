"""Render checks on a newly opened release, scoped to each shot. No save operations."""
import sys,os,time,collections,math,json
from pathlib import Path
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
sys.path.insert(0,str(Path.cwd()/'src'))
from render_threads import render_threads
from production_rig import *
from stillpoints import STILLS,point,old
from navlayers import GATES
def go():
 s=bpy.context.scene
 assert len(s.timeline_markers)==35 and len(s.view_layers)==3
 assert s.view_layers[0].use and not any(v.use for v in list(s.view_layers)[1:])
 # A uniform crop and settings limited to this verification process.
 folder=Path('preview')/os.getenv('PROOF','reentry')
 folder.mkdir(exist_ok=True,parents=True)
 s.render.resolution_percentage=100
 s.render.resolution_x=int(os.getenv('PX','512'))
 s.render.resolution_y=int(os.getenv('PY',round(s.render.resolution_x*9/16)))
 s.cycles.samples=int(os.getenv('PP','6'))
 s.cycles.adaptive_min_samples=min(6,s.cycles.samples)
 s.cycles.max_bounces=int(os.getenv('BOUNCES','3'))
 s.render.image_settings.file_format='PNG'
 s.render.image_settings.color_depth='8';s.render.image_settings.color_mode='RGB'
 s.render.threads_mode='FIXED';s.render.threads=render_threads()
 s.render.use_persistent_data=bool(os.getenv('PERSIST'))
 s.render.use_motion_blur=bool(os.getenv('MB'))
 if os.getenv('WATERKEY'):
  # Graphic emphasis for the bound overview map, not a change to any water body.
  guide=bpy.data.materials.new('制图 · 水系');guide.use_nodes=True
  shader=guide.node_tree.nodes.get('Principled BSDF')
  shader.inputs['Base Color'].default_value=(.027,.297,.342,1.)
  shader.inputs['Roughness'].default_value=.53
  for wn in ['凌水河 · 水面','凌水湖 · 水面','荷花池与莲花池 · 水面']:
   mesh=s.objects[wn].data
   for j in range(len(mesh.materials)):mesh.materials[j]=guide
 if os.getenv('GPU'):
  pref=bpy.context.preferences.addons['cycles'].preferences
  pref.compute_device_type='METAL';pref.get_devices()
  for dev in pref.devices:dev.use=(dev.type=='METAL')
  gpu=[d.name for d in pref.devices if d.use]
  assert gpu
  print('PROOF GPU',gpu,flush=True)
  s.cycles.device='GPU'
 else:s.cycles.device='CPU'
 # Set/verify the main view layer. Only hide out-of-shot objects in memory.
 base={o.name:o.hide_render for o in s.objects}
 say('MAIN VIEW',s.view_layers[0].name,bpy.context.view_layer.name)
 assert s.view_layers[0]==bpy.context.view_layer
 start=time.time();data=[]
 args=sys.argv[sys.argv.index('--')+1:]if '--'in sys.argv else ['court','class','basin','ivory']
 static=all(k[0]in ('A','B') for k in args)
 import northproof
 context=northproof.extend(s,args) if os.getenv('CONTEXT') else set()
 if static:
  for m in list(s.timeline_markers):s.timeline_markers.remove(m)
 # During proof crops, mute only the keyed per-object visibility. Apply shot
 # season manually below, without the dependency graph adding cropped objects again.
 for a in D.actions:
  for fc in a.fcurves:
   if fc.data_path=='hide_render':fc.mute=True
 for key in args:
  t=time.time()
  if key[0] in ("A","B"):
   assert static
   idx=int(key[1:])if key[0]=='A'else (1 if 6<=int(key[1:])<=9 else 3)
   frame=int(os.getenv('SUNFRAME','1'))
   season=next(t.season for i,l,j,f,n,t in CUTS if f<=frame<f+n)
   s.frame_set(frame)
   s.camera=next(o for o in D.collections['取景参考'].objects if o.name.startswith(('A%02d'%idx)+' '))
   northproof.view(key,s)
   if os.getenv('CLEARSKY'):s.render.use_compositing=False
   if os.getenv('ORTHO') and key=='A12':
    s.camera.location=(0.,108.,1840.)
    s.camera.rotation_euler=(0.,0.,0.)
    s.camera.data.type='ORTHO';s.camera.data.ortho_scale=float(os.getenv('ORTHO'))
    s.camera.data.sensor_fit='HORIZONTAL'
   if idx in (1,2,3,4,10):
    selected={o.name for o in s.view_layers[GATES].objects}
    if idx in (1,2,3):
     for n in ('台下座席','开架区','08 · 阶梯教室','12 · 门前花园','双色绿篱'):
      l=D.collections.get(n)
      if l:selected.difference_update(o.name for o in l.all_objects)
   elif idx in (5,6,7,8,9):
    focus={5:['主楼 · 1963','两翼街园'],6:['伯川图书馆 · 1999','主楼 · 1963'],7:['令希图书馆 · 2010','西部教学区'],8:['令希图书馆 · 2010'],9:['03 · 凌水湖与河谷','北部教学区','10 · 北部教学区']}[idx]
    selected=set()
    for col in focus+['01 · 山海与场地','02 · 街道与广场','00 · 摄影与日光']:
     group=D.collections.get(col)
     if group:selected.update(o.name for o in group.all_objects)
    assert selected
   elif idx in (11,12)and os.getenv('SITE'):
    from navlayers import SIMPLE
    selected={o.name for o in s.view_layers[SIMPLE].objects}
   else:raise RuntimeError(key)
   s.render.use_motion_blur=False
   selected.update(context)
  else:
   assert not static
   lookup,remainder=key.split('@')if '@'in key else (key,None)
   number,k,desc,f,n,track=next(x for x in CUTS if x[1]==lookup)
   offset=int(remainder)if remainder else n//2
   frame=f+offset
   season=track.season
   s.frame_set(frame)
   assert s.camera.name.startswith(f'{number:02d} ')
   groups=track.keep
   if not groups:
    mapping={
     'stonegate':['南门 · 校名石','南门 · 科技园大厦'],
     'axes':['主楼 · 1963','两翼街园','第一教学馆 · 1952','第二教学馆 · 1952'],
     'bochuan':['伯川图书馆 · 1999','主楼 · 1963','音乐喷泉与草坪'],
     'april':['第二教学馆 · 1952','第一教学馆 · 1952'],
     'hcarch':['海川楼','新北门与红凌路'],
     'rotunda':['海涵楼'],
     'openbook':['修齐路 · 玉兰与书韵','修齐路 · 东岸楼群','海涵楼'],
     'redbridge':['03 · 凌水湖与河谷','湖岸与坡地','西山 · 生活区','西山 · 第五食堂','海涵楼','海川楼'],
     'walk':['西山 · 七舍与银杏路','西山 · 生活区'],
     'track':['04 · 运动场馆','伯川图书馆 · 1999','南门 · 科技园大厦'],
     'library':['令希图书馆 · 2010','图书馆东侧两翼','令希馆周边','令希广场地下车库 · 局部','西部教学区','西部田径场'],
     'arts':['学生文化中心','海山楼 · 创新园大厦'],
     'daybreak':['主楼 · 1963'],
     'closing':['主楼 · 1963']}
    alias={'mirror':'bochuan','wings':'april','naval':'openbook','fan':'walk','pedals':'walk'}
    if lookup in ['flock','cygnus','lakesign','steps','lakewide']:alias[lookup]='redbridge'
    groups=mapping[alias.get(lookup,lookup)]+['01 · 山海与场地','02 · 街道与广场']
   assert groups
   selected=set()
   selected.update(context)
   for c in groups:
    if c.startswith('='):selected.add(c[1:])
    else:selected.update(o.name for o in D.collections[c].all_objects)
  selected.add('主日光 · 天气随镜头切换')
  # Avoid frame_set() undoing a seasonal mute when entering the render depsgraph.
  for o in s.objects:
   if o.type=='CAMERA':continue
   tag=o.get('季相')
   skip=o.name not in selected or ((not allowed(tag,season)) if tag else base.get(o.name,False))
   if skip!=o.hide_render:o.hide_render=skip
  bpy.context.view_layer.update()
  field=s.camera
  inp=folder/(key+'.png')
  s.render.filepath=str(inp.resolve())
  say('PROOF BEGIN',key,field.name,len(selected),s.frame_current,s.view_settings.exposure)
  result=bpy.ops.render.render(write_still=True,scene=s.name)
  assert 'FINISHED'in result and inp.exists() and inp.stat().st_size>2000,(key,inp)
  assert field==s.camera
  proof=dict(key=key,frame=frame,camera=field.name,exposure=s.view_settings.exposure,objects=len(selected),bytes=inp.stat().st_size,seconds=round(time.time()-t,3))
  if static:
   proof['project']={}
   for label,pt in [('new',point(0,0,4.)),('north',old(0,0,2.66)),('west',point(-10,0,7)),('east',point(10,0,7))]:
    v=world_to_camera_view(s,field,Vector(pt))
    proof['project'][label]=tuple(v)
  data.append(proof)
  say('PROOF FINISHED',proof)
  (folder/'examples.json').write_text(json.dumps(data,ensure_ascii=False,indent=1))
 print('VERIFIED IMAGE SET',len(data),round(time.time()-start,2),flush=True)
if __name__=='__main__':go()

