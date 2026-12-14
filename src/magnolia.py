"""Close-up white magnolia. The terminal branch grows directly from the eastern tree.
Tiny veins are ridges in a solid petal; backlighting uses a translucent lobe.
"""
from arbor import *
from season import switch
from motion import action
def micro_palette():
 if '玉兰 · 花被' in mats:return
 for mk,c in {
  '细枝褐':'513829','节痕':'715443','幼枝皮':'433020','芽鳞':'775941','绒被':'b19876',
  '萼片':'75633b','嫩黄':'c49b36','花柱':'8a943c','花粉':'e6c460','雌蕊':'896254','银毫':'c5b69a','果核':'8c543f','枯梢':'634529','枝缝':'2f2119','花丝':'b66a58'
 }.items():
  material('玉兰 · '+mk,c,.56,.012,0,.273,149.3,.001)
 m=material('玉兰 · 花被','fbefe1',.614,.0)
 nt=m.node_tree;nodes=nt.nodes;wire=nt.links.new
 ns=nodes.get('Principled BSDF');ns.location=(613,161)
 ns.inputs['Specular IOR Level'].default_value=.237
 ns.inputs['Sheen Weight'].default_value=.121
 vert=nodes.new('ShaderNodeVertexColor');vert.layer_name='花脉渐色';vert.location=(-784,373)
 co=nodes.new('ShaderNodeTexCoord');co.location=(-999,-216)
 wave=nodes.new('ShaderNodeTexNoise');wave.location=(-748,-162)
 wave.inputs['Scale'].default_value=729.41;wave.inputs['Detail'].default_value=2.264
 wave.inputs['Roughness'].default_value=.73;wire(co.outputs['Object'],wave.inputs['Vector'])
 mat=nodes.new('ShaderNodeMixRGB');mat.location=(41,353);mat.blend_type='MULTIPLY';mat.inputs[0].default_value=.043
 wire(vert.outputs[0],mat.inputs[1]);wire(wave.outputs[0],mat.inputs[2]);wire(mat.outputs[0],ns.inputs[0])
 norm=nodes.new('ShaderNodeBump');norm.location=(93,-16);norm.inputs['Strength'].default_value=.24;norm.inputs['Distance'].default_value=.000078
 wire(wave.outputs[0],norm.inputs['Height']);wire(norm.outputs[0],ns.inputs['Normal'])
 transmit=nodes.new('ShaderNodeBsdfTranslucent');transmit.location=(618,-407);wire(mat.outputs[0],transmit.inputs['Color'])
 wire(norm.outputs[0],transmit.inputs['Normal'])
 mix=nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.264;mix.location=(991,64)
 wire(ns.outputs[0],mix.inputs[1]);wire(transmit.outputs[0],mix.inputs[2])
 out=nodes.get('Material Output');out.location=(1311,71);wire(mix.outputs[0],out.inputs[0])
def basis(tilt,a):
 z=Vector(tilt).normalized()
 x=Vector((cos(a),sin(a),0))
 x=(x-z.dot(x)*z).normalized()
 return x,z.cross(x),z
def wm(l):return '玉兰 · '+l
def cottonbud(b,p,axis,sz,rr,closed=True):
 x,y,z=basis(axis,.14)
 o=Vector(p);w=sz*(.286 if closed else .186)
 mat=wm('芽鳞' if closed else '萼片')
 def core(t,a):
  r=w*(sin(pi*t**1.049)**.659+.046)
  u=(.131*sz*t*t)*x+(x*cos(a)+y*sin(a))*r
  return o+u+t*sz*z
 n=16;l=13;i=len(b.v)
 for j in range(l+1):
  for k in range(n):
   b.v.append(tuple(core(j/l,k*tau/n)))
   if j:
    s0=i+n*(j-1)+k;s1=i+n*(j-1)+(k+1)%n
    b.face((s0,s1,s1+n,s0+n),mat if k%6 else wm('枯梢'),True)
 b.face(range(i+n-1,i-1,-1),mat)
 b.face(range(i+n*l,i+n*l+n),mat)
 for j in range(439 if closed else 179):
  a=rr.random()*tau;t=rr.uniform(.042,.978);o0=core(t,a);normal=cos(a)*x+sin(a)*y
  v=(normal*.761+z*.82)*rr.uniform(.034,.078)*sz
  u=.0047*sz*(-sin(a)*x+cos(a)*y)
  b.poly([tuple(o0-u),tuple(o0+u),tuple(o0+v)],wm(rr.choice(['绒被','绒被','银毫'])))
