"""Camera animation in original Blender data. Animation can be played without plugins or Python."""
import bpy,sys,math
from mathutils import Vector
import numpy as np
from filmplan import *
def curves(owner,group,items,offset=0,step=1,remove=True):
 if remove:owner.animation_data_clear()
 ad=owner.animation_data_create()
 if not ad.action:
  act=bpy.data.actions.new(name=group)
  slot=act.slots.new(id_type=owner.id_type,name=owner.name)
  ad.action=act
  ad.action_slot=slot
 act=ad.action
 for path,pts in items.items():
  values=np.array(pts,dtype=np.float32)
  if values.ndim<2:values=values[:,None]
  for index in range(values.shape[1]):
   fc=act.fcurves.new(data_path=path,index=index,action_group=group)
   n=len(values)
   fc.keyframe_points.add(n)
   keys=np.column_stack((np.arange(n)*step+offset,values[:,index]))
   fc.keyframe_points.foreach_set('co',keys.astype('f').ravel())
   fc.keyframe_points.foreach_set('interpolation',np.full(n,1,dtype=np.int32)) # LINEAR
   fc.update()
 return act
def poses(cam,t,start=1,padding=1):
 cam.rotation_mode='QUATERNION';cam.data.dof.use_dof=t.stop>0
 cam.data.clip_start=t.clip;cam.data.clip_end=9930
 if t.stop:
  cam.data.dof.focus_object=None;cam.data.dof.aperture_fstop=t.stop;cam.data.dof.aperture_blades=9
 locs=[];rots=[];lens=[];dofs=[]
 last=None
 for i in range(-padding,t.count+padding):
  p,q,f,d=t.here(i)
  rot=(Vector(q)-Vector(p)).to_track_quat('-Z','Y')
  if last is not None and last.dot(rot)<0:rot.negate()
  locs.append(p);rots.append(tuple(rot));lens.append(f);dofs.append(d);last=rot
 items={'lens':lens}
 if t.stop:items['dof.focus_distance']=dofs
 curves(cam,'轨道 · '+t.focus,{'location':locs,'rotation_quaternion':rots},start-padding)
 curves(cam.data,'镜头 · '+t.focus,items,start-padding)


def studio_rate(s):
 """Retain seconds including handles when loading earlier 24 fps drafts.
 Updated geometry uses native 30 fps key times so this is normally a no-op."""
 old=s.render.fps/s.render.fps_base
 if abs(old-FPS)<1.e-6:return
 r=FPS/old
 def stamp(k):return (k-1)*r+1
 for anim in bpy.data.actions:
  for f in anim.fcurves:
   for pt in f.keyframe_points:
    for key in (pt.co,pt.handle_left,pt.handle_right):key[0]=stamp(key[0])
   f.update()
 s.render.fps=FPS;s.render.fps_base=1.0
 s.frame_end=round(stamp(s.frame_end))

