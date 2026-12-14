"""Outdoor reading furniture, Xiuqi Road. Local X runs along the slats.
All dimensions are photo estimates in metres. Furniture sections stay editable.
"""
from kernel import *
from craft import place
from botany import Variants,strand
from scipy.interpolate import PchipInterpolator, CubicSpline
url='https://news.dlut.edu.cn/info/1292/119294.htm'
specs={'参考':url,'尺寸依据':'由照片中成人坐高和道砖宽度估算。侧面开缝、木条和压条均为几何。'}
tag= '07 · 教学科研/修齐路 · 玉兰与书韵'
def finishes():
 if '翻页 · 乳白面漆' in mats:return
 for key,c,r,me,scl in [('翻页 · 乳白面漆','e8e6d7',.351,.296,67.),('翻页 · 深面压条','24302f',.278,.747,23.3),('翻页 · 内架','4d5252',.489,.481,58),('翻页 · 不锈钢','b6b7ad',.193,.875,174),('翻页 · 封边棕','855137',.451,.117,74.1),('卡座 · 铁黑','202328',.286,.583,73),('卡座 · 磨砂黑','292b29',.384,.436,123)]:
  material(key,c,r,me,0,.067,scl,.00028)
 # Plank coordinates stay local to the asset, even after instancing. The fine
 # bands and slower wavy grain run along X on both the seat and the seat-back.
 for j,c in enumerate(['b77c45','ae6a34','aa6d32','bd8449','9e602e','b47237','aa703e','bb7a3f']):
  m=material('翻页 · 木蜡'+str(j),c,.442,.007)
  nt=m.node_tree;n=nt.nodes;wire=nt.links.new
  p=n.get('Principled BSDF')
  p.inputs['Coat Weight'].default_value=.218;p.inputs['Coat Roughness'].default_value=.278
  tc=n.new('ShaderNodeTexCoord');tc.location=(-1427,119)
  add=n.new('ShaderNodeVectorMath');add.operation='ADD';add.inputs[1].default_value=(j*71.713,j*83.913,j*47.336);add.location=(-1236,86)
  wire(tc.outputs['Object'],add.inputs[0])
  layers=[]
  for i,k in enumerate(((1.712,29.6,39.1),(8.356,623.,431.))):
   sc=n.new('ShaderNodeVectorMath');sc.operation='MULTIPLY';sc.inputs[1].default_value=k;sc.location=(-1015,184-345*i)
   wire(add.outputs[0],sc.inputs[0])
   z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=1.;z.inputs['Distortion'].default_value=.447;z.inputs['Detail'].default_value=4.25-i;z.location=(-778,189-342*i)
   wire(sc.outputs[0],z.inputs[0]);layers.append(z)
  grad=n.new('ShaderNodeMixRGB');grad.inputs[0].default_value=.41;grad.location=(-546,92);grad.blend_type='MIX'
  for i,sh in enumerate(layers):wire(sh.outputs[0],grad.inputs[i+1])
  col=n.new('ShaderNodeValToRGB');col.location=(-304,233);wire(grad.outputs[0],col.inputs[0])
  colors=col.color_ramp
  for i,(v,fac) in enumerate([(.278,.368),(.693,1.47),(.456,.862),(.497,1.12),(.523,.814),(.581,1.252)]):
   a=colors.elements[i] if i<2 else colors.elements.new(v);a.position=v
   a.color=tuple(f*fac for f in srgb(c))+(1.,)
  wire(col.outputs[0],p.inputs['Base Color'])
  rough=n.new('ShaderNodeBump');rough.location=(-264,-176);rough.inputs['Distance'].default_value=.00099;rough.inputs['Strength'].default_value=.313
  wire(layers[1].outputs[0],rough.inputs['Height']);wire(rough.outputs[0],p.inputs['Normal'])
WHITE='翻页 · 乳白面漆'
DARK='翻页 · 深面压条'
FRAME='翻页 · 内架'
AL='翻页 · 不锈钢'
BR='翻页 · 封边棕'
BLACK='卡座 · 铁黑'
DULL='卡座 · 磨砂黑'
half=1.176
def curve_frame(ctrl,n=64):
 # Local parameter is approximated by arclength, then sampled uniformly.
 a=np.asarray(ctrl,dtype=float)
 d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a,axis=0),axis=1))]
 cs=CubicSpline(d,a,bc_type='natural')
 return cs(np.linspace(0,d[-1],n+1))
def pages(p,q,r,s,*x,n=19):
 return [tuple(v)for v in curve_frame([p,q,r,s,*x],n)]
