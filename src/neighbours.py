"""The city is background. Carry adjoining mapped footprints to the first
street blocks. Smaller rows between these and the edge are explicitly
approximate, visually grouped and individually editable.
"""
import urban,northshore,site_data as sd,soil
from kernel import *
from shapely.affinity import translate
from dataclasses import replace
from collections import defaultdict
from random import Random
source='https://www.openstreetmap.org/copyright'
out=sd.CITY+'/近邻 · 街块'
excepted=northshore.citylots
def mapped():
 urban.walls()
 clusters=defaultdict(list);r=Random(36105)
 bad=unary_union([sd.bunion.buffer(1.076,quad_segs=2),sd.roadpg.buffer(-.42,quad_segs=2),sd.athletes.buffer(1.08),sd.waters,*excepted])
 shapely.prepare(bad)
 existing=set(urban.loaded)
 for k,(p,t)in sd.build.items():
  if k in sd.bldg or k in sd.status26.closedkeys:continue
  if k in existing:excepted.append(p);continue
  if p.is_empty or p.area<58 or not sd.surface_box.buffer(-2.5).covers(p)or bad.intersects(p)and bad.intersection(p).area>2.607:continue
  if any(p.intersects(q)and p.intersection(q).area>.43 for q in excepted):continue
  x,y=p.centroid.coords[0];angles=[soil.floor(*pt)for pt in p.convex_hull.exterior.coords]
  if max(angles)-min(angles)>11.:continue
  zone='南' if y<-403. else '东' if x>531. else '北'if y>387 else '西'
  excepted.append(p);clusters[zone].append((k,p,t))
 for zone,vs in clusters.items():
  i=0
  while vs:
   p0=vs[0][1].centroid
   lot=[g for g in vs if g[1].centroid.distance(p0)<478.][:39]
   sh=unary_union([g[1]for g in lot]);c=sh.convex_hull.centroid;l,b,h,u=sh.bounds
   i+=1
   rec.chapter(zone+'侧街坊 · '+str(i),'NEARBY STREETS',(c.x,c.y,soil.floor(c.x,c.y)+12),max(202.,hypot(h-l,u-b)*1.32),42,-109,31,6,.16)
   for j,(k,p,t)in enumerate(lot):
    vs.remove((k,p,t))
    x,y=p.centroid.coords[0];q=Frame(x,y,soil.floor(x,y))
    sty=urban.order(k,p,t,True)
    if p.area>1531. and sty.floors>7:sty=replace(sty,floors=6)
    if t.get('building')in ('garage','garages','kiosk','shed'):sty=replace(sty,floors=1)
    if sty.floors<3 and min(p.bounds[2]-p.bounds[0],p.bounds[3]-p.bounds[1])>12.:sty=replace(sty,floors=4)
    ss='立面高度和配色按邻近楼群估测。仅用于主校区外轮廓。'
    urban.record_block(k,zone+'侧背景 · '+k,out+'/'+zone+'面',q,list(parts(translate(p,-x,-y))),sty,0,{'平面来源':'OpenStreetMap · '+k,'说明':ss},src=source)
    if (j+1)%7==0 or j==len(lot)-1:rec.take('把校外相邻街区的轮廓落到坡地，保留原有巷道和山势',6)
 print('NEIGHBOURHOOD mapped',len(urban.loaded-existing),flush=True)
