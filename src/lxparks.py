"""Small reading gardens at Lingxi Library. World metres, editable courses,
rooted tree cohorts and supports. The parks are reconstructed from oblique
campus views and approximate site areas. Paths are clipped at grade changes.
"""
from lxcourt import *
from botany import epiphyte,strand
from mathutils import Vector
from paving import patchheight
from treeform import Plant
from valley import organic,at,curve,section,offset
import saplings
from shapely import contains_xy
from shapely.geometry import LineString
import hedgerow
import hardscape
import season
from collections import Counter
from math import atan2,hypot,floor
silver='https://news.dlut.edu.cn/info/1022/117204.htm'
mapleref='https://news.dlut.edu.cn/info/1022/143385.htm'
pg=WEST+'/令希馆周边'
SG=pg+'/银杏书韵'
MG=pg+'/枫林书境'
R=Frame(*Q.xyz(-76.145,-6.381,0),Q.a-pi/2)
J=Frame(*Q.xyz(16.313,46.842,0),Q.a)
Z0=.083
areaS=box(-22.5,-58,22.5,26./3)
# Keep the full walking strip outside the junction at the north end.
def Jlocal(pg):
 return affinity.rotate(affinity.translate(pg,-J.x,-J.y),-J.a,(0,0),use_radians=True)
turning=Jlocal(roadpg.intersection(J.pg(box(-12,-51,112,36))))
areaM=box(0,0,63.63636,22.)-turning.buffer(2.348,quad_segs=5)
def paints():
 lgm();dye()
 if '园路砖0' in mats:return
 for key,colors,rough,grain,sc in [
   ('园路砖','c96f58 c56b51 b95845 c96c53 c6644d c26652 c05f4a cd7458 bf644f c46650',.727,.36,24.66),
   ('木花池','632d23 623224 6e3325 7a3c2a 704129 6c3122',.449,.23,28.071),
   ('朴树皮','c8b99d daced1 c1b495 bcb193 998e76',.761,.316,18.661),
   ('灰纹','60626a 696d77 74757a 72777d 797b80 636d79',.666,.213,49.331)]:
  for j,c in enumerate(colors.split()):material(key+str(j),c,rough,.013,0.,grain,sc,.001473)
 for k,c,r,m in [('园路缝','8a594b',.7,.037),('细金边','f1d395',.5,.161),('园路钢','363e47',.41,.5),('黑砂石','3a3f47',.346,.091),
  ('竹竿','bb8e57',.671,.019),('竹节','9b7344',.753,.027),('树干束带','27716a',.661,.057),
  ('湿润土','6f4834',.821,.022),('石刻','808084',.681,.011),('花池框','392827',.552,.097),('护根圈','98623d',.716,.013)]:
  material(k,c,r,m,.0,.38,13.4,.0017)
 for k,codes in [('朴树叶','3e5223 4e752f 61862b 7a9339 749337 99ab44 b6bb45'),
                 ('园角红','821228 a91629 c02033 de3435 e8543b ec8671 eaa48d'),
                 ('园角黄','d89722 ffba3e fed065 efe16d eade9d fdf4b6 eee7d9')]:
  for j,c in enumerate(codes.split()):arbor.foliage(k+str(j),c,.198)
def commit(b,n,act,which=0,bevel=0):
 q,group,src0=[(R,SG,silver),(J,MG,mapleref)][which]
 ob=q.put(b,group.split('/')[-1]+' · '+n,group,bevel=bevel,info={'参考':src0,'说明':'景观按照片及占地面积推算，材料规格为估计值。'})
 rec.take(act,6)
 return ob
def words(txt,x,y,w,h,rotation=0,c=.74):
 line=[]
 for j,ch in enumerate(txt):
  g=glyph(ch)
  if not g.is_empty:
   u,v,s,t=g.bounds
   gg=scale(translate(g,-(u+s)/2,-(v+t)/2),w*c/(s-u),h*c/(t-v),origin=(0,0))
   line.append(translate(gg,(j-.5*(len(txt)-1))*w,0))
 return at(unary_union(line),x,y,rotation)
def inlaid(b,surface,letters,z):
 # Incise the characters 6 mm into the actual slab rather than float labels.
 b.extrude(surface,z-.102,.092,'阶石1')
 b.extrude(surface-letters,z-.011,.011,'阶石1','麻面银白')
 b.extrude(surface.intersection(letters),z-.012,.006,'石刻')
def herringbone(b,area,theta=pi/4,step=.107,base=.11,seed=17277):
 # A lattice of 1:2 bricks. At (i-j)=0 mod 4 the brick spans two columns;
 # the perpendicular brick at residue 3 spans that row and the next.
 r=Random(seed);st=len(b.v)
 page=affinity.rotate(area,-theta,(0.,0.),use_radians=True)
 page=page.simplify(.0036)
 b.extrude(page,base-.211,.201,'园路缝')
 l,d,u,t=page.bounds
 ii,jj=np.meshgrid(np.arange(floor(l/step)-3,ceil(u/step)+1),
                   np.arange(floor(d/step)-3,ceil(t/step)+1))
 ii=ii.ravel();jj=jj.ravel()
 dif=(ii-jj)%4
 ok=(dif==0)|(dif==3)
 dx=step*(1+(dif==0).astype('d'));dy=step*(1+(dif==3).astype('d'))
 x=ii*step+.5*dx;y=jj*step+.5*dy
 inner=page.buffer(-step*1.1225,quad_segs=2)
 outer=page.buffer(step*1.1237,quad_segs=2)
 for g in [inner,outer,page]:shapely.prepare(g)
 full=ok & contains_xy(inner,x,y)
 test=ok & ~full & contains_xy(outer,x,y)
 gap=.0055;ncut=0;nfull=0
 for i in np.flatnonzero(full|test):
  col='园路砖'+str(r.randrange(10))
  z=base+r.uniform(-.000627,.000629)
  if full[i]:
   paver(b,x[i],y[i],z,dx[i],dy[i],col,gap,.002,.043,1);nfull+=1
  else:
   a=(dx[i]-gap)*.5;c=(dy[i]-gap)*.5
   p=box(x[i]-a,y[i]-c,x[i]+a,y[i]+c)
   if page.contains(p):
    paver(b,x[i],y[i],z,dx[i],dy[i],col,gap,.002,.043,1);nfull+=1
   elif page.intersects(p):
    cut=page.intersection(p)
    if cut.area<.000131:continue
    b.extrude(cut,z-.043,.043,col);ncut+=1
 place(b,st,0.,0.,0.,theta)
 print('CHEVRON',nfull,ncut,round(area.area,3),'M2',flush=True)
 return nfull,ncut
