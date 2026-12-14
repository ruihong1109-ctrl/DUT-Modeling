"""Site conventions. Horizontal metres, north +Y. Local vertical datum 12 m below DEM."""
from kernel import *
import triangle
from scipy.spatial import cKDTree
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import gaussian_filter,distance_transform_edt
from shapely.geometry import MultiPoint
from shapely import set_precision,contains_xy,segmentize
from shapely.ops import nearest_points
import warnings
warnings.filterwarnings("ignore",message="invalid value encountered")
SITE='01 · 山海与场地';PATHS='02 · 街道与广场';WATER='03 · 凌水湖与河谷';SPORT='04 · 运动场馆'
AXIS='05 · 主楼与伯川';WEST='06 · 西部教学区';CENTRE='07 · 教学科研';LIFE='08 · 学生生活区';EAST='09 · 东山与博留';NORTH='10 · 北部教学区'
LAND='11 · 景观与植被';CITY='12 · 周边衬景';ANIM='13 · 校园生活'
seeds=Random(749)
# layout. A separate polygon includes North Hill, across Software Park Road.
north=Polygon([(102,562),(442,622),(705,671),(751,747),(748,853),(643,901),(517,910),(440,879),(149,847),(113,792)])
boundary=camp.union(north)
bldg={k:(p,d.copy())for k,(p,d)in build.items()if boundary.covers(p.representative_point())}
heights=json.load(open('build/heights.json'))
# The college occupying part of the river valley and the faculty housing enter only as context.
names={'219032067':'科技园大厦','219032047':'体育教学附楼','233806513':'外语教学楼','233806536':'机械实验楼','1381605740':'学生文化中心','1381605738':'校史馆','1381605739':'博物馆','543818280':'校医院','R19045796':'厚兴楼与厚邦楼','1381605737':'结构抗震实验大厅'}
for k,name in names.items():
 if k in bldg:bldg[k][1]['name']=name
def rect(x,y,w,h,a=0):
 return affinity.rotate(box(x-w/2,y-h/2,x+w/2,y+h/2),a,(x,y),use_radians=True)
def hollow(k,w,d,x=0,y=0,a=-.214):
 b,t=bldg[k];cx,cy=b.centroid.coords[0]
 bldg[k]=(b-rect(cx+x,cy+y,w,d,a),t)
hollow('1381605716',62,60)
# Voids estimated in the same local frame as the eastern reference elevation.
# Six nominal plates give the order of magnitude of the published floor area.
_lq=Frame(-690.7,243.5,27.4,radians(77.1))
for _k,_p in [('544330660',box(70.583,-160.491,102.292,-136.705)),('544330659',box(-104.617,-170.217,-59.951,-127.445))]:
 _g,_d=bldg[_k];bldg[_k]=(_g-_lq.pg(_p),_d)
hollow('1381605719',32,25,6,4)
hollow('1381605741',55,36,29,-2,.007)
hollow('1381605721',36,47,8,0,.049)
def extra(key,name,pg,n,style,src):
 if key in bldg:raise ValueError(key)
 bldg[key]=(pg,{'name':name,'building':'university','building:levels':str(n),'style':style,'source':src})
import hcplan as hcp
bldg['1381605723']=(hcp.atsite(hcp.hcfoot),bldg['1381605723'][1])
westAngle=-.212
# Southern edge of the western academic quarter. The long building has an open court.
zz=Frame(-684,-106,0,westAngle)
zshape=unary_union([box(-65,-47,67,-27),box(-65,22,39,42),box(15,-30,39,24),box(-65,-32,-46,23)])-box(-45,-26,14,21)
extra('Z09','知远楼',zz.pg(zshape),6,'brick','https://iac.dlut.edu.cn/info/1017/2849.htm')
extra('SW','刘长春体育馆 · 游泳馆',pg(ws['233806517'][0]),3,'arena','https://news.dlut.edu.cn/info/1261/89184.htm')
extra('W1','医工结合创新中心 · 医学部',Frame(-743,531,0,-.20).pg(unary_union([box(-47,-26,42,-9),box(-46,-10,-22,28),box(20,-10,42,25)])),8,'brick','https://news.dlut.edu.cn/info/1292/146845.htm')
extra('W2','医工结合创新中心 · 分析测试中心',rect(-816,528,32,68,-.20),4,'brick','https://news.dlut.edu.cn/info/1292/146845.htm')
extra('W3','医工结合创新中心 · 实验楼',rect(-664,513,46,30,-.20),3,'brick','https://news.dlut.edu.cn/info/1292/146845.htm')
extra('W4','医工结合创新中心 · 连廊',rect(-754,489,99,9,-.20),2,'brick','https://news.dlut.edu.cn/info/1292/146845.htm')
# The planning diagrams postdate the original campus boundary.
import westsite,underplan,northgrade,newgategrade
# These are the four *existing* buildings (现状建筑) explicitly marked
# outside the red project boundary on the high-tech zone's 2023-17 plate.
# The proposed site west of the river is NOT imported.
_mgrSite='https://www.dlhitech.gov.cn/news/view_72121.html'
mgrOutline={
 '277568930':(12,[(96,422),(215,410),(218,438),(222,438),(223,449),(242,446),(249,511),(231,514),(232,522),(228,523),(228,529),(108,542)]),
 '277569291':(2,[(404,354),(515,341),(552,369),(559,368),(568,464),(407,481),(402,431),(412,431)]),
 '277569369':(13,[(443,635),(561,623),(572,740),(455,752)]),
 '277569053':(11,[(93,741),(239,725),(249,809),(102,825)])}
def registerNorth(p):
 return Polygon([(-65.708+(x-642)*.215,513.278-(y-190)*.215)for x,y in p])
for _k,(_n,_coords)in mgrOutline.items():
 _att=bldg[_k][1];_att['building:levels']=str(_n);_att['source']=_mgrSite
 bldg[_k]=(registerNorth(_coords),_att)
boundary=boundary.union(westsite.plots)
for key,(name,g0,n,sty,src)in westsite.sites.items():
 extra(key,name,g0,n,sty,src)
import status26
for _k in status26.closedkeys:bldg.pop(_k,None)
for _k0,(_n0,_p0,_t0,_st,_s0) in status26.sites.items():
 extra(_k0,_n0,_p0,_t0,_st,_s0)
