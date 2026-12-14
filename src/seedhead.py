"""The plane of a fresh lotus seed head. Dimensions within the surface
routine use millimetres and are transformed back into the stalk's frame."""
from botany import *
def receptor(b,o,x,y,z):
 r=Random(40081)
 if '莲蓬 · 果面' not in mats:
  m=material('莲蓬 · 果面','a1b942',.539,0,0,.32,846.,.000127)
  nt=m.node_tree;p=nt.nodes.get('Principled BSDF')
  base=p.inputs['Base Color'].links[0].from_socket
  c=nt.nodes.new('ShaderNodeVertexColor');c.layer_name='荷脉 · 花色';c.location=(-444,556)
  mix=nt.nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.location=(-186,349);mix.inputs[0].default_value=.79
  nt.links.new(base,mix.inputs[1]);nt.links.new(c.outputs['Color'],mix.inputs[2]);nt.links.new(mix.outputs[0],p.inputs['Base Color'])
  for nm,clr in [('胚壳','acc76b'),('小孔','61411c'),('柱头','905431'),('萼环','bc8345'),('萼蒂','966741'),('白粒','f2deb4')]:material('莲蓬 · '+nm,clr,.574,.0,0,.158,601,.00008)
 if not hasattr(b,'hues'):b.hues={}
 def local(u,v,h):return tuple(o+.001*(x*u+y*v+z*h))
 def undulation(u,v):
  return  .489*sin(.463*v+.066*u)+.387*sin(.366*u-.356*v)+.244*cos(.846*v+.233*u)+.104*sin(1.326*u+.721*v)
 seeds=[]
 for j in range(21):
  a=2.399963*j+r.uniform(-.092,.092)
  d=22.212*sqrt(j/21)+r.uniform(-.664,.746)
  u,v=d*cos(a),d*sin(a)
  seeds.append((u,v,r.uniform(2.25,2.994),r.uniform(.635,1.042)))
 sides=174;bottom=len(b.v)
 levels=[(.169,-12.5),(.235,-9.483),(.295,-5.134),(.419,-.529),(.56,3.129),(.66,6.083),(.799,9.45),(.903,14.541),(.954,17.163),(.993,20.337),(1.,21.482),(.987,21.776)]
 levels.extend((v,22.)for v in np.linspace(.966,.013,69))
 for j,(radius,ht)in enumerate(levels):
  for k in range(sides):
   a=tau*k/sides
   d=radius*29.43*(1.+.026*sin(8.*a+.041*ht)+.0114*sin(12*a)+.013*sin(5.*a+.357)+.019*cos(4.*a-.084*ht)+.00661*sin(27.*a+.012*ht))
   u,v=d*cos(a),d*sin(a)
   grain=undulation(u,v)
   light=.931+grain*.164-.081*cos(a*12.612)
   if j>=11:
    h=ht+grain+1.361*exp(-((1-radius)/.079)**2)-.294
    for sx,sy,kernel,power in seeds:
     rr=((u-sx)**2+1.043*(v-sy)**2)/(kernel*kernel)
     if rr>5.718:continue
     dep=exp(-rr**1.919)
     h+=(-4.634*dep+1.156*exp(-rr*.414))*power
     light+=.317*exp(-rr*.346)-.519*dep
   else:
    h=ht+grain*(j/11)**1.48
    light*=.354+.592*j/10
   b.hues[len(b.v)]=[light,.984*light+.086,light*(.554+.913*(j>9))]
   b.v.append(local(u,v,h))
   if j:
    l=bottom+(j-1)*sides+k;m=bottom+(j-1)*sides+(k+1)%sides
    b.face((l,m,m+sides,l+sides),'莲蓬 · 果面',True)
 b.face(range(len(b.v)-sides,len(b.v)),'莲蓬 · 果面',True)
 for u,v,sz,po in seeds:
  h=21.641+undulation(u,v)
  axis=Vector(local(u,v,h))
  v1=Vector(local(u,v,h-1.116))
  b.sphere(*v1,.001*sz*.735,.001*sz*.711,.001586,'莲蓬 · 胚壳',16,9)
  b.tube(axis-z*.000263,axis+z*.000702,.000721,'莲蓬 · 小孔',12,.000623)
  v2=axis+z*r.uniform(.000836,.001476)
  b.tube(axis+z*.00053,v2,.000543,'莲蓬 · 柱头',9,.000629)
  for j in range(6):
   a=tau*j/6
   b.sphere(*(v2+.000482*(x*cos(a)+y*sin(a))),.00032,.000274,.000326,'莲蓬 · 柱头',8,5)
  b.sphere(*v2,.000278,.000314,.000162,'莲蓬 · 小孔',8,4)
 for k in range(4):
  b.tube(o-z*(.01+k*.00126),o-z*(.01141+k*.00124),.0057-k*.000179,'莲蓬 · 萼环' if k%2 else '莲蓬 · 萼蒂',17,.00552-k*.000179)
 for j in range(32):
  a=tau*j/32
  v=cos(a)*x+sin(a)*y;w=v.cross(z)
  p=o-.010423*z+.00374*v
  u=p+.0027*v-.0015*z
  t=u+r.uniform(.0007,.0031)*v+r.uniform(-.00491,.000096)*z+r.uniform(-.0017,.0017)*w
  strand(b,[p,u,t],[.0005,.000391,.000241],'莲蓬 · 萼蒂',5)

