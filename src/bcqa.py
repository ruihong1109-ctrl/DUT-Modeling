"""Contact and trajectory checks on the saved library. No scene rebuilding."""
import bpy,sys,os,math,json,numpy as np
from pathlib import Path
from mathutils import Vector
sys.path.insert(0,str(Path.cwd()/'src'))
from filmplan import *
sc=bpy.context.scene
anchor('back',264.461,-469.163,3.396,.011)
bc=bpy.data.collections['伯川图书馆 · 1999']
f=[o for o in sc.objects if o.type=='MESH'and o.name.startswith(('地貌 · ','建筑散水','校园广场','机动车路网'))]
def loc(v):return tuple(round(e,5) for e in relative('back',v))
def pos(*v):return Vector(world('back',v))
def find(key):return next(o for o in bc.all_objects if o.name.startswith('伯川 · '+key))
def casts(obs):
 return [(u,u.matrix_world.inverted())for u in obs]
def peak(obs,p,up=.327,down=1.537):
 best=-1e8,'',''
 for o,m in obs:
  ok,hit,n,j=o.ray_cast(m@(p+Vector((.0,.0,up))),m.to_3x3()@Vector((0.,0.,-1.)),distance=up+down)
  if not ok:continue
  z=(o.matrix_world@hit).z-p[2]
  if z>best[0]:best=(z,o.data.materials[o.data.polygons[j].material_index].name,o.name)
 return best
surf=casts(f+[o for o in bc.all_objects if o.type=='MESH' and o.name.startswith('伯川 · ')and any(k in o.name for k in ['树池','翼墙','回步','悬挑','矮庭灯','西侧停车','广场 ·','东南广场','通道','球灯与','弧形绿篱','低层用房','种植','花槽','围边','北廊与','透水砖','南门水池','落水管','林带','南沿','石阶至','前花坛','卵石','花坛和','门前坡','乔木与','外侧带','百叶外','散水台','门内铺','根部'])])
surf+=casts([o for o in sc.objects if o.name.startswith('喷泉 · 行道树池')])
beds=casts([find('花园 · 围边')])
problems=[];heights={};trees=[];varieties={}
def test(name,ss,p,tol,kind,up=.321,filter0=''):
 dz,m,obj=peak(ss,p,up)
 heights.setdefault(kind,[]).append(dz)
 if abs(dz)>tol or filter0 and filter0 not in obj:problems.append((kind,name,loc(p),round(dz,6),m,obj))
for o in bc.all_objects:
 if o.type!='MESH' or o.hide_render:continue
 if 'species'in o.data:
  test(o.name,surf,o.location,.002,'tree')
  x,y,z=loc(o.location);trees.append((x,y,z,o.name))
 elif '轮胎半径'in o:
  v=np.empty(3*len(o.data.vertices),'f');o.data.vertices.foreach_get('co',v);v=v.reshape((-1,3))
  for i in [-1,1]:
   for j in [-1,1]:
    w=v[(v[:,0]*i>0)&(v[:,1]*j>0)]
    pp=o.matrix_world@Vector(w[w[:,2].argmin()])
    test(o.name,surf,pp,.007,'tyre',.156,'西侧停车')
 elif o.name.startswith('鸢尾 · ')and '母库'in o:
  n=o['棵数'];variant=np.empty(n,dtype=np.int32)
  o.data.attributes['form'].data.foreach_get('value',variant)
  lib=bpy.data.collections[o['母库']]
  assert n==len(o.data.vertices) and variant.min()>=0 and variant.max()<len(lib.objects)
  varieties[o.name]=(n,len(lib.objects),int(sum(lib.objects[int(i)].data['花朵']for i in variant)))
  for v in o.data.vertices:test(o.name,beds,o.matrix_world @ v.co,.00017,'iris')
 elif o.name.startswith(('修剪灌木','青篱','常青篱','金边篱','嫩绿篱','池边 · 玉簪')):
  test(o.name,surf,o.location,.0038,'shrubs',.116)
 elif o.name.startswith('自行车'):
  test(o.name,surf,o.location,.018,'bike',.178)
