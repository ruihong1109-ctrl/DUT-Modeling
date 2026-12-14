"""Build/record the whole campus. The editable file is saved separately from
an optional aerial rendering cache. This file never overwrites a deliverable.
"""
import os,sys
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
from orchestra import *
def scene_save(name,compressed=True):
 s.camera=cam
 s.render.fps=30;s.render.fps_base=1.
 path=(Path.cwd()/'build'/(name+'.blend'))
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=compressed,check_existing=False)
 assert path.stat().st_size>40000000
 print('SCRATCH SAVE',name,path.stat().st_size,round(time.perf_counter()-start,2),flush=True)
def build():
 gather()
 left=marks()
 if left:raise RuntimeError('Unhandled geometry: '+repr(left))
 flush()
 fname=os.getenv('ALLCACHE')
 if fname:scene_save(fname,not os.getenv('RAWBLEND'))
 if os.getenv('AIRCACHE'):
  import flightcopy
  flightcopy.prepare(s,cam)
  scene_save(os.environ['AIRCACHE'])
if __name__=='__main__':build()

