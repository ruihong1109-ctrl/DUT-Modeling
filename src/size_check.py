from valley import *
from shapely import make_valid
from shapely.ops import substring
wall0=at(box(-4.61,-1.16,4.61,1.39),-181.12,179.15,.694)
a=organic([(-179.56,170.24),(-177.08,164.9),(-170.19,164.16),(-163.64,161.42),(-157.26,165.21),(-151.55,168.26),(-151.64,174.62),(-151.84,184.62),(-155.27,188.33),(-165.2,185.96),(-172.04,182.09),(-177.3,175.23)])
c=organic([(-149.17,171.53),(-145.6,169.97),(-134.2,170.23),(-123.13,172.52),(-117.45,177.93),(-112.32,182.6),(-115.93,184.87),(-128.21,185.27),(-133.86,190.12),(-143.64,191.16),(-149.66,186.18)])
stairs=at(box(-43,-18,37,-.1),-87,201.74,.085)
white=at(box(-14.65,-2.405,14.65,2.405),-181.42,159.2,.237)
a=(a.intersection(box(-255,100,-152,195))-white.buffer(1)-wall0.buffer(3.42)-river.buffer(2.7)).buffer(-1.21).buffer(1.21)
c=(c.intersection(box(-149.85,140,-100,208))-stairs.buffer(1.23)).buffer(-1.46).buffer(1.46)
for p in [a,c]:
 print('area',p.area,'archdr',p.distance(archdeck),'run',p.distance(lakerun),'wall',p.distance(wall0),'river',p.distance(river),'white',p.distance(at(box(-14.65,-2.405,14.65,2.405),-181.42,159.2,.237)),'steps',p.distance(at(box(-43,-18,37,-.1),-87,201.74,.085)))
print('ponds',a.area+c.area,a.distance(c))
for r in [3,3.2,3.4,3.6,3.7,3.8,3.94]:
 target=(Polygon(lakerun.coords).buffer(0)-west_run.buffer(r))-Point(-77.1,17.3).buffer(4.65)
 plus=target.union(max(lake.geoms,key=lambda q:q.area)).buffer(1.23).buffer(-1.23).simplify(.17)
 print(r,plus.area-island.area,'run',plus.distance(west_run),'s0',plus.distance(Point(-77.1,17.3)))