# Central court, side terraces, then winding garden path. Coordinates in the local garden frame.
court=box(-8.004,-6.319,8.004,6.527)
axis=box(-2.052,-58.002,2.052,-6.319)
edge=box(-22.5,6.527,22.5,8.66666)
stairs=unary_union([box(-22.5,-1.54,-8.003,6.527),box(8.003,-1.54,22.5,6.527)])
stonebed=box(-2.048,-2.038,2.048,2.058)
def grovepaths():
 pillars=[]
 for d in [-1,1]:
  spine=curve([(d*1.53,-13.61),(d*6.11,-13.402),(d*10.731,-12.463),(d*15.941,-8.098),(d*19.63,-5.623),(d*23.241,-4.581)],.193)
  pillars.append(spine.buffer(.839,quad_segs=6))
  out=curve([(d*16.83,-7.638),(d*17.45,-13.724),(d*20.337,-19.673),(d*20.709,-28.113),
       (d*19.751,-36.862),(d*20.349,-47.174),(d*18.212,-53.224),(d*17.41,-58.216)],.193)
  pillars.append(out.buffer(.872))
  branch=curve([(d*1.811,-45.17),(d*7.56,-45.747),(d*11.307,-48.366),(d*14.313,-51.181),
        (d*17.833,-52.157)],.174)
  pillars.append(branch.buffer(.831))
 turn=curve([(-19.15,-36.71),(-15.761,-38.817),(-11.011,-36.478),(-10.511,-29.838),(-14.547,-27.084),
        (-19.025,-28.668)],.155,True)
 pillars.append(turn.buffer(1.004))
 pen=curve([(12.126,-12.173),(12.214,-17.032),(14.471,-21.351),(14.063,-27.219),(11.411,-33.985),
      (11.613,-41.985),(12.819,-46.417),(13.884,-49.683)],.179)
 pillars.append(pen.buffer(.851))
 return unary_union(pillars).buffer(1.184,quad_segs=7).buffer(-1.184,quad_segs=7).intersection(areaS)-axis
redwalk=grovepaths()
sgrass=areaS-court-stairs-axis-edge-redwalk
grassZ=.166
def stonerun():
 paints()
 rec.chapter('银杏书韵 · 园路','GINKGO GARDEN',R.xyz(.91,-22.445,.45),59.55,57,-51,34,8,.126)
 b=Mesh()
 # The left and right approaches are five risers above the courtyard.
 b.extrude(areaS,-.319,.376,'花岗石勾缝')
 tessellate(b,court-stonebed,Z0,.62,.62,'grainlight',(0,0),0.,1,0.,'花岗石勾缝',.0083,1991)
 for d in [-1,1]:
  for i in range(5):
   dx=.326;xc=(8.004+(i+.5)*dx)*d;top=Z0+(i+1)*.143
   b.block(xc,2.493,-.181,dx,8.066,top+.105,'花岗石勾缝')
   for j in range(10):
    y=-1.54+(j+.5)*.8067
    b.block(xc-(.5*dx-.015)*d,y,top-.149,.073,.802,.108,'阶石2')
    paver(b,xc-.009*d,y,top,dx+.024,.8067,'阶石3',.005,.003,.058,2)
    for w0 in [.084,.058]:b.block(xc-(.5*dx-w0)*d,y,top-.002,.008,.745,.0024,'阶石条纹')
  start=len(b.v);w=22.50-9.634
  b.block(d*(9.634+w*.5),2.493,-.127,w,8.063,.903,'lxTrim')
  pave_rect(b,d*(9.634+w*.5),2.493,Z0+.715,w,8.061,'graincream',(.86,.58),seed=906+d)
  # A 1:18 return brings the edge smoothly back to the outer path.
  for i in range(start,len(b.v)):
   x,y,z=b.v[i]
   if z>.012:b.v[i]=(x,y,z-.691*max(0.,min(1.,(abs(x)-9.634)/w)))
  b.block(d*15.25,-1.626,-.089,14.493,.208,1.005,'lxTrim',top='麻面银白')
  b.block(d*15.25,6.618,-.179,14.493,.228,1.297,'lxTrim',top='麻面银白')
 commit(b,'两端石阶与方砖前场','比对侧面台阶与入口，向场地中央降下五级')
 b=Mesh()
 # Four inscribed square pavers at the gate of the axial path.
 tablet=box(-.861,-56.832,.861,-55.11)
 outline=tablet.buffer(.129,join_style=2)
 def band(i,j,x,y):
  return 'graindark' if abs(x)>1.461 else'grainlight'
 tessellate(b,axis-outline,Z0,.684,.684,band,(0,-56.832),0.,2,0.,'jointgrey',.008,4823)
 b.extrude(outline-tablet,Z0-.139,.136,'灰纹0')
 b.extrude(tablet,Z0-.177,.154,'jointgrey')
 for row,stamp in enumerate(['银杏','书韵']):
  y=-55.11-(row+.5)*.861
  for side,letter in enumerate(stamp):
   x=(side-.5)*.861
   inlaid(b,box(x-.4265,y-.4265,x+.4265,y+.4265),words(letter,x,y,.852,.857,0,.759),Z0)
 # Open breaks in the curbs at the two crossings.
 trim=(axis.buffer(.086,join_style=2)-axis)-redwalk.buffer(.104)
 b.extrude(trim.intersection(areaS),-.071,.186,'阶石2','麻面银白')
 commit(b,'入口石刻和长廊','在四块石板中凹刻园名，校直通向小叶朴的灰边步道')
 b=Mesh()
 n0,n1=herringbone(b,redwalk,base=.119)
 ob=commit(b,'红色人字砖','将园路以外的边砖沿弧线切开，两种朝向的红砖交替咬合')
 ob['整砖']=n0;ob['边砖']=n1
 b=Mesh();b.extrude(sgrass,-.201,.201+grassZ,'湿润土','图书馆 · 夏草')
 for d in [-1,1]:
  x0,x1=sorted([2.156*d,8.249*d])
  splitstones(b,LineString([(x0,-6.414),(x1,-6.414)]),Z0+.284,.207,.398,.782,'grainlight')
  splitstones(b,LineString([(8.118*d,-6.481),(8.118*d,-1.526)]),Z0+.284,.206,.383,.729,'grainlight')
  for j in range(8):
   x=(1.717+j*2.44)*d
   if j>=3:
    b.block(x,7.592,-.109,2.45,1.578,.587,'lxTrim',top='图书馆 · 绿池')
 b.extrude(edge,-.12,.241,'图书馆 · 坡草')
 ob=commit(b,'挡土和树池','抬起低于花坛的边石，保持石坪和草地相接')
 ob['占地 m²']=round(areaS.area,2)
 hedgerow.run(R,SG,0,7.526,.129,14.271,1.514,.864,'嫩绿',0,0,623)
 for d in [-1,1]:
  hedgerow.run(R,SG,13.902*d,7.59,.478,12.144,1.531,.904,'嫩绿',0,0,253+d)
 rec.take('以低矮的修剪绿篱分开台阶和图书馆一侧的人行通道',5,True,True)


class PlantedGinkgo(Plant):
 # The reference shows slender, newly planted trees on a rectangular
 # bamboo support, not full-sized street trees. The tied section is straight.
 def base(self,z,r,drift=.114,crown=1.,white=False):
  v=(0.,0.,3.733)
  root=[(0.,0.,-.26),(0.,0.,.045),(0.,0.,.331),(0.,0.,2.641),v]
  self.path(root,[.172,.159,.126,.103,.089],'furrow',13)
  for j in range(5):
   t=j*2.399
   self.fork((.0,.0,.246),(.289*cos(t),.289*sin(t),-.038),.066,.018,-.069,.014,5,'furrow',6,1)
  return v
 def terminals(self):
  super().terminals()
  self.blades=[(*v[:6],v[6]*.853,v[7]*.831,v[8]+.384)for v in self.blades]
