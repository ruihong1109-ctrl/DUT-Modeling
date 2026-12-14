"""Forsythia forms for the north slope. Flower and leaf phases use the same wood.
All geometry authored at metre scale. The carrier curve follows the weight of a cane.
"""
import math,random
from math import sin,cos,tau,pi
import bpy,numpy as np
from mathutils import Vector
from facade_utils import Mesh,material
from capture_stream import matrix,Archive
from pathlib import Path
import hashlib,json,datetime
source='https://news.dlut.edu.cn/info/1022/143385.htm'
side='https://news.dlut.edu.cn/info/1026/128464.htm'
D=bpy.data
bed='研教楼北坡 · 补植与路树'
S='坡地 · '
def colours():
 for i,(name,tint,rough)in enumerate([('老枝','7f5e3f',.78),('新枝','826a41',.668),('深黄','e3940f',.422),('花喉','de8614',.527),('芽皮','7b5c25',.78),('蕊','ffdb54',.422),('花瓣1','ffdf19',.52),('花瓣2','ffce10',.544),('花瓣3','ffdd1d',.51),('花瓣4','ffe12c',.481),('叶绿1','759838',.595),('叶绿2','608336',.631),('叶绿3','468244',.587),('叶绿4','4f8837',.563),('叶绿5','457132',.596),('叶绿6','75a242',.591)]):
  m=material(S+name,tint,rough,.012,0.,.133,62.6,.00024)
  if '叶绿' in name or '花瓣' in name:
   nt=m.node_tree
   p=nt.nodes.get('Principled BSDF')
   w=nt.nodes.get('Material Output')
   a=nt.nodes.new('ShaderNodeBsdfTranslucent');a.location=(142,-686);a.inputs[0].default_value=m.diffuse_color
   b=nt.nodes.new('ShaderNodeMixShader');b.location=(500,-94);b.inputs[0].default_value=.173 if '叶' in name else .259
   nt.links.new(p.outputs[0],b.inputs[1]);nt.links.new(a.outputs[0],b.inputs[2])
   w.location=(797,-96);nt.links.new(b.outputs[0],w.inputs[0])
up=Vector((0,0,1))
def planar(a):return Vector((cos(a),sin(a),0))
def shoot(b,line,radius,wood,sides):
 # Parallel-transport ring normals. The short growths and new buds still meet
 # each of the original sampled nodes, with no caps cutting across a branch.
 origin=len(b.v);old=None;axis=None
 for i,c in enumerate(line):
  if i==0:d=(line[1]-line[0]).normalized()
  elif i==len(line)-1:d=(c-line[i-1]).normalized()
  else:d=(line[i+1]-line[i-1]).normalized()
  if old is None:axis=d.cross(Vector((.7,.4,.38))).normalized()
  else:axis=old.rotation_difference(d)@axis
  ortho=d.cross(axis)
  for h in range(sides):
   a=h*tau/sides
   b.v.append(tuple(c+(axis*cos(a)+ortho*sin(a))*radius[i]))
  if i:
   j=origin+sides*(i-1);name=wood[i-1]
   for h in range(sides):
    w=(h+1)%sides;b.face((j+h,j+w,j+w+sides,j+h+sides),name,True)
  old=d
 b.face(range(origin+sides-1,origin-1,-1),wood[0])
 b.face(range(len(b.v)-sides,len(b.v)),wood[-1])
