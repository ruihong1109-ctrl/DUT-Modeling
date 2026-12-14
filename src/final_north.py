"""Late comparison with dated photographs. Keep both entrances separate.
This file is run only by the builder. No Python execution is needed by the recipient.
"""
import os,sys,math,json,hashlib,datetime
from math import pi,cos,sin,hypot,sqrt,tau
from pathlib import Path
import bpy,numpy as np
from mathutils import Vector
from facade_utils import Mesh,material
import forsythia
import northgrade as old,newgategrade as twin,apron
from capture_stream import Archive,matrix
D=bpy.data
PAIR='新北门与红凌路'
NORTH='北门与研教楼前街'
u1='https://news.dlut.edu.cn/info/1026/128464.htm'
u2='https://note.com/lin_fenxiang/n/na453225f95ef'
u3='https://news.sina.com.cn/c/2021-06-30/doc-ikqcfnca4196737.shtml'
def ink():
 pal=[
 ('旧砂浆','8d7160',.78,.085,.166,23.43,.00073),('浅陶砖 1','b38872',.721,.016,.238,19.,.0017),('浅陶砖 2','b38672',.718,.031,.263,21.7,.0015),
 ('浅陶砖 3','b6917c',.711,.031,.199,27.32,.0013),('浅陶砖 4','b38978',.64,.036,.237,17.98,.0019),('浅陶砖 5','b88e78',.744,.037,.242,20.61,.002),
 ('石根','8b8379',.687,.03,.42,27.5,.00191),('细拉丝','adaca5',.351,.791,.259,111.,.00042),('天蓝','348aae',.341,.176,.027,34,.00001),
 ('乳白','d1cdc4',.544,.043,.143,28.75,.00081),('铝壳','bbc0b8',.462,.37,.148,28,.00019),('深灰','37383a',.521,.423,.17,67.,.00023),
 ('玻璃面','101c27',.169,.349,.02,24.,.000012),('瓷蓝','304b7a',.394,.213,.221,22.,.00081),('深蓝','263656',.447,.14,.163,35.,.00049),
 ('碳黑','2e2d30',.743,.113,.152,49.,.00137),('赭黄','ca963a',.632,.104,.263,38.,.00083),('铸铁','4f4c45',.693,.422,.428,37.6,.001),
 ('灰白','d5d1c4',.312,.066,.066,47.,.00011),('反光黄','ebad33',.492,.282,.119,17.,.00019),('镀锌','8e9396',.382,.721,.113,77.9,.00019),
 ('黑色石材','393736',.329,.318,.321,31.,.00031),('蓝玻','273842',.137,.413,.037,5.,.000066),('深绿','316548',.67,.084,.247,11.,.00086)]
 for key,col,r,m,g,scale,bump in pal:
  name='门区 / '+key
  if not D.materials.get(name):material(name,col,r,m,.0,g,scale,bump,glass=key in ['玻璃面','蓝玻'])