def plant_ginkgo(x,y,root,h,w,seed,level,yaw):
 key='幼银杏_'+str(level)+'_'+str(seed%3)
 if key not in arbor.family:
  me=arbor.realize(PlantedGinkgo('ginkgo',level,seed%3).result(),'ginkgo',level,seed%3,key)
  me.name='银杏书韵 · 扇形幼叶 '+str(seed%3+1)
  arbor.rec.inst-=1
 else:me=arbor.family[key]
 name='银杏 · 幼树 %04d'%(arbor.trees['ginkgo']+1)
 p=R.xyz(x,y,root)
 ob=add_inst(me,name,SG+'/廊道',p,R.a+yaw,(w/5.4,w/5.4,h/10))
 arbor.trees['ginkgo']+=1;arbor.pits.append((*p,'ginkgo',h,w,level,ob.name))
 ob['树池']='廊道 · 支撑';ob['幼树参考']=silver
 return ob
def cane(b,a,c,th=.023):
 p,q=Vector(a),Vector(c)
 b.tube(p,q,th,'竹竿',9,.918*th)
 n=round((q-p).length/.376)
 for i in range(n):
  t=(i+.43)/n
  b.tube(p.lerp(q,t-.005),p.lerp(q,t+.005),th*(1.114-.085*t),'竹节',9)
def ties(b,x,y,z,r=.073):
 for i in range(8):
  b.cyl(x,y,z-.123+i*.0286,r*(1.211-.045*(i%3)),.029,'树干束带',18)
 for j in range(4):
  a=.734+pi*.5*j
  X=x+r*1.219*cos(a);Y=y+r*1.219*sin(a)
  b.beam((X,Y,z-.128),(X-.034*cos(a+.75),Y-.034*sin(a+.75),z-.234),.025,'树干束带',.005)
def avenue():
 paints()
 rec.chapter('银杏幼树与支架','STAKED GINKGO',R.xyz(.317,-26.834,2.08),37,28,-117,33,7,.211)
 r=Random(639626)
 ctrs=[];n=8
 root=grassZ+.015
 for d in [-1,1]:
  b=Mesh()
  def treepos(i,j):return d*(3.781+3.118*j),-16.449-i*3.647
  for j in range(2):
   for i in range(n):
    x,y=treepos(i,j);centres=Point(x,y).buffer(.708,quad_segs=13)
    if not sgrass.covers(centres):raise ValueError(('green',x,y,sgrass.boundary.distance(Point(x,y))))
    b.extrude(centres,grassZ-.118,.118+root-grassZ,'湿润土')
    b.extrude(centres-centres.buffer(-.077),grassZ-.04,.091,'护根圈')
    ctrs.append((x,y))
    for k in range(20):
     a=r.random()*tau;depth=r.uniform(.15,.63)
     b.sphere(*move2(x,y,a,depth,.0),root-.008,r.uniform(.024,.072),.042,.016,'护根圈',6,3)
    ht=r.uniform(5.662,6.961);wd=r.uniform(2.484,3.213)
    plant_ginkgo(x,y,root,ht,wd,1143+3*j+i+d,1 if i<6 else 2,r.uniform(-pi,pi))
  co=commit(b,'银杏树盘 · '+('东' if d>0 else'西'),'把两列银杏幼树的根部落在圆形树盘里')
  co['株数']=n*2
  b=Mesh()
  for j in range(2):
   for i in range(n):
    x,y=treepos(i,j)
    z=1.864
    ties(b,x,y,z,.0718)
    # Front and back bamboo braces. The feet extend 12 cm into the soil.
    axis0=r.uniform(-.086,.086)
    for side in [-1,1]:
     a=axis0+pi*.5*side
     px,py=move2(x,y,a,.923,0.)
     u,v=move2(x,y,a,.061,0.)
     if not sgrass.contains(Point(px,py)):raise ValueError('brace foot on walk')
     cane(b,(px,py,grassZ-.12),(u,v,z+.013),.0215)
    if not j:
     cx,cy=treepos(i,1)
     cane(b,(x-d*.218,y+.071,z),(cx+d*.236,cy+.071,z),.026)
    if i<n-1:
     cx,cy=treepos(i+1,j)
     cane(b,(x+d*.066,y+.15,z-.056),(cx+d*.066,cy-.15,z-.056),.022)
  commit(b,'青色绑带和竹竿 · '+('东' if d>0 else'西'),'按近照增加纵横竹竿和逐株斜撑，在花池边缘收住')
 # Lamp lintels are kept outside the supporting frames.
 b=Mesh()
 for d in [-1,1]:
  for j in range(4):
   xx=8.811*d;yy=-18.217-7.284*j
   possible=((xx+d*dx,yy+dy) for dx in (0.,-.226,-.491,-.641,.37,.738) for dy in (0.,.35,-.408,.741,-.781,1.15,-1.19))
   choices=[(x,y)for x,y in possible if sgrass.covers(Point(x,y).buffer(.439))]
   x,y=min(choices,key=lambda a:hypot(a[0]-xx,a[1]-yy))
   assert min(hypot(x-a,y-b)for a,b in ctrs)>1.191
   print('POLE',round(x,2),round(y,2),round(Point(x,y).distance(sgrass.boundary),4))
   park_lamp(b,x,y,grassZ,3.427,-.3*d,'园路钢')
 commit(b,'廊道庭灯','检查庭灯位置，避开银杏树冠和红色砖路')
 rec.take('从石刻这一端核对银杏廊道',9,True,True)
 return ctrs
