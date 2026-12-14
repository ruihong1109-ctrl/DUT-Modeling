"""Reopen the original untrimmed construction for a memory and animation inventory."""
from pathlib import Path
import sys,os,bpy,json,math,collections,time
sys.path.insert(0,str(Path.cwd()/'src'))
from editlist import plan,registry
s=bpy.context.scene
data=bpy.data
count=collections.Counter
def note(*a):print(*a,flush=True)
def audit():
 note('PROGRAM',bpy.app.version_string,bpy.app.background,s.render.threads,s.render.fps,s.frame_end,s.unit_settings.scale_length)
 note('MEMBERS',len(data.objects),len(s.objects),len(data.materials),len(data.meshes),len(data.curves),len(data.cameras),len(data.actions),len(data.shape_keys),len(data.images),len(data.collections),len(s.view_layers))
 note('VIEWPORT',count((o.type,o.hide_viewport,o.hide_render)for o in s.objects))
 note('SEASONS',count((o.get('季相'),o.hide_viewport,o.hide_render)for o in s.objects if o.get('季相')))
 note('LAMPS',count((o.data.type, bool(o.data.get('暮色')),o.hide_render)for o in s.objects if o.type=='LIGHT'))
 note('CAMERAS',[(o.name,o.data.name)for o in s.objects if o.type=='CAMERA'])
 note('ANIMATABLE',[(x.bl_rna.identifier,k,x.bl_rna.properties[k].is_animatable)for x,k in [(s.view_settings,'exposure'),(s.objects[0],'hide_viewport'),(s.objects[0],'hide_render'),(s.render,'motion_blur_shutter'),(s.world,'color')]])
 note('PATHS',[(i.name,i.source,i.filepath,bool(i.packed_file))for i in data.images][:16], 'fonts',[(x.name,x.filepath)for x in data.fonts][:12])
 note('LINKS',len(data.libraries),len(data.texts),len(data.node_groups))
 note('COLLECTIONS',[(c.name,len(c.all_objects))for c in s.collection.children])
 note('POLY',sum(len(m.polygons)for m in data.meshes),sum(len(m.vertices)for m in data.meshes),sum(len(m.edges)for m in data.meshes))
 note('HEAVY',sorted([(len(m.polygons),m.name,m.users)for m in data.meshes],reverse=True)[:15])
 note('KEEP',[(k,[n for n in registry[k].keep if not n.startswith('=') and not data.collections.get(n)]) for _,k,_,_,_ in plan() if registry[k].keep])
 owners=[]
 for table in [data.scenes,data.objects,data.shape_keys,data.materials,data.lights,data.meshes,data.worlds]:
  for ob in table:
   for owner in [ob,getattr(ob,'node_tree',None)]:
    if not owner:continue
    ad=getattr(owner,'animation_data',None)
    if not ad:continue
    a=ad.action
    line=dict(name=ob.name,kind=ob.id_type,tree=(owner!=ob),action=a.name if a else None,drivers=len(ad.drivers),nla=len(ad.nla_tracks))
    if a:
     line.update(keys=sum(len(x.keyframe_points)for x in a.fcurves),range=list(a.frame_range),num=len(a.fcurves),sample=[x.data_path for x in a.fcurves[:3]],modifiers=[m.type for x in a.fcurves[:1] for m in x.modifiers])
    if owner.id_type=='OBJECT':line.update(location=list(owner.location),collections=[c.name for c in ob.users_collection])
    if owner.id_type=='KEY':line.update(mesh=ob.user.name)
    owners.append(line)
 note('OWNERS',len(owners),sum(x.get('keys',0)for x in owners),count((x['kind'],x['tree'])for x in owners))
 note('DRIVERS',sum(x['drivers']for x in owners),sum(x['nla']for x in owners))
 aedit=[dict(name=x.name,hide=x.hide_viewport,layer=x.hide_render)for x in data.collections if x.hide_viewport or x.hide_render]
 note('HIDDEN_COLLECTIONS',len(aedit),aedit[:3])
 info=dict(owners=owners,hidden=aedit,materials=[m.name for m in data.materials if m.get('入夜') or m.get('日间')],layers=[(v.name,v.use) for v in s.view_layers],refs={m.name:m.get('母库')for m in s.objects if m.get('母库')})
 Path('build/audit7.json').write_text(json.dumps(info,ensure_ascii=False,indent=1))
 note('AUDIT_COMPLETE')
audit()