def slot(ctrl,width=.008):
 a=curve_frame(ctrl,31)
 d=np.gradient(a,axis=0)
 n=np.column_stack([-d[:,1],d[:,0]])/np.linalg.norm(d,axis=1)[:,None]
 # The cut tapers to a point, with a narrow radiused end towards the bottom.
 w=width*.5*(.076+.924*np.sin(np.linspace(.006,pi-.017,len(a)))**.611)
 return Polygon(np.vstack([a+n*w[:,None],(a-n*w[:,None])[::-1]]))
def side(b,pg,x,thick,clr):
 st=len(b.v)
 b.extrude(pg,x,thick,clr)
 b.v[st:]=[(x0,y,z)for y,z,x0 in b.v[st:]]
def designcurve():
 return curve_frame([(-.624,.444),(-.497,.423),(-.327,.411),(-.219,.42),(-.105,.468),(-.024,.553),(.054,.691),(.128,.873),(.214,1.063),(.313,1.263)],19)
def profiles():
 shape=designcurve()
 edge=LineString(shape)
 # Seat wood finishes flush with the top of the cheeks. The steel lip is
 # recessed by the thickness of a slat. Feet are independent under the spine.
 outer=edge.offset_curve(-.039,quad_segs=3)
 low=[*pages((.460,1.191),(.361,.868),(.325,.549),(.372,.258),(.476,.019),n=38),(.471,.006),(.227,.006),
    *pages((.212,.021),(.154,.113),(.117,.258),(.107,.385),n=12),
    *pages((.105,.379),(.061,.272),(-.053,.122),(-.143,.014),n=13),(-.164,.005),(-.278,.005),
    *pages((-.313,.021),(-.422,.089),(-.527,.225),tuple(outer.coords[0]),n=19)]
 pg=Polygon(list(outer.coords)+low).buffer(0.)
 holes=[]
 # These are cutouts, visible from both sides of the bench.
 for ctl in [[(-.471,.309),(-.32,.339),(-.202,.376)],
             [(-.421,.176),(-.276,.257),(-.153,.351)],
             [(-.361,.092),(-.202,.21),(-.101,.348)],
             [(-.277,.054),(-.185,.135),(-.047,.32)],
             [(-.17,.043),(-.072,.18),(.03,.368)],
             [(-.095,.415),(.073,.611),(.202,.897),(.33,1.189)],
             [(.124,.51),(.219,.73),(.307,.982),(.386,1.175)],
             [(.249,.058),(.191,.242),(.201,.445),(.242,.639)],
             [(.325,.044),(.27,.201),(.258,.399),(.283,.741)],
             [(.395,.047),(.321,.224),(.293,.422),(.303,.606)]]:
  holes.append(slot(ctl,.0061))
 raw=pg-unary_union(holes)
 assert raw.is_valid and raw.geom_type=='Polygon' and len(raw.interiors)>=7,(len(raw.interiors),raw.geom_type)
 return raw
def book_base(b,r,k):
 finishes()
 pg=profiles()
 for sg in (-1,1):
  x=sg*(half-.037)
  side(b,pg,x-.043,.086,WHITE)
  for y,d in [(-.217,.152),(.346,.245)]:
   b.block(x,y,-.009,.104,d,.019,FRAME)
   for j in (-1,1):
    b.cyl(x-sg*.062,y+.263*d*j,.009,.018,.008,AL,16)
    b.cyl(x-sg*.062,y+.263*d*j,.016,.012,.01,DARK,6)
 for y,z,w,d in [(-.458,.309,.053,.071),(-.163,.272,.083,.087),(.138,.547,.064,.069),(.324,1.083,.059,.077)]:
  b.block(0,y,z,half*2-.105,w,d,FRAME)
 for x in (-.721,.0,.721):
  shape=LineString(designcurve())
  p=Polygon(list(shape.offset_curve(-.038).coords)+list(shape.offset_curve(-.115).coords)[::-1])
  side(b,p.buffer(0.),x-.014,.028,FRAME)
  for y,z,v in [(-.458,.309,.348),(-.161,.272,.363),(.138,.547,.621),(.324,1.083,1.12)]:
   b.block(x,y,z,.029,.044,v-z,FRAME)
