"""Stand-alone aerial cache, disposable. Never applied to the editable release.
Carried forms share their trunks with the original plant library. Small
seating and hidden interior fit-out are removed at the shot's scale.
"""
import bpy,mathutils,numpy as np,os,sys,time,math
from pathlib import Path
from collections import Counter
def prepare(s,cam):
 levels={}
 for me in bpy.data.meshes:
  k=me.get('species')
  if not k or me.get('detail')!=0:continue
  spec=(k,int(me.get('variant',0)))
  if spec not in levels or len(me.polygons)<len(levels[spec].polygons):levels[spec]=me
 print('AIR STOCK',len(levels),flush=True)
 compact=[];tr=Counter();meshes=set()
 for ob in list(s.objects):
  if ob.type=='CAMERA':continue
  name=ob.name
  if ob.type=='LIGHT' and ob.data.type!='SUN' and not ob.data.get('暮色'):compact.append(ob);tr['local lights']+=1;continue
  if ob.type!='MESH':continue
  me=ob.data
  if ob.get('母库'):
   # Keep regional canopy, landscape plantings and flowers large enough
   # to transmit at the ground sample distance in the shot.
   if any(word in ob['母库'] for word in ['草穗','蒲公英','草芽','草丛','小草','草叶','近草']):compact.append(ob);tr['herb']+=1
   continue
  g=' '.join(c.name for c in ob.users_collection)
  if ob.get('季相') and ob.get('季相') in ('+autumn','+spring','-summer')or not ob.get('季相')and ob.hide_render:
   compact.append(ob);tr['season']+=1;continue
  if any(test in g for test in ('开架区','阅览室东侧','台下座席','观众席座椅','案例教室','乐器','音乐厅座椅','内景陈设','故事角','侧舞台','蒲公英与禾草','道牙细草','一串红','盆景','临水塘边草','近景植株','近景花芯','西山落叶','弧形花带')):
   compact.append(ob);tr['collection']+=1;continue
  if any(test in name for test in ['校名墙 · 南侧卵石','校名墙 · 北侧卵石','校名墙 · 西侧卵石','校名墙 · 东侧卵石','北门 · 步砖','书脊','蒲公英 ·','落叶 ·','花托','落叶动画','指示铭牌','海棠 · 重瓣盛花','银杏书韵 · 小叶朴','琴键','座椅 ·','坐席 ·','露珠','室内 ·','微距 ·','圆桌课','桌椅组合','排椅 ·','图书 ·','台面物件','黑天鹅 · 绒羽']):
   compact.append(ob);tr['micro']+=1;continue
  if me.get('species'):
   k=me['species']
   dest=levels.get((k,me.get('variant',0)%3),levels.get((k,0)))
   hero=(125.<ob.location.x<411. and -408.<ob.location.y<-153. and me.get('detail')==1 and k in ('pine','broad','plane','ginkgo','cedar','maple'))
   if not hero and dest and dest!=me and len(me.polygons)>len(dest.polygons):
    ob.data=dest;tr['lod']+=1;me=dest
  if name.startswith('修剪灌木') or '篱 · ' in name:
   if '近'in me.name:
    key=me.name.split('近')[0]+'中1'
    smaller=bpy.data.meshes.get(key)
    if smaller:ob.data=smaller;me=smaller;tr['hedge']+=1
  meshes.add(me)
  for mod in ob.modifiers:
   if mod.type in ('BEVEL','WEIGHTED_NORMAL')and getattr(mod,'width',.0)<.044:mod.show_render=False
 # Erase only inside the derived view. Apply batch operation after traversal.
 bpy.data.batch_remove(ids=compact)
 bpy.data.orphans_purge(do_recursive=True)
 print('AIR SCENE',dict(tr),len(s.objects),'UNIQUE',len(meshes),'faces',sum(len(m.polygons)for m in set(o.data for o in s.objects if o.type=='MESH')),flush=True)
 # Remove micro-bump on surfaces smaller than the projected pixel. Keep
 # ground, roofs, water, curtain glass, pool shaders and column materials.
 for mat in bpy.data.materials:
  if not mat.use_nodes:continue
  nt=mat.node_tree
  p=nt.nodes.get('Principled BSDF')
  if p and mat.name in ('forest','forest2','forest3','park','grass'):
   p.inputs['Roughness'].default_value=.883
   p.inputs['Specular IOR Level'].default_value=.087
  if p and mat.name not in ('grass','park','forest3','asphalt','roof','pavers','path','turf','turf2','moss','courtred','slate') and not any(v in mat.name for v in ('水','镜','河','玻璃','草地','沥青','山地','湖面','层林')):
   for slot in ['Normal']:
    for link in list(p.inputs[slot].links):nt.links.remove(link)
   if p.inputs['Base Color'].is_linked:
    up=p.inputs['Base Color'].links[0].from_node
    if up.type=='VALTORGB' and len(up.color_ramp.elements)==2 and not mat.name.startswith(('树皮','冠叶')):
     nt.links.remove(p.inputs['Base Color'].links[0])
     p.inputs['Base Color'].default_value=mat.diffuse_color
 print('AIR MATERIALS',len(bpy.data.materials),flush=True)
if __name__=='__main__':
 t=time.perf_counter()
 s=bpy.context.scene
 prepare(s,s.camera)
 bpy.context.preferences.filepaths.save_version=0
 path=(Path.cwd()/'build'/(os.environ['AIRNAME']+'.blend')).resolve()
 bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,check_existing=False)
 print('AIR SAVED',path,path.stat().st_size,round(time.perf_counter()-t,2),flush=True)

