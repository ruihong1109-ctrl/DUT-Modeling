"""Point instances for distant crowns. All templates are in the document, in
an unlinked collection. On the points mesh: source mesh index, size and azimuth.
No Python driver, no external texture, no need for the asset directory after save.
"""
from kernel import *
def attribute(me,nm,typ,data,field='vector'):
 a=me.attributes.new(name=nm,type=typ,domain='POINT')
 a.data.foreach_set(field,np.asarray(data,dtype=np.int32 if typ=='INT'else np.float32).ravel())
class SourceSet:
 def __init__(self,nm):
  self.name=nm
  self.lib=bpy.data.collections.new('原型库 · '+nm);self.lib.use_fake_user=True
  self.nodes=None;self.n=0
 def append(self,me,label):
  ob=bpy.data.objects.new(self.name+' · %02d · '%self.n+label,me)
  self.lib.objects.link(ob);self.n+=1
 def graph(self):
  if self.nodes:return self.nodes
  g=bpy.data.node_groups.new(self.name+' · 依地形散布','GeometryNodeTree')
  self.nodes=g
  for io,nm in [('INPUT','根部'),('OUTPUT','实例')]:
   g.interface.new_socket(name=nm,in_out=io,socket_type='NodeSocketGeometry')
  def add(k,x,y,lab):
   n=g.nodes.new(k);n.location=x,y;n.label=lab;return n
  join=g.links.new
  ent=add('NodeGroupInput',-840,279,'三角网格交点')
  out=add('NodeGroupOutput',555,287,'保留实例')
  coll=add('GeometryNodeCollectionInfo',-819,78,'同一套树形')
  coll.inputs['Collection'].default_value=self.lib
  coll.inputs['Separate Children'].default_value=True
  coll.inputs['Reset Children'].default_value=True
  inst=add('GeometryNodeInstanceOnPoints',218,280,'按树种和朝向落位')
  inst.inputs['Pick Instance'].default_value=True
  join(ent.outputs[0],inst.inputs['Points']);join(coll.outputs[0],inst.inputs['Instance'])
  for i,(key,kind,field,label)in enumerate([('form','INT','Instance Index','原型编号'),('turn','FLOAT_VECTOR','Rotation','绕地表竖轴'),('shape','FLOAT_VECTOR','Scale','冠幅与高度')]):
   a=add('GeometryNodeInputNamedAttribute',-369,77-i*208,label)
   a.data_type=kind;a.inputs['Name'].default_value=key
   join(a.outputs['Attribute'],inst.inputs[field])
  join(inst.outputs[0],out.inputs[0])
  return g
 def stand(self,nm,group,pts):
  if len(pts)==0:return
  pos,variant,turn,size=list(zip(*pts));z=np.asarray(pos)
  origin=z.mean(axis=0)
  me=bpy.data.meshes.new(nm);me.from_pydata((z-origin).tolist(),[],[])
  attribute(me,'form','INT',variant,'value')
  attribute(me,'turn','FLOAT_VECTOR',[(0.,0.,r)for r in turn])
  attribute(me,'shape','FLOAT_VECTOR',size)
  me.update()
  obj=link(bpy.data.objects.new(nm,me),group);obj.location=origin
  mod=obj.modifiers.new('依地表种植','NODES');mod.node_group=self.graph()
  obj['母库']=self.lib.name;obj['棵数']=len(pts)
  obj['备注']='点位对应根部，form 为母树编号，turn 为转角，shape 为三轴缩放。'
  rec.inst+=len(pts)
  return obj
