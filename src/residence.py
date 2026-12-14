"""West Hill. The footprint of Residence 7 is registered directly to the road
in front of the building. The lane and dormitories occupy different terraces.
"""
from halls import *
from motion import action,translate_keys
from treeform import leaf_template
from arbor import foliage,stats_trees
Q7=Frame(-114.593,-123.574,15.817,1.6725727)
D7=LIFE+'/西山 · 七舍与银杏路'
D8=LIFE+'/西山 · 八舍'
DD=LIFE+'/西山 · 生活区'
western=['543818287','543818288','543818289','543818282','543818283','543818284','543818285']
zz7=.056
def hallred():
 hallfinishes()
 if 'dormsolid'in mats:return
 brickkit('dormsolid',['a94f35','af5944','aa533c','a04937','ad5138','9c4937','a55342','994736'],'b17a60',.237,.076,.007,.724)
 for k,c in {'dormcream':'f4e8db','dormplaster':'a48e7a','dormstone':'877e79','dormdoor':'613622','dormbrick':'b65339','dormred':'943e30','dormtrim':'e1d1be','dormroof':'485465','dormiron':'304043','dormochre':'c8a879','dormblue':'196492','dormwood':'6b4f38','dormedge':'8c4a2f','dormash':'88847e','dormasphalt':'5c5340','dormgrey':'827f79','dormunder':'737675','dormcut':'899097','dormblock':'8a8c87','dormfront':'929599'}.items():
  material(k,c,.731,.043,0,.177 if k!='dormasphalt'else .764,14.36 if k!='dormasphalt'else 3.13,.002)
 for j,c in enumerate(['627785','415368','525f68','6b8186','58667e','45555e','667682','546975','344357','323c49']):
  material('dormwin'+str(j),c,.18,.423,0,.071,2.612,.0008,True)
