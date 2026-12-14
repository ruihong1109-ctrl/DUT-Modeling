"""The Lingshui Lake reading steps. Sections from the 2025 event and side view.
https://sche.dlut.edu.cn/info/1404/38460.htm
https://news.dlut.edu.cn/info/1292/115224.htm
https://www.thepaper.cn/newsDetail_forward_33041413
Stone treads and mahogany covers are separate. A shallow, curved landing
joins the highest course to the track, followed by the forecourt at 7.459 m.
"""
from lakeside import *
from paving import tessellate
from finishes import aggregate
from hardscape import handwalk,exclude
from shapely.ops import substring
from botany import Variants
import meadow,soil
C=Frame(-87.,201.74,7.39,.085)
A=Frame(-104.5,165.81,5.86,.431)
group=WATER+'/校友交流中心'
seatgroup=group+'/阅读坐阶'
limit=11.969
edge=14.667
R=58.387
def local(q,g):
 return affinity.rotate(translate(g,-q.x,-q.y),-q.a,(0,0),use_radians=True)
def layer():
 if '坐阶 · 缝' in mats:return
 material('坐阶 · 缝','766b5d',.692,0,0,.127,17.9,.003)
 material('坐阶 · 灯框','454444',.373,.421)
 material('坐阶 · 压条','babaad',.492,.45)
 for j,(l,d)in enumerate([('d7c5a7','aa9c86'),('d9cdb6','baa68c'),('e4d4b7','ada18e'),('cec1a9','b0a38f'),('d1c6b1','b7a28d'),('cbbaa0','a79c8a'),('d4c4a8','b9a68b'),('e0d1bc','bca693')]):
  aggregate('坐阶 · 米石'+str(j),l,d,.631)
 for j,(l,d)in enumerate([('a16f4b','573827'),('9d6144','68402d'),('996849','704b35'),('8e5b3e','513728'),('975938','6b4334')]):
  m=material('坐阶 · 木'+str(j),l,.547,.011,0,.343,4.683,.0012)
  n=m.node_tree.nodes;wire=m.node_tree.links.new
  no=next(x for x in n if x.type=='TEX_NOISE');tex=next(x for x in n if x.type=='TEX_COORD')
  mp=n.new('ShaderNodeMapping');tex.location=(-1448,77);mp.location=(-1156,77)
  mp.inputs['Scale'].default_value=(6.953,1.266,1.2)
  no.inputs['Scale'].default_value=8.77;no.inputs['Detail'].default_value=5.;no.inputs['Distortion'].default_value=.28
  rp=next(x for x in n if x.type=='VALTORGB')
  for u,c,position in zip(rp.color_ramp.elements,[d,l],[.339,.621]):
   u.color=(*srgb(c),1);u.position=position
  wire(tex.outputs['Object'],mp.inputs[0]);wire(mp.outputs[0],no.inputs[0])
 for nm,col in [('青蓝棚','113368'),('遮阳布','185289'),('舷窗','656971'),('招牌灯','c1ced3')]:material('校友 · '+nm,col,.462,.118,.131 if nm=='招牌灯'else 0,.116,14.162,.00194)
def bend(x,y):
 u=x/R;return ((R-y)*sin(u),R-(R-y)*cos(u)-.777)
def emit(b,name,note,group=seatgroup):
 for i,(x,y,z)in enumerate(b.v):b.v[i]=(*bend(x,y),z)
 o=A.put(b,name,group)
 rec.take(note,6)
 return o
def board(b,x,y,z,h,wid,r):
 n=max(8,round(wid/.1084));dx=wid/n
 # Each timber turns down over the front of the coping; two recessed fixings.
 for k in range(n):
  a=x-wid*.5+dx*(k+.5)
  m='坐阶 · 木'+str(r.randrange(5))
  b.block(a,y+.258,z-.003,dx-.0038,.594,.028,m)
  b.block(a,y-.022,z-h+.008,dx-.0038,.0352,h-.009,m)
  for v in (.011,.502):
   b.cyl(a,y+v,z+.0244,.0059,.0019,'坐阶 · 压条',7)
   b.block(a,y+v,z+.026,.0057,.00124,.00055,'坐阶 · 灯框',r.uniform(-pi,pi))
  count['waterseat_planks']+=1
