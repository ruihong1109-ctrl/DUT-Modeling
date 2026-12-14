"""Public read-only reference review. Store citations with the local reference contact sheets."""
from font_paths import font_path
import re,sys,os,hashlib,subprocess,concurrent.futures,json,time
from pathlib import Path
from urllib.parse import urljoin,urlparse,quote
from bs4 import BeautifulSoup
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES=False
cache=Path('ref/catalog');cache.mkdir(exist_ok=True)
def fetch(url,kind):
 if not url.startswith('https://'):return None
 if re.search(r'[^\x00-\x7F]',url):url=quote(url,safe=':/?&=%')
 slug=hashlib.sha256(url.encode()).hexdigest()[:22]+'.'+kind
 fn=cache/slug
 if fn.exists() and fn.stat().st_size>300: return fn
 host=urlparse(url).hostname or ''
 if (host.startswith(('127.','169.','10.','192.168.','localhost')) or ':'in host or '@'in url[:url.index('/',9)if '/'in url[9:]else len(url)]):return None
 result=subprocess.run(['curl','-fsL','--proto','=https','--connect-timeout','8','--max-time','29','--max-filesize','16000000',url,'-o',str(fn)+'.part'])
 if result.returncode!=0:return None
 try:
  Path(str(fn)+'.part').replace(fn)
  return fn
 except:return None
def parse(link):
 if link.get('url'):return [link['url']]
 link=link['ref']
 if not (urlparse(link).hostname or '').endswith('dlut.edu.cn')or '.pdf' in link or '/lymm' in link:return []
 f=fetch(link,'html')
 if not f:return []
 soup=BeautifulSoup(f.read_bytes().decode('utf8','ignore'),'lxml')
 imgs=soup.select('.v_news_content img,#vsb_content img,.swiper-lazy,article img')
 if not imgs:imgs=soup.select('img')
 results=[]
 for tag in imgs:
  rel=tag.get('orisrc')or tag.get('data-src')or tag.get('src','')
  u=urljoin(link,rel.strip())
  if not u.startswith('https://')or u in results or not re.search('(_vsl/|virtual_attach|__local/|uploads?/|images/[0-9])',u):continue
  if not (urlparse(u).hostname or '').endswith('dlut.edu.cn'):continue
  results.append(u)
 if len(results)>9:results=[results[i] for i in sorted(set([0,1,2,3,4,len(results)//2,len(results)-3,len(results)-2,len(results)-1]))]
 return results
def target(row):
 key,link,ref,idx=row
 f=fetch(link,'jpg')
 if not f:return None
 try:
  im=Image.open(f);w,h=im.size
  if w<285 or h<180 or w*h>44000000:return None
  im.thumbnail((305,187));im=im.convert('RGB')
  return dict(key=key,num=idx,source=ref,url=link,file=str(f),size=[w,h],digest=hashlib.md5(f.read_bytes()).hexdigest())
 except:return None
def review(roundname,arr):
 allrows=[];seen=set()
 with concurrent.futures.ThreadPoolExecutor(3)as ex:
  for key,data in arr.items():
   print(key,data['q'],flush=True)
   links=data['links'];srcs=ex.map(parse,links);n=0
   for ii,ss in enumerate(srcs):
    for u in ss:
     if u in seen:continue
     seen.add(u);allrows.append((key,u,links[ii].get('ref'),n));n+=1
 print('review',len(allrows),flush=True)
 rows=[];digests=set()
 with concurrent.futures.ThreadPoolExecutor(3) as ex:
  for it in ex.map(target,allrows):
   if it is None or it['digest'] in digests:continue
   digests.add(it['digest']);rows.append(it)
   if len(rows)%10==0:print('obtained',len(rows),flush=True)
 out=Path('ref/search')/(roundname+'.review.json')
 out.write_text(json.dumps(rows,ensure_ascii=False,indent=1))
 sheets(roundname,rows)
def sheets(name,rows):
 font=ImageFont.truetype(font_path('Supplemental/Arial.ttf'),14)
 for k in range(0,len(rows),30):
  sample=rows[k:k+30];big=Image.new('RGB',(1550,210*((len(sample)+4)//5)),'#242627');d=ImageDraw.Draw(big)
  for i,r in enumerate(sample):
   im=Image.open(r['file']);im.thumbnail((305,187));x=i%5*310;y=i//5*210
   big.paste(im,(x+(310-im.width)//2,y));d.text((x+7,y+187),str(i+k)+'   /   '+r['key'],font=font,fill='white')
  big.save(f'preview/{name}_{k//30}.jpg',quality=89)
 print(name,'valid',len(rows),flush=True)
if __name__=='__main__':
 for name in sys.argv[1:]:
  f=Path('ref/search')/(name+'.json')
  if f.exists():review(name,json.loads(f.read_text()))
