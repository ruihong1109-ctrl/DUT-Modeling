"""Plan controls for the river, lake, boardwalk and planted edges.
Local coordinates in metres; the positions of unsurveyed landscape features are inferred from photographs."""
from geodata import *
from shapely import affinity,segmentize
from shapely.ops import substring
from scipy.interpolate import CubicSpline
import numpy as np
from math import pi,sin,cos,atan2,hypot
def curve(points,res=.44,closed=False):
 pp=np.asarray(points)
 if closed:pp=np.vstack([pp,pp[0]])
 dd=np.append(0,np.cumsum(np.linalg.norm(np.diff(pp,axis=0),axis=1)))
 cs=CubicSpline(dd,pp,axis=0,bc_type='periodic' if closed else 'natural')
 return LineString(cs(np.linspace(0,dd[-1],max(4,round(dd[-1]/res)+1))))
def organic(points,res=.6):
 return Polygon(curve(points,res,True).coords).buffer(0)
def section(line,s):
 l=line.length
 a=line.interpolate(max(0,s-.064));b=line.interpolate(min(l,s+.064));c=line.interpolate(s)
 t=atan2(b.y-a.y,b.x-a.x)
 return c.x,c.y,t
def offset(line,s,x):
 a,b,t=section(line,s);return (a-sin(t)*x,b+cos(t)*x)
def at(p,x,y,theta):
 return affinity.translate(affinity.rotate(p,theta,(0,0),use_radians=True),x,y)
def dilated(g,z):
 return g.buffer(z,quad_segs=6).buffer(-z,quad_segs=6).buffer(-z*.23,quad_segs=3).buffer(z*.23,quad_segs=3).buffer(0)
bridge_origin=(-199.45,189.01)
bridge_yaw=atan2(22.5,84.5)
def archbox(x,y,u,v):return at(box(x,y,u,v),*bridge_origin,bridge_yaw)
# Survey corridor, east to west elevations rationalised against the deck.
xiuyuan=LineString([(-369.6,176.9),(-316.9,167.7),(-253.6,174.6),(-155.16,200.79),(-129.8,215.7),(-93.3,224.5),(-58.17,225.57),(-34.48722,227.72)])
def xgrade(x,y):
 u=(x-bridge_origin[0])*cos(bridge_yaw)+(y-bridge_origin[1])*sin(bridge_yaw)
 return np.interp(u,[-169.,-115.,-91.,-73.,-59.,-48.,-35.,35.,46.,57.,74.,92.,108.,129.,146.,155.,171.],[15.11,13.735,13.172,12.357,11.481,10.942,10.706,10.706,10.554,10.268,9.789,9.322,8.903,8.381,8.17,8.153,8.224])
xgradepath=(xiuyuan.buffer(7.28,cap_style=2,join_style=2)-archbox(-33.94,-18.,33.94,18.))&archbox(-150,-28.,160.,32.)
xgradepath=xgradepath-(archbox(79,-18.,129.,9.)-xiuyuan.buffer(6.568,join_style=2))
archdeck=archbox(-37,-8.54,37,8.54)
westapproach=archbox(-54,-10.15,-24,10.15)
eastapproach=archbox(24,-10.15,46,10.15)
# The deck splits the narrow river channel from the open lake. The red running track extends onto both banks.
pier=curve([(-87.46,24.8),(-104.4,39.4),(-121.7,55.6),(-127.56,70.3),(-124.17,86.04),(-125.78,97.94),(-142.66,110.94),(-156.44,121.13),(-162.43,133.62),(-161.46,148.66)])
west_run=curve([(-161.46,148.66),(-161.34,155.33),(-156.71,161.5),(-148.72,165.26),(-134.51,166.74),(-122.31,169.13),(-114.16,175.2),(-104.1,179.3),(-83.8,182.24),(-68.13,184.26),(-56.38,176.2),(-59.52,158.61),(-61.9,129),(-65.11,94.01),(-66.54,61.75),(-64.27,40.47),(-60.28,20.3),(-57.69,10.2964),(-64.23,3.8479),(-77.18,4.9379),(-82.01,11.7973),(-80.83,18.87),(-87.46,24.8)])
def rise_track(s):
 a=min(1.,max(0.,min((s-17.612)/32.1,(116.339-s)/29.333)))
 return .632*a*a*(3.-2.*a)