def coping(b,x,y,z,w,m,depth):
 # Four small segments soften the projecting seaward nosing.
 i=len(b.v)
 sect=[(.0,.0),(-.019,-.003),(-.027,-.011),(-.0285,-.021),(-.024,-.032),(-.015,-.038),(.0,-.039)]
 for side in (-1,1):
  for v,d in sect:b.v.append((x+side*w*.5,y+v,z+d))
 n=len(sect)
 for j in range(n-1):
  k=i+j;b.face((k,k+1,k+n+1,k+n),m,True)
 b.face(range(i+n-1,i-1,-1),m);b.face(range(i+n,i+2*n),m)
 b.block(x,y+depth*.5,z-.049,w,depth,.049,m)
def flight():
 layer();r=Random(43281)
 rec.chapter('北岸 · 亲水阅读台','READING AT THE LAKE',A.xyz(.0,2.923,.73),33.51,21,-67,46,8,.32)
 # Tread lengths include the broad intermediate walk. The return at each
 # end uses short rises, and the seating treads take the full height.
 rise=.2072
 zfirst=.1236
 front=[0.,.733,2.367,3.328,4.247,5.231,6.107,6.926,7.537]
 levels=[zfirst+rise*j for j in range(8)]
 b=Mesh()
 # Backfill on a concrete substructure over the sloping bed.
 for j,(u,v)in enumerate(zip(front,front[1:])):
  z=levels[j]
  for i in range(37):
   dx=limit*2/37.
   b.block((i-18)*dx,(u+v)*.5,-1.717,dx,v-u,1.717+z-.019,'坐阶 · 缝')
 emit(b,'北岸 · 贴底扇形结构','按岸线梳理扇形视线，先把基座压入湖床')
 b=Mesh();wood=Mesh();light=Mesh();nseats=0
 for j,(u,v)in enumerate(zip(front,front[1:])):
  z=levels[j];wide=limit*2
  centres=()
  if j in (1,5):centres=(-9.187,-3.066,3.066,9.187)
  if j in (3,7):centres=(-6.144,0.,6.144)
  row=3 if v-u>1.395 else 2 if v-u>.85 else 1
  for i in range(44):
   dx=wide/44;xx=(i-21.5)*dx
   for k in range(row):
    mat='坐阶 · 米石'+str(r.randrange(8))
    pitch=(v-u)/row
    if k==0:coping(b,xx,u,z,dx-.004,mat,pitch-.0025)
    else:b.block(xx,u+(k+.5)*pitch,z-.056,dx-.004,pitch-.0048,.056,mat)
   for a in (-1,1):
    b.block(xx+a*dx*.25,u-.005,z-rise+.002,dx*.5-.003,.025,rise-.038,'坐阶 · 米石'+str(r.randrange(8)))
   if (i+1)%6==0 and all(abs(xx-x)>1.63 for x in centres):
    light.block(xx,u-.024,z-.139,.167,.017,.077,'坐阶 · 灯框')
    light.block(xx,u-.034,z-.123,.136,.015,.039,'frostglass' if 'frostglass'in mats else '坐阶 · 压条')
    for k in range(7):light.block(xx+(k-3)*.017,u-.043,z-.122,.005,.002,.036,'坐阶 · 灯框')
  for x in centres:
   board(wood,x,u,z,rise,3.111,r);nseats+=1
  if j==3:
   emit(b,'弧形坐阶 · 下层和中间通道','将水面以上的第一道米色石踏步拓宽为通行平台');b=Mesh()
 emit(b,'弧形坐阶 · 上层','在上层坐阶逐片镶上立板，磨圆外缘的四道转角')
 emit(wood,'弧形坐阶 · 十四组折边木面','错列四排防腐木座板，为每块木条打入两颗沉头螺钉')
 emit(light,'弧形坐阶 · 脚灯','在木座之间嵌入黑色窄边脚灯')
 b=Mesh()
 for side in (-1,1):
  ww=edge-limit
  for j,(u,v)in enumerate(zip(front,front[1:])):
   for k in range(2):
    z=levels[j]-(.5*rise if not k and j>0 else 0.)
    y=u+(k+.5)*.5*(v-u);depth=(v-u)*.5
    for i in range(5):
     x=(limit+(i+.5)*ww/5)*side
     b.block(x,y,-1.719,ww/5,depth,1.719+z-.033,'坐阶 · 缝')
     b.block(x,y-.5*depth+.011,z-.112,ww/5-.006,.025,.093,'坐阶 · 米石4')
     coping(b,x,y-.5*depth,z,ww/5-.007,'坐阶 · 米石'+str(r.randrange(8)),depth-.003)
     if j:
      for d in (.054,.079):b.block(x,y-depth*.5+d,z-.0004,ww/5-.031,.0074,.00193,'坐阶 · 缝')
 emit(b,'弧形坐阶 · 两端踏步','两侧踏步从中部一阶分成两级，接齐跑道和最高一阶')
 # Cut rear landing against the running loop at the back. Offset to the
 # inside edge of the grey kerb to avoid a break at the interface.
 back=front[-1]
 line=[bend(x,back-.042)for x in np.linspace(-edge,edge,83)]
 cc=Polygon(line+[(13.573,14.914),(-13.6,14.914)])
 trackshape=local(A,Polygon(lakerun.coords).buffer(0.)-west_run.buffer(1.941))
 pad=(cc&trackshape).buffer(0)
 b=Mesh();b.extrude(pad,-1.667,1.667+levels[-1]-.032,'stonebrick','坐阶 · 缝')
 tessellate(b,pad,levels[-1]-.003,.657,.397,['坐阶 · 米石'+str(i)for i in range(6)],detail=1,stagger=.5,base=False,thick=.066,pitch=.007)
 A.put(b,'扇阶与红跑道的连接平台',seatgroup,info={'阅读木座组':nseats,'分片木条':count['waterseat_planks'],'临水木座资料':'https://sche.dlut.edu.cn/info/1404/38460.htm'})
 handwalk(A,pad);exclude(A,Polygon([bend(-edge,0),bend(0,0),bend(edge,0),bend(edge,back),(-edge,back)]).union(pad))
 rec.take('以跑道内侧曲线逐块裁切连接平台，复核最后一级的高度',6,True,True)
 print('SEATING',nseats,'run interface',round(walkz+rise_track(62.)-A.z-levels[-1],5), 'landing',round(pad.area,2),flush=True)
