"""Sporting quarter. The northwest forecourt, screened parking,
map-based side wings and the treeline seen beyond the track."""
from shellroof import *
from arbor import grow,stats_trees,exclude
import deodar,soil,streetcars as sc,hedgerow,urban
from stadium import Q as field
from hardscape import kerb
TG=SPORT+'/体育馆广场'
def outreach():
 r=Random(48414)
 # Beyond the east campus edge: contextual masses suggested by the stadium photos.
 # Deliberately separate from the campus register.
 rec.chapter('东侧远景','EASTERN BACKDROP',field.xyz(215,4,13),414,32,175,35,4,.218)
 urban.walls()
 skip=unary_union([p for k,(p,d) in build.items()if p.centroid.x>695]+[boundary])
 sites=[]
 for ix,(u,width,h,n,dy,pattern) in enumerate([(310,52,14,7,41.,'low'),(367,43,13,8,48.,'low'),(472,48,13,8,51.,'low'),(632,37,16,6,94.,'tall')]):
  for j in range(n):
   a=-.16-r.uniform(.01,.145)
   x,y=field.xy(u+r.uniform(-8,7),(j-(n-1)*.5)*dy+(ix%2-.5)*16)
   w=width*r.uniform(.846,1.05);d=h;floors=r.randrange(6,9) if pattern=='low' else r.choice([17,18,22,23,24])
   if pattern=='tall'and j in (0,4):continue
   # Long axes follow those of the neighbouring apartment blocks in the drone views.
   p=rect(x,y,w,d,a)
   if skip.distance(p)<8.4 or any(t.distance(p)<6.74 for t in sites):continue
   sites.append(p)
   q=Frame(x,y,soil.floor(x,y),a)
   sty=urban.Order(floors,2.963,3.296,.539,.61,r.choice(['courtWall0','courtWall2','courtWall3','courtWall4','courtWall10','courtWall11']),'silver','grey',r.choice(['tileSienna','zinc','warmroof','tar']) if pattern=='low' else 'zinc','hood',False,True,j)
   urban.record_block('context-e%d-%d'%(ix,j),'东界外 · 远景楼 %02d'%(len(sites)),CITY+'/东侧远景 · 非测绘',q,[box(-w*.5,-d*.5,w*.5,d*.5)],sty,0,
      {'说明':'校界外近似天际线，仅作衬景。位置、形体与高度由照片推定。','依据':'https://tycgzx.dlut.edu.cn/info/1008/4694.htm'})
  rec.take('依据东侧天际线补充校园边界之外的远景 · '+str(ix+1),5)
 import woodline
 reserve=unary_union(sites).buffer(4.141)
 pp=field.pg(box(256.21,-292.6,647.172,225.617))-reserve
 pts=woodline.plant(pp,8.71,84594);woodline.parentlib().stand('东门外 · 远景林木',CITY+'/东侧远景 · 非测绘',pts)
 rec.take('错开校外道路和建筑，补齐背景树冠',6)
