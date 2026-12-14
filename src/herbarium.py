"""An optional native asset shelf. The asset wrappers reference meshes already in the campus.
No additional scene objects, new geometry, drivers or external libraries are needed."""
from pathlib import Path
import json,hashlib,os
items=[
('乔木',[
(48,'水杉'),(168,'雪松'),(162,'黑松'),(165,'桧柏'),(1551,'悬铃木'),(1333,'垂柳'),
(689,'银杏 · 绿叶'),(1455,'银杏 · 秋叶'),(685,'元宝枫'),(691,'红枫'),(688,'阔叶幼树'),(1552,'阔叶乔木')]),
('花木',[
(483,'玉兰 · 花期'),(74,'白玉兰 · 叶期'),(1562,'紫玉兰'),(72,'海棠 · 花期'),(73,'海棠 · 叶期'),(981,'紫叶李'),
(982,'山樱 · 花期'),(983,'山樱 · 叶期'),(683,'紫薇'),(687,'紫丁香'),(1662,'北海道黄杨'),(206,'球形绿篱')]),
('连翘',[
('连翘 · 花期 1','连翘 · 花期 01'),('连翘 · 绿叶 1','连翘 · 叶期 01'),
('连翘 · 花期 2','连翘 · 花期 02'),('连翘 · 绿叶 2','连翘 · 叶期 02'),
('连翘 · 花期 3','连翘 · 花期 03'),('连翘 · 绿叶 3','连翘 · 叶期 03')]),
('花境',[
(234,'月季'),(1737,'绣球'),(114,'一串红'),(186,'中国石竹'),(190,'蓝花鼠尾草'),(209,'玉簪'),
(913,'蒲公英 · 花'),(912,'蒲公英 · 果'),(1211,'三叶草'),(663,'麦冬'),(1379,'细叶草丛'),(346,'鸢尾')]),
('水岸',[
(1200,'莎草'),(1228,'苇丛'),(1264,'荷叶与水珠'),(1266,'荷花'),(1273,'睡莲 · 浮叶'),(1275,'睡莲 · 白花')])]
final=Path('preview/nursery')
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def plan():
 source=Path('capture/layoutstaging7')
 mes=[json.loads(r) for r in (source/'meshes.jsonl').read_text().splitlines()]
 result=[]
 for category,rows in items:
  for code,word in rows:
   i=len(result)+1
   key=mes[code]['name'] if isinstance(code,int)else code
   faces=mes[code]['faces']if type(code)==int else 0
   pivot='水面'if i>=45 else '地表'
   elem=dict(i=i,group=category,label=word,name=f'凌水 {i:02d} · '+word,mesh=key,faces=faces,pivot=pivot,ref=code)
   result.append(elem)
 assert len(result)==48 and len({t['mesh']for t in result})==48
 return result
def folder():return Path(os.getenv('VARIETY',str(final)))
def photo(i):return folder()/f'{i:02d}.png'
if __name__=='__main__'and not 'bpy'in __import__('sys').modules:
 for p in plan(): print(p['i'],p['group'],p['mesh'],p['pivot'],p['faces'])
def checked():
 rows=json.loads((folder()/'pass.json').read_text())
 assert len(rows)==48
 for src,r in zip(plan(),rows):
  assert src['mesh']==r['mesh'] and src['name']==r['name']
  assert r['sha256']==sha(photo(r['i']))
  assert .001<r['height']<25 and r['low']<0 and r['faces']>100
 return rows
