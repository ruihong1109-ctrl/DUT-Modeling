"""Xiuyuan Road: secondary metalwork, cap stones and graded approaches.
Photo control: https://kfqxqzhb.dlut.edu.cn/info/1071/1412.htm,
https://alumni.dlut.edu.cn/info/1004/12422.htm. Lengths inferred from imagery.
"""
from bridge import *
import lanes,soil
from botany import strand
from masonry import solid_xz
from finishes import aggregate
from shapely import voronoi_polygons
from shapely.geometry import MultiPoint
from shapely.ops import substring
from hardscape import handwalk
Q=Frame(*bridge_origin,10.728,bridge_yaw)
group=WATER+'/修远路 · 彩虹桥'
def coatings():
 if '桥体 · 银漆'in mats:return
 lanes.coat()
 for k,clr,rr,metal in [('银漆','dadee0',.292,.58),('天蓝','196cab',.365,.457),('热镀锌','a3aaae',.397,.56),('氟碳白','d3d6cf',.393,.31),('管端','5f6464',.614,.26),('细索','bbc4c1',.347,.667),('接头','b2b2a7',.477,.42),('百叶','608e88',.488,.287)]:
  material('桥体 · '+k,clr,rr,metal,0,.051,16.34,.00117)
 for i,m in enumerate('8d7963 887b68 a49883 8a7f78 9a8d78 b9aa8d c2b297 b8a689 8a877d'.split()):
  material('桥体 · 块石'+str(i),m,.749,.031,0,.412,7.4,.024)
 aggregate('桥体 · 现浇','bdb8ac','a49e92')
def light(b,x,y,side,base=.23):
 # Curved return at the top. The small lamp faces the pedestrian side.
 pole='桥体 · 银漆';blue='桥体 · 天蓝'
 b.cyl(x,y,base-.044,.152,.103,pole,12)
 b.cyl(x,y,base+.053,.126,.184,blue,12,.103)
 for i in range(4):
  a=tau*(i+.125)/4
  b.cyl(x+.13*cos(a),y+.13*sin(a),base+.036,.018,.044,'桥体 · 接头',6)
 b.cyl(x,y,base+.119,.096,2.51,blue,12,.081)
 b.cyl(x,y,base+2.599,.083,3.738,pole,12,.056)
 for z in (2.42,2.52):b.cyl(x,y,base+z,.086,.043,pole,12)
 for sgn,z,l,h in [(-side,6.213,1.845,1.29),(side,4.291,1.167,.583)]:
  pts=[];radii=[]
  for i in range(14):
   a=i/13;u=a**2*.689+.311*a**3;v=1.-(1.-a)**2.46
   p=(x,y+sgn*u*(l-.231),base+z+h*(.92*v+.08*a))
   pts.append(p);radii.append((.0555-.019*a)*min(1,h+.181))
  strand(b,pts,radii,pole,9)
  xx,yy,zz=p;s=len(b.v)
  b.sphere(xx,yy+sgn*.161,zz,.103,.283,.048,'桥体 · 细索',14,6)
  b.block(xx,yy+sgn*.192,zz-.044,.145,.355,.024,'桥体 · 管端')
  b.block(xx,yy+sgn*.192,zz-.063,.121,.325,.02,'lamp')
  tilted(b,s,p,'X',.123*sgn)
def bowrail(b,start,end,y,sgn,z=.228,arm=1.128):
 coatings()
 n=max(1,round((end-start)/1.587));dx=(end-start)/n
 col='桥体 · 银漆';metal='桥体 · 氟碳白'
 for j in range(n+1):
  x=start+j*dx
  b.block(x,y,z-.023,.161,.177,.128,metal)
  b.block(x,y,z+.047,.11,.112,arm-.082,metal)
  b.block(x,y,z+arm-.203,.137,.149,.069,col)
  b.block(x,y,z+arm-.095,.124,.137,.034,metal)
  b.cyl(x,y,z+arm-.064,.039,.074,col,7)
  for dx0 in [-.055,.055]:
   b.cyl(x+dx0,y-.069*sgn,z+.091,.0113,.021,'桥体 · 接头',6)
  if j==n:break
  for k in range(1,11):
   xx=x+k*dx/11
   pts=[(xx,y+sgn*.082*sin(pi*t),z+.143+.786*t)for t in (0.,.225,.488,.688,.887,1.)]
   strand(b,pts,.0138,col,5,False)
 for h,w,d in [(.137,.052,.051),(.941,.052,.043)]:
  b.block((start+end)*.5,y,z+h-d*.5,end-start,w,d,metal)
 b.tube((start-.061,y,z+arm),(end+.061,y,z+arm),.054,col,12)
