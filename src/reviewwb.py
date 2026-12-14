import bpy,os,sys
from mathutils import Vector
s=bpy.context.scene
cam=s.camera
for k,p in enumerate([((150,-2090,3230),(0,100,25)),((200,-430,246),(-115,139,6)),((-531,-200,440),(-698,200,27))]):
 loc,target=p
 cam.location=loc;cam.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
 cam.data.clip_start=(Vector(target)-Vector(loc)).length*.1
 cam.data.lens=43
 s.display.light_direction=(-.45,.53,-.76)
 s.render.filepath=os.path.abspath('preview/wb'+str(k)+'.jpg')
 bpy.ops.render.render(write_still=True)