def hackberry():
 rec.chapter('丛生小叶朴','HACKBERRY COURT',R.xyz(0.,0.,2.08),11.35,27,-113,49,6,.287)
 b=Mesh();rr=Random(357238)
 b.block(.0,.01,-.136,4.09,4.09,.573,'花池框',top='湿润土')
 for j in range(4):
  idx=len(b.v)
  for i in range(36):
   b.block((i-17.5)*.1142,-2.039,Z0-.004,.11,.124,.436,'木花池'+str(rr.randrange(6)))
  for i in range(5):
   d=2.022-i*.097
   w=.044
   # Mitred joints between neighbouring boards.
   b.extrude(Polygon([(-d-w+.003,-d-w),(d+w-.003,-d-w),(d-w-.003,-d+w),(-d+w+.003,-d+w)]),
    Z0+.398,.047,'木花池'+str(rr.randrange(6)))
   for x in [-1.42,-.743,.743,1.42]:b.cyl(x,-d,Z0+.443,.0046,.003,'lxSilver',8)
  b.block(0,-1.599,Z0+.31,3.171,.036,.129,'花池框')
  place(b,idx,0,.01,.0,j*pi*.5)
 b.block(0.,.01,.363,3.204,3.204,.115,'湿润土')
 commit(b,'木座椅','在方形树池四边铺设五道斜角拼合的座板，逐段接入木立板')
 # Dense multi-stem habit, radial first order axes. Main scaffold, secondary
 # branches and terminal foliage are recorded separately.
 rr=Random(889512)
 b=Mesh();scaff=[]
 def v(a):return Vector((cos(a),sin(a),0.))
 def arc(b,p,q,width,r2,curvature,k,lev=7):
  pts=[]
  for i in range(lev+1):
   t=i/lev
   pt=p.lerp(q,t)+v(k)*curvature*4.*t*(1.-t)
   pt.z-=max(.044,curvature)*t*(1.-t)*1.414
   pts.append(pt)
  strand(b,pts,np.linspace(width,r2,len(pts)),'朴树皮'+str(rr.randrange(5)),10 if width>.052 else 6)
  return pts
 for i in range(7):
  a=i*2.399+radians(17)
  p=v(a)*.151;p.z=.291
  q=v(a)*rr.uniform(.81,1.626);q.z=rr.uniform(3.29,4.413)
  if not i:q=Vector((-.022,-.273,4.966))
  pts=arc(b,p,q,.083,.024,rr.uniform(.073,.29),a+2.117,12)
  for j in range(5):
   c=pts[5+j*2 if j<4 else 12]
   theta=a+.981*(1 if j%2==0 else -1)
   td=c+v(theta)*rr.uniform(.749,1.192)
   td.z+=rr.uniform(.831,1.398)
   scaff.append(arc(b,c,td,.033*(1.-.116*j),.0084,.117,theta+1.824,7))
 commit(b,'丛生小叶朴的七根主干','从同一座树池引出七根浅色分干，拉开主枝之间的距离')
 b=Mesh();shoots=[]
 for n,line in enumerate(scaff):
  for j in range(6):
   a=j*2.399+n*.714
   p=line[2+j]
   q=p+v(a)*rr.uniform(.47,.929);q.z+=rr.uniform(.384,.983)
   offset0=arc(b,p,q,.0123,.0039,rr.uniform(.056,.117),a+.674,4)
   for k in range(3):
    s=offset0[k+2];t=a+(-1)**k*.859
    e=s+v(t)*rr.uniform(.213,.475);e.z+=rr.uniform(.102,.444)
    strand(b,[s,e],[.00491,.0015],'朴树皮4',4)
    shoots.append((s,e,t))
 commit(b,'细枝','沿每根外伸枝补出向阳的短梢')
 b=Mesh()
 for start,tip,a in shoots:
  for i in range(11):
   p=start.lerp(tip,.148+.852*i/10)
   t=a+(-1)**i*1.211+rr.uniform(-.345,.342)
   e=p+v(t)*.0211;e.z+=.011
   b.tube(p,e,.00124,'朴树皮4',3,.00065)
   epiphyte(b,*e,t,rr.uniform(.043,.077),rr.uniform(.071,.129),rr.uniform(-.062,.044),'朴树叶'+str(rr.randrange(7)),rr.uniform(.006,.027))
 commit(b,'小叶朴的互生叶','把叶柄和弯曲的叶片接在枝上，保持树干附近透光')
 flowerpatch(SG,R)
 rec.take('从长廊方向复核朴树下方座板和花卉的高度',7,True,True)
def floret(b,r,k):
 n=4+k%3
 for i in range(n):
  a=i*2.399+.32*k
  x,y=move2(0,0,a,r.uniform(.034,.091),0.)
  h=r.uniform(.077,.155)
  b.tube((0,0,-.026),(x,y,h),.00301,'朴树叶3',4,.00147)
  for v in range(4):
   t=.334+.154*v
   epiphyte(b,x*t,y*t,-.026+(h+.026)*t,a+(-1)**v*.91,.051,.057,.017,'朴树叶'+str(r.randrange(4)),.011)
  prefix='园角红' if k not in [2,6,8]else'园角黄'
  for j in range(6):epiphyte(b,x,y,h,j*tau/6,.022,.025,.005,prefix+str(min(6,1+j%3+int(r.random()*3))),-.004)
  b.sphere(x,y,h+.002,.0064,.0067,.0061,'园角黄2',5,3)
def flowerpatch(g,q):
 potted=Variants('树池 · 春花',g+'/花池',9,floret,176321)
 rng=Random(63273)
 for x in np.arange(-1.495,1.509,.161):
  for y in np.arange(-1.495,1.509,.161):
   if hypot(x,y)<.382:continue
   p=q.xyz(x+rng.uniform(-.033,.029),y+rng.uniform(-.029,.035),.478)
   ob=potted.put(p,rng.random()*tau,rng.uniform(.731,1.216),rng.randrange(9))
   ob['树池']='木座椅'
 rec.take('用九个不同的小花丛铺满座椅中间的种植池',5)
 print('HACKBERRY BLOOMS',potted.nr,flush=True)
def silk():
 stonerun();avenue();hackberry()


class Prunus(Plant):
 def __init__(self,k,variant,flowers):
  super().__init__('cherry',1,variant+4*int(k=='紫叶李'))
  self.pr=k;self.blossom=flowers
 def terminals(self):
  super().terminals()
  # Sparser foliage while the five-petalled flowers are open.
  self.pink=[];R=self.nr
  self.blades=[(*v[:6],v[6]*.81,v[7]*.724,v[8]-.116)for v in self.blades if not self.blossom or R.random()<.462]
  if self.blossom:
   for path,rad,name,sides in self.limbs:
    if name!='twig':continue
    for u in [.66,.83,1.]:
     ds=u*(len(path)-1);k=min(int(ds),len(path)-2)
     p=mid(path[k],path[k+1],ds-k)
     self.pink.append((p,R.uniform(0,tau),R.uniform(.026,.041),.91,'pink'))
 def flowers(self):
  if not self.pink:return
  R=self.nr;N=len(self.pink)
  from treeform import normalize,matname
  self.hits['flower']=N
  data=np.asarray([(*p,t,r)for p,t,r,_,_ in self.pink]);O=data[:,:3];theta=data[:,3];length=data[:,4,None]
  axis=normalize(np.stack([np.cos(theta),np.sin(theta),R.uniform(-.914,1.28,N)],1))
  v=normalize(np.cross(axis,[.0,.0,1.0]));w=np.cross(axis,v)
  T=O+axis*(length*.732)
  self.patch(np.stack([O-.0017*v,O+.0017*v,T+.001*v,T-.001*v],1),[(0,1,2,3)],self.get(matname('cherry')+'4'))
  for i in range(5):
   a=theta[:,None]+i*tau/5+R.uniform(-.098,.117,(N,1))
   across=(np.cos(a)*v+np.sin(a)*w)
   perp=(-np.sin(a)*v+np.cos(a)*w)
   L=length*R.uniform(.612,.932,(N,1))
   pts=[T+L*(across*dx+perp*dy+axis*h)for dx,dy,h in [(0.,0.,0.),(.539,-.383,.168),(.91,-.289,.286),(.842,0,.274),(.94,.245,.301),(.566,.381,.155),(.484,.0,.241)]]
   slot=np.take([self.get(matname('pink')+str(i)) for i in (3,4,5,5,4)],R.integers(0,5,N))
   self.patch(np.stack(pts,1),[(0,1,6,5),(1,2,3,6),(3,4,5,6)],slot)
  self.patch(np.stack([T+length*(.16*(v*cos(a)+w*sin(a))+.071*axis)for a in (0.,1.571,3.142,4.712)],1),[(0,1,2,3)],self.get(matname('gold')+'4'))
