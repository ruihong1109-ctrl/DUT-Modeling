"""Existing north gate at the head of the drive between Haishan and Graduate
Education. In this view +u is west and +v runs south. Separate from the
paired inscribed pillars west of Haichuan. Proportions inferred from the
before and after photographs following the 2025 resurfacing.
"""
from paving import *
from random import Random
import northgrade as nt
import arbor,soil,hedgerow,lanes,site_data as sd,urban
from shapely.ops import unary_union
from shapely import affinity
Q=Frame(nt.X,nt.Y,nt.Z,nt.A)
G=NORTH+'/北门与研教楼前街'
ref='https://news.dlut.edu.cn/info/1026/128464.htm'
def c(n):return '北门 · '+n
def colors():
 if c('蓝瓦')in mats:return
 lanes.coat();urban.walls()
 for kind,z,metal,rough,noise,scale in [('蓝瓦','29445f',.31,.436,.11,41.6),('瓦脊','273b57',.32,.38,.26,32.73),('檐板','e4e1de',.127,.351,.13,32.4),('门房','b28570',.0,.638,.24,2.742),('锈石','88695c',.0,.43,.52,28.93),('暗缝','594840',.0,.798,.447,21.7),('底边','414541',.122,.381,.292,35.146),('反光蓝','223660',.448,.332,.034,52.0),('白漆','e8e6de',.057,.464,.172,38.433),('砂面','424342',.013,.814,.591,27.416),('分隔黄','e0a23f',.062,.527,.162,21.394)]:
  material(c(kind),z,rough,metal,0,noise,scale,.00211)
 for genre,colors0 in [('步砖','b85f40 b26543 a6573b a96347 ba7054 b3604a ab5847 c36e5b c87a58 cc8168 b45035 c2725c c17d5f'),('石材','916959 9d7466 936a5b 996e60 98705e a07766')]:
  for i,v in enumerate(colors0.split()):material(c(genre+str(i)),v,.678 if genre=='步砖'else .428,.026,.0,.324,32.1,.00194)
def send(b,n,t,slope=False,bevel=0.,part='门前'):
 if slope:patchheight(b,0,nt.grade)
 o=Q.put(b,'北门 · '+n,G+'/'+part,bevel=bevel,info={'参考照片':ref,'位置依据':'https://gach.dlut.edu.cn/info/1077/21825.htm','说明':'海山楼和研究生教育大楼之间，材料颜色、道路纵坡及外观尺寸依照公开照片和地形图推估。'})
 rec.take(t,6)
 return o
