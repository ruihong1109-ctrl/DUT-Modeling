"""From street to hill. Scatter on the final terrain, not the source raster.
Give hardscape, planted stock and existing buildings priority. Individual
plants in the foreground remain untouched; the broader canopy uses points.
"""
from kernel import *
import site_data as sd,hardscape as hard,arbor,lanes,soil,woodline,northshore
from pointlibrary import SourceSet
from groundscatter import Spacing
from collections import Counter,defaultdict
from shapely import contains_xy
from valley import section
import math
G=sd.LAND+'/校园树冠'
clumps=[];labels=Counter()
g0=None
def grove():
 global g0
 if g0:return g0
 lib=SourceSet('校园林木');idx={}
 for k in ['plane','broad','maple','ginkgo','pine','cedar','fir','redmaple','cypress','cherry','magnolia','willow']:
  idx[k]=lib.n
  for i in range(3):lib.append(arbor.plantmesh(k,0,i),arbor.STOCK[k][2])
 g0=lib,idx
 return g0
def reserve(pg):
 if not pg.is_valid:pg=pg.buffer(0)
 shapely.prepare(pg)
 return pg
def union(gs):
 return unary_union([g if g.is_valid else g.buffer(0)for g in gs if not g.is_empty])
def plot():
 # Broad screening of the already dressed areas prevents procedural trees
 # on the track, roof gardens, underground ramps and pavement patterns.
 closed=[
  box(158.,-470.,371.,-220.),box(333.,-484.,392.,-397.),
  box(536.,-791.,694.,-657.),box(437.,-645.,658.,-411.),
  box(-233.,-31.,60.,215.),box(-224.,87.,-66.,207.),box(-261.,88.,-147.,197.),
  box(-164.,-181.,-53.,-49.),box(-271.,35.,-193.,155.),
  box(-792.,-23.,-546.,308.),box(423.,-17.,498.,237.),
  box(-56.,-22.,89.,234.),box(-17.,-41.,57.,-.32),
  sd.hcp.atsite(box(-229.,-33.,34.,84.)),sd.underplan.place(box(-69.,-277.,59.,-44.)),
  box(-936.,148.,-742.,378.),box(-739.,316.,-581.,370.),
  box(-351.,-127.,-325.,-67.),box(321,396,456,573),
  box(579.,-761.,645.,-597.)]
 hit=union([sd.status26.works.buffer(1.1),*closed,*hard.clearspace,*hard.footway_exclusions])
 return hit
def team():
 r=Random(611789)
 gr=Spacing()
 for x,y,z,k,h,w,det,name in arbor.pits:gr.record(x,y,max(.386,.326*w))
 for (x,y,z),i,a,(sx,sy,h) in woodline.stands:gr.record(x,y,2.655*sx)
 for x,y,z,h,a in hard.streetlighting:gr.record(x,y,.657)
 for q,k,n in getattr(__import__('streetcars'),'lots',[]):gr.record(q.x,q.y,1.879)
 return gr,r
def location(x,y):
 if x<-452:return 0
 if y>=554:return 1
 if x>484:return 2
 if y<-217:return 3
 if x<-51:return 4
 return 5
