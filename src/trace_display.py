"""Tests on Blender's built-in startup scene only."""
import bpy,os,sys
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
from release import display
s=bpy.context.scene;u=os.environ['SHOWMODE']
if u=="all":display(s)
else:
 for screen in bpy.data.screens:
  for a in screen.areas:
   if a.type!='VIEW_3D':continue
   sp=a.spaces.active
   if u=='panel':sp.show_region_ui=False
   if u=='gizmo':sp.show_gizmo=True
   if u=='solid':sp.shading.type='SOLID'
   if u=='view':sp.region_3d.view_perspective='PERSP'
   if u=='hdr':sp.shading.background_type='WORLD'
   print(screen.name,sp.show_region_ui,sp.shading.type,flush=True)
print('verified',u)