def bloom(b,p,axis,r):
 axis.z-=r.uniform(.06,.58);axis.normalize()
 side=axis.cross(Vector((0,.94,.5))).normalized()
 cross=axis.cross(side)
 u=r.uniform;zz=u(.96,1.28);dist=.0096*zz
 n=p+axis*dist;end=n+axis*(.0054*zz)
 b.tube(p,n,.00117*zz,'芽皮',5,.00333*zz)
 # The green sepals are pressed against the small bell-shaped base.
 b.tube(n,end,.00367*zz,'花喉',6,.00424*zz)
 for j in range(4):
  a=pi*.5*j;wing=side*cos(a)+cross*sin(a)
  tang=axis.cross(wing)*(.00168*zz)
  mid=n+wing*(.0034*zz)-axis*.002
  b.poly([p+axis*.0025,mid-tang,mid+axis*(.0063*zz)+wing*.0018,mid+tang],'叶绿1',True)
 start=n+axis*(.00326*zz);spin=u(0,tau)
 # Four distinct corolla lobes, each with a central fold and a tiny recurved edge.
 for j in range(4):
  a=spin+pi*.5*j+u(-.094,.09)
  d=side*cos(a)+cross*sin(a);y=axis.cross(d)
  key='花瓣'+str(r.randint(1,4))
  l=zz*u(.886,1.124);k=len(b.v)
  tip=u(.0026,.0082)
  for z,h,w in [(.0025,.0,.00264),(.0064,.0041,.0042),(.011,.0065,.00533),(.0145,tip,.00455),(.0162,tip-.00067,.00263)]:
   v=start+(d*z+axis*h)*l
   b.v.extend((tuple(v-y*(w*l)),tuple(v+axis*(w*l*.254)),tuple(v+y*(w*l))))
  b.v.append(tuple(start+(d*.0171+axis*(tip-.0009))*l))
  for face in [(3*row+v,3*row+v+3,3*row+v+4,3*row+v+1)for row in range(4)for v in range(2)]+[(12,15,13),(13,15,14)]:
   b.face([k+i for i in face],key,True)
 for offset in [-1.,1.]:
  a=start+side*.00069*offset;tip=end+axis*.00302+side*.00159*offset
  b.tube(a,tip,.000295,'花喉',4)
  b.tube(tip-cross*.000816,tip+cross*.000816,.000571,'蕊',5)
 b.tube(start,end+axis*.0045,.000323,'蕊',4)
def leaf(b,p,d,r,scale=1.):
 d.normalize();l=r.uniform(.067,.127)*scale
 normal=up.cross(d).normalized();axis=d.cross(normal)
 base=p+d*(l*.09)
 b.tube(p,base,.0014,'新枝',4,.0012)
 hue='叶绿'+str(r.randint(1,6))
 k=len(b.v);b.v.append(tuple(base))
 bend=r.uniform(-.56,.16)
 # Widest just below the middle, entire near the base, teeth in the upper half.
 pattern=[(.19,.111),(.367,.191),(.481,.196)]
 for i in range(7):
  u=.50+.065*i;span=.193*(1.-((u-.483)/.513)**1.53)
  pattern.extend([(u,span*.884),(u+.042,span)])
 for i,(x,w)in enumerate(pattern):
  c=base+d*(x*l)+axis*(l*(.163*x+bend*x*x))
  v=normal*(w*l)
  b.v.extend((tuple(c-v+axis*(.233*w*l)),tuple(c),tuple(c+v+axis*(.18*w*l))))
 b.v.append(tuple(base+d*l+axis*(l*(.163+bend-.019))))
 end=1+3*len(pattern)
 for f in [(0,2,1),(0,3,2),(end-3,end-2,end),(end-2,end-1,end)]+[(1+3*i+j,2+3*i+j,5+3*i+j,4+3*i+j)for i in range(len(pattern)-1)for j in range(2)]:
  b.face([k+z for z in f],hue,True)
