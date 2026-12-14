import os,time,bpy,sys
sys.path.insert(0,os.path.abspath('src'))
from light import *
s=bpy.context.scene
cams=[((223,-377,43),(262,-258,14),38),((277,-302,18),(266,-410,15),40),((-554,175,42),(-690,245,40),43),((45,-738,394),(79,20,20),35),((262,-335,8.4),(261,-249,15),43)]
setup(s,1440,810)
for eng in ('BLENDER_EEVEE_NEXT','CYCLES'):
 design(s)
 engine(s,eng,12)
 for i in [0,2,1,4]:
  pos(s.camera,*cams[i],clip=2.5)
  s.render.filepath=os.path.abspath('preview/'+eng+'_'+str(i)+'.jpg')
  t=time.time();bpy.ops.render.render(write_still=True);print('PERF',eng,i,time.time()-t,flush=True)
