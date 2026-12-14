"""The southern piazza and its curved edge.
Eight surveyed pixels at the height of the landing yield the arc centred
at (18.461, -2.768) with a radius of 21.91 m. These are photo inferences."""
from bcstairs import *
from shapely.geometry import Point,LineString
from shapely.affinity import translate
from paving import patchheight
from math import atan2,sin,cos
import numpy as np
h=soil0
rz=.032
deck='南广场与水池'
plaques='灰条石'
basalt='墨灰花岗岩'
tile='伯川广场砖'
oldred='渗水砖'
reflect='伯川南池 · 水面'
photo_lot='https://xszx.dlut.edu.cn/info/1007/4481.htm'
co=(18.461,-2.768);radius=21.911
aend=-.214
def arc(r,j=aend,n=58):
 return [(co[0]+r*cos(a),co[1]+r*sin(a))for a in np.linspace(-pi/2,j,n+1)]
def rounded(p,r):return p.buffer(-r,join_style=2).buffer(r,quad_segs=14)
def border(pts,delta):
 return [tuple(a+delta*b for a,b in zip(p,t))for p,t in pts]
arc0=arc(radius)
arc1=arc(radius+2.382)
streetline=46.021
# Square is north-west of the arc. Its small stone grid continues west
# to the service access and east to the transverse break in the verge.
peast=[(streetline,arc0[-1][1]-.270),(streetline,5.467),(41.726,5.467),(41.726,49.522),(29.486,50.751),(29.486,3.71),(14.332,3.641),(-14.312,3.646),(-14.299,3.41),(-29.412,3.536),(-29.451,22.635),(-47.419,22.418),(-47.328,9.484),(-43.862,.383),(-29.38,-20.248),(-22.294,-24.678)]
front=Polygon([*arc0,*peast]).buffer(0)
eastbulb=rounded(box(30.574,4.036,36.316,48.701),.947)
lowerflower=rounded(box(41.617,5.292,45.873,47.341),.877)
westcut=rounded(Polygon([(-36.277,-6.123),(-30.006,-16.964),(-23.674,-21.966),(-18.821,-20.762),(-18.967,-6.123)]),1.242)
lakeframe=box(-12.415,-40.686,12.415,-20.341)
southcourt=box(-15.189,-41.44,15.189,-23.862)
# Separate curved pedestrian strip at the lower level. The final
# 4 metres form a shallow accessible ramp at the end of the curve.
liptip=(streetline,arc0[-1][1]-.270)
prom=Polygon([*arc0,liptip,(streetline,arc1[-1][1]-.451),*arc1[::-1]])
eastgarden=Polygon([*arc1,(44.154,arc1[-1][1]-.383),(44.751,-30.011),(16.924,-31.043),(16.918,-27.313)]).buffer(0)
# Make the outermost edge follow the actual curve, not the pixel chord.
eastgarden=eastgarden-prom
xside=44.751
walkbox=Polygon([(16.301,-32.758),(45.973,-31.487),(45.973,arc1[-1][1]+.097),(44.155,arc1[-1][1]-.373),(16.924,-29.438)])
walkbox=walkbox-(eastgarden|prom|front)
bwset=unary_union([sidebed(s)for s in [-1,1]])
footsteps=unary_union([box(-half+.021,base+.027,half-.021,-4.399),box(-8.7,-4.441,8.7,-3.998)])
front=front-(bcsite.buffer(-.018,join_style=2)|bwset|footsteps|eastbulb|westcut|lowerflower|lakeframe)
front=(front|(southcourt-lakeframe)).buffer(0)
portal=box(-12.45,3.481,12.45,5.046)-box(-2.26,3.087,2.26,5.119)
front=front|portal
# Module boundary combines the stair apron, iris edge and service strip.
def surface_finish():
 finishes()
 if plaques in mats:return
 for name,swatch,rough in [(tile,'c6bcb1 c9c0b4 c7c1b6 c3bdb1 c7bcad bdb7ad c8c3be d3c9ba c9c4bb cac1b7',.673),(oldred,'9f8071 947b70 b08c77 8c7c71 967c73 927871 9d8076 977764 9f8071 a18078',.704)]:
  for k,c in enumerate(swatch.split()):material(name+str(k),c,rough,.026,0,.321,29.854,.00138)
 material(plaques,'847f76',.638,.056,.0,.341,31.473,.00161)
 material(basalt,'544f4e',.406,.141,.0,.388,19.768,.00048,True)
 material('青灰石','89857e',.46,.126,.0,.339,16.633,.00141)
 material('灰芯砖','827970',.676,.031,.0,.337,21.264,.00159)
 material('米灰砖','d1cabc',.657,.032,.0,.257,21.31,.00097)
 material('渗水黄线','f0ddb4',.651,.031,.0,.272,22.33,.00083)
 material('草地 · 鸢尾','564234',.871,.016,.0,.784,12.853,.01367)
 material('书池池壁','535957',.333,.062,.0,.541,11.37,.00278)
 material('雕台 · 红麻石','a18679',.366,.059,.0,.512,41.135,.00146)
 # Thin film over dark stone. Set the water IOR on the specular reflection.
 # The base underneath the pool is opaque; no expensive volumetric layer.
 m=material(reflect,'22312f',.037,.062,.0,.21,6.131,.00081,True)
 pr=m.node_tree.nodes.get('Principled BSDF')
 pr.inputs['IOR'].default_value=1.333
 pr.inputs['Coat IOR'].default_value=1.333
 pr.inputs['Coat Weight'].default_value=.16
 pr.inputs['Coat Roughness'].default_value=.036
 bump=next(t for t in m.node_tree.nodes if t.type=='BUMP')
 bump.inputs['Strength'].default_value=.169