def design(key,variant,flower):
 phases=random.Random(19207+variant*59);details=random.Random(244+variant*571+int(flower))
 rand=phases.uniform
 b=Mesh();n=13+variant*2
 for i in range(n):
  az=i*2.39996323+rand(-.171,.171);dir=planar(az)
  base=dir*rand(.0,.114)-up*.266
  h=rand(1.259,1.985);l=(.22+.67*(i/n)**.751)*rand(.878,1.179)
  cane=[base]
  for k in range(15):
   t=k/14.
   p=dir*(.061+t*l*(.36+t*.64))+up*(h*t*(1.-l*t*.428))+planar(az+pi/2)*(.031*sin(t*7.13+i))
   cane.append(p)
  shoot(b,cane,[.0121-.000657*j for j in range(len(cane))],['老枝' if j<4 else '新枝'for j in range(len(cane)-1)],9)
  for j,(p,q) in enumerate(zip(cane,cane[1:])):
   if j<4:continue
   spin=az+j*2.212;length=rand(.211,.498)
   ortho=planar(spin)
   v=p.lerp(q,rand(.15,.67))
   twig=[v+ortho*(length*t)+up*(length*(.784*t-.442*t*t))+dir*(.129*t)for t in np.linspace(0.,1.,7)]
   if j%3==2:twig=twig[:4]
   shoot(b,twig,[.00261-j*.000283 for j in range(len(twig))],['新枝']*len(twig),6)
   for a,(x,y) in enumerate(zip(twig,twig[1:])):
    if not a:continue
    off=details.uniform(-.34,.35)+spin+(1.457 if a%2 else .467)
    for side in [1.,-1.]:
     p0=x.lerp(y,details.uniform(.39,.52))
     axis=planar(off)*side+ortho*.571+up*details.uniform(-.125,.747)
     if flower:
      if details.random()<.93:
       bloom(b,p0,axis,details)
       if details.random()<.43:bloom(b,p0,axis*.66+up*.81+ortho*.216,details)
      else:leaf(b,p0,axis,details,.235)
     else:leaf(b,p0,axis,details)
 me=D.meshes.new(key);me.from_pydata(b.v,[],b.f)
 for name in b.slots:me.materials.append(D.materials[S+name])
 me.polygons.foreach_set('material_index',np.array(b.mi,'i'))
 sm=np.zeros(len(b.f),np.bool_);sm[b.smooth]=True;me.polygons.foreach_set('use_smooth',sm)
 me.update()
 me['species']='forsythia';me['detail']=2;me['形态']='多干丛生，老枝弓形，短侧枝对生叶。花期每个花冠由四裂片和筒部组成。'
 return me
