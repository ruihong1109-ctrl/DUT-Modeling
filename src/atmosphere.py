"""Aerial perspective in scene-linear light. Physical optical distance is
measured before filmic display, and the sky is kept on a separate pass.
The exposure and scattering tint of the original skies are selected for the
film. Units are metres on the ground, inverse kilometres in the haze control.
"""
import bpy,os
from pathlib import Path
from math import *
from mathutils import Vector
config={
 'vesper':('晚晴',197.4,9.717,.682,6.119,(1.,.577,.293),(.987,.786,.694),.073),
 'twilight':('初灯',195,-3.851,.382,0.,(1.,.541,.281),(.416,.509,.811),.781),
 'coast':('海岚',-128,39,.651,5.343,(1.,.906,.781),(.587,.723,.913),.057),
 'summer':('晴夏',-40,27,.634,5.851,(1.,.81,.655),(.757,.802,.911),.091),
 'day':('蓝昼',-128,39,.612,5.472,(1.,.887,.769),(.721,.867,1.067),.061),
 'morning':('清晨',-40,27,.578,5.863,(1.,.792,.59),(.94,.873,.822),.126),
 'eve':('薄暮',200,16,.579,6.413,(1.,.542,.243),(1.047,.643,.474),.16),
 'dusk':('日落',195,6.144,.523,5.726,(1.,.447,.182),(1.088,.637,.453),.249)}
def image_for(mode,pack=False):
 name='凌水 · 天光 · '+config[mode][0]
 img=bpy.data.images.get(name)
 if not img:
  img=bpy.data.images.load(str((Path.cwd()/'build/dome'/(mode+'.hdr')).resolve()),check_existing=False)
  img.name=name
  img.colorspace_settings.name='Linear Rec.709'
 if pack and not img.packed_file:img.pack()
 return img
def horizon(s,mode,pack=False,include_sun=True):
 label,az,el,power,strength,color,aerial,gain=config[mode]
 lamp=bpy.data.objects['秋日 · 主日光'];lamp.data.energy=strength;lamp.data.color=color
 lamp.data.angle=radians(.729 if mode=='dusk' else 1.042 if mode=='eve' else 1.328)
 v=Vector((cos(radians(az))*cos(radians(el)),sin(radians(az))*cos(radians(el)),sin(radians(el))))
 lamp.location=900.*v;lamp.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
 s.view_settings.exposure=gain
 world=s.world;world.use_nodes=True
 tree=world.node_tree;tree.nodes.clear()
 wire=tree.links.new
 def node(k,x,y,nm):
  n=tree.nodes.new('ShaderNode'+k);n.label=nm;n.location=(x,y)
  return n
 out=node('OutputWorld',734,274,'天空 · '+label)
 light=node('Background',476,274,'散射光')
 light.inputs['Strength'].default_value=power
 sky=node('TexEnvironment',-396,357,'海岸云层与大气散射')
 sky.image=image_for(mode,pack);sky.interpolation='Linear'
 sky.projection='EQUIRECTANGULAR'
 wire(light.outputs['Background'],out.inputs['Surface'])
 wire(sky.outputs['Color'],light.inputs['Color'])
 if include_sun and el>0:
  # An apparent 0.53 degree solar disc. Only camera rays paint the core,
  # as Cycles' directional lamp supplies the direct and glossy components.
  coord=node('TexCoord',-1469,-21,'相机方向')
  dot=node('VectorMath',-1247,-34,'与太阳方向的夹角余弦');dot.operation='DOT_PRODUCT'
  wire(coord.outputs['Normal'],dot.inputs[0]);dot.inputs[1].default_value=tuple(-v)
  spread=node('MapRange',-1014,-16,'日面边缘')
  spread.clamp=True
  spread.inputs['From Min'].default_value=cos(radians(.288));spread.inputs['From Max'].default_value=cos(radians(.249))
  spread.inputs['To Min'].default_value=0.;spread.inputs['To Max'].default_value=1.
  wire(dot.outputs[1],spread.inputs[0])
  ray=node('LightPath',-1011,-347,'只显示给相机')
  vis=node('Math',-742,-36,'太阳圆盘');vis.operation='MULTIPLY'
  wire(ray.outputs['Is Camera Ray'],vis.inputs[0]);wire(spread.outputs[0],vis.inputs[1])
  mix=node('MixRGB',192,265,'亮核');mix.blend_type='ADD';mix.inputs[2].default_value=(*(91.*v for v in color),1.)
  wire(vis.outputs[0],mix.inputs[0]);wire(sky.outputs['Color'],mix.inputs[1]);wire(mix.outputs[0],light.inputs[0])
 world['气象']='球形大气与三通道近似，分层云量与太阳方位按镜头设计。'
 return v
