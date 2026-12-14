"""South bank at Lingshui Lake. The stone is a closed mesh with a continuous
back, a flat face and genuine engraved recesses. The ink sits below the rim.
Drawn from https://www.dlut.edu.cn/index/qmtjz/302.htm and the homepage detail.
"""
from lakeside import *
from botany import blade,epiphyte,strand,Variants
from shapely.wkt import loads as readwkt
from paving import tessellate
import meadow,soil,understory,arbor
from masonry import solid_xz
Q=Frame(namebase[0],namebase[1],walkz+.009,namebase[2])
Mpos=(4.318,-.554)
M=Frame(*Q.xyz(*Mpos),.688)
facey=-.409
rough='湖石 · 斜纹石英'
red='湖石 · 朱漆'
dark='湖石 · 刻痕'
mg=POND+'/湖名石'
raw=json.loads(Path('build/lake_letters.json').read_text())
def inkplates():
 # The left sides of the four dots and the large right stroke are separate islands.
 inks=[]
 for i,(ch,siz,z,x)in enumerate([('凌',.517,1.762,.046),('水',.443,1.129,.012),('湖',.516,.566,-.009)]):
  data=readwkt(raw[i]);l,d,r,t=data.bounds
  ink=scale(translate(data,-(l+r)/2,-(d+t)/2),siz/(r-l),siz/(r-l),origin=(0,0))
  ink=ink.buffer(.0034,quad_segs=3).buffer(-.0032,quad_segs=3).simplify(.00045)
  inks.append((ch,translate(ink,x,z)))
 return inks

