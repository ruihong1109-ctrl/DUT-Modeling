"""Blocky cream and ochre bank stones around the two basins at Xiuyuan.
Shape, colour and patchy, level-dependent staining based on the water view
https://kfqxqzhb.dlut.edu.cn/info/1071/1412.htm
Each stone rests on a tilted split face or is let into the bed by 30–38 cm.
"""
from botany import Variants
from lakeside import *
def ledgestone(b,r,k):
 # Insert a few chipped corners along each split, leaving faces of unequal width.
 outline=[]
 corners=[(-.47+r.uniform(.037,.199),-.48),(.49-r.uniform(.029,.127),-.476),(.48,-r.uniform(.128,.414)),(.497,r.uniform(.276,.447)),(.5-r.uniform(.023,.211),.46),(-.465+r.uniform(.036,.146),.49),(-.482,r.uniform(.128,.407)),(-.493,-r.uniform(.139,.412))]
 for p,q in zip(corners,corners[1:]+corners[:1]):
  n=max(1,round(math.dist(p,q)*7.48))
  for j in range(n):
   u=(j+r.uniform(-.256,.256))/n if j else 0.
   x,y=mid(p,q,u)
   outline.append((x+r.uniform(-.014,.017),y+r.uniform(-.021,.023),r.uniform(.003,.062),r.uniform(.0,.068)))
 i0=len(b.v);n=len(outline)
 dx,dy,sx,sy=[r.uniform(-.124,.125)for j in range(4)]
 m='泥金石 · %02d'%(k%7)
 for lay,(z,f) in enumerate([(0.,.806),(.114,.98),(.344,1.014),(.577,1.),(.884,.963),(.945,.898),(.984,.805),(1.,.623)]):
  for j,(x,y,c,d) in enumerate(outline):
   t=f+r.uniform(-.028,.023)
   if lay==0:t-=d
   if lay>3:t-=c*(lay-3)*.66
   xx=x*t+sx*(z-.5);yy=y*t+sy*(z-.5)
   zz=z+(dx*x+dy*y)*max(0.,(z-.15)/.85)+r.uniform(-.016,.015)
   b.v.append((xx,yy,zz))
  if lay==0:continue
  base=i0+n*(lay-1)
  for j in range(n):
   u=base+j;v=base+(j+1)%n
   if r.random()<.47:
    b.face((u,v,v+n),m);b.face((v+n,u+n,u),m)
   else:b.face((u,v,v+n,u+n),m)
 # Flat underface and split top, without non-planar n-gon artefacts.
 b.v.append((-.5*sx,-.5*sy,.019));bot=len(b.v)-1
 b.v.append((.5*sx,.5*sy,1.007));top=bot+1
 for j in range(n):
  u=i0+j;v=i0+(j+1)%n
  b.face((u,bot,v),m);b.face((u+7*n,v+7*n,top),m)
