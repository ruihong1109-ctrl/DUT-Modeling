"""Isolate the last small allocation reported by the Blender process, without saving."""
import sys,os,time,bpy
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
import release as entry
from production_rig import *
mode=os.getenv("PHASE","camera")
s=bpy.context.scene
if mode=='camera':
 existing=s.camera
 c=D.collections.new('00 · 摄影与日光');s.collection.children.link(c)
 entry.native(s)
 camera_rig(s)
elif mode=='sky':
 scene=s;sun=D.objects.get("Light")
 D.objects.remove(sun,do_unlink=True)
 entry.native(s)
 sky_design(s)
elif mode in ('raw','parts','motion','all'):
 assert len(s.objects)>1000
 entry.native(s)
 if mode not in ('raw','parts'):
  scene_retime(s)
  if mode=='all':
   season_keys(s);camera_rig(s);entry.bookmarks(s)
   sky_design(s)
   vesper(s)
   entry.navlayers.index(s);entry.navlayers.sets(s)
   entry.packed(s);entry.display(s)
 if mode=='parts':
  season_keys(s);camera_rig(s);entry.bookmarks(s)
  sky_design(s)
 elif mode=='raw':
  vesper(s)
 s.frame_set(1)
print('TESTED',mode,len(D.actions),len([j for a in D.actions for j in a.fcurves]),flush=True)
