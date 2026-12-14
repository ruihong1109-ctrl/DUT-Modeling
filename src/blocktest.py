"""Local inspection of a subset of the shared scene, e.g. REGION='haishan:haishan art:arts'."""
import os,sys,importlib
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
from kernel import *
rec.take('初始化米制场景',4,True,True);palette()
from site_data import *
from bridge import *
from facadekit import *
site_palette();pave_palette();lake_palette();architectural_palette()
if not os.getenv('NOBASE'):base()
for item in os.getenv('REGION','haishan').split():
 nm,op=item.split(':') if ':'in item else (item,item)
 getattr(importlib.import_module(nm),op)()
if rec.stream:
 rec.flush_archive=True
 rec.take('复核当前分区的地面和立面，记录可编辑物件',8,True,True)
status()
if not os.getenv('NOSAVE'):save('build/'+os.getenv('SAVEAS','section')+'.blend')