def westwing(k,number,detail=0):
 hallred()
 p,d=bldg[k];rr=Random(281+number*711)
 rect0=p.minimum_rotated_rectangle;co=list(rect0.exterior.coords)
 sizes=sorted([(math.dist(a,b),math.atan2(b[1]-a[1],b[0]-a[0]))for a,b in zip(co,co[1:])])
 w,ang=sizes[-1];dep=sizes[0][0]
 q=Q7 if number==7 else Frame(*rect0.centroid.coords[0],ground(k),ang%pi)
 w=min(109.3,w)
 name='西山'+str(number)+'舍'
 folder=(D7+'/01 · 宿舍' if number==7 else DD+'/'+name)
 item=info(k,'按公开轮廓、同组建筑立面和校园图估建。楼层与窗洞位置以现场为准。')
 item['参考']='https://gach.dlut.edu.cn/info/1077/23215.htm'
 if number==7:rec.chapter('西山七舍','WEST HILL · SEVEN',q.xyz(0,-4,7),123,21,-73,39,7,.28)
 def done(b,label,note):
  o=q.put(b,name+' · '+label,folder,info=item)
  metres(o)
  if number==7:rec.take(note,6)
 floors=6;floor=3.089;h=floors*floor+.422
 front=-(dep*.5-.496);back=-front
 bays=2*round(w/6.89);dx=(w-1.412)/bays;xs=(np.arange(bays)-(bays-1)*.5)*dx
 ww=dx*.546;wh=1.817
 b=Mesh()
 b.block(0,0,-2,w+.111,dep-.793,2.617,'dormstone')
 if detail:
  # True recessed windows on the face of Residence 7.
  b.block(0,.47,.41,w,dep-2.047,h-.477,'dormsolid')
  holes=[]
  for j,x in enumerate(xs):
   for level in range(floors):
    if level==0 and abs(x)<3.:continue
    holes.append(rectangle(x,1.371+floor*level,ww,wh))
  holes.append(rectangle(0,.451,4.885,2.882))
  i0=len(b.v)
  punched(b,w,h-3.109,holes,'dormsolid',depth=.784,z=.424,detail=1 if number==7 else 0,limits=box(-32.335,.3,47.955,4.675))
  solid_xz(b,rectangle(0,h-2.715,w,2.751)-unary_union(holes),0,.785,'dormcream')
  place(b,i0,0,front)
  b.block(0,back-.384,.478,w,.833,h-.483,'dormsolid')
  for s0 in [-1,1]:
   b.block((w*.5-.316)*s0,0,.453,.635,dep-.965,h-.47,'dormsolid')
 else:
  b.block(0,0,.437,w,dep-.99,h-.432,'dormsolid')
 b.block(0,0,h-.019,w+.916,dep-.086,.374,'dormtrim')
 # Dark low-pitched hip roof with a thin return, gutter, ridge cap and roof access penthouse.
 b.block(0,0,h+.271,w+.974,dep-.013,.176,'dormcream')
 u=w*.5+.458;v=dep*.5;z=h+.441;rise=1.266
 top=[(-u+v,0,z+rise),(u-v,0,z+rise)]
 for d0 in [-1,1]:
  b.poly([(-u,d0*v,z),(u,d0*v,z),top[1],top[0]][::-d0],'dormroof')
  b.poly([(d0*u,-v,z),(d0*u,v,z),top[1 if d0>0 else 0]][::d0],'dormroof')
  for s0 in [-1,1]:b.beam((s0*u,d0*v,z),top[1 if s0>0 else 0],.11,'slate',.14)
  if detail:
   for x in np.arange(-u+v,u-v,.561):b.beam((x,d0*v,z+.006),(x,0,z+rise+.008),.022,'slate',.015)
 b.beam(*top,.156,'slate',.173)
 # Upper stair enclosure and masonry chimneys.
 b.block(0,.337,h+.15,5.993,3.346,2.437,'dormsolid')
 b.block(0,.336,h+2.557,6.298,3.742,.164,'dormcream',top='zinc')
 ribbon(b,0,-1.384,h+1.394,3.819,.893,4,0,'steelglass','dormcream')
 for d0 in [-1,1]:
  for j in range(6):
   x=d0*(8.096+j*(u-13)/6)
   b.block(x,2.183,h+.826,.97,.764,1.145,'dormred')
   b.block(x,2.183,h+1.931,1.159,.891,.111,'dormstone')
 done(b,'屋面与主体','勾勒宿舍轮廓，在灰蓝色屋面上加砌通风帽与楼梯间')
 for face in [1,-1]:
  b=Mesh()
  for z0,h0 in [(.49,.21),(h-floor-.11,.142),(h-.341,.146)]:
   b.block(0,-.036,z0,w+.097,.217,h0,'dormtrim')
  if number==2:
   # W8 revised forecourt detail. Horizontal grey split-face courses under the red brick.
   b.block(0,-.019,.12,w,.038,3.462,'dormunder')
   for iz in range(14):
    for ix in range(-72,73):
     xx=(ix+(iz%2)*.5)*.572
     if abs(xx)+.277>w*.5:continue
     z0=.154+iz*.239
     if abs(xx)<2.451 and face>0:continue
     b.block(xx,-.037,z0,.557,.052,.227,rr.choice(['dormcut','dormblock','dormfront','dormgrey']))
   b.block(0,-.093,.171,w,.23,.209,'dormgrey')
   b.block(0,-.043,3.443,w+.037,.207,.167,'dormcream')
  if not detail or face<0:b.block(0,-.008,h-floor-.032,w,.082,floor+.037,'dormcream')
  for j,x in enumerate(xs):
   for lv in range(floors):
    if face>0 and lv==0 and abs(x)<3:continue
    z=1.371+floor*lv;c='dormwin'+str(rr.randrange(10))
    if detail and face>0:
     framed(b,x,z,ww,wh,[c,'dormwin4'],.173,'dormcream',2,(.697,),'dormcream',rr.uniform(.277,.514)if rr.random()<.151 else 0,rr.random()<.061,True,.061)
     if lv==0:
      for v in np.arange(-ww*.5+.116,ww*.5,.146):b.block(x+v,-.11,z,.018,.022,wh,'iron')
      b.block(x,-.116,z+.674,ww,.031,.023,'iron')
    else:win(b,x,0,z,ww,wh,c,'dormcream',0,2 if (detail or (number==2 and lv<=1))else 1)
    if j%2==0 and j not in (bays//2,bays//2-1):
     if detail or lv>2 or number==2:
      x0=x+dx*.47
      if detail or number==2:conditioner(b,x0,-.235,z+.448,.803,'dormcream',face>0)
      else:
       b.block(x0,-.177,z+.276,.676,.333,.478,'dormcream')
       b.block(x0,-.35,z+.367,.461,.021,.297,'grey')
   if j%5==0:
    x0=x-.466*dx
    if detail:drainpipe(b,x0,-.116,.322,h-.061,face>0)
    else:b.block(x0,-.091,.354,.166,.17,h-.049,'palealum')
   if j%2 and detail:
    b.cyl(x-dx*.336,-.142,.466,.034,h-1.074,'h1pipe',6)
  if face>0:
   # The entrance is centred on the long side as in the campus map.
   b.block(0,.318,.561,4.882,.128,2.913,'dormiron')
   for j in range(4):
    x=(j-1.5)*1.139
    b.block(x,.048,.574,1.129,.096,2.642,'dormiron')
    b.block(x,-.008,.784,.964,.071,2.212,'dormwin9')
    b.block(x,-.067,1.861,.97,.025,.071,'dormred')
    if j in [1,2]:b.cyl(copysign(.137,x),-.112,1.161,.026,.892,'inox',8)
   b.block(0,-.729,3.241,6.092,2.229,.334,'dormstone',top='zinc')
   b.block(0,-.881,3.536,6.208,2.313,.097,'dormcream')
   for u0 in [-1,1]:
    b.block(2.757*u0,-1.336,.553,.239,.264,2.821,'dormstone')
    b.block(2.747*u0,-.048,.44,.646,.362,2.974,'dormplaster')
   if number==2:
    for j0 in range(8):
     b.block((j0-3.5)*.848,-1.918,3.629,.161,.162,.877,'h1cream')
    for h0 in [3.717,4.409]:
     b.block(0,-1.918,h0,6.12,.16,.14,'h1cream')
    for j0 in range(7):
     u=(j0-3.)*.848
     b.block(u,-1.918,3.814,.697,.117,.31,'dormred')
     b.cyl(u,-1.967,4.077,.082,.32,'h1stone',10,.037)
   sign(b,'西山'+str(number)+'舍',0,-1.863,3.406,1.854,.251,'dormcream',.034)
   b.block(0,-.716,-.26,6.221,1.913,.822,'h1floor')
   stepbase(b,0,-2.772,.171 if detail else -.086 if number==2 else .021,6.22,1.123,.394 if detail else .651 if number==2 else .545,3 if detail else 5 if number==2 else 4,'stonecold',hand=detail)
   b.block(3.317,-.051,2.091,.529,.163,.642,'dormblue')
   sign(b,str(number),3.316,-.137,2.405,.173,.381,'white',.021)
  place(b,0,0,front if face>0 else back,0,0 if face>0 else pi)
  done(b,'门前立面' if face>0 else '背立面',('设置首层入口、玻璃门和白窗套，再装空调支架' if face>0 else '补上背阴侧窗组和成排落水管'))
 b=Mesh()
 for d0 in [-1,1]:
  i=len(b.v)
  b.block(0,0,.5,4.111,.26,h-.491,'dormplaster')
  for l in range(floors):
   z=.517+floor*l
   ribbon(b,0,-.164,z+.154,2.245,2.352,3,0,'dormwin7','dormcream',split=.788)
   if not l:continue
   b.block(0,-.571,z,3.152,1.016,.197,'dormcream')
   b.block(0,-1.031,z+.175,3.194,.145,.507,'dormcream')
   for s0 in [-1,1]:b.block(1.467*s0,-.577,z+.175,.137,1.021,.501,'dormcream')
   for u0 in [-1,1]:
    for h0 in [.74,1.161]:b.beam((1.465*u0,-.174,z+h0),(1.465*u0,-1.055,z+h0),.041,'dormcream')
   b.beam((-1.464,-1.026,z+1.146),(1.464,-1.026,z+1.146),.056,'dormcream')
   for u0 in np.arange(-1.43,1.44,.143):b.block(u0,-1.044,z+.64,.026,.027,.526,'dormcream')
  b.block(0,.027,h-.454,dep-.926,.243,.355,'dormcream')
  b.block(5.036,-.063,3.32,.921,.207,1.127,'dormred')
  sign(b,str(number),5.036,-.174,3.887,.498,.831,'dormcream',.031)
  place(b,i,d0*w*.5,0,0,d0*pi*.5)
 done(b,'端部阳台','根据照片外挑端部阳台，用栏杆封边')
 return q,w,dep

# End of the row. The lower eighth dormitory steps down towards the river.
def eight():
 hallred()
 k='543818286';pg1,d=bldg[k]
 q=Frame(-70.058,-118.067,10.874,-1.43469);rr=Random(78172)
 rec.chapter('西山八舍','WEST HILL · EIGHT',q.xyz(1,0,7),126,32,69,26,5,.26)
 def done(b,label,note):
  o=q.put(b,'西山八舍 · '+label,D8,info=info(k,'按东侧轮廓和7舍定位图补建，楼层和细部估算'))
  metres(o);rec.take(note,5)
 b=Mesh()
 patches=[(-43.25,-9.704,-3.966,4.481,5),(-29.873,4.466,-4.669,9.887,5),(-3.976,-4.739,53.305,6.226,4)]
 for lo,down,hi,up,levels in patches:
  w=hi-lo;d=up-down;top=levels*3.312+.432
  x=(lo+hi)*.5;y=(down+up)*.5
  b.block(x,y,-1.897,w,d,top+1.877,'dormsolid')
  b.block(x,y,-1.983,w+.233,d+.228,2.661,'dormstone')
  b.block(x,y,top-.584,w+.087,d+.119,.262,'dormtrim')
  roof(b,x,y,top,w-.061,d-.061,'dormstone','zinc',.269)
  for j in [-1,1]:
   b.block(x+j*(w*.5-.648),y,top+.066,.926,d-.461,.344,'dormstone')
  vents(b,x,y,top+.064,3)
 done(b,'折线形体','沿较低一级台地放出有转折的八舍')
 b=Mesh()
 for j,(l0,down,r0,up,levels)in enumerate(patches):
  w=r0-l0;d=up-down;x=(l0+r0)/2;y=(down+up)/2
  if j!=1:
   facade(b,x,down-.029,.641,w-1.157,round(w/3.46),levels,3.312,1.913,1.733,fr='windowwhite',style=2)
   for u in np.arange(l0+1.61,r0,9.786):drainpipe(b,u,down-.258,.461,levels*3.312-.16,False)
  if j!=0:
   facade(b,x,up+.011,.643,w-.279,round(w/3.437),levels,3.312,1.782,1.726,pi,'h1frame',2)
  for side in [-1,1]:
   if j==0 and side==1:continue
   if j==2 and side==-1:continue
   facade(b,l0 if side<0 else r0,y,.68,d-.779,max(2,round(d/3.672)),levels,3.312,1.901,1.805,side*pi/2,'h1frame',2)
 done(b,'窗洞','使高低两段采用相同的横向开窗节奏')
 b=Mesh()
 b.block(-.371,7.519,-.492,7.688,3.642,17.573,'dormcream',top='slate')
 tallcurtain(b,-.364,9.401,.286,6.244,16.463,6,5,pi,detail=1)
 b.block(-.364,9.941,3.524,7.947,2.173,.332,'dormplaster')
 b.block(-.364,9.991,3.825,8.106,2.314,.133,'dormcream')
 b.block(-.364,10.006,-.88,8.101,2.556,1.368,'greystone')
 stepbase(b,-.364,12.354,.054,7.863,1.161,.431,3,'pavers',pi)
 for s0 in [-1,1]:b.block(-.364+s0*3.66,10.677,.466,.324,.399,3.147,'dormcream')
 sign(b,'西山8舍',-.371,11.049,3.69,2.744,.27,'h1frame',.056,pi)
 done(b,'垂直门廊','围绕门厅增加逐层窗带、雨棚和平台')
def row6():
 for i,key in enumerate(western[:-1]):
  if i%3==0:rec.chapter('西山宿舍 · '+('北排'if i==0 else '南排'),'WEST HILL',(-233,-20 if i==0 else -138,22),218,33,-61,28,4,.19)
  q,w,d=westwing(key,i+1)
  rec.take('按独立轮廓调整西山'+str(i+1)+'舍的朝向和开间数',6)
  if i==1:
   shadecourt(q,w,d)
   rec.chapter('西山三舍','WEST HILL · THREE',(-183.7,-7.4,25.),133,25,-23,47,2,.23)
 eight()
# Local +X follows the lane north towards the lake.
QG=Frame(*Q7.xyz(0,-16.324,0),Q7.a+.008131)
xg=np.array([-51.07,-43.772,-36.611,-29.398,-22.122,-14.89,-7.58,7.545,14.694,21.831,29.182,36.45,43.679,50.894])
streetZ=zz7+.157
frontZ=zz7+.159
def ginkscape():
 from mobility import cycle_bank,bikepark
 rr=Random(64838)
 grp=D7+'/02 · 银杏路'
 q=QG;xmin,xmax=-55.481,55.28
 rec.chapter('七舍门前的银杏路','GINKGO WALK',q.xyz(1,0,1.43),69,36,-37,41,8,.38)
 b=Mesh()
 road=box(xmin,-2.834,xmax,2.834)
 b.extrude(road,-.446,.446+zz7,'asphalt')
 for side in [-1,1]:
  line=LineString([(xmin,side*2.82),(xmax,side*2.82)])
  splitstones(b,line,streetZ,.173,.32,.874,'grainlight',.007,218)
  for x in [-38.1,-13.99,3.299,28.516,51.278]:
   i=len(b.v);b.block(x,2.533,zz7,.683,.282,.006,'iron')
   for j in range(17):b.block(x+(j-8)*.0394,2.534,zz7+.004,.018,.277,.012,'pewter')
   if side<0:place(b,i,0,-5.067)
 b.cyl(13.582,-1.46,zz7-.032,.379,.038,'dormiron',32)
 b.cyl(13.582,-1.46,zz7+.003,.344,.008,'iron',32)
 for i in range(13):b.block(13.582,-1.46+.047*(i-6),zz7+.012,sqrt(.314**2-(.047*(i-6))**2)*2,.016,.009,'grey')
 q.put(b,'银杏路 · 沥青、路缘与雨箅',grp)
 rec.take('按七舍门前道路方向建立独立平台，切分路缘和雨水箅子',7)
 exclude(q,box(xmin-1,-8.174,xmax+1,7.47));handwalk(q,box(xmin-.17,-7.88,xmax+.17,7.231))
 b=Mesh();tree_sites=[]
 for side in [1,-1]:
  ys=side*3.879
  xs=xg if side==1 else np.sort(np.r_[xg,-.125])
  y0,y1=((2.894,7.846)if side==1 else(-6.428,-2.894))
  walk=box(xmin,y0,xmax,y1)
  if side>0:
   edge=Polygon([(-56,2.),(56,2.),(56,7.354-.008131*56),(-56,7.354+.008131*56)])
   walk=walk.intersection(edge)
  if side==1:
   # Where the stairs land, stone replaces brick.
   path=box(-3.461,2.901,3.46,6.923)
   walk=walk-path
   pave_rect(b,0,4.916,streetZ,6.891,4.009,'grainlight',(.596,.416),1)
  for j,x in enumerate(xs):
   yy=ys+rr.uniform(-.061,.058);xx=x+rr.uniform(-.139,.148)
   sz=1.321;pg=rect(xx,yy,sz,sz)
   walk=walk-pg
   b.extrude(pg,-.169,streetZ+.135,'stonecold','darksoil')
   for v in [-1,1]:
    b.block(xx,yy+v*.59,.072,1.317,.133,.166,'grainlight'+str(rr.randrange(6)))
    b.block(xx+v*.59,yy,.072,.137,1.043,.168,'grainlight'+str(rr.randrange(6)))
   for n in range(rr.randint(21,32)):
    u0=rr.uniform(-.498,.499);v0=rr.uniform(-.49,.49)
    if hypot(u0,v0)<.283:continue
    b.sphere(xx+u0,yy+v0,.178,rr.uniform(.013,.041),rr.uniform(.024,.056),.0167,rr.choice(['midsoil','mulch','darksoil']),5,3)
   tree_sites.append((j,side,xx,yy,streetZ-.043))
  def bond(x,y,A,B):
   if y%27 in (0,1):return 'graincream'
   if x%12==3:return 'grainwarm'
   return rr.choice(['grainrose','grainrose','grainrose','grainred','grainwarm'])
  def high(i,j,x,y):return 2 if 9<=x<=26 and abs(y)<5.31 else 1 if x>0 and x<33 else 0
  tessellate(b,walk,streetZ,.242,.147,bond,center=(0.,0.),detail=high,pitch=.0062,seed=181+side)
  q.put(b,'银杏路 · '+('宿舍一侧' if side==1 else '草坡一侧')+'人行砖与方树池',grp)
  b=Mesh();rec.take('用交替色带排列道路'+('西'if side>0 else '东')+'侧人行砖，逐块裁开树池缺口',6)
 b=Mesh()
 for side in [-1,1]:
  for j in [1,5,9,12]:
   x=.5*(xg[j]+xg[j-1]);y=side*(5.274 if side>0 else 5.884)
   h=5.461
   b.block(x,y,.184,.396,.382,.29,'stonecold')
   b.cyl(x,y,.356,.121,.239,'dormiron',12,.086)
   b.cyl(x,y,.493,.074,h-.453,'cycleiron'if 'cycleiron'in mats else 'iron',11,.038)
   b.cyl(x,y,h-.001,.104,.126,'anodized',18,.346)
   b.cyl(x,y,h+.115,.328,.058,'enamel',18,.421)
   b.cyl(x,y,h+.156,.445,.052,'iron',19)
   b.cyl(x,y,h+.194,.402,.078,'dormiron',18,.118)
 # Hedges along the road and planted slope. Recessed side breaks open onto the entrance.
 from topiary import Clipset
 hb=Clipset(grp+'/修剪绿篱','七舍')
 for x0,x1 in [(-52.31,-48.73),(-42.512,-39.488),(-32.74,-30.622),(-29.72,-24.372),(-12.086,-7.43),(4.782,8.731),(18.221,25.388),(37.422,48.224)]:
  x=.5*(x0+x1);w=x1-x0
  y=6.039-.00621*x
  b.block(x,y,streetZ-.135,w,1.229,.225,'dormstone',top='darksoil')
  hb.put(q,x,y,streetZ+.065,w,1.063,.957,0,2 if -12<x<31 else 1)
 b.block(-.156,-6.937,-2.412,110.67,1.095,2.692,'dormstone',top='darksoil')
 for i in range(26):
  x=-51.734+i*4.095
  hb.put(q,x,-6.932,streetZ+.046,4.111,.909,1.083,0,2 if -5<x<33 else 1)
 for x in [41.115,42.663,-24.251,24.193,5.715,-43.027,10.343,11.485,36.129]:
  clipped_shrub(b,x,-6.876,streetZ+.044,1.229,1.226,1.742,['juniper'],rr,2)
 b.block(-30.169,5.947,streetZ,.642,.616,1.522,'grey')
 b.block(-30.169,5.947,streetZ+1.52,.74,.713,.062,'palealum')
 b.block(-30.169,5.619,.399,.573,.032,1.172,'anodized')
 b.block(-30.169,5.578,1.323,.276,.04,.073,'dormblue')
 q.put(b,'银杏路 · 灯具、修剪绿篱与配电箱',grp)
 rec.take('在人行道外侧加花篱、灯头和刷灰色漆的配电箱',6)
 holder=cycle_bank(grp+'/自行车停放点',5)
 # Enforce a consistent clearance behind every wheel.
 for cx,n in [(30.677,7),(13.141,6),(-18.65,6),(-36.488,5)]:
  bikepark(holder,q,cx,6.018 if cx>0 else 6.293,streetZ+.00037,-pi/2,n,.803,seed=int(cx*1763),slant=.694 if cx>0 else .512)
 rec.take('装配车架和两轮、车把与脚蹬，复用到四个停放点',8,True,True)
 return tree_sites


def shade():
 westwing('543818285',7,1)
 sites=ginkscape()
 group=D7+'/03 · 银杏'
 season='autumn'
 rr=Random(3176140);trees=[]
 rec.chapter('西山的银杏','AUTUMN',QG.xyz(1,0,5.7),69,23,-82,75,8,.19)
 for sign0 in [-1,1]:
  for j,side,x,y,z in sites:
   if side!=sign0:continue
   h=rr.uniform(10.69,13.992);w=min(6.69 if side==1 else 7.693,h*rr.uniform(.452,.624))
   ang=rr.uniform(-pi,pi);key=473*(j+17)+896*side
   lod=2 if -10<x<32 else 1 if x>-37 and x<41 else 0
   ob,green=pair(QG,x,y,z,'gold',h,w,key,ang,lod,group,active=season)
   if side>0:
    space=6.746-(.008131*x+y)
    limits=[]
    for t0 in (ob,green):
     vv=np.empty((len(t0.data.vertices),3),np.float32);t0.data.vertices.foreach_get("co",vv.ravel())
     yy=vv[:,0]*t0.scale.x*sin(ang+.008131)+vv[:,1]*t0.scale.y*cos(ang+.008131)
     limits.append(float(yy.max()))
    f=min(1.,space/max(limits))
    for t0 in (ob,green):
     t0.scale.x*=f;t0.scale.y*=f
     t0['近墙方向修剪比例']=round(f,5)
   trees.append((ob,j,side,x,y,z))
  rec.take('在'+('东'if sign0<0 else '西')+'侧树坑栽下银杏，共用树干坐标设置绿叶与金黄两季',7,True,True)
 stats_trees()
 return trees


def seven():
 trees=shade()
 from november import litter,drifting
 tiles=litter()
 drifting(trees,tiles)
 rec.view=None
 setseason(s,'summer')
 westbank()


def westbank():
 q=QG;group=D7+'/05 · 西山步道';rr=Random(9872373)
 rec.chapter('西山台地','TWO LEVELS',q.xyz(15,-9,1.8),142,23,-48,36,8,.266)
 # The lower path and two flights are separated by a flat intermediate landing.
 qs=Frame(*q.xyz(60.3,-18.1,0),q.a-atan2(3.5,18.1))
 b=Mesh();z=10.628-15.817;rise=(.107-z)*.5;run=4.918;depth=1.446;first=.354;up=first+run+depth
 w=2.344
 b.block(0,-.151,z-.624,w,1.084,.632,'stone',top='pavers')
 stepbase(b,0,first,z,w,run,rise,17,'greystone',hand=False)
 stepbase(b,0,up,z+rise,w,run,rise,17,'greystone',hand=False)
 b.block(0,up-depth*.5,z+rise-2.493,w,depth+.041,2.495,'stone',top='pavers')
 b.block(0,up+run+1.686,z+2*rise-1.41,w,3.382,1.41,'stone',top='pavers')
 for sign0 in [-1,1]:
  x=sign0*(w/2-.144)
  for d1,d2,z1,z2 in [(first,first+run,z,z+rise),(first+run,up,z+rise,z+rise),(up,up+run,z+rise,z+rise*2),(up+run,up+run+.682,z+rise*2,z+rise*2)]:
   stair_rail(b,(x,d1,z1),(x,d2,z2),1.013,'dormiron')
 qs.put(b,'八舍北侧 · 两段坡阶',group,info={'依据':'台地和道路落差推定踏步与栏杆，级数、坡度以现场测量为准。'})
 rec.take('按两级台地的高程加连接梯段、休息平台与侧扶手',6)
 b=Mesh()
 # Short tapered connection to the underlying road, either side of the leaf sweep.
 for sx,x0 in [(1,55.28),(-1,-55.481)]:
  i=len(b.v)
  for j in range(9):
   u=j/8
   x=x0+1.923*u*sx
   for sy in [-1,1]:
    y=(2.834-.024*u)*sy
    zz=zz7*(1-u)+u*(elev(*q.xy(x,y))-q.z-.006)
    b.v.append((x,y,zz))
   if j:
    v=i+j*2;b.face((v-2,v,v+1,v-1)[::sx],'asphalt')
  for sy in [-1,1]:
   i=len(b.v)
   for k in range(6):
    a=.893*k;x=x0+sx*a
    e=elev(*q.xy(x,sy*3.42))-q.z
    b.block(x+sx*.437,sy*2.875,e-.574,.868,.175,.574+streetZ*(1-k/6),'curb')
 q.put(b,'七舍 · 车道顺接',group)
 rec.take('顺接南北支路与人行路缘',6)
 # Walkway through the bank. Darker pine alternates with broad deciduous trees.
 # Keep the crowns out of the envelope of the lower eighth residence.
 def tree(x,y,k,h,w,lod=0):
  p=q.xy(x,y);seed=rr.randint(1,900794);u=rr.uniform(-pi,pi)
  if bunion.distance(Point(p))<max(w*.405,1.027):return
  if roadpg.distance(Point(p))<.742:return
  z=elev(*p)-.039
  grow(*p,z,k,h,w,seed,group+'/混合林',q.a+u,lod,seed%min(3,[3,2,2][lod]))
  return True
 for i in range(20):
  x=-53.56+i*5.447+rr.uniform(-.726,.623)
  kind=rr.choice(['cedar','broad','maple','pine','maple','ginkgo'])
  y=rr.uniform(-12.816,-10.118)
  W=rr.uniform(4.209,6.723)
  H=rr.uniform(7.791,12.573)
  if kind=='pine':H*=.77
  tree(x,y,kind,H,W,1 if x>-18 and x<27 else 0)
 rec.take('在东侧坡脚错落栽植黑松、元宝枫和常绿乔木',6)
 for i in range(14):
  x=-44.361+i*7.078+rr.uniform(-1.454,1.145)
  tree(x,rr.uniform(-17.68,-13.683),rr.choice(['broad','maple','cedar','ginkgo']),rr.uniform(7.69,16.55),rr.uniform(5.41,8.733))
 rec.take('在八舍与坡顶之间保留分层树冠',6)
 # Plane trees line the continuing walk south of the crossing.
 for side in [-1,1]:
  for j in range(23):
   x=(-95.651-7.492*j)+rr.uniform(-.481,.771)
   if abs(x+180)<5.124:continue
   y=min(10.24,max(0.,-(x+85.)*.069))+side*rr.uniform(4.829,5.153)
   if tree(x,y,rr.choice(['plane','plane','maple','plane','broad']),rr.uniform(10.74,15.43),rr.uniform(8.517,11.924),0):placed.append((x,y))
 for i in range(160):
  x=rr.uniform(-147.,-56.412);y=rr.uniform(-46.716,32.719)
  if (x<-93 and y>21 and x<-107) or hypot(-63.141-x,y+1.471)<4:continue
  if any(hypot(x-u,y-v)<5.16 for u,v in placed):continue
  h=rr.uniform(7.84,16.59);w=rr.uniform(.493,.751)*h
  kind=rr.choice(['broad','plane','cedar','ginkgo','maple','broad','pine'])
  if tree(x,y,kind,h,w,0):placed.append((x,y))
 for j in range(41):
  x=rr.uniform(-178.,-147.241)
  y=rr.uniform(-6.94,21.134)
  if any(hypot(x-u,y-v)<4.22 for u,v in placed):continue
  if tree(x,y,rr.choice(['cedar','plane','broad','maple','ginkgo']),rr.uniform(9.774,16.485),rr.uniform(7.044,11.397)):placed.append((x,y))
 for j in range(4):
  x=-61.361-j*5.33
  for sign0 in [1,-1]:
   y=sign0*5.62
   if any(hypot(x-u,y-v)<3.3 for u,v in placed):continue
   if tree(x,y,rr.choice(['maple','plane','broad','cedar']),rr.uniform(9.774,12.648),rr.uniform(7.044,10.117),1):placed.append((x,y))
 rec.take('向南路口增加混合林，在转角保留通行视距',6)
 for i in range(54):
  x=rr.uniform(55.74,87.4);y=rr.uniform(-21.82,29.347)
  if 56.51<x<66.44 and -19.7<y<11.65:continue
  if any(hypot(x-u,y-v)<5.179 for u,v in placed):continue
  if tree(x,y,rr.choice(['cedar','maple','broad','plane','broad']),rr.uniform(7.469,13.622),rr.uniform(4.72,8.351)):placed.append((x,y))
 rec.take('向北路口过渡，保留通往凌水湖的步道',6,True,True)
 stats_trees()
placed=[]
def ninth():
 rec.chapter('西山九舍','WEST HILL · SOUTH',(-59.793,-252.212,19.),108,28,-77,51,3,.363)
 westwing('543818281',9)
 rec.take('将九舍放在南侧转角，顺应低处支路朝向',7)
 rec.chapter('西山南侧宿舍','SOUTHERN RESIDENCES',(-58.,-330.,19.),174,26,-51,39,4,.34)
 westwing('1384290220',21)
 rec.take('向南续建西山二十一舍，按道路宽度留出栋间空地',6)
def westtest():
 seven();eight();ninth()


def shadecourt(q,w,d):
 from meadow import groundcover
 group=DD+'/西山二舍 · 坡道与树床'
 rec.chapter('西山二舍的树床','MONDO GRASS',q.xyz(0,-11.,.387),37.8,24,5.188,36,7,.31)
 rec.view=lambda u:(q.xyz(14.761-u*6.446,-16.025,2.324),q.xyz(4.597-u*4.934,-10.877,1.452),30.7)
 b=Mesh()
 front=-.5*d+.496
 # Retaining curb follows the shallow skew of the approach, just off the pavement.
 def kerby(x):return -12.162+.0153*x
 z=.271;r=Random(1385)
 whole=Polygon([(-40.35,kerby(-40.35)),(40.35,kerby(40.35)),(40.35,front+.098),(-40.35,front+.098)])
 # The two legs of the ramp are divided by a narrow wall. The far end
 # turns on a full-width landing, clear of the surrounding flower bed.
 face=front-2.772
 entry=box(-3.329,-13.312,3.242,front+.234)
 curbslot=box(-8.24,-12.913,-6.651,-10.57)
 landing=box(-13.826,-11.972,-12.082,front-.234)
 run1=box(-12.082,-11.972,-8.24,-10.57)
 run2=box(-12.082,front-1.624,-3.114,front-.234)
 openarea=unary_union([entry,curbslot,landing,run1,run2])
 cells=(whole-openarea).buffer(-.191,quad_segs=4).buffer(.191,quad_segs=4)
 exclude(q,whole);handwalk(q,whole)
 b.extrude(cells,-.408,z+.408,'dormgrey','midsoil')
 narrow=cells-cells.buffer(-.083,join_style='mitre')
 b.extrude(narrow,.156,.165,'greystone','limestone')
 kerb(b,cells,.341,.089,.097,top='stonecold',base='greystone',pitch=.998,mode=1)
 q.put(b,'二舍 · 沿路挡墙与种植床',group)
 rec.take('按校方改造图重建灰石挡墙和小叶地被床',6)
 b=Mesh()
 def col2(i,j,x,y):return r.choice(['grainlight','grainlight','grainwarm','graincream','grainrose'])
 def grade(p,f,mat=col2,wide=.238,deep=.133):
  st=len(b.v)
  tessellate(b,p,.0,wide,deep,mat,detail=1,stagger=.5,pitch=.007,seed=525,base=False)
  patchheight(b,st,f)
  st=len(b.v);b.extrude(segmentize(p,.171),-.561,.544,'dormstone','jointpale')
  patchheight(b,st,f)
 grade(entry.intersection(box(-5.,-12.772,5.,face+.019)),lambda x,y:np.clip(-.086+(y-face)*.066,-.181,-.086))
 grade(curbslot,lambda x,y:-.103+np.minimum(0.,(y+11.856)*.0747))
 grade(run1,lambda x,y:-.103+(-x-8.24)*(.283/3.842))
 grade(landing,lambda x,y:x*0.+.18,'grainlight',.467,.327)
 grade(run2,lambda x,y:.18+(x+12.082)*(.381/8.968),'grainlight',.467,.327)
 for y in [front-.316,front-1.567]:
  stair_rail(b,(-12.082,y,.18),(-3.133,y,.562),.978,'inox',0)
 for y in [-11.916,-10.631]:
  stair_rail(b,(-12.082,y,.18),(-8.266,y,-.103),.978,'inox',0)
 for a0,b0 in [((-12.082,-11.916,.18),(-13.741,-11.916,.18)),((-13.741,-11.916,.18),(-13.741,front-.316,.18)),((-13.741,front-.316,.18),(-12.082,front-.316,.18))]:
  stair_rail(b,a0,b0,.978,'inox',0)
 start=len(b.v)
 for x in np.arange(-39.78,39.657,6.621):
  if -14.37<x<4.216:continue
  y=kerby(x)
  b.block(x,y-.133,-.207,.583,.191,.226,'iron',.0153)
  for j in range(13):
   b.block(x+(j-6)*.043,y-.133,.017,.016,.178,.013,'pewter',.0153)
 # Set grates immediately on the road plane.
 patchheight(b,start,lambda x,y:np.asarray([elev(*q.xy(u,v))-q.z for u,v in zip(x,y)]))
 q.put(b,'二舍 · 交错砖、坡道与排水箅子',group)
 rec.take('铺设灰红交错小砖，在墙外设置排水口',7)
 X=[-36.5,-29.56,-22.38,-15.43,6.113,13.626,20.839,28.15,35.341]
 for j,x in enumerate(X):
  y=kerby(x)+.624
  grow(*q.xyz(x,y,.244),'plane',r.uniform(10.964,13.465),min(6.239,abs(front-y)*1.926),470933+j,group+'/悬铃木',r.uniform(-pi,pi),1 if abs(x)<21.3 else 0,j%2)
 rec.take('在靠车道一边种下成排的悬铃木',7)
 bank=groundcover(group+'/矮麦冬',3)
 smaller=cells.buffer(-.115)-openarea.buffer(.032)
 for x in np.arange(-39.516,40.213,1.031):
  for j in range(4):
   y=kerby(x)+.805+j*1.132
   if not smaller.contains(box(x-.48,y-.578,x+.48,y+.578)):continue
   if min(hypot(x-x1,y-kerby(x1)-.624)for x1 in X)<.986:continue
   bank.put(q.xyz(x,y,z+.003),q.a+(pi if r.random()>.5 else 0),(1.045,.919,r.uniform(.92,1.13)),r.randrange(bank.n))
 rec.take('按耐阴矮麦冬实景布设错行草丛，避开坡道和树干',7)
 b=Mesh()
 for x in np.arange(-38.268,39.14,4.331):
  y=front-1.03
  if not smaller.contains(box(x-.782,y-.668,x+.782,y+.667)):continue
  clipped_shrub(b,x,y,.273,1.311,1.176,1.276,['hedge'],r,1)
 q.put(b,'二舍 · 窗下灌木',group,info={'参考':'https://xszx.dlut.edu.cn/info/1007/6851.htm','说明':'参照校方改造照片和地形复原，坡道与台阶尺寸为推算值。'})
 rec.take('补上窗前的灌木，在台阶旁留出视线',6,True,True)
 rec.view=None

