"""Still and square orthographic views backed by the same editable campus.
Camera-bound timeline markers always take priority when Blender starts rendering.
Removing markers in the independent still scene leaves the film cuts untouched.
"""
import bpy
D=bpy.data
NAME='取景 · 校园静帧'
PLAN='总图 · 正北俯视'
PRIMARY='凌水 · 大连理工大学'
def say(*a):print(*a,flush=True)
def report(s,tt):
 a=set(s.objects);b=set(tt.objects)
 say('SHARED',s.name,tt.name,len(a),len(b),len(a&b),'collections',len(D.collections),len(set(s.collection.children)&set(tt.collection.children)))
 say('WORLDS',s.world.name,tt.world.name,'viewport',[(v.name,v.use,len(v.objects))for v in tt.view_layers])
 say('VIEW',bpy.context.scene.name,tt.camera.name,'markers',len(s.timeline_markers),len(tt.timeline_markers))
 say('COMPOSITOR',s.node_tree and len(s.node_tree.nodes),tt.node_tree and len(tt.node_tree.nodes))
def camera(n):
 return next(x for x in D.collections['取景参考'].objects if x.name.startswith(f'A{n:02d} · '))
def verify(s):
 assert bpy.context.scene==s and s.name==PRIMARY and len(D.scenes)==3
 tt=D.scenes[NAME]
 report(s,tt)
 assert tt.use_fake_user and s.use_fake_user and tt.users>=1 and s.users>=1
 assert set(s.objects)==set(tt.objects)
 assert set(s.collection.children)==set(tt.collection.children)
 assert len(D.cameras)==47 and tt.camera==camera(1) and s.camera.name.startswith('01 · ')
 assert len(tt.timeline_markers)==0 and len(s.timeline_markers)==35
 assert tt.world==s.world and s.use_nodes and len(s.node_tree.nodes)==13
 assert tt.node_tree!=s.node_tree and not tt.use_nodes and (tt.node_tree is None or len(tt.node_tree.nodes)==0)
 assert not tt.render.film_transparent and not tt.render.use_compositing
 assert s.render.film_transparent and s.render.use_compositing
 assert not tt.view_layers[0].use_pass_mist and not tt.view_layers[0].use_pass_environment
 assert s.view_layers[0].use_pass_mist and s.view_layers[0].use_pass_environment
 assert tt.view_layers[0].use and sum(v.use for v in tt.view_layers)==1
 assert [x.name for x in tt.view_layers]==[x.name for x in s.view_layers]
 for x,y in zip(tt.view_layers,s.view_layers):assert len(x.objects)==len(y.objects)
 assert tt.frame_current==s.frame_current==1 and tt.render.filepath!=s.render.filepath
 assert not tt.render.use_motion_blur and s.render.use_motion_blur
 assert all(q.name in tt.objects for q in D.collections['取景参考'].objects)
 assert tt.render.engine=='CYCLES' and tt.cycles.device=='CPU'
 mp=D.scenes[PLAN]
 assert mp.use_fake_user and mp.users>=1
 assert mp.camera==camera(12) and abs(mp.camera.data.ortho_scale-2140)<1e-4
 assert mp.camera.data.type=='ORTHO' and mp.frame_current==856
 assert set(mp.objects)==set(s.objects) and set(mp.collection.children)==set(s.collection.children)
 assert (mp.render.resolution_x,mp.render.resolution_y,mp.render.resolution_percentage)==(3210,3210,100)
 assert mp.render.pixel_aspect_x==mp.render.pixel_aspect_y==1
 assert not mp.render.use_motion_blur and not mp.render.use_compositing and not mp.use_nodes
 assert not mp.render.film_transparent and mp.world==s.world
 assert mp.view_layers[0].use and sum(v.use for v in mp.view_layers)==1
 assert [x.name for x in mp.view_layers]==[x.name for x in s.view_layers]
 assert len(mp.timeline_markers)==0 and len(set(x.render.filepath for x in D.scenes))==3
 assert all(x.name in D.texts['00 · 打开与浏览'].as_string() for x in D.scenes)
 say('VERIFIED PLAN',mp.name,len(mp.objects),mp.render.resolution_x,mp.camera.name,mp.frame_current)
 say('VERIFIED STILL SCENE',tt.name,len(tt.objects),'objects from master')
def add(s):
 assert len(D.scenes)==1 and bpy.context.scene==s and s.name==PRIMARY
 obj,mesh,col=len(D.objects),len(D.meshes),len(D.collections)
 tt=s.copy()
 tt.name=NAME
 # A scene.copy() created from Python has zero real users when inactive.
 # Retain both camera sets even if the file is saved again from the other one.
 tt.use_fake_user=True
 s.use_fake_user=True
 # The orthographic overview needs no extinction by camera-to-ground
 # distance. The stand-alone view draws the native world and scene directly.
 assert tt.node_tree is not None and tt.node_tree!=s.node_tree
 tt.node_tree.animation_data_clear()
 tt.node_tree.nodes.clear()
 tt.use_nodes=False
 tt.render.use_compositing=False
 tt.render.film_transparent=False
 tt.view_layers[0].use_pass_mist=False
 tt.view_layers[0].use_pass_environment=False
 for m in list(tt.timeline_markers):tt.timeline_markers.remove(m)
 tt.camera=camera(1)
 tt.render.filepath='//凌水静帧/取景_';tt.render.use_motion_blur=False
 tt['说明']='在场景属性中指定 A01 至 A11 相机，可自由选光线帧和渲染单帧。切换到“凌水 · 大连理工大学”恢复影片自动切镜。'
 tt['拍摄模式']='独立取景，无相机切换标记。校园几何及灯光与影片共享。'
 tt['画幅与时长']='1920 × 1080　单帧取景'
 s['静帧摄影']='切换至“取景 · 校园静帧”，在场景属性中指定取景参考相机。'
 win=bpy.context.window
 win.scene=tt
 tt.frame_set(1)
 bpy.context.view_layer.update()
 assert bpy.context.scene==tt and tt.camera==camera(1)
 mp=tt.copy()
 mp.name=PLAN
 mp.use_fake_user=True
 mp.camera=camera(12)
 mp.render.resolution_x=mp.render.resolution_y=3210
 mp.render.filepath='//凌水总图/正北_'
 mp.cycles.samples=30
 mp['说明']='上北下南，按 F12 渲染正方形正交总图。校园和影片共享，采光随季相帧变化。'
 mp['画幅与时长']='3210 × 3210　单帧取景'
 mp['拍摄模式']='垂直正交投影，横纵各 2140 米。默认尺寸下，150 像素对应 100 米。'
 mp['地理范围']='X 由 -1070 至 1070 m，Y 由 -962 至 1178 m。'
 win.scene=mp
 mp.frame_set(856)
 bpy.context.view_layer.update()
 assert bpy.context.scene==mp and mp.camera==camera(12)
 win.scene=s
 s.frame_set(1)
 bpy.context.view_layer.update()
 verify(s)
 assert (obj,mesh,col)==(len(D.objects),len(D.meshes),len(D.collections))
 return tt
if __name__=='__main__':add(bpy.context.scene)