def jasper():
 enamel=material(red,'98081b',.418,.129,0,.167,31.873,.00087)
 enamel.node_tree.nodes.get('Principled BSDF').inputs['Specular IOR Level'].default_value=.137
 material(dark,'792115',.65,.017,0,.093,21.625,.00092)
 m=material(rough,'b78050',.66,.014)
 m['方位']='正立面呈左上至右下的锈色条带，有破碎灰斑及稀疏乳白矿脉。'
 n=m.node_tree.nodes;wire=m.node_tree.links.new;p=n.get('Principled BSDF');p.location=(1291,283)
 n.get('Material Output').location=(1673,317)
 def get(typ,x,y,nm):
  a=n.new('ShaderNode'+typ);a.location=(x,y);a.label=nm;a.name=nm;return a
 def noise(u,x,y,f,det,dist,name,rough=.562):
  no=get('TexNoise',x,y,name)
  for key,val in [('Scale',f),('Detail',det),('Distortion',dist),('Roughness',rough)]:no.inputs[key].default_value=val
  wire(u,no.inputs[0]);return no.outputs['Fac'],no.outputs['Color']
 def colour(u,x,y,ls,name):
  a=get('ValToRGB',x,y,name);c=a.color_ramp
  c.elements[0].position=0;c.elements[1].position=1
  for i,(v,cl)in enumerate(ls):
   elem=c.elements[i] if i<2 else c.elements.new(v)
   elem.position=v;elem.color=(*srgb(cl),1)
  wire(u,a.inputs['Fac']);return a.outputs['Color']
 def vop(u,x,y,op,operand,name):
  a=get('VectorMath',x,y,name);a.operation=op;wire(u,a.inputs[0])
  if isinstance(operand,tuple):a.inputs[1].default_value=operand
  else:wire(operand,a.inputs[1])
  return a.outputs[0]
 def blend(u,x,y,op,val,v,name):
  a=get('MixRGB',x,y,name);a.blend_type=op;wire(u,a.inputs[1])
  if type(val)==float:a.inputs[0].default_value=val
  else:wire(val,a.inputs[0])
  if type(v)==str:a.inputs[2].default_value=(*srgb(v),1)
  else:wire(v,a.inputs[2])
  return a.outputs[0]
 tc=get('TexCoord',-1971,330,'米制局部坐标')
 mp=get('Mapping',-1732,379,'斜劈地层走向');mp.inputs['Rotation'].default_value[1]=.628
 wire(tc.outputs['Object'],mp.inputs[0]);root=mp.outputs[0]
 # A low-amplitude warp of the bedding coordinate breaks the strata up.
 _,warp=noise(root,-1500,27,2.611,5.12,.379,'裂隙扰动',.611)
 warp=vop(warp,-1270,18,'MULTIPLY',(.183,.084,.374),'横向错动量')
 co=vop(root,-1020,408,'ADD',warp,'交错条带')
 c1=vop(co,-805,808,'MULTIPLY',(3.923,1.125,.794),'母岩')
 c2=vop(co,-805,353,'MULTIPLY',(17.76,1.716,1.454),'沉积层')
 c3=vop(co,-804,-75,'MULTIPLY',(1.815,1.274,2.49),'乳白裂脉')
 c4=vop(co,-805,-509,'MULTIPLY',(1.931,.935,.613),'斜纹肌理')
 f1,_=noise(c1,-583,820,1.068,5.33,.202,'褐铁矿与灰斑')
 f2,_=noise(c2,-583,393,1.418,5.552,.162,'横向细矿纹')
 f3,_=noise(c3,-580,-72,.923,3.17,.347,'支脉')
 f4,_=noise(c4,-579,-489,57.127,4.479,.511,'细小结晶')
 base=colour(f1,-351,820,[(.182,'836044'),(.31,'c58d50'),(.424,'c39455'),(.452,'ad7442'),(.465,'885135'),(.508,'af6f40'),(.553,'a96e44'),(.573,'827761'),(.64,'737468'),(.756,'574f41')],'金褐岩与青灰斑')
 streak=colour(f2,-351,430,[(.23,'e9b765'),(.353,'f2c476'),(.443,'fddf9e'),(.473,'c3a282'),(.504,'f8dfb2'),(.547,'d1b393'),(.57,'82513a'),(.587,'785641'),(.59,'a99277'),(.688,'d4bda6'),(.771,'93633f')],'细石英条带')
 vein=colour(f3,-350,-5,[(.21,'040404'),(.333,'121212'),(.337,'bfbfbf'),(.339,'b1b1b1'),(.341,'818181'),(.343,'111111'),(.352,'000000'),(.73,'000000')],'矿物脉宽')
 tiny=colour(f4,-351,-410,[(.18,'856041'),(.36,'ba9269'),(.57,'ebd8b2'),(.616,'f6d9ac'),(.659,'f0e8df'),(.83,'b3a094')],'颗粒')
 col=blend(base,22,672,'MULTIPLY',.391,streak,'沉积层混合')
 col=blend(col,248,566,'MIX',vein,'fae8ce','乳色石英')
 col=blend(col,473,522,'MULTIPLY',.51,tiny,'粗糙晶面')
 # Pale broken seams, reddish deposits and grey patches, prominent in raking light.
 shale,_=noise(co,-1394,-841,1.971,4.56,.184,'灰岩残块',.652)
 chert,_=noise(c1,-1147,-1315,2.307,3.828,.112,'斜向断裂层',.594)
 mineral=colour(shale,-866,-838,[(.212,'060606'),(.364,'0c0c0c'),(.395,'272727'),(.48,'050505'),(.542,'0f0f0f'),(.573,'777777'),(.61,'c5c5c5'),(.674,'e8e8e8')],'灰斑边缘')
 streaks=colour(chert,-873,-1233,[(.2,'000000'),(.376,'000000'),(.379,'676767'),(.385,'d1d1d1'),(.387,'000000'),(.50,'000000'),(.61,'000000'),(.613,'848484'),(.617,'828282'),(.622,'010101')],'块石断口')
 chinks=colour(f3,-898,-1591,[(.334,'000000'),(.416,'000000'),(.419,'858585'),(.4205,'969696'),(.426,'040404'),(.527,'000000')],'细长白色支脉')
 col=blend(col,-469,-881,'MIX',mineral,'655c51','灰斑叠压')
 col=blend(col,-184,-930,'MULTIPLY',streaks,'35251d','次生裂隙')
 col=blend(col,108,-920,'MIX',chinks,'eedfc9','游离石英脉')
 wire(col,p.inputs['Base Color'])
 # Microfacets diminish as they leave the focal plane; no 2-D decal.
 normal=None
 for i,(u,v,amp,dist)in enumerate([(f1,'片岩起伏',.398,.019),(f2,'石理',.352,.0074),(f4,'细粒',.474,.00236)]):
  a=get('Bump',134+334*i,-14-117*i,v);wire(u,a.inputs['Height'])
  a.inputs['Distance'].default_value=dist;a.inputs['Strength'].default_value=amp
  if normal:wire(normal,a.inputs['Normal'])
  normal=a.outputs['Normal']
 wire(normal,p.inputs['Normal'])
 a=get('MapRange',808,442,'干燥和风化地段')
 a.inputs[3].default_value=.394;a.inputs[4].default_value=.872
 wire(f4,a.inputs[0]);wire(a.outputs[0],p.inputs['Roughness'])
