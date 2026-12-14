"""Public halls, interior reconstructions from photographs. Dimensions of the stage, rake, 
block counts and gallery proportions are inferred. The two public seat counts are exact."""
from hardscape import *
from culture import cq, cu, CU, cu_lum,dxmusic
mq=Frame(*cq.xyz(dxmusic,0,0),cq.a)
THEATRE=CU+'/07 · 剧场内景'
def th_mats():
 for i,c in {'velvetseat':'82112a','seatback':'8a1831','carpet':'82404a','proscenium':'6f1f2a','wine':'411626','stageblack':'131116','velours':'501322','seamred':'c55667','walnut0':'71402b','armrest':'a56745','bronzerim':'a87341','disc':'583321','hickory':'b6814e','lining':'cf9969','sandalwood':'bb8c65','screen':'24262d','cashew':'edbf8e','pressed':'ca905b','auburn':'83482e'}.items():
  txt=i in ('velvetseat','seatback','carpet','wine','velours','seamred','proscenium')
  m=material(i,c,.76 if txt else .422,.021,0,.157,22.5 if txt else 1.22,.0032 if txt else .0018)
  pr=m.node_tree.nodes.get('Principled BSDF')
  if i in ('hickory','sandalwood','lining','walnut0','carpet','armrest'):pr.inputs['Roughness'].default_value=.612
  if txt:pr.inputs['Sheen Weight'].default_value=.111;pr.inputs['Sheen Roughness'].default_value=.51
  elif i not in ('stageblack','disc','screen'):
   nt=m.node_tree
   n=nt.nodes.get('Noise Texture');tc=nt.nodes.get('Texture Coordinate')
   mlt=nt.nodes.new('ShaderNodeVectorMath');mlt.operation='MULTIPLY';mlt.inputs[1].default_value=(5.,1.1,.38)
   mlt.location=(-914,439);nt.links.new(tc.outputs['Object'],mlt.inputs[0]);nt.links.new(mlt.outputs[0],n.inputs[0])
 for j,c in enumerate(['e7b783','dfa869','d7a769','e2b378','d6a267','d9a86f','e3af74','dfa76e']):
  m=material('maple'+str(j),c,.311,.042,0,.215,3.59,.0007)
  nt=m.node_tree;n=nt.nodes.get('Noise Texture');tc=nt.nodes.get('Texture Coordinate')
  mul=nt.nodes.new('ShaderNodeVectorMath');mul.operation='MULTIPLY';mul.inputs[1].default_value=(6.55,.42,1.82);mul.location=(-933,487)
  nt.links.new(tc.outputs['Object'],mul.inputs[0]);nt.links.new(mul.outputs[0],n.inputs[0])
 material('housegold','ffdb9e',.337,.137,7.116)
 material('downlight','fff7d7',.299,.035,15.1)
 material('runlights','9ceba7',.448,.015,2.762)
def lightarray(name,p,target,size,power,c=(1,.832,.614),shape='DISK',y=None,group=THEATRE):
 data=bpy.data.lights.new(name,'AREA')
 data.energy=power;data.shape=shape;data.size=size
 if y:data.size_y=y
 data.color=c
 if hasattr(data,'max_bounces'):data.max_bounces=2
 ob=link(bpy.data.objects.new(name,data),group)
 ob.visible_glossy=False;data.specular_factor=.08;ob.location=cq.xyz(*p)
 ob.rotation_euler=(Vector(cq.xyz(*target))-Vector(ob.location)).to_track_quat('-Z','Y').to_euler()
 return ob