def mainframe():
 colors()
 rec.chapter('北门 · 蓝瓦门房','NORTH GATE',Q.xyz(-2.98,.0,2.3),23.71,13.,-64.8,48,7,.27)
 b=Mesh();rng=Random(99742)
 x=6.047;y=-.662
 b.block(x,y,-.76,2.187,2.422,1.089,c('底边'))
 b.block(x,y,.309,1.687,2.016,4.128,c('暗缝'))
 for j in range(5):
  z=.318+j*.817
  for u in [-1,1]:
   for k in [-1,1]:
    b.block(x+k*.43,y+u*1.049,z,.854,.092,.81,c('石材'+str(rng.randrange(6))))
    b.block(x+u*.889,y+k*.507,z,.105,1.002,.811,c('石材'+str(rng.randrange(6))))
 b.block(x,y,4.384,1.93,2.222,.093,c('锈石'))
 b.block(x-.53,y+1.115,3.179,.563,.102,.624,c('檐板'))
 # A glazed single-storey office with a deep, shaded open bay on its west.
 a=-9.124
 b.block(a,.0,-.668,8.147,5.974,.81,'stone',top=c('步砖0'))
 b.block(a-1.992,-.771,.14,4.117,3.861,2.995,c('门房'))
 b.block(a-1.984,-.79,3.106,4.206,3.892,.17,c('暗缝'))
 for xx in [a+3.66,a-.206,a-3.739]:
  for yy in [-2.448,2.465]:
   b.block(xx,yy,.117,.548,.577,3.175,c('门房'))
   b.block(xx,yy,.116,.588,.612,.298,c('底边'))
 for sg in [-1,1]:
  for i in [-1,1]:
   xx=a-1.937+sg*.991;yy=-.768+i*1.951
   b.block(xx,yy,1.033,1.549,.094,1.442,'smoked')
   for d in [-1,1]:
    b.block(xx+d*.815,yy+i*.062,.979,.119,.112,1.589,c('檐板'))
    b.block(xx,yy+i*.062,1.788+.753*d,1.638,.121,.108,c('檐板'))
   b.block(xx,yy+i*.063,1.04,.054,.093,1.392,'white')
   b.block(xx,yy+i*.063,2.126,1.56,.093,.047,'white')
 b.block(a+.106,-1.14,.176,.082,1.19,2.319,'frame')
 b.block(a+.158,-1.14,.696,.063,1.084,1.745,'smoked')
 b.block(a+.201,-.729,.943,.067,.057,.421,'silver')
 b.block(a+1.614,.0,2.881,4.214,5.59,.229,c('暗缝'))
 b.block(a,.0,3.1,8.671,5.886,.187,c('暗缝'))
 for i in range(2):
  b.cyl(a+1.83,(i-.5)*2.67,2.838,.237,.087,c('檐板'))
 send(b,'侧柱和门房','对照整修后的实景，在西侧砌出红色石柱，在东侧开人行廊',bevel=.0073)
 b=Mesh()
 # The outer rafters meet the 2.92 m horizontal ridge instead of just
 # covering the portico with a flat rectangle. Each raised roll ends at a hip.
 W,D,H=4.614,3.162,1.124
 def pt(t,sg,k):return (a+t*(W-D*k),sg*D*(1-k),3.316+H*k)
 for sg in [-1,1]:
  corners=[pt(-1,sg,0),pt(1,sg,0),pt(1,sg,1),pt(-1,sg,1)]
  b.poly(corners if sg<0 else corners[::-1],c('蓝瓦'))
  verts=[pt(sg,-1,0),pt(sg,1,0),pt(sg,1,1)]
  b.poly(verts if sg>0 else verts[::-1],c('蓝瓦'))
  for u in [-1,1]:b.tube(pt(u,sg,0),pt(u,sg,1),.069,c('瓦脊'),12)
  b.block(a,sg*D,3.043,W*2+.137,.156,.306,c('檐板'))
  b.block(a+sg*W,0.,3.043,.154,D*2,.306,c('檐板'))
  for j in range(69):
   t=(j-34)/34.61
   rate=min(1.,(1-abs(t))*W/D)
   b.tube(pt(t,sg,0),(a+W*t,sg*D*(1-rate),3.325+H*rate),.033,c('瓦脊'),8)
  for j in range(45):
   t=(j-22)/22.64
   b.tube((a+sg*W,D*t,3.318),(a+sg*(W-D*(1-abs(t))),D*t,3.325+H*(1-abs(t))),.033,c('瓦脊'),8)
  for j in range(9):
   t=j/9
   b.beam(pt(-1,sg,t),pt(1,sg,t),.046,c('蓝瓦'),.024)
   b.beam(pt(sg,-1,t),pt(sg,1,t),.046,c('蓝瓦'),.024)
 b.tube(pt(-1,1,1),pt(1,1,1),.086,c('瓦脊'),16)
 send(b,'四坡蓝瓦','依照南侧照片架起四面坡屋顶，按斜脊裁齐瓦垄，再装白色封檐板')
 b=Mesh()
 for sign in [-1,1]:
  x=4.972*sign
  b.block(x,.746,-.132,.371,.453,1.318,'路漆 · 灰铁')
  b.block(x,.746,1.14,.399,.489,.125,c('反光蓝'))
  b.block(x-2.227*sign,.683,1.045,4.523,.112,.097,c('反光蓝'))
  for k in range(18):
   x1=x-sign*(k+.33)*.247
   b.beam((x1,.741,1.046),(x1+.091,.741,1.136),.012,c('白漆'),.044)
   b.beam((x1,.625,1.046),(x1+.091,.625,1.136),.012,c('白漆'),.044)
 for i in range(6):
  x=a+3.911-i*1.179
  b.block(x,2.114,.14,.186,1.321,.932,'silver')
  b.block(x,2.114,1.072,.201,1.341,.143,'frame')
  b.block(x,2.114,1.207,.179,1.271,.065,'路漆 · 白钢')
 for s in [-1,1]:
  for i in range(7):
   b.cyl(s*4.686,-2.452-i*.361,-.049,.059,.509,c('分隔黄'),9)
 b.block(0.,3.274,-.282,.174,5.091,.412,'路漆 · 灰铁')
 for j in range(5):
  b.cyl(0.,1.09+j*1.093,.044,.066,.722,c('分隔黄'),12)
  b.cyl(0.,1.09+j*1.093,.685,.068,.072,'white',12)
 send(b,'通道与蓝色横杆','用实景中横杆与人行雨棚的高度关系校核门前比例',True,.0035)
 rec.take('从北门内侧回看石柱与蓝瓦的轮廓',6,True,True)