def surface(b,ink):
 # Width at left and right, radii of the rounded flanks, depth variation,
 # and centre of each slice. Top is slightly higher at the left edge.
 sec=[(-.233,-.762,.773,.497),(-.014,-.777,.789,.522),(.127,-.764,.799,.548),
  (.267,-.757,.77,.536),(.438,-.739,.737,.556),(.609,-.754,.713,.545),
  (.721,-.781,.696,.531),(.854,-.78,.684,.509),(.972,-.738,.674,.526),
  (1.115,-.708,.683,.535),(1.252,-.693,.663,.501),(1.491,-.667,.641,.504),
  (1.693,-.594,.632,.51),(1.828,-.543,.611,.502),(1.973,-.522,.557,.477),
  (2.117,-.467,.492,.42),(2.242,-.409,.421,.369),(2.372,-.277,.276,.297),
  (2.435,-.202,.172,.242),(2.485,-.121,.071,.139),(2.508,-.048,-.011,.052)]
 rr=Random(766822);left=[];right=[];layers=[]
 # Sections run counterclockwise from the right front corner to the left.
 for j,(z,l,r,d)in enumerate(sec):
  c=.5*(l+r);w=.5*(r-l)
  yf=facey+max(0,z-2.117)**1.73*1.59
  back=max(yf+.036,d)
  a=(.781+rr.uniform(-.018,.041))*w
  e=(.781+rr.uniform(-.038,.009))*w
  if j<=15:a=max(a,.328);e=max(e,.35)
  x1=c-e;x2=c+a
  if j<=15:left.append((x1,z));right.append((x2,z))
  profile=[(x2,0),(c+a*.36+w*.551,.013),(c+.937*w,.061),(c+.984*w,.149),
   (c+1.003*w,.327),(c+.959*w,.535),(c+.82*w,.743),(c+.563*w,.906),
   (c+.356*w,.962),(c+.032*w,1.),(c-.31*w,.956),(c-.58*w,.91),
   (c-.819*w,.811),(c-.959*w,.652),(c-.996*w,.431),(c-.98*w,.226),
   (c-.954*w,.135),(c-.898*w,.067),(c-e*.66-w*.32,.017),(x1,0)]
  start=len(b.v);layers.append(start)
  for k,(x,u)in enumerate(profile):
   weight=max(0,min(1,1.43*w))
   if k and k<len(profile)-1:
    x+=rr.uniform(-.023,.023)*weight;u+=rr.uniform(-.015,.015)*weight
    zz=z+rr.uniform(-.027,.028)*weight
   else:zz=z
   b.v.append((x,yf+(back-yf)*u,zz))
  n=len(profile)
  if not j:b.face(range(n-1,-1,-1),rough,False)
  else:
   for k in range(n if j>15 else n-1):
    u=start-n+k;v=start-n+(k+1)%n
    if k%3!=(j%3):b.face((u,v,v+n,u+n),rough,True)
    else:b.face((u,v,v+n),rough,True);b.face((u,v+n,u+n),rough,True)
 b.face(range(start,start+n),rough,True)
 # Triangulate a perforated plane and weld it to the surrounding shell.
 pg=Polygon(right+left[::-1])
 assert pg.contains(ink.buffer(.014))
 cache={tuple(np.round(a,6)):j for j,a in enumerate(b.v)}
 def new(x,y,z):
  key=tuple(np.round((x,y,z),6))
  if key in cache:return cache[key]
  cache[key]=len(b.v);b.v.append((x,y,z));return len(b.v)-1
 def panel(g,y,mat):
  for pp in parts(g):
   v,q=tri(pp)
   idx=[new(x,y,z)for x,z in v]
   for t in q:b.face([idx[j] for j in t],mat)
 panel(pg-ink,facey,rough)
 deep=.0094
 panel(ink,facey+deep,dark)
 for pg0 in parts(ink):
  pp=orient(pg0,1.)
  for ring in [pp.exterior,*pp.interiors]:
   v=list(ring.coords)
   for (x,z),(a,h)in zip(v,v[1:]):
    b.face((new(x,facey,z),new(a,facey,h),new(a,facey+deep,h),new(x,facey+deep,z)),dark)
 # A geometric boundary check also catches missing islands of the calligraphy.
 from collections import Counter
 closed=Counter(tuple(sorted((u,v)))for f in b.f for u,v in zip(f,f[1:]+f[:1]))
 wrongly=[k for k,n0 in closed.items()if n0!=2]
 print('MONOLITH',len(b.v),len(b.f),'seams',len(wrongly),flush=True)
 assert len(wrongly)==0
