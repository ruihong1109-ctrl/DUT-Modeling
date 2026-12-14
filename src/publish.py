"""Stage one of the three deliverables. Exact digest and file-bound checks first."""
import sys,os,json,shutil,hashlib
from pathlib import Path
from mediaqa import fullsha,inspect
dest=Path('../outputs').resolve()
names={'scene':'01_凌水主校区_大连理工大学.blend','record':'02_从空场景开始_凌水建模记录.mp4','campus':'03_凌水流光_大连理工大学.mp4'}
def issue(tag,base='release2'):
 if tag=='scene':
  original=Path('build')/(base+'.blend')
  log=Path('log')/('verify_'+base+'.log')
  data=json.load(open('build/validate_release.json'))
  findings=json.load(open(Path('capture/finalcheck')/base/'final.pass.json'))
  assert data['polygons']==findings['final_faces']==findings['base_faces']+findings['added'] and data['frames']==5400
  assert findings['digest']==fullsha(Path('src/final_north.py')) 
  assert data['source']==original.name and fullsha(original)==data['sha256']
  assert data['entries']==len(findings['entries']) and len(data['guide'])==4 and data['assets']==48 and data['snippets']==1476
  assert data['stillscene']=='取景 · 校园静帧' and data['plan_scene']=='总图 · 正北俯视'
  note=log.read_text()
  assert 'VERIFIED STILL SCENE'in note and 'VERIFIED PLAN'in note
  assert 'NATIVE CAMERA KEYS 5400'in note and 'VERIFIED'in note and 'Blender quit'in note
  assert 'Error:' not in note and 'Traceback'not in note and base+'.blend' in note
  assert original.stat().st_mtime<log.stat().st_mtime
  digest=fullsha(original)
 else:
  original=Path('reel/masters')/(tag+'.mp4')
  data=json.load(open(Path('log')/('check_'+tag+'.json')))
  digest=data['digest']
  assert data['decode']['decoded']==(5400 if tag=='campus'else 67500)
  assert not data['decode']['errors'] and not data['decode']['pts_mismatches']
  if tag=='campus':
   assert data['decode']['duplicate_checksums']==0
   assert not any(x in range(6,5393)for x in data['decode']['black'])
  else:assert not any(x in range(4,67495)for x in data['decode']['black'])
  assert digest==fullsha(original) and data['bytes']==original.stat().st_size
 target=dest/names[tag]
 if target.exists():
  if fullsha(target)==digest:print('No change:',target.name,digest);return
  if not os.getenv('REVISION'):raise ValueError('Previous delivery differs. Issue a checked revision.')
 tmp=Path('build')/('approved_'+tag+original.suffix)
 shutil.copyfile(original,tmp)
 assert fullsha(tmp)==digest
 if tag!='scene':inspect(tmp,data['decode']['decoded'])
 if target.exists():
  own=[json.loads(row)for row in Path('log/publications.jsonl').read_text().splitlines() if row.strip()]
  record=next(z for z in reversed(own) if z['product']==tag)
  assert record['name']==target.name and record['sha256']==fullsha(target),'Modified since prior delivery.'
 tmp.replace(target)
 assert fullsha(target)==digest
 print('DELIVERED',target.name,target.stat().st_size,digest,flush=True)
 with open('log/publications.jsonl','a')as w:w.write(json.dumps(dict(product=tag,name=target.name,source=str(original),bytes=target.stat().st_size,sha256=digest),ensure_ascii=False)+'\n')
if __name__=='__main__':issue(*sys.argv[1:])