def selline(r):return f"原点置于{r['pivot']}。可见高度约 {r['height']:.2f} m，{r['faces']:,} 面。"
def catalog(s):
 import bpy,numpy as np
 D=bpy.data
 txt=['凌水主校区　｜　花木母本','','48 款植物资产与校园共用网格。下拉列表中的“导览 04”收录了每款的正交渲染。',
  '缩略图按单株取景。高度从地表或水面量至最高点，指未缩放母本。','',
  '使用办法','','  在一个区域的编辑器类型菜单里选择资产浏览器，再把资产库设为当前文件（Current File）。',
  '  搜索“凌水”或植物名，将缩略图拖进 3D 视图。也可用“文件 > 追加”进入本文件的 Object 分组，',
  '  选择以“凌水 01”至“凌水 48”开头的物体。放置时按下表取地表或水面为竖向基准。',
  '  这些母本只在资产中保留，打开文件不会额外放置植株。资产使用米制，未带入时间线动画。',
  '  选中物件后按 Alt + D 可共享网格。若要单独改形状，先在物体数据属性中将该网格设为单用户。',
  '  叶色与花期成对的母本可在同一树位替换。25 与 26、27 与 28、29 与 30 分别共用同一套连翘主枝轮廓。',
  '  地被和林带中的实例由几何节点生成，点属性 form、turn 和 shape 指定母本编号、转角及相对尺寸。','',
  '附表','','  编号与名称    /    放置基准    /    可见高度    /    母本面数    /    网格名称','']
 digests={};counts={}
 for r in checked():
  m=D.meshes[r['mesh']];assert len(m.polygons)==r['faces']
  o=D.objects.new(r['name'],m);assert o.name==r['name']
  # Leave the wrapper outside every scene and collection. The independent
  # transform will be assigned when the user drags it into their project.
  o.asset_mark();ad=o.asset_data
  ad.description=r['label']+'  ·  '+selline(r)
  ad.author='凌水流光'
  for k in dict.fromkeys(['凌水','校园植物',r['group'],r['label'].split(' · ')[0],r['pivot']]):ad.tags.new(k)
  o['放置基准']=r['pivot'];o['母本高度（米）']=r['height']
  o['来源网格']=r['mesh'];o['图鉴编号']=f"{r['i']:02d}"
  with bpy.context.temp_override(id=o):
   raw=bpy.ops.ed.lib_id_load_custom_preview(filepath=str(photo(r['i']).resolve()))
   assert raw=={'FINISHED'} and tuple(o.preview.image_size)==(256,256)
  assert o.preview.is_image_custom and not o.users_collection and o.name not in s.objects
  o['图像摘要']=hashlib.sha256(np.array(o.preview.image_pixels,dtype='i').tobytes()).hexdigest()
  digests[o.name]=o['图像摘要'];counts[r['group']]=counts.get(r['group'],0)+1
  txt.append(f"  {o.name}    /    {r['pivot']}    /    {r['height']:.2f} m    /    {r['faces']:,}    /    {m.name}")
 assert len(set(digests.values()))==len(digests)
 t=D.texts.new('04 · 花木母本');t.write('\n'.join(txt));t.use_fake_user=True;t.use_module=False;t.cursor_set(0,character=0)
 s['花木母本']='资产浏览器 > 当前文件，搜索“凌水”。48 款花木与校园共享网格。用法见文本 04 · 花木母本。'
 print('PLANT ASSETS',len(digests),counts,flush=True)
def verify(s):
 import bpy,numpy as np
 D=bpy.data
 seen=set();linked={o.data for o in s.objects if o.type=='MESH'}
 for o in s.objects:
  if o.get('母库'):
   linked.update(x.data for x in D.collections[o['母库']].objects)
 for r in checked():
  ob=D.objects[r['name']];m=D.meshes[r['mesh']]
  assert ob.asset_data and ob.use_fake_user and not ob.users_collection and ob.name not in s.objects
  assert ob.type=='MESH' and ob.data==m and m in linked and not ob.parent and ob.animation_data is None
  assert all(abs(x)<1e-7 for x in ob.location) and all(abs(x-1)<1e-7 for x in ob.scale)
  assert ob['放置基准']==r['pivot'] and abs(ob['母本高度（米）']-r['height'])<.001
  assert len(m.polygons)==r['faces'] and all(x.material for x in ob.material_slots)
  assert '凌水'in ob.asset_data.tags and r['group']in ob.asset_data.tags
  assert ob.preview.is_image_custom and tuple(ob.preview.image_size)==(256,256)
  pix=np.asarray(ob.preview.image_pixels,dtype='i')
  digest=hashlib.sha256(pix.tobytes()).hexdigest()
  assert ob['图像摘要']==digest and digest not in seen
  assert ((pix.view('uint8').reshape(-1,4))[:,:3].std())>6
  seen.add(digest)
 assert sum(o.asset_data is not None for o in D.objects)==len(seen)==48
 print('VERIFIED PLANT ASSETS',len(seen),flush=True)
 return len(seen)
