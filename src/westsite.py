"""Residential precinct, western edge of the Lingshui campus.
Layouts based on the public plans. Registration to the street diagram is
approximate. Phase III is constructed by buildingworks.py using the photographed stage.
I https://www.dlhitech.gov.cn/news/view_73316.html
II https://www.dlhitech.gov.cn/news/view_76370.html
III https://www.dlhitech.gov.cn/news/view_76313.html
approved III https://www.dlhitech.gov.cn/news/view_77134.html
"""
from shapely.geometry import box,Polygon,LineString
from shapely.ops import unary_union
from shapely import affinity
from math import cos,sin,pi
from collections import OrderedDict
a=-.238
def xy(u,v):
 return (-760+cos(a)*u-sin(a)*v,300+sin(a)*u+cos(a)*v)
def place(g):return affinity.translate(affinity.rotate(g,a,(0.,0.),use_radians=True),-760.,300.)
sites=OrderedDict()
I='https://www.dlhitech.gov.cn/news/view_73316.html'
II='https://www.dlhitech.gov.cn/news/view_76370.html'
III='https://www.dlhitech.gov.cn/news/view_77134.html'
origin=[-143,381]
def add(key,label,p,n,typ='dormnew',src=I):
 sites['WD'+key]=(label,place(p),n,typ,src)
def block(x,y,rev=False,phase=0):
 w=19.72 if not phase else 18.75
 d=51.67 if not phase else 54.135
 foot=35.122 if not phase else 32.379
 tail=15.55 if not phase else 14.864
 p=box(-w/2,-d/2,w/2,d/2).union(box(-w/2,d/2-tail,foot-w/2,d/2))
 p=p.union(box(2.23,d/2-3.17,foot-w/2-1.211,d/2+1.512))
 p=p.union(box(10.,d/2-tail-1.382,foot-w/2-1.973,d/2-tail+.293))
 p=p.union(box(-w/2-.648,-d/2,-w/2+2.13,-d/2+8.01))
 if rev:p=affinity.scale(p,-1,-1,origin=(0,0))
 return affinity.translate(p,x,y)
for i,(code,x,y,n) in enumerate([('A1',4.529,683.22,13),('A2',57.45,682.61,13),('B1',-80.99,605.214,13),('B2',-26.833,605.56,7),('C1',-79.778,521.356,13),('C2',-25.959,521.465,7)]):
 add('%02d'%i,'西部生活区 · 一期 宿舍'+code,block(x,y,bool(i%2)),n)
add('06','西部生活区 · 一期 开关站 E1',box(-42.58,664.7,-27.34,687.1),1,'utility')
add('07','西部生活区 · 一期 垃圾房 E2',box(-45.715,695.19,-29.36,704.9),1,'utility')
add('11','西部生活区 · 一期 食堂 D',box(-105.92,422.17,-32.521,468.312),4,'dining')
F=unary_union([box(20.613,556.123,40.653,617.965),box(20.613,556.123,95.764,571.633),box(64.21,556.123,75.247,573.69),box(75.247,556.123,95.764,608.542),box(38.121,601.84,53.663,620.113)])
G=unary_union([box(13.68,435.617,103.91,479.16),box(15.12,470.21,82.176,484.394)])
add('12','西部生活区 · 二期 宿舍 F',F,13,'dormnew',II)
add('13','西部生活区 · 二期 风雨操场 G',G,3,'arena',II)
for i,(code,x,y,n) in enumerate([('J1',143.1,550.1,10),('J2',207.8,550.1,13),('K',268.88,550.1,11),('L1',143.1,460.13,12),('L2',194.74,460.13,14),('M',265.17,460.13,13)]):
 add(code,'西部生活区 · 三期 宿舍'+code,block(x,y,i in (1,2,4,5),1),n,'structure',III)
plots=place(Polygon([(-146,378),(-146,566),(-137,622),(-103,680),(-44,731),(58,782),(111,723),(123,643),(156,613),(296,613),(296,401),(16,402)]))
lines0=[
 ([(-156,390),(-108,391),(-56,396),(-5,406),(117,409),(295,411),(323,409),(346,371)],7.24),
 ([(-127,391),(-126,562),(-118,605),(-100,644),(-74,672),(-57,704),(-17,724),(54,727),(76,713),(82,696),(82,640)],6.381),
 ([(-126,481),(-90,481),(-5,481)],4.741),
 ([(-123,565),(-5,565)],4.741),
 ([(-104,642),(-5,642),(87,638),(111,639)],6.711),
 ([(-5,405),(-5,644)],5.52),
 ([(6,408),(6,618),(17,629),(97,629),(108,612),(108,422),(97,411)],5.66),
 ([(6,491),(108,491)],4.328), ([(6,544),(108,544)],4.382),
 ([(8,420),(110,420),(292,420),(293,583),(282,591),(169,592),(144,606),(119,641),(107,707),(91,737),(58,771)],6.063),
 ([(116,411),(116,649)],6.084), ([(116,505),(291,505)],5.02),
 ([(117,641),(142,600),(167,592)],4.31),
 ([(226,420),(228,498)],3.71), ([(240,511),(240,589)],3.95),
 ([(-151,582),(-139,649),(-100,705),(-29,756),(29,779),(68,788),(122,785),(214,782)],7.386),
 ([(-120,410),(-5,412)],4.312),([(-28,714),(-28,719),(75,719)],3.638)]
def roads():
 return [([xy(x,y)for x,y in p],w)for p,w in lines0]

