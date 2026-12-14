import xml.etree.ElementTree as ET, math, json, collections
t=ET.parse('ref/geo.osm')
def tags(o):return {k.get('k'):k.get('v') for k in o.findall('tag')}
def pos(n):return float(n.get('lon')),float(n.get('lat'))
ns={n.get('id'):pos(n) for n in t.findall('node')}
ws={w.get('id'):([ns[x.get('ref')] for x in w.findall('nd')],tags(w)) for w in t.findall('way')}
for n in t.findall('relation'):
 if '理工' in tags(n).get('name',''):
  print('REL',n.get('id'),tags(n),[(k.get('ref'),k.get('role'))for k in n.findall('member')][:24])
for k,(p,d) in ws.items():
 if '理工大学' in d.get('name','') or d.get('amenity')=='university' or d.get('name','') in ['伯川图书馆','主楼','令希图书馆','图书馆','综合教学楼']:
  print(k,d.get('name',''),len(p),list(map(min,zip(*p))),list(map(max,zip(*p))))
for x in [121.52,121.53]:
 for y in [38.87,38.88]:
  print(x,y,tuple((x+180)/360*2**z for z in (12,13,14)),tuple((1-math.asinh(math.tan(math.radians(y)))/math.pi)/2*2**z for z in (12,13,14)))
print('named buildings',[(d.get('name'))for p,d in ws.values() if 'building' in d and 'name' in d][:260])
