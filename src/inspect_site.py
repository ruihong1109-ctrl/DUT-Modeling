import sys,os
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
from site_data import *
def fmt(p):return ','.join('%.1f'%x for x in p)
def printsite():
 for k,p in sports.items():
  pts=list(p.minimum_rotated_rectangle.exterior.coords);lo,hi=p.bounds[:2],p.bounds[2:]
  co=p.centroid.coords[0]
  print(k,fmt(co),fmt([p.area]),'Z',round(elev(*co),2),[round(elev(*c),2)for c in pts[:4]],'dims',fmt([math.dist(p1,p2)for p1,p2 in zip(pts,pts[1:3])]))
 for k,(pg0,d)in bldg.items():
  c=pg0.centroid;pg1=max(parts(pg0),key=lambda g:g.area)
  corner=pg1.minimum_rotated_rectangle
  p=list(corner.exterior.coords);pairs=sorted([(math.dist(a,b),math.atan2(b[1]-a[1],b[0]-a[0])) for a,b in zip(p,p[1:])])
  nf=heights.get(d.get('name',''),{}).get('levels')
  a=(degrees(pairs[-1][1])+90)%180-90
  print('B',str(k).rjust(10),('%5.0f %5.0f %4.1f %4.0f %4.0f %6.1f'%(c.x,c.y,ground(k),pairs[-1][0],pairs[0][0],a)),d.get('building:levels','-').rjust(2),str(nf or '-').rjust(4),d.get('name','-'))
  for j,(pg2,dt)in bldg.items():
   if j<=k or not pg0.intersects(pg2):continue
   area=pg0.intersection(pg2).area
   if area>1:print('OVERLAP',k,d.get('name','-'),j,dt.get('name','-'),round(area))
 for k,(l,w,_)in roads.items():
  if l.intersects(waters)and l.intersection(waters).length>1.7:
   l0=l.intersection(waters); print('BRIDGE',k,w,'xy',fmt(l0.centroid.coords[0]),'len',round(l0.length),'z',round(elev(*l0.centroid.coords[0]),2))
 print('B-LDS',len(bldg),'water',[(round(g.area),round(g.length))for g in parts(waters)])
if __name__=='__main__':printsite()
