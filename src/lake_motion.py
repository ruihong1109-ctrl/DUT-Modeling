"""Dynamic surface and aerator. Water, jets and ripples are editable in Blender."""
from watergarden import *
from motion import *
SURF=POND+'/湖面与水鸟'
def surface_graph(m,pond=False):
 nt=m.node_tree;nt.nodes.clear()
 new=nt.nodes.new;wire=nt.links.new
 out=new('ShaderNodeOutputMaterial');out.location=(920,70)
 p=new('ShaderNodeBsdfPrincipled');p.location=(564,78)
 wire(p.outputs[0],out.inputs[0])
 # Colored subsurface return and two scales of perturbation. Shared spatial coordinates across the channel seam.
 p.inputs['Metallic'].default_value=.0
 p.inputs['Roughness'].default_value=.136 if pond else .089
 p.inputs['IOR'].default_value=1.333
 p.inputs['Coat Weight'].default_value=.173
 p.inputs['Coat Roughness'].default_value=.052
 p.inputs['Coat IOR'].default_value=1.333
 coord=new('ShaderNodeTexCoord');coord.location=(-1310,613)
 noise=new('ShaderNodeTexNoise');noise.location=(-832,612)
 noise.inputs['Scale'].default_value=.161 if pond else .078
 noise.inputs['Roughness'].default_value=.59;noise.inputs['Detail'].default_value=4.267
 wire(coord.outputs['Object'],noise.inputs[0])
 ramp=new('ShaderNodeValToRGB');ramp.location=(-536,599)
 cols=['354835','556b44']if pond else ['253c37','536b4a']
 for i,c in enumerate(cols):
  e=ramp.color_ramp.elements[i];e.position=.19+.666*i;e.color=(*srgb(c),1)
 wire(noise.outputs[0],ramp.inputs[0]);wire(ramp.outputs[0],p.inputs['Base Color'])
 prev=None
 for i in range(2):
  f=127-i*458
  mp=new('ShaderNodeMapping');mp.location=(-997,f)
  mp.inputs['Scale'].default_value=(1.,1.61,.4)if i==0 else (1.366,1.029,.4)
  mp.inputs['Rotation'].default_value[2]=(.544,-.214)[i]
  wire(coord.outputs['Object'],mp.inputs['Vector'])
  nodeframes(mp.inputs['Location'],[(1,(0.,0.,0.)),(1+240*s.render.fps,(27.04,-38.88,13.12)if not i else (-15.904,-16.16,5.92))])
  no=new('ShaderNodeTexNoise');no.location=(-714,f)
  no.inputs['Scale'].default_value=(2.37,6.73)[i];no.inputs['Detail'].default_value=(2.141,1.276)[i]
  no.inputs['Roughness'].default_value=.44;no.inputs['Distortion'].default_value=.119
  wire(mp.outputs['Vector'],no.inputs[0])
  bump=new('ShaderNodeBump');bump.location=(-362+i*351,f)
  bump.inputs['Strength'].default_value=.442 if pond else .711
  bump.inputs['Distance'].default_value=(.01842,.00458)[i]
  wire(no.outputs['Fac'],bump.inputs['Height'])
  if prev:wire(prev,bump.inputs['Normal'])
  prev=bump.outputs['Normal']
 wire(prev,p.inputs['Normal']);wire(prev,p.inputs['Coat Normal'])
 action(nt,'浮波 · '+('花池' if pond else '凌水湖'))
def ripplering(b,x,y,r,wd,zz,c='water',spread=1.,n=52,window=None,dz=.009):
 w0,w1=window if window else (0,tau)
 i=len(b.v)
 for j in range(n+1):
  t=j/n;a=w0+(w1-w0)*t;f=(sin(t*pi)**.55)if window else 1
  for k,h in [(-1,-.009),(0,dz*f),(1,-.007)]:
   b.v.append((x+(r+wd*k)*cos(a),y+(r+wd*k)*spread*sin(a),zz+h))
  if j:
   f=i+(j-1)*3
   for k in range(2):b.face((f+k,f+k+1,f+k+4,f+k+3),c,True)
