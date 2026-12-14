import xml.etree.ElementTree as ET,math,json,collections
from pathlib import Path
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
from shapely import make_valid
X0,Y0=121.520,38.881
upsilon=86760.30;nu=111017.60
def XY(x,y):return ((x-X0)*upsilon,(y-Y0)*nu)
def LL(x,y):return (x/upsilon+X0,y/nu+Y0)
def tags(o):return {k.get('k'):k.get('v') for k in o.findall('tag')}
def parse():
 ns={};pts={};ws={};rs={}
 for file in ('ref/west.osm','ref/geo.osm'):
  t=ET.parse(file)
  for n in t.findall('node'):
   k=n.get('id')
   ns[k]=XY(float(n.get('lon')),float(n.get('lat')))
   if tags(n):pts[k]=(ns[k],tags(n))
  for n in t.findall('way'):
   ws[n.get('id')]=([ns[x.get('ref')] for x in n.findall('nd')],tags(n))
  for n in t.findall('relation'):
   rs[n.get('id')]=([(x.get('ref'),x.get('role')) for x in n.findall('member') if x.get('type')=='way'],tags(n))
 return pts,ws,rs
def pg(p):
 if len(p)<3:return Polygon()
 x=Polygon(p)
 if not x.is_valid:x=x.buffer(0)
 return x
pts,ws,rs=parse()
camp=pg(ws['443031231'][0]);extent=camp.buffer(400)
build={k:(pg(p),d) for k,(p,d) in ws.items() if 'building'in d and len(p)>=4 and extent.contains(pg(p).representative_point())}
for key,(refs,d) in rs.items():
 if 'building' in d and all(i in ws for i,r in refs):
  out=unary_union([pg(ws[i][0]) for i,r in refs if r=='outer'])
  inn=unary_union([pg(ws[i][0]) for i,r in refs if r=='inner'])
  b=out-inn
  if not b.is_empty and extent.contains(b.representative_point()):build['R'+key]=(b,d)
inside={k:(p,d) for k,(p,d) in build.items() if camp.covers(p.representative_point())}
if __name__=='__main__':
 print('CAMPUS',camp.bounds,camp.area,'buildings',len(inside),len(build))
 print('RELATED',[(k,m[1].get('name')) for k,m in ws.items() if k in ['1422510304','1422474847','1422474848','232559719']])
 print('relations',[(k,str(d)[:80],len(a))for k,(a,d) in rs.items() if 'building'in d and any(i in ws and camp.contains(Point(ws[i][0][0])) for i,r in a)])
 fmt=lambda p: '%4d %4d'% (round(p.x),round(p.y))
 for i,(k,(p,d)) in enumerate(sorted(inside.items(),key=lambda m:-m[1][0].centroid.y)):
  print('%3d %12s'%(i,k),fmt(p.centroid),'%3dx%3d %6d %2s %-12s'%(round(p.bounds[2]-p.bounds[0]),round(p.bounds[3]-p.bounds[1]),p.area,d.get('building:levels',''),d.get('building')),d.get('name',''))
 print('EXTRAS')
 for k,(p,d) in build.items():
  if k not in inside and (any(s in d.get('name','')for s in ('知','大工','大连理工','海山','北山','博留','东山'))):print(k,fmt(p.centroid),d.get('name'))
 print('POINTS')
 for k,(p,d) in pts.items():
  if ('name'in d or 'artwork_type' in d) and camp.buffer(6).contains(Point(p)): print(fmt(Point(p)),d.get('name'),d.get('tourism',''))
 print('FEATURES')
 for k,(p,d) in ws.items():
  if not p or 'building'in d or not camp.buffer(10).contains(Point(p[0])):continue
  if 'highway' in d and not 'bridge'in d:continue
  if not d:continue
  print(k,fmt(LineString(p).centroid),{i:v for i,v in d.items() if not ':'in i and i not in ('source','surface','lit')})
 print('ROADS',collections.Counter(d.get('highway')for p,d in ws.values() if 'highway'in d and camp.intersects(LineString(p))))
