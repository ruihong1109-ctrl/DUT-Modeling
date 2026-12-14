import sys,json
from pathlib import Path
from PIL import Image
import hashlib
from bs4 import BeautifulSoup
def show(key,n):
 data=json.load(open('ref/search/'+key+'.review.json'))[int(n)]
 im=Image.open(data['file']);im.thumbnail((1320,845));im.convert('RGB').save(f'preview/{key}_{n}_z.jpg',quality=94)
 print(n,data['size'],data['source'])
def getlinks(key,ns):
 data=json.load(open('ref/search/'+key+'.json'))
 for q in ns:
  a,b=q.split('.');r=data[key+'_'+a.zfill(2)]['links'][int(b)-1]['ref']
  if not r:continue
  slug=hashlib.sha256(r.encode()).hexdigest()[:22]+'.html'
  f=Path('ref/catalog')/slug
  print(q,r,end=' ')
  if f.exists():
   soup=BeautifulSoup(f.read_bytes().decode('utf8','ignore'),'lxml')
   body=soup.select_one('.v_news_content,#vsb_content,article')
   print(' '.join(body.stripped_strings)[:1800] if body else soup.title.text.strip())
  else:print('---')
if __name__=='__main__':
 if '.'in sys.argv[2]:getlinks(sys.argv[1],sys.argv[2:])
 else:
  for n in sys.argv[2:]:show(sys.argv[1],n)