def canopy(b,x,y,h,radius):
 b.cyl(x,y,h,.321,.073,'stone',11,.248)
 b.cyl(x,y,h+.057,.036,2.674,'iron',11,.028)
 b.cyl(x,y,h+2.659,.063,.164,'校友 · 青蓝棚',12,.044)
 for j in range(8):
  a=j*pi*.25;c=(j+1)*pi*.25
  corner=lambda u,f,height:(x+f*radius*cos(u),y+f*radius*sin(u),h+height)
  p=corner(a,1,2.19);q=corner(c,1,2.19)
  m='校友 · 遮阳布' if j%3==0 else '校友 · 青蓝棚'
  b.poly([(x,y,h+2.699),corner(a,.411,2.547),corner(c,.411,2.547)],m)
  b.poly([corner(c,.411,2.547),corner(a,.411,2.547),p,q],m)
  b.poly([q,p,corner(a,1.,2.122),corner(c,1.,2.122)],m)
  b.tube((x,y,h+2.655),p,.012,'iron',5)
  b.tube((x,y,h+2.31),corner(a,.54,2.427),.012,'iron',5)
def extras():
 layer()
 b=Mesh()
 # The rooftop seating deck belongs to the second floor. Signs are
 # rebuilt as text, as in the May 2025 bridge-building competition view.
 for name,xx,zz,w,h in [('luckin coffee',-27.867,7.571,3.262,.403),('PIZZA',-19.751,7.571,1.431,.292),('JOINING',-2.251,11.081,2.393,.361)]:
  tight_text(b,name,xx,-.318,zz,w,h,'校友 · 招牌灯',.073)
 for name,xx,zz,w,h in [('瑞幸咖啡',-25.763,7.594,.838,.217),('101比萨',-21.354,7.571,1.692,.349),('西餐厅二楼',-17.953,7.571,1.912,.244),('卓越创空间',1.38,11.081,3.846,.349)]:
  sign(b,name,xx,-.319,zz,w,h,'校友 · 招牌灯',.057)
 for x in (-30.52,-26.93):
  for y in (-5.711,-2.026):canopy(b,x,y,3.507,1.574)
 for j in range(10):
  x=-32.49+(j+.5)*1.491
  b.block(x,-7.4,3.58,1.468,.013,.896,'pondglass')
  b.block(x,-7.4,3.563,1.472,.057,.046,'silver')
 C.put(b,'校友 · 西露台伞面和二层挑檐字',group,info={'正面参照':'https://sche.dlut.edu.cn/info/1404/38460.htm'})
 rec.take('按正面活动照片加上二层雨伞、栏板和门店檐字',6)

