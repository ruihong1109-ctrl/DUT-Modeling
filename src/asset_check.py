"""Verify that the 48 current-file assets append as independent reusable objects."""
from pathlib import Path
import bpy,math,sys
sys.path.insert(0,str(Path.cwd()/'src'))
import herbarium as h
bpy.ops.wm.read_factory_settings(use_empty=True)
file=Path(sys.argv[-1]).resolve()
D=bpy.data;s=bpy.context.scene
wanted={a['name']:a for a in h.checked()}
with D.libraries.load(str(file),link=False,assets_only=True)as (ref,assets):
 assert set(ref.objects)==set(wanted),(len(ref.objects),len(wanted),set(wanted)-set(ref.objects))
 assets.objects=list(wanted.keys())
assert len(assets.objects)==48
for j,ob in enumerate(assets.objects):
 assert not ob.library and ob.asset_data and ob.preview.is_image_custom and len(ob.data.polygons)==wanted[ob.name]['faces']
 s.collection.objects.link(ob)
 ob.location=((j%8)*14.,(j//8)*18.,0.)
bpy.context.view_layer.update()
for ob in s.objects:
 target=wanted[ob.name]
 assert not ob.hide_render and not ob.hide_viewport and ob.visible_get() and not ob.animation_data
 assert abs(max(v[2]for v in ob.bound_box)-target['height'])<.001
 assert min(v[2]for v in ob.bound_box)<0.
 assert all(a.material for a in ob.material_slots)
print('APPEND USERS',len(s.objects),[(p.name,p.users)for p in D.libraries],flush=True)
print('INDIRECT',[(p.name_full,p.library.name)for kind in (D.meshes,D.materials,D.images,D.node_groups,D.objects)for p in kind if p.library][:10],flush=True)
assert len(s.objects)==48
assert not any(p.library for kind in (D.meshes,D.materials,D.images,D.node_groups,D.objects)for p in kind)
# Reload the new local file as an additional test of standalone appends.
tmp=Path('build/plant_browse_test.blend').resolve()
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(tmp),compress=True,relative_remap=False)
bpy.ops.wm.open_mainfile(filepath=str(tmp))
s=bpy.context.scene
print('APPEND NEW FILE',len(s.objects),[(p.name,p.users)for p in D.libraries],flush=True)
assert len(s.objects)==48 and not D.libraries
print('APPENDED & PLACED',len(s.objects),'MESHES',len(D.meshes),'MATERIALS',len(D.materials),'MISSING IMAGE PATHS',[i.filepath for i in D.images if i.source=='FILE'and not i.packed_file],flush=True)

