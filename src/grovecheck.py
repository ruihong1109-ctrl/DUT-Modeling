from pathlib import Path
import bpy,json,math,sys
s=bpy.context.scene
nm=Path(bpy.data.filepath).stem
data=json.loads(Path('capture/finalcheck',nm,'slope','pass.json').read_text())
for fr in [1,226,856]:
 s.frame_set(fr)
 diffs=[];active=0
 for e in data['objects']:
  ob=s.objects[e['name']];p=e['pos'];d=math.dist(ob.matrix_world.translation,p);b=math.dist(ob.matrix_basis.translation,p)
  delta=e['height']-ob.location.z
  if not ob.hide_viewport:active+=1
  if d>.0001 or b>.0001 or delta>=.14 or delta<=.0:diffs.append((ob.name,ob.hide_viewport,ob.hide_render,d,b,delta))
 print('PHASE',fr,'visible',active,'differences',len(diffs),diffs[:2],flush=True)
