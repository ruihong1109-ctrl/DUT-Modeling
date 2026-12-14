"""Small details at the corners of the lab walk. The north end of the
flower bed returns onto the cross path, with light kerbs on three sides.
Anchor photographs https://news.dlut.edu.cn/info/1292/119294.htm
and https://xszx.dlut.edu.cn/info/1007/6511.htm ."""
from xiuqi import *
from shapely import intersection
from finishes import aggregate
from architecture import sign
from craft import tilted
import understory as us
def metal(b,mark):
 from reading import side
 # In a vertical section the front and the 36 cm high sloped face meet the
 # foundation and each other. The geometry of the raised letters follows it.
 fn='大道 · 耐候钢';fl='大道 · 题字';ed='大道 · 切边'
 tilt=.916
 depth=.359
 y=-.429;z=.824
 ye=y+depth*sin(tilt);ze=z+depth*cos(tilt)
 profile=[(y,.012),(.349,.012),(.349,ze),(ye,ze),(y,z)]
 side(b,Polygon(profile),-.463,.926,fn)
 b.block(0,.0,-.284,1.015,.94,.32,'树阵 · 基础')
 # Three flowers on one steel return, each with a separate branch direction.
 for i,(x,z0,w,a0) in enumerate([(-.161,.584,.333,-.238),(.24,.413,.288,.648),(-.141,.236,.309,-.75)]):
  mid0=len(b.v);mark(b,x,y-.009,z0,w,True)
  tilted(b,mid0,(x,y,z0),'Y',a0)
 for d in [-.454,.454]:
  b.block(d,y-.002,.067,.012,.012,.756,ed)
 for dx in [-.409,.409]:
  for dz in (.111,.779):
   b.tube((dx,y+.003,dz),(dx,y-.009,dz),.0054,'栈道 · 螺帽',7)
 b.block(.0,y-.002,z-.009,.926,.011,.012,ed)
 s0=len(b.v)
 b.block(.0,y-.005,z-.002,.937,.011,depth+.004,fn)
 # Four separate returns with a small reveal.
 for dx in (-.463,.463):b.block(dx,y-.007,z-.002,.009,.013,depth+.004,ed)
 for dz in (0,depth-.008):b.block(0,y-.007,z+dz,.925,.012,.009,ed)
 sign(b,'玉兰大道',0.,y-.0101,z+depth*.516,.789,.141,fl,.0053)
 tilted(b,s0,(.0,y,z),'X',-tilt)
def flags(b):
 # A single-planting edge. The north path is perpendicular to the road.
 from finishes import aggregate
 from paving import tessellate
 from lanes import lid
 pg=edgepoly(672.14,673.806,3.668,16.162)
 pg=(pg-bunion.buffer(.17)-roadpg.buffer(.035)).buffer(.0)
 grout(b,pg,.061,'树阵 · 黄缝',.092,.363)
 s0=len(b.v)
 # Warm buff and cool taupe barrel bricks. Bed length from the photograph.
 for i,c in enumerate('ad926d bc9f7d c3ab8d bd9f78 b6946a 766d60 978a77'.split()):
  material('道口 · 砖'+str(i),c,.726,.019,0,.192,28,.0011)
 a=section(R,672.14)[2]
 tessellate(b,pg,.077,.203,.106,['道口 · 砖'+str(i)for i in range(7)],a=a-pi*.5,stagger=.5,pitch=.005,thick=.042,detail=1,base=False)
 adapt(b,s0)
 edging(b,LineString([atroad(672.13,d) for d in (5.8,8.,10.,12.,14.,16.)]),.086,.112,.78)
 handwalk(eye,pg)
 # Kerb at the foot of the north hedge, pulled back where the tree
 # supports are set. Three round metal lifting eyes per access hatch.
 for t0,t1 in [(500.67,543.693),(547.551,593.527),(598.599,603.311),(614.47,672.174)]:
  edging(b,LineString([atroad(t,5.919)for t in np.linspace(t0,t1,max(3,round(t1-t0)))]),.074,.124,1.001)
 for j,t in enumerate([670.65,668.977,609.691,574.336,524.67]):
  if j==2:continue
  x,y=atroad(t,4.933);s0=len(b.v)
  for k,(w,d,z,mat)in enumerate([(.934,.862,.066,'树阵 · 排水'),(.913,.845,.068,'silver'),(.891,.824,.069,'树阵 · 竖缝'),(.873,.806,.07,'栈道 · 螺帽'),(.841,.781,.071,'树阵 · 路缘')]):
   b.block(0.,0.,z-.027,w,d,.027,mat)
  for u,v in [(.304,.264),(.304,-.264),(-.304,.0)]:
   b.cyl(u,v,.069,.012,.0027,'树阵 · 竖缝',9)
   b.block(u,v,.0713,.007,.023,.0019,'silver')
  place(b,s0,x,y,0,section(R,t)[2]);adapt(b,s0)
 return pg
def endplant():
 b=Mesh();pg=flags(b)
 register(b,'玉兰大道 · 北步道和收边',platform,'沿花境转角留出检修口，接上北侧错缝小砖和西侧浅灰边石',7)
 # Add a modest understory of close-cropped lawn, with a slight roll at
 # each side of the walk. Drifts of flower material leave the path open.
 pg=(edgepoly(611.971,672.044,6.,12.113)-bunion.buffer(.608)-walkpg).buffer(.0)
 b=Mesh();grout(b,pg,.0084,'树阵 · 草茎',.099,.429)
 register(b,'玉兰大道 · 草皮',platform,'用地形三角网调整草皮边界和铺装高度',5)
 us.damp_edge(edgepoly(613.148,671.946,6.034,7.564),platform+'/道牙细草',729)
 rec.take('靠近人行道的地方复用短草与三叶草，跟随土坡调节倾斜角',6)
 return pg

