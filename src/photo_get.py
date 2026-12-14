import subprocess,re,sys,pathlib,urllib.parse,concurrent.futures,time
from pathlib import Path
base=Path('ref/photos')
def get(url,path):
 if path.exists() and path.stat().st_size>500:return True
 r=subprocess.run(['curl','--connect-timeout','8','--max-time','40','-sSfL',url,'-o',str(path)])
 return r.returncode==0
def page(loc):
 url=loc if loc.startswith('https://') else 'https://news.dlut.edu.cn/info/'+loc+'.htm'
 stem=url.split('/')[-1].split('.')[0]
 if '=' in url:stem=url.split('=')[-1]
 ht=base/(stem+'.html')
 if not get(url,ht):return []
 s=ht.read_text(errors='ignore')
 print(stem, re.findall('<title>(.*?)</title>',s),flush=True)
 links=re.findall('<img[^>]+?src="([^"]+)"',s,re.I)
 res=[]
 for i,src in enumerate(links):
  if src in links[:i]:continue
  if ('virtual_attach_file' in src or '__local/' in src) and not any(tag in src for tag in ('footer','logo','icon','share','erweima')):
   res.append((urllib.parse.urljoin(url,src.strip()),base/(str(stem)+'_'+str(i)+'.jpg')))
   print(res[-1],flush=True)
 return res
if __name__=='__main__':
 urls=[]
 for t in sys.argv[1:]:urls+=page(t)
 with concurrent.futures.ThreadPoolExecutor(3) as ex:
  for i in ex.map(lambda a:get(*a),urls):pass