def Pr(q,x,y,z,k,h,w,r,g):
 for j,c in enumerate('300f24 411b31 591f32 702236 86273c a13944'.split()):arbor.foliage('紫李叶'+str(j),c,.224)
 for j,c in enumerate('b5496a d87586 e6a1b1 ffb5ce fbdfdf fde6e6'.split()):arbor.foliage('山樱瓣'+str(j),c,.189)
 v=r.randrange(2);t=q.a+r.uniform(-pi,pi);pair=[]
 for spring in [True,False] if k=='山樱' else [False]:
  key=k+str(v)+str(int(spring))
  if key not in arbor.family:
   data=Prunus(k,v,spring).result()
   m=arbor.realize(data,'cherry',1,v,key)
   m.name=k+' · '+('花枝' if spring else '叶枝')+' '+str(v+1)
   m['种类']=k
   for j,mat in enumerate(m.materials):
    if mat.name.startswith('冠叶 · cherry') and k=='紫叶李':m.materials[j]=mats['紫李叶'+mat.name[-1]]
    if mat.name.startswith('冠叶 · pink'):m.materials[j]=mats['山樱瓣'+mat.name[-1]]
   rec.inst-=1
  else:m=arbor.family[key]
  ob=add_inst(m,k+(' · 花枝' if spring else ' · 树冠'),g,q.xyz(x,y,z),t,(w/5.4,w/5.4,h/5.6))
  pair.append(ob)
  if k=='山樱':season.switch(ob,'spring',spring)
 if k=='山樱':
  pair[0]['对应季相']=pair[1].name;pair[1]['对应季相']=pair[0].name
 arbor.trees['cherry']+=1;arbor.pits.append((*q.xyz(x,y,z),'cherry',h,w,1,ob.name))
 return ob
class Garden:
 def __init__(self,q,tag,plot,seed=28743,zt=grassZ):
  self.q=q;self.tag=tag;self.base=zt;self.pg=plot
  self.r=Random(seed);self.gaps=Spacing(4.1);self.used=Counter()
 def reserve(self,x,y,r):self.gaps.record(x,y,r)
 def fit(self,x,y,rad,margin,allow):
  for i in range(138 if allow else 1):
   a=2.4*i;dr=allow*sqrt(i/138)
   u=x+cos(a)*dr;v=y+sin(a)*dr
   if self.gaps.conflict(u,v,rad):continue
   if self.pg.covers(Point(u,v).buffer(margin,quad_segs=8)):return u,v
 def tree(self,x,y,k,h,w,level=1,allow=1.07):
  r=self.r;spot=self.fit(x,y,max(.719,w*.325),.714,allow)
  if not spot:return
  u,v=spot;z=self.base
  self.reserve(u,v,max(.724,w*.31));g=self.tag+'/乔木'
  seed=r.randrange(116193);yaw=self.q.a+r.random()*tau
  if k=='deodar':ob=deodar.grow(*self.q.xyz(u,v,z),h,w,seed,g,yaw,level,r.randrange(3))
  elif k in ('紫叶李','山樱'):ob=Pr(self.q,u,v,z,k,h,w,r,g)
  elif k=='young':ob=saplings.grow(*self.q.xyz(u,v,z),h,w,seed,g,yaw,1)
  else:ob=arbor.grow(*self.q.xyz(u,v,z),k,h,w,seed,g,yaw,level)
  ob['分园']=self.tag.split('/')[-1];self.used[k]+=1
  return ob
 def shrub(self,x,y,w,h,k='青',allow=.467):
  spot=self.fit(x,y,w*.251,w*.53,allow)
  if not spot:return
  u,v=spot
  self.reserve(u,v,w*.269)
  ob=hedgeball.shrub(self.tag+'/灌丛',self.q.xyz(u,v,self.base),(w,w*self.r.uniform(.769,.976),h),k,self.r.randrange(3),0,self.r.uniform(-pi,pi))
  ob['分园']=self.tag.split('/')[-1];self.used['shrub']+=1
  return ob
def ring():
 paints()
 rec.chapter('红径围合的树岛','THE LOOP WALK',R.xyz(.034,-22.62,3.04),65.,43,-122,63,7,.178)
 ga=Garden(R,SG,sgrass);r=ga.r
 for d in [-1,1]:
  for i in range(8):
   for j in [3.781,6.899]:ga.reserve(d*j,-16.449-i*3.647,1.285)
  for i in range(4):ga.reserve(8.811*d,-18.217-7.284*i,1.047)
 for x,y,k,h,w in [(-15.636,-32.778,'pine',5.343,5.814),(-12.926,-30.534,'pine',3.896,3.771),
  (-16.331,-54.298,'maple',5.066,4.873),(-14.244,-22.167,'young',5.817,4.196),(-11.53,-14.689,'maple',5.342,4.971),
  (-19.634,-3.478,'pine',6.367,5.736),(-8.67,-10.136,'pine',6.717,5.531),(-12.956,-6.961,'pine',5.491,4.413),
  (-15.589,-17.19,'ginkgo',6.217,3.496),(16.342,-44.715,'ginkgo',5.783,2.993),
  (12.917,-7.913,'deodar',7.214,4.782),(8.143,-10.235,'deodar',7.143,5.374),
  (3.924,-10.282,'deodar',6.735,4.895),(-4.094,-9.879,'deodar',7.603,5.303),
  (-6.318,-50.818,'deodar',6.733,4.11),(6.358,-50.47,'deodar',7.107,4.838)]:
  ga.tree(x,y,k,h,w,1,1.327)
 rec.take('给环形步道中的树岛植黑松，在廊道入口对植雪松',6)
 for i in range(4):
  for j in range(2):
   ga.tree(10.496+2.67*i,-3.237-2.648*j,'紫叶李',r.uniform(3.789,4.392),r.uniform(3.289,3.971),1,.963)
 for i in range(8):
  ga.tree(15.44+.718*sin(i),-20.37-2.798*i,'山樱',r.uniform(3.774,5.873),r.uniform(3.492,4.672),1,1.75)
 for x,y in [(-16,-24.67),(-12.571,-45.21),(-12.19,-42.),(-10.255,-39.46),(11.628,-54.93),(-15.21,-47.14),(-19.33,-44.54),(-11.328,-19.629)]:
  ga.tree(x,y,'山樱',r.uniform(4.12,5.384),r.uniform(3.886,5.683),1,1.441)
 rec.take('按原有植被补入紫叶李和五瓣樱花，单独保留绿叶期版本',6)
 b=Mesh()
 for x,y,a in [(-12.083,-23.34,-.537),(-12.519,-40.317,.516),(13.113,-20.353,-1.183),(17.762,-42.62,-1.667),(16.13,-55.36,1.178),(-15.124,-14.286,.127)]:
  spot=ga.fit(x,y,1.178,1.184,3.14)
  if not spot:continue
  u,v=spot;ga.reserve(u,v,1.186)
  pad=at(box(-1.086,-.641,1.086,.696),u,v,a)
  b.extrude(pad,grassZ-.183,.193,'阶石3')
  bench(b,u,v,grassZ+.01,a,1.835,'木花池2',True,'园路钢')
 commit(b,'树荫下的木座椅','给每张木椅铺一块与地面相接的石材基础')
 for j in range(167):
  u=r.uniform(-21.153,-8.423);y=r.uniform(-7.743,-1.861)
  w=r.uniform(1.171,2.711)
  ga.shrub(u,y,w,r.uniform(.631,1.53),r.choice(['青','暖','青']),.811)
 for j in range(144):
  x,y=r.choice([(-14,-32.01),(16.371,-25.696),(-15.169,-50.213),(-18.971,-24.614),(12.97,-15.465),(-13.442,-38.34),(11.933,-51.711)])
  u=x+r.uniform(-3.491,3.197);v=y+r.uniform(-3.014,3.219)
  w=r.uniform(.964,2.516);ga.shrub(u,v,w,r.uniform(.552,.961)*w,r.choice(['青','暖','青']),.321)
 print('GINKGO GROVE',dict(ga.used),flush=True)
 rec.take('在红砖弯道内侧点入成丛的低矮植物',6)
 # Two small aprons from the lane to the axial entrance. Each point on the far
 # edge is matched with the actual slope of the adjacent pedestrian pavement.
 b=Mesh()
 for x in [0.,-17.424,17.445]:
  xd=4.102 if x==0 else 1.69
  st=len(b.v)
  pave_rect(b,x,-59.346,Z0,xd,2.716,'grainlight' if x==0 else '园路砖6',(.582,.581)if x==0 else(.202,.102),1)
  for j in range(st,len(b.v)):
   u,v,w=b.v[j]
   target=soil.floor(*R.xy(u,v))-R.z+.014
   w+=min(1,max(0,(-58.-v)/2.66))*(target-Z0)
   b.v[j]=(u,v,w)
 commit(b,'廊道南端','把三处步道接回原有的人行道，按坡度逐点校正路沿')
 rec.take('核对两侧树阵与林下慢行通道',8,True,True)
