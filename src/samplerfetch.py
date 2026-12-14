"""Fetch selected CC0 single-note samples from the publisher's source archives."""
import sys,hashlib,re,json,os,time,subprocess,concurrent.futures
from urllib.parse import quote
from pathlib import Path
ROOT=Path('ref/sounds')
def midi(key):
 m=re.fullmatch('([A-G])([#b]?)(-?[0-9])',key)
 return 12*(int(m[3])+1)+dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[m[1]]+{'':0,'#':1,'b':-1}[m[2]]
def catalog():
 for repo in ('VCSL','VSCO-2-CE'):
  a=json.load(open(ROOT/(repo+'.json')))
  for x in a['tree']:
   path=x['path'];name=path.split('/')[-1]
   if not name.endswith('.wav'):continue
   hit=re.search(r'_([A-G]#?-?\d)(?:_|\.wav)',name)
   note=midi(hit[1])if hit else None
   m=re.search(r'_v[l]?(\d+)',name)
   v=int(m[1]) if m else 0
   inst=None
   if 'Steinway B/Sus/' in path and ((v==2 and 24<=note<=84)or(v==3 and 42<=note<=76 and note%4==0)):inst='piano'
   elif 'Concert Harp/' in path and '_mf' in name and 36<=note<=87:inst='harp'
   elif 'Cello Section/susvib/' in path and v==1:inst='cello'
   elif 'Viola Section/susvib/' in path and v==1:inst='viola'
   elif 'Violin Section/susVib/' in path and (v==1 or v==2 and 57<=note<=72):inst='violin'
   elif 'Violin Section/Spic/'in path and '_rr1' in name and v==1:inst='short'
   elif 'Cello Section/pizzT/'in path and '_RR1' in name and v==1:inst='pluck'
   elif 'Viola Section/pizz/'in path and '_rr1' in name and v==1:inst='pizz'
   elif 'F Horn/sus/'in path and v==1:inst='horn'
   elif 'Flute/susNV/'in path and v in [1,2] and 52<=note<=74:inst='flute'
   elif 'Flute/susvib/'in path and v==1 and 51<=note<=79:inst='vib'
   elif 'Percussion/Glock/'in path:inst='bell'
   elif 'Suspended Cymbal 2/'in path and re.search(r'(roll_(mp|pp)1|hit_(mp|pp)1)\.wav',name):inst='cymbal'
   elif 'Bass Drum 1/'in path and v in (2,3) and 'rr1' in name:inst='drum'
   if inst:
    url='https://raw.githubusercontent.com/sgossner/'+repo+'/'+a['sha']+'/'+quote(path)
    file=ROOT/inst/name
    yield dict(name=name,path=path,url=url,file=str(file),size=x['size'],sha=x['sha'],inst=inst,note=note,layer=v,repo=repo)
def get(d):
 f=Path(d['file']);f.parent.mkdir(exist_ok=True)
 if f.exists() and f.stat().st_size==d['size']:return True
 tmp=f.with_suffix('.down')
 for _ in range(2):
  command=['curl','--proto','=https','--location','--connect-timeout','8','--max-time','56','--max-filesize',str(d['size']+1024),'-fsS',d['url'],'-o',str(tmp)]
  r=subprocess.run(command,capture_output=True)
  if r.returncode==0 and tmp.stat().st_size==d['size']:
   raw=tmp.read_bytes()
   if hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==d['sha'] and raw[:4] in (b'RIFF',b'RF64'):
    tmp.rename(f);return True
 print('SKIP',d['name'],r.returncode,r.stderr[:78],flush=True)
 if tmp.exists():tmp.unlink()
 return False
if __name__=='__main__':
 from collections import Counter
 index=list(catalog())
 (ROOT/'voices.json').write_text(json.dumps(index,indent=1))
 print('NOTES',len(index),round(sum(d['size'] for d in index)/1e6,1),'MB',Counter(x['inst']for x in index),flush=True)
 if len(sys.argv)>1 and sys.argv[1]=='list':sys.exit()
 if len(sys.argv)>1:index=[x for x in index if x['inst']in sys.argv[1:]]
 t=time.time();ok=0
 with concurrent.futures.ThreadPoolExecutor(max_workers=4)as pool:
  for j,status in enumerate(pool.map(get,index)):
   ok+=int(status)
   if j%10==0:print('VOICE',j+1,ok,len(index),round(time.time()-t,2),'s',flush=True)
 print('VERIFIED',ok,'of',len(index),round(time.time()-t,2),flush=True)

