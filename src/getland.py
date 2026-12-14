import json,pathlib,urllib.parse,subprocess,concurrent.futures,time,re
from pathlib import Path
from PIL import Image
refs=json.load(open('ref/images.json'))
def fetch(i):
 d=refs[i]; url=d['url']
 if not url.startswith('https://'):return
 p=Path('ref/land')/('L%03d.jpg'%i)
 if p.exists() and p.stat().st_size>1000:return
 if re.search(r'[^\x00-\x7F]',url):url=urllib.parse.quote(url,safe=':/?&=%')
 for _ in range(2):
  r=subprocess.run(['curl','-fLs','--max-time','50','--connect-timeout','10','--max-filesize','18000000',url,'-o',str(p)])
  if r.returncode==0:
   try:
    f=Image.open(p); f.verify()
    print(i,f.size,flush=True);return
   except:pass
 print(i,'unavailable',flush=True)
with concurrent.futures.ThreadPoolExecutor(4) as ex:
 for _ in ex.map(fetch,range(len(refs))):pass
