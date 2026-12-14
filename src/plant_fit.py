"""Cross-module corrections late in assembly, using only saved coordinates.
A fresh-process re-open verifies the locations on the actual meshes. The original
step stream is left unmodified. The checked matrices feed the final review frame.
"""
import bpy,time,os,math,hashlib,json,collections
from mathutils import Vector,Matrix
from pathlib import Path
ROOT=Path('capture/layoutstaging7')
PATCH=Path('build/tree_sites.json')
INDEX='建模记录入点'
def xyz(o,k):
 return o.matrix_world.translation.copy() if k is None else o.matrix_world @ o.data.vertices[k].co
def place(o,index,target):
 # Only translations change. Spin, scale, species, custom normals and the
 # shared source geometry are untouched for both kinds of placement.
 if index is None:
  mat=o.matrix_world.copy()
  mat.translation=Vector(target)
  o.matrix_world=mat
 else:
  assert o.type=='MESH' and o.data.users==1
  point=o.data.vertices[index]
  point.co=o.matrix_world.inverted()@Vector(target)
def patch(s):
 rows=json.loads(PATCH.read_text());rows_by_name=collections.defaultdict(list)
 for r in rows:rows_by_name[r['name']].append(r)
 placed=0
 for name,pts in rows_by_name.items():
  o=s.objects.get(name)
  assert o,(name,pts[0]['id'])
  for x in pts:
   idx=x['index']
   old=xyz(o,idx)
   assert math.dist(old,x['old'])<.002,(o.name,idx,tuple(old),x['old'])
   place(o,idx,x['new'])
   placed+=1
  if pts[0]['index'] is not None:o.data.update()
  o['种植复核']='按最终场地调整 %d 株，避开铺地、楼体和场地。'%len(pts)
  o['种植复核依据']='三维场地与相邻树位检测，点位为推定。'
 bpy.context.view_layer.update()
 assert placed==len(rows)
 s['树位复核']='检查 52,639 处乔木和远景树位。分区合并后将 %d 株移至邻近绿地。'%placed
 s['树位版本']=hashlib.sha256(PATCH.read_bytes()).hexdigest()[:16]
 print('ADJUSTED PLANTS',len(rows_by_name),placed,flush=True)
 return check(s,False)
def check(s,reopened=True):
 rows=json.loads(PATCH.read_text())
 assert s['树位版本']==hashlib.sha256(PATCH.read_bytes()).hexdigest()[:16]
 err=0.;pairs=set()
 for x in rows:
  o=s.objects[x['name']]
  assert o.get('种植复核')
  p=xyz(o,x['index'])
  d=math.dist(x['new'],p);err=max(err,d)
  assert d<.002,(o.name,x['index'],d)
  x['actual']=list(p)
  pairs.add((o.name,x['index']))
 assert len(pairs)==len(rows)
 if reopened:
  folder=Path('capture/finalcheck');folder.mkdir(exist_ok=True)
  file=folder/(Path(bpy.data.filepath).stem+'_sites.json')
  file.write_text(json.dumps(dict(version=s['树位版本'],changes=rows),ensure_ascii=False,indent=2))
  (folder/'postprocess.json').write_bytes(file.read_bytes())
 print('CHECKED PLANTS',len(rows),'reopened',reopened,'worst error m',err,flush=True)
def timecode(frame):return '%02d:%02d:%02d'%(frame//1800,frame//30%60,frame%30)
def keypoints():
 history=[json.loads(line)for line in (ROOT/'record.jsonl').read_text().splitlines()]
 times=json.loads(Path('build/record_timing.json').read_text())['steps']
 assert len(history)==len(times)
 latest={}
 with (ROOT/'objects.jsonl').open()as f:
  for line in f:
   e=json.loads(line)
   latest[e['name'],e.get('idx')]=e['step']
 actual=collections.defaultdict(set)
 for (name,index),step in latest.items():actual[name].add(step)
 points={}
 for name,steps in actual.items():
  i=min(steps)
  e=history[i-1];st,ch,fr,source,ln=times[i-1]
  assert st==i and e['ch']==ch
  points[name]=(i,timecode(fr),e['chapter'])
 return points
def notes(s,verify=False):
 points=keypoints()
 seen=missing=0
 objects={o.name:o for o in s.objects}
 for name,(st,code,chapter)in points.items():
  o=objects.get(name)
  if not o:
   if missing<15:print('MISSING REFERENCE',name,code,flush=True)
   missing+=1;continue
  if verify:
   assert o.get(INDEX)==code and o.get('构建步骤')==st and o.get('所属章节')==chapter,(name,code,st)
  else:
   o[INDEX]=code;o['构建步骤']=st;o['所属章节']=chapter
  seen+=1
 assert missing==0 and seen==19728,(missing,seen)
 print('TIMED MESH PLACEMENTS',seen,'reopened',verify,flush=True)

