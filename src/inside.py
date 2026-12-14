"""Lighting lock for the self-contained indoor sequences."""
import sys,os
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
from kernel import *
from site_data import *
from bridge import lake_palette
from facadekit import *
from culture import culture_palette
from theatre import theatre
import haichuan as hcmod
from hcadmin import admin
from hcteach import teach,seminar
from hclabs import hclabsbuild
palette();site_palette();pave_palette();lake_palette();architectural_palette()
culture_palette();theatre()
hcmod.octtest();admin();teach();seminar();hclabsbuild()
status()
save('build/inside.blend')

