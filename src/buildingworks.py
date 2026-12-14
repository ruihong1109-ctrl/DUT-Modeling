"""Built status from the school's field reports. No finished renders copied from brochures."""
from masonry import *
import urban,soil
import status26 as phase
from random import Random
from shapely import segmentize
from shapely.affinity import translate
from collections import Counter
import math
Zone='14 · 在建工程 · 2026年11月'
codes=Counter()
stages={'AMN':'北塔主体已封顶，外墙砌筑中','AMS':'南塔主体已封顶，外墙砌筑中','MFG':'11月30日封顶，保留架体与挑板','ATI':'11月17日封顶，地上低层砌筑中'}
painted=dict(zip(phase.dorms,[.60,.40,.70,.50,.30,.20]))
def coat():
 if '工地 · 墨线' in mats:return
 urban.walls()
 for k,b,t in [('水泥','989891',.416),('养护','86877f',.427),('墙端','aaabad',.234),('砂浆','adafa4',.306),('砌块','b0aba1',.178),('填墙','9f6351',.226),('岩棉','ae9374',.348),('零散灰','908980',.49),('红土','90765a',.694),('墨线','303844',.252),('槽钢','656a72',.128),('镀锌','bcbeb7',.294),('朱砂','9b493c',.212),('钢网','3d6687',.338),('吊机','d58d28',.175),('塔线','343739',.108),('围挡','285e49',.143),('天蓝','467e9c',.172),('螺栓','57352a',.268),('挡脚','c07042',.123),('蓝顶','487e9c',.32),('隔离','dfd9c6',.209)]:
  mt=k in ['吊机','槽钢','镀锌','塔线','围挡','天蓝','螺栓','挡脚','蓝顶']
  material('工地 · '+k,b,.391 if mt else .742,.371 if mt else .017,0,t,2.476,.01 if not mt else .001)
 for j,c in enumerate(['366486','355c81','3b6387','396d90','4a7299']):
  mat=material('围网'+str(j),c,.778,.024,0,.437,5.571,.006)
  nt=mat.node_tree;no=nt.nodes;link=nt.links.new;main=no.get('Principled BSDF')
  trans=no.new('ShaderNodeBsdfTransparent');trans.location=(-61,446)
  mix=no.new('ShaderNodeMixShader');mix.location=(381,244);mix.inputs[0].default_value=.753
  link(trans.outputs[0],mix.inputs[1]);link(main.outputs[0],mix.inputs[2])
  out=no.get('Material Output');out.location=(631,252);link(mix.outputs[0],out.inputs[0])
def mat(k):return '工地 · '+k
def send(k,q,b,bit,record,typ='主体'):
 p,d=bldg[k];nm=d['name']
 meta=info(k,'以施工简报的实体进展为准。平面参照公示图，仅作定位。')
 meta.update({'参考编号':k,'外观参考':phase.progress,'节点日期':phase.observed,'作业面':phase.more,'模型层数':int(d['building:levels']),'说明':'层高与位置近似。柱网、脚手架、塔吊和料堆属于场景细节，依照片估算。'})
 meta['施工状态']=stages.get(k,'外墙抹灰、保温施工中')
 if k in painted:meta['外保温进度']=str(int(painted[k]*100))+'%'
 ob=q.put(b,nm+' · '+bit,Zone+'/'+nm+'/'+typ,info=meta)
 if record:rec.take(record,6)
 return ob
def sideframe(b,p,n,h,small=False):
 p=orient(p,1.)
 pitch=4.433 if small else 7.756
 for x,y,length,a in urban.loops(p):
  if length<.695:continue
  ib=len(b.v)
  nc=max(1,round(length/3.186) if small else ceil(length/pitch))
  for j in range(nc):
   x1=-.5*length+j*length/nc+(.264 if small else .161)
   b.block(x1,.272,.038,.523,.528,n*h,mat('墙端'))
  for j in range(n):
   z=(j+1)*h
   b.block(0,.116,z-.371,length,.409,.411,mat('水泥'))
  place(b,ib,x,y,0.,a)