def lakestone():
 jasper()
 rec.chapter('湖名石','LAKE INSCRIPTION',M.xyz(.192,.27,1.073),6.476,19,-42,54,6,.58)
 plaza()
 b=Mesh()
 b.block(0,0,-.623,1.919,1.221,.424,'greystone')
 M.put(b,'湖名石 · 埋入式底座',mg,info={'备注':'基础尺寸为视觉建模假设。'})
 inks=inkplates();cut=unary_union([pg for ch,pg in inks])
 b=Mesh()
 surface(b,cut)
 ob=M.put(b,'湖名石 · 斜纹原石与阴刻',mg,info={'依据':'https://www.dlut.edu.cn/index/qmtjz/302.htm','阴刻深度 mm':9.4,'岩性说明':'据照片推定外观，材质程序模拟。'})
 # Blend the planed surface into the shoulder; keep the cut faces sharp.
 me=ob.data
 for pc in me.polygons:
  if pc.material_index==0:pc.use_smooth=True
 me.update()
 vectors=[]
 for pc in me.polygons:
  for j in pc.loop_indices:
   v=me.vertices[me.loops[j].vertex_index]
   if pc.material_index!=0:vectors.append(tuple(pc.normal))
   elif abs(v.co.y-facey)<1.e-5:vectors.append((0.,-1.,0.))
   else:vectors.append(tuple(v.normal))
 me.normals_split_custom_set(vectors);me.update()
 rec.take('以二十一道不对称截面塑造原石，在整石正面凿出题字',9)
 for j,(ch,ink)in enumerate(inks):
  b=Mesh();solid_xz(b,ink.buffer(-.000385),facey+.00635,.00304,red)
  M.put(b,'湖名石 · '+ch,mg,info={'笔画依据':'公开湖名石照片提取红字轮廓','填色深度 mm':6.35})
  rec.take('给阴刻“'+ch+'”的笔画填入朱漆',6,j==2,j==2)
 gardens()

