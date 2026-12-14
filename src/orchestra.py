"""Build and record the Lingshui campus. Standalone region testing in blocktest.py."""
import os,sys,importlib,time,resource,gc
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
from kernel import *
import site_data as sd
import architecture as ac
import urban
from bridge import lake_palette
from facadekit import architectural_palette
from craft import site_palette,pave_palette
from segments import regions
def collect_ids():return set(urban.loaded)|set(ac.identified)
def gather():
 rec.take('从空场景建立米制坐标系，以正北为 Y 轴',7,True,True)
 palette();site_palette();pave_palette();lake_palette();architectural_palette()
 sd.base()
 report=[]
 for i,(name,tasks)in enumerate(regions):
  origin=collect_ids()
  for item in tasks.split():
   before=collect_ids();count0=len(s.objects);face0=rec.facecount;first=rec.n
   nm,op=item.split(':')if ':'in item else (item,item)
   print('IMPORT',item,rec.n,flush=True)
   t0=time.perf_counter()
   getattr(importlib.import_module(nm),op)()
   report.append({'sector':name,'module':item,'lo':first+1,'hi':rec.n,'new':len(s.objects)-count0,'faces':rec.facecount-face0,'keys':sorted(list(collect_ids()-before))})
   print('ASSEMBLY',item,len(s.objects),rec.facecount,report[-1]['keys'],round(time.perf_counter()-t0,3),'s',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1048576,1),'MB',flush=True)
  gc.collect()
  print('PHASE',name,len(collect_ids()&set(sd.bldg)),len(s.objects),rec.n,flush=True)
  if rec.enabled:(rec.d/'assembly.json').write_text(json.dumps(report,ensure_ascii=False,indent=1))
 return report
def marks():
 keys=collect_ids()
 print('INVENTORY',len(keys&set(sd.bldg)),len(keys-set(sd.bldg)),'OF',len(sd.bldg),flush=True)
 free=[(k,d.get('name'),int(p.area),*map(round,p.centroid.coords[0]))for k,(p,d)in sd.bldg.items()if k not in keys]
 if rec.enabled:(rec.d/'free.json').write_text(json.dumps(free,ensure_ascii=False))
 print('REMNANT',len(free),flush=True)
 return [k for k,*r in free]
def flush():
 if rec.stream:
  rec.chapter('凌水主校区','LINGSHUI',(-117,48,14),2487,48,-87,41,6,.21)
  rec.flush_archive=True
  rec.take('从上方复核校园两条轴线，记录最终的网格和实例变换',8,True,True)
 status()
if __name__=='__main__':
 gather();marks();flush()