regions=[('西部山麓','THE WESTERN SLOPE',(-653.,188.,32.),725.),('北山谷地','THE NORTHERN VALLEY',(278.,741.,57.),1172.),('东山林带','EAST HILL',(685.,116.,27.),985.),('南面校道','SOUTH AVENUES',(223.,-470.,7.),928.),('西山坡地','WEST HILL',(-269.,-24.,22.),717.),('中心教学区','CENTRAL GARDENS',(219.,111.,16.),841.)]
def scatter():
 rec.chapter('校园乔木原型','THE TREE NURSERY',(222.89,-244.,17.),463.,46.,-116.,32.,5,.214)
 lib,idx=grove()
 gr,r=team()
 border=reserve(sd.boundary.buffer(-1.26))
 pre=reserve(plot())
 copies=[*northshore.citylots]
 building=reserve(union([sd.bunion,*copies]).buffer(3.358,quad_segs=3))
 no=reserve(union([sd.athletes.buffer(2.827),sd.waters.buffer(1.733),sd.roadpg.buffer(1.351,quad_segs=3),sd.walkpg.buffer(.401,quad_segs=2),sd.plazapg.buffer(.274),building,pre]))
 blocks=reserve(union([sd.bunion,*copies]).buffer(4.763,quad_segs=3))
 rec.take('把已有树种的主干、分枝和树冠换成共用网格，前景植株继续保留独立物件',7,True,True)
 def accept(x,y,k,h,w):
  if gr.conflict(x,y,w*.321):return
  if not border.contains(Point(x,y))or no.contains(Point(x,y)):return
  if w>5.96 and blocks.contains(Point(x,y)):return
  z,normal=soil.hit(x,y)
  if normal[2]<.84:return
  gr.record(x,y,w*.321)
  h0,w0=arbor.STOCK[k][:2];cls=idx[k]+r.randrange(3)
  anis=r.uniform(.937,1.063)
  pt=((x,y,z-.048),cls,r.random()*tau,(w/w0*anis,w/w0/anis,h/h0))
  labels[k]+=1;clumps.append((x,y,z-.048,k,h,w));return pt
 runs=defaultdict(list);dots=defaultdict(list);ages=defaultdict(list)
 for i,(key,(line,width,name))in enumerate(sorted(sd.roads.items(),key=lambda q:-q[1][1])):
  if width<3.35 or line.length<16 or not line.intersects(border):continue
  spacing=(7.092 if width>9.7 else 7.633 if width>5.9 else 8.454)*r.uniform(.958,1.045)
  kind=r.choice(['plane','plane','plane','broad','broad','ginkgo','maple','fir'])
  if key in ('33126631','33126279','33126275','33126278','31159412','33126282','1108279698'):kind='plane'
  if name=='博远路':kind='ginkgo'
  if name=='修远路':kind='broad'
  for sg in [-1,1]:
   for dist in np.arange(r.uniform(4.,8.4),line.length-4.1,spacing):
    x,y,turn=section(line,dist)
    ofs=width*.5+(3.272 if width>=4.25 else 2.224)
    x,y=move2(x,y,turn,0.,sg*(ofs+r.uniform(-.32,.319)))
    if kind=='plane':h=r.uniform(9.12,13.17);w=h*r.uniform(.579,.763)
    else:
     dh,dw=arbor.STOCK[kind][:2]
     h=dh*r.uniform(.793,1.298);w=dw*(h/dh)**.818*r.uniform(.951,1.116)
    pt=accept(x,y,kind,h,w)
    if pt:runs[location(x,y)].append(pt)
 # A displaced grid supplies a blue-noise interval along the level parts
 # of each ridge. Open quadrangles receive lower density than woodlands.
 g=np.random.default_rng(4497)
 special=reserve(union([sd.pg(v)for k,(v,t)in sd.ws.items()if t.get('landuse')=='forest'and len(v)>2]+[box(-389,208,-267,545),box(670,36,997,187)]))
 for pass0,(step,mode) in enumerate([(6.884,'冠层'),(5.023,'林下'),(4.872,'郁闭带')]):
  yy,xx=np.mgrid[-823.:921.:step*.905,-996.:1004.:step]
  xx+=g.uniform(-.404*step,.404*step,xx.shape);yy+=g.uniform(-.414*step,.414*step,yy.shape)
  valid=contains_xy(border,xx,yy)&~contains_xy(no,xx,yy)
  deep=contains_xy(special,xx,yy)
  alt=sd.zgrid(xx,yy)
  q0=np.clip(.486+.196*np.cos(.041*yy+.047*xx)+.122*np.sin(.026*yy-.015*xx)+.082*np.cos(.133*yy-.129*xx)+(alt-12)*.0022,.128,.951)
  if pass0==0:prob=np.where(deep,.957,q0*1.27)
  elif pass0==1:prob=np.where(deep,.577,q0*.489)
  else:prob=np.where(deep,.892,(q0-.453)*.685)
  ok=valid&(prob>g.random(xx.shape))
  for x,y,den in zip(xx[ok],yy[ok],deep[ok]):
   pos=location(x,y)
   if pass0==0 or den:
    kind=r.choice(['plane','broad','ginkgo','maple','plane','broad','pine','cedar','broad','fir'] if not den else ['plane','pine','cedar','fir','pine','broad','broad'])
   elif pass0==2:kind=r.choice(['maple','broad','pine','broad'])
   else:kind=r.choice(['broad','cherry','pine','maple','magnolia','maple','redmaple','cypress','pine','broad','ginkgo'])
   h0,w0=arbor.STOCK[kind][:2]
   sc=r.uniform(.871,1.446)if pass0!=1 or den else r.uniform(.536,.793)
   h=h0*sc;w=w0*sc**.72*r.uniform(.928,1.171)
   pt=accept(x,y,kind,h,w)
   if not pt:continue
   if pass0==1:ages[pos].append(pt)
   else:dots[pos].append(pt)
 for i,(nm,en,where,w)in enumerate(regions):
  rec.chapter(nm+' · 林冠',en,where,w,52,-94,35,5,.26)
  for pts,name,stage in [(runs[i],'行道树','沿道路两侧排入行道树，给每个路口和原有景观保留净距'),(dots[i],'乔木','按地面法向筛选树位，空地保留树冠之间的疏密变化'),(ages[i],'林下','在高树之间补入低矮的松树、海棠和枫树，打散重复的轮廓')]:
   if not pts:continue
   ob=lib.stand(nm+' · '+name,G+'/'+nm,pts)
   ob['说明']='地面取自场景三角网。按航拍覆盖推定种植，不代表逐株实测。'
   rec.take(stage,7)
  print('CANOPY',nm,len(runs[i]),len(dots[i]),len(ages[i]),flush=True)
  rec.take('从上方检查'+nm+'的道路、林荫与院落关系',6,True,True)
 print('TREE_STOCK',sum(labels.values()),dict(labels),flush=True)
 save=np.array([[x,y,z,h,w]for x,y,z,k,h,w in clumps])
 np.save('build/canopy_root.npy',save)
 return gr
