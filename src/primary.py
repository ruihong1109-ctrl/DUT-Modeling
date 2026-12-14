"""Inspect isolated official article references and their image list using cached, read-only requests."""
from research import *
def paths(key,arg):
 links=json.load(open('ref/search/'+key+'.json'))
 q,l=arg.split('.')
 return links[key+'_'+q.zfill(2)]['links'][int(l)-1]['ref']
def gather(key,arg):
 url=paths(key,arg)
 f=fetch(url,'html')
 if not f:
  print('No page',url);return []
 x=f.read_bytes().decode('utf8','replace')
 doc=BeautifulSoup(x,'lxml')
 name=doc.title.text if doc.title else ''
 print(f,url,name,len(x))
 sites=[]
 for tag in doc.select('img,source,picture'):
  vals=[tag.get(k)for k in ['data-src','data-original','data-srcset','src','srcset','data-lazy-src']if tag.get(k)]
  if not vals:continue
  u=vals[0].strip().split(' ')[0]
  if u.startswith('data:'):continue
  u=urljoin(url,u)
  if u not in sites:sites.append(u)
 print('IMAGES',len(sites));print('\n'.join(str(j)+' '+s[:218]for j,s in enumerate(sites[:80])))
 for p in doc(['script','style','nav','footer','header']):p.decompose()
 print(' '.join(doc.stripped_strings)[:1250])
 return sites
if __name__=='__main__':
 key=sys.argv[1]
 for arg in sys.argv[2:]:
  sl=gather(key,arg)
  if sl:Path('ref/search/'+key+'_'+arg+'.links').write_text('\n'.join(sl))