def th_seat(b,x,y,a,light=False,width=.556):
 # Local +X points towards stage, Y to seat right. Upholstery, metal footplate and the timber arm cap.
 first=len(b.v)
 for side in ([-1,1] if light else [1]):
  ys=side*width*.494
  b.block(-.044,ys,.005,.245,.042,.027,'iron')
  b.block(-.064,ys,.032,.067,.037,.425,'anthracite')
  b.block(.017,ys,.387,.214,.029,.06,'anodized')
  b.block(-.147,ys,.193,.101,.04,.431,'walnut0')
  b.block(-.014,ys,.598,.356,.064,.036,'armrest')
  b.block(-.014,ys,.634,.338,.058,.013,'teak')
  for u in [-.194,.166]:b.cyl(u,ys,.596,.032,.038,'armrest',10)
  b.tube((-.061,ys-.025,.374),(-.061,ys+.025,.374),.043,'pewter',8)
  b.block(.099,ys,.429,.037,.027,.172,'anthracite')
 b.block(.011,0,.327,.373,.468,.066,'walnut0')
 b.block(-.074,0,.32,.104,width+.011,.097,'anthracite')
 # Convex seat cushion.
 i=len(b.v)
 for z,dx,dy in [( .36,.19,.211),(.411,.218,.217),(.472,.201,.202)]:
  b.v.extend([(.026+dx*cos(2*pi*k/12),dy*sin(2*pi*k/12),z)for k in range(12)])
 for j in range(2):
  for k in range(12):
   u=i+k+12*j;v=i+(k+1)%12+12*j
   b.face((u,v,v+12,u+12),'velvetseat',True)
 b.face(range(i+24,i+36),'velvetseat')
 # Padded back, canted six degrees and rounded on both shoulders.
 i=len(b.v)
 for j,(z,r,w,t) in enumerate([(.278,.182,.22,.031),(.46,.194,.236,.061),(.823,.241,.246,.069),(.937,.252,.228,.064),(.966,.256,.178,.043)]):
  b.v.extend([(-r+t*cos(2*pi*k/12),w*sin(2*pi*k/12),z)for k in range(12)])
  if j:
   for k in range(12):
    u=i+k+12*(j-1);v=i+(k+1)%12+12*(j-1)
    b.face((u,v,v+12,u+12),'seatback'if k in (3,4,5,6,7,8) else 'velvetseat',True)
 b.face(range(i+48,i+60),'seatback')
 b.block(-.317,0,.829,.007,.065,.026,'bronzerim')
 if light:b.block(.118,-.26,.245,.063,.023,.051,'runlights')
 place(b,first,x,y,0,a)
def chairrow(cq0,group,code,divs,pitch=.553,walk=1.328,arc=102):
 b=Mesh()
 y0=-.5*(sum(divs)*pitch+(len(divs)-1)*walk)
 for n in divs:
  for i in range(n):
   y=y0+(i+.5)*pitch;x=y*y/arc
   th_seat(b,x,y,-atan2(2*y,arc),i==0,pitch)
  y0+=n*pitch+walk
 return b
def ramp(b,base,end,y,ystart,ystop,z0,z1,curve,m,limit=34,depth=.025):
 # Curved stepped blocks follow the centre line of the seating. No floating feet in the outer rows.
 for i in range(limit):
  l=ystart+(ystop-ystart)*i/limit;r=ystart+(ystop-ystart)*(i+1)/limit
  low=base+l*l/curve;high=base+r*r/curve
  e0=end+l*l/curve;e1=end+r*r/curve
  b.extrude([(low,y+l),(e0,y+l),(e1,y+r),(high,y+r)],z0,z1-z0,m)
  b.beam((e0-.023,y+l,z1-.01),(e1-.023,y+r,z1-.01),depth,'armrest',.019)
