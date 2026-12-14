import sys,os
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
from kernel import *
rec.take('清空默认场景，设定米制坐标',8,True,True)
palette()
from site_data import *
from craft import *
site_palette();pave_palette()
from axis import *
base()
main_building()
from libraries import *
bochuan()
lingxi()
from sport import *
arena()
track()
track(True)
from courts import *
courts()
from bridge import *
lake_palette()
bridge()
whitestone()
from lakeside import *
lakeside()
from facadekit import *
architectural_palette()
from haishan import *
haishan()
from culture import *
culture()
from theatre import *
theatre()
from haichuan import haichuan
haichuan()
status()
save('build/haichuan.blend')