WALK='林荫道'
def street():
 colors()
 r=Random(6572)
 rec.chapter('北门 · 红砖步道','NORTH AVENUE',Q.xyz(.27,56.1,.73),118.36,43.,48,72,8,.31)
 b=Mesh()
 for y in np.arange(-16.96,135.96,.57):
  y1=min(y+.57,135.96);d=y1-y
  for x0,x1 in [(-4.776,-1.1),(-1.1,1.1),(1.1,4.776)]:b.block((x0+x1)*.5,(y+y1)*.5,-.162,x1-x0,d,.171,c('砂面'))
  for sg in [-1,1]:
   if 5.92<y<127.6 or y<-.84:b.block(4.569*sg,(y+y1)*.5,.007,.122,d,.005,c('白漆'))
  if 5.03<y<128.6 or y<.16:b.block(0.,(y+y1)*.5,.007,.111,d,.005,c('分隔黄'))
 for j in range(2):
  for i in range(13):
   x=(i-6)*.748
   for k in range(6):
    b.block(x,(.519*k)+(-9.23 if j==0 else 127.92),.009,.444,.519,.004,c('白漆'))
 send(b,'黄中线与双路缘','把车行路沿纵坡分段，设置单黄中线与两条白色边线，在路口补人行横道',True,part=WALK)
 # Tree holes are excluded before the paver field is cut. Cover the road
 # verge with brick headers and separate keystones on the driveway returns.
 for sg in [-1,1]:
  x=sg*6.0
  rects=[box(x-.763,11.38+7.39*i,x+.763,12.963+7.39*i)for i in range(16)]
  b=Mesh()
  shape=box(sg*4.776,-16.318,sg*9.529,132.72)-unary_union(rects)
  if sg<0:
   shape=shape.union(box(-12.936,-6.224,-9.41,6.439))-box(-13.3,-3.02,-4.93,2.981)
  else:shape=shape-box(4.76,-1.818,7.17,.592)
  clrs=[c('步砖'+str(i))for i in range(13)]
  def tint(i,j,x,y):return r.choice(clrs)
  for y0 in [-16.34,22.403,61.146,99.889]:
   y1=y0+38.743;pg=shape.intersection(box(-14.,y0,14.,y1))
   for y in np.arange(y0,y1,.679):
    b.extrude(pg.intersection(box(-14.,y,14.,y+.679)),-.201,.314,c('暗缝'))
   tessellate(b,pg,.134,.219,.109,tint,(x,.982),detail=2 if y0<0 else 1,pitch=.006,stagger=.5,base=False,seed=83)
  for j in range(165):
   y=-16.326+j*.899
   if -1.614<y<.761 and sg>0:continue
   top=.149-.129*max(0.,min(1.,min(y+10.53,-4.23-y)*.731))
   b.block(sg*4.851,y+.45,-.231,.161,.891,top+.231,'stone',top='chalk')
  for p in rects:
   b.extrude(p,-.311,.391,'earth',top='midsoil')
   b.extrude(p-p.buffer(-.103,join_style=2),-.178,.328,'stone',top='alpine2')
  send(b,'步砖 · '+('东'if sg<0 else '西'),'在树位周围逐排裁切红色步砖，保持半砖错缝，路口位置做低缘石',True,part=WALK)
 b=Mesh()
 for sg in [-1,1]:
  # Wall and safety rail overlooking the lower terraces. Wall foot follows
  # the lower surface rather than the elevated tree line.
  u=sg*9.583
  for i in range(53):
   v=7.381+2.059*i;t=v+2.059
   crossing=70.81 if sg>0 else 78.88
   if t>crossing-1.75 and v<crossing+1.75:
    if v<crossing-1.75:t=crossing-1.75
    elif t>crossing+1.75:v=crossing+1.75
    else:continue
   z0=nt.grade(u,v)+.083;z1=nt.grade(u,t)+.083
   floor0=min((23.1 if sg>0 else 24.4948)-Q.z-.39,z1-.4)
   b.block(u,(v+t)/2,floor0,.367,t-v,z1-floor0,'stonebrick')
   b.beam((u,v,z0-.047),(u,t,z1-.047),.437,'stone',.173)
   for lev in [.157,.674,1.089]:b.tube((u,v,z0+lev),(u,t,z1+lev),.027 if lev<1 else .043,'路漆 · 钢',8)
   b.cyl(u,v,z0-.141,.042,1.26,'路漆 · 灰铁',9)
   cnt=max(2,round((t-v)/.145))
   if abs(t-crossing+1.75)<.043:b.cyl(u,t,z1-.143,.043,1.262,'路漆 · 灰铁',9)
   for k in range(1,cnt):
    f=k/cnt
    b.cyl(u,v+(t-v)*f,z0+(z1-z0)*f+.132,.018,.948,'路漆 · 钢',6)
  b.cyl(u,t,z1-.139,.042,1.263,'路漆 · 灰铁',8)
 send(b,'临坡挡墙和栏杆','在高差较大的路段落挡墙，防护栏杆和压顶跟随路面下降',part=WALK)
 exclude(Q,box(-13.5,-19.217,11.548,135.318))
def shade():
 rec.chapter('北门 · 悬铃木','PLANE TREES',Q.xyz(.23,21.3,3.17),49.7,18.,122,-45,6,.273)
 b=Mesh()
 r=Random(816325)
 for sg in [-1,1]:
  for i in range(16):
   x=sg*6.0;y=12.1715+i*7.39
   arbor.grow(*Q.xyz(x,y,nt.grade(x,y)+.069),'plane',r.uniform(9.384,13.621),r.uniform(6.12,8.715),8123+i+sg*121,G+'/'+WALK,r.uniform(0,2*pi),1 if i<4 else 0)
  for y in [8.552,38.013,67.667,97.202,126.731]:
   x=sg*5.573
   lanes.pole(b,x,y,nt.grade(x,y)+.119,-sg*pi*.5,7.86)
  rec.take('沿'+('东' if sg<0 else '西')+'侧树池栽悬铃木，让修剪过的枝条伸到车道上方',7)
 send(b,'灯杆','在相邻树冠之间安放挑臂路灯',part=WALK)
 rec.take('回到人行路径，复核北门、树冠与石材的高差',7,True,True)
def drive():mainframe();street();shade()

