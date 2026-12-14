"""Share the same editable leaf and branch meshes between many independent trees."""
from hardscape import *
from treeform import STOCK,palette as leaf_palettes,cache as tree_source,matname,trname,geomkey,signature
from collections import Counter
trees=Counter();family={};pits=[]
def foliage(material_key,clr,thin=.17):
 # A thin leaf is lit from either side. One lobe handles reflected and one transmitted light.
 if material_key in mats:return mats[material_key]
 m=material(material_key,clr,.656,.0)
 nt=m.node_tree;n=nt.nodes;wire=nt.links.new;n.remove(n.get('Principled BSDF'))
 color=srgb(clr)
 objinfo=n.new('ShaderNodeObjectInfo');objinfo.location=(-916,217)
 ramp=n.new('ShaderNodeValToRGB');ramp.location=(-604,243)
 for k,(v,cs) in enumerate([(.0,(.734,.873,.937)),(1.,(1.178,1.086,.824))]):
  e=ramp.color_ramp.elements[k];e.position=v;e.color=(*(min(1.,c*mult)for c,mult in zip(color,cs)),1)
 wire(objinfo.outputs['Random'],ramp.inputs[0])
 front=n.new('ShaderNodeBsdfDiffuse');front.inputs['Roughness'].default_value=.551;front.location=(-231,338)
 back=n.new('ShaderNodeBsdfTranslucent');back.location=(-224,127)
 wire(ramp.outputs[0],front.inputs[0]);wire(ramp.outputs[0],back.inputs[0])
 mix=n.new('ShaderNodeMixShader');mix.location=(32,206);mix.inputs[0].default_value=thin
 wire(front.outputs[0],mix.inputs[1]);wire(back.outputs[0],mix.inputs[2])
 out=n.get('Material Output');out.location=(311,204);wire(mix.outputs[0],out.inputs['Surface'])
 return m
def barkmaterial(k):
 name=trname(k)
 if name in mats:return
 base,dark,silver,sc,xs,ys={
 'patch':('a2997e','514d38','d3c8a7',3.361,1.,.72),
 'lime':('d1d1c8','615d55','ebece4',8.381,1.58,.661),
 'flaky':('786552','443933','aa9075',5.113,1.981,.624),
 'knot':('776356','6b4c3b','c9bda6',7.933,2.801,1.652),
 'pinebark':('674f3c','271f19','997759',9.14,1.482,.629),
 'bark':('6e5c46','312821','9c8e70',6.68,2.875,.674),
 'furrow':('705d4c','2b241d','998166',9.2,3.721,.536),
 'olive':('756423','473926','8fa351',6.,2.,.46),
 'twig':('503f2c','372a1e','84664f',8.61,1.,.49),
 }[k]
 if k in ['twig','olive']:material(name,base,.746,.001);return
 m=material(name,base,.821,.012)
 nt=m.node_tree;n=nt.nodes;wire=nt.links.new
 p=n.get('Principled BSDF');p.location=(375,147);n.get('Material Output').location=(647,126)
 coord=n.new('ShaderNodeTexCoord');coord.location=(-1237,157)
 stretch=n.new('ShaderNodeVectorMath');stretch.operation='MULTIPLY';stretch.location=(-987,167)
 stretch.inputs[1].default_value=(xs,xs,ys);wire(coord.outputs['Object'],stretch.inputs[0])
 no=n.new('ShaderNodeTexNoise');no.location=(-739,236)
 no.inputs['Scale'].default_value=sc;no.inputs['Detail'].default_value=4.742;no.inputs['Roughness'].default_value=.649;no.inputs['Distortion'].default_value=.319
 wire(stretch.outputs[0],no.inputs[0])
 ramp=n.new('ShaderNodeValToRGB');ramp.location=(-435,291)
 ramp.color_ramp.interpolation='EASE'
 pts=[(.271,dark),(.478,base),(.704,silver)]
 if k=='patch':pts=[(.316,dark),(.443,'62583f'),(.452,'87785e'),(.521,base),(.535,'c1b695'),(.634,silver)]
 if k=='lime':pts=[(.32,dark),(.373,'918573'),(.398,base),(.561,silver)]
 for i,(v,c)in enumerate(pts):
  slot=ramp.color_ramp.elements[i]if i<2 else ramp.color_ramp.elements.new(v)
  slot.position=v;slot.color=(*srgb(c),1)
 wire(no.outputs[0],ramp.inputs[0])
 grain=n.new('ShaderNodeTexNoise');grain.location=(-724,-225);grain.inputs['Scale'].default_value=59.712
 grain.inputs['Detail'].default_value=2.962;grain.inputs['Roughness'].default_value=.674
 wire(stretch.outputs[0],grain.inputs[0])
 fine=n.new('ShaderNodeBump');fine.location=(-401,-263);fine.inputs['Strength'].default_value=.483;fine.inputs['Distance'].default_value=.00231
 wire(grain.outputs[0],fine.inputs['Height'])
 rough=n.new('ShaderNodeBump');rough.location=(-104,-201);rough.inputs['Strength'].default_value=.65;rough.inputs['Distance'].default_value=.029 if k!='patch' else .0051
 wire(no.outputs[0],rough.inputs['Height']);wire(fine.outputs[0],rough.inputs['Normal'])
 wire(rough.outputs[0],p.inputs['Normal'])
 mix=n.new('ShaderNodeMixRGB');mix.location=(-72,251);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.383
 wire(ramp.outputs[0],mix.inputs[1]);wire(grain.outputs[0],mix.inputs[2]);wire(mix.outputs[0],p.inputs['Base Color'])
