"""Status review. The district sheets supply outlines only. Use November photographs
and the progress log for built storeys, cladding, and visible stages of works.
Only the Lingshui sites are modelled. All horizontal registrations are approximate.
"""
from shapely.geometry import box,Polygon,LineString
from shapely.ops import unary_union
from shapely.affinity import rotate,translate
import westsite as west
import math
progress='https://jjc.dlut.edu.cn/info/1085/4757.htm'
observed='2026年11月校方进度简报'
more='https://jjc.dlut.edu.cn/info/1018/4707.htm'
def source(n):return 'https://www.dlhitech.gov.cn/news/view_'+str(n)+'.html'
# Section data: key, origin, rotation, local footprint, storeys, storey height.
# The ground level is received from the grade of the individual pad.
sites={}
wings={}
def group(k,title,x,y,a,ref,blocks,tag):
 def at(p):return translate(rotate(p,a,origin=(0.,0.),use_radians=True),x,y)
 p=at(unary_union([p for p,n,h in blocks]).buffer(0))
 sites[k]=(title,p,max(n for p,n,h in blocks),tag,source(ref));wings[k]=x,y,a,blocks
c1=unary_union([box(0.,40.9,60.5,60.5),box(41.1,0.,60.5,41.4),box(8.4,0.,41.25,18.6)])
c2=unary_union([box(-17.93,0,1.47,26.4),box(.82,1.13,8.4,9.22)])
group('AMN','应用数学中心 · 北塔',620.27,-309.496,.004,77137,[(c1,5,4.371),(c2,2,4.371)],'structure')
c3=box(-17.6,-25.,17.6,25.)-box(-3.38,-13.716,3.38,10.183)-box(11.75,-18.12,18.,-15.317)
group('AMS','应用数学中心 · 南塔',617.263,-342.348,.004,77137,[(c3,4,4.39)],'structure')
ed=Polygon([(-35.9,-14.85),(27.7,-14.85),(27.7,-10.1),(34.1,-10.1),(34.1,-5.7),(35.9,-5.7),(35.9,14.85),(-24.7,14.85),(-24.7,6.1),(-35.9,6.1)])
group('MFG','先进成型多学科交叉中心',767.124,-215.316,.012,77136,[(ed,3,5.741)],'structure')
group('ATI','先进技术创新平台',*west.xy(237.546,-219.16),west.a,77138,[(box(-46.8,-40.7,46.8,-15.3),8,4.683),(box(-46.8,15.3,46.8,40.7),8,4.683),(box(-46.8,-15.3,46.8,15.3),2,5.83)],'structure')
group('WDH','西部生活区 · 二期 食堂 H',*west.xy(247.584,-296.254),west.a,76370,[(box(-32.761,-24.446,32.761,24.446)-box(-33.,16.092,-16.777,25.58)-box(25.936,-25.23,33.,-19.33),3,5.214)],'dining')
dorms=('WDJ1','WDJ2','WDK','WDL1','WDL2','WDM')
updates=(*dorms,'ATI','MFG','AMN','AMS')
closedkeys={'R2898296'} # former training-centre polygon overlaps both new math towers
def anchors():
 for k in dorms:
  name,g0,n,sty,src=west.sites[k]
  x,y=g0.centroid.coords[0]
  p=rotate(translate(g0,-x,-y),-west.a,origin=(0.,0.),use_radians=True)
  wings[k]=x,y,west.a,[(p,n,3.544)]
anchors()
def touch(pg):
 return pg.buffer(4.763,join_style='mitre')
areas={
 '宿舍三期':west.place(box(119.688,425.296,288.81,583.524)),
 '数学中心':Polygon([(587.7,-372.4),(657.8,-373.4),(680.481,-357.1),(681.331,-329.5),(684.572,-309.55),(685.631,-294.37),(700.442,-238.48),(587.2,-238.53)]),
 '先进技术':west.place(box(180.781,-265.03,296.18,-173.6)),
 '交叉中心':Polygon([(725.,-236.4),(790.08,-236.4),(805.17,-225.01),(805.18,-194.51),(740.,-194.51),(726.35,-211.624)])}
works=unary_union(list(areas.values()))
def extra_roads():
 p=west.xy
 return [([p(157,-267.9),p(267,-267.9),p(306,-267.9),p(319,-253)],4.861),
         ([p(8,-303),p(67,-304.),p(92,-311.),p(104,-326.9),p(319,-326.9),p(331,-322.9)],5.34),
         ([p(93,-311),p(127,-313.),p(173,-313.),p(174,-267.9),p(174,-176.267)],5.31),
         ([p(305.3,-327),p(305.3,-212.),p(302,-179.167)],5.88),
         ([(575.271,-383.52),(574.526,-353.01),(575.4,-231.2),(584.691,-198.5)],5.742),
         ([(575.594,-228.94),(633.785,-228.84),(668.721,-228.796),(705.167,-229.4),(716.,-232.)],5.13),
         ([(714.31,-263.731),(718.406,-246.218),(720.275,-211.618),(740.886,-180.22),(750.939,-157.279)],4.76)]