# The glass link is on the north side of Bochuan. The long entrance
# staircase and lily walk face south, away from the main building.
bca=Frame(264.461,-469.163,3.396,.011)
bcsite=unary_union([box(-19.435,.0,19.435,4.293),box(-25.796,.95,25.796,4.833),box(-29.603,3.365,29.603,65.177),box(-44.764,49.819,44.764,62.344),box(-41.043,49.819,41.043,68.431)])-box(-13.20,42.031,13.2,69.3)
bldg['300180517']=(bca.pg(bcsite),bldg['300180517'][1])
# Plateaus for construction sites. Scope includes actual building polygons beyond the OSM university outline.
import valley as va
from valley import lake,river,waters
# A mapped polygon extended past the corrected bank of the river.
_p,_att=bldg['543818280'];bldg['543818280']=(_p-waters.buffer(1.093),_att)
sportkey=['31305649','544331541','544331542','543818291','894092911','894092912','1381605757','1381605760','1384290219','233806573']
sports={k:pg(ws[k][0]) for k in sportkey}
track0=LineString([(463,-551.9),(463,-467.1)]).buffer(57.6,quad_segs=32)
track1=Frame(-825,263,0,-.234).pg(LineString([(0,-42.2),(0,42.2)]).buffer(47.2,quad_segs=32))
sports['31305649']=track0;sports['544331541']=track1
athletes=unary_union(list(sports.values()))
x0,y0=-1360,-1180;step=2;W,H=1361,1231
def demdata():
 tiles=[]
 for j in range(3133,3136):
  row=[]
  for i in range(6860,6863):
   a=np.array(Image.open(f'ref/dem13/{i}_{j}.png').convert('RGB'),dtype=np.float32)
   row.append(a[:,:,0]*256+a[:,:,1]+a[:,:,2]/256-32768-12)
  tiles.append(np.hstack(row))
 return np.vstack(tiles)
dem=demdata()
def rawdem(x,y):
 lon,lat=LL(np.asarray(x),np.asarray(y))
 u=((lon+180.)/360*8192-6860)*256-.5
 v=((1.-np.arcsinh(np.tan(np.deg2rad(lat)))/pi)*4096-3133)*256-.5
 return ndimage.map_coordinates(dem,[v,u],order=1,mode='nearest')
def weststage(x,y,z):
 # A lower bank terrace, a landing and the upper allée. Keep soil out of the occupied clearances.
 ca,sa=cos(pi*.5+.376),sin(pi*.5+.376)
 u=ca*(x+176.2)+sa*(y-111.27);v=-sa*(x+176.2)+ca*(y-111.27)
 zz=np.minimum(z,np.where(v<8,7.013,7.013+3.42*np.clip((v-8)/4.9,0,1)))
 fade=np.clip(np.minimum(np.minimum(14.5-np.abs(u),v+10),17.3-v)/2.91,0,1)
 return z+(zz-z)*fade