def add(s):
 ink()
 now=Path('capture/finalcheck')/os.environ.get('OUTPUT_MODEL','north_test')
 now.mkdir(exist_ok=True,parents=True)
 arc=Archive(now)
 alignment=apron.original(s,now)
 oldc=D.collections[NORTH];newc=D.collections[PAIR]
 meta=[];total=0
 def show(b,title,desc,scope='n',bevel=0.,surface=None):
  nonlocal total
  loc=old if scope=='n'else twin
  holder=oldc if scope=='n'else newc
  name=('北门 · 'if scope=='n'else'新北门 · ')+title
  me=D.meshes.new(name);o=D.objects.new(name,me)
  if surface:
   p=np.asarray(b.v,'d');p[:,2]+=surface(p[:,0],p[:,1]);b.v=p.tolist()
  me.from_pydata(b.v,[],b.f)
  for key in b.slots:me.materials.append(D.materials['门区 / '+key])
  me.polygons.foreach_set('material_index',np.array(b.mi,'i'))
  if b.smooth:
   sm=np.zeros(len(b.f),np.bool_);sm[b.smooth]=True;me.polygons.foreach_set('use_smooth',sm)
  me.update()
  o.location=loc.X,loc.Y,loc.Z;o.rotation_euler.z=loc.A
  if bevel:
   mod=o.modifiers.new('光边','BEVEL');mod.width=bevel
   mod.segments=2;mod.limit_method='ANGLE';mod.angle_limit=.72;mod.harden_normals=True
  assert len(me.polygons)>0
  holder.objects.link(o)
  o['现场依据']=('北门整治后照片，2025 年 10 月。' if scope=='n' else '2021 年正面与 2023 年侧拍。')+'构造和分缝由比例推定。'
  o['出处']=u1 if scope=='n'else u2
  if scope!='n':o['另一角度']=u3
  o['总装修订']=desc
  o['建模记录入点']='36:42:00'if scope=='n'else'36:36:00'
  o['所属章节']='回看与修订'
  arc.obj(o,'10 · 北部教学区/'+holder.name,len(meta)+1,matrix(o))
  total+=len(me.polygons)
  msg=dict(object=o.name,vertices=len(me.vertices),polygons=len(me.polygons),action=desc,group=holder.name,step=len(meta)+1,reference=o['出处'],time=datetime.datetime.now().isoformat())
  meta.append(msg);print('LOADED SURFACE',name,len(me.polygons),flush=True)
  return o
 apron.detailing(show)
 # Ceramic facing on the north gate. Stop the tile courses at the window returns.
 a=-9.124
 rng=np.random.default_rng(895213)
 def brick():return '浅陶砖 '+str(rng.integers(1,6))
 b=Mesh()
 def bond(x0,x1,y0,z0,z1,spacing=.196,height=.069):
  b.block((x0+x1)*.5,y0+.003,z0,x1-x0,.008,z1-z0,'旧砂浆')
  for j,z in enumerate(np.arange(z0,z1-.004,height)):
   for x in np.arange(x0-(j%2)*spacing*.5,x1-.002,spacing):
    lo=max(x0,x);hi=min(x1,x+spacing)
    if hi-lo>.011:b.block((lo+hi)*.5,y0+.008,z,hi-lo-.004,.009,min(z1-z,height)-.004,brick())
 front=1.1595
 bond(-13.145,-9.338,front,.46,.982)
 bond(-13.145,-9.338,front,2.608,3.076)
 # The two sashes are separated by a narrow masonry return.
 bond(-11.215,-10.918,front,.981,2.612)
 b.block(a-1.992,1.166,.134,4.118,.083,.347,'石根')
 for sgn in [-1,1]:
  x=a-1.937+sgn*.991
  b.block(x,1.246,.946,1.79,.333,.082,'乳白')
  b.block(x,1.254,1.018,1.734,.276,.023,'灰白')
  for side in [-1,1]:
   b.block(x+side*.823,1.246,1.005,.105,.148,1.562,'乳白')
   b.block(x+side*.738,1.22,1.031,.027,.019,1.411,'镀锌')
  b.block(x,1.236,2.512,1.741,.163,.083,'乳白')
  b.block(x+.028,1.278,1.584,.01,.032,.126,'细拉丝')
 b.v=[(x,y+apron.SHIFT,z) for x,y,z in b.v]
 for x in [a+3.66]:
  bond(x-.273,x+.273,2.7535,.417,2.997,.187,.065)
  for k in range(3):
   b.block(x,2.465,.135+.104*k,.595,.623,.101,'石根')
 # Pale corner returns next to the sash edges.
 for x in [-13.102,-9.150]:
  bond(x-.066,x+.066,apron.WALL,.417,3.043,.187,.065)
 show(b,'小面砖与窗套','窗间墙和门廊方柱按砖高排版，留出白色窗套、压顶与基脚。',bevel=.0014)
 b=Mesh()
 # Condenser and lip of the bracket, visible from the south.
 cx=-11.04;cy=1.678;cz=2.475
 for t in (-1,1):
  x=cx+.314*t
  b.block(x,1.335,1.969,.047,.358,.054,'镀锌');b.block(x,1.383,2.08,.045,.542,.042,'镀锌')
  b.block(x,1.215,1.756,.054,.096,.408,'镀锌')
  b.beam((x,1.222,1.787),(x,1.61,2.082),.029,'镀锌')
  b.block(x,1.45,2.119,.082,.135,.031,'深灰')
 b.block(cx,1.468,2.147,.855,.378,.594,'铝壳')
 b.block(cx,1.48,2.739,.87,.397,.027,'乳白')
 b.block(cx,1.47,2.133,.867,.379,.034,'乳白')
 cx+=.089;cz=2.445
 def axle(x,y,z,r,d,m,n):b.tube((x,y,z),(x,y+d,z),r,m,n)
 axle(cx,1.645,cz,.248,.029,'深灰',56)
 for k in range(19):
  rad=.056+.01062*k
  b.rail([(cx+rad*cos(t),cy,cz+rad*sin(t))for t in np.arange(64)*tau/64],.00211,'细拉丝',5,True)
 for k in range(10):
  t=tau*k/10
  b.tube((cx+.043*cos(t),cy+.003,cz+.043*sin(t)),(cx+.258*cos(t),cy+.003,cz+.258*sin(t)),.0037,'铝壳',6)
 axle(cx,cy-.005,cz,.052,.014,'铝壳',23)
 for t in range(19):b.block(cx-.385,1.66,2.263+t*.015,.147,.011,.009,'镀锌')
 b.rail([(-11.456,1.375,2.202),(-11.524,1.391,2.003),(-11.276,1.49,1.915),(-11.102,1.27,1.767),(-11.105,1.237,.473)],.012,'乳白')
 b.rail([(-11.424,1.49,2.175),(-11.346,1.451,1.986),(-11.103,1.257,1.957)],.016,'深灰')
 b.v=[(x,y+apron.SHIFT,z) for x,y,z in b.v]
 show(b,'外机与托架','依照整治后的门房近照补墙面托架、罩圈和沿墙回线。')
 b=Mesh()
 # Repeating glazed roof-drip edges and the tile ridges across all four hips.
 for sgn in [-1,1]:
  b.block(a,sgn*3.17,3.146,9.337,.152,.135,'灰白')
  for i in range(69):
   x=a+(i-34)/34.61*4.614
   b.tube((x,sgn*3.119,3.339),(x,sgn*3.264,3.286),.047,'瓷蓝',11)
   b.tube((x,sgn*3.259,3.288),(x,sgn*3.281,3.283),.048,'深蓝',11)
  for j in range(14):
   t=j/14
   for i in range(69):
    dx=(i-34)/34.61
    if abs(dx)*4.614>4.614-3.162*(t+.057):continue
    u=a+dx*4.614;v=sgn*3.162*(1.-t);h=3.312+t*1.124
    b.tube((u,v,h),(u,v-sgn*.218,h+.077),.044,'瓷蓝' if (j+i)%6 else '深蓝',7,.031)
  # edge capping and gutter, continuous over the shaded bay
  b.block(a,sgn*3.143,3.05,9.239,.207,.038,'乳白')
  b.block(a,sgn*2.981,3.074,9.226,.147,.022,'深灰')
 b.block(a-3.891,2.701,2.949,.086,.795,.079,'深灰')
 b.cyl(a-3.91,2.476,.143,.035,2.86,'镀锌',11)
 show(b,'檐口滴水与瓦垄','蓝瓦按坡面出檐，在白色封檐板上方收口。')
 b=Mesh()
 # Material and proportions of the six brushed metal dividers.
 for i in range(6):
  x=apron.PANEL-i*apron.GAP
  b.block(x,2.114,.131,.239,1.42,.071,'石根')
  for sign in [-1,1]:
   b.block(x+sign*.077,2.774,.237,.008,.061,.808,'镀锌')
   for z in [.259,.954]:
    b.tube((x+sign*.062,2.797,z),(x+sign*.062,2.822,z),.012,'深灰',9)
    b.tube((x+sign*.062,2.819,z),(x+sign*.062,2.825,z),.009,'镀锌',6)
  b.block(x,2.783,.206,.181,.063,.852,'细拉丝')
  b.block(x,2.114,1.253,.208,1.361,.033,'深灰')
  b.block(x,2.79,1.061,.174,.028,.027,'深绿')
  b.block(x,2.389,1.283,.063,.084,.162,'细拉丝')
  b.block(x,2.377,1.409,.178,.102,.278,'深灰')
  b.block(x,2.433,1.437,.142,.012,.213,'玻璃面')
  b.block(x,2.83,.214,.084,.042,.017,'深灰')
  if i:
   for sgn in [-1,1]:
    xx=x+.5*apron.GAP+sgn*.247
    b.block(xx,2.441,.393,.442,.017,.648,'乳白')
    b.tube((xx,2.45,.788),(xx,2.459,.788),.073,'天蓝',32)
    b.block(xx,2.461,.747,.013,.009,.075,'乳白')
    for d in [-1,1]:b.beam((xx,2.461,.825),(xx+d*.034,2.461,.786),.011,'乳白')
 b.v=[(x,y+apron.YC-2.114,z+apron.SLAB-.142) for x,y,z in b.v]
 # Return the metal rail across the low edge to meet the existing guard.
 def psite(x,y):return x,y,float(apron.apron(x,y))
 path=[(-12.814,2.49,.142),(-12.814,2.983,.142),psite(-12.818,4.617),psite(-12.823,6.337),(-12.823,7.381,float(old.grade(-12.823,7.381)+.083))]
 for h0,(p,q) in enumerate(zip(path,path[1:])):
  x0,y0,z0=p;x1,y1,z1=q
  for h in [.102,1.084]:
   b.tube((x0,y0,z0+h),(x1,y1,z1+h),.021 if h<1 else .035,'细拉丝',11)
  n=round(hypot(y1-y0,x1-x0)/.142)
  for j in range(int(h0!=0),n+1):
   frac=j/n;x=x0+(x1-x0)*frac;y=y0+(y1-y0)*frac;z=z0+(z1-z0)*frac
   if j in (0,n):
    b.cyl(x,y,z-.247,.024,1.37,'细拉丝',11)
    b.cyl(x,y,z+1.113,.034,.035,'细拉丝',13)
   else:b.cyl(x,y,z+.081,.012,1.002,'细拉丝',8)
 show(b,'门廊外侧栏杆和金属面板','分出六个银灰带座立面、蓝色导向标与右侧扶栏。',bevel=.0021)
 b=Mesh()
 # Road surface fittings and the projecting silver trim of the stone pier.
 b.cyl(6.042,-.621,4.391,.104,.787,'铝壳',14)
 b.cyl(6.042,-.621,4.941,.121,.122,'镀锌',14)
 b.beam((6.042,-.621,5.015),(.348,-.621,5.015),.078,'镀锌',.113)
 b.beam((6.017,-.621,5.091),(5.14,-.621,4.997),.041,'镀锌')
 b.block(6.04,-.618,5.136,.199,.204,.061,'镀锌')
 for t in (-1,1):b.block(6.042+t*.084,-.524,4.919,.026,.037,.166,'细拉丝')
 show(b,'红色石柱的银灰挑檐','左侧柱顶依照片补上沿路伸出的银灰窄条。')
 b=Mesh()
 # Ground-level trim takes the same fall as the entrance.
 for i in range(9):
  ang=-pi*.5+tau*i/9
  m='碳黑' if i%2 else '赭黄'
  b.block(-4.988+.237*cos(ang),.746+.241*sin(ang),-.008,.116,.173,.126,m,ang)
 cx=2.747;cy=2.811
 b.cyl(cx,cy,-.003,.369,.0147,'碳黑',52)
 b.cyl(cx,cy,.011,.342,.0026,'铸铁',48)
 for k in range(19):
  v=(k-9)*.033
  d=sqrt(.324**2-v*v)
  for u in np.arange(-d+.027,d-.019,.054):
   b.block(cx+u,cy+v,.013,.036,.012,.0034,'深灰',.141)
 for offset in [.0,.226]:
  k=3.38+offset
  b.block(.0,k,.074,.221,.164,.791,'灰白')
  b.block(.0,k,.12,.271,.176,.138,'深灰')
  b.block(.0,k,.56,.239,.186,.066,'反光黄')
 show(b,'路面收口','金属井圈和门槛随道路横坡调整，补入口处的黄黑警示色。',surface=old.grade)

 # Low continuous ribbed rubber edge visible before the first cobbles in
 # the 2023 oblique photograph. Its absolute position is inferred, not surveyed.
 b=Mesh()
 for j in range(62):
  x0=-7.947+15.894*(j/62);x1=-7.947+15.894*((j+1)/62)-.004
  y0=-17.194-.15486*x0-.623;y1=-17.194-.15486*x1-.623
  mat='碳黑' if j%2==0 else '赭黄'
  ring=[(-.158,-.022),(-.158,.016),(-.097,.037),(-.051,.052),(.051,.052),(.097,.037),(.158,.016),(.158,-.022)]
  a0=len(b.v)
  for x,y in [(x0,y0),(x1,y1)]:
   for delta,z in ring:b.v.append((x,y+delta,z))
  b.face(range(a0,a0+8),mat);b.face(range(a0+15,a0+7,-1),mat)
  for i in range(8):
   k=(i+1)%8;b.face((a0+i,a0+8+i,a0+k+8,a0+k),mat)
  for t in [-.053,0.,.053]:
   x=(x0+x1)*.5+t;y=-17.194-.15486*x-.623
   b.block(x,y,.048,.014,.118,.0061,mat)
  for t in [-1.,1.]:
   x=(x0+x1)*.5;y=-17.194-.15486*x-.623+t*.097
   b.cyl(x,y,.02,.016,.019,'铸铁',11)
   b.cyl(x,y,.037,.009,.004,'镀锌',6)
 show(b,'石带外沿的黄黑压条','按 2023 年侧向实拍，在马蹄石外侧保留一条贴着路面起伏的黄黑带。','t',surface=twin.grade)
 b=Mesh()
 for side in (-1,1):
  x=side*9.389
  # Lightly recessed joints, lower drip and stainless fixings on the ivory tablet.
  for d in [-1,1]:
   for k in range(4):
    for side1 in [-1,1]:
     b.block(x+.943*side1,.999*d,1.56+1.009*k,.563,.012,.011,'旧砂浆')
   for sign in (-1,1):
    for z in [1.492,5.472]:
     center=x+sign*.394
     b.tube((center,1.246*d,z),(center,1.263*d,z),.016,'细拉丝',12)
     b.tube((center,1.262*d,z),(center,1.268*d,z),.009,'深灰',6)
   for p in (-1,1):
    b.block(x+p*.489,1.204*d,1.204,.012,.027,4.448,'黑色石材')
   b.block(x,1.288*d,.297,2.534,.027,.017,'黑色石材')
  for sg in [-1,1]:
   for k in [-1,1]:
    b.block(x+sg*1.312,k*.581,4.748,.031,.019,.696,'深灰')
   b.block(x+sg*1.031,0,5.518,.697,2.221,.017,'乳白')
   b.block(x+sg*1.223,0,4.605,.169,2.017,.033,'深灰')
 show(b,'门牌压条与灯槽','对照两次实景中可辨的灯翼、石皮分缝和校名牌边缘，补齐两面收边。','t',.0016)
 b=Mesh();center=4.883
 for sign in (-1,1):
  # Dark reflective transoms separated by slim metal mullions. The black
  # recess beneath the cap remains open around its supports.
  for k in [-1,0,1]:
   x=k*.635
   b.block(x,center+sign*1.473,2.111,.581,.007,.202,'蓝玻')
   b.block(x,center+sign*1.475,1.092,.582,.006,.014,'镀锌')
   b.block(sign*.936,center+k*.973,2.112,.009,.894,.184,'蓝玻')
   for h in (1.12,2.071):
    b.block(sign*.961,center+k*.976,h,.092,.926,.022,'黑色石材')
  for t in (-1,1):
   x=.977*t
   for z in [1.126,1.948,2.17]:
    b.tube((x,center+sign*1.513,z),(x,center+sign*1.53,z),.014,'镀锌',10)
   b.block(x,center+1.574*sign,2.493,.026,.101,.891,'深灰')
  b.block(0,center+sign*1.83,3.687,2.522,.081,.079,'深灰')
  b.block(sign*1.228,center,3.691,.09,3.677,.081,'深灰')
  b.block(0,center+sign*1.806,3.812,2.48,.018,.053,'细拉丝')
  b.block(sign*1.212,center,3.806,.028,3.641,.066,'细拉丝')
  b.block(0,center+sign*1.572,.863,2.001,.039,.085,'乳白')
 show(b,'中间小屋的窗楣和檐沟','玻璃上沿增加窄横窗，复核三分窗框、板端细缝和屋顶的出挑。','t',.0013)
 # Persist a separate audit of the finishing pass in addition to the original
 # complete, untouched step archive. It can be read without Blender.
 bpy.context.view_layer.update()
 for f in (arc.refs,arc.index,arc.bin):f.close()
 sig=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 slope=forsythia.install(s)
 obj=dict(entries=meta,alignment=alignment,portico_faces=total,slope_faces=slope,added=total+slope,digest=sig,base_faces=21789855,final_faces=21789855+total+slope)
 (now/'final.pass.json').write_text(json.dumps(obj,ensure_ascii=False,indent=1))
 (now/'code.py').write_bytes(Path(__file__).read_bytes())
 print('NORTH DETAIL',len(meta),total,21789855+total+slope,flush=True)
 s['门区外观补校']=f'网格回放后复查门区照片，补 {len(meta)} 个局部网格、{total:,} 面。'
 s['总装面数']=obj['final_faces']
 return obj
def verify(s):
 name=Path(D.filepath).stem
 nm=os.getenv('CHECK_MASTER',name)
 p=Path('capture/finalcheck')/nm/'final.pass.json'
 log=json.loads(p.read_text())
 apron.verify(s,p.parent)
 assert s['总装面数']==log['final_faces']
 assert log['digest']==hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
 count=0
 for r in log['entries']:
  q=D.objects.get(r['object'])
  assert q and q.name in s.objects and q.name in D.collections[r['group']].objects
  assert q['总装修订']==r['action']and q['建模记录入点'].startswith('36:')
  assert len(q.data.polygons)==r['polygons'] and len(q.data.vertices)==r['vertices']
  assert all(x.material for x in q.material_slots)
  count+=len(q.data.polygons)
 assert count==log['portico_faces']
 assert count+forsythia.verify(s,p.parent)==log['added']
 print('CHECKED FACADE',len(log['entries']),count,flush=True)
 return log

