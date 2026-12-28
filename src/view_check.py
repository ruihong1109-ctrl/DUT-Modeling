"""Read-only proof. Inspect all 12 extra viewpoints in the fully populated model."""
from pathlib import Path
import sys,bpy,os,time,math,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from render_threads import render_threads
s=bpy.context.scene;D=bpy.data
assert not bpy.utils.blend_paths(absolute=False,packed=False)
assert len(s.timeline_markers)==35 and len(D.collections['取景参考'].objects)==12
assert s.camera==next(m.camera for m in s.timeline_markers if m.frame==1)
master=s
assert s.frame_current==1 and s.name=='凌水 · 大连理工大学'
tt=s=D.scenes['取景 · 校园静帧']
bpy.context.window.scene=s
assert bpy.context.scene==s and s.frame_current==1 and len(s.timeline_markers)==0
assert s.camera.name.startswith('A01 · ') and s.camera!=master.camera
assert not s.render.use_motion_blur and not s.render.use_compositing
s.render.resolution_percentage=int(os.getenv('SIZE','45'))
s.render.threads_mode='FIXED';s.render.threads=render_threads()
s.cycles.samples=int(os.getenv('PP','12'))
assert s.cycles.device=='CPU' and not s.render.use_persistent_data
s.render.use_motion_blur=False
out=Path('preview/fullscene')/os.getenv('RUN','standpoints13')
out.mkdir(exist_ok=True,parents=True)
proof=[];args=sys.argv[sys.argv.index('--')+1:]if '--'in sys.argv else []
for cam in sorted(D.collections['取景参考'].objects,key=lambda o:(o.name[:3] not in ['A11','A12'],o.name)):
 name=cam.name[:3]
 if args and name not in args:continue
 frame=cam['建议光线帧']
 if name=='A12':
  s=D.scenes['总图 · 正北俯视']
  bpy.context.window.scene=s
  assert s.camera==cam and s.frame_current==frame
  assert s.render.resolution_x==s.render.resolution_y==3210
  s.render.resolution_percentage=int(os.getenv('MAPSIZE','31'))
  s.render.threads_mode='FIXED';s.render.threads=render_threads()
  s.cycles.samples=int(os.getenv('PP','12'))
 elif s!=tt:
  bpy.context.window.scene=tt
  s=tt
 assert s==bpy.context.scene
 # Simulate choosing a fixed camera and then selecting the season.
 s.camera=cam
 s.frame_set(frame)
 assert s.camera==cam
 s.render.filepath=str((out/f'{name}.png').resolve())
 since=time.time()
 print('STILL BEGIN',name,frame,len(s.objects),s.camera.name,flush=True)
 result=bpy.ops.render.render(write_still=True)
 assert result=={'FINISHED'} and Path(s.render.filepath).is_file()
 elected=s.camera.name==cam.name
 proof.append(dict(scene=s.name,key=name,name=cam.name,after=s.camera.name,seconds=round(time.time()-since,2),frame=frame,selected=elected))
 print('STILL PROOF',proof[-1],flush=True)
 (out/'proof.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2))
 assert elected
 assert len(master.timeline_markers)==35 and master.frame_current==1 and master.camera.name.startswith('01 · ')
bpy.context.window.scene=master
master.frame_set(1)
assert bpy.context.scene==master and master.camera.name.startswith('01 · ')
print('STILL FINISHED',len(proof),flush=True)