def altitudes():
 Y,X=np.mgrid[:H,:W];X=X*step+x0;Y=Y*step+y0
 z=gaussian_filter(rawdem(X,Y),sigma=16)
 # Reduce presumed offsets from rooftops in the elevation raster.
 z=np.minimum(z,gaussian_filter(ndimage.minimum_filter(z,21),10)+3.2)
 def stamp(g,v,fade):
  nonlocal z
  l,b,r,t=g.bounds
  ix=max(0,int((l-x0-fade-3)/step));iy=max(0,int((b-y0-fade-3)/step))
  ax=min(W,int((r-x0+fade+3)/step)+1);ay=min(H,int((t-y0+fade+3)/step)+1)
  if ix>=ax or iy>=ay:return
  xx=X[iy:ay,ix:ax];yy=Y[iy:ay,ix:ax]
  mask=contains_xy(g,xx,yy)
  if not mask.any():return
  f=np.clip(1-distance_transform_edt(~mask)*step/max(1,fade),0,1)
  f=f*f*(3-2*f)
  a=z[iy:ay,ix:ax];a[:]=a*(1-f)+(v(xx,yy) if callable(v) else v)*f
 stamp(box(147,-386,376,-210),3.65,66)
 stamp(box(388,-621,650,-403),.95,47)
 stamp(box(206,-472,317,-397),2.55,19)
 stamp(box(321,-493,385,-403),2.05,28)
 stamp(rect(-826,257,105,263,-.225),27.2,32)
 stamp(sports['544331542'].buffer(4),27.2,20)
 stamp(rect(-628,226,204,190,-.222),27.4,55)
 stamp(rect(-693,243,102,144,-.224),27.4,25)
 stamp(rect(-698,29,139,102,-.21),24,43)
 stamp(rect(-134,-257,82,87,.05),15.0,22)
 stamp(box(309,309,500,406),20.1,27)
 stamp(box(308,411,502,575),23.1,34)
 stamp(box(302,-4,420,246),lambda x,y:10+y*.042+3.1*np.sin(np.pi*(y+3)/250),20)
 stamp(box(441,-12,497,240),18.3,28)
 stamp(box(552,-76,740,20),15.1,32)
 stamp(westsite.plots,lambda x,y:42.475+.047*(y-710)-.016*(x+701),51)
 stamp(box(-387,-186,-167,56),lambda x,y:17.+.017*(y+100)-.023*(x+234),35)
 stamp(rect(-170,195,138,26,.26),10.7,32)
 stamp(box(-50,-22,40,214),8.5,24)
 stamp(box(-167,135,-49,172),7.45,20)
 for k,g in sports.items():
  if k in ['31305649','544331541','544331542']:continue
  cx,cy=g.centroid.coords[0]
  stamp(g.buffer(2),float(z[round((cy-y0)/2),round((cx-x0)/2)]),10)
 for k,(g,d)in bldg.items():
  if g.is_empty or g.area<50:continue
  cx,cy=g.representative_point().coords[0]
  val=float(z[round((cy-y0)/2),round((cx-x0)/2)])
  if k in ('300180512','300180514','547580516'):val=3.65
  if k=='300180517':val=2.55
  if k=='544330661':val=27.4
  if k in ('233806531','SW'):val=.95
  if k=='1381605755':val=23.1
  if k=='1381605740':val=18.3
  if k=='1381605720':val=31.3
  if k=='1381605730' or k=='1381605726':val=8.5
  stamp(g.buffer(2.25),val,min(29,8+sqrt(g.area)*.16))
 # Additional construction pads. The site profiles were graded before the
 # tower slabs went up. Follow the cuts seen in the progress photographs.
 for _k,_el in [('AMN',3.465),('AMS',3.465),('MFG',3.774),('ATI',26.633),('WDH',22.86)]:
  stamp(bldg[_k][0].buffer(3.416,join_style=2),_el,8.64)
 # Lake terrace, the approach to Xiuyuan Road and the two park levels.
 stamp(rect(-92,192,101,41,.086),7.32,9)
 stamp(va.lakepark,6.68,9)
 stamp(va.west_bank.buffer(2.35),6.97,6)
 stamp(va.up_bank.buffer(1.95),lambda x,y: np.clip(10.93-y*.002,9.86,11.4),5)
 stamp(va.stage.buffer(1.1),7.0,7)
 stamp(va.riparian.buffer(5.55),7.47,9)
 stamp(va.westapproach.buffer(2.2),10.69,8);stamp(va.eastapproach,10.69,7)
 def basewater(x,y):return 5.86+np.maximum(y-210,0)*.0068+np.minimum(y+2,0)*.012
 stamp(waters.buffer(2.4),lambda x,y:basewater(x,y)+.58,6.4)
 stamp(va.west_run.buffer(2.76),6.67,4.25)
 stamp(waters.buffer(-.55),lambda x,y:basewater(x,y)-1.17,2.96)
 stamp(va.west_run.buffer(2.42).difference(waters),6.67,1.5)
 stamp(va.archbox(-23,-19.3,22,16.5)-waters.buffer(-.25),6.69,5)
 stamp(va.westapproach,10.69,7)
 stamp(va.eastapproach,10.69,6)
 stamp(va.archbox(-33,-11.38,33,11.38).difference(waters),6.58,2.53)
 stamp(va.archbox(34.24,-9.1,47,9.1),10.69,1.8)
 stamp(va.archbox(-48,-9.1,-34.24,9.1),10.69,1.8)
 stamp(box(-126,196,-53,217),7.39,5.5)
 stamp(va.pier.buffer(2.36).difference(waters.buffer(.5)),6.66,2)
 stamp(va.terrace_dut.buffer(.45),lambda x,y:7.15+(-sin(va.hedge_axis)*(x+196.36)+cos(va.hedge_axis)*(y-140.51))*.465,4.36)
 stamp(rect(-89.14,194.63,81.89,14.71,.085),7.364,4.42)
 stamp(va.nameterrace.buffer(.72),6.743,1.73)
 stamp(va.west_run.buffer(2.01).difference(waters),6.632,2)
 stamp(va.archbox(11,-15.3,32.9,-8.1).difference(waters),6.623,3.31)
 stamp(va.archbox(-33,-14.9,-11,-8.1).difference(waters),6.59,3.1)
 stamp(va.wall0.buffer(1.22)-waters.buffer(.27),6.592,3.1)
 stamp(rect(-186,112.5,10.13,19.62,.376),10.57,4.6)
 stamp(va.stage.buffer(.15)-waters.buffer(1.5),7.044,1.84)
 stamp(va.at(box(-10,6.8,10,13.62),-176.2,111.27,pi*.5+.376),10.54,4.3)
 stamp(va.west_bank.buffer(1.82).intersection(box(-206,127.6,-175,154.26)),7.006,4.1)
 # Graded approaches to the arts centre. Clear the west stairs and account for the falling street.
 stamp(box(425,-13.5,500,241),lambda x,y:np.interp(y,[-15.,11.,57.,89.,121.,177.,240.],[11.4,13.78,16.48,17.11,17.21,18.89,19.96]),10.8)
 stamp(box(489,-7,514,237),lambda x,y:np.interp(y,[-10.,49.,80.,140.,164.,245.],[12.25,15.23,17.38,18.16,18.52,20.34]),11.6)
 stamp(box(397,-21.52,449,238),lambda x,y:np.interp(y,[-29.,-.1,26.,67.,83.,131.,187.,241.],[9.86,11.93,13.022,15.752,17.214,17.214,19.243,20.19]),16)
 stamp(box(423,-32,504,-23),lambda x,y:10.61+(x-429)*.0126,8)
 stamp(box(369,82,417,144),17.21,11)
 stamp(box(437,86,447,133.5),17.136,3.5)
 stamp(box(479,69,503,133),18.17,7.64)
 # Remove a bump in the east access lane, identified at street level.
 stamp(box(508,-11,519,236),lambda x,y:np.interp(y,[-11.,27.,64.,95.,152.,238.],[11.62,13.83,15.28,17.38,18.3,20.26]),13.7)
 stamp(box(495,91,503,137),18.169,5.63)
 # The west steps and south entrance reference the same ground-floor level.
 stamp(hcp.atsite(box(-229,-39,-83,26)),lambda x,y:10.079+np.clip((-hcp.local(x,y)[0]-103.)*.017,-.25,1.144),12.07)
 stamp(hcp.atsite(hcp.parking),lambda x,y:10.159+.029*np.maximum(-hcp.local(x,y)[0]-45,0),11.03)
 stamp(hcp.atsite(box(-219,-21.762,-106.463,20.445)),lambda x,y:10.077+np.clip((-hcp.local(x,y)[0]-111)/56,0,1)*1.173,8.94)
 stamp(hcp.atsite(hcp.grounds.buffer(1.217)),10.158,6.51)
 stamp(hcp.atsite(box(-16,-25.87,22.832,15.623)),9.92,5.47)
 stamp(hcp.atsite(hcp.hcoct.buffer(.933)),10.047,4.29)
 stamp(hcp.atsite(box(9.525,13.672,25.368,36.614)),8.567,4.314)
 # East landing and its approach are lower than the west court.
 stamp(hcp.atsite(box(15.842,9.652,32.485,38.806)),8.557,5.763)
 stamp(hcp.atsite(box(9.469,13.356,28.829,37.813)),8.467,4.346)
 stamp(hcp.atsite(box(-85.67,-35.332,-20.612,25.839)),10.069,7.26)
 stamp(hcp.atsite(box(-118.97,-26.634,-84.419,-11.528)),10.069,8.284)
 stamp(hcp.atsite(box(-147.822,-10.379,-117.011,10.552)),11.087,5.146)
 stamp(hcp.atsite(box(-212.369,-27.389,-150.13,16.689)),11.121,8.41)
 # North-south grade of the two carriageways is continuous at the university entrance.
 stamp(hcp.atsite(Polygon([(-212.731,-64.245),(-103.751,-52.1),(-13.,-55.91),(32.55,-69.29),(32.,-47.49),(-12.095,-37.68),(-64.,-35.059),(-107.413,-36.146),(-206.277,-44.23)])),lambda x,y:np.interp(hcp.local(x,y)[0],[-222,-161,-108,-77,-54,-34,4,37],[11.81,11.19,10.64,10.08,9.96,9.64,8.87,8.056]),8.213)
 stamp(hcp.atsite(hcp.entry.buffer(1.487)),10.064,4.813)
 # Fold the lower street to meet the signed slope at the stairs.
 stamp(hcp.atsite(box(19.211,-30.388,38.65,8.756)),lambda x,y:np.interp(hcp.local(x,y)[0],[18.,22.,26.,39.],[9.952,9.922,9.511,8.401]),6.74)
 stamp(hcp.atsite(box(-13.558,-29.971,12.224,-17.095)),9.847,3.939)
 stamp(hcp.atsite(box(-7.147,-35.144,14.173,-28.463)),lambda x,y:np.interp(hcp.local(x,y)[1],[-36,-32,-28.311],[9.173,9.57,9.808]),3.133)
 stamp(hcp.atsite(box(-213.694,-32.119,-150.061,-17.2)),11.027,4.829)
 for parking_index,patch in enumerate([box(-107,66.7,13,73.518),box(17.08,45.509,23.841,62.93),box(-219.511,-13.623,-212.728,6.374),box(-211.729,13.156,-155.018,20.018)]):
  stamp(hcp.atsite(patch),lambda x,y,j=parking_index:hcp.parking_grade(*hcp.local(x,y),j),4.139 if not parking_index else 3.515)
 # Set the old teaching courts nearly level at the buildings. The original
 # noisy height raster spanned roofs and trees, creating implausible crossfall.
 for x,y,a,h in [(132.87,-76.03,.01489,4.45),(214.363,-163.32,.00715,4.217)]:
  p=Frame(x,y,h,a)
  stamp(p.pg(box(-57.4,-24.57,57.4,14.479)),h,8.45)
 # Road by West Residence 7 lies on a terrace above Residence 8. Preserve a
 # separate lower access pavement and a drainage margin at the break in grade.
 q7=Frame(-114.593,-123.574,15.817,1.6725727)
 stamp(q7.pg(box(-58.74,-23.621,59.009,-7.84)),15.817,7.44)
 # Keep the dormitory road flush with its cross-streets. The lower eighth
 # dormitory is reached from the north by a flight of steps in the planted bank.
 qg=Frame(*q7.xyz(0,-16.324,0),q7.a+.008131)
 def gram(x,y):return (x-qg.x)*qg.co+(y-qg.y)*qg.si, (y-qg.y)*qg.co-(x-qg.x)*qg.si
 stamp(qg.pg(box(-87.6,-4.731,-53.4,5.263)),lambda x,y:np.interp(gram(x,y)[0],[-88.0,-83.,-57.,-52.],[13.025,13.324,15.808,15.817]),9.25)
 stamp(qg.pg(box(51.87,-5.9,68.11,10.65)),15.817,10.83)
 stamp(qg.pg(Polygon([(58.72,6.073),(68.26,6.073),(61.03,51.9),(52.382,53.164)])),lambda x,y:np.interp(gram(x,y)[1],[6.1,17.,33.,49.63],[15.817,15.611,15.3,15.04]),7.25)
 # Carry the stairs over a slightly recessed earthen base. Use the height of
 # the upper and lower platforms as explicit end constraints.
 qs=Frame(*qg.xyz(60.3,-18.1,0),qg.a-atan2(3.5,18.1))
 def grad(x,y):return -(x-qs.x)*qs.si+(y-qs.y)*qs.co
 stamp(qs.pg(box(-2.46,-.7,2.46,11.94)),lambda x,y:np.interp(grad(x,y),[-.7,.35,5.1,6.9,10.8,11.91],[10.421,10.276,12.913,12.96,15.065,15.817]),2.7)
 # The old laboratory floor falls distinctly below Xiuqi Road. Preserve this
 # level change behind the new boardwalk and the tall southern workshops.
 stamp(rect(-31.842,111.08,26.814,57.43,-.0176),6.672,6.52)
 stamp(va.riparian.buffer(3.871).intersection(box(-62,37,-37,137)),7.47,3.47)
 # The second residence has a retaining curb and a switchback slope.
 qd2=Frame(-230.911,-24.687,18.2,pi-1.464)
 stamp(qd2.pg(box(-16.73,-17.824,6.426,-9.922)),18.014,2.27)
 # The access bridge shown in the alumni diagram meets the south approach
 # one level above the downhill service road. Ease the fitted DEM under the deck.
 q5=Frame(-226.385,101.601,13.566,pi-1.46663)
 hl5=Frame(*q5.xyz(-25.257,6.51,0),q5.a-pi*.5-.02778)
 def approach5(x,y):return np.interp(hl5.inv(x,y)[1],[-30.311,-27.113,-26.548,-22.159,-20.881,-18.084,-13.11,-8.19,-4.,0.],[19.273,19.253,19.078,16.942,17.16,16.42,14.606,13.937,13.566,13.566])
 stamp(hl5.pg(box(-6.71,-27.611,6.71,-.328)),approach5,6.59)
 stamp(hl5.pg(box(-12.51,-6.781,12.35,1.226)),13.566,4.787)
 # Exact levels for the large courts and the two building forecourts.
 for g,h,fd in [(box(164,-379,346,-222),3.65,9),(box(218,-466,312,-394),2.55,6),(box(335,-480,383,-402),2.05,7),(track0.buffer(3),.95,9),(track1.buffer(2),27.2,8),(rect(-825,263,106,182,-.234),27.2,6),(sports['544331542'].buffer(3),27.2,8),(sports['543818291'].buffer(2.5),15.,6),(sports['233806573'].buffer(3),.15,10),(rect(-653,234,167,139,-.224),27.4,8)]:
  stamp(g,h,fd)
 # Carry Shuyang Road between the main plaza and Bochuan on a shallow
 # crossfall. The raw profile incorrectly concentrated more than a metre
 # of relief under one carriageway. The back of the library slopes down
 # beyond the terrace, on the south side of the reading wings.
 qm=Frame(262.,-253.4,3.65,.011)
 def courtgrade(x,y):
  v=qm.inv(x,y)[1]
  return np.interp(v,[-222,-146,-141,-138.8,-132.,-125.1,-120.],[3.396,3.396,3.471,3.544,3.679,3.627,3.65])
 stamp(qm.pg(box(-55.4,-221.21,55.93,-119.113)),courtgrade,14.791)
 stamp(qm.pg(box(-62.8,-144,60.418,-120.141)),courtgrade,13.347)
 stamp(qm.pg(box(-52.113,-224.623,54.87,-145.119)),3.396,8.338)
 # Plaza, reflecting pool and iris border. Preserve the approach up from the
 # south entrance on the old central path. Blend into the roadside bank.
 def libapproach(x,y):
  u,v=bca.inv(x,y)
  return np.interp(v,[-97,-82,-63,-42,-34,-26,10],[-3.142,-1.803,.43,2.975,3.396,3.396,3.396])
 stamp(bca.pg(Polygon([(-36,12),(-47,-8),(-28.13,-40.55),(14.71,-90.086),(55.18,-94.614),(55.134,7.27)])),libapproach,26.394)
 stamp(bca.pg(Polygon([(-55.25,17.245),(-55.75,-1.721),(-30.,-32.815),(-17.649,-37.61),(19.99,-34.91),(49.37,-27.174),(49.614,13.073)])),3.396,12.848)
 # Shoulder at the low service wing and surface bicycle bays. Keep the
 # public road graded beyond the west wall and the forecourt even.
 stamp(bca.pg(Polygon([(-98.,69.9),(-50.61,6.649),(-37.592,2.413),(-33.,53.817),(8.421,71.067),(-85.,71.34)])),3.396,13.26)
 stamp(bca.pg(box(-45.313,51.983,44.943,71.584)),3.396,4.697)
 stamp(bca.pg(box(13.018,-30.966,46.814,22.169)),3.396,6.961)
 # Fountain, level basin, shallow east and west transitions to existing footpaths.
 def poolgrade(x,y):
  u,v=bca.inv(x,y)
  return np.interp(u,[54.,58.81,74.83,105.34,119.,124.],[3.396,3.375,2.969,2.969,2.054,1.922])
 stamp(bca.pg(box(57.43,-16.243,119.122,71.692)),poolgrade,6.614)
 stamp(bca.pg(Point(90.484,11.482).buffer(11.381)),2.378,3.373)
 # Lingxi and the two west-campus reading gardens. The elevated lawn lies
 # over a car park. Keep a shallow fall toward its east parapet; the exposed
 # approaches beyond the deck meet the existing roads over the last 55 m.
 qlx=Frame(-690.7,243.5,27.4,radians(77.1))
 stamp(qlx.pg(box(-137.62,-35.67,-63.515,24.571)),27.4,19.356)
 stamp(qlx.pg(box(-53.44,-168.54,61.255,42.778)),27.4,6.331)
 stamp(qlx.pg(box(14.125,36.14,82.26,69.23)),27.4,14.122)
 def deckprofile(x,y):
  t=qlx.inv(x,y)[1]
  return np.interp(t,[-268.,-224.,-211.,-204.,-185.,-180.],[20.742,26.319,26.962,27.4,27.4,27.4])
 stamp(qlx.pg(box(-57.679,-213.817,55.058,-148.643)),deckprofile,21.458)
 stamp(qlx.pg(box(-12.081,-267.028,12.667,-211.113)),deckprofile,10.619)
 # Three shallow steps in the picture separate the dandelion lawn from the main court.
 stamp(qlx.pg(box(-39.04,-196.33,39.04,-113.317)),26.906,6.468)
 stamp(qlx.pg(box(-46.726,-131.154,46.726,-115.352)),26.899,6.9)
 # Keep the two side strips below their paving, including the six arc steps.
 stamp(qlx.pg(box(-46.746,-198.632,57.523,-124.157)),26.821,4.536)
 stamp(qlx.pg(box(36.275,-173.432,57.523,-117.967)),26.786,2.6)
 # Controlled yard for the curved chemistry court and connecting corridors.
 stamp(qlx.pg(unary_union([Point(201.515,-99.551).buffer(56.277),box(143.887,-137.527,249.838,-72.037),box(195.243,-166.19,354.647,-101.144),box(313.441,-171.681,380.547,-90.548)])),31.30,9.164)
 # Fan-shaped entrance at the chemistry court. The two circular flights
 # sit on a basement apron below the main court, connecting down to the road.
 stamp(qlx.pg(unary_union([box(120.76,-112.19,148.73,-86.97),Point(149.031,-100.72).buffer(19.8)])),28.046,9.037)
 stamp(qlx.pg(box(156.814,-133.711,183.713,-71.173)),31.30,6.84)
 stamp(qlx.pg(box(145.02,-118.543,151.01,-79.164)),28.089,2.72)
 stamp(qlx.pg(unary_union([box(136.23,-140.618,163.24,-110.883),box(147.614,-122.706,179.116,-105.492),box(129.117,-118.843,150.715,-82.703)])),28.047,4.91)
 # A flat stone apron at the south wall, rolling toward the lower gate.
 stamp(rect(615.73,-770.32,39.616,21.771,.0125),-5.145,10.73)
 stamp(va.xgradepath,va.xgrade,3.16)
 # The two western teaching courts are open to the sky. Remove the
 # roof-height remnants of the original raster inside their holes.
 for _k,_zz in [('1381605716',31.115),('Z09',19.712)]:
  _g=bldg[_k][0]
  stamp(Polygon(_g.exterior),_zz,3.91)
 stamp(rect(357.452,-327.261,39.16,40.337,.011),3.65,4.347)
 return newgategrade.correct(X,Y,northgrade.correct(X,Y,underplan.main(X,Y,weststage(X,Y,z))))