def hashit(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def install(s):
 now=Path('capture/finalcheck')/Path(__import__('os').environ['OUTPUT_MODEL'])/'slope'
 now.mkdir(parents=True,exist_ok=True)
 src=Path('build/north_sites.json');data=json.loads(src.read_text())
 file=now/'code.py';file.write_bytes(Path(__file__).read_bytes())
 (now/'sites.json').write_bytes(src.read_bytes())
 colours()
 group=D.collections.new(bed);D.collections['10 · 北部教学区'].children.link(group)
 group['建模范围']='研教楼北坡据 2026 年校方绿化报道补植，株数按报道，点位按坡面推定。北门外辅以路树。'
 group['现场出处']=source;group['连翘参考']='https://ib.cas.cn/2019gb/kepu/yuandi/201603/t20160330_4577137.html'
 cache={'紫叶李':['紫叶李 · 叶枝 1'],'紫丁香':['紫丁香 · 中景 1','紫丁香 · 中景 2','紫丁香 · 中景 3'],'悬铃木':['悬铃木 · 中景 1','悬铃木 · 中景 2','悬铃木 · 中景 3']}
 choices={sp:[D.meshes[n] for n in names]for sp,names in cache.items()}
 fo=[];added=0;generated=[]
 cap=Archive(now)
 for i in range(3):
  for spring in (False,True):
   nm='连翘 · '+('花期 'if spring else'绿叶 ')+str(1+i)
   me=design(nm,i,spring);added+=len(me.polygons);generated.append(me.name)
   fo.append(me)
   print('FORMS',me.name,len(me.vertices),len(me.polygons),flush=True)
 rows=[]
 for k,x in enumerate(data['spots']):
  species=x['species'];num=x['sequence']
  if species=='连翘':forms=[(fo[2*(num%3)],'-spring'),(fo[2*(num%3)+1],'+spring')]
  else:forms=[(choices[species][num%len(choices[species])],None)]
  batch=[]
  for mesh,season in forms:
   name=('门前 · 'if species=='悬铃木'else '北坡 · ')+species+(' · 花期'if season=='+spring'else ' · 绿叶'if season else'')+f' {num:02d}'
   ob=D.objects.new(name,mesh);ob.scale=x['scale'];ob.location=x['xyz'];ob.rotation_euler.z=x['spin']
   group.objects.link(ob)
   ob.matrix_world=ob.matrix_basis.copy()
   if season:
    ob['季相']=season;ob.hide_render=ob.hide_viewport=season=='+spring'
   ob['资料']=side if species=='悬铃木'else source
   ob['点位']='按模型地形坡面和相邻植株推算。';ob['树种']=species
   ob['总装修订']='门外补植行道树。'if species=='悬铃木'else'补入 2026 年研教楼北坡新植的三类灌木与小乔木。'
   ob['建模记录入点']='36:58:15';ob['所属章节']='回看与修订'
   ob['坡面高程']=x['ground']
   batch.append(ob)
   cap.obj(ob,'10 · 北部教学区/'+bed,k+1,matrix(ob))
   rows.append(dict(name=ob.name,mesh=mesh.name,season=season,index=k,pos=x['xyz'],height=x['ground'],vertices=len(mesh.vertices),polygons=len(mesh.polygons)))
  if len(batch)==2:batch[0]['对应季相']=batch[1].name;batch[1]['对应季相']=batch[0].name
 for f in (cap.index,cap.bin,cap.refs):f.close()
 stmt=dict(executed=datetime.datetime.now().isoformat(),code=hashit(file),sites=hashit(src),counts=data['summary']['count'],positions=len(data['spots']),face_add=added,unique=generated,objects=rows)
 (now/'pass.json').write_text(json.dumps(stmt,indent=1,ensure_ascii=False))
 s['北坡绿化']='据校方记录在研教楼北坡新增紫叶李 24 株、连翘 30 株、丁香 15 株。路口附近另补悬铃木 9 株。位置和树形推定。'
 print('NORTH SLOPE',len(data['spots']),len(rows),'objects',added,'faces',flush=True)
 return added
def verify(s,root):
 path=root/'slope'
 data=json.loads((path/'pass.json').read_text())
 assert data['code']==hashit(__file__) and data['sites']==hashit('build/north_sites.json')
 assert data['counts']==dict(紫叶李=24,连翘=30,紫丁香=15,悬铃木=9)
 assert data['positions']==78 and len(data['objects'])==108
 assert sum(len(D.meshes[n].polygons)for n in data['unique'])==data['face_add']
 for name in data['unique']:
  m=D.meshes[name]
  visible_users=[o for o in s.objects if o.type=='MESH'and o.data==m]
  prototypes=[o for o in D.objects if o.asset_data and o.data==m]
  assert len(visible_users)==10 and len(prototypes)==1 and m.users==11
  assert not prototypes[0].users_collection and prototypes[0].name not in s.objects
  assert all(o.name in D.collections[bed].objects for o in visible_users)
 for x in data['objects']:
  ob=s.objects[x['name']]
  assert (ob.data.name,ob.get('季相'))==(x['mesh'],x['season'])
  assert math.dist(ob.matrix_basis.translation,x['pos'])<.0001 and .0<x['height']-ob.location.z<.14
  if not ob.hide_viewport:assert math.dist(ob.matrix_world.translation,x['pos'])<.0001
  assert ob.name in D.collections[bed].objects
 for frame in (1,226,541,856,3646,5176,1):
  s.frame_set(frame);physical=set()
  for x in data['objects']:
   ob=s.objects[x['name']]
   if ob.hide_render:continue
   assert math.dist(ob.matrix_world.translation,x['pos'])<.0001 and x['index']not in physical
   physical.add(x['index'])
  assert physical==set(range(data['positions']))
 print('REOPENED NORTH SLOPE',len(data['objects']),data['face_add'],flush=True)
 return data['face_add']