def mainframe(k,q,p,n,h,r):
 b=Mesh()
 corners=[soil.floor(*q.xy(*v))for v in p.convex_hull.exterior.coords]
 z=min(min(corners)-q.z-1.11,-1.041)
 b.extrude(p.buffer(.231,join_style=2),z,.14-z,mat('养护'),mat('水泥'))
 for j in range(n):
  b.extrude(p,(j+1)*h-.18,.249,mat('水泥' if j!=n-1 else '墙端'),mat('养护'))
 sideframe(b,p,n,h,k in phase.dorms)
 l,d,u,t=p.bounds
 for x in np.arange(l+4.73,u,7.21):
  for y in np.arange(d+4.13,t,6.932):
   if p.contains(box(x-.6,y-.6,x+.6,y+.6)):
    b.block(x,y,.038,.571,.603,n*h,mat('水泥'))
    codes['柱']+=1
 # Shear walls, cores and bare rooftop bulkheads.
 inside=p.buffer(-1.617,join_style=2)
 if not inside.is_empty:
  cx,cy=inside.representative_point().coords[0]
  core=box(cx-2.59,cy-1.917,cx+2.59,cy+1.917).intersection(inside)
  if core.area>4:
   ext=2.471 if k in phase.dorms or k=='ATI' else .716
   b.extrude(core-core.buffer(-.289,join_style=2),.072,n*h+ext,mat('水泥'))
   if ext>2:b.extrude(core,n*h+ext-.013,.14,mat('养护'))
  b.extrude(p-p.buffer(-.214,join_style=2),n*h+.023,.44 if k in phase.dorms else .273,mat('墙端'))
 # Low roof service walls and material staging. Keep everything supported
 # on the slab, with a protected zone around cores, voids and parapets.
 roof=n*h+.065
 deck=inside if inside.is_empty else inside-core.buffer(1.16,join_style=2)
 used=[]
 for j in range(135):
  x,y=r.uniform(l,u),r.uniform(d,t)
  rack=k in phase.dorms and len(used)<3
  dx,dy=(7.173,3.531) if rack else (r.uniform(1.181,3.371),r.uniform(.83,2.321))
  pg=box(x-dx/2,y-dy/2,x+dx/2,y+dy/2)
  if not deck.contains(pg)or any(other.distance(pg)<1.41 for other in used):continue
  used.append(pg)
  if rack:
   hh=r.uniform(2.317,2.891)
   b.extrude((pg-pg.buffer(-.231,join_style=2))-box(x-1.13,y-dy/2-.1,x+.3,y),roof,hh,mat('墙端'))
   b.block(x-.51,y-dy/2+.12,roof+2.041,1.72,.239,hh-2.,mat('水泥'))
   for u0 in (-dx*.29,.133*dx):b.block(x+u0,y,roof,.211,dy-.381,hh,mat('水泥'))
   for sg in [-1,1]:
    for j0 in range(5):b.cyl(x-dx*.5+.168+j0*dx*.233,y+sg*(dy*.5-.116),roof+hh-.011,.027,.514,mat('螺栓'),5)
   codes['屋面施工间']+=1
  elif j%3==1:
   for depth in range(r.randrange(2,6)):
    b.block(x,y,roof+depth*.142,dx,dy,.143,mat('岩棉'if k in phase.dorms else '砂浆'))
   codes['保温板垛']+=1
  elif j%3==0:
   b.block(x,y,roof,dx,dy,.412,mat('养护'))
   b.block(x,y,roof+.41,dx+.08,dy+.08,.175,mat('天蓝' if j%2 else '镀锌'))
  else:
   for m0 in range(5):b.block(x,y+(m0-2)*dy*.192,roof,dx,dy*.17,.157,mat('螺栓'))
  if len(used)>min(25,round(p.area/94.)):break
 return b