cache=Path('build/elevation.npy')
if not cache.exists() or cache.stat().st_mtime<max(Path(status26.__file__).stat().st_mtime,Path(newgategrade.__file__).stat().st_mtime,Path(northgrade.__file__).stat().st_mtime,Path(underplan.__file__).stat().st_mtime,Path(__file__).stat().st_mtime,Path(va.__file__).stat().st_mtime,Path(westsite.__file__).stat().st_mtime):np.save(cache,altitudes())
raster=np.load(cache)
def elev(x,y):
 u=max(0,min(W-1.001,(x-x0)/step));v=max(0,min(H-1.001,(y-y0)/step))
 i,j=int(u),int(v);u-=i;v-=j
 return float((raster[j,i]*(1-u)+raster[j,i+1]*u)*(1-v)+(raster[j+1,i]*(1-u)+raster[j+1,i+1]*u)*v)
def zgrid(x,y):return ndimage.map_coordinates(raster,[(y-y0)/step,(x-x0)/step],order=1,mode='nearest')
def watz(x,y):return 5.86+max(y-210,0)*.0068+min(y+2,0)*.012
def ground(k):
 pg=bldg[k][0];cx,cy=pg.representative_point().coords[0];return elev(cx,cy)
def addpath(p,w=4,name='',key=None):
 if isinstance(p,list):p=LineString(p)
 for j,line in enumerate(lines(p.intersection(surface_box))):
  if line.length>=3:roads[str(key or 'P'+str(len(roads)))+('+'+str(j)if j else '')]=(line,w,name)