def th_tier(group,tag,xc,yc,lo,r,n,div,pitch,walk,arc,xstep,zz,depth,width):
 # One linked row per step. These can be moved separately in Blender.
 b=Mesh()
 y0=div[1]*pitch*.5+walk*.5
 for k in range(n):
  x=xc-k*xstep;z=lo+k*r
  ramp(b,x-xstep*.5,x+xstep*.5,yc,-width*.5,width*.5,zz,z,arc,'carpet',32)
  for d in (-1,1):
   y1=yc+d*y0;xp=x+y0*y0/arc
   if r>.195:
    b.block(xp+.758*xstep,y1,z-r,.486*xstep,walk-.123,.5*r,'carpet')
    b.block(xp+.988*xstep,y1,z-r*.506,.052,walk-.129,.027,'bronzerim')
   for u in [-1,1]:
    yl=d*y0+u*(walk*.5-.134)
    b.block(x+yl*yl/arc+.367*xstep,yc+yl,z+.0002,.044,.148,.008,'runlights')
 grp=group+'/'+tag
 ob=cq.put(b,tag+' · 弧形起坡',grp)
 rec.take(tag+'，按观众席弧线逐级起坡',6)
 first=None
 for k in range(n):
  pos=cq.xyz(xc-k*xstep,yc,lo+k*r-.001)
  name=tag+' · 第 %02d 排'%(k+1)
  if not first:
   unit=chairrow(cq,grp,tag,div,pitch,walk,arc)
   ob=unit.emit(name,grp,pos,cq.a);first=ob.data
  else:ob=add_inst(first,name,grp,pos,cq.a)
  ob['每排椅数']=sum(div);ob['排次']=k+1;ob['座位来源']='校方公开总座数，按实景推定分区与排布'
  count['chairs']+=sum(div)
  if k%5==0 or k==n-1:rec.take(tag+' · 装到第 %d 排，共 %d 座'%(k+1,sum(div)*(k+1)),3)
def th_wood(b,y,side,x0,x1,h,base=.085,pitch=1.523):
 width=x1-x0;n=round(width/pitch);rr=Random(554)
 b.block((x0+x1)*.5,y+side*.062,base,width,.238,h,'walnut0')
 for i in range(n):
  x=x0+width*(i+.5)/n
  for j in range(4):
   m=rr.choice(['hickory','lining','sandalwood','sandalwood','pressed'])
   b.block(x,y-side*.071,base+h*j/4,width/n-.017,.063,h/4-.018,m)
  if i%4==0:
   b.block(x,y-side*.117,base,.082,.18,h,'armrest')
   b.block(x,y-side*.214,base+.133,.038,.03,h-.216,'lining')
 for k in [0,.29,.501,.785]:
  b.block(.5*(x0+x1),y-side*.101,base+h*k,width,.051,.04,'bronzerim')
 for j in range(3):
  x=x0+width*(.16+.294*j)
  for k in [0,1,2]:
   xx=x+k*.771
   z=base+h*.723
   b.tube((xx,y-side*.096,z),(xx,y-side*.234,z),.196,'bronzerim',16,.151)
   b.tube((xx,y-side*.231,z),(xx,y-side*.253,z),.123,'stageblack',16)
def th_stage(b,x,y,z,midwidth,back,rise,depth,mains=True):
 # Broad, convex timber apron. Each floorboard is trimmed at the curve.
 half=midwidth*.5
 apron=Polygon([(x+depth*(k/24)**2,y+half*k/24)for k in range(-24,25)]+[(back,y+half),(back,y-half)])
 b.extrude(apron,z,rise,'hickory','armrest')
 rng=Random(85632)
 n=max(1,round((back-x)/.165));pitch=(back-x)/n
 for k in range(n):
  u=x+k*pitch;v=u+pitch
  # Vary the end joints between courses.
  yy0=y-half
  while yy0<y+half:
   yy1=min(y+half,yy0+rng.uniform(1.31,3.5))
   if yy1-yy0<.012:break
   pg=box(u+.0018,yy0+.001,v-.0018,yy1-.001).intersection(apron)
   b.extrude(pg,z+rise-.002,.016,'maple'+str(rng.randrange(8)))
   count['stage_planks']+=1
   yy0=yy1
 for k in range(-24,24):
  v=half*k/24;w=half*(k+1)/24
  p=(x+depth*(v/half)**2,y+v,z+rise-.037);q=(x+depth*(w/half)**2,y+w,z+rise-.037)
  b.beam(p,q,.071,'pressed',.103)
  if k%4==0:b.block(p[0]+.108,p[1],z+rise+.012,.12,.147,.014,'bronzerim')
 for k in [-1,1]:
  stepbase(b,x+depth-.34,y+k*(half+.774),z,1.281,2.115 if mains else 1.659,rise,7 if mains else 5,a=-pi/2,hand=False)
  xx=x+depth+1.041
  b.block(xx,y+k*(half-.681),z+rise,.644,.434,.37,'stageblack')
  b.cyl(xx,y+k*(half-.681),z+rise+.364,.122,.034,'disc',14)