def hangers():
 coatings()
 b=Mesh()
 for sy in (-1,1):
  y=sy*9.11
  for j in range(-3,4):
   x=3.68*j;h=-4.35+20.75*(1.-(x/17.85)**2)
   # Tapered red ferrules at the shallow sockets on each cantilever.
   for z,r0,r1,l,m in [(.08,.193,.191,.085,'桥体 · 现浇'),(.154,.151,.139,.098,'桥体 · 氟碳白'),(.244,.134,.104,.158,'bridge_top'),(.386,.083,.058,.376,'桥体 · 细索'),(h-.913,.084,.093,.463,'bridge_red')]:
    b.cyl(x,y,z,r0,l,m,12,r1)
   for dx in (-.175,.175):
    for dy in (-.139,.139):
     b.cyl(x+dx,y+dy,.105,.024,.046,'桥体 · 接头',6)
   # The soffit drains are just inboard of the box end, visible in the
   # alumni photograph as white downspouts projecting below the bridge.
   b.cyl(x+.22,y,-1.535,.088,.462,'桥体 · 氟碳白',12)
   b.cyl(x+.22,y,-1.544,.094,.047,'桥体 · 接头',10)
   b.cyl(x+.22,y,-1.546,.071,.024,'桥体 · 管端',10)
   for ss in (-1,1):
    b.block(x+ss*.241,sy*9.594,-1.16,.084,.054,.823,'桥体 · 氟碳白')
    b.block(x+ss*.228,sy*9.528,-1.194,.073,.19,.033,'桥体 · 银漆')
  for dz in (-.152,-.276):
   b.tube((-33.92,sy*8.324,dz),(33.92,sy*8.324,dz),.044,'桥体 · 接头',7)
  for k in range(-16,17):
   b.block(k*2.014,sy*8.32,-.356,.055,.132,.297,'桥体 · 银漆')
  for sx in [-1,1]:
   # White concrete collars enclose the springing end of the main arch.
   x=sx*17.941
   i0=len(b.v)
   for wid,dep,z,dx in [(2.051,2.193,-4.841,.0),(2.034,2.163,-3.419,-.47),(1.703,1.935,-3.079,-.631)]:
    xc=x+sx*dx
    b.v.extend([(xc+u*wid*.5,y+v*dep*.5,z)for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]])
   for j in (i0,i0+4):
    for k in range(4):
     a=j+k;d=j+(k+1)%4;b.face((a,d,d+4,a+4),'桥体 · 现浇')
   b.face(range(i0+8,i0+12),'bridge_wall')
   for dx in [-.734,.726]:
    b.block(x+dx,sy*10.201,-4.241,.109,.06,.113,'桥体 · 接头')
  for j in (-15.122,-8.818,-4.354,4.354,8.818,15.122):
   p=Q.xyz(j,y,-.561)
   b.block(j,sy*8.388,-.178,.222,.146,.084,'桥体 · 氟碳白')
 Q.put(b,'彩虹桥 · 锚具、拱脚和泄水孔',group,info={'参考图':'https://alumni.dlut.edu.cn/info/1004/12422.htm'})
 rec.take('按桥下近照补齐吊杆锚具、拱脚包座及排水孔',7)
def revet(b,p,q,side,height=4.574):
 # Irregular dressed stone cladding built cell by cell over a retaining wall.
 x,y=p;dx,dy=q[0]-x,q[1]-y;L=hypot(dx,dy);a=atan2(dy,dx)
 if side==1:x,y=q;a+=pi
 field=box(0,-height,L,-.17);seed=Random(round(L*374.3))
 pts=MultiPoint([(u+seed.uniform(-.271,.258),v+seed.uniform(-.114,.161))for u in np.arange(-.19,L+.35,.57)for v in np.arange(-height,.69,.321)])
 cells=voronoi_polygons(pts)
 j=len(b.v)
 b.block(L/2,.119,-height-.144,L,.29,height+.071,'桥体 · 现浇')
 for poly in cells.geoms:
  if not poly.intersects(field):continue
  pg=poly.buffer(-.012,join_style=1,quad_segs=3).intersection(field)
  if pg.area<.006:continue
  pg=pg.buffer(-.036).buffer(.036,quad_segs=2)
  if pg.is_empty:continue
  solid_xz(b,pg,seed.uniform(-.083,-.055),.077,'桥体 · 块石'+str(seed.randrange(9)))
 n=max(round(L/.831),1)
 for k in range(n):b.block((k+.5)*L/n,.073,-.18,L/n-.0085,.417,.154,'桥体 · 氟碳白')
 place(b,j,x,y,0,a)
 for k in range(j,len(b.v)):
  u,v,w=b.v[k]
  b.v[k]=(u,v,w+xgrade(*Q.xy(u,v))-Q.z)
