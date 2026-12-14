"""Cross-check tree pits and camera against saved geometry."""
import bpy,sys,math,os
from pathlib import Path
from mathutils import Vector
import numpy as np
sys.path.insert(0,str(Path.cwd()/'src'))
from filmplan import registry,relative
s=bpy.context.scene;art=bpy.data.collections['学生文化中心']
terrain=[o for o in s.objects if any(o.name.startswith(k)for k in ['地貌 · ','校园广场','机动车路网','建筑散水'])]
surfaces=[o for o in art.all_objects if o.type=='MESH'and not 'species'in o.data and not '叶片'in o.data and '灯具' not in o.name]
def height(ob,xyz,top,low):
 mat=ob.matrix_world;iv=mat.inverted();x,y,z=xyz
 ok,p,n,i=ob.ray_cast(iv@Vector((x,y,z+top)),iv.to_3x3()@Vector((0,0,-1)),distance=top+low)
 if ok:
  return (mat@p).z-z,ob.data.materials[ob.data.polygons[i].material_index].name
 return -1e6,''
trees=[];gaps=[];issues=[]
for ob in art.all_objects:
 if ob.type!='MESH' or 'species'not in ob.data:continue
 p=Vector(ob.location);x,y,z=relative('arts',p);k=ob.data.get('species')
 hits=[height(o,p,.158,.43)for o in surfaces+terrain]
 a,pm=max(hits)
 if a>.077 or a<-.027:issues.append((k,round(x,3),round(y,3),round(z,3),round(a,4),pm))
 gaps.append(a);trees.append(ob.location.to_tuple())
print('ROOTS',len(trees),'MIN SEP',min(math.dist(q,p)for j,p in enumerate(trees)for q in trees[:j]),'GROUND DISTRIBUTION',np.round(np.percentile(gaps,[0,10,50,90,100]),4))
print('GROUND ISSUES',len(issues),issues[:22])
track=registry['arts']
path=[track.here(i)[0]for i in range(track.count)]
print('SPEED',np.round(np.percentile(30*np.linalg.norm(np.diff(path,axis=0),axis=1),[0,50,100]),3))
cases=[n for n in s.objects if n.type=='MESH'and any(o in n.name for o in ['步道','踏步','错缝','人行','石板','挡墙','黑砖','树穴','台基'])]
dz0=[-max(height(ob,p,.15,40.)[0]for ob in terrain+cases)for p in path]
print('CAMERA HEIGHT',np.round(np.percentile(dz0,[0,25,50,75,100]),3))
treeclear=min(math.dist(q[:2],p[:2])for q in path for p in trees)
print('CAMERA TO TREE',round(treeclear,3))
assert min(dz0)>.923 and treeclear>1.015
if os.getenv('STRICT'):assert not issues