def tiling():
 surface_finish()
 rec.chapter('伯川 · 广场与反射池','THE REFLECTING POOL',Q.xyz(3.17,-13.61,4.257),83.75,32,-44,-63,9,.207)
 exclude(Q,front|eastgarden|prom|lakeframe|box(-46.,-33.,45.98,74.127))
 b=Mesh()
 # Interior grid, darker expansion bands, two edge rows along the building.
 tones=[tile+str(j) for j in range(10)]
 def pavingfield(i,j,x,y):
  if i%17 in [0,1]or j%17 in [0,1]:return [plaques,'阶石0','青灰石','阶石3',plaques]
  return tones
 def grade(i,j,x,y):return 2 if (x>23.714 and y<-5.62)or (abs(x)<14.8 and -17.4<y<-11.9) else (1 if y<4.818 else 0)
 pre=count['paver'];edge=count['paver_cut']
 field=front-box(-51.,-45.,18.459,68.)
 tessellate(b,field,h,.238,.238,pavingfield,(.00,-.418),detail=grade,grout='灰芯砖',pitch=.0088,seed=5719)
 o=send(b,'东南广场 · 曲线裁砖','由原图中弧形台阶上的八个点勾出边界，用方砖排成深色方格与浅色内芯',deck,flowers)
 o['铺地整砖']=count['paver']-pre;o['边界裁片']=count['paver_cut']-edge;o['圆弧半径 m']=radius
 b=Mesh()
 # Incl. the lower flight cut-in and porch return where the site polygon
 # is an overhead roof projection, not the ground-floor wall.
 field=front-field
 field|=box(-13.477,-.04,13.477,4.856)-box(-2.28,3.151,2.28,5.201)
 tessellate(b,field,h,.238,.238,pavingfield,(.00,-.418),detail=grade,grout='灰芯砖',pitch=.0088,seed=3829)
 o=send(b,'西南广场 · 踏步与散水','让排砖在踏步、灌木槽和反射水池前收止，从两侧一直走到一层门口',deck,poolpic)
 o['广场整砖总数']=count['paver']-pre;o['边界裁片总数']=count['paver_cut']-edge
 print('BCCOURT',o['广场整砖总数'],o['边界裁片总数'],round(front.area,2),round(eastgarden.area,2),flush=True)
 b=Mesh()
 # Area of differentiated lower stones and the bullnose around the sweeping edge.
 a=LineString(arc0)
 for k in range(47):
  p=a.interpolate(k/47,normalized=True);q=a.interpolate((k+1)/47,normalized=True)
  b.beam((p.x,p.y,h-.069),(q.x,q.y,h-.069),.121,stone+str(k%6),.141)
 tessellate(b,prom|walkbox,rz,.525,.326,'graincream',pitch=.0047,grout=stone,seed=17831,detail=2)
 for j in range(2):
  ln=LineString(arc(radius+.179+.064*j))
  splitstones(b,ln,rz+.002,.037,.053,.824,slate)
 # Small flush crossing at the end where the raised apron meets the path.
 strip0=Polygon([arc0[-1],liptip,(streetline,liptip[1]-1.412),(arc0[-1][0],arc0[-1][1]-1.412)])
 # The ramp is feathered into the pavement so no curb separates it.
 k=len(b.v)
 b.extrude(strip0,rz-.073,.077,tile+'1')
 for j in range(k,len(b.v)):
  x,y,z=b.v[j];z+=max(.0,1.+(y-arc0[-1][1]+.27*(x-arc0[-1][0])/(streetline-arc0[-1][0]))/1.412)*(h-rz-.003)
  b.v[j]=x,y,z
 send(b,'弧边路缘 · 下层通道','把排砖端头包进弧形路缘，给东侧步行通道留一段缓坡',deck,flowers)
 b=Mesh()
 for pg in (westcut,eastbulb,lowerflower):bed(b,pg,.269,'midsoil','阶石1',.294,.165,0)
 bed(b,eastgarden,.189,'草地 · 鸢尾','阶石3',.337,.158,0)
 for j in range(46):
  p=LineString(arc1).interpolate((j+.5)/46,normalized=True)
  ax=(j+.5)/46*(aend+pi/2)-pi/2
  b.block(p.x+.072*cos(ax),p.y+.072*sin(ax),-.063,.022,.168,.254,slate,ax+pi/2)
 ob=send(b,'花园 · 围边与土层','沿外弧设置花池，低于压顶四十八毫米安放鸢尾的种植土',deck,flowers)
 ob['东南花带 m²']=round(eastgarden.area,3)
