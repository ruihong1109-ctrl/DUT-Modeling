"""Offline frame renderer. Each frame is saved atomically and can be resumed."""
import bpy,sys,os,time,json,hashlib,math
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
from render_threads import render_threads
from light import *
from filmplan import *
from rig import poses,studio_rate
from season import allowed
def focus(cam,t,i):
 p,q,f,d=t.here(i)
 pos(cam,p,q,f,t.clip)
 dp=cam.data.dof;dp.use_dof=bool(t.stop)
 if t.stop:
  dp.focus_object=None;dp.aperture_fstop=t.stop;dp.focus_distance=d;dp.aperture_blades=9
 return p,q,f,d
def hide(s,t,defaults):
 keep=t.keep
 activate=set()
 for name in keep:
  if name.startswith('='):activate.add(bpy.data.objects[name[1:]].name)
  else:activate.update(ob.name for ob in bpy.data.collections[name].all_objects)
 for ob in s.objects:
  if ob.type=='CAMERA' or ob.name=='秋日 · 主日光':continue
  tag=ob.get('季相')
  skip=(ob.name not in activate if keep else defaults.get(ob.name,False)and not tag)
  if not skip and t.drop and any(ob.name.startswith(v) for v in t.drop):skip=True
  if not skip and tag:skip=not allowed(tag,t.season)
  if ob.hide_render!=bool(skip):ob.hide_render=bool(skip)
def targets(t):
 if os.getenv('TP'):
  for v in os.getenv('TP').split():yield max(0,min(t.count-1,round(float(v)*(t.count-1))))
 elif os.getenv('INDEX'):
  yield from list(map(int,os.getenv('INDEX').split()))
 else:
  yield from range(int(os.getenv('BEGIN','0')),min(int(os.getenv('END',t.count)),t.count),int(os.getenv('SKIP','1')))
def render(s,folder,keys):
 final=folder.startswith('reel/')
 ext='png' if final else 'jpg'
 w=int(os.getenv('SIZE','1920'if final else '1024'));h=round(w*9/16)
 design(s)
 cam=s.camera
 t0=time.perf_counter()
 setup(s,w,h)
 if final:
  s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='8'
  s.render.image_settings.compression=13;s.render.image_settings.color_mode='RGB'
 else:s.render.image_settings.quality=99
 studio_rate(s)
 defaults={ob.name:ob.hide_render for ob in s.objects}
 s.render.use_file_extension=True
 s.render.use_persistent_data=True
 s.render.threads_mode='FIXED';s.render.threads=render_threads()
 eng=os.getenv('ENGINE','CYCLES')
 engine(s,eng,16)
 marks=[]
 if os.getenv('WINDOWS'):
  import afterlight
  afterlight.install(s)
 def mark(*p):print(*p,flush=True)
 for key in keys:
  t=registry[key]
  arrive=time.perf_counter()
  started=0
  d=Path(folder)/(key if final else '')
  d.mkdir(exist_ok=True,parents=True)
  ss=int(os.getenv('SS',t.samples))
  if eng=='CYCLES':
   s.cycles.samples=ss;s.cycles.max_bounces=int(os.getenv('BNC','4'))
   s.cycles.denoising_quality=os.getenv('Q','BALANCED')
   s.cycles.denoising_prefilter=os.getenv('DF','FAST')
   s.cycles.adaptive_threshold=float(os.getenv('THRESHOLD','.046'))
   s.cycles.adaptive_min_samples=max(3,min(8,ss//3))
   s.cycles.use_adaptive_sampling=True
   s.cycles.use_animated_seed=False
   s.cycles.pixel_filter_type='BLACKMAN_HARRIS'
   s.cycles.filter_width=1.55
   s.cycles.use_light_tree=True
   s.cycles.transparent_max_bounces=8
  elif eng=='BLENDER_EEVEE_NEXT':s.eevee.taa_render_samples=ss
  shutter=float(os.getenv('SHUTTER','.409' if final else '0'))
  s.render.use_motion_blur=bool(shutter)
  if shutter:
   s.render.motion_blur_shutter=shutter
   s.render.motion_blur_position='CENTER'
   poses(cam,t,t.timeline(0) or 1)
  hide(s,t,defaults)
  if os.getenv('WINDOWS'):afterlight.apply(t.look)
  design(s,t.look)
  if t.dome:
   import atmosphere
   atmosphere.horizon(s,t.look)
   atmosphere.mist(s,t.look,t.mist)
  elif s.use_nodes:
   import atmosphere
   atmosphere.mist(s)
  s.view_settings.exposure+=t.gain
  mark('CAMERA',key,w,h,eng,t.look,ss,round(s.view_settings.exposure,3),s.cycles.device)
  for i in targets(t):
   file=d/(f'{i:04}.{ext}' if final else f'{key}_{i:04}.{ext}')
   if final and file.exists()and file.stat().st_size>12000 and not os.getenv('FORCE'):continue
   moment=t.timeline(i)
   if shutter:
    if moment is None:s.frame_set(i+1)
    else:s.frame_set(int(moment),subframe=moment%1)
    p,q,f,dist=t.here(i)
    assert math.dist(cam.location,p)<.0011,(cam.location,p)
   else:
    if moment is not None:s.frame_set(int(moment),subframe=moment%1)
    p,q,f,dist=focus(cam,t,i)
   r=time.perf_counter()
   tmp=file.with_name('_'+file.name)
   s.render.filepath=str(tmp.resolve())
   bpy.ops.render.render(write_still=True)
   assert tmp.exists()and tmp.stat().st_size>2400,tmp
   tmp.replace(file);started+=1
   delta=time.perf_counter()-r
   mark('FRAME',key,i,'TIME',round(delta,3),'AVG',round((time.perf_counter()-arrive)/started,3),'WALL',round(time.perf_counter()-t0,3))
   marks.append(delta)
   if final:
    with (d/'render.jsonl').open('a')as fp:
     fp.write(json.dumps(dict(take=t.name,frame=i,datetime=time.time(),seconds=round(delta,5),size=[w,h],ss=ss,camera=[p,q,f,dist],bytes=file.stat().st_size))+'\n')
  mark('DONE',key,started,round(time.perf_counter()-arrive,2))
 mark('FINISH',len(marks),round(sum(marks),2))
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 if os.getenv('TEST_TRACKS'):
  for anchor0 in json.loads(os.getenv('TEST_COORDS','[]')):anchor(*anchor0)
  for key,entry in json.loads(os.getenv('TEST_TRACKS')).items():
   p,target,lens=entry[:3]
   kw=entry[3] if len(entry)>3 else {}
   shot(key,1,key,p,target,lens,p,target,**kw)
 render(bpy.context.scene,args[0],args[1:])

