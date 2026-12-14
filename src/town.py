"""Surrounding teaching wings and term-time housing. Each shape belongs to
exactly one unit; locally developed subjects supersede this generic pass.
The level counts, name, source and interpretation are kept on every mesh.
"""
import urban,site_data as sd,architecture as ac
from kernel import *
from dataclasses import replace
from collections import defaultdict
from random import Random
from shapely.ops import unary_union
import os
def inside(k):
 return k in ac.identified or k in urban.loaded
def stylefor(k):
 p,d=sd.bldg[k];name=d.get('name','')
 sty=urban.order(k,p,d)
 if k in ('1381605756','R12166305','1384290164'):
  sty=replace(sty,finish='greyBrick' if k=='1384290164' else 'hillsideTile',frame='enamel',sill='silk',pitch=3.676,width=.698,storey=3.894)
 if k in ('1381605759','1381605758'):sty=replace(sty,floors=5,finish='greyBrick',sill='windowwhite',roof='slate',family='historic')
 if k=='543818280':sty=replace(sty,finish='ivorytile',sill='grey',width=.639,frame='windowwhite')
 if k in ('1381605739','300180511','300180515','300184006'):sty=replace(sty,finish='hillsideTile',sill='silk',roof='slate',family='historic',pitch=3.281)
 if k=='277569362':sty=replace(sty,finish='alpine2',family='tall',width=.703,frame='frame',storey=3.732)
 if k=='1381605741':sty=replace(sty,finish='alpine',sill='alpine2',roof='zinc',family='new',pitch=3.983)
 if k=='R19045796':sty=replace(sty,finish='hillsideTile',sill='silk',family='historic',storey=3.848)
 if k=='631277947':sty=replace(sty,finish='hillsideTile',roof='tar',sill='lace',storey=4.108,frame='frame',width=.667)
 if k=='Z09':sty=replace(sty,finish='campusBrick',sill='silk',roof='tar',family='new',pitch=3.12)
 if name.startswith('大工院士楼'):sty=replace(sty,finish='ochreBrick',storey=3.226,floors=5,pitch=3.676,sill='chalk',family='res',roof='redtile')
 if name.startswith('大工东山')and '栋'in name:sty=replace(sty,finish='ochreBrick' if int(name.split('山')[1][:-1])%3 else 'duskBrick',storey=3.15,floors=4,pitch=3.146,frame='enamel',sill='silk')
 if name.startswith('大工北山'):sty=replace(sty,finish='campusBrick',sill='chalk',roof='tileSienna',pitch=3.551)
 if not name:
  x,y=p.centroid.coords[0]
  if -5<x<461 and 307<y<763:
   sty=replace(sty,roof='blueSlate',finish='courtWall2' if y<596 else 'courtWall0',floors=6 if p.area>311 else 4,pitch=3.376)
 return sty
def district(k):
 p,d=sd.bldg[k];n=d.get('name','');x,y=p.centroid.coords[0]
 if not n:return ('北山邻里'if y>=600 else '山脚的街坊')
 if '院士楼'in n:return '院士楼组团'
 if '西山'in n or x<0 and y<-132.:return '西山生活区'
 if '北山'in n or y>620:return '北山生活区'
 if '东山'in n:return '东山生活区'
 if '博留'in n or x>617 and y>93:return '博留生活区'
 if x<-480:return '西部院落'
 if x>668 or x>524 and y<-208:return '东部实验区'
 if x>474 and y>-209:return '东部教学楼'
 if y>230:return '海映楼两侧'
 if y>1:return '水利与力学'
 if x>278 and y<-96:return '厚兴与厚邦'
 if y<-140:return '主楼西翼'
 return '教学区'
codes={'北山邻里':'NEIGHBOURHOOD','山脚的街坊':'THE FOOTHILLS','院士楼组团':'FACULTY HOUSING','西山生活区':'WEST RESIDENCES','北山生活区':'NORTH RESIDENCES','东山生活区':'EAST RESIDENCES','博留生活区':'BOLIU','西部院落':'WEST COURTS','东部实验区':'EAST LABORATORIES','东部教学楼':'EAST BUILDINGS','海映楼两侧':'HAIYING','水利与力学':'HYDRAULICS','厚兴与厚邦':'ENGINEERING','主楼西翼':'CENTRAL CAMPUS','教学区':'TEACHING BUILDINGS'}
def blocks(keys=None):
 urban.walls()
 left=defaultdict(list)
 if keys is None:keys=list(sd.bldg)
 for k in keys:
  if not inside(k):left[district(k)].append(k)
 total=0
 for zone,eng in reversed(list(codes.items())):
  todo=left.get(zone,[])[:]
  pg=lambda k:sd.bldg[k][0]
  where=lambda k:pg(k).centroid
  chunk=0
  while todo:
   seed=sorted(todo,key=lambda k:(-where(k).y,where(k).x))[0]
   selected=[]
   for v in sorted(todo,key=lambda k:where(k).distance(where(seed))):
    if len(selected)>=9 or where(v).distance(where(seed))>185:break
    selected.append(v)
   shape=unary_union([pg(k) for k in selected]);x,y=shape.convex_hull.centroid.coords[0]
   l,b,r,t=shape.bounds;span=max(72.,1.27*hypot(r-l,t-b))
   z=float(np.mean([sd.ground(k)for k in selected]))
   h=float(np.mean([stylefor(k).floors*stylefor(k).storey for k in selected]))
   chunk+=1
   title=zone+(' · '+str(chunk) if chunk>1 or len(todo)>len(selected)else'')
   rec.chapter(title,eng,(x,y,z+h*.472),span,37.+4*(chunk%3),-116.+14*(chunk%5),44,7,.26)
   labels=[]
   for i,k in enumerate(selected):
    p,d=sd.bldg[k]
    n=d.get('name','');sty=stylefor(k)
    info0=sd.heights.get(n,{})
    ob=urban.block(k,det=1,style=sty,src=d.get('source',info0.get('url','')))
    ob['建模分级']='校园底模 · 轮廓与楼层' if n else '邻里背景 · 轮廓参考'
    if not n:ob['层数说明']='无校方建筑名称，按街区同型建筑估计。'
    if n:labels.append(n.removeprefix('大工'))
    if i==len(selected)-1 or p.area>1621 or len(labels)>=2 or not n and i%3==2:
     what='、'.join(labels)if labels else '沿街楼栋'
     step=['沿建筑轮廓搭起'+what+'，低处向地面延伸基座','以'+what+'的推定开间布置门窗、窗台和檐口','把'+what+'落在坡地上，调整入口台阶和楼顶女儿墙','完成'+what+'的外墙和屋顶，保留楼间的通道'][i%4]
     rec.take(step,6 if not n else 7);labels=[]
    todo.remove(k);total+=1
   if len(selected)>3:rec.take('检查'+zone+'的建筑间距、道路和内院轮廓',6,True,True)
 print('CONTEXT BUILDINGS',total,'GROUPS',dict(urban.groups),flush=True)
def small():
 from pathlib import Path
 rows=json.load(open('capture/layoutstaging2/free.json'))
 blocks([k for k,n,a,x,y in rows if k not in ('1531591149','277568583')])