def plaza():
 kerb='湖石 · 灰米压边'
 material(kerb,'b7af9c',.67,.029,0,.213,28.37,.0016)
 material('湖石 · 湿灰缝','766d5f',.93,.0,0,.253,48.25,.0017)
 for i,c in enumerate('c9b895 b09e84 c6b49b bda88a c8b495 b4aa95 b9a491 c0af96 cdbd9f bfb09b bfad8a'.split()):
  material('湖石 · 小方砖'+str(i),c,.731,.015,0,.38,29.72,.0027)
 field=namelocal(nameterrace)
 # Leave the bottom of the stone in a dedicated footing, instead of
 # intersecting the finished tile course. Cut a narrow reveal in the grout.
 foot=affinity.rotate(Polygon([(-.621,-.413),(.623,-.413),(.708,-.379),(.777,-.242),(.808,-.075),(.785,.091),(.65,.331),(.38,.455),(.0,.544),(-.45,.461),(-.676,.309),(-.772,-.012),(-.741,-.275)]),M.a-Q.a,(0,0),use_radians=True)
 foot=translate(foot,*Mpos)
 fieldf=field.buffer(-.101,join_style='mitre')
 b=Mesh();b.extrude(field-foot.buffer(.041),-.32,.306,'stone','湖石 · 湿灰缝')
 b.extrude(foot.buffer(.067),-.212,.204,'湖石 · 湿灰缝')
 ln=field.exterior
 # Follow the curve in individual radial cuts, retaining actual gaps.
 if not ln.is_ccw:ln=LineString(list(ln.coords)[::-1])
 num=round(ln.length/.471);span=ln.length/num
 for k in range(num):
  x,a=k*span+.003,(k+1)*span-.003
  yy=[x,(x+a)*.5,a]
  pp=Polygon([offset(ln,u,-.001)for u in yy]+[offset(ln,u,.106)for u in yy[::-1]])
  thinplate(b,pp.buffer(0),.0003,.193,kerb)
 Q.put(b,'合影区 · 弧形压边和石材垫层',mg,info={'铺装面积 ㎡':round(field.area,2),'沿边石块':num})
 rec.take('沿跑道围合的弧线砌沉边，留出题名石基础',7)
 b=Mesh();n0=count['paver']+count['paver_cut']
 spec=['湖石 · 小方砖'+str(i)for i in range(11)]
 tessellate(b,fieldf-foot.buffer(.027),0,.1114,.1114,spec,a=.3197,detail=2,base=False,pitch=.0044,seed=766,thick=.064)
 n1=count['paver']+count['paver_cut']-n0
 Q.put(b,'合影区 · 浅色小方砖',mg,info={'估算拼缝模数 mm':111.4,'独立砖数':n1,'参考':'https://chemeng.dlut.edu.cn/info/1146/16283.htm'})
 print('SETTS',n1,num,round(field.area,2),flush=True)
 rec.take('裁切浅暖色方砖，逐块倒角，给石间留出勾缝',7)