s0=.119;d0=.152;y=-12.321;mark=0
for i,(n,depth,sp,hw) in enumerate([(6,.392,1.205,10),(10,.349,1.162,8),(16,.334,.0,3.579)]):
 for j in range(n):
  mark+=1;zz=s0+d0*mark
  for x in [-.931*hw,-.37*hw,-.172,.148*hw,.741*hw,.957*hw]:
   test(str(mark),surf,pos(x,y+depth*.47,zz),.008,'steps',.057)
  y+=depth
 if sp>0:
  for x in [-.714*hw,.319,.698*hw]:test('platform',surf,pos(x,y+sp*.463,zz),.0054,'step landing',.061)
  y+=sp
for y in [1.412,1.946,2.631,3.127,4.364]:
 for x in [-3.146,-1.217,.314,1.874,3.151]:test('porch',surf,pos(x,y,4.983),.006,'porch',.051)
for j in range(4):
 for x in (-1.138,-.137,1.183):
  test('below',surf,pos(x,3.142+.335*(j+.5),s0+(j+1)*(.765-s0)/4),.0067,'service',.048)
for i,j,pow0 in [(27.681,-20.913,.119),(37.51,-8.717,.119),(-17.877,-11.638,.119),(-20.111,-3.869,.119),(-8.916,-19.768,.119),(8.916,-19.768,.119),(33.837,-15.698,.119),(43.465,-6.243,.119),(17.513,-22.49,.119),(-17.223,-20.251,.119)]:
 test('fixture',[it for it in surf if '矮庭灯'not in it[0].name],pos(i,j,pow0),.009,'post feet',.194)
nearest=min((dist(a[:2],b[:2]),a,b)for j,a in enumerate(trees)for b in trees[:j])
print('NEAREST',nearest)
for j,a in enumerate(trees):
 for b in trees[:j]:
  if dist(a[:2],b[:2])<1.84:problems.append(('trunks',a,b))
for k in ['bochuan','mirror']:
 if k not in registry:continue
 t=registry[k];smooth=np.stack([t.here(i)[0]for i in range(t.count)])
 speed=np.linalg.norm(np.diff(smooth,axis=0),axis=1)*FPS
 gap=np.linalg.norm((smooth[:,None,:2]-np.array([pos(*a[:3]) for a in trees])[None,:,:2]),axis=-1)
 against=casts([find('南门水池')]) if k=='mirror' else surf
 below=np.array([-peak(against,Vector(p),.03,2.5)[0]for p in smooth])
 print('CAM',k,'velocity',speed.min(),speed.max(),'ground',below.min(),below.max(),'trees',gap.min())
 assert (below>.09).all() and gap.min()>1.9
 if k=='bochuan':
  cls=[loc(p)for p in smooth]
  shortest=1e8
  for o in bc.all_objects:
   if not o.name.startswith('鸢尾 · ')or '母库'not in o:continue
   n=o['棵数'];v=np.empty(n,dtype='i');o.data.attributes['form'].data.foreach_get('value',v)
   shape=np.empty(n*3,dtype='f');o.data.attributes['shape'].data.foreach_get('vector',shape)
   tops=np.array([max(x.co[2]for x in item.data.vertices)for item in bpy.data.collections[o['母库']].objects])
   high=tops[v]*shape.reshape(-1,3)[:,2]+.141
   pts=np.array([loc(o.matrix_world @ pt.co)[:2]for pt in o.data.vertices])
   for xx,yy,zz in cls:
    ix=np.flatnonzero(np.hypot(pts[:,0]-xx,pts[:,1]-yy)<.367)
    if len(ix):shortest=min(shortest,zz-high[ix].max())
  print('LENSCLEAR',shortest)
  assert shortest>.031
print('IRIS',varieties)
for k,v in heights.items():print('PROBE',k,len(v),np.round([min(v),np.median(v),max(v)],6))
print('ISSUES',len(problems),problems[:30],flush=True)
if os.getenv('STRICT'):
 assert len(heights['tyre'])==28 and len(heights['iris'])==4993 and len(heights['steps'])==192
 assert not problems

