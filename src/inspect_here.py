from trellis import *
from haihan import p
print('west side Haihan polygon',[(round(x-2.51,1),round(y+205.31,1)) for x,y in p.exterior.coords if x<-27.])
print('screen terrain')
for t in (611.2,617.5,622.,627.,631.77,638,644,647,653,657.,663.8,666.7,668.3,669.,670.17,671.,672.5,673.3,674.4,675.5):
 x,y=atroad(t,7.79)
 print(t,'%.3f %.3f %.3f'%(x,y,section(R,t)[2]),'%.2f'%elev(x,y),'WS',*[('W' if walkpg.intersects(Point(*atroad(t,d)))else '.')+('R' if roadpg.intersects(Point(*atroad(t,d)))else '.')+('B' if bunion.intersects(Point(*atroad(t,d))) else '.') for d in (6.11,7.231,8.1,10.73,11.23,13.6)])