def th_drape(b,x,y,z,h,w,m='velours',depth=.214):
 # Vertical weighted pleats with less gather at the foot.
 n=round(w/.067);i0=len(b.v)
 for j in range(5):
  for k in range(n+1):
   v=k/n;a=2*pi*v*round(w/.266)
   r=depth*(.976-.081*j)*(sin(a)+.16*cos(2*a))
   b.v.append((x+r,y+w*(v-.5),z+h*j/4+.031*cos(a)))
 for j in range(4):
  for k in range(n):
   u=i0+j*(n+1)+k;b.face((u,u+n+1,u+n+2,u+1),m,True)
def th_top(b,x,y,z,rx,ry):
 # Three nested elliptical ceiling rings. The two white rings are lit from behind.
 def pts(rx,ry,z):return [(x+rx*cos(2*pi*k/96),y+ry*sin(2*pi*k/96),z) for k in range(96)]
 for r0,r1,h,m in [(1.055,1.029,.103,'disc'),(1.03,.99,.085,'maple3'),(.99,.911,.018,'downlight'),(.91,.855,-.045,'cashew')]:
  p=Polygon([q[:2]for q in pts(rx*r0,ry*r0,z)],[ [q[:2]for q in pts(rx*r1,ry*r1,z)] ])
  b.extrude(p,z+h,.114,'bronzerim',m)
  for tri0 in parts(p):
   a,tt=tri(orient(tri0,1))
   for q in tt:b.poly([(*a[k],z+h-.003) for k in reversed(q)],m)
 for u in [.63,.757,1.19]:
  for k in range(30):
   a=pi*k/15;xx=x+rx*u*cos(a);yy=y+ry*u*sin(a)
   b.cyl(xx,yy,z+.032,.108,.259,'bronzerim',12)
   b.cyl(xx,yy,z+.015,.081,.072,'downlight',12)


