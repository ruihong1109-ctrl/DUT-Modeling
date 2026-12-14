"""Native scene and keyframe construction. Run only inside the project Blender."""
import bpy,sys,os,math,json,collections
from mathutils import Vector
from pathlib import Path
import numpy as np
from rig import poses
from editlist import registry,plan
import light,atmosphere,afterlight
from season import allowed
D=bpy.data
CUTS=[(i,name,title,f+1,n,registry[name])for i,name,title,f,n in plan()]
def say(*s):print(*s,flush=True)
def action(owner,title):
 ad=owner.animation_data_create()
 if not ad.action:
  a=D.actions.new(title);slot=a.slots.new(id_type=owner.id_type,name=owner.name)
  ad.action=a;ad.action_slot=slot
 return ad.action
def join(owner,a):
 ad=owner.animation_data_create()
 ad.action=a
 ad.action_slot=a.slots[0]
def write(fc,times,values,step=False):
 for mod in list(fc.modifiers):fc.modifiers.remove(mod)
 if len(fc.keyframe_points):fc.keyframe_points.clear()
 n=len(times)
 k=fc.keyframe_points;k.add(n)
 ar=np.column_stack((times,values))
 assert len(values)==n and np.isfinite(ar).all()
 k.foreach_set('co',np.ascontiguousarray(ar,dtype=np.float32).ravel())
 mode=np.full(n,0 if step else 1,dtype=np.int32)
 k.foreach_set('interpolation',mode)
 fc.extrapolation='CONSTANT'
 fc.update()
def animate(owner,path,entries,title,idx=0,steps=True):
 a=action(owner,title)
 prev=None;pts=[]
 for t,v in entries:
  if v!=prev or not steps:pts.append((t,v))
  prev=v
 assert pts
 fc=a.fcurves.find(path,index=idx)
 if not fc:fc=a.fcurves.new(data_path=path,index=idx,action_group=title)
 x,y=zip(*pts);write(fc,x,y,steps)
 return fc
def shotlist(vals):
 return [(cut[3],v)for cut,v in zip(CUTS,vals)]
def scene_retime(s):
 """The scene recorded shape, action and node animation on local timelines.
    Resample at original shutter centres, preserving cuts and editable curves."""
 owners=[];changes=collections.Counter()
 seen=set()
 for table in (D.objects,D.shape_keys,D.materials,D.meshes,D.lights):
  for x in table:
   for o in (x,getattr(x,'node_tree',None)):
    if o is None:continue
    ad=getattr(o,'animation_data',None)
    if ad and ad.action and ad.action not in seen:
     seen.add(ad.action);owners.append((o,ad.action))
 for o,a in owners:
  name=o.name+' '+a.name
  if getattr(o,'user',None):name+=' '+o.user.name
  if '秋风' in name or '银杏' in name:channel='秋叶';subset={25,26,27}
  elif '旗' in name:channel='旗帜';subset={1,2,3,35}
  elif '风能' in name or  '风机' in name or 'poolCalm' in name or '拖曳' in name or '船池' in name or '水池' in name:channel='水池';subset={14,15,16}
  elif '玉兰' in name:channel='玉兰';subset={4,5}
  elif any(k in name for k in ('天鹅','野鸭','湖面','游姿','水波','喷泉','水花','荷','莲','蜓','花池','浮波','涟漪','飞沫','红脉','水鸟','凌水湖')):channel='湖面';subset=set(range(17,25))
  else:channel='全片';subset=set(range(1,36))
  changes[channel]+=1
  # Retain the original action in the library for future editing.
  ori=a.copy();ori.name='原段 · '+a.name;ori.use_fake_user=True
  a.name='镜头 · '+a.name
  rows=[(n0,f0,k0,tk.start or 1)for n0,_,_,f0,k0,tk in CUTS if n0 in subset]
  curves=[fc for layer in a.layers for strip in layer.strips for bag in strip.channelbags for fc in bag.fcurves]
  for fc in curves:
   old=fc.keyframe_points
   if len(old)<2:continue
   x0,x1=old[0].co.x,old[-1].co.x
   repeat=len(fc.modifiers)>0
   xg=[];yg=[]
   for number,fr,count,start in rows:
    if not repeat and (start>x1 or start+count-1<x0):
     xg.extend((fr,fr+count-1));y=fc.evaluate(start)
     yg.extend((y,y));continue
    xg.extend(range(fr,fr+count))
    yg.extend(fc.evaluate(j)for j in range(start,start+count))
   # FCurve.evaluate observes the unmodified original cycles for all times.
   # Remove collinear regions, preserving the terminal samples at jump cuts.
   xa=np.array(xg,dtype=np.float64);ya=np.array(yg,dtype=np.float64)
   dy=np.diff(ya)/np.diff(xa)
   choose=np.r_[True,np.abs(np.diff(dy))>1.e-9,True]
   write(fc,xa[choose],ya[choose],False)
  if o.id_type=='OBJECT'and o.get('起始帧')is not None:
   o['原段起始']=o['起始帧'];o['原段着地']=o['着地帧']
   o['秋景轨迹']='第 25 至 27 镜。起始帧与着地帧是原段局部帧。'
 say('LOCAL ANIMATION',len(owners),dict(changes))