def walls():
 b=Mesh()
 for sg in (-1.,1.):
  for p,q in [((-58.9,8.632*sg+.41),(-34.715,8.639*sg)),((34.68,8.412*sg),(45.826,8.412*sg)),((45.826,8.412*sg),(73.762,7.63+8.14*sg))]:
   revet(b,p,q,sg)
 Q.put(b,'彩虹桥 · 接坡块石和盖板',group,info={'参考图':'https://kfqxqzhb.dlut.edu.cn/info/1071/1412.htm'})
 rec.take('将灰黄料石逐块砌至盖板下方，接顺东西两岸引道',7)
 b=Mesh()
 for side in (-1.,1.):
  for x0,x1 in [(-56.09,-35.39),(35.39,45.816)]:
   s0=len(b.v);bowrail(b,x0,x1,side*8.061,side,.117)
   for j in range(s0,len(b.v)):
    x,y,z=b.v[j];b.v[j]=(x,y,z+xgrade(*Q.xy(x,y))-Q.z)
  a=.271
  x,y=(45.816,side*8.061)
  t0=len(b.v);bowrail(b,0,28.86,0,side,.117)
  place(b,t0,x,y,0,a)
  for j in range(t0,len(b.v)):
   u,v,w=b.v[j];b.v[j]=(u,v,w+xgrade(*Q.xy(u,v))-Q.z)
 Q.put(b,'彩虹桥 · 引道两边的弧栏',group)
 rec.take('延长两侧弧栏，沿匀坡向校友中心一侧转弯',5)
def approaches():
 coatings()
 rec.chapter('双拱的细部','BENEATH THE ARCHES',Q.xyz(.24,-3.34,1.19),64.184,17,-39,42,6,.287)
 hangers()
 walls()
 b=Mesh();t0=xiuyuan.project(Point(bridge_origin))
 # Continuous tangent at either end of the deck. Round just the line paint at the bends.
 edge=xiuyuan
 st=0
 for t1,t2 in [(24.41,t0-35.12),(t0+35.12,336.147)]:
  for side in [-1,1]:
   lanes.stripe(b,edge,t1,t2,side*.136,.103,'黄',top=.022)
   lanes.stripe(b,edge,t1,t2,side*5.67,.134,'白',top=.024)
   lanes.stripe(b,edge,t1+.531,t2,side*3.09,.13,'白',3.044,2.906,.026)
   for left,right in [(24.49,54.1),(71,95.5),(96.3,128.24),(129.6,t0-35.07),(t0+35.08,249.485),(251.113,294.79),(301.76,330.71)]:
    if left<t1 or right>t2+.291:continue
    lanes.edge(b,edge,left,right,side*6.08,.19,.145)
  for t in np.arange(t1+2.21,t2-1.54,15.1):
   for side in [-1.,1.]:lanes.drain(b,section(edge,t),side*5.781,.746,.019)
 b.emit('修远路 · 桥前桥后标线和边沟',group,origin=Q.xyz(0,0))
 rec.take('沿桥面标高计算引道纵坡，顺接车道线、路缘和侧沟',7)
 b=Mesh()
 for qa,qb,sg in [((-56.19,-8.53),(-35.,-8.53),-1),((-56.19,8.53),(-35.,8.53),1),((35.,-8.43),(45.78,-8.43),-1),((35.,8.43),(45.78,8.43),1),((45.78,-8.43),(73.748,-.68),-1),((45.78,8.43),(73.748,16.151),1)]:
  dx,dy=qb[0]-qa[0],qb[1]-qa[1];n=round(hypot(dx,dy)/.931)
  for k in range(n):
   pg=Polygon([move2(*mid(qa,qb,u),0,0,v*sg)for u,v in [((k+.003)/n,0),((k+.997)/n,0),((k+.997)/n,-2.22),((k+.003)/n,-2.22)]])
   start=len(b.v);b.extrude(pg,-.494,.637,'桥体 · 现浇','greystone',bottom=True)
   for i in range(start,len(b.v)):
    x,y,z=b.v[i];b.v[i]=(x,y,z+xgrade(*Q.xy(x,y))-Q.z)
   handwalk(Q,pg)
 Q.put(b,'修远路 · 立石和引桥人行道',group)
 rec.take('在片石挡墙上铺砌两侧的灰色步道，处理每块板的高差',6,True,True)
