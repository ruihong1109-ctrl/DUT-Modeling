"""Offline quality control. Arguments after -- select camera, resolution, samples and engine."""
import bpy,sys,os,time,json,math
from pathlib import Path
sys.path.insert(0,os.path.abspath('src'))
from light import *
s=bpy.context.scene
args=sys.argv[sys.argv.index('--')+1:]if '--' in sys.argv else []
fname=args[0] if len(args) else 'spots'
o=Path('preview')/fname;o.mkdir(exist_ok=True)
c=json.loads(Path('src/cameras.json').read_text())
w=int(os.getenv('SIZE',1280))
samples=int(os.getenv('SS',10))
e=os.getenv('ENGINE','CYCLES')
mode=os.getenv('MODE','day')
if e!='BLENDER_WORKBENCH':
 design(s,mode);engine(s,e,samples)
setup(s,w,round(w*9/16))
if os.getenv('ISOLATE'):
 targets=os.getenv('ISOLATE').split('|')
 for ob in s.objects:
  if ob.type=='MESH':ob.hide_render=not any(t in ob.name for t in targets)
for key in args[1:] or list(c):
 row=c[key];loc,target,lens=row[:3]
 s.frame_set(int(row[4])if len(row)>4 else int(os.getenv("FRAME","1")))
 if len(row)>3 and e!='BLENDER_WORKBENCH':design(s,row[3])
 pos(s.camera,loc,target,lens,clip=max(.12,math.dist(loc,target)*.008 if e=='CYCLES' else math.dist(loc,target)*.08))
 s.render.filepath=str((o/(key+'.jpg')).absolute())
 t=time.time();bpy.ops.render.render(write_still=True)
 print('PERF',key,e,w,samples,round(time.time()-t,2),flush=True)

