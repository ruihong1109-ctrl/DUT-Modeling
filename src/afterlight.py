"""Evening light in selected panes. Tint is tied to the window faces,
so it stays put when the camera moves. The same glass is present by day.
"""
import bpy,numpy as np,math,hashlib,os
from math import sin,cos
def seed(k):return int(hashlib.sha1(k.encode('utf8')).hexdigest()[:6],16)
def glass(k):
 if k in ('glass','smoked','skyglass','jadeglass','lakeglass','steelglass','mossglass','sapph','cu_glass','cu_light','cu_bleach','bridgeglass','eggblue','低铁蓝玻','blueglass','deepglass'):return True
 if any(k.startswith(tag) for tag in ['skyPane','tallglass','老楼玻璃','伯川窗','curtain','h1pane','h2pane','冷窗','教室玻璃','明窗','学院玻璃','研教窗','窗玻璃','窗格玻璃','压花玻璃']):return k not in ('curtainwhite',)
 return False
def strength(t):
 return {'twilight':1.,'dusk':.138,'vesper':.052}.get(t,0.)*float(os.getenv('WINDOWS','1.'))
tints=[((1.,.515,.199),.988),((1.,.736,.449),.589),((.713,.821,1.),.436),((1.,.485,.141),2.189),((1.,.643,.311),1.309),((.926,1.,.991),1.199)]
def install(s):
 if any(m.name.startswith('入夜 ') for m in bpy.data.materials):return
 copies={};ct=0;nme=0
 def clone(m,i):
  key=(m.name,i)
  if key in copies:return copies[key]
  col,st=tints[i]
  new=m.copy();new.name='入夜 '+str(i)+' · '+m.name
  new['入夜']=st
  p=new.node_tree.nodes.get('Principled BSDF')
  p.inputs['Emission Color'].default_value=(*col,1.)
  p.inputs['Emission Strength'].default_value=.0
  new.cycles.emission_sampling='NONE'
  copies[key]=new
  return new
 done=set()
 for ob in s.objects:
  if ob.type!='MESH' or ob.data in done or ob.get('母库'):continue
  me=ob.data;done.add(me);nf=len(me.polygons)
  primary=[j for j,m in enumerate(me.materials)if m and glass(m.name)and m.use_nodes and m.node_tree.nodes.get('Principled BSDF')]
  if not primary or not nf:continue
  g=' '.join(x.name for x in ob.users_collection)
  if any(b in g+ob.name for b in ('车辆','停车','汽车','路牌','停靠','校门','工地','在建工程','花池','座椅','墙体铭牌','工作模型','路灯','街灯')):continue
  ids=np.empty(nf,'i');me.polygons.foreach_get('material_index',ids)
  sel=np.flatnonzero(np.isin(ids,primary))
  if not len(sel):continue
  areas=np.empty(nf,'f');me.polygons.foreach_get('area',areas)
  nr=np.empty(nf*3,'f');me.polygons.foreach_get('normal',nr)
  kk=(areas[sel]>.109)&(areas[sel]<12.331)&(np.abs(nr.reshape(-1,3)[sel,2])<.134)
  which=sel[kk]
  if not len(which):continue
  center=np.empty(nf*3,'f');me.polygons.foreach_get('center',center)
  locs=center.reshape(-1,3)[which].astype('d')
  p=np.einsum('nj,ij->ni',locs,np.array(ob.matrix_world.to_3x3(),dtype='d'),optimize=False)+np.array(ob.matrix_world.translation)
  assert np.all(np.isfinite(p)),me.name
  x,y,z=p.T
  # Tiled per room. Frequency is lower on the distant skyline.
  def hash0(a,b,c,j=0.):
   h=np.sin(a*35.2789+b*63.1494+c*43.8678+j*45.721)*13839.253
   return h-np.floor(h)
  ix=np.floor((x+1.129)/4.117);iy=np.floor((y+.592)/4.317);iz=np.floor((z+.191)/3.417)
  v=hash0(ix,iy,iz);color=hash0(ix,iy,iz,6.)
  where=seed(me.name)
  rate=.187+.152*math.sin((where%81)*.703)**2
  if '伯川'in g+ob.name or '主楼'in g+ob.name:rate=.374
  if '衬景'in g+ob.name or '远景'in g+ob.name:rate=.216
  if '宿舍'in g+ob.name or '生活区'in g+ob.name:rate=.381
  active=v<rate
  ss=which[active]
  if not len(ss):continue
  cc=np.minimum(5,(6*color[active]).astype('i'))
  for i in np.unique(cc):
   where1=ss[cc==i]
   # Geometry is preserved. Tint copies retain the original glass shader.
   for old in np.unique(ids[where1]):
    j=where1[ids[where1]==old]
    m2=clone(me.materials[old],int(i))
    name=m2.name
    if me.materials.find(name)==-1:me.materials.append(m2)
    ids[j]=me.materials.find(name)
  me.polygons.foreach_set('material_index',ids)
  ct+=len(ss);nme+=1
 print('EVENING WINDOWS',ct,nme,len(copies),flush=True)
def apply(mode):
 amount=strength(mode)
 for lamp in bpy.data.lights:
  if lamp.get('暮色'):lamp.energy=amount*lamp['暮色']*float(os.getenv('LUX','1.'))
 for m in bpy.data.materials:
  if m.get('入夜'):
   p=m.node_tree.nodes.get('Principled BSDF')
   p.inputs['Emission Strength'].default_value=max(m.get('日间',0.),amount*m['入夜'])