def blossom(b,color,flex,wind,p,axis,length,opening,seed):
 rr=Random(seed);base=Vector(p);ang=rr.random()*tau
 x0,y0,u=basis(axis,ang)
 # Stigma column, spiralled pollen-bearing stamens and the short collar of the calyx.
 strand(b,[tuple(base+t*length*u)for t in (-.142,-.021,.089,.142,.34)],[length*t for t in (.032,.048,.084,.06,.027)],wm('萼片'),11)
 for j in range(21):
  a=j*2.399;t=.14+.219*j/21;v=x0*cos(a)+y0*sin(a)
  a0=base+t*length*u+length*(.057-.036*(j/21))*v
  b.sphere(*a0,.011*length,.014*length,.028*length,wm('花柱'if j<14 else '雌蕊'),7,5)
 for j in range(55):
  a=j*2.399;h=rr.uniform(.141,.238);v=cos(a)*x0+sin(a)*y0
  p1=base+.052*length*(v+u)
  p2=base+length*(h*u+rr.uniform(.093,.132)*v)
  b.tube(tuple(p1),tuple(p2),.0068*length,wm('花丝'),6)
  b.sphere(*p2,.0118*length,.0093*length,.034*length,wm('花粉'),7,5)
 # Three brownish scales at the foot of the bloom.
 for j in range(3):
  a=ang-.422+tau*j/3
  x,y,z=basis(axis,a)
  i=len(b.v)
  for t in [0.,.16,.51,.796,1.]:
   f=.057*sin(pi*(t**1.391))+.008
   for v in [-1,0,1]:
    b.v.append(tuple(base+length*(z*(.237*t-.116)+x*(.036+.061*t+.01*v*v)+y*(v*f))))
  for it in range(4):
   j0=i+it*3
   for k in [0,1]:b.face((j0+k,j0+k+3,j0+k+4,j0+k+1),wm('芽鳞'),True)
 for j in range(9):
  whorl=j//3
  # The nine lobes do not have identical openings.
  az=ang+tau*(j%3)/3+whorl*1.817+rr.uniform(-.129,.129)
  x,y,z=basis(axis,az)
  length0=length*rr.uniform(.933,1.103)*(1.-.034*whorl)
  sweep=opening*(1.-.277*whorl)*rr.uniform(.67,1.45)
  nw=17;nh=24
  tw=rr.uniform(-.242,.218)
  strength=rr.uniform(.831,1.073)
  phase=rr.uniform(0,tau);pink=rr.uniform(.697,1.03)
  root=base+length*((.076-.018*whorl)*x+.036*whorl*z)
  pos=root.copy();prev=0
  unit_color=np.array(srgb('fff6e9'))
  low_color=np.array(srgb('c94451'if j%2 else 'e98b81'))
  dur=[]
  for n in range(nh):
   # Dense sampling at the rim and where it meets the upright stalk.
   t=n/(nh-1);t=(1-cos(pi*t))*.5;mid0=(prev+t)*.5
   wave=.179*sin(2*pi*mid0)
   phi=(.102+.087*whorl+.429*sin(1.733*pi*mid0)+sweep*(.275+.971*mid0**1.77))*1.27
   phi-=whorl*.147
   side=tw*mid0
   rise=(x*cos(side)+y*sin(side))*sin(phi)+z*cos(phi)
   normal=(x*cos(side)+y*sin(side))*cos(phi)-z*sin(phi)
   cross=y*cos(side)-x*sin(side)
   pos+=(t-prev)*length0*rise;prev=t
   width=length0*(.0067+.273*sin(pi*t**1.209)**.628)*strength
   for k in range(nw):
    v=(k/(nw-1)-.5)*2.
    r=cross*(width*v)
    # Cupped edges and narrow radial ridges.
    ridge=.0173*cos(v*pi*7.52+.291*t)*sin(t*pi)**2
    curl=width*(.354*v*v+.074*sin(phase+v*3.31)*v*v+ridge)
    head=.0098*sin(v*8.273+phase+t*3.16)*t**5+.0337*tw*v*t
    edge=pos+r-curl*normal+head*length0*rise
    foot=max(.0,1.-t/(.519+.059*sin(4*v+phase)))
    wash=(.167+exp(-1.806*v*v))*(foot**1.711)*pink
    vein=(.0198+.0141*cos(8.873*v+.291*t))*sin(t*pi)
    rgb=unit_color*(1-wash-vein)+low_color*(wash+vein)
    dl=(.0024+.00243*(1.-t))*length0
    disp=(x*(.036+.013*sin(phase+3*v))+y*.014+z*(-.016))*(t*t*length)*strength
    gust=(x*.0143+y*.0217+z*.008*wave)*(t**1.76*length)*sin(phase+az)
    dur.append((edge,normal,dl,disp,gust,rgb))
  start=len(b.v);layer=nw*nh
  for side in [1.,-1.]:
   for pt,norm,d,disp,gust,rgb in dur:
    k=len(b.v)
    b.v.append(tuple(pt+(side*.5*d)*norm))
    color[k]=tuple(np.maximum(np.minimum(rgb,1.),0.))+(1.,)
    flex[k]=tuple(disp);wind[k]=tuple(gust)
  for k in range(nh-1):
   for i in range(nw-1):
    p=start+k*nw+i
    b.face((p,p+1,p+nw+1,p+nw),wm('花被'),True)
    p+=layer
    b.face((p,p+nw,p+nw+1,p+1),wm('花被'),True)
  edge=[*range(nw),*(i*nw+nw-1 for i in range(1,nh)),*range(layer-2,layer-nw-1,-1),*(i*nw for i in range(nh-2,0,-1))]
  for m0,m1 in zip(edge,edge[1:]+edge[:1]):
   j0=start+m0;j1=start+m1
   b.face((j0,j0+layer,j1+layer,j1),wm('花被'),True)