def timber(b,r,k):
 finishes()
 shape=designcurve()
 for i,(p,q)in enumerate(zip(shape,shape[1:])):
  u=(q-p)/np.linalg.norm(q-p)
  t=np.array((-u[1],u[0]));center=(p+q)*.5
  length=np.linalg.norm(q-p)-.006
  h=.044
  mat='翻页 · 木蜡'+str(r.choice([0,1,2,2,3,4,5,6,7]))
  # Small bevel all around each board, independently. X stays the grain axis.
  sec=box(-length/2+.0039,-h+.0044,length/2-.0039,-.0044).buffer(.004,quad_segs=2)
  points=np.array(sec.exterior.coords)
  prof=Polygon(center+points[:,0,None]*u+points[:,1,None]*t)
  side(b,prof,-half-.015,half*2+.03,mat)
  for sg in (-1,1):
   side(b,prof,sg*(half+.01586)-.000925,.00185,BR)
   y,z=center-.00089*t
   x=sg*(half-.039)
   for off,rad,m in [(-.002,.00736,FRAME),(-.0008,.00533,AL)]:
    a=(x,*(center+off*t));c=(x,*(center+(off+.00229)*t))
    b.tube(a,c,rad,m,12)
   b.tube((x,*(center+.00114*t)),(x,*(center+.00161*t)),.00269,DARK,6)
 p=shape[-1]
 cap=Polygon(pages((.273,1.258),(.294,1.298),(.351,1.302),(.423,1.269),(.465,1.224),(.464,1.173),n=28))
 side(b,cap,-half-.02,2*half+.04,DARK)
def book(b,r,k):
 book_base(b,r,k);timber(b,r,k)
def stools(b,r,k):
 finishes()
 # Solid slender steel legs, cross brace, curved waist on a round stool.
 b.cyl(.0,.0,.734,.202,.029,BLACK,48)
 b.cyl(.0,.0,.762,.196,.008,DULL,48,.194)
 b.cyl(.0,.0,.716,.172,.022,BLACK,36)
 for x in [-.129,.129]:
  for y in [-.121,.121]:
   b.tube((x*1.143,y*1.103,.011),(x*.91,y*.91,.734),.0111,BLACK,10,.014)
   b.cyl(x*1.143,y*1.103,-.004,.015,.023,'rubber',12,.014)
  b.beam((x*1.073,-.123,.244),(x*1.073,.123,.244),.017,BLACK,.018)
 for y in (-.126,.126):b.beam((-.139,y,.244),(.139,y,.244),.018,BLACK,.019)
 for x in (-.119,.119):
  strand(b,[(x,.114,.694),(x,.176,.718),(x,.186,.831),(x,.193,.936),(x,.204,.983)],[.014,.014,.012,.011,.011],BLACK,9)
 w=np.linspace(-.194,.194,22)
 pts=[]
 for x in w:
  y=.209-1.116*x*x
  d=.035+.047*(abs(x)/.2)**1.6
  z=.995-.006*sin(9.*x)
  pts.append([(x,y-.012,z-d),(x,y+.012,z-d),(x,y+.012,z+d),(x,y-.012,z+d)])
 st=len(b.v);b.v.extend([v for row in pts for v in row])
 for i in range(len(w)-1):
  for j in range(4):
   a=st+4*i+j;c=st+4*i+(j+1)%4
   b.face((a,c,c+4,a+4),DULL,True)
 b.face((st+3,st+2,st+1,st),DULL);b.face(range(len(b.v)-4,len(b.v)),DULL)
def cafe(b,r,k):
 finishes()
 b.cyl(.0,.0,.0,.154,.016,BLACK,32,.137)
 for i in range(4):
  a=.7854+i*pi/2
  b.cyl(.111*cos(a),.111*sin(a),.014,.012,.021,DULL,6)
 b.cyl(.0,.0,.015,.049,.058,BLACK,26,.039)
 b.cyl(.0,.0,.061,.03,.979,BLACK,20,.029)
 b.cyl(.0,.0,.98,.103,.039,BLACK,30,.173)
 b.cyl(.0,.0,1.007,.314,.033,BLACK,48)
 b.cyl(.0,.0,1.039,.308,.008,DULL,48,.306)
def proof():
 b=Mesh();b.block(.0,.0,-.25,20.,20.,.25,'stone');b.emit('砂岩',tag)
 rec.chapter('修齐路 · 座椅样件','BENCH',(.0,.0,.572),3.72,19,-28)
 b=Mesh();book_base(b,Random(203),0);b.emit('书页',tag,bevel=.0026);rec.take('曲线取形，裁出书页间隙')
 b=Mesh();timber(b,Random(203),0);b.emit('座椅',tag);rec.take('铺19道防腐木面板')
 t=Variants('高脚桌',tag,1,cafe);h=Variants('高脚椅',tag,1,stools)
 t.put((-3.,-2.,0),.1)
 h.put((-3.67,-2.,0),pi/2)
 h.put((-2.36,-2.,0),-pi/2)
 rec.take('临湖休憩高桌')

