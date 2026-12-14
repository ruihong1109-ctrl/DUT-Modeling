import os,sys
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
from kernel import *
rec.take('清空场景',6,True,True);palette()
from site_data import *
from craft import *
site_palette();pave_palette()
from bridge import *
lake_palette();base()
bridge();whitestone()
if os.getenv("LAKE"):
 from lakeside import *
 lakeside()
status();save('build/local.blend')
