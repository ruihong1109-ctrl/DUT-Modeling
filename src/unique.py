import json,sys
from pathlib import Path
from research import sheets
keys=set()
for nm in sys.argv[2:]:
 for t in json.loads(Path('ref/search/'+nm+'.review.json').read_text()):keys.add(t['digest'])
d=json.loads(Path('ref/search/'+sys.argv[1]+'.review.json').read_text())
rows=[]
for i,r in enumerate(d):
 if r['digest'] in keys:continue
 r['key']=sys.argv[1]+' #'+str(i);rows.append(r)
sheets(sys.argv[1]+'new',rows)