surface_box=box(-1320,-1100,1320,1220)
roads={}
underroads=[]
bunion=unary_union([p for p,d in bldg.values()])
for k,(c,d)in ws.items():
 if 'highway'not in d or len(c)<2:continue
 l=LineString(c)
 if not l.intersects(surface_box):continue
 h=d['highway']
 w={'steps':2.35,'primary':18,'secondary':10.5,'secondary_link':6,'residential':8.2,'tertiary':9.8,'service':4.8,'footway':2.4,'living_street':6.8,'cycleway':2.4,'path':2.2}.get(h,6)
 if k in ['31159412','33126278','1108279698','33126280','33126631','176050692','544369550','33126275','33126282','1123482445','33126279','176050693','33126627']:w=10.8 if k!='31159412'else 15
 if k=='176050692':
  w=12.14
  # Surveyed trunk of the bridge. Keep the transitions tangent at the two ramps.
  l=va.xiuyuan
 if k=='544369550':
  l=LineString([(-34.48722,227.72),(31.36385,228.126),(55.917,227.686),(195.01113,229.0848)])
 if k in ('1451564192','1451564193'):
  l=l.intersection(box(-1320,227.7,1320,1220))
 if k=='1123482445':
  w=7.18
  l=LineString([(168.3,-365.1),(128.5,-369.2),(118.6,-364.1),(59.1,-204.4),(44.3,-174.9),(-28.6,-85.5),(-46.2,-29.8),*list(va.riparian.coords)[::8],(-36.8,227.72)])
 if k in ("176050688","1138698258"):
  l,*more=lines(underplan.green(k,l))
  underroads.extend((s,w,'博远路',k+'+'+str(i+1))for i,s in enumerate(more))
 if k in ('31305886','33174904'):continue  # older centreline crosses the 2019 arts complex
 if h=='living_street' and not d.get('name') and k.startswith(('54436','89409')):w=5.6
 addpath(l,w,('修齐路' if k=='1123482445' else '修远路' if k in ('176050692','544369550') else d.get('name','')),k)
