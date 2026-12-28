"""Proof in the actual unmodified file. Changes sample count, resolution and path only."""
from pathlib import Path
import sys,os,bpy,time,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from render_threads import render_threads
s=bpy.context.scene
assert not bpy.utils.blend_paths(absolute=False,packed=False)
assert s.cycles.device=='CPU' and s.render.engine=='CYCLES'
assert s.view_layers[0].use and sum(layer.use for layer in s.view_layers)==1
assert s.render.resolution_x==1920 and s.render.resolution_y==1080 and s.render.use_motion_blur
s.render.resolution_percentage=int(os.getenv('SIZE','33'));s.cycles.samples=int(os.getenv('PP','8'))
s.render.threads_mode='FIXED';s.render.threads=render_threads()
out=Path('preview/fullscene')/os.getenv('RUN','check')
out.mkdir(exist_ok=True,parents=True)
for f in map(int,sys.argv[sys.argv.index('--')+1:]):
 s.frame_set(f)
 s.render.filepath=str((out/f'{f:04}.png').resolve())
 t=time.time();camera=s.camera.name
 print('INTACT SCENE',len(s.objects),camera,f,'CPU',s.cycles.samples,'spp',flush=True)
 assert s.frame_current==f
 status=bpy.ops.render.render(write_still=True)
 assert status=={'FINISHED'} and s.camera.name==camera
 print('INTACT PROOF',camera,f,round(time.time()-t,3),Path(s.render.filepath).stat().st_size,flush=True)