def main_auditorium():
 grp=THEATRE+'/礼堂'
 rec.chapter('礼堂 · 一千五百席','THE AUDITORIUM  /  1,500',cq.xyz(89.18,22.36,4.19),46.2,23,319,16,17,.33)
 y=22.36
 rec.view=lambda t:(cq.xyz(98.742+3.027*t,y-5.92+11.875*t,4.659+2.824*t),cq.xyz(76.74,y+1.514*(t-.5),5.48),21.8+3.168*t)
 b=Mesh()
 b.block(89.24,y,.003,45.077,35.448,.139,'carpet')
 b.block(89.23,y,14.869,45.01,35.368,.368,'lining')
 b.block(67.717,y,.09,.344,35.181,14.785,'walnut0')
 for k in range(106):
  yy=y+(k-52.5)*.329
  b.block(67.933,yy,.243,.197,.165,14.601,'sandalwood'if k%4!=0 else 'hickory')
 for side in [-1,1]:
  yy=y+side*17.368
  th_wood(b,yy,side,67.41,111.346,14.714)
  for xx,lo in [(71.927,3.447),(84.925,1.485),(95.263,.141),(72.098,9.48)]:
   leaf_door(b,xx,yy-side*.237,lo,2.783,2.63,(pi if side<0 else 0),side='armrest',panel='hickory',glass=False)
   b.block(xx,yy-side*.385,lo+2.747,.611,.131,.199,'runlights')
  b.block(78.47,yy-side*.671,6.102,20.949,1.297,.56,'sandalwood')
  b.block(78.69,yy-side*1.196,6.338,21.594,.307,.447,'armrest')
  b.block(78.69,yy-side*1.309,6.787,21.614,.172,.063,'housegold')
  for xx in np.arange(69.11,104.017,2.495):
   b.cyl(xx,yy-side*1.684,14.755,.097,.156,'downlight',10)
 for v in [-13.917,-6.315,6.315,13.917]:
  leaf_door(b,68.201,y+v,3.461,2.194,2.207,pi/2,'armrest','pressed')
  leaf_door(b,68.201,y+v,9.272,2.174,2.222,pi/2,'armrest','pressed')
  for z in [5.82,11.984]:b.block(68.346,y+v,z,.163,.568,.224,'runlights')
 for v in [-3.028,0,3.028]:
  ribbon(b,68.086,y+v,4.754,2.775,1.281,2,pi/2,'screen','bronzerim',.063,.878)
 cq.put(b,'礼堂 · 木质声学墙、侧门与回音格栅',grp)
 rec.take('合围礼堂木饰面，分段设置门洞、近台声孔和后部控制窗',6)
 b=Mesh()
 th_stage(b,95.911,y,.142,25.404,110.597,1.14,1.994)
 # Proscenium, rear screen, curtains and dark wings.
 for d in [-1,1]:
  xx=100.305
  b.block(xx,y+d*14.108,1.056,1.451,6.312,12.661,'sandalwood')
  b.block(xx-.678,y+d*11.14,1.226,.294,.749,12.36,'lining')
  th_drape(b,99.714,y+10.51*d,1.297,10.863,1.81,'velours',.144)
  for j in range(3):
   th_drape(b,101.638+j*2.762,y+10.079*d,1.256,11.138,2.705,'stageblack',.133)
  for j in range(4):
   z=8.228+j*.628;xx=98.486+j*.147
   b.block(xx,y+d*12.703,z,.932,.918,.565,'stageblack')
   b.block(xx-.459,y+d*12.703,z+.042,.062,.762,.47,'anthracite')
   b.tube((xx-.522,y+d*12.703,z+.27),(xx-.496,y+d*12.703,z+.27),.18,'stageblack',12)
 b.block(100.087,y,12.417,1.617,33.871,2.563,'sandalwood')
 th_drape(b,99.821,y,11.204,1.291,22.234,'proscenium',.167)
 b.block(110.009,y,1.281,1.124,32.768,13.687,'stageblack')
 b.block(108.332,y,1.299,.305,18.396,9.323,'stageblack')
 b.block(108.137,y,1.556,.107,17.959,8.867,'screen')
 # Along both sides a splayed panel redirects the sound toward the rear rows.
 for side in [-1,1]:
  p=(95.496,y+17.304*side);q=(99.57,y+12.318*side);d=math.dist(p,q);a=atan2(q[1]-p[1],q[0]-p[0])
  for j in range(5):
   for k in range(5):
    xx,yy=mid(p,q,(k+.5)/5)
    b.block(xx,yy,.165+j*2.94,d/5-.009,.273,2.933,'lining' if (j+k)%3==0 else 'sandalwood',a)
  for k in [1,3]:
   xx,yy=mid(p,q,(k+.5)/5)
   b.tube((xx,yy,8.06),(xx-.323,yy-.227*side,8.06),.236,'bronzerim',20,.195)
   b.tube((xx-.322,yy-.227*side,8.06),(xx-.343,yy-.24*side,8.06),.152,'disc',20)
 cq.put(b,'礼堂 · 错缝枫木台板、弧形台唇和侧幕',grp)
 rec.take('对照舞台实景，用弧形前沿裁切每一块枫木地板',9)
 th_tier(grp,'池座 1104 席',93.08,y,.242,.146,23,[14,20,14],.556,1.401,142.,.979,.124,.147,33.591)
 b=Mesh()
 ramp(b,68.081,70.764,y,-16.741,16.741,.136,3.454,142,'carpet')
 # Balcony bottom with lights over the stalls. A darker hardwood facing and brass rails follow the curve.
 ramp(b,67.779,82.73,y,-17.27,17.27,5.846,6.583,164,'sandalwood')
 ramp(b,82.514,82.817,y,-17.27,17.27,6.321,7.063,164,'armrest')
 ramp(b,82.641,82.848,y,-17.27,17.27,6.113,6.253,164,'wine')
 ramp(b,82.677,82.841,y,-17.27,17.27,6.883,7.067,164,'lining')
 for k in range(39):
  yy=(k-19)*.881;xx=82.648+yy**2/164
  b.cyl(xx,y+yy,7.029,.031,.557,'bronzerim',8)
  if k:
   p=yy-.881;xp=82.648+p*p/164
   b.tube((xp,y+p,7.575),(xx,y+yy,7.575),.051,'bronzerim',8)
  if k%2==0:
   for u in [1.47,4.652,8.81,12.08]:
    b.cyl(xx-u,y+yy,5.805,.113,.073,'downlight',12)
 ramp(b,67.883,72.938,y,-16.912,16.912,6.44,9.479,164,'carpet')
 cq.put(b,'楼座 · 弧形挑台、栏杆和池座上方筒灯',grp)
 rec.take('楼座伸出，按座区弧线延展栏杆和底板照明',6)
 th_tier(grp,'楼座 396 席',81.638,y,6.889,.324,9,[13,18,13],.561,1.364,164.,1.011,6.561,.141,33.67)
 b=Mesh()
 th_top(b,84.083,y,14.544,11.194,12.689)
 for x in [77.62,84.52,90.395]:
  b.block(x,y,14.659,1.941,13.71,.223,'stageblack')
  for k in range(9):
   yy=y+1.568*(k-4)
   b.block(x,yy,14.413,.927,.521,.397,'anthracite')
   b.cyl(x,yy,14.314,.181,.107,'housegold',14)
 # Stagger the central downlights between the black rigging slots.
 for xx in [74.745,79.589,81.926,86.628,88.435,92.711]:
  for k in range(-5,6):
   yy=y+1.922*k
   if ((xx-84.083)/9.177)**2+((yy-y)/10.856)**2>.857:continue
   b.cyl(xx,yy,14.722,.151,.161,'bronzerim',12)
   b.cyl(xx,yy,14.701,.114,.073,'downlight',12)
 # Return acoustic pockets visible on either side of the stage.
 for side in [-1,1]:
  a=atan2(-4.986*side,4.074)
  for j in [1,3]:
   xx=95.496+4.074*j/4;yy=y+side*(17.304-4.986*j/4)
   xx-=.129;yy-=.166*side
   b.block(xx,yy,3.038,1.068,.287,10.436,'auburn',a)
   b.block(xx-.073,yy-.075*side,3.133,.891,.297,10.25,'stageblack',a)
   for k in range(5):
    z=3.799+k*2.102
    b.block(xx-.201,yy-.192*side,z,.86,.287,.082,'anthracite',a)
    b.tube((xx-.161,yy-.17*side,z+.459),(xx-.387,yy-.379*side,z+.397),.167,'frame',12,.178)
    b.tube((xx-.387,yy-.379*side,z+.397),(xx-.412,yy-.401*side,z+.385),.123,'disc',12,.146)
  for k in range(9):
   xx=70.106+2.966*k
   yy=y+(17.141 if k%3 else 16.993)*side
   b.block(xx,yy,9.757,2.929,.239,3.448,'lining')
   for u in [-1,1]:b.block(xx+u*.612,yy-.153*side,9.938,.148,.139,3.068,'pressed')
   b.block(xx,yy-.237*side,13.312,2.988,.857,.394,'walnut0')
   for u in [-1,1]:
    b.cyl(xx+.657*u,yy-side*.365,13.244,.121,.092,'downlight',10)
 cq.put(b,'礼堂 · 椭圆光槽与面光灯架',grp)
 for x in [77.916,88.29]:
  lightarray('礼堂 · 顶光',(x,y,14.214),(x,y,2.767),14.36,5394,c=(1,.899,.805),shape='RECTANGLE',y=23.444,group=grp)
 for d in [-1,1]:
  lightarray('礼堂 · 台口光',(93.29,y+d*7.981,13.912),(104.861,y+d*4.431,1.44),6.886,1934,(1,.813,.596),group=grp)
  lightarray('礼堂 · 楼座下',(77.516,y+d*7.964,5.743),(74.292,y+d*7.611,2.148),5.93,623,(1,.928,.813),'RECTANGLE',11.313,grp)
 rec.take('完成椭圆灯槽、面光和观众席照明',8,True,True)