# Surveyed roads are supplemented by footpaths, west campus green axes and service loops.
for co,wid in [
 ([(-943,102),(-932,10),(-915,-141),(-808,-168),(-654,-192),(-508,-165)],7),
 ([(-796,119),(-823,3),(-786,-2),(-755,-147),(-753,-168)],6),
 ([(-919,10),(-811,-4),(-618,-48),(-513,-70)],5),
 ([(-698,313),(-653,341),(-464,309)],4),
 ([(-664,355),(-628.37,326.19),(-592.025,308.339),(-617.863,195.072),(-640.59,94.72),(-669,1),(-685,-47)],4),
 ([(-614,81),(-579,185),(-566.239,189.264),(-523.207,179.419),(-487.107,163.181),(-433,188)],5),
 ([(-445,74),(-498,-48),(-535,-170),(-735,-204),(-902,-167),(-954,-78),(-955,115)],7),
 ([(-840,383),(-817,489),(-775,506),(-633,469),(-572,471),(-521,540)],5.2),
 ([(-860,536),(-829,588),(-704,565),(-563,546),(-514,526)],7),
 ([( -829,588),(-810,660),(-790,705)],5.213),
 ([(-355,230),(-268,219),(-223,211),(-229,181)],3.6),
 ([(-268,175),(-324,116)],4.5),([(-380,-119),(-415,-150),(-399,-307),(-283,-310)],5.5),
 ([(-303,-216),(-378,-211),(-417,-207)],6),([(-40,-386),(77,-370),(147,-401)],6),
 ([(52,-117),(55,-197),(46,-220),(23,-297),(-38,-297)],4.4),
 ([(54,-198),(130,-201),(153,-197),(282,-192),(410,-192)],3),
 ([(137,-206),(147,-270),(158,-312),(202,-346),(221,-355)],4.0),
 ([(133,-100),(134,-21),(132,58)],4),
 ([(72,-26),(73,-116),(74,-197)],3),
 ([(202,-21),(193,-47),(196,-99)],3.6),([(308,-107),(284,-78),(285,-20)],3),
 ([(97,240),(46,235),(-34,235.67)],3.1),
 ([(306,215),(398,230),(409,183),(408,43),(419,-9)],3),
 ([(279,-102),(299,-196),(413,-195)],3),([(130,-386),(183,-385)],7),
 ([(321,-548),(383,-554),(392,-630),(514,-639)],3.5),
 ([(387,-387),(386,-470),(388,-555),(405,-616)],5.8),
 ([(528,-384),(529,-467),(527,-565),(535,-625),(547,-642)],5.9),
 ([(533,-426),(672,-428)],5),([(645,-429),(650,-591),(675,-613)],6.5),
 ([(528,-573),(675,-573)],3.5),([(404,-387),(411,-403),(515,-399),(528,-388)],2.6),
 ([(333,268),(376,262),(456,265),(494,303),(498,385),(498,447)],4),
 ([(519,65),(786,127)],3),([(532,461),(571,427),(574,266)],3.6),
 ([(773,347),(831,298),(887,214),(965,153)],3.6),([(789,-20),(868,-90),(884,-138)],4),
 ([(491,615),(453,648),(340,646),(295,656),(195,675),(147,696)],5.3),
 ([(135,700),(113,766),(135,852),(264,864),(425,853),(473,861)],5.2),
 ([(505,755),(585,750),(698,764),(718,825),(692,863),(536,873),(493,854)],5.2),
 ([(391,712),(362,800),(402,858)],4.4),([(111,807),(268,790),(352,799),(481,822)],4),
 ([(169,728),(182,622),(225,559)],5.2)]:
 addpath(co,wid)
for co,wid in westsite.roads():addpath(co,wid)
for r01 in underroads:addpath(*r01)
for _side in [-1,1]:addpath(underplan.lane(_side),9.41,'中心地下停车场',key='地下车库'+str(_side))
if 'P451'in roads:
 r0,w0,n0=roads['P451']
 r0=r0.difference(underplan.place(box(-50.,-291.,52.,-194.597)))
 roads['P451']=(max(lines(r0),key=lambda p:p.length),w0,n0)
if 'P448' in roads:roads.pop('P448')
# Follow the graded apron along the north of the platform, and keep the
# internal site passages unpaved during the phase-III exterior works.
if '176050687' in roads:
 _nside,_wside,_sname=roads['176050687']
 _co=list(_nside.coords)
 _seam=LineString([_co[0],westsite.xy(133,-170.537),westsite.xy(180,-169.38),westsite.xy(291,-169.38),*_co[3:]])
 roads['176050687']=(_seam,_wside,_sname)
if 'P451' in roads:
 _piece,_wside,_sname=roads['P451']
 _co=list(_piece.coords);roads['P451']=(LineString([westsite.xy(194,-169.38),*_co[1:]]),_wside,_sname)
for _id0 in ('P501','P503','P504'):
 if _id0 in roads:roads.pop(_id0)
for _i0,(_rp,_rw)in enumerate(status26.extra_roads()):addpath(_rp,_rw,key='接路'+str(_i0))
pavers=[
 box(195,-373,333,-254),box(150,-344,347,-309),box(204,-384.2,319,-339),bca.pg(box(-48.12,43.715,45.382,73.969)),bca.pg(box(-34.26,2.942,34.261,50.56)),
 bca.pg(box(63.671,-10.839,114.53,68.193)),underplan.place(box(-43.764,-196.183,52.247,-36.131)),rect(-692,244,88,146,-.226),
 rect(-552,423,87,84,-.23),rect(-674,-104,156,100,-.214),rect(-833,-56,126,128,-.204),
 box(320,397,498,570),box(519,444,652,577),box(419,-15,507,243),box(550,-80,739,29),
 box(57,99,196,222),box(537,-569,646,-428),box(530,-713,681,-648),
 box(205,-190,280,-157),box(88,-104,175,-72),box(330,15,381,88),
 Point(-398,178).buffer(38),Point(-700,42).buffer(25),rect(-90,191,76,25,.087)]
# Main paths and building pads are tessellated into the ground, not floating decals.
def clean(g):return set_precision(g.buffer(0),.04)
def paths():
 core=unary_union([l.buffer(w*.5,quad_segs=4) for l,w,n in roads.values()if w>=4.25])
 walks=unary_union([l.buffer(w*.5,quad_segs=4)for l,w,n in roads.values()if w<4.25])
 pavements=unary_union([core.buffer(2.3,quad_segs=4),walks,bunion.buffer(2.0,quad_segs=3)])
 core=core-bunion.buffer(.65)-va.archbox(-34,-10,34,10)
 pavements=pavements-va.archbox(-34,-10,34,10)
 walks=walks.union(va.up_bank.buffer(1.45)).union(va.west_bank.buffer(1.18))
 pavements=pavements.union(walks)
 return clean(core),clean(pavements),clean(unary_union(pavers))
