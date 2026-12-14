import bpy
s=bpy.context.scene
for c in bpy.data.collections:
 print(c.name,'#',len(c.objects),'#',len(c.all_objects),'|',sum(len(o.data.polygons)for o in c.objects if o.type=='MESH'),[o.name for o in c.objects][:2])