def sprig(q,group,tree):
 # The point at the lower right is the actual end bud of the L3 mesh.
 # Branch coordinates are relative to its terminal node, in millimetres.
 micro_palette()
 vx,vy,vz=tree.data['枝梢'];sx,sy,sz=tree.scale
 x,y=q.inv(*tree.location[:2]);x,y=move2(x,y,tree.rotation_euler.z-q.a,vx*sx,vy*sy)
 root=Vector((x,y,tree.location.z-q.z+sz*vz))
 print('ATTACHMENT',list(root),flush=True)
 b=Mesh();rr=Random(32431)
 colors={};flex={};wind={}
 def v(*p):return tuple(root+.001*Vector(p))
 def stem(ps,rs,high=False):
  pts=[]
  for j in range(len(ps)):
   u=ps[max(0,j-1)];x=ps[j];y=ps[min(len(ps)-1,j+1)]
   if j==0 or j==len(ps)-1:pts.append(x);continue
   pts.extend([mid(u,x,.756),x,mid(x,y,.253)])
   c=v(*x)
   a=Vector(y)-Vector(u);a.normalize()
   b.tube(c,tuple(Vector(c)+a*.004),rs[j]*.00131,wm('节痕'),11,.00119*rs[j])
  pts0=[v(*p) for p in pts]
  radius=list(np.interp(np.linspace(0,1,len(pts)),np.linspace(0,1,len(rs)),rs)*.001)
  strand(b,pts0,radius,wm('幼枝皮'if high else '细枝褐'),11)
  return pts0[-1]
 a=stem([(0,0,-2),(-21,-14,4),(-83,-42,18),(-128,-79,32),(-176,-92,79),(-197,-98,113),(-218,-111,175)],[5.03,5.78,6.12,5.71,4.792,4.32,4.11])
 branch=stem([(-128,-79,32),(-167,-106,39),(-195,-158,51),(-237,-188,59),(-289,-214,42),(-319,-258,51),(-340,-279,78)],[4.7,4.5,4.1,4.16,3.84,3.49,3.16],True)
 d0=stem([(-237,-188,59),(-267,-219,96),(-279,-222,120),(-298,-221,143)],[3.4,3.39,2.89,2.96])
 d1=stem([(-176,-92,79),(-214,-81,134),(-251,-92,149),(-274,-111,163)],[3.1,2.36,1.673,1.52])
 d2=stem([(-83,-42,18),(-113,-20,-6),(-148,17,-8),(-167,22,1)],[2.58,2.21,1.841,1.617])
 d3=stem([(-21,-14,4),(-38,-18,54),(-73,-23,98),(-93,-21,136),(-122,-8,182),(-142,-13,198),(-147,-21,236)],[4.384,3.9,3.671,3.397,3.26,2.37,2.25])
 for p,axis,d,closed in [(d0,(-.739,.16,.67),.048,True),(d1,(-.325,-.064,.814),.038,False),(d2,(-.021,-.331,1),.036,False)]:
  cottonbud(b,p,axis,d,rr,closed)
 ob=q.put(b,'玉兰 · 节痕、芽鳞与绒毛',group)
 switch(ob,'spring',True,'spring')
 rec.take('在实际枝梢处分出带节痕的花枝，包覆芽鳞与绒毛',5)
 b=Mesh()
 for j,(p,axis,length,op)in enumerate([(a,(-.371,.213,.791),.145,.679),(branch,(-.627,-.371,.718),.125,.922),(d3,(.28,-.276,.968),.115,.267),(tuple(root),(.413,-.091,.911),.154,.525)]):
  blossom(b,colors,flex,wind,p,axis,length,op,717+j*347)
 o=q.put(b,'玉兰 · 花被片、花药与花柱',group,info={'物候':'四月 · 玉兰花期','几何':'三轮花被片，红晕、纵脉、卷边、微风相位','参考':'https://dutdice.dlut.edu.cn/info/1406/11143.htm'})
 switch(o,'spring',True,'spring')
 me=o.data;n=len(me.vertices);assert len(b.v)==n
 a=me.color_attributes.new('花脉渐色','FLOAT_COLOR','POINT')
 ids=np.array(list(colors),dtype=int)
 rgb=np.ones((n,4),dtype='f')
 rgb[ids]=np.asarray(list(colors.values()))
 a.data.foreach_set('color',rgb.ravel())
 rec.take('造出三轮厚薄不一的曲面花被片，花心加密花丝与花粉',7)
 base=o.shape_key_add(name='静风',from_mix=False)
 for j,(label,delta) in enumerate([('枝尖微风',flex),('花瓣轻颤',wind)]):
  k=o.shape_key_add(name=label,from_mix=False)
  v=np.array(b.v,dtype='f');v[ids]+=np.asarray(list(delta.values()),dtype='f')
  k.data.foreach_set('co',v.ravel())
  k.slider_min=-1.;k.slider_max=1.
  for u in range(61):
   a0=tau*u/60
   k.value=(.44*sin(4*a0)+.26*sin(6*a0)+.242*sin(9*a0)) if j==0 else .42*sin(7*a0)+.251*sin(13*a0)+.22*sin(16*a0)
   k.keyframe_insert(data_path='value',frame=1+u*6)
  k.value=0
 action(me.shape_keys,'二馆 · 玉兰花梢轻动','BEZIER',True)
 rec.take('花瓣基部固定，只让梢端随微风略微偏转',7,True,True)