def mist(s,mode='day',rate=0.):
 v=s.view_layers[0]
 if rate<=0.:
  v.use_pass_mist=False;v.use_pass_environment=False
  s.render.film_transparent=False;s.render.use_compositing=False
  return
 color=config[mode][-2];depth=6200.
 s.use_nodes=True;s.render.use_compositing=True;s.render.film_transparent=True
 s.render.compositor_device='CPU'
 s.render.compositor_precision='FULL'
 s.world.mist_settings.start=.0;s.world.mist_settings.depth=depth;s.world.mist_settings.falloff='LINEAR'
 v.use_pass_mist=True;v.use_pass_environment=True
 nt=s.node_tree;nt.nodes.clear()
 wire=nt.links.new
 def node(t,x,y,label):
  ob=nt.nodes.new('CompositorNode'+t);ob.label=label;ob.location=(x,y);return ob
 def math0(t,x,y,a,b,label,clamp=False):
  n=node('Math',x,y,label);n.operation=t;n.use_clamp=clamp
  for i,sock in enumerate([a,b]):
   if isinstance(sock,(float,int)):n.inputs[i].default_value=sock
   else:wire(sock,n.inputs[i])
  return n.outputs[0]
 layers=node('RLayers',-1570,468,'透视距离')
 rgb=layers.outputs
 # Combined and Env are independently premultiplied. Remove sky from the
 # mist distance before dividing by coverage to retain fine twigs.
 sky=math0('SUBTRACT',-1296,-91,1.,rgb['Alpha'],'无穷远')
 fg=math0('SUBTRACT',-1082,-11,rgb['Mist'],sky,'地物距离',True)
 dist0=math0('DIVIDE',-873,-111,fg,rgb['Alpha'],'去预乘',True)
 val=math0('MULTIPLY',-663,-69,dist0,-depth*.001*rate,'光程')
 fade=math0('POWER',-459,-68,e,val,'透射率',True)
 amount=math0('SUBTRACT',-224,-76,1.,fade,'散射比例',True)
 tint=node('RGB',-482,217,'远山空气色')
 tint.outputs[0].default_value=(*color,1.)
 hp=node('MixRGB',-216,283,'地物覆盖率');hp.blend_type='MULTIPLY'
 hp.inputs[0].default_value=1.;wire(tint.outputs[0],hp.inputs[1]);wire(rgb['Alpha'],hp.inputs[2])
 mist=node('MixRGB',48,398,'随距离增加的薄雾')
 wire(amount,mist.inputs[0]);wire(rgb['Image'],mist.inputs[1]);wire(hp.outputs[0],mist.inputs[2])
 back=node('MixRGB',278,492,'底层天空');back.blend_type='ADD'
 back.inputs[0].default_value=1.
 wire(mist.outputs[0],back.inputs[1]);wire(rgb['Env'],back.inputs[2])
 opaque=node('SetAlpha',504,504,'恢复不透明背景');opaque.mode='REPLACE_ALPHA'
 wire(back.outputs[0],opaque.inputs[0]);opaque.inputs[1].default_value=1.
 final=node('Composite',719,506,'合成')
 wire(opaque.outputs[0],final.inputs[0])
 return True