roadpg,walkpg,plazapg=paths()
tank_frame=Frame(25.7,91.965,8.5,.03943)
def create_ground():
 t0=time.time()
 # Constrained triangulation uses the same topological edges on both sides of each seam.
 coast=waters.buffer(.45)
 layers=[
 ('地貌 · 临近街区','park',surface_box),('地貌 · 校园草坡','grass',boundary),('地貌 · 北部山坡','forest3',Polygon([(-1030,302),(-517,410),(-200,982),(-765,1160),(-1150,835)]).intersection(camp)),
 ('建筑散水与人行步道','path',walkpg),('校园广场与石铺地','pavers',plazapg),('机动车路网','asphalt',roadpg),('场地边界','courtred',athletes),('河床','moss',coast)]
 layers=[(n,m,clean(g.intersection(surface_box).simplify(.13)))for n,m,g in layers]
 outlines=shapely.union_all([g.boundary for n,m,g in layers]+[clean(underplan.notches).boundary],grid_size=.04)
 coords=[];segs=[]
 for line in lines(outlines):
  p=np.array(segmentize(line,4.5).coords);i=len(coords);coords.extend(p)
  segs.extend((j,j+1) for j in range(i,len(coords)-1))
 gridY,gridX=np.mgrid[-1096:1217:5.,-1316:1317:5.]
 coords.extend(np.column_stack([gridX.ravel(),gridY.ravel()]))
 for x in [-35.13,-34,-33.8,33.8,34,35.13]:
  for y in np.linspace(-9.36,9.36,20):coords.append(move2(*va.bridge_origin,va.bridge_yaw,x,y))
 import westgrade
 coords.extend(northgrade.points())
 coords.extend(newgategrade.points())
 coords.extend(westgrade.seeds())
 coords.extend(underplan.points())
 for i in np.arange(129.,181.,2.373):
  for j in np.arange(-140.,-77.,2.341):coords.append(underplan.pos(i,j))
 for rr in [10.72,12.35,14.2,16.1]:
  coords.extend([bca.xy(x,y) for x,y in circle(90.484,11.482,rr,58)])
 for _u in [-47.,-44.213,-41.1,-36.08,36.06,39.2,47.06,49.7,55.35,57.511]:
  for _v in np.arange(-197.,-121.,4.125):coords.append(_lq.xy(_u,_v))
 # Closely sampled lake and bridge contours anchor the stone edge to the triangulated ground.
 for outline in (waters.buffer(1.64),waters.buffer(-1.56),va.west_run.buffer(2.33),va.west_run.buffer(1.17)):
  for line in lines(outline.boundary):
   coords.extend(np.array(segmentize(line,1.3).coords))
 yy0,xx0=np.mgrid[-24:225:1.5,-239:-45:1.5];coords.extend(np.column_stack([xx0.ravel(),yy0.ravel()]))
 for qx,wide,deep in [(Frame(132.87,-76.03,4.45,.01489),114.82,-24.5),(Frame(214.363,-163.32,4.217,.00715),114.82,-24.5),(Frame(-114.593,-123.574,15.817,1.6725727),117.4,-23.5)]:
  for dv in [2.1,0,-2,-4]:
   coords.extend([qx.xy(xi,dv+deep)for xi in np.arange(-.5*wide,.5*wide,2.0)])
 qg=Frame(*Frame(-114.593,-123.574,15.817,1.6725727).xyz(0,-16.324,0),1.6725727+.008131)
 qs=Frame(*qg.xyz(60.3,-18.1,0),qg.a-atan2(3.5,18.1))
 for x in [-1.78,-1.4,-.7,.7,1.4,1.78]:
  coords.extend(qs.xy(x,y)for y in np.arange(-1,13,.6))
 h5=Frame(*Frame(-226.385,101.601,13.566,pi-1.46663).xyz(-25.257,6.51,0),pi*.5-1.46663-.02778)
 for x in np.arange(-4.1,4.21,1.374):
  coords.extend(h5.xy(x,y)for y in np.arange(-28.,-8.,.458))
 for row in [hcp.entry.buffer(1.02),hcp.entry,hcp.greenbeds]:
  for line in lines(row.boundary):
   coords.extend([hcp.world(x,y)for x,y in segmentize(line,1.31).coords])
 for xx in np.arange(6.349,19.237,1.258):
  for yy in np.arange(13.037,37.91,1.491):coords.append(hcp.world(xx,yy))
 for geo in [va.xgradepath,va.xgradepath.buffer(.751),va.xiuyuan.buffer(6.07,join_style=2)]:
  for ln in lines(geo.boundary):coords.extend(np.asarray(segmentize(ln,.974).coords))
 for g in (va.nameterrace,va.nameterrace.buffer(.314),va.namegreen):
  for ln in lines(g.boundary):coords.extend(np.array(segmentize(ln,.256).coords))
 for xx in np.arange(-81,-61,.39):
  for yy in np.arange(8.22,19.34,.404):coords.append((xx,yy))
 # Keep the water tank clear of the exterior terrain. Support both edges of its foundation.
 for l,w in [(80.299,3.782),(80.352,3.845),(80.469,3.962),(81.352,4.884)]:
  coords.extend(np.array(segmentize(tank_frame.pg(box(-w,-l,w,l)).exterior,1.49).coords))
 v,ii=np.unique(np.round(np.array(coords),3),axis=0,return_inverse=True)
 seg=ii.ravel()[np.array(segs)];seg=seg[seg[:,0]!=seg[:,1]]
 tr=triangle.triangulate(dict(vertices=v,segments=seg),'pQ')
 v=tr['vertices'];t=tr['triangles'];mid=v[t].mean(axis=1)
 ids=np.zeros(len(t),dtype=np.int8)
 for j,(_,m,g)in enumerate(layers[1:],1):
  shapely.prepare(g);ids[contains_xy(g,mid[:,0],mid[:,1])]=j
 # Keep the cut between the descending lanes and the deck open at the portal.
 good=~contains_xy(clean(underplan.notches),mid[:,0],mid[:,1])
 t=t[good];ids=ids[good]
 zz=zgrid(v[:,0],v[:,1])
 ind=(v[:,0]>=-269)&(v[:,0]<50)&(v[:,1]>-227)&(v[:,1]<=493)
 q=v[ind];pts=shapely.points(q)
 dist=shapely.distance(waters.boundary,pts)
 wet=contains_xy(waters,q[:,0],q[:,1])
 control=np.maximum(0,1-np.maximum((dist-1.25)/1.2,0))
 wl=5.86+np.maximum(q[:,1]-210,0)*.0068+np.minimum(q[:,1]+2,0)*.012
 zb=wl+np.where(wet,-np.minimum(np.maximum(dist,.15)*.83,1.4),np.minimum(dist*.365,.61))
 zz[ind]=zz[ind]*(1-control)+zb*control
 mask=contains_xy(va.west_run.buffer(2.2),v[:,0],v[:,1]);zz[mask]=np.minimum(zz[mask],6.678)
 # Blend the planted edge of the stone terrace down to the water rather
 # than leaving a raised pedestal. Respect the kerb elevation at the track.
 xy=(v[:,0]>-84.)&(v[:,0]<-54.)&(v[:,1]>-.46)&(v[:,1]<24.)
 p=shapely.points(v[xy]);ds=shapely.distance(va.nameterrace,p)
 dl=shapely.distance(waters,p);dr=shapely.distance(va.west_run,p)
 w=np.clip(1.-np.maximum(0.,ds-.531)/1.117,0.,1.)
 high=6.772-.014*np.minimum(ds,1.6)-.088*np.clip((2.48-dr)/.531,0,1)
 high=np.minimum(high,5.856+dl*.547)
 zz[xy]=zz[xy]*(1.-w)+high*w
 # Steeper bank immediately below the two running-track kerbs.
 dry=shapely.distance(va.west_run,pts)
 rise=np.clip((2.793-dry)/.594,0,1)*np.clip((2.52-dist)/.584,0,1)
 rise[wet]=0.
 shelf=np.minimum(6.669,wl+dist*1.259)
 zz[ind]=np.maximum(zz[ind],rise*shelf+(1.-rise)*zz[ind])
 # The main running path rises gradually to the west terrace before the
 # Alumni Centre. Keep the verge close to the track, and expose the pond bank.
 pp=shapely.points(q)
 st=shapely.line_locate_point(va.west_run,pp)
 xx=np.maximum(.0,np.minimum(1.,np.minimum((st-17.612)/32.1,(116.339-st)/29.333)))
 dz=.632*xx**2*(3.-2.*xx)
 level=6.727+dz;f=np.clip((3.919-dry)/1.749,0.,1.)*np.clip(xx*6.,.0,1.)
 f[wet]=0.
 zz[ind]=np.maximum(zz[ind],(1.-f)*zz[ind]+f*np.minimum(level,wl+dist*1.254))
 for g in [va.archbox(33.94,-8.5,42.2,8.5),va.archbox(-48.1,-8.5,-33.94,8.5)]:zz[contains_xy(g,v[:,0],v[:,1])]=10.69
 zz[contains_xy(va.archbox(-33.91,-13.31,33.91,10.85).difference(waters.buffer(.45)),v[:,0],v[:,1])]=6.596
 mask=contains_xy(va.xgradepath.buffer(.021),v[:,0],v[:,1]);zz[mask]=va.xgrade(v[mask,0],v[mask,1])
 zz=underplan.main(v[:,0],v[:,1],weststage(v[:,0],v[:,1],zz))
 tank_floor=tank_frame.pg(box(-3.897,-80.422,3.897,80.422))
 zz[contains_xy(tank_floor,v[:,0],v[:,1])]=4.08
 zz=westgrade.cuts(v[:,0],v[:,1],zz)
 zz=northgrade.correct(v[:,0],v[:,1],zz)
 zz=newgategrade.correct(v[:,0],v[:,1],zz)
 vv=np.column_stack([v,zz])
 global terrain_seam, terrain_tri, terrain_pts
 terrain_pts,terrain_tri=vv,t
 border=(np.abs(v[:,0])>=1320-.0005)|(v[:,1]<=-1100+.0005)|(v[:,1]>=1220-.0005)
 terrain_seam=vv[border].copy()
 # First pass: every face shares one clay material, then the submeshes are assigned in place.
 mlist=[]
 for j,(n,m,pg0)in enumerate(layers):
  tt=t[ids==j]
  if not len(tt):continue
  q,qq=np.unique(tt.ravel(),return_inverse=True)
  name=n;me=bpy.data.meshes.new(name)
  me.from_pydata(vv[q].tolist(),[],qq.reshape(-1,3).tolist());me.materials.append(mats['limestone']);me.polygons.foreach_set('use_smooth',np.ones(len(tt),dtype=bool));me.update()
  ob=link(bpy.data.objects.new(name,me),SITE if j<3 or j==7 else PATHS)
  mlist.append((ob,m));rec.facecount+=len(tt)
 rec.take('拼接高程瓦片，沿地貌建立三角网',12,True,True)
 for i,(ob,m) in enumerate(mlist):
  ob.data.materials[0]=mats[m]
  if rec.stream:
   from kernel import pending
   pending.append((ob,ob.users_collection[0].name))
  rec.take(['区分校外近景地貌','接合东西校区与北山地块','修整西北侧山坡','划出步道和建筑散水','嵌入广场和平台','沿道路中心线生成路面','预留田径场与球场基底','沿岸线下挖河床'][i],7)
 print('TIN',len(t),round(time.time()-t0,2),flush=True)