def season_keys(s):
 cache={};n=0
 for o in s.objects:
  k=o.get('季相')
  if not k:continue
  n+=1
  v=[int(not allowed(k,c[5].season))for c in CUTS]
  own=o.animation_data is not None and o.animation_data.action
  if not own and k in cache:
   join(o,cache[k]);continue
  for path in ['hide_render','hide_viewport']:
   if o.bl_rna.properties[path].is_animatable:animate(o,path,shotlist(v),'季相 · '+k)
   else:setattr(o,path,bool(v[0]))
  if not own:cache[k]=o.animation_data.action
 say('SEASONS',n,len(cache))
def camera_rig(s):
 collection=D.collections.get('00 · 摄影与日光')
 assert collection and len(D.cameras)==1
 old=s.camera
 markers=s.timeline_markers
 for mark in list(markers):markers.remove(mark)
 result=[]
 for i,k,title,f,count,t in CUTS:
  nm='%02d · %s'%(i,title)
  cam=old if i==1 else D.objects.new(nm,D.cameras.new(nm))
  if i!=1:collection.objects.link(cam)
  cam.name=cam.data.name=nm
  cam.data.sensor_width=36;cam.data.sensor_fit='HORIZONTAL'
  cam.data.display_size=.17 if t.clip<.041 else 1.
  cam.data.passepartout_alpha=1.
  cam.data.dof.aperture_ratio=1.
  cam['入点']=f;cam['出点']=f+count-1;cam['镜头时长']=float(count)/30
  cam['取景']=t.focus;cam['拍摄帧率']=30
  cam['景物原段首帧']=t.start or 1
  cam['季相']={'spring':'春','summer':'夏','autumn':'秋'}[t.season]
  cam['渲染参考']=t.look+(' / HDR' if t.dome else ' / 天光色带')
  poses(cam,t,f,padding=1)
  marker=markers.new(nm,frame=f);marker.camera=cam
  result.append(cam)
 s.camera=result[0]
 say('TIMELINE',len(result),len(markers))
 return result
def group_environment(src,label):
 """Copy the scene's commissioned sky shader into a reusable node group."""
 group=D.node_groups.new('天光 · '+label,'ShaderNodeTree')
 group.interface.new_socket(name='天空',in_out='OUTPUT',socket_type='NodeSocketShader')
 nmap={}
 for n in src.nodes:
  if n.type=='OUTPUT_WORLD':
   m=group.nodes.new('NodeGroupOutput')
  else:
   m=group.nodes.new(n.bl_idname)
   for k in ('operation','interpolation','clamp','blend_type','use_clamp','projection','image'):
    if hasattr(n,k):setattr(m,k,getattr(n,k))
   for p,q in zip(n.inputs,m.inputs):
    if hasattr(p,'default_value')and hasattr(q,'default_value')and not p.is_linked:
     q.default_value=p.default_value
   if n.type=='VALTORGB':
    a=n.color_ramp;b=m.color_ramp
    b.interpolation=a.interpolation
    for e in list(b.elements)[1:]:b.elements.remove(e)
    for j,e in enumerate(a.elements):
     p=b.elements.new(e.position)if j else b.elements[0];p.position=e.position;p.color=e.color
  m.label=n.label;m.location=n.location;m.width=n.width;nmap[n]=m
 for lk in src.links:
  if lk.to_node.type=='OUTPUT_WORLD'and lk.to_socket.name!='Surface':continue
  i=list(lk.from_node.outputs).index(lk.from_socket);j=list(lk.to_node.inputs).index(lk.to_socket)
  group.links.new(nmap[lk.from_node].outputs[i],nmap[lk.to_node].inputs[j])
 return group
