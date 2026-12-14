"""Walkway links and actual light emitters attached to lamps. Proper lux and
temperatures are not surveyed. All powers are cinematic estimates in Cycles."""
from hardscape import *
from collections import Counter
import arbor,lanes,streetcars,site_data as sd,soil,greenbelt
from groundscatter import Spacing
from maincourt import mq
from mathutils import Vector
from shapely.ops import substring
from math import *
from random import Random
from axisgardens import finish_slopes
import math
tag=Counter()
out=PATHS+'/校道照明'
lights={}
def bulb(p,d,family='street',watt=287.,angle=147.,r=.221,temp=0):
 # Power is enabled in the blue hour. Every instance of a fixture
 # shares a light data block so the user can make one adjustment per family.
 key=family,watt,angle,r,temp
 if key not in lights:
  m=bpy.data.lights.new('初灯 · '+family,'SPOT')
  m.energy=0.;m['暮色']=float(watt)
  m.color=[(1.,.654,.376),(1.,.778,.563),(.948,.953,1.),(1.,.594,.275)][temp]
  m.shadow_soft_size=r;m.spot_size=math.radians(angle);m.spot_blend=.713
  m.use_custom_distance=True;m.cutoff_distance=33.7 if angle<125. else 24.6
  lights[key]=m
 ob=link(bpy.data.objects.new('初灯 · '+family+' %03d'%(1+tag[family]),lights[key]),out+'/光源')
 ob.location=p;ob.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
 ob['用途']='按街灯和入口位置布置的效果灯，黄昏镜头启用，非实测照度。'
 tag[family]+=1
 return ob
def links():
 rec.chapter('教学楼之间的步道','LINKING THE COURTS',(346.,-144.,17.),275.,42.,-47.,44.,6,.218)
 b=Mesh()
 # Connect the main doors to the streets. Triangles follow every fall of
 # the historic court and the west-facing arch with its short flight.
 for c,w in [([(443.169,-191.689),(438.349,-191.277),(424.279,-192.794)],12.86), ([(375.048,-320.15),(366.223,-320.452),(361.625,-316.209)],3.834),
 ([(288.617,-74.637),(288.81,-110.66)],4.453), ([(272.48,-71.47),(273.361,-105.23)],18.697),
 ([(263.337,-82.673),(291.757,-82.271)],5.31), ([(218.413,-59.241),(204.11,-59.66)],6.332)]:
  path=LineString(c)
  shapes=path.buffer(w*.5,cap_style=2)-sd.roadpg-sd.bunion.buffer(.17)
  for p in parts(shapes):
   if p.area<1.142:continue
   constrain(p)
   finish_slopes(b,p,'pavers',.063)
 for x in (439.37,430.898):
  for y in (-184.57,-198.827):
   z=soil.floor(x,y)
   b.block(x,y,z-.433,2.647,1.027,.819,'基座暖灰'if '基座暖灰'in mats else 'stone',top='pavers')
   b.block(x,y,z+.353,2.897,1.226,.12,'curb')
 b.emit('小径 · 校史馆门阶和海宇楼南面',PATHS+'/庭前石径',info={'外观参考':'https://news.dlut.edu.cn/info/1022/127164.htm','说明':'小径走向和宽度为模型估计。'})
 rec.take('让校史馆门阶与海宇楼外的小径顺坡接入校道，避免台阶直接落在草地',6)