def coat(nm,base,dark):
 m=material(nm,base,.672,.004)
 n=m.node_tree.nodes;link=m.node_tree.links.new
 p=n.get('Principled BSDF');p.location=(1244,201);n.get('Material Output').location=(1564,221)
 def put(t,x,y,label):
  a=n.new('ShaderNode'+t);a.location=x,y;a.label=label;return a
 tc=put('NewGeometry',-1604,269,'湖面水位 5.86 m');co=tc.outputs['Position']
 levels=put('SeparateXYZ',-1392,723,'取离水高度');link(co,levels.inputs[0])
 trans=put('Mapping',-1300,209,'风化水平层');trans.inputs['Scale'].default_value=(1.189,1.711,4.574)
 trans.inputs['Rotation'].default_value[1]=.233;link(co,trans.inputs[0])
 def noise(u,x,y,f,label,det=3.929):
  a=put('TexNoise',x,y,label)
  for key,val in [('Detail',det),('Roughness',.644),('Scale',f),('Distortion',.237)]:a.inputs[key].default_value=val
  link(u,a.inputs[0]);return a.outputs[0]
 vein=noise(trans.outputs[0],-1012,180,3.62,'风化面')
 fine=noise(co,-999,-311,68.18,'矿砂')
 streak=noise(co,-996,688,3.28,'浸润')
 def hues(s,x,y,clr,lo,hi,label):
  a=put('ValToRGB',x,y,label)
  for e,c,z in zip(a.color_ramp.elements,clr,[lo,hi]):
   e.position=z;e.color=(*srgb(c),1)
  link(s,a.inputs[0]);return a.outputs[0]
 mass=hues(vein,-677,142,[dark,base],.27,.686,'砂粒与母岩')
 dots=hues(fine,-692,-243,['918571','fffdf1'],.323,.615,'粗粒')
 def mix(a,b,v,op,x,y,label):
  o=put('MixRGB',x,y,label);o.blend_type=op
  if type(v)==float:o.inputs[0].default_value=v
  else:link(v,o.inputs[0])
  link(a,o.inputs[1])
  if type(b)==str:o.inputs[2].default_value=(*srgb(b),1)
  else:link(b,o.inputs[2])
  return o.outputs[0]
 grain=mix(mass,dots,.731,'MULTIPLY',-213,209,'斜层和小颗粒')
 dry=put('Math',-677,769,'水线浮动');dry.operation='MULTIPLY_ADD'
 link(streak,dry.inputs[0]);dry.inputs[1].default_value=-.253;link(levels.outputs['Z'],dry.inputs[2])
 wet=put('MapRange',-383,635,'水面至约 14 cm 的暗湿带');wet.clamp=True
 for i,a in enumerate([5.737,5.891,.8,.0]):wet.inputs[i+1].default_value=a
 link(dry.outputs[0],wet.inputs[0])
 shade=mix(grain,'746e59',wet.outputs[0],'MULTIPLY',242,413,'靠水石脚')
 link(shade,p.inputs['Base Color'])
 a=put('MapRange',242,126,'浸水光泽')
 a.inputs[3].default_value=.756;a.inputs[4].default_value=.329;link(wet.outputs[0],a.inputs[0]);link(a.outputs[0],p.inputs['Roughness'])
 bump=None
 for i,(u,v,dist,strength)in enumerate([(vein,'裂面',.0246,.544),(fine,'硬砂粒',.0049,.372)]):
  a=put('Bump',149+294*i,-256-i*103,v);link(u,a.inputs['Height'])
  a.inputs['Strength'].default_value=strength;a.inputs['Distance'].default_value=dist
  if bump:link(bump,a.inputs['Normal'])
  bump=a.outputs['Normal']
 link(bump,p.inputs['Normal'])
lib=None
def surround():
 global lib
 r=Random(617832);g=POND+'/亲水岸线/泥金色驳岸'
 for i,(hi,lo) in enumerate([('ebcf99','90705b'),('f4dcaa','a57c49'),('debf82','98623c'),('e8d7b7','967450'),('edd3a7','afa08e'),('dac399','86633a'),('fae3b9','aa916b')]):
  coat('泥金石 · %02d'%i,hi,lo)
 lib=Variants('泥金 · 驳岸',g,21,ledgestone,4295)
 for ip,pg0 in enumerate((lotus,donorpond)):
  ln=pg0.exterior
  # The ring of each basin is clockwise. Water is to the right.
  raw=[r.uniform(.572,1.596)for i in range(round(ln.length/1.133))]
  t=0.
  for i,v in enumerate(raw):
   length=v*ln.length/sum(raw)
   u=t+.5*length;t+=length
   xy=offset(ln,u,r.uniform(-.187,.133));_,_,a=section(ln,u)
   p=Point(xy)
   if white.distance(p)<.39 or wall0.distance(p)<.541 or west_run.distance(p)<2.053:continue
   h=r.uniform(.812,1.128);w=length*r.uniform(1.014,1.161);d=r.uniform(.778,1.267)
   z=5.523+r.uniform(-.071,.045);yaw=a+r.uniform(-.148,.145)
   if r.random()<.59 and length>.766:
    floor=h*r.uniform(.472,.746)
    lib.put((*xy,z),yaw,(w,d,floor),r.randrange(21))
    x,y=move2(*xy,yaw,r.uniform(-.113,.112),r.uniform(-.128,.17))
    lib.put((x,y,z+floor-.043),yaw+r.uniform(-.274,.237),(w*r.uniform(.883,1.131),d*.946,h-floor+.04),r.randrange(21))
    count['rocks']+=2
   else:
    lib.put((*xy,z),yaw,(w,d,h),r.randrange(21));count['rocks']+=1
   if r.random()<.437:
    x,y=move2(*xy,yaw,-length*r.uniform(.183,.521),-d*r.uniform(.367,.793))
    lib.put((x,y,5.557),yaw+r.uniform(-.77,.65),(w*r.uniform(.31,.69),d*.676,r.uniform(.312,.518)),r.randrange(21));count['rocks']+=1
  rec.take('以二十一种断面顺岸叠石，叠出荷塘水线'if not ip else '按湖面高度铺开暗色湿带，保留零星水下岩面',6)
 print('RIPRAP',len(lib.items),lib.nr,flush=True)