def margins(gr=None):
 rec.chapter('校外的树与山','OUTER WOODLAND',(24.,78.,46.),3114,56,-85,37,7,.18)
 lib=woodline.parentlib()
 if not gr:gr,_=team()
 r=Random(301421)
 hardstop=reserve(union([sd.boundary.buffer(.27),sd.bunion.buffer(3.411),sd.athletes.buffer(3.628),sd.waters.buffer(1.951),sd.roadpg.buffer(2.582),sd.walkpg.buffer(1.161),union(northshore.citylots).buffer(3.846)]))
 parks=reserve(union([sd.pg(v)for k,(v,t)in sd.ws.items()if t.get('landuse')=='forest'and len(v)>2]))
 rr=np.random.default_rng(7314242)
 total=0;pts0=defaultdict(list)
 step=7.771
 Y,X=np.mgrid[-1093.:1213.:step*.946,-1313.:1310.:step]
 X+=rr.uniform(-step*.378,step*.378,Y.shape);Y+=rr.uniform(-step*.384,step*.384,Y.shape)
 den=np.clip(.347+.194*np.sin(.038*X-.054*Y)+.109*np.sin(.011*X+.019*Y)+.207*np.sin(.103*X+.042*Y),.06,.87)
 z=sd.zgrid(X,Y)
 den=np.where(contains_xy(parks,X,Y),.943,np.minimum(.871,den+np.clip((z-32)*.008,.0,.382)))
 sel=(den>rr.random(X.shape))&~contains_xy(hardstop,X,Y)
 for x,y in zip(X[sel],Y[sel]):
  h=r.uniform(.711,1.394);w=h*r.uniform(.913,1.115)
  if gr.conflict(x,y,2.476*w):continue
  z,no=soil.hit(x,y)
  if no[2]<.738:continue
  gr.record(x,y,2.476*w)
  idx=int(x>0)+2*int(y>0)
  pts0[idx].append(((x,y,z-.081),r.randrange(21),r.random()*tau,(w,w*r.uniform(.887,1.133),h)))
 for i,n in enumerate(['西南','东南','西北','东北']):
  lib.stand('远景 · '+n+'林带',sd.LAND+'/远景 · 林冠',pts0[i])
  total+=len(pts0[i])
  rec.take('让'+n+'侧的树冠延续到校外，保留街道和周边建筑的空隙',6)
 print('OUTER TREES',total,flush=True)
 rec.take('对照校园全景，复核坡地、城市边缘与林带之间的交接',7,True,True)
def complete():margins(scatter())

