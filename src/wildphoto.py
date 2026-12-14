"""Public species photos from Commons for visual reference, not texture assets."""
from research import *
def wrap(top,sub,n,m=2,bias=None):
 url='https://commons.wikimedia.org/wiki/Category:'+sub
 f=fetch(url,'html')
 if not f:return None
 page=BeautifulSoup(f.read_bytes(),'lxml')
 links=[]
 for node in page.select('.gallerybox'):
  im=node.select_one('img')
  if not im:continue
  tn=node.select_one('.gallerytext a')['title']
  if bias and not re.search(bias,tn,re.I):continue
  s=im.get('src') or im.get('data-src')
  if s and '/thumb/' in s and re.search(r'\.jpe?g',s,re.I):
   s=s.replace('/thumb/','/').replace('https://thumb.wikimedia.org','https://upload.wikimedia.org').rsplit('/',1)[0]
   links.append({'url':s,'ref':'https://commons.wikimedia.org/wiki/File:'+s.rsplit('/',1)[1]})
 print(url,len(links),flush=True)
 return dict(q=url,links=links[::m][:n])
def make(topic,subsets):
 q={key:wrap(key,*subs) for key,subs in subsets.items()}
 q={k:v for k,v in q.items() if v}
 Path('ref/search/'+topic+'.json').write_text(json.dumps(q,ensure_ascii=False,indent=1))
 review(topic,q)
if __name__=='__main__':
 make('B10',{'Cygnus':('Cygnus_atratus_preening',5,2),'Crown':('Cygnus_atratus_(heads)',4,4),'Swan':('Quality_images_of_Cygnus_atratus',4,5),'Anas':('Quality_images_of_Anas_platyrhynchos',5,7)})