def court():
 layer()
 # The summer concert photograph shows a full row of grey joints every
 # three warm slabs, alternating with a course of rosy granite.
 mat='坐阶 · 浅红'
 aggregate(mat,'d6ad97','bc9477',.646)
 aggregate('坐阶 · 藏灰','807d78','535153',.634)
 b=Mesh()
 # The line of the school crest sits on the grass, clear of the walker.
 forecourt=box(-42.987,-15.69,35.57,-.346)
 green=box(-1.303,-17.321,28.463,-8.33)
 corner=box(-44.12,-31.7,35.57,-14.69)
 west=local(C,LineString(west_run.coords))
 north=Polygon([(x,y)for x,y in [C.inv(*p)for p in substring(west_run,24.15,116.331).coords]]+[(43.81,-5.),(-61.21,-5.731)]).buffer(0.)
 # The ends are tapered so the path and forecourt do not obstruct the ponds to the west.
 ring=((corner&north)-west.buffer(1.946)) - local(C,waters.buffer(.22))
 taper=Polygon([(-44.,-7.21),(-43.271,-21.914),(-34.725,-28.363),(30.31,-24.32),(35.57,-18.651),(35.57,-7.0)])
 paved=(forecourt.union(ring&taper)-green).buffer(.062,join_style=2).buffer(-.062,join_style=2)
 paved=paved-local(C,west_run.buffer(1.931))
 # The lowest buried slab below the track also closes the pocket at the west corner.
 b.extrude(segmentize(paved,1.42),-1.169,1.221,'stonebrick','坐阶 · 缝',bottom=False)
 def specify(i,j,x,y):
  if i%10 in (1,):return '坐阶 · 藏灰'
  if i%10 in (6,):return mat
  return ['坐阶 · 米石'+str(u)for u in [0,2,3,4,5,6]]
 tessellate(b,paved,.068,.414,.467,specify,center=(-19.574,-9.643),pitch=.0059,detail=1,base=False,thick=.059)
 C.put(b,'校友 · 临水广场和灰色嵌条',group,info={'参照':'https://alumni.dlut.edu.cn/info/1004/12422.htm'})
 handwalk(C,paved)
 rec.take('把活动合影里的灰色、浅粉色石带穿插进浅黄石板，收至跑道外缘',7)
 b=Mesh()
 turf=box(-1.303,-17.92,28.463,-8.336)-local(C,west_run.buffer(1.936))
 turf=(turf&north).buffer(.0)
 b.extrude(turf,-1.249,1.302,'midsoil','grass',bottom=False)
 for x in (.397,-26.137):
  parksmalllight(b,x,-15.522,.027,3.975)
 C.put(b,'校友 · 临水草坪和锥形路灯',group)
 rec.take('把草坪边缘嵌入跑道和场前地坪之间，补上两盏黑色庭灯',6)
 extras()
 print('PLAZA',paved.area,'lawn',turf.area,flush=True)
