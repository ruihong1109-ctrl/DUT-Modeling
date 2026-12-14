"""Portable image guides, linked to the scene's real geometry, cameras and recorded steps."""
from pathlib import Path
import json,hashlib,math,bpy
from mathutils import Vector
from stillpoints import STILLS
from editlist import plan
D=bpy.data
space_name='校园导览'
def manifest():return json.loads(Path('build/guide/manifest.json').read_text())
def area_for(w):
 screen=w.screens[0]
 area=next(a for a in screen.areas if a.type=='IMAGE_EDITOR')
 region=next(r for r in area.regions if r.type=='WINDOW')
 return screen,area,region
def load_guides(s):
 pages=manifest();links=[]
 for j,r in enumerate(pages):
  path=Path(r['path']).resolve()
  assert path.stat().st_size==r['bytes'] and hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256']
  image=D.images.load(str(path),check_existing=False)
  image.name=r['name']
  image.use_fake_user=True
  image.use_view_as_render=False
  image['导览']=r['desc']
  image['校验']=r['sha256']
  image.pack()
  links.append(image)
 # The tab starts in object mode, with navigation on the left and the model on
 # the right. Do not switch the active screen. Rendering retains Render Result.
 assert len(links)==4
 w=D.workspaces['UV Editing']
 sc,a,reg=area_for(w)
 w.object_mode='OBJECT';w.name=space_name;sc.name=space_name
 sp=a.spaces.active;sp.mode='VIEW'
 sp.image=links[0];sp.use_image_pin=True
 with bpy.context.temp_override(screen=sc,area=a,region=reg):
  assert bpy.ops.image.view_all.poll()
  assert 'FINISHED'in bpy.ops.image.view_all(fit_view=True)
 assert bpy.context.workspace.name=='Layout'
 for ref in pages[0]['markers']:
  special={'25':'新北门与红凌路','26':'北门与研教楼前街'}
  if ref['id']in special:
   group=D.collections[special[ref['id']]]
   group['导览编号']=ref['id']
   group['建模记录入点']=ref['timecode']
 # Mark one existing object in each subject with the matching map pin.
 # This is a reference attribute, not a new object or additional rendered text.
 choices={}
 for ob in s.objects:
  k=ob.get('构建步骤')
  if not k:continue
  choices.setdefault(k,[]).append(ob)
 marked=[]
 for p in pages[0]['markers']:
  n=p['step'];gr=choices.get(n)
  if not gr:continue
  anchor=max(gr,key=lambda o:len(o.data.polygons)if o.type=='MESH'else 0)
  anchor['总图定位']=p['id']+' · '+p['name']
  anchor['总图位置']='X %.2f m  /  Y %.2f m'%tuple(p['xy'])
  marked.append([p['id'],anchor.name])
 print('GUIDE BOOKMARKS',len(marked),'of',len(pages[0]['markers']),flush=True)
 for i,(label,p,q,l)in enumerate(STILLS,1):
  cam=D.objects[f'A{i:02d} · '+label]
  cam['建议光线帧']={3:856,5:361,6:4951,7:4276,8:856,9:2746,10:856,11:1,12:856}.get(i,1)
  if i<5:cam['对应图版']=links[2].name
  if i==12:cam['对应图版']=links[0].name
 text=D.texts['00 · 打开与浏览']
 content=[text.as_string().rstrip(),'','总图定位物件','','  在大纲视图搜索物件名称。入点为整部建模记录的 分:秒:帧。','']
 rows=dict(marked)
 for p in pages[0]['markers']:
  title=p['id']+'    '+p['name']
  content.append('  '+title+'   /   '+p['timecode']+'    '+rows[p['id']])
 text.from_string('\n'.join(content))
 text.cursor_set(0,character=0)
 print('PLATES',[(i.name,list(i.size))for i in links],w.name,flush=True)
def relocate(im):
 prefix='导览'if im.get('导览')else '天光'
 loc='//'+prefix+'/'+Path(im.filepath).name
 im.filepath_raw=loc
 for data in im.packed_files:data.filepath=loc
def verify(s):
 pages=manifest();result=[]
 for page in pages:
  i=D.images[page['name']]
  assert i.use_fake_user and not i.use_view_as_render
  assert list(i.size)==page['size'] and i.packed_file and i.colorspace_settings.name=='sRGB'
  payload=i.packed_file.data
  assert len(payload)==page['bytes']
  assert hashlib.sha256(payload).hexdigest()==page['sha256']==i['校验']
  assert i.filepath=='//导览/'+Path(page['path']).name
  result.append(i.name)
 assert len(result)==4 and len(pages[3]['plants'])==48 and len(pages[1]['shots'])==35
 assert len(pages[0]['markers'])==30
 pins={x['总图定位'].split(' · ')[0]:x for x in s.objects if x.get('总图定位')}
 guide_text=D.texts['00 · 打开与浏览'].as_string()
 assert guide_text.startswith('大连理工大学　｜　凌水主校区') and guide_text.index('总图定位物件')>guide_text.index('阅读附页')
 assert not bpy.utils.blend_paths(absolute=False,packed=False)
 for r in pages[0]['markers']:
  if r['id']not in pins:continue
  anchor=pins[r['id']]
  assert anchor['建模记录入点']==r['timecode'] and anchor['构建步骤']==r['step']
  assert r['id']+'    '+r['name']+'   /   '+r['timecode']+'    '+anchor.name in guide_text
 assert len(pins)==30
 for item in pages[3]['plants']:assert D.objects[item['name']].data==D.meshes[item['mesh']]
 for r,(i,k,title,f,n)in zip(pages[1]['shots'],plan()):
  assert (r['i'],r['k'],r['title'],r['start'],r['stop'])==(i,k,title,f+1,f+n)
  cam=next(t.camera for t in s.timeline_markers if t.frame==f+1)
  assert cam['成片入点（分:秒:帧）']==r['time']
 w=D.workspaces[space_name]
 sc,a,reg=area_for(w);sp=a.spaces.active
 assert w.object_mode=='OBJECT' and sp.mode=='VIEW'and sp.use_image_pin and sp.image==D.images[result[0]]
 assert D.screens['Rendering'].areas and bpy.context.workspace.name=='Layout'
 for i,(label,p,q,l)in enumerate(STILLS,1):
  cam=D.objects[f'A{i:02d} · '+label]
  assert cam.get('建议光线帧')and cam.type=='CAMERA'
  assert math.dist(cam.location,p)<.001
  actual=cam.rotation_euler.to_quaternion()@Vector((0,0,-1))
  assert math.dist(actual,(Vector(q)-Vector(p)).normalized())<.0003
  if i<12:assert abs(cam.data.lens-l)<.001 and cam.data.type=='PERSP'
  else:assert cam.data.type=='ORTHO'and abs(cam.data.ortho_scale-2140.)<.002
 for f in D.images:
  if f.type=='IMAGE' and f.source=='FILE' and f.users:
   assert f.packed_file and f.filepath.startswith(('//导览/','//天光/'))
   assert all(x.filepath==f.filepath for x in f.packed_files)
 print('VERIFIED GUIDES',len(result),'PINS',len(pins),'STATIC CAMERAS',len(STILLS),flush=True)
 return result