def music_hall():
 grp=THEATRE+'/音乐厅';y=28.169
 rec.chapter('音乐厅 · 五百席','RECITAL HALL  /  500',cq.xyz(16.04,y,4.61),37.54,40,231,-56,10,.27)
 b=Mesh()
 rec.view=lambda t:(cq.xyz(4.247+1.563*t,y-3.84+6.712*t,5.687-.842*t),cq.xyz(23.433,y+.38,2.945),21.352+t*3.938)
 b.block(16.296,y,.008,30.899,20.251,.195,'carpet')
 b.block(16.266,y,10.468,30.88,20.207,.534,'lining')
 b.block(1.493,y,.116,.629,20.38,10.583,'sandalwood')
 for side in [-1,1]:
  th_wood(b,y+side*9.981,side,1.78,30.91,10.344,.194,1.367)
  for k in range(6):
   x=4.184+k*4.845
   b.block(x,y+9.747*side,.177,1.391,.364,10.327,'lining',side*.25)
  leaf_door(b,6.518,y+9.678*side,2.789,2.161,2.323,pi if side<0 else 0,'wood','pressed',False)
  leaf_door(b,21.287,y+9.678*side,.208,2.231,2.845,pi if side<0 else 0,'armrest','hickory',False)
 b.block(30.548,y,.183,1.648,19.836,10.652,'armrest')
 for j in range(91):
  yy=y+.212*(j-45)
  b.block(29.721+.331*sin(.105*j),yy,.263,.469,.143,10.213,'sandalwood' if j%2 else 'hickory')
 ribbon(b,1.98,y,4.608,8.442,1.762,5,pi/2,'inkglass','bronzerim',.059,.71)
 cq.put(b,'音乐厅 · 木质折面和控制室',grp)
 rec.take('音乐厅在圆鼓下独立合围，拼装两侧折面吸声板',6)
 b=Mesh()
 th_stage(b,21.218,y,.221,15.889,29.632,.833,1.073,False)
 for j in range(5):
  xx=5.09+5.07*j;z=9.632+.137*j
  b.block(xx,y,z,2.784,16.149,.288,'cashew')
  b.block(xx+1.427,y,z+.073,.114,16.148,.081,'housegold')
  for v in range(-5,6):b.cyl(xx,y+v*1.377,z-.033,.082,.054,'downlight',12)
  for v in [-7.41,7.41]:b.block(xx,y+v,z+.242,.106,.117,10.49-z-.226,'bronzerim')
 cq.put(b,'音乐厅 · 木舞台与悬挑反声板',grp)
 rec.take('将声反射板挂在音乐厅顶棚下，调节各排高度',6)
 th_tier(grp,'音乐厅 500 席',19.748,y,.235,.163,20,[7,11,7],.568,1.263,93.7,.875,.201,.12,18.935)
 b=Mesh()
 ramp(b,1.81,2.702,y,-9.06,9.06,.174,3.287,93.7,'carpet')
 cq.put(b,'音乐厅 · 控制室外走道',grp)
 for x in [9.813,19.289,25.936]:
  lightarray('音乐厅 · 面光',(x,y,9.136),(x,y,1.882),7.569,1918,(1,.872,.764),'RECTANGLE',13.841,grp)
 rec.take('合上音乐厅后排走道，点亮观众厅',7,True,True)
def theatre():
 th_mats()
 n=count['chairs']
 main_auditorium()
 assert count['chairs']-n==1500
 global cq
 q0=cq;cq=mq
 try:music_hall();piano()
 finally:cq=q0
 assert count['chairs']-n==2000
 print('CULTURE SEATS',count['chairs']-n, 'STAGE BOARDS',count['stage_planks'],flush=True)


def piano():
 from grand import make
 make(cq,THEATRE+'/音乐厅/舞台陈设',lightarray)
