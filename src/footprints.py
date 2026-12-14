"""Reference tabulation. Only compare positions with an independent proof of construction."""
from research import *
Image.MAX_IMAGE_PIXELS=235000000
def get(key):
 u='https://www.dlhitech.gov.cn/news/view_'+key+'.html'
 root=Path('ref/city')
 doc=root/(key+'.html');f=root/(key+'.jpg')
 if not doc.exists():
  v=fetch(u,'html')
  if not v:return False
  doc.write_bytes(v.read_bytes())
 soup=BeautifulSoup(doc.read_bytes().decode("utf8","ignore"),'lxml')
 print(key,soup.title.text[:45],flush=True)
 pics=[]
 for t in soup.select("img[src]"):
  s=t.get("src")
  if '/resources/news/'not in s or s in pics:continue
  pics.append(s)
 if not pics:print('none',key);return
 link=urljoin(u,pics[0])
 if not link.startswith('https://www.dlhitech.gov.cn/resources/news/'):return
 if not f.exists():
  fail=subprocess.run(['curl','--proto','=https','-fLs','--max-time','59','--max-filesize','48700000','--connect-timeout','9',link,'-o',str(f)+'.part'])
  if fail.returncode:return print('unavailable',link)
  Path(str(f)+'.part').replace(f)
 im=Image.open(f)
 print(key,im.size,link,flush=True)
 im.draft('RGB',(1230,1100));im.thumbnail((1230,1100))
 im.convert('RGB').save('preview/plan'+key+'.jpg',quality=96)
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(2)as ex:list(ex.map(get,sys.argv[1:]))