def water_surface():
 for name,g in [('凌水河',river),('凌水湖',lake),('荷花池与莲花池',va.glasspond)]:
  b=Mesh()
  for pg0 in parts(shapely.GeometryCollection([g.intersection(box(-500,low,110,high))for low,high in [(-320,-2),(-2,210),(210,580)]])):
   p,tt=tri(pg0)
   i=len(b.v);b.v.extend((x,y,watz(x,y))for x,y in p)
   for a,j,c in tt:b.face((a+i,j+i,c+i),'water',True)
  b.emit(name+' · 水面',WATER)
  rec.take('调整'+name+'水面与岸线的高差',7)
 b=Mesh()
 for ring in lines(waters.simplify(.52).boundary):
  p=segmentize(ring,2.5).coords
  for (x,y),(xx,yy)in zip(p,p[1:]):
   if -15<=y<=176 or va.glasspond.distance(Point(x,y))<1.05:continue
   z=watz(x,y);zz=watz(xx,yy)
   b.poly([(x,y,z-1),(xx,yy,zz-1),(xx,yy,zz+.74),(x,y,z+.74)],'stone')
   b.beam((x,y,z+.76),(xx,yy,zz+.76),.55,'curb',.22)
 b.emit('驳岸 · 分段石压顶',WATER)
 rec.take('沿河布置石砌驳岸和压顶',6)
def hillside():
 global farterrain
 # Single constrained surface around the campus. The vertices on the inner collar
 # are the *actual* outer boundary of the ground TIN, sorted around that rectangle.
 G=Mesh()
 border=terrain_seam[np.argsort(np.arctan2(terrain_seam[:,1]-60,terrain_seam[:,0]))]
 n=len(border)
 segs=[(i,(i+1)%n)for i in range(n)]
 outer=box(-4750,-6310,6550,4820)
 out=np.array(segmentize(outer.exterior,50.).coords[:-1]);m=len(out)
 segs.extend((n+i,n+(i+1)%m)for i in range(m))
 yy,xx=np.mgrid[-6300:4803:30,-4725:6541:30]
 ok=(np.abs(xx)>1327)|(yy<-1108)|(yy>1229)
 pts=np.concatenate([border[:,:2],out,np.column_stack((xx[ok],yy[ok]))])
 dat=triangle.triangulate(dict(vertices=pts,segments=np.asarray(segs),holes=np.array([[0.,0.]])),'pQ')
 v=dat['vertices'];triangles=dat['triangles']
 x,y=v.T
 dist=np.maximum(np.abs(x)-1320,np.abs(y-60)-1160)
 f=np.clip(dist/86.,0,1);f=f*f*(3-2*f)
 # DEM at the native resolution, filtered to eliminate single-pixel spikes.
 zz=rawdem(x,y)*f+zgrid(x,y)*(1-f)
 assert np.max(np.abs(v[:n]-border[:,:2]))<.002
 zz[:n]=border[:,2]
 # A sea surface just over datum zero covers the DEM ocean cells.
 zz=np.where((zz<-11.72)&(dist>63),-13.27,zz)
 farterrain=(np.column_stack([x,y,zz]),triangles)
 G.v=farterrain[0].tolist()
 for fc,h in zip(triangles,zz[triangles].mean(axis=1)):
  m='forest' if h>75 else 'forest2' if h>48 else 'forest3' if h>29 else 'park'
  G.face(tuple(fc),m,True)
 print('JOIN TIN',n,len(v),len(triangles),'HEIGHT ERROR',float(np.max(np.abs(zz[:n]-border[:,2]))),flush=True)
 G.emit('大连丘陵 · 远景高程',CITY)
 G=Mesh();G.block(200,-1500,-13.3,18000,17600,1.22,'ocean');G.emit('黄海 · 远景海面',CITY)
 rec.take('延展近山与远处的海面',8)
def base():
 rec.chapter('凌水的地形','TERRAIN',(0,28,11),3150,61,-72,23,13,.25)
 create_ground();water_surface();hillside()