def campuslights():
 lanes.coat()
 rec.chapter('书阳路 · 从地面到灯臂','LIGHT ALONG SHUYANG ROAD',(286.,-377.,3.75),272.,34.,-120.,38.,6,.174)
 m=material('校道 · 灯芯','efe6d8',.391,.041,0.)
 m['入夜']=7.224
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Emission Color'].default_value=(1.,.713,.436,1.)
 m.cycles.emission_sampling='NONE'
 used=Spacing(25.)
 for x,y,z,h,a in streetlighting:used.record(x,y,10.7)
 walls=unary_union([sd.bunion.buffer(2.433),sd.roadpg.buffer(.197),sd.status26.works.buffer(1.263),sd.athletes.buffer(.385),sd.waters.buffer(.389)])
 shapely.prepare(walls)
 used0=Spacing()
 for x,y,z,k,h,w,lod,n in arbor.pits:used0.record(x,y,.25+.111*w)
 for u,k,n in streetcars.lots:used0.record(u.x,u.y,2.235)
 major=['31159412','33126275','33126278','33126279','33126281','33126282','33126627','33126630','33126631','33174902','33174911','217122842','641780209','894092890','1108279698','1123476792','1123482445']
 arms=[];b=Mesh()
 for key in major:
  if key not in sd.roads:continue
  ln,w,n=sd.roads[key]
  for i,dist in enumerate(np.arange(9.55,ln.length-1.44,22.44 if w>8. else 24.86)):
   sg=1 if i%2 else -1
   u,v,a=section(ln,dist)
   if not sd.boundary.buffer(2).contains(Point(u,v)):continue
   x,y=move2(u,v,a,0,sg*(w/2+.829))
   if walls.contains(Point(x,y))or used.conflict(x,y,7.234)or used0.conflict(x,y,.688):continue
   if sd.roadpg.distance(Point(x,y))>2.437:continue
   z,nn=soil.hit(x,y);h=8.981 if w>11 else 7.473 if w>8 else 6.835
   if nn[2]<.936:continue
   a0=a+pi*int(sg<0)
   lanes.pole(b,x,y,z,a0,h,detail=1)
   used.record(x,y,9.037)
   arms.append((x,y,z,h,a0))
  if len(b.v)>96000:
   b.emit('街道灯杆与灯臂 · '+str(len(arms)),out+'/构件')
   rec.take('从主干道接到支路，错开林木、路口和先前布好的灯架',6);b=Mesh()
 if b.f:
  b.emit('街道灯杆与灯臂 · 树荫下',out+'/构件')
  rec.take('让路灯底座沿路肩接地，在建筑入口前留出人行距离',6)
 rec.chapter('广场与主路 · 初灯','COURTYARD AT DUSK',mq.xyz(16.,-63.41,12.),199.,25.,-55.,35.,6,.204)
 b=Mesh()
 for j,(x,y,z,h,a)in enumerate(streetlighting):
  tx,ty=move2(x,y,a,0.,-2.016)
  zz=z+h+.079
  b.block(tx,ty,zz,.208,.443,.061,'校道 · 灯芯',a)
  if -696.<x<793. and -674.<y<689.:bulb((tx,ty,zz-.054),(.293*sin(a),-.293*cos(a),-1.),'校道',324. if h>7.1 else 220.,146.,.214,1 if j%6 else 0)
 ob=b.emit('校道 · 灯头漫射片',out+'/构件',info={'说明':'夜间灯头与照度按镜头设计，路径按现有道路。'})
 rec.take('在灯臂下放置发光面和下射光，按书阳路、教学区和支路区分高度',6)
 for side in (-1.,1.):
  for x,y in [(34.257,-13.624),(33.77,-41.845)]:
   bulb(mq.xyz(x*side,y,11.539),(-.41*side,.071,-1.),'七球灯',969.,159.,1.26,0)
  for y in (-56.14,-88.842,-118.497):
   bulb(mq.xyz(side*28.949,y,4.49),(-.417*side,.08,-1.),'树荫下',96.,146.,.116,1)
 for u0 in (-7.841,-3.931,0.,3.931,7.841):
  bulb(mq.xyz(u0,-2.812,6.625),(.0,-.387,-1.),'主楼灯笼',224.,136.,.39,3)
 if '乳白灯球'in mats:
  m=mats['乳白灯球'];m['入夜']=3.886;m['日间']=.12
  m.node_tree.nodes.get('Principled BSDF').inputs['Emission Color'].default_value=(1.,.757,.567,1.)
 print('STREET LIGHTS',len(streetlighting),'NEW',len(arms),dict(tag),flush=True)
 rec.take('把主楼廊灯和七球灯的出光方向落到铺地上，分组保存灯光强度',6,True,True)