def matready(m):
 if m in mats:return
 if m.startswith(trname('')):barkmaterial(m[len(trname('')):]);return
 key=m[len(matname('')):-1];clr=leaf_palettes[key].split()[int(m[-1])]
 thin=.369 if key=='gold'else .264 if key in ['gold','yulan','ginkgo','plum','pink','willow'] else .108 if key in ['pine','cedar','fir','cypress'] else .209
 foliage(m,clr,thin)
def plantmesh(kind,lod=1,v=0):
 key=geomkey(kind,lod,v)
 if key in family:return family[key]
 data=tree_source(kind,lod,v)
 return realize(data,kind,lod,v,key)
def realize(data,kind,lod,v,key):
 nn=STOCK[kind][2]+' · '+'远中近特'[lod]+'景 '+str(v+1)
 me=bpy.data.meshes.new(nn)
 me.vertices.add(len(data['v']));me.vertices.foreach_set('co',data['v'].reshape(-1))
 me.loops.add(len(data['idx']));me.loops.foreach_set('vertex_index',data['idx'])
 me.polygons.add(len(data['w']))
 starts=np.zeros(len(data['w']),dtype=np.int32);np.cumsum(data['w'][:-1],out=starts[1:])
 me.polygons.foreach_set('loop_start',starts)
 for m in data['m'].tolist():
  matready(m);me.materials.append(mats[m])
 me.polygons.foreach_set('material_index',data['mi'])
 me.polygons.foreach_set('use_smooth',data['sm'])
 me.update(calc_edges=True,calc_edges_loose=True)
 if np.linalg.norm(data['attachment'])>0.:me['枝梢']=list(map(float,data['attachment']))
 me['种类']=STOCK[kind][2];me['species']=kind;me['variant']=v;me['detail']=lod
 me['说明']='树干、各级枝条和树叶为实体网格，同一原型在不同树位共享。'
 for prop,q0 in json.loads(str(data['note'])).items():
  me[{'leaf':'叶片','branch':'枝条','needle':'针叶束','flower':'花朵'}.get(prop,prop)]=int(q0)
 rec.facecount+=len(me.polygons);rec.meshcount+=1
 family[key]=me
 return me
def grow(x,y,z,kind='plane',height=None,width=None,seed=0,group=LAND+'/行道树',yaw=0,lod=1,v=None):
 if height is None:height=STOCK[kind][0]
 if width is None:width=height*STOCK[kind][1]/STOCK[kind][0]
 rr=Random(int(seed))
 if v is None:v=rr.randrange([4,3,2,1][lod])
 key=geomkey(kind,lod,v)
 isinst=key in family
 me=plantmesh(kind,lod,v)
 side=width/STOCK[kind][1];warp=rr.uniform(.948,1.055)
 sz=(side*warp,side/warp,height/STOCK[kind][0])
 ob=add_inst(me,STOCK[kind][2]+' · %04d'%(trees[kind]+1),group,(x,y,z),yaw,sz)
 if not isinst:rec.inst-=1
 trees[kind]+=1
 pits.append((x,y,z,kind,height,width,lod,ob.name))
 return ob
def stats_trees():
 print('GROVE',dict(trees),'FORMS',len(family),'FACES',sum(len(t.polygons)for t in family.values()),'TIERS',dict(Counter(item[-2]for item in pits)),flush=True)
def lineup():
 # Test nursery in isolation, oriented along X. Use -Y views.
 import light
 kinds=os.getenv('KINDS','plane ginkgo pine yulan willow crepe maple redmaple broad cedar fir cypress lilac magnolia cherry').split()
 ground=Mesh()
 ground.block(len(kinds)*8,0,-.203,16*len(kinds)+80,115,.214,'grass')
 ground.block(len(kinds)*8,-7,-.18,16*len(kinds)+80,6.,.202,'path')
 ground.emit('试验草地',LAND)
 lod=int(os.getenv('LOD',2));seed=int(os.getenv('VAR',0))
 for ix,k in enumerate(kinds):
  m=grow(ix*16,0,.02,k,lod=lod,yaw=.318,v=seed)
  print('TEST',m.name,len(m.data.polygons),len(m.data.vertices),flush=True)
  if os.getenv('VERIFY'):
   assert not m.data.validate(verbose=False,clean_customdata=False),m.name
 stats_trees()
def mixed():
 ground=Mesh()
 ground.block(0,0,-.221,190,165,.237,'grass')
 ground.block(0,0,-.181,7.,165,.202,'asphalt')
 for s0 in [-1,1]:
  ground.block(5.3*s0,0,-.181,3.55,165,.329,'path')
  ground.block(3.566*s0,0,-.182,.231,165,.381,'curb')
  for j in range(12):ground.block(s0*.18,j*6-20,.022,.122,3,.002,'mark')
 ground.emit('校园大道 · 苗圃测试',LAND)
 rr=Random(81193)
 for s0 in [-1,1]:
  for i in range(13):
   y=-14+i*7
   grow(4.817*s0,y,.15,'plane',rr.uniform(10.1,13.9),rr.uniform(8.51,11.32),seed=i+(1 if s0>0 else 0),yaw=rr.uniform(-pi,pi),lod=2 if i<5 else 1 if i<9 else 0)
  for i in range(17):
   y=-14+i*5
   grow(9.473*s0,y,.02,rr.choice(['maple','broad','ginkgo']),rr.uniform(6.2,10.4),rr.uniform(3.81,6.413),seed=i,yaw=rr.uniform(-pi,pi),lod=1 if i<8 else 0)
 stats_trees()