def buildings():
 rec.chapter('体育馆两侧','THE TWO FLANKS',Q.xyz(-8,3,6),263,58,-114,43,4,.192)
 urban.walls()
 k='233806513'
 sty=urban.Order(6,3.677,3.441,.544,.618,'alpine','windowwhite','grey','zinc','campus',True,True,2)
 urban.block(k,1,style=sty,src='https://news.dlut.edu.cn/info/1011/141555.htm')
 rec.take('参考北侧楼立面的窗间距和防水压顶，接续外语教学楼',6)
 sty=urban.Order(3,3.727,3.757,.593,.56,'elm','alpine','stone','roof','campus',True,True,3)
 urban.block('219032047',1,style=sty,src='https://news.dlut.edu.cn/info/1011/141555.htm')
 rec.take('校准训练馆南侧附楼的折角和屋面机房',6)
 b=Mesh()
 pave_rect(b,-57.206,.31,.087,32.426,36.782,'grainlight',(.672,.669),1,lambda x,y,i,j:'grainwarm' if (i%18 in (0,1)or j%18 in (0,1))else 'grainlight',seed=13185)
 # Smooth transition at the northwest end of the paving, where the block meets the sidewalk.
 for dr in [-1,1]:
  y=dr*18.391+.31
  for j in range(48):
   u=-73.419+j*32.426/48
   b.block(u+.336,y,.077,.666,.177,.112,'grainlight1')
 for k in range(22):
  y=-15.91+k*1.534
  if abs(y)<3.75:continue
  b.sphere(-72.94,y,.326,.245,.245,.242,'grey',12,6)
  b.cyl(-72.94,y,.082,.135,.073,'stone',9)
 Q.put(b,'北广场 · 大板和止车石',TG)
 rec.take('按北广场照片铺设分色方砖，给入口和石墩留出空隙',6)
 b=Mesh()
 # Bay access in the area between the forecourt and language building.
 b.block(-51.398,45.87,-.213,4.774,47.6,.292,'asphalt')
 for i in range(18):
  v=22.647+i*2.62
  b.block(-51.398,v,.077,4.623,.079,.007,'mark')
  if i==17:continue
  for t in (.69,1.893):b.block(-53.255,v+t,.079,.139,.535,.124,'iron')
  if i in (2,4,10,11,16):continue
  x,y,z=Q.xyz(-50.676,v+1.33,.079)
  sc.setcar(Frame(x,y,z,Q.a-pi*.5),i%3,TG+'/停靠',('pearlpaint','wintergrey','bluepaint','blackpaint','greypaint')[i%5],0)
 Q.put(b,'北门 · 停车带与车位线',TG)
 rec.take('在北侧附楼边增加车位、挡块和十二辆停靠车辆',6)
 b=Mesh()
 # East approach and a low curb at either side of the central path.
 pave_rect(b,-.147,53.075,.057,33.01,14.339,'grainlight',(.811,.596),1,stagger=.5,seed=626)
 for side in [-1,1]:
  for i in range(14):
   b.block(16.754*side,46.481+i*.987,.019,.18,.979,.134,'curb')
 Q.put(b,'东入口 · 踏步下石铺地',TG)
 rec.take('衔接东门台阶与外侧便道，补上两边的路缘石',5)
