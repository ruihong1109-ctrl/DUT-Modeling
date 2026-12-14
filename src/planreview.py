"""Read-only map and surface inspection without a Blender process.
Imports the geometry definitions, without desktop state or recorder. No Blender frames saved here.
Run from the repository root with the external Python environment.
"""
import sys,types,ast,math,os,json,random
from pathlib import Path
from collections import defaultdict
from math import *
from random import Random
import numpy as np
import shapely
from shapely import affinity
from shapely.geometry import Polygon,MultiPolygon,Point,LineString,box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely.prepared import prep
import mapbox_earcut as ear
from scipy import ndimage
from PIL import Image, ImageDraw
from geodata import *
def subset(file,terms):
 ast0=ast.parse(Path(file).read_text('utf-8'))
 ast0.body=[x for x in ast0.body if getattr(x,'name',None)in terms]
 return compile(ast0,file,'exec')
exec(subset('src/kernel.py',{'Frame','parts','lines','circle','mid','move2','tri','srgb','Mesh'}))
def site():
 # All paths and terrain interpolation from the exact site generator.
 a=types.ModuleType('plan')
 a.__dict__.update(globals())
 src='src/site_data.py'
 a.__file__=src
 ts=Path(src).read_text('utf-8').replace('from kernel import *','').replace('import triangle','')
 ts=ts[:ts.index('def create_ground(')]
 exec(compile(ts,src,'exec'),a.__dict__)
 return a
m=site()
def report(q,w=135,d=95):
 pg=box(-w*.5,-d*.5,w*.5,d*.5)
 outer=q.pg(pg)
 for k,(b,t)in m.bldg.items():
  if not b.intersects(outer):continue
  print(k,t.get('name'),round(m.ground(k),3),[round(u,2) for u in q.inv(*b.centroid.coords[0])])
 for k,(p,w,n)in m.roads.items():
  for line in lines(p.intersection(outer)):
   print(k,n,w, ' '.join('%.1f,%.1f'%q.inv(*xy)for xy in line.simplify(.5).coords))
def sample(q,u0,u1,du,v0,v1,dv):
 rx=np.arange(u0,u1+.00001,du);ry=np.arange(v0,v1+.00001,dv)
 print('v\\u   ',*['%6.2f'%p for p in rx])
 for v in ry:print('%6.2f'%v,*['%6.2f'%m.elev(*q.xy(u,v))for u in rx])
def geometry(keys):
 for k in keys:
  pg,t=m.bldg[k]
  c=pg.centroid
  x,y=c.coords[0]
  p=list(pg.minimum_rotated_rectangle.exterior.coords)
  dims=sorted([(math.dist(a,b),math.atan2(b[1]-a[1],b[0]-a[0])) for a,b in zip(p,p[1:])])
  a=(degrees(dims[-1][1])+90)%180-90
  q=Frame(x,y,m.ground(k),radians(a))
  g=max(parts(pg),key=lambda g:g.area)
  print(k,t.get('name',''), t.get('building:levels','?'),round(m.ground(k),3), 'origin %.3f %.3f a=%.5f w=%.3f d=%.3f'%(x,y,q.a,dims[-1][0],dims[0][0]))
  print(' '.join('%.2f,%.2f'%q.inv(*xy) for xy in g.exterior.coords))
if __name__=='__main__':geometry(sys.argv[1:])