def gardens():
 from shores import rock
 import littoral
 rr=Random(74779)
 rec.chapter('湖边花境','BEDS AT THE WATER',Q.xyz(5.77,1.061,.039),4.986,22,-48,54,5,.39)
 # Shield the roots from water scour. Large stones are partly buried, with 
 # smaller chips at the edge. The ground height is the actual TIN, not Z grid.
 b=Mesh();shore=namelocal(lake)
 for j in range(68):
  t=rr.uniform(-.47,14.44)
  p=nearest_points(shore.boundary,Point(t,2.19))[0]
  d=rr.uniform(-.11,.79);x,y=Q.xy(p.x,p.y-d)
  if nameterrace.distance(Point(x,y))<.563:continue
  sz=rr.uniform(.146,.538)
  if .8<t<2.72 or 5.18<t<9.33:sz*=.57
  rock(b,x,y,soil.floor(x,y)-.035,sz,sz*rr.uniform(.43,.979),sz*rr.uniform(.547,.961),rr,rr.choice(['buff','sandblock','stonebrick','rock_l','rock_s']))
 for j in range(159):
  t=rr.uniform(-2.2,15.4)
  p=nearest_points(shore.boundary,Point(t,2.48))[0]
  x,y=Q.xy(p.x+rr.uniform(-.22,.35),p.y-rr.uniform(-.154,.534))
  s=rr.uniform(.023,.137)
  rock(b,x,y,soil.floor(x,y)-.01,s,s*.71,s*.62,rr)
 b.emit('湖石 · 临水块石和砂砾',mg,origin=Q.xyz(3.88,1.964,-.36))
 rec.take('用大小不一的岸石压住湖边土坡的坡脚',6)
 flowers=Variants('低花境 · 红花',mg+'/临水花境',6,littoral.begonia,3382)
 grass=Variants('水缘 · 细叶莎草',mg+'/临水花境',5,littoral.fronds,186711)
 # Follow the edge of the fan with two patches of scarlet flowers.
 margin=nameterrace.buffer(1.354).difference(nameterrace.buffer(.198))&namegreen
 pts=namelocal(margin)
 for k,(start,end,s0)in enumerate([(-2.54,-1.27,1.048),(1.03,2.758,1.14),(5.07,7.087,1.161),(9.506,11.702,1.117)]):
  for j,xx in enumerate(np.arange(start,end,.235)):
   a=nearest_points(namelocal(nameterrace),Point(xx,2.212))[0];y0=a.y
   for i in range(3):
    yy=y0+.393+.217*i+rr.uniform(-.038,.043)
    u=xx+rr.uniform(-.043,.053)+.08*(i%2)
    if not pts.contains(Point(u,yy)):continue
    x,y=Q.xy(u,yy);z,n=soil.hit(x,y)
    s=s0*rr.uniform(.85,1.23);yaw=Q.a+rr.uniform(0,tau)
    o=flowers.put((x,y,z-.014),yaw,(s,s*rr.uniform(.87,1.11),s*rr.uniform(.824,1.197)))
    soil.hillslope(o,n,yaw,.24)
  if k in [1,3]:rec.take('建立红色花丛的叶柄、斜生叶、雄蕊和四片花瓣'if k==1 else '在合影区两旁错开植株，让新花和花苞朝不同方向生长',7)
 for xc,yc,f,n in [(-1.063,3.979,1.,6),(-.115,3.317,1.311,9),(.614,2.579,.81,5),(3.051,1.717,.743,4),(4.684,2.043,.823,5),(7.724,1.873,.493,2),(12.617,2.792,1.24,8),(13.606,4.285,1.16,7)]:
  for j in range(n):
   a=2.4*j;u=rr.uniform(.062,.268)*sqrt(j+.1)
   x,y=Q.xy(xc+cos(a)*u,yc+sin(a)*u);p=Point(x,y)
   if nameterrace.distance(p)<.369 or west_run.distance(p)<2.49 or waters.distance(p)<.154:continue
   yaw=rr.uniform(0,tau);z,n=soil.hit(x,y)
   o=grass.put((x,y,z-.029),yaw,f*rr.uniform(.682,1.228));soil.hillslope(o,n,yaw,.156)
 rec.take('在红花、石缝和水线之间补植高低错落的莎草',8)
 bed=namegreen.intersection(Q.pg(box(-3.783,.13,13.77,5.074)))
 understory.damp_edge(bed,mg+'/临水草坡',8144)
 rec.take('让三叶草、细草和枯叶各自贴合地表斜率',6,True,True)
 print('SOUTHBAY',round(lake.area-island.area,3),'m2. Beds',flowers.nr,'sedges',grass.nr,flush=True)