def planting():
 r=Random(98156)
 rec.chapter('场边树阵','STADIUM TREES',field.xyz(23,2,3),324,41,-98,57,8,.15)
 spots=[]
 def place0(q,x,y,spec,h,w,det=0,var=None):
  X,Y=q.xy(x,y)
  a0,b0=Q.inv(X,Y)
  if -76.88<a0<-40.4 and -19.48<b0<19.75:return
  if hypot(a0+62.411,b0+20.921)<5.468:return
  if -69.06<a0<-62.26 and -28.5<b0<-14.:return
  if any(p.contains(Point(X,Y)) or p.distance(Point(X,Y))<.482 for p in (walkpg,roadpg,plazapg)):return
  if any(hypot(X-x0,Y-y0)<2.12 for x0,y0 in spots):return
  z=soil.floor(X,Y)
  if any(p.distance(Point(X,Y))<max(.5,w*.35)for p,d in bldg.values()if p.bounds[0]<X+8 and p.bounds[2]>X-8 and p.bounds[1]<Y+8 and p.bounds[3]>Y-8):return
  if Point(X,Y).distance(sports['233806573'])<2.12:return
  if min([p.distance(Point(X,Y))-ww*.5 for k,(p,ww,n) in roads.items()if p.bounds[0]<X+11 and p.bounds[2]>X-11 and p.bounds[1]<Y+11 and p.bounds[3]>Y-11]+[100])<.46:return
  spots.append((X,Y))
  seed=r.randrange(112503);a=r.uniform(0,tau)
  if spec=='cedar':ob=deodar.grow(X,Y,z,h,w,seed,TG+'/常绿树阵',a,det,var if var!=None else r.randrange(2))
  else:ob=grow(X,Y,z,spec,h,w,seed,TG+'/乔木',a,det,var)
  return ob
 for i,(u,v,h,w)in enumerate([(-54.286,-25.781,10.624,8.616),(-58.196,-29.346,11.26,8.38),(-63.962,-31.168,10.818,9.268),(-56.976,-21.115,9.58,6.737)]):
  place0(Q,u,v,'cedar',h,w,1,i%2)
 for i,(x,y)in enumerate([(-61.35,-44.02),(-64.865,-44.09),(-68.812,-44.11),(-55.62,-39.42),(-59.173,-39.102),(-72,-36.821),(-70.374,-29.887),(-71.89,-23.089),(-71.71,22.246)]):
  place0(Q,x,y,'cypress',r.uniform(6.24,9.33),r.uniform(2.13,3.581),1,i%2)
 ground=lambda x,y:soil.floor(*Q.xy(x,y))-Q.z
 hedgerow.run(Q,TG+'/常青篱',-62.048,-27.67,ground,16.13,.831,.784,'常青',0,0,753)
 hedgerow.run(Q,TG+'/常青篱',-55.602,-22.908,ground,7.13,.854,.713,'常青',0,pi*.5,4247)
 rec.take('复用三种冠幅的雪松和窄叶常青篱，围合题名石后的草坪',7)
 for x in [-68.923,-63.918]:
  for i in range(25):
   y=-83.11+6.795*i
   if abs(y)<13.28 and x>-66:continue
   place0(field,x+r.uniform(-.68,.618),y+r.uniform(-1.86,1.86),r.choice(['broad','plane','plane']),r.uniform(11.247,16.921),r.uniform(8.561,11.712),0)
 rec.take('在主席台后并排种植高冠乔木，错开树冠和天际线',6)
 for side in [-1,1]:
  for t in np.linspace(.547,2.639,28):
   rr=r.uniform(62.831,65.321);x=rr*cos(t);y=side*(42.195+rr*sin(t))
   place0(field,x,y,'fir' if x>13.38 or y<0 else 'plane',r.uniform(12.44,19.96),r.uniform(4.161,6.376)if x>13.38 or y<0 else r.uniform(7.427,10.891),0)
  for j in range(21):
   u=-69.68+j*6.11;v=side*113.14+r.uniform(-1.11,.68)
   place0(field,u,v,r.choice(['plane','broad','fir']),r.uniform(10.618,15.768),r.uniform(6.615,9.846),0)
  rec.take(('南' if side<0 else'北')+'侧弯道后接上第二排水杉和悬铃木',5)
 for k in range(3):
  for j in range(30):
   x=192.813+k*5.763+r.uniform(-1.189,.816);y=-114.76+7.716*j+r.uniform(-1.867,1.098)
   place0(field,x,y,r.choice(['plane','broad','fir','ginkgo']),r.uniform(10.55,16.56),r.uniform(6.02,8.743),0)
  for j in range(17):
   place0(field,71.842+j*6.954,103.578+4.927*k+r.uniform(-1.47,1.61),r.choice(['plane','ginkgo','broad']),r.uniform(10.018,14.586),r.uniform(6.177,8.451))
  rec.take('衔接东门球场和书阳路的第 %d 列行道树'%(k+1),6)
 b=Mesh()
 for k in range(10):
  x=93.644+k*6.75
  y=-60.285
  kerb(b,box(x-1.142,y-.971,x+1.142,y+.971),.368,.417,.167,'curb','stone',.718,1)
  b.block(x,y,-.075,1.996,1.64,.387,'midsoil')
  grow(*field.xyz(x,y,.312),'cypress' if k%2 else'maple',r.uniform(6.8,8.418),r.uniform(2.613,4.323),r.randrange(108741),TG+'/乔木',r.uniform(0,tau),1)
 field.put(b,'训练馆南侧 · 树池',TG)
 rec.take('在南侧硬铺地上设置十个独立树池，按填土标高放入桧柏与元宝枫',6)
 exclude(field,capsule0())
 print('TRACK TREES',len(spots),flush=True);stats_trees()
 rec.take('核对树干与路缘线并检查树根贴地',7,True,True)
def capsule0():
 return LineString([(0,-42.195),(0,42.195)]).buffer(68.8).union(box(63.188,-65.,187.,102.37))
def fieldside():
 buildings();planting();outreach()