def mirror():
 b=Mesh()
 # A separate cut in the terrain is unnecessary: the dark stone base
 # occupies the raised plaza above the existing grade.
 centre=-30.5135;xmax=12.415;end=10.1725
 b.extrude(lakeframe,-.851,.866,'书池池壁')
 wet=lakeframe.buffer(-.293,join_style=2)
 b.extrude(wet,.055,.0,reflect)
 for d in [-1,1]:
  x=d*(xmax-.147);y=centre+d*(end-.147)
  ln=LineString([(x,centre-end),(x,centre+end)])
  splitstones(b,ln,.193,.311,.31,1.117,'grainlight',.005)
  ln=LineString([(-xmax+.302,y),(xmax-.302,y)])
  splitstones(b,ln,.193,.311,.31,1.121,'grainlight',.005)
  b.block(x,centre,-.301,.298,20.3,.442,basalt)
  b.block(0.,y,-.304,24.33,.303,.443,basalt)
 # Respect the circular plinth, independent from the commemorative portrait.
 b.cyl(.0,-35.724,-.119,1.432,.201,basalt,88)
 b.cyl(.0,-35.724,.079,1.175,.088,'雕台 · 红麻石',88)
 b.cyl(.0,-35.724,.159,1.092,2.791,'雕台 · 红麻石',112,1.041)
 b.cyl(.0,-35.724,2.944,1.041,.022,'雕台 · 红麻石',112,1.028)
 b.cyl(.0,-35.724,2.961,1.028,.019,'雕台 · 红麻石',112,1.016)
 # Edge with low stone wall and planted top.
 for j in range(4):
  x=-13.557-.063*j
  b.block(x,-30.551,-.15+.259*j,1.327,19.466,.258,gray)
  b.block(x,-30.551,.104+.259*j,1.356,19.472,.027,white)
 b.block(-13.757,-30.551,.904,1.536,19.631,.098,sill)
 b.block(-13.757,-30.551,.982,1.572,19.657,.077,white)
 ob=send(b,'南门水池 · 圆台、压边和倒影','从低机位倒影辨认池沿尺寸，保留独立圆形石台和池壁',deck,poolpic)
 ob['造型说明']='保留圆台。未制作人物像。'
 b=Mesh()
 for x in [-8.916,8.916]:
  globes(b,x,-19.768,h,4.169,2,1.362,0,1.15)
 globes(b,-17.877,-11.638,h,3.482,2,1.251,0.,1.05)
 globes(b,27.681,-20.913,h,3.377,2,1.323,0,1.123)
 globes(b,37.51,-8.717,h,3.418,3,1.443,0.,.968)
 globes(b,-20.111,-3.869,h,3.173,3,.951,0.)
 for j,(x,y)in enumerate([(33.837,-15.698),(43.465,-6.243),(17.513,-22.49),(-17.223,-20.251)]):
  b.cyl(x,y,h,.103,.074,darkcap,18)
  b.cyl(x,y,h+.042,.067,.569,darkcap,20)
  b.cyl(x,y,h+.533,.073,.116,whitebulb,20)
  b.cyl(x,y,h+.643,.093,.038,post,16)
  b.cyl(x,y,h+.674,.094,.046,darkcap,20,.071)
  light(x,y,h+.456,.183,.176,6.334,n='步行区 · 矮灯',grp=deck)
 send(b,'三球灯、双臂灯与矮庭灯','在广场摆放两种不锈钢灯杆，按照片在弧线内侧布低矮的庭灯',deck,flowers)
 rec.take('从水池看门厅，对照台阶和灯杆的位置',8,True,True)
def bccourt():
 tiling();mirror()

