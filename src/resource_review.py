"""Read-only estimate of uninstanced and unique meshes and viewport surface."""
import bpy,collections,math,json,time,os,sys
from pathlib import Path
D=bpy.data
s=bpy.context.scene
def out(*a):print(*a,flush=True)
out('SCENE',s.name,s.camera.name,s.frame_current)
for t in D.texts:
 out('TEXT',t.name,t.as_string()[:54].replace('\n','/'),'=>',t.as_string()[-42:].replace('\n','/'),len(t.lines),t.current_line_index)
out('FILE',list(dict.fromkeys(bpy.utils.blend_paths(absolute=False,packed=True)))[:19])
out('EXTERNAL',bpy.utils.blend_paths(absolute=False,packed=False))
out('ACTIVE',bpy.context.window.workspace.name,bpy.context.view_layer.name)
def count(me):
 return len(me.polygons),len(me.loops)-2*len(me.polygons)
out('MODIFIERS',collections.Counter(m.type for o in s.objects for m in o.modifiers))
out('DRIVERS',[(o.name,len(o.animation_data.drivers))for o in s.objects if o.animation_data and o.animation_data.drivers][:10])
for v in s.view_layers:
 objs=[o for o in v.objects if o.type=='MESH'and not o.hide_render]
 data=set(o.data for o in objs)
 data.update(x.data for o in objs if o.get('母库') for x in D.collections[o['母库']].objects)
 out('BASE',v.name,len(objs),'meshes',len(data),'triangles (unique, duplicates excl. nodes)',sum(count(m)[1]for m in data),sum(count(o.data)[1]for o in objs))
out('TESTED WINDOWS',[(w.name,w.object_mode)for w in D.workspaces if w.name in ('Layout','校园导览','Scripting')])
dg=bpy.context.evaluated_depsgraph_get()
tasks=collections.defaultdict(set)
for o in s.objects:
 if o.type!='MESH'or o.hide_render:continue
 if len(o.modifiers):
  ev=o.evaluated_get(dg)
  if not ev.data:continue
  tasks['geom' if o.get('母库')else 'other'].add(ev.data)
 else:tasks['no modifiers'].add(o.data)
for a,w in tasks.items():
 print('EVALUATED',a,len(w),sum(count(m)[1] for m in w),flush=True)
out('SCREEN',[(sc.name,a.type,a.spaces.active.region_3d.view_perspective if a.type=='VIEW_3D'else a.spaces.active.mode)for sc in D.screens if sc.name in ('校园导览','Layout')for a in sc.areas if a.type in ('VIEW_3D','IMAGE_EDITOR')])