def city():
 mapped()
 # Each proposal must lie completely off campus, outside any known building,
 # roadway, ball court, lake and the surveyed woodlands on the hills.
 blocks=[p for k,(p,t)in sd.build.items() if k not in sd.bldg]
 forest=[sd.pg(v)for k,(v,t)in sd.ws.items()if t.get('landuse')=='forest'and len(v)>2]
 extra=box(-560.,-160.,-453.,196.)
 avoid=unary_union([sd.boundary.buffer(6.18),sd.walkpg.buffer(1.08,quad_segs=2),sd.athletes.buffer(3.),sd.waters.buffer(3.),extra,*forest,*excepted,*blocks])
 shapely.prepare(avoid)
 n=0;r=Random(799138);occupied=[]
 sections=[
  ('凌水街区',(-743.,-635.),[
  (-1083.,-691.,.095,6,6,39.4,16.8,51.),(-1083.,-638.,.13,6,6,40.7,14.2,53.7),
  (-1022.,-566.,.127,8,6,42.6,16.3,59.4),(-1068.,-497.,.199,9,6,41.4,15.4,60.1),
  (-1017.,-425.,.104,8,6,42.,14.6,61.4),(-1022.,-352.,.105,8,6,43.,14.2,59.8),
  (-921.,-300.,.145,7,6,41.,15.2,65.),(-978.,-109.,-.12,5,7,35.,17.1,59.4),
  (-1198.,-197.,.076,4,15,36.,14.7,51.3),(-1171.,-277.,.064,3,16,39.,14.6,54.7),
  (-1036.,-768.,-.14,7,13,38.8,19.,63.9),(-918.,-852.,-.22,6,12,41.,18.,68.2),
  (-858.,-958.,-.145,5,20,37.4,18.,73.),(-752.,-1047.,.0,5,18,41.,18.,65.3)]),
  ('校园南侧',(-33.,-718.),[
  (-338.,-448.,-.049,10,6,36.,14.,54.),(-246.,-494.,-.064,9,6,36.9,13.,54.),
  (-397.,-564.,.018,12,6,38.,14.,61.),(-416.,-610.,.018,12,6,38.,14.,61.),
  (-422.,-686.,.106,12,7,38.8,16.,62.5),(-354.,-757.,.104,11,7,35.4,16.3,65.5),
  (-358.,-825.,.0,13,11,37.6,15.4,62.1),(-484.,-919.,.049,14,10,41.,16.,64.2),
  (-362.,-1012.,.017,14,17,38.,14.6,68.),(71.,-1064.,.0,10,15,37.5,16.,61.3)]),
  ('东侧远景',(1094.,-191.),[
  (797.,-378.,.05,7,7,37.,16.,58.),(875.,-478.,.082,6,8,41.4,16.,64.),
  (778.,-569.,.087,8,6,35.,13.9,54.),(781.,-642.,.132,7,7,42.,17.,64.),
  (1127.,-285.,.129,3,9,35.,16.,69.),(1100.,-192.,.176,4,8,41.,16.,57.),
  (1067.,-76.,.073,4,12,37.,17.,55.),(1066.,9.,.107,4,12,42.,16.,57.),
  (943.,251.,.107,6,7,39.,15.,60.),(985.,322.,.107,5,6,45.,16.,62.),
  (1006.,403.,.107,5,7,41.,16.,61.),(1112.,495.,.13,4,10,43.,16.,65.),
  (891.,657.,.092,7,11,45.,18.,67.),(911.,785.,.013,7,15,43.,16.,71.),
  (803.,895.,.098,7,17,38.,17.,72.),(658.,989.,.076,9,19,36.,17.,64.8)])]
 for title,xy,rows in sections:
  rec.chapter(title,'CITY BACKDROP',(*xy,31.1),1241,36,-101.,38,6,.18)
  grp=sd.CITY+'/远景推定/'+title
  added=0
  for j,(xx,yy,a,n0,fl,w0,d0,pitch)in enumerate(rows):
   for i in range(n0):
    x,y=move2(xx,yy,a,i*pitch,r.uniform(-1.7,1.7))
    w=w0*r.uniform(.891,1.112);d=d0*r.uniform(.919,1.059);floor=fl+r.choice([-1,0,0,0,1])
    turn=a+r.uniform(-.034,.034);zone=sd.rect(x,y,w+1.27,d+3.66,turn)
    if not sd.surface_box.buffer(-3.5).contains(zone)or avoid.intersects(zone)or any(z.distance(zone)<6.41 for z in occupied):continue
    h=[soil.floor(*pt)for pt in zone.exterior.coords]
    if max(h)-min(h)>5.:continue
    q=Frame(x,y,soil.floor(x,y),turn)
    t=box(-w/2,-d/2,w/2,d/2)
    if fl>8:
     for u in [-.28*w,.28*w]:t=t.union(box(u-w*.132,-d/2-1.38,u+w*.132,1.-d/2))
    color='courtWall'+str(r.choice([1,2,4,6,7,8,9,10,12]))
    sty=urban.Order(floor,3.153,3.718,.613,.566,color,'white','cream',r.choice(['tileSienna','blueSlate','redtile'])if fl<=7 else 'tar','hood',False,True,r.randrange(7))
    urban.record_block('EDGE'+str(n),title+' · 衬景 '+str(n+1),grp,q,[t],sty,0,{'说明':'校外远景，数量、位置与外观均为估测。仅供高空构图。','依据':'周边居住用地和校园航拍。'})
    occupied.append(zone);excepted.append(zone);n+=1;added+=1
   if added>7:rec.take('在校外道路和林地间补远景住宅，按坡度留出行列间距',5);added=0
  rec.take('检查'+title+'的远景高度，不跨越校园边界',5,True,True)
 print('NEIGHBOURHOOD context',n,flush=True)