lakerun=LineString([*pier.coords,*west_run.coords[1:]])
pavlink=LineString([(-142.9,111.3),(-137,112.6),(-131.35,118.67),(-121.6,118.64)])
island=organic([(-122.98,115),(-122.4,109),(-120.6,102.51),(-117.34,100.01),(-115.1,101.62),(-114.67,108.46),(-116.01,115.36),(-119.58,116.44)])
wall0=at(box(-4.61,-1.16,4.61,1.39),-181.12,179.15,.694)
lotus=organic([(-179.56,170.24),(-177.08,164.9),(-170.19,164.16),(-163.64,161.42),(-157.26,165.21),(-151.55,168.26),(-151.64,174.62),(-151.84,184.62),(-155.27,188.33),(-165.2,185.96),(-172.04,182.09),(-177.3,175.23)])
donorpond=organic([(-149.17,171.53),(-145.6,169.97),(-134.2,170.23),(-123.13,172.52),(-117.45,177.93),(-112.32,182.6),(-115.93,184.87),(-128.21,185.27),(-133.86,191.65),(-143.64,192.91),(-149.66,186.18)])
stairs=at(box(-43,-18,37,-.1),-87,201.74,.085)
white=at(box(-14.65,-2.405,14.65,2.405),-181.42,159.2,.237)
lotus=(lotus.intersection(box(-255,100,-152,195))-white.buffer(.94)-Point(-165.07,162.98).buffer(4.12)-wall0.buffer(3.42)-pg(ws['1381615917'][0]).buffer(2.33)).buffer(-1.21).buffer(1.21)
donorpond=(donorpond.intersection(box(-149.85,140,-100,208))-stairs.buffer(1.23)).buffer(-1.46).buffer(1.46)
# The southern hand-over of boardwalk and track. Photo control is the patch
# of grass beyond the inscription and the paving between the two red paths.
namebase=(-76.462,11.427,.264)
def nameat(p):return at(p,*namebase)
def namelocal(p):return affinity.rotate(affinity.translate(p,-namebase[0],-namebase[1]),-namebase[2],(0,0),use_radians=True)
def southbay(lake):
 # Preserve the original coordinates on both sides of the infilled corner.
 a=np.asarray(lake.exterior.coords)
 pt=np.asarray(namelocal(lake).exterior.coords)
 j=np.argmin(np.linalg.norm(pt-[14.14,8.23],axis=1))
 k=np.argmin(np.linalg.norm(pt-[.56,10.54],axis=1))
 assert k>j
 p=[pt[j],(14.026,6.197),(13.459,4.694),(12.565,3.343),(11.222,2.59),(9.274,2.47),(7.362,2.76),(5.766,2.91),(3.831,2.91),(1.567,3.077),(.642,4.156),(.212,5.915),(.51,8.517),pt[k]]
 new=np.array(nameat(curve(p,res=.236)).coords)
 body=Polygon(np.concatenate([a[:j+1],new[1:-1],a[k:]]))
 assert body.is_valid and not len(lake.interiors)
 return body
def channels():
 r0=pg(ws['1381615917'][0])
 lk=pg(ws['1381615918'][0])
 # Shared water edge under the curved deck; preserve the main surveyed contours.
 junction=Polygon([(-90.1,19),(-119,46),(-139,87),(-165.33,117),(-170.4,134),(-166.4,147),(-163.76,151),(-151.21,155.31),(-133,138),(-101,63)])
 bank=organic([(-112,37.1),(-128.44,55),(-135,75),(-152,97.3),(-165,105.4),(-167,117.7),(-168,138.8),(-163.4,145.4),(-151.4,147.24),(-144,143.4),(-109,99.7),(-97,43.2),(-87,26),(-91,24)])
 right=organic([(-135,105),(-150,125),(-150.8,144),(-140,157.4),(-116,160.02),(-102,168.7),(-84.9,173.32),(-69.4,170.13),(-65.56,149.16),(-81,113)])
 # Retain the sloping downstream channel beside Hongling Rd. Shift its short lower end away from the asphalt.
 outlet=curve([(-98,-.7),(-85,-18),(-75,-27),(-68,-41),(-65,-56),(-58.62,-67),(-48.9,-82.44),(-37.1,-99),(-23,-117),(-5.2,-136.5),(11.64,-157.8),(24.3,-179.3),(32.6,-194.8)])
 r0=r0.intersection(box(-500,-9.2,200,600)).union(outlet.buffer(5.66))
 allwater=dilated(unary_union([lk,r0,junction,bank,right,LineString([(-77.2,9),(-72.63,30),(-105.7,62)]).buffer(6.)]),2.85)
 # Two headlands support the timber meeting the ground.
 s0=LineString([(-93.17,29.4),(-85.46,22.7),(-79.3,15.08),(-80.16,2.0)]).buffer(4.31).union(Point(-77.1,17.3).buffer(4.35))
 n0=LineString([(-161.74,147.9),(-158.12,157.32),(-148,164)]).buffer(3.18)
 allwater=allwater.difference(s0.union(n0)).buffer(.44).buffer(-.81)
 allwater=allwater.buffer(2.3).buffer(-2.3).simplify(.24)
 divide=Polygon([(-85,-4.7),(-86.1,11.7),(-87.46,24.8),*list(pier.coords)[1:],(-157.26,162),(-126,185),(-50,193),(-49,-1),(-78,-4)])
 # Approximate 10,000 m² of open lake inside the boardwalk, net of the island.
 original=allwater.intersection(divide)
 envelope=Polygon(lakerun.coords).buffer(0)-west_run.buffer(3.506)-Point(-77.1,17.3).buffer(4.65)
 lake=envelope.union(max(original.geoms,key=lambda p:p.area)).buffer(1.23).buffer(-1.23).simplify(.17)
 # Fill the spurious thin berm near the lake outlet and the pier end.
 stream=Polygon([(-123.,29),(-105.,15.1),(-89.4,6),(-86.3,19.6),(-89.5,27.4),(-98.,39.3),(-127.,47)])
 allwater=allwater.union(stream).buffer(2.32).buffer(-2.32).union(lake)
 river=allwater.difference(lake)
 if hasattr(river,'geoms'):river=max(river.geoms,key=lambda p:p.area)
 lake=southbay(lake)
 allwater=river.union(lake)
 return river,lake,unary_union([allwater,lotus,donorpond])