def silverpark():
 silk();ring()


# Overhead figure printed by the university. Ratios of the ends of the stone
# walks are copied against the adjacent parking bays, not against canopy outlines.
def maple_areas():
 lanes=[box(-.01,9.646,49.507,11.539),box(27.653,-.03,30.584,22.036),
        box(-.03,9.173,5.815,15.195),box(42.114,5.069,57.742,11.437)]
 for x,y,r,u,w in [(4.376,15.363,18.175,-1.,3.523),(27.554,20.713,50.353,-1.136,1.846),
  (39.96,11.532,50.087,8.54,2.57),(38.8,10.993,49.326,21.332,2.07),(51.942,5.982,49.962,19.86,1.956),
  (41.724,6.695,56.223,6.874,2.236),(54.467,5.934,65.86,15.52,2.27),(52.311,10.243,63.812,21.8,2.132),
  (57.927,-.53,56.912,16.143,1.962)]:
  lanes.append(LineString([(x,y),(r,u)]).buffer(w*.5,cap_style=2))
 lanes.append(Polygon([(.01,15.18),(5.708,15.175),(4.433,22.03),(-.001,22.03)]))
 lanes.append(box(39.734,4.956,44.723,11.431))
 walks=unary_union(lanes).intersection(areaM)
 greens=unary_union([p for p in parts(areaM-walks)if p.area>.713])
 return areaM-greens,greens
mpaths,mgrass=maple_areas()
stoneZ=.117;soilZ=.192
def maplepath():
 paints();rng=Random(36)
 rec.chapter('枫林书境 · 灰纹铺装','MAPLE WALK',J.xyz(30.8,11.,1.),63.,56,-67,38,6,.291)
 b=Mesh()
 slab=box(.807,10.241,4.539,11.177)
 # Faint and darker diagonal streaks share a single orientation through
 # the junctions. Full stones remain independent to the curved edges.
 def band(i,j,x,y):
  if (i+3)%13 in (0,1):return '灰纹'+str(rng.randrange(6))
  if (i+1)%7 in (0,1):return 'graincream'
  return 'grainlight'
 n0,n1=count['paver'],count['paver_cut']
 tessellate(b,mpaths-slab,stoneZ,.459,.919,band,(27.554,8.707),pi*.248,1,.437,'花岗石勾缝',.007,17406)
 inlaid(b,slab.buffer(-.006),words('枫林书境',2.667,10.71,.861,.884,pi,.782),stoneZ)
 ob=commit(b,'对角拼石和园名','依航拍放出两条平行斜径，中间石板保留灰色窄带',1)
 ob['石板']=count['paver']-n0;ob['裁切']=count['paver_cut']-n1;ob['占地 m²']=round(areaM.area,2)
 b=Mesh()
 b.extrude(mgrass,-.26,.26+soilZ,'湿润土','图书馆 · 坡草')
 for p in parts(mgrass):
  kerb(b,p,soilZ+.018,.185,.067,'阶石4','lxTrim',.883,0)
 commit(b,'三角形绿岛与路缘','沿斜径种植区切出不规则树岛，包一圈花岗石压边',1)
 b=Mesh()
 back=box(.027,-5.122,63.646,-.002)
 tessellate(b,back,stoneZ,.691,.466,'grainwarm',(0,0),0.,1,0.,'jointgrey',.008,3741)
 b.block(39.136,-8.255,-.241,41.78,6.241,.343,'lxJoint',top='asphalt')
 for i in range(15):
  x=19.348+i*2.698
  b.block(x,-7.964,.101,.089,5.633,.003,'mark')
 b.block(38.239,-10.781,.101,37.854,.079,.003,'mark')
 # The west pavement follows the slope to the sports grounds. Lateral
 # matching uses the saved triangles, including the shoulders of the road.
 outer=box(.003,22.002,57.51,25.28)
 holes=unary_union([box(x-.791,22.767,x+.791,24.279)for x in [6.77,17.51,35.29,48.265]])
 st=len(b.v)
 tessellate(b,outer-holes,.0,.75,.58,'graincream',(0,22.),0.,1,.0,'jointgrey',.009,3374)
 b.extrude(holes,-.281,.263,'湿润土')
 def grade0(x,y):
  return max(stoneZ+(22-y)*.012,min(stoneZ+.279,soil.floor(*J.xy(x,y))-J.z+.055))
 for j in range(st,len(b.v)):
  x,y,z=b.v[j];b.v[j]=(x,y,z+grade0(x,y))
 commit(b,'馆后的人行道和停车位','校准停车位和场外人行道，给行道树留下方形树穴',1)
 for x in [6.77,17.51,35.29,48.265]:
  ob=arbor.grow(*J.xyz(x,23.525,grade0(x,23.525)-.044),'maple',7.219,4.59,43624+round(x),MG+'/乔木',J.a+x,1)
  ob['分园']='西侧行道树'
 import streetcars
 for i,kind in enumerate([0,1,0,2,0,1]):
  x=31.489+i*2.698+rng.uniform(-.085,.113)
  q=Frame(*J.xyz(x,-7.786,.102),J.a+(pi if i in (1,4,5)else 0)+rng.uniform(-.026,.026))
  ob=streetcars.setcar(q,kind,MG+'/停靠车辆',['pearlpaint','pearlpaint','blackpaint','wintergrey','pearlpaint','greypaint'][i],0)
  ob['复核照片']=mapleref
 rec.take('按照片的停车方向列入六辆车，车轮与坡度分开检查',6,True,True)