def dormant(b,q,p,k,n,h,r):
 # Closely spaced residential bays. North and south facade finish follows
 # the relative share of plaster and insulation in the progress bulletin.
 ratio=painted[k]
 for x,y,w,a in urban.loops(orient(p,1)):
  ib=len(b.v)
  if w<2.418:
   b.block(0.,.06,.096,w,.32,h*n,mat('砂浆'));place(b,ib,x,y,0.,a);continue
  bays=max(1,round(w/3.186));step=w/bays
  for col in range(bays):
   u=(col-.5*(bays-1))*step
   # Imperfect vertical columns of infill following the progress image.
   count=min(n,max(0,round(n*(ratio+.228*cos(.705*col+1.981*a)+r.uniform(-.131,.071)))))
   for f in range(n):
    z=f*h
    if f<count:
     finish=mat('砂浆')if (col+f//6)%4!=1 else mat('岩棉')
    else:finish=mat('填墙'if r.random()<.61 else '水泥')
    sill=.96 if f>0 else 1.174
    b.block(u,-.029,z+.036,step,.311,sill,finish)
    b.block(u,.112,z+h-.662,step,.529,.661,finish)
    b.block(u-step/2+.262,-.008,z+.073,.542,.653,h-.083,finish)
    if w<14 or col%5==4 or f==n-1:
     b.block(u+step/2-.491,.092,z+sill,.967,.496,h-sill-.174,finish)
    if f<count:
     b.block(u-step/2+.219,-.227,z+.055,.598,.324,h-.033,finish)
    codes['墙格']+=1
  place(b,ib,x,y,0.,a)
def gardenmesh(b,q,p,k,n,h,r,other):
 # Curtain nets with a real space behind. No glazing, signage or finished
 # architectural skins on a building whose exterior is still in progress.
 h1=h*n
 for x,y,w,a in urban.loops(orient(p,1)):
  if w<.75:continue
  if any(g.covers(Point(move2(x,y,a,0.,-.497))) and lev>=n for g,lev,dh in other if g is not p):continue
  ib=len(b.v)
  na=ceil(w/2.101);nb=ceil((h1+1.336)/2.112)
  tx=(w+1.866)/na;ty=(h1+1.336)/nb
  for j in range(na+1):
   x1=(j-na*.5)*tx
   px,py=move2(x,y,a,x1,-.977)
   low=min(.057,soil.floor(*q.xy(px,py))-q.z-.072)
   b.block(x1,-.977,low,.058,.058,h1+1.402-low,mat('镀锌'))
   if j%3==1:
    for dz in range(n):
     b.block(x1,-.471,dz*h+.256,.064,1.142,.094,mat('槽钢'))
  for j in range(nb+1):b.block(0,-.954,j*ty,w+1.924,.061,.061,mat('镀锌'))
  for j in range(na):
   xx=(j+.5-na*.5)*tx
   for v in range(nb):
    if v==0 and j==na//2 and w>7.1:continue
    z0=v*ty
    b.poly([(xx-tx/2,-.927,z0),(xx+tx/2,-.927,z0),(xx+tx/2,-.927,z0+ty),(xx-tx/2,-.927,z0+ty)],'围网'+str(r.randrange(5)))
    if (j+v)%5==0:
     b.beam((xx-tx/2,-1.013,z0),(xx+tx/2,-1.013,z0+ty),.038,mat('隔离'))
    codes['外网']+=1
  for j in range(n):
   b.block(0.,-.505,(j+1)*h-.154,w+1.754,1.008,.083,mat('槽钢'))
   if j%3==0:b.block(0.,-.999,j*h+.112,w+1.79,.073,.109,mat('挡脚'))
  if k in ('AMN','AMS','ATI'):
   for j in range(na):
    if j%2:continue
    xx=(j+.5-na*.5)*tx
    for lv in range(2 if k!='AMN' else 3):
     if r.random()>{'AMN':[.95,.95,.80],'AMS':[.80,.30],'ATI':[1.,.60]}[k][lv]:continue
     b.block(xx,.111,lv*h+.071,tx-.09,.253,h*r.uniform(.693,.89),mat('砌块'))
  place(b,ib,x,y,0.,a)
def superstructure(k):
 x,y,a,blocks=phase.wings[k]
 q=Frame(x,y,ground(k),a);rnd=Random(urban.seed_for(k))
 title=bldg[k][1]['name']
 cap=max(n*h for p,n,h in blocks)
 if k not in phase.dorms:
  rec.chapter(title,'STRUCTURE IN PROGRESS',q.xyz(*((26.,27.)if k=='AMN'else (0,0)),cap*.428),151. if k!='AMS'else 85.,31.,-74.,45.,6,.217)
 for i,(p,n,h)in enumerate(blocks):
  b=mainframe(k,q,p,n,h,rnd)
  send(k,q,b,'楼板与柱网 '+str(i+1),('按公布层数建立'+title+'的楼板，保留屋面和外墙施工面')if k not in phase.dorms else None)
  b=Mesh()
  if k in phase.dorms:
   dormant(b,q,p,k,n,h,rnd)
   what=title+'外墙，依照施工进度保留未封闭的窗口'
  else:
   gardenmesh(b,q,p,k,n,h,rnd,blocks)
   what='按现场照片挂设外网，露出屋面和仍在砌筑的墙体'
  send(k,q,b,'外框 '+str(i+1),what,'外立面')
 codes['在建楼体']+=1


def towercrane(b,q,x,y,h,L,ang):
 # Freestanding tower, mast legs tied to a concrete pedestal, diagonal
 # lattice at all levels. No free-floating or fully extended hook.
 z=soil.floor(*q.xy(x,y))-q.z
 st=len(b.v);d=.814;nt=math.ceil(h/2.084);step=h/nt;P=mat('吊机');S=mat('塔线')
 b.block(0,0,-2.247,4.591,4.589,2.578,mat('水泥'))
 a0=[(-d,-d),(d,-d),(d,d),(-d,d)]
 for i,start in enumerate(a0):
  end=a0[(i+1)%4]
  b.block(*start,.22,.127,.127,h,P)
  for j in range(nt):
   za=.313+step*j
   b.beam((*start,za),(*end,za),.069,P)
   p,t=[start,end] if j%2==0 else [end,start]
   b.beam((*p,za),(*t,za+step),.076,P)
 b.block(0.,0.,h+.17,2.841,2.478,.461,P)
 b.block(.036,-1.371,h-1.191,1.241,1.155,2.187,P)
 b.block(.065,-1.448,h-.644,1.253,1.14,1.147,'glass')
 b.cyl(.0,.0,h+.42,1.083,.617,mat('槽钢'),13)
 # The apex sits above the slew ring. Two ties to the cantilever
 # and one to the counterweight end.
 for sy in [-1,1]:
  for sx in [-1,1]:b.beam((sx*.96,sy*.804,h+.9),(0.,sy*.278,h+6.179),.103,P)
  for x0 in [.328*L,.836*L,-.234*L]:
   b.tube((0.,sy*.268,h+6.131),(x0,sy*.55,h+1.397),.026,S,6)
 b.block(0.,0.,h+6.043,.482,.84,.347,P)
 for j in [-1,1]:b.beam((-.267*L,j*.618,h+1.061),(L,j*.618,h+1.061),.134,P)
 b.beam((-.267*L,.0,h+2.176),(L,.0,h+2.176),.111,P)
 nn=ceil(L*1.267/1.561);dx=L*1.267/nn
 for j in range(nn):
  u=-L*.267+j*dx
  for sy in [-1,1]:
   b.beam((u,.618*sy,h+1.057),(u+dx*.5,0.,h+2.168),.053,P)
   b.beam((u+dx,.618*sy,h+1.057),(u+dx*.5,0.,h+2.168),.053,P)
  b.beam((u,-.623,h+1.077),(u,.623,h+1.077),.093,P)
 for i in range(4):b.block(-L*.267+.348+i*.593,.0,h-.587,.567,1.605,2.184,mat('水泥'))
 sx=L*.619
 b.block(sx,.0,h+.632,1.213,1.519,.407,mat('槽钢'))
 for dx in [-.29,.29]:b.tube((sx+dx,0.,h+.794),(sx+.334*dx,0.,h-3.122),.026,S,6)
 b.block(sx,.0,h-3.411,.488,.37,.521,P)
 b.rail([(sx+.233*cos(t),0.,h-3.563+.246*sin(t))for t in np.linspace(pi/2,2*pi,10)],.056,S,6)
 place(b,st,x,y,z,ang)
 codes['塔吊']+=1
def grounds(name,pg):
 # Keep the rough surface in contact with the existing TIN. Use pairs of
 # short runs over each grade change, including the tracking of the corrugated fence.
 r=Random(urban.seed_for(name))
 x,y=pg.centroid.coords[0]
 q=Frame(x,y,soil.floor(x,y))
 pg=max(parts(pg-roadpg.buffer(.226,join_style=2)),key=lambda p:p.area).simplify(.053)
 local=translate(pg,-x,-y)
 def zp(a,c):return soil.floor(x+a,y+c)-q.z
 cranes={'宿舍三期':[(westsite.xy(179.637,534.92),58.12,45.26,-.276),(westsite.xy(228.896,469.5),59.772,42.156,-2.477)],'数学中心':[((647.731,-324.892),34.52,37.142,1.2)],'交叉中心':[((750.467,-197.552),26.321,28.973,-.311)],'先进技术':[(westsite.xy(185.907,-234.611),48.944,49.216,.4)]}[name]
 avoid=[]
 for xy,ht,le,ang in cranes:
  uv=q.inv(*xy)
  corners=[move2(*uv,ang,s*2.3,t*2.3)for s in [-1,1]for t in [-1,1]]
  footprint=Polygon(corners).convex_hull
  assert local.contains(footprint) and bunion.distance(Point(xy))>2.94,(name,xy)
  avoid.append(footprint.buffer(.49))
  zc=zp(*uv)
  print('PEDESTAL',name,xy,round(zc+q.z,3),[round(zp(*v)-zc,3)for v in corners],flush=True)
 b=Mesh();x1,y1,x2,y2=local.bounds;step=2.68
 for yy in np.arange(y1,y2,step):
  for xx in np.arange(x1,x2,step):
   g=box(xx,yy,xx+step,yy+step).intersection(local)
   if g.is_empty or g.area<.02:continue
   for p in parts(g):
    pts,faces=tri(p)
    for ijk in faces:
     b.poly([(u,v,zp(u,v)+.058)for u,v in (pts[j] for j in ijk)],mat('红土'))
 for a,c,L,ang in urban.loops(orient(local,1)):
  n=max(1,ceil(L/2.631))
  for i in range(n):
   if L>59 and i in (n//2,n//2+1,n//2+2):continue
   start=move2(a,c,ang,L*(i/n-.5),.0)
   end=move2(a,c,ang,L*((i+1)/n-.5),.0)
   low=zp(*start);hi=zp(*end)
   b.beam((*start,low+.109),(*end,hi+.109),.246,mat('养护'),.427)
   b.beam((*start,low+1.386),(*end,hi+1.386),.089,mat('围挡'if name in ('先进技术','交叉中心')else '隔离'),2.19)
   b.beam((*start,low+2.445),(*end,hi+2.445),.129,mat('镀锌'),.104)
   b.block(*start,low-.195,.127,.123,2.674,mat('天蓝')if i%3==0 else mat('槽钢'))
 grp=Zone+'/现场 · '+name
 def out(b,st,what):
  if not b.f:return
  ob=q.put(b,name+' · '+st,grp,info={'来源':phase.progress,'说明':'仅据外观估计的施工现场，设备位置、堆料点和数量没有实测。'})
  rec.take(what,6)
 out(b,'场坪与围挡','沿施工边界顺坡布置分段围挡，给现场出入口留空')
 b=Mesh()
 for i in range(123 if name=='宿舍三期'else 49):
  u=r.uniform(x1,x2);v=r.uniform(y1,y2)
  rect=box(u-2.21,v-1.87,u+2.21,v+1.87)
  if not local.contains(rect) or bunion.distance(Point(x+u,y+v))<4.137 or any(a.intersects(rect)for a in avoid):continue
  avoid.append(rect)
  h=zp(u,v);idx=len(b.v)
  corners=[zp(*v0)for v0 in rect.exterior.coords]
  hi,lo=max(corners),min(corners)
  if i%3!=2:
   b.block(0.,0.,lo-.217,4.234 if i%3 else 2.653,1.413,hi-lo+.345,mat('零散灰'))
   h=hi+.129
  if i%3==0:
   for col in range(3):
    for j in range(5):b.block((col-1)*.842,0.,h+j*.26,.791,1.253,.26,mat('砌块'))
  elif i%3==1:
   for row in range(2):
    for j in range(9):b.tube((-2.,(j-4)*.111,h+.047+row*.102),(2.,(j-4)*.111,h+.047+row*.102),.051,mat('螺栓'),6)
  else:
   b.sphere(.0,.0,h+.013,1.623,.946,.944,mat('天蓝'if i%2 else '零散灰'),8,5,False,.214,r)
  place(b,idx,u,v,.0,r.uniform(-.437,.431))
 out(b,'现场堆料','在空场补入分垛砌块、覆盖材料和成捆钢管')
 b=Mesh()
 # Two and three bay temporary work sheds. Reject collisions with
 # footprints, stacks, access and crane plinths before drawing anything.
 for kk in range(268):
  u,v=r.uniform(x1,x2),r.uniform(y1,y2)
  a=westsite.a if name in ('宿舍三期','先进技术') else .01
  if kk%2:a+=pi*.5
  w=5.92 if kk%3 else 8.78
  rect=Polygon([move2(u,v,a,i*(w*.5+.48),j*2.03)for i,j in [(1,1),(-1,1),(-1,-1),(1,-1)]])
  if not local.contains(rect)or any(g.intersects(rect)for g in avoid)or bunion.distance(q.pg(rect))<1.93:continue
  zz=[zp(*xy)for xy in rect.exterior.coords];dz=max(zz)-min(zz)
  if dz>.362:continue
  h=max(zz);st=len(b.v)
  b.block(0,0,h-dz-.283,w+.17,3.426,dz+.504,mat('水泥'))
  b.block(0,0,h+.221,w,3.296,2.767,mat('隔离'))
  b.block(0,0,h+2.953,w+.265,3.53,.219,mat('蓝顶'))
  for j in range(round(w/.23)):
   b.block(j*.23-w/2,0,h+3.163,.051,3.498,.055,mat('天蓝'))
  for j in (-1,1):
   for xh in np.linspace(-w/2,w/2,round(w/2.953)+1):b.block(xh,j*1.642,h+.192,.109,.109,2.938,mat('天蓝'))
  b.block(-w/2+.77,-1.653,h+.24,1.013,.124,2.15,mat('槽钢'))
  for j in range(round(w/2.961)-1):
   b.block(-w/2+3.877+j*2.637,-1.653,h+1.19,1.431,.143,.965,'glass')
  avoid.append(rect)
  place(b,st,u,v,0.,a)
  codes['工棚']+=1
  if codes['工棚']>=4*(list(phase.areas).index(name)+1):break
 out(b,'工棚','在避开料垛和塔基的缓坡上放置临时周转棚')
 b=Mesh()
 for xy,ht,le,ang in cranes:towercrane(b,q,*q.inv(*xy),ht,le,ang)
 out(b,'塔吊','连接格构立柱、平衡臂和前端斜拉索，按主体进度确定起重臂高度')
def build():
 coat()
 for k in ('AMN','AMS','MFG','ATI'):superstructure(k)
 rec.chapter('西区三期 · 保温施工','WEST RESIDENCES',(*westsite.xy(205.,508.),59.12),257.,34.,-55.,52.,6,.207)
 for k in phase.dorms:superstructure(k)
 for n,g in phase.areas.items():
  x,y=g.centroid.coords[0];a,b,u,v=g.bounds
  rec.chapter(n+' · 现场','ON SITE',(x,y,soil.floor(x,y)+13.),1.09*max(u-a,v-b),41,-54,37,6,.219)
  grounds(n,g)
 rec.take('在十一月实景与现状网格间核对封顶和外墙的不同进度',7,True,True)
 print('AS BUILT',dict(codes),flush=True)

