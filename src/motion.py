"""Self-contained animation. All keyframes and cycles live in Blender actions."""
from kernel import *
def keys(dat):
 anim=dat.animation_data
 if not anim or not anim.action:return []
 if anim.action_slot:
  return [curve for layer in anim.action.layers for strip in layer.strips for bag in strip.channelbags if bag.slot==anim.action_slot for curve in bag.fcurves]
 return anim.action.fcurves
def action(dat,name,interp='LINEAR',repeat=False):
 curves=keys(dat)
 if not curves:return
 dat.animation_data.action.name=name
 for cv in curves:
  for k in cv.keyframe_points:k.interpolation=interp
  if repeat and not cv.modifiers:cv.modifiers.new('CYCLES')
def nodeframes(socket,values):
 for fr,v in values:
  socket.default_value=v;socket.keyframe_insert('default_value',frame=fr)
def animatemesh(o,frames,repeat=True):
 # Float-array shape samples. Absolute keys keep the mesh directly editable.
 base=o.shape_key_add(name='原位',from_mix=False)
 keys0=o.data.shape_keys;keys0.use_relative=False;base.interpolation='KEY_LINEAR'
 times=[(frames[0][0],base.frame)]
 for i,(frame,verts) in enumerate(frames[1:]):
  target=o.shape_key_add(name='相位 %02d'%(i+1),from_mix=False)
  target.data.foreach_set('co',np.asarray(verts,np.float32).ravel())
  target.interpolation='KEY_LINEAR';times.append((frame,target.frame))
 for fr,t in times:
  keys0.eval_time=t;keys0.keyframe_insert(data_path='eval_time',frame=fr)
 action(keys0,o.name+' · 形态变化',repeat=repeat)
 keys0.eval_time=0
def translate_keys(o,timepath,name,interp='BEZIER',repeat=False):
 for frame,p,a in timepath:
  o.location=p;o.rotation_euler=a
  o.keyframe_insert('location',frame=frame);o.keyframe_insert('rotation_euler',frame=frame)
 action(o,name,interp,repeat)
 o.location=timepath[0][1];o.rotation_euler=timepath[0][2]