def smallbox(b,x,y,z,l=1.476,w=.519):
 b.block(x,y,z+.061,l-.137,w-.124,.419,'花池框',top='湿润土')
 for d in [-1,1]:
  b.block(x+d*(.5*l-.165),y,z,.129,w-.049,.088,'园路钢')
  for i in range(4):
   b.block(x,y+d*(w*.5-.031),z+.056+i*.112,l-.025,.056,.102,'木花池'+str(i))
   b.block(x+d*(l*.5-.044),y,z+.056+i*.112,.048,w-.092,.101,'木花池'+str(i+1))
  for s0 in [-1,1]:
   b.block(x+d*(.5*l-.055),y+s0*(.5*w-.041),z+.036,.071,.095,.491,'园路钢')
def desk(b,x,y,z,a,n,side,wide):
 i0=len(b.v)
 for d in [-1,1]:
  b.block(.389*d*wide,0,z,.187,.655,.706,'黑砂石')
  b.block(.389*d*wide,0,z+.03,.223,.717,.121,'园路钢')
 b.block(0.,0.,z+.667,wide,.719,.123,'黑砂石')
 b.block(0.,0.,z+.776,wide+.017,.772,.047,'lxGrip')
 for i in range(n):
  u=(i-(n-1)*.5)*.822;v=.852*side
  # Hourglass stools from the lower-left photograph.
  profile=[(.0,.216),(.061,.219),(.208,.099),(.305,.122),(.419,.218),(.454,.201)]
  for (b0,r),(b1,s1)in zip(profile,profile[1:]):
   b.cyl(u,v,z+b0,r,b1-b0,'黑砂石',23,s1)
  b.cyl(u,v,z+.449,.213,.019,'灰纹1',27,.211)
 place(b,i0,x,y,0.,a)
mtools=[(42.787,5.618,.011,3,1,4.693),(53.42,6.494,-.037,2,1,3.132)]
def mapleitems():
 rec.chapter('石桌与木花箱','GARDEN FURNITURE',J.xyz(41.377,4.584,.663),25.621,27,-107,58,7,.216)
 b=Mesh()
 for j in range(8):
  x=31.17+4.314*j
  smallbox(b,x,-4.665,stoneZ)
  hedgerow.run(J,MG+'/木花箱',x,-4.665,stoneZ+.479,1.349,.441,.319,'红叶' if j in [2,3,5]else '嫩绿',0,0,42486+j)
 commit(b,'木制花箱','把八个木花箱布置在人行道边，车头前留出行走空间',1)
 b=Mesh()
 for t in mtools:desk(b,t[0],t[1],stoneZ,*t[2:])
 b.block(40.192,8.272,stoneZ, .562,5.422,.383,'黑砂石',top='灰纹5')
 b.block(40.197,8.274,stoneZ+.373,.678,5.56,.073,'黑砂石')
 for x,y,a in [(28.147,3.867,pi/2),(6.224,13.224,-.844),(50.107,10.726,.0)]:
  assert mpaths.covers(at(box(-.853,-.282,.853,.281),x,y,a)),(x,y)
  bench(b,x,y,stoneZ,a,1.666,'木花池4',False,'园路钢')
 commit(b,'石桌、腰鼓凳和长椅','根据林下照片设计石桌接角与腰鼓形坐凳',1,.014)
 b=Mesh()
 for x,y,h in [(21.411,11.046,3.681),(30.172,7.522,3.622),(28.081,18.102,3.628),(47.159,7.165,3.612),(55.883,7.135,3.918)]:
  if not mpaths.covers(Point(x,y).buffer(.16)):continue
  print('LMARK',x,y)
  b.block(x,y,stoneZ-.139,.258,.214,.146,'灰纹0')
  b.block(x,y,stoneZ,.089,.092,h,'园路钢')
  b.block(x,y,stoneZ+h-.554,.123,.129,.536,'令希 · 乳白灯罩')
  b.block(x,y+.061,stoneZ+h-.561,.146,.058,.674,'园路钢')
  b.block(x,y,stoneZ+h-.029,.143,.183,.133,'园路钢')
 commit(b,'长条形园灯','照着花缘的立灯复原狭长灯头和深色灯壳',1)
 b=Mesh()
 for j,(x,y,w,d,h)in enumerate([(9.247,8.296,1.18,.917,.689),(25.593,12.817,1.449,1.237,.967),(31.729,12.97,1.219,1.052,.682),(37.26,5.353,1.528,.849,.645),(12.724,14.177,1.179,1.34,.714)]):
  if not mgrass.contains(Point(x,y)):continue
  st=len(b.v)
  b.sphere(x,y,soilZ+.091,w*.56,d*.518,h*.69,'灰纹'+str(j%5),24,15,True)
  for k in range(st,len(b.v)):
   u,v,z=b.v[k]
   relx,rely,relz=u-x,v-y,z-soilZ
   s=1.+.085*sin(relx*14.+j+rely*3.61)*cos(rely*6.319+.713*j)+.044*sin(relx*34.6+relz*.719)*cos(41.8*rely)
   b.v[k]=(x+relx*s+.066*relz,y+rely*s+.213*relz,soilZ+relz*s-.082*relx+.092*cos(j)*rely)
 commit(b,'散置景石','沿步道两侧放入低矮的多面景石，底部埋入树岛',1)
 rec.take('从林下位置检查坐凳和通行宽度',7,True,True)
def maplehard():
 maplepath();mapleitems()


