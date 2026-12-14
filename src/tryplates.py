import bpy,os
w=bpy.data.workspaces['UV Editing']
s=w.screens[0]
a=next(a for a in s.areas if a.type=='IMAGE_EDITOR')
r=next(r for r in a.regions if r.type=='WINDOW')
w.object_mode='OBJECT'
w.name='校园导览'
sp=a.spaces.active
sp.mode='VIEW'
sp.image=bpy.data.images.load(os.path.abspath('build/guide/01_campus.jpg'))
sp.use_image_pin=True
sp.image.pack()
sp.image.filepath_raw='//导览/01_campus.jpg'
pf=sp.image.packed_files[0]
if not pf.is_property_readonly('filepath'):pf.filepath=sp.image.filepath_raw
print(sp.image.name,sp.image.size[:],pf.filepath,sp.zoom[:],r.width,r.height)
with bpy.context.temp_override(screen=s,area=a,region=r):
 print('ready',bpy.ops.image.view_all.poll())
 if bpy.ops.image.view_all.poll():print('fit',bpy.ops.image.view_all(fit_view=True))
 print('while',sp.zoom[:],sp.image.name)
print('done',sp.zoom[:],sp.image.name,bpy.context.screen.name,bpy.context.workspace.name)