river,lake,waters=channels()
edges=waters.boundary
lakepark=organic([(-171,156.23),(-155,146),(-160,121),(-149,86),(-138,56),(-127,25),(-101,-10),(-66,-7),(-58,36),(-58.1,122),(-51,165),(-64,193),(-94,196.5),(-153,185),(-174,171)])
# Graded paths on the western embankment. Connect a lookout, terraced stage, lawns and the two white footbridges.
west_bank=curve([(-123.4,-2.42),(-131.5,3),(-139,19),(-147,31),(-150,42),(-154.59,58),(-155.18,71),(-165.64,81.4),(-179.73,94),(-190.11,113),(-193.6,130.8),(-192.91,149.47),(-189,157.26)])
up_bank=curve([(-134,-11.41),(-151.17,15.7),(-164.33,46.12),(-176.76,78),(-196.48,113.21),(-209.68,144.13),(-216.11,165)])
shores=curve([(-62.02,3.67),(-68.54,44.46),(-69.96,74.01),(-67.34,107.54),(-64.91,137.8),(-62.37,154.71)])
# Keep the southern bend outside the reclaimed running loop, while allowing
# the projecting lab wing a full sidewalk at the pinch point near y=69.
riparian=curve([(-47.274,2.75),(-52.717,32.44),(-57.416,64.162),(-56.71,83.68),(-52.09,132.1),(-48.62,175.62),(-43.26,200.13)])
bridge_little=[((-181.42,159.2),.237,29.3,4.81,7.42),((-101.9,2.83),.25,43.2,4.4,7.05),((-47.36,-83.86),.493,24,4.1,5.83)]
stage=Polygon([(-187,103),(-177.,101.7),(-173.3,103.8),(-170,102.32),(-163.51,106.1),(-164.31,112.7),(-167.62,117.22),(-166.24,120.34),(-169.81,125.98),(-178,126.21),(-188.1,121.4),(-190.6,111.7)])
hedge_origin=(-196.36,140.51)
hedge_axis=pi*.5+.183
terrace_dut=at(box(-10.67,-.5,10.37,8.2),*hedge_origin,hedge_axis)
# A shallow, nearly flat fan of small setbacks. Follow the red track on the
# outer three edges. A short concave return leaves room for planted grass.
nameterrace=organic([(-4.31,.07),(-3.1,1.974),(-1.724,2.065),(-.45,1.681),(1.38,1.276),(3.03,.795),(5.166,.446),(7.618,.273),(10.16,.471),(11.877,.705),(13.286,.567),(13.44,-.683),(12.181,-2.773),(11.59,-5.162),(11.673,-8.018),(11.336,-10.538),(8.81,-11.77),(3.39,-10.162),(-2.61,-7.318),(-5.69,-3.15)],.192)
nameterrace=(nameat(nameterrace)&Polygon(lakerun.coords).buffer(0))-west_run.buffer(1.917)
nameterrace=nameterrace.buffer(-.134).buffer(.134).simplify(.009)
namegreen=((nameat(box(-6.,-11.8,18.46,9.88))&Polygon(lakerun.coords))-west_run.buffer(2.074)-nameterrace.buffer(.045)-waters.buffer(.1)).buffer(0.)
# Exclusion polygons for vegetation placement and urban props.
glasspond=lotus.union(donorpond)
lakehard=unary_union([lakerun.buffer(2.66),pavlink.buffer(1.97),Point(-119,119).buffer(6),west_bank.buffer(1.6),up_bank.buffer(1.6),archdeck,wall0.buffer(2.44),stage.buffer(2.45),terrace_dut,nameterrace.buffer(.79),nameat(box(-1.05,-.44,13.6,4.325)),box(-87.9,184.12,-72,190),* [at(box(-l/2,-w/2,l/2,w/2),*c,a)for c,a,l,w,h in bridge_little]])
if __name__=='__main__':
 print('loop',lakerun.length,'pier',pier.length,'lake',lake.area,'river',river.area,'all',waters.area,'ponds',glasspond.area)
 print('water',waters.is_valid,'island',island.within(lake),'deck',pier.intersection(waters).length)
 for p0 in [lake,river,waters]:
  print(p0.geom_type,p0.bounds,len(getattr(p0,'geoms',[p0])))