def mapleleaf():
 rec.chapter('枫林书境 · 林下','BENEATH THE MAPLES',J.xyz(34.341,11.274,3.452),76.31,38,-66,39,7,.213)
 ga=Garden(J,MG,mgrass,278141,soilZ);r=ga.r
 for x,y,w in [(9.247,8.296,1.18),(25.593,12.817,1.449),(31.729,12.97,1.219),(37.26,5.353,1.528),(12.724,14.177,1.179)]:ga.reserve(x,y,w*.458)
 for x,y,kind,h,w in [
  (4.756,6.472,'redmaple',3.819,3.92),(10.971,13.5,'redmaple',3.585,4.387),
  (8.56,18.34,'maple',4.535,4.413),(18.049,17.779,'maple',5.833,5.317),
  (23.26,19.583,'maple',6.437,5.284),(25.242,5.931,'young',6.489,5.877),
  (21.489,4.352,'maple',7.515,7.012),(32.91,12.054,'redmaple',4.183,4.463),
  (35.231,6.047,'maple',9.119,7.391),(34.349,18.839,'maple',8.129,6.737),
  (39.414,15.721,'maple',10.361,7.871),(43.847,19.691,'plane',11.477,7.971),
  (49.924,15.821,'maple',11.727,8.233),(53.164,20.112,'plane',12.487,7.741),
  (58.833,20.285,'plane',11.951,7.473),(54.491,14.041,'maple',9.61,6.581),
  (42.992,3.571,'maple',10.982,8.211),(46.351,12.491,'maple',11.151,8.967),
  (47.88,3.261,'plane',11.88,7.99),(49.561,3.122,'maple',10.244,8.218),(56.322,2.221,'maple',9.531,6.963),
  (61.961,6.349,'maple',8.442,7.281),(61.686,15.611,'maple',9.896,7.417)]:
  ga.tree(x,y,kind,h,w,1,2.179)
 rec.take('交替布置红叶枫、元宝枫和高大乔木，让浓荫落在东面的桌凳上',6)
 b=Mesh()
 # Flush circular bands of low foliage surrounding the larger specimens.
 for x,y,d in [(8.144,17.232,2.183),(10.994,13.873,1.816),(17.952,16.829,2.519),(25.063,19.751,1.457),
   (4.228,6.449,1.782),(10.526,2.579,1.579),(13.415,2.229,1.711),(31.711,13.947,1.773),(34.39,7.613,1.584)]:
  a0=r.uniform(-pi,pi)
  pg0=organic([move2(x,y,a0+i*tau/10,d*r.uniform(.779,1.196),0)for i in range(10)],.233)
  fill=pg0.intersection(mgrass.buffer(-.111))
  if not fill.is_empty:
   b.extrude(fill,soilZ-.033,.081,'图书馆 · 深草','图书馆 · 绿池')
 for j in range(208):
  u,v=r.choice([(7.,6.09),(11.715,14.182),(9.631,17.721),(17.614,16.909),(25.,18.596),(8.392,3.187),
      (34.311,6.954),(30.998,13.298),(6.441,7.32),(38.276,3.72),(21.317,2.416)])
  u+=r.uniform(-2.516,2.623);v+=r.uniform(-1.963,1.796)
  w=r.uniform(.801,2.143);ga.shrub(u,v,w,w*r.uniform(.243,.57),r.choice(['暖','青','暖']),.539)
 commit(b,'枫树下的小绿岛','临着人行道的一边用黄绿灌丛围出曲线',1)
 # The seats in the reference are partly obscured by small ornamental grasses.
 b=Mesh();groundscatter.grassmat()
 m0=0
 for j in range(2379):
  x=r.uniform(2.13,63.252);y=r.uniform(1.21,21.618)
  p=Point(x,y)
  if not mgrass.contains(p) or mgrass.boundary.distance(p)>.629 or mgrass.boundary.distance(p)<.145:continue
  for i in range(22):
   a=i*2.399
   groundscatter.blade(b,x,y,soilZ-.026,a,.031,r.uniform(.171,.299),r.uniform(.238,.414),.21,'草茎'+str(r.randrange(11)),3)
  m0+=1
 commit(b,'沿石板的细叶草','沿花岗石与树池的接缝补低矮的观赏草',1)
 print('MAPLE STUDY',dict(ga.used),m0,round(mpaths.area,3),flush=True)
 rec.take('复核木花箱的间距和高低树冠的投影',7,True,True)
def connect_north():
 rec.chapter('馆北的路口','NORTH APPROACH',J.xyz(47,-6.274,1.117),86.5,44,-74,35,7,.194)
 # The parking lane lies north of the reading wing. Connect it to the
 # through road with one graded access lane sampled at 62 cm intervals.
 b=Mesh()
 approach=curve([(18.248,-14.403),(42.151,-14.403),(65.271,-14.403),(80.17,-13.523),(90.219,-10.039)],.314)
 left=-11.376;right=-17.485
 for j in range(122):
  for side in [-1,1]:
   i0=len(b.v)
   for i,d in [(j,0),(j+1,0),(j+1,3.067*side),(j,3.067*side)]:
    x,y,a=section(approach,min(approach.length,i*approach.length/122))
    x-=sin(a)*d;y+=cos(a)*d
    s=max(0,min(1,(x-59.)/25.))
    surface=.097*(1.-s)+(soil.floor(*J.xy(x,y))-J.z+.035)*s
    b.v.append((x,y,surface))
   indices=list(range(i0,i0+4))
   if side<0:indices.reverse()
   b.face(indices,'asphalt',False)
 # Edge skirt below the pad and faded interruption line in the lane.
 for y in [right+.021,left-.028]:
  b.block(39.13,y,-.158,41.773,.068,.254,'lxTrim')
 for i in range(9):
  b.block(20.23+4.496*i,-14.409,.0967,1.34,.113,.0033,'mark')
 for j in range(7):
  x=60.724+j*.518
  b.block(x,-14.401,.1005,.296,5.95,.0035,'mark')
 for k in range(14):
  x=20.704+2.698*k
  for side in [-1,1]:
   b.block(x+.536*side,-5.627,.102,.674,.115,.095,'lxGrip')
   for side2 in [-1,1]:b.block(x+.536*side+.185*side2,-5.627,.196,.111,.112,.008,'mark')
 commit(b,'停车区和过街标线','把车位后方的通道顺地坡接到车道，在车位前端补橡胶挡轮器',1)
 b=Mesh()
 crossing=box(60.033,-11.352,63.667,-5.128)
 tessellate(b,crossing,stoneZ,.714,.41,'graincream',(60.03,-5.12),0.,1,.0,'jointgrey',.009,4274)
 strip=box(57.512,22.003,64.,25.449)-turning.buffer(.241)
 wedge=box(63.638,.0,80.217,22.002)-turning.buffer(.23)
 turn=(wedge.union(strip))-turning.buffer(2.754)
 gradepath=(wedge.union(strip))-turn
 st=len(b.v)
 tessellate(b,gradepath,.0,.616,.548,'grainlight',(63.64,12.054),-.989,1,.5,'jointgrey',.008,3174)
 def sidegrade(x,y):
  return max(.101,soil.floor(*J.xy(x,y))-J.z+.11)
 for i in range(st,len(b.v)):
  x,y,z=b.v[i];b.v[i]=(x,y,z+sidegrade(x,y))
 st=len(b.v)
 # Fill the small triangle on the inside of the curved walk with grass.
 for y0 in np.arange(0,22.2,1.23):
  for x0 in np.arange(63.638,77.1,1.23):
   p=turn.intersection(box(x0,y0,x0+1.23,min(22.,y0+1.23)))
   if p.area>.003:
    b.extrude(p,-.262,.327,'湿润土','图书馆 · 坡草',bottom=False)
 for i in range(st,len(b.v)):
  x,y,z=b.v[i];b.v[i]=(x,y,z+sidegrade(x,y))
 commit(b,'路口树岛与坡道','沿道路内缘拼接转角步道，按坡度修正斜向石板',1)
 # Match short evergreen groups to the shaded western corner, away from the lane.
 b=Mesh()
 verge=box(-.053,-10.258,16.758,-5.146)
 b.extrude(verge,-.142,.334,'湿润土','图书馆 · 坡草')
 kerb(b,verge,.219,.232,.138,'阶石4','lxTrim',.923,0)
 commit(b,'馆北树池','在馆北墙与花箱停靠区之间留一列花木',1)
 for j,x in enumerate([1.791,6.614,11.372,15.235]):
  ob=arbor.grow(*J.xyz(x,-7.632,soilZ),'maple' if j%2 else 'plane',9.31+j*.247,6.425,3372+j,MG+'/乔木',J.a+j*2.397,1)
  ob['分园']='北墙树池'
 for x,y in [(67.71,2.081),(65.847,8.134),(65.177,13.507)]:
  if not turn.covers(Point(x,y).buffer(.502)):continue
  ob=arbor.grow(*J.xyz(x,y,sidegrade(x,y)+.054),'maple',8.379,5.822,7523+round(x),MG+'/乔木',J.a+y,1)
  ob['分园']='路口乔木'
 rec.take('验证石桌后的树冠能遮住一部分桌面，树干不进入车道',7,True,True)
def maple():
 maplehard();mapleleaf();connect_north()
def lxparks():
 silverpark();maple()

