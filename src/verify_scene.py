"""Fresh-process integrity verification of the saved self-contained .blend."""
import sys,os,math,collections,time,json,hashlib
from pathlib import Path
import bpy
import numpy as np
from mathutils import Vector
sys.path.insert(0,str(Path.cwd()/'src'))
from production_rig import CUTS,allowed,say
D=bpy.data
s=bpy.context.scene
def validate():
 t=time.time()
 assert (s.frame_start,s.frame_end,s.render.fps,s.render.resolution_x,s.render.resolution_y)==(1,5400,30,1920,1080)
 assert s.render.engine=='CYCLES'
 assert not D.libraries and not D.movieclips and not D.sounds
 assert len(s.timeline_markers)==35 and len(D.cameras)==47
 assert len(D.texts)==6 and not any(x.use_module for x in D.texts)
 assert len(D.collections['取景参考'].objects)==12
 assert len(s.objects)>20000
 import plant_fit,final_north,guides_scene,herbarium,build_trace,stillscene
 stillscene.verify(s)
 detail=final_north.verify(s)
 plant_fit.check(s);plant_fit.notes(s,True)
 from navlayers import SIMPLE,GATES
 assert len(s.view_layers)==3 and s.view_layers[0].use and not any(s.view_layers[k].use for k in [SIMPLE,GATES])
 for region in ('新北门与红凌路','北门与研教楼前街'):
  assert all(x.name in s.view_layers[GATES].objects for x in D.collections[region].all_objects)
 assert '27:18:10' in D.texts['03 · 搭建记录'].as_string()
 assert '36:36:00' in D.texts['03 · 搭建记录'].as_string()
 for tc in ('36:54:00','36:58:15','37:03:00'):assert tc in D.texts['03 · 搭建记录'].as_string()
 guides=guides_scene.verify(s)
 assets=herbarium.verify(s)
 snippets=build_trace.verify(s)
 say('VIEWPORT OPTIONS',[(x.name,len(x.objects),x.use)for x in s.view_layers])
 assert all(x.packed_file or x.filepath=='<builtin>' or not x.users for x in D.fonts)
 files=[x for x in D.images if x.source=='FILE' and x.type=='IMAGE' and x.users]
 say('PACKS',[(i.name,i.filepath,bool(i.packed_file))for i in files])
 assert len(files)==9 and all(i.packed_file for i in files)
 assert all(len(i.packed_file.data)>70000 for i in files)
 assert all('参考年代'in D.collections[x]for x in ('新北门与红凌路','北门与研教楼前街'))
 assert all(not x.library for x in D.meshes)
 assert not any(x.get('母库')and not D.collections.get(x['母库'])for x in s.objects)
 sources=collections.Counter()
 for o in s.objects:
  if not o.get('母库'):continue
  c=D.collections[o['母库']]
  assert len(c.objects)>0 and c.use_fake_user
  mod=next(m for m in o.modifiers if m.type=='NODES')
  assert any(n.bl_idname=='GeometryNodeCollectionInfo' and n.inputs['Collection'].default_value==c for n in mod.node_group.nodes)
  me=o.data;nn=len(me.vertices)
  ids=np.empty(nn,'i');arr=np.empty(3*nn,'f')
  me.attributes['form'].data.foreach_get('value',ids)
  assert nn==o['棵数'] and ids.min()>=0 and ids.max()<len(c.objects)
  for k0 in ('turn','shape'):
   me.attributes[k0].data.foreach_get('vector',arr)
   assert np.isfinite(arr).all()
   if k0=='shape':assert (arr>0).all(),(o.name,float(arr.min()))
  sources[c.name]+=nn
 say('INSTANCED POINTS',len(sources),sum(sources.values()))
 assert len(sources)>3
 score={}
 tagged=[o for o in s.objects if str(o.get('季相',''))[:1]in ('+','-')]
 assert len(tagged)>200
 scenes=sorted(s.timeline_markers,key=lambda m:m.frame)
 measured=collections.Counter()
 for m,(i,k,nm,start,count,tk)in zip(scenes,CUTS):
  assert m.frame==start and m.camera
  cam=m.camera
  score[k]=[]
  for j in (0,count//2,count-1):
   s.frame_set(start+j)
   assert s.camera==cam,(s.camera.name,cam.name,i)
   p,q,f,dist=tk.here(j)
   actual=cam.rotation_quaternion@Vector((0,0,-1))
   err=math.dist(cam.location,p)
   turn=math.dist((Vector(q)-Vector(p)).normalized(),actual)
   assert err<.002 and turn<.0005,(k,j,err,turn)
   assert abs(cam.data.lens-f)<.0001
   if tk.stop:
    assert cam.data.dof.use_dof and abs(cam.data.dof.focus_distance-dist)<.001
   score[k].append([j,round(err,7),round(turn,7)])
   if j==0:
    for o in tagged:
     v=not allowed(o.get('季相'),tk.season)
     assert o.hide_render==v and o.hide_viewport==v,(i,o.name,o.get('季相'),o.hide_render,o.hide_viewport,v)
     measured[tk.season]+=1
    glazing=next(a for a in D.materials if a.name.startswith('入夜 ')and a.get('入夜'))
    actual=glazing.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value
    assert abs(actual-(glazing['入夜']*.735 if i==35 else 0))<1.e-4,(actual,i,glazing.name)
    for lamp in D.lights:
     if lamp.get('暮色'):assert abs(lamp.energy-(lamp['暮色']*.735*1.5 if i==35 else 0))<.007
    sun=D.objects['主日光 · 天气随镜头切换'].data
    if tk.look=='twilight':assert sun.energy<.0001
    else:assert sun.energy>1.
    val=next(n for n in s.node_tree.nodes if n.label=='光程')
    assert abs(val.inputs[1].default_value+6.2*tk.mist)<.00005
  say('SHOT_OK',i,k,start,count)
  target=(cam.animation_data.action.fcurves,cam.data.animation_data.action.fcurves)
  channels=[target[0].find('location',index=l)for l in range(3)]
  quats=[target[0].find('rotation_quaternion',index=l)for l in range(4)]
  fl=target[1].find('lens')
  dof=target[1].find('dof.focus_distance')
  from mathutils import Quaternion
  for j in range(count):
   f=start+j;p,q,lens,dist=tk.here(j)
   assert math.dist(tuple(c.evaluate(f)for c in channels),p)<.002
   rot=Quaternion(tuple(c.evaluate(f)for c in quats))
   assert math.dist(rot @ Vector((0,0,-1)),(Vector(q)-Vector(p)).normalized())<.0005
   assert abs(fl.evaluate(f)-lens)<.0001
   if tk.stop:assert abs(dof.evaluate(f)-dist)<.001
 say('NATIVE CAMERA KEYS',sum(c[4]for c in CUTS))
 s.frame_set(1)
 allmesh=0;np0=0;nv=0
 for me in D.meshes:
  if not me.users:continue
  allmesh+=1;np0+=len(me.polygons);nv+=len(me.vertices)
  co=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',co)
  assert np.isfinite(co).all(),me.name
 assert np0==detail["final_faces"],(np0,detail["final_faces"])
 drivers=[a.name for a in D.actions if not a.name.startswith('原段') for f in a.fcurves if not f.is_valid]
 assert not drivers,drivers[:4]
 summary=dict(frames=5400,views=len(D.cameras),timeline=len(s.timeline_markers),objects=len(s.objects),meshes=allmesh,polygons=np0,vertices=nv,materials=len(D.materials),collections=len(D.collections),lights=len(D.lights),anim=len(D.actions),variants=len(tagged),tested=dict(measured),shots=score,sec=round(time.time()-t,2))
 digest=hashlib.sha256()
 with open(D.filepath,'rb')as infile:
  for chunk in iter(lambda:infile.read(8<<20),b''):digest.update(chunk)
 summary.update(stillscene=stillscene.NAME,plan_scene=stillscene.PLAN,guide=guides,assets=assets,snippets=snippets,source=Path(D.filepath).name,sha256=digest.hexdigest(),entries=len(detail['entries']))
 Path('build/validate_release.json').write_text(json.dumps(summary,ensure_ascii=False,indent=1))
 say('VERIFIED', {x:y for x,y in summary.items()if x!='shots'})
if __name__=='__main__':validate()
