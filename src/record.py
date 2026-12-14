"""Project source history used to show the script changes alongside the captured Blender view."""
import time,pathlib,json,hashlib,datetime,shutil
from pathlib import Path
logdir=Path('capture/source')
logdir.mkdir(parents=True,exist_ok=True)
last={}
while not Path('capture/stop').exists():
 for f in sorted(Path('src').glob('*')):
  if not f.is_file() or f.suffix not in ('.py','.json','.txt','.cpp','.swift','.metal','.sh'): continue
  raw=f.read_bytes(); key=hashlib.sha256(raw).hexdigest()
  if last.get(f.name)==key: continue
  last[f.name]=key
  name=f'{f.stem}_{key[:10]}{f.suffix}'
  (logdir/name).write_bytes(raw)
  with open(logdir/'history.jsonl','a') as out:
   out.write(json.dumps(dict(file=f.name,revision=name,bytes=len(raw),time=datetime.datetime.fromtimestamp(f.stat().st_mtime).isoformat(),lines=raw.count(b'\n')))+'\n')
 time.sleep(1.5)