def sky_design(s):
 final=s.world
 final.name='凌水 · 日照与天气'
 final.color=(.185,.286,.404);final.use_nodes=True
 states={};lst=[]
 names={'gallery':'拱廊','atrium':'中庭','oculus':'八角天窗','day':'室内晴光','morning':'低角度日光','galleryB':'外廊'}
 for i,k,tit,f,n,t in CUTS:
  sig=(t.look,t.dome)
  if sig not in states:
   temp=D.worlds.new('__lookup');s.world=temp
   light.design(s,t.look)
   if t.dome:atmosphere.horizon(s,t.look,pack=True)
   lamp=D.objects['秋日 · 主日光']
   label=atmosphere.config[t.look][0] if t.dome else names.get(t.look,t.look)
   st=dict(group=group_environment(temp.node_tree,label),pos=tuple(lamp.location),rot=tuple(lamp.rotation_euler),angle=lamp.data.angle,energy=lamp.data.energy,color=tuple(lamp.data.color),ev=s.view_settings.exposure,label=label)
   states[sig]=st;s.world=final;D.worlds.remove(temp)
  lst.append(states[sig])
 s.world=final
 nt=final.node_tree;nt.nodes.clear()
 last=None
 for u,st in enumerate(states.values()):
  a=nt.nodes.new('ShaderNodeGroup');a.node_tree=st['group'];a.location=(-610+142*u,447-159*u);a.label=st['label'];a.width=145
  if last is None:last=a.outputs[0];continue
  mix=nt.nodes.new('ShaderNodeMixShader');mix.label='切换 · '+st['label'];mix.location=(-308+179*u,714-90*u)
  nt.links.new(last,mix.inputs[1]);nt.links.new(a.outputs[0],mix.inputs[2])
  animate(nt,mix.inputs[0].path_from_id('default_value'),shotlist([float(x is st)for x in lst]),'按镜头切换天光')
  last=mix.outputs[0]
 out=nt.nodes.new('ShaderNodeOutputWorld');out.location=(1668,-49);nt.links.new(last,out.inputs[0])
 lamp=D.objects['秋日 · 主日光'];lamp.name='主日光 · 天气随镜头切换';lamp.data.name='平行光 · 日照'
 for owner,key,prop,nc in ((lamp,'pos','location',3),(lamp,'rot','rotation_euler',3),(lamp.data,'color','color',3),(lamp.data,'energy','energy',1),(lamp.data,'angle','angle',1)):
  for j in range(nc):
   vals=[st[key][j]if nc>1 else st[key]for st in lst]
   animate(owner,prop,shotlist(vals),'太阳方位与光强',j)
 # Combined, transparent sky and a physically based aerial perspective. 
 # Only the tint and reciprocal extinction length change at a cut.
 atmosphere.mist(s,'summer',.1)
 nt=s.node_tree
 val=next(n for n in nt.nodes if n.label=='光程')
 color=next(n for n in nt.nodes if n.label=='远山空气色')
 animate(nt,val.inputs[1].path_from_id('default_value'),shotlist([-6.2*t.mist for *_,t in CUTS]),'大气 · 衰减')
 for j in range(3):
  colors=[atmosphere.config[t.look if t.dome else 'day'][-2][j]for *_,t in CUTS]
  animate(nt,color.outputs[0].path_from_id('default_value'),shotlist(colors),'大气 · 色温',j)
 exposure=[x['ev']+cut[5].gain for x,cut in zip(lst,CUTS)]
 if s.view_settings.bl_rna.properties['exposure'].is_animatable:
  animate(s,'view_settings.exposure',shotlist(exposure),'机内曝光')
 else:
  s.view_settings.exposure=0
  src=next(n for n in nt.nodes if n.type=='SETALPHA')
  dest=next(n for n in nt.nodes if n.type=='COMPOSITE')
  dest.location.x+=220
  ex=nt.nodes.new('CompositorNodeExposure');ex.label='机内曝光';ex.location=(733,508)
  nt.links.new(src.outputs[0],ex.inputs[0]);nt.links.new(ex.outputs[0],dest.inputs[0])
  animate(nt,ex.inputs[1].path_from_id('default_value'),shotlist(exposure),'动态曝光')
 say('SKY GROUPS',len(states),'EXPOSURE',len(exposure))
 return exposure
def vesper(s):
 afterlight.install(s)
 # For consistency with the original composite cache, the close-ups of the
 # facade use their own authored interior lights; the wide enables glazing.
 n=0;links={}
 for m in D.materials:
  if m.get('入夜') is None:continue
  nt=m.node_tree;p=nt.nodes.get('Principled BSDF')
  if not p:continue
  socket=p.inputs['Emission Strength'];day=float(m.get('日间',socket.default_value))
  eve=max(day,.735*float(m['入夜']))
  path=socket.path_from_id('default_value')
  key=path,day,eve
  if key in links:join(nt,links[key])
  else:
   animate(nt,path,[(1,day),(5176,eve)],'内透 · 暮色')
   links[key]=nt.animation_data.action
  n+=1
 lights=0
 for lamp in D.lights:
  if lamp.get('暮色'):
   v=lamp['暮色']*1.5*.735
   animate(lamp,'energy',[(1,0),(5176,v)],'广场 · 初灯')
   lights+=1
 say('EVENING MATERIALS',n,len(links),'LAMPS',lights)