def aerator():
 # Small-throw aerator visible in day photographs of the pavilion.
 rr=Random(244008);cx,cy=-93.62,102.23;cz=5.86
 rec.chapter('湖中水花','SURFACE MOTION',(cx,cy,cz+.47),7.0,19,-75,58,5,.4)
 surface_graph(mats['water'])
 surface_graph(material('lilypool','4c795f',.124,.07),True)
 for ob in s.objects:
  if ob.name.startswith('荷花池与莲花池 · 水面'):ob.data.materials[0]=mats['lilypool']
 rec.take('把花池与河湖水色分开，叠加两层移动波纹',7)
 b=Mesh()
 b.cyl(0,0,-.027,.362,.102,'rubber',36,.334)
 b.cyl(0,0,.063,.274,.129,'caution',36,.156)
 b.cyl(0,0,.189,.162,.024,'pewter',32)
 b.cyl(0,0,.172,.095,.092,'iron',24,.069)
 for i in range(10):
  a=i*tau/10
  b.block(.229*cos(a),.229*sin(a),.045,.151,.037,.072,'iron',a)
 b.cyl(0,0,-1.657,.045,1.649,'iron')
 b.emit('湖面 · 浮式喷头',SURF,loc=(cx,cy,cz))
 rec.take('根据亭前实景制作低位浮式喷头和水下支承',7)
 b=Mesh()
 material('jetclear','abdddd',.143,.433,.023)
 material('mist','dbeaf0',.184,.244,.115)
 mats['jetclear'].node_tree.nodes.get('Principled BSDF').inputs['IOR'].default_value=1.333
 for u in range(126):
  a=rr.random()*tau;v=rr.uniform(2.64,3.59);speed=rr.uniform(1.849,2.84)
  ts=(v+sqrt(v**2+2*9.80665*.231))/9.80665
  t0=rr.uniform(.013,.064)
  pts=[]
  for t in np.linspace(t0,rr.uniform(.129,.459),8):
   d=t*speed+.055;pts.append((d*cos(a),d*sin(a),.229+v*t-9.80665*.5*t*t))
  strand(b,pts,np.linspace(rr.uniform(.0036,.0097),.00069,8),rr.choice(['jetclear','mist','foam']),4,False)
 for i in range(15):
  theta=i*tau/15;vx,vy=cos(theta),sin(theta)
  a1=rr.uniform(.021,.084)
  strand(b,[(.056*vx,.056*vy,.214),(.08*vx,.08*vy,.256),(.144*vx,.144*vy,.32+a1)],[.022,.018,.013],rr.choice(['jetclear','mist']),5)
 b.emit('喷头 · 出水环',SURF,loc=(cx,cy,cz))
 rec.take('调节出水环的高度和径向初速度',7)
 # Explicit ballistic droplets. Launch times are staggered and the one-second period is sampled four times per film frame.
 b=Mesh();dr=[];initial=[]
 gravity=9.80665
 for j in range(3144):
  ang=rr.random()*tau;vel=rr.gauss(2.734,.364);sp=rr.gauss(2.486,.229)
  if j%8==0:vel=rr.uniform(1.677,3.21);sp=rr.uniform(1.726,2.481)
  ts=(vel+sqrt(vel**2+2*gravity*.231))/gravity
  size=rr.uniform(.0028,.0094)*(1.35 if j%8==0 else 1)
  phase=rr.random()
  dr.append((phase,ts,vel,sp,cos(ang),sin(ang),size))
  color=rr.choice(['mist','foam','jetclear','mist','bridge_wall','foam'])
  i=len(b.v);b.v.extend([(0.,0.,0.)]*6)
  for k in range(4):
   a0=i+k;c0=i+(k+1)%4
   b.face((a0,c0,i+4),color,True);b.face((c0,a0,i+5),color,True)
 arr=np.asarray(dr).T;ph,ts,v0,sp,xx,yy,r=arr
 def droplets(frame):
  # Individual drops shrink as they hit the water. The reset occurs between two recorded frames.
  tt=((frame-1)%s.render.fps/s.render.fps+ph)%1.0
  t=np.minimum(tt,ts)
  z=.234+v0*t-.5*gravity*t*t
  d=sp*t+.055
  dz=v0-gravity*t
  strength=np.where(tt<ts,np.minimum(1.,(ts-tt)*90),0.)
  strength=np.minimum(strength,tt*53)
  rr1=r*strength
  pts=np.zeros((len(dr),6,3))
  d=np.where(tt>ts,d*np.clip((1-tt)/np.maximum(.01,1-ts),0,1),d)
  pts[:,:,:]=np.column_stack((d*xx,d*yy,np.where(strength>0,z,-.059)))[:,None,:]
  near=np.column_stack((-yy*rr1,xx*rr1,xx*0))
  up=np.column_stack((-.24*xx*dz*rr1,-.24*yy*dz*rr1,.244*sp*rr1))
  long=np.column_stack((sp*xx*rr1,sp*yy*rr1,dz*rr1))*.61
  for i,vv in enumerate([near,up,long]):
   pts[:,i if i<2 else 4]+=vv;pts[:,i+2 if i<2 else 5]-=vv
  return pts.reshape(-1,3).astype('float32')
 ph=ph*.9994+.0002
 fr=[(1+i/4,droplets(1+i/4))for i in range(4*s.render.fps+1)]
 b.v=fr[0][1].tolist()
 o=b.emit('水花 · 重力抛线',SURF,loc=(cx,cy,cz),info={'重力加速度 m/s²':gravity,'模型':'按初速和相位采样抛物线，接触水面后重新发射，忽略风阻。','水滴数':len(dr)})
 animatemesh(o,fr)
 rec.take('按 9.80665 米每二次方秒计算水滴轨迹和落水位置',9)
 b=Mesh()
 for r in [1.46,1.67,1.85,2.078,2.126,2.33,2.79,3.19]:
  for j in range(3):
   a=rr.uniform(0,2*pi)
   ripplering(b,0,0,r,.037,-.001,'water',1,44,(a,a+rr.uniform(.82,1.67)),.006)
 for j in range(485):
  a=rr.uniform(0,tau);r=rr.gauss(1.645,.17)
  b.sphere(r*cos(a),r*sin(a),.003,rr.uniform(.003,.022),rr.uniform(.004,.016),rr.uniform(.009,.018),rr.choice(['mist','jetclear','foam']),4,3)
 o=b.emit('水花 · 叠合落水圈',SURF,loc=(cx,cy,cz))
 o.rotation_euler.z=0;o.keyframe_insert('rotation_euler',index=2,frame=1)
 o.rotation_euler.z=2*pi;o.keyframe_insert('rotation_euler',index=2,frame=1+round(1351*s.render.fps/24))
 action(o,'细涟漪 · 喷泉',repeat=True);o.rotation_euler.z=0
 rec.take('在落水带内增加细碎飞沫和弧形波峰',7,True,True)

