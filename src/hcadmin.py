"""South porch, six-storey north wing, shared atrium and skybridges.
x follows the long campus axis southward. y runs from the west street to the eastern halls."""
from haichuan import *
xc=-100.7465
yc=3.493
levels=[0,4.42,8.155,11.89,15.625,19.36,23.095]
facades='03 · 教师办公楼'
arcg='04 · 共享中庭'
def slotrow(b,width,indices,n=6,h=24.196,z=0,detail=0,extras=(),start=0,depth=.755,wide=.726,brighter=False,g=0):
 holes=[];windows=[]
 for pos in indices:
  x,w=pos if isinstance(pos,tuple) else (pos,wide)
  for j in range(start,n):
   sill,height=(.204,3.82)if not j else (levels[j]+.937,2.112 if j<n-1 else 2.272)
   if j==0 and g:sill+=g;height-=g
   v=(x,sill,w,height)
   holes.append(rectangle(*v));windows.append((v,j))
 hmin=3.641 if detail<2 else 5.8
 punched(b,width,h,holes+list(extras),'hcGrey',depth,z,detail,rectangle(0,0,width+.1,hmin))
 for v,j in windows:
  x,sill,w,height=v
  color=hcr.sample(hcG,4)if brighter else hcr.sample(hcD,3)
  shade=hcr.uniform(.21,.95)if hcr.random()<.054 and j else 0
  framed(b,x,sill,w,height,color,depth*.769,'hcFrame',1 if w<1.131 else 2,(.703,)if j else(.381,.823),'hcReveal',shade,opening=j>0 and hcr.random()<.039,bar=.048)
  if not j:
   grille(b,x,-.063,sill+height-.456,w+.029,.462,dy=.074,th=.03,deep=.107,cl='hcFrame',edge='hcMullion')
  elif detail:
   for k in range(max(1,round(w/.075))):
    cnt=max(1,round(w/.075))
    b.block(x+((k+.5)/cnt-.5)*w,.011,sill+height-.094,w/cnt-.006,.049,.231,'hcHeader'+str(hcr.randrange(6)))
 b.block(0,.071,z+h-.152,width+.033,.193,.197,'hcCop')
 b.block(0,.073,z+h-.083,width+.092,.312,.263,'hcStone')
def roofrail(b,p,q,height=.614,spacing=.16,mat='hcIron'):
 b.beam((*p[:2],p[2]+height),(*q[:2],q[2]+height),.046,mat,.042)
 n=round(math.dist(p,q)/spacing)
 for k in range(n+1):
  x,y,z=mid(p,q,k/n)
  b.block(x,y,z,.029 if k%8 else .042,.029 if k%8 else .042,height,mat)
def glazedjoint(b,x,z,w,h,depth=1.28,m=5,cross=4,side=.06,seed=301,glass=None,opening=False,transparent=False):
 # Recessed tall glazing with slender casement frames, shadows between panes.
 rr=Random(seed)
 if not glass:glass=['hcG6','hcG4','hcG2','hcG3']
 if isinstance(glass,str):glass=[glass]
 for j in range(cross):
  for k in range(m):
   z0=z+h*j/cross;u=x+w*((k+.5)/m-.5)
   if transparent:
    ll=u-w/m*.5;rr0=u+w/m*.5
    b.poly([(ll,depth,z0),(rr0,depth,z0),(rr0,depth,z0+h/cross),(ll,depth,z0+h/cross)],'hcClear')
   else:
    b.block(u,depth,z0,w/m-.01,.09,h/cross-.01,rr.choice(glass)if j%3 else glass[1%len(glass)])
   if opening and (k==0 or k==m-1) and j%4==1:
    ht=h/cross+.009
    for d in [-1,1]:
     b.block(u+d*(w/m-.105)*.5,depth-.093,z0,.057,.072,ht,'hcFrame')
     b.block(u,depth-.093,z0+(.5+d*.437)*ht,w/m-.051,.082,.058,'hcFrame')
   count['curtain_pane']+=1
 for j in range(m+1):b.block(x+w*(j/m-.5),depth-.055,z,side,.149,h,'hcFrame')
 for j in range(cross+1):b.block(x,depth-.063,z+h*j/cross,w+.02,.144,side,'hcFrame')
def surround(b,x,z,w,h,ans,off,dh=.186):
 # Brick splay at the leading edge of a tall glazed recess.
 for d in [-1,1]:
  u=x+w*d*.5;v=u-ans*d
  b.poly([(u,0,z),(v,off,z),(v,off,z+h-dh),(u,0,z+h)],'hcGrey')
 b.poly([(x-w/2,0,z+h),(x+w/2,0,z+h),(x+w/2-ans,off,z+h-dh),(x-w/2+ans,off,z+h-dh)],'hcSoffit')
 b.poly([(x-w/2,0,z),(x-w/2+ans,off,z),(x+w/2-ans,off,z),(x+w/2,0,z)],'hcCap')
def dblock():
 # Upper building sets out from four measured exterior edges. Cut the inner atrium void on every floor.
 rec.chapter('海川楼的窗与拱','SOUTH ENTRANCE',hc.xyz(-94.417,11.13,11.546),54.352,19,-107,-54,8,.193)
 b=Mesh()
 b.extrude(hcmain.union(hcorner),-5.012,5.038,'hcCap','hcStone')
 for j in range(1,7):
  slab0=box(-112.934,-7.463,-88.507,65.057)
  if j<6:slab0=slab0-box(-89.395,-.553,-87.483,21.112)
  elif j==6:slab0=slab0.union(box(-113.018,-8.834,-88.417,66.231))
  cut0=box(xc-4.099,7.886,xc+4.099,51.739)
  void0=box(xc-4.217,6.344,xc+4.217,50.982)
  if j<6:slab0=slab0-cut0
  else:slab0=slab0-void0
  if j==1:slab0=slab0-box(-104.39,-.533,-87.618,7.994)
  b.extrude(slab0,levels[j]-.361,.355,'hcLight','hcSoffit'if j<6 else 'hcRoof')
  # The hallway runs in front of cellular offices on both sides of the atrium.
 for d in [-1,1]:
  b.block(xc+d*9.158,31.503,.03,4.267,67.981,23.039,'hcSoffit')
  b.block(xc+d*9.347,-4.518,.03,4.223,5.974,22.826,'hcLight')
 b.block(xc,-3.767,.013,14.538,7.446,23.001,'hcLight')
 b.block(xc,58.117,.033,14.262,13.121,22.964,'hcLight')
 register(b,'D 区 · 六层错口楼板和首层共享大厅',facades,'定出六层楼面，中央留出通高的长庭')
 b=Mesh()
 # West end elevation. Repeated recessed links separate three masonry piers.
 span=25.861
 pitch=9.342
 for j in [-1,0,1]:
  st=len(b.v)
  slotrow(b,7.184,[-2.051,-.683,.683,2.051],detail=int(j==1))
  for d in [-1,1]:
   b.block(3.424*d,.984,.026,.342,1.985,24.112,'hcGrey',top='hcStone')
  b.block(0,-.057,3.458,4.849,.248,.554,'hcMullion')
  grille(b,0,-.177,3.471,4.838,.514,dy=.065,th=.038,cl='hcFrame',edge='hcFrame')
  place(b,st,xc+j*pitch,-9.42)
 for d in [-1,1]:
  u=xc+d*pitch/2
  glazedjoint(b,u+.0,.203,2.286,22.153,-7.868,2,19,glass='hcG2',opening=True)
  b.block(u,-7.893,22.361,2.33,.913,1.611,'hcGrey',top='hcStone')
  b.block(u,-7.781,0,2.514,.693,.252,'hcCap')
 register(b,'D 区 · 西侧十二列窗和两条玻璃缝',facades,'对照西立面，分出三组四联窗和深退玻璃缝')
 b=Mesh()
 x0=3.493;w=25.826
 indices=[d*u for u in [6.335,8.054,9.773]for d in [-1,1]]
 slotrow(b,w,indices,detail=1,extras=[rectangle(0,11.594,6.019,10.971),rectangle(0,-.04,7.825,11.698)])
 surround(b,0,11.594,6.019,10.971,1.069,1.378,.421)
 glazedjoint(b,0,11.58,3.918,10.584,1.344,4,11,side=.059,glass=['hcG6','hcG2','hcG4','hcG2'],opening=True)
 b.block(0,1.638,11.213,4.529,.462,11.358,'hcMullion')
 for d in [-1,1]:
  b.block(d*7.687,.584,.006,.903,.705,11.581,'hcGrey')
 place(b,0,-87.816,x0,0,pi/2)
 register(b,'D 区 · 主门上方内收幕墙',facades,'在三列高窗之间向内斜收，嵌入十一米高的玻璃亮窗')
 b=Mesh()
 # Foyer shallow brick barrel, radial headers, stone plinth, bronze narrow lights.
 w=13.412;h=11.674;warch=6.691;zarch=9.084;sag=1.137
 p=arched(0,-.039,warch,zarch+.039,sag)
 small=[rectangle(d*4.883,.512,.441,9.619)for d in [-1,1]]
 profile=punched(b,w,h,[p,*small],'hcGrey',.873,-.02,2,rectangle(0,0,13.627,9.986))
 fanarch(b,0,-.058,.015,warch,zarch-.015,sag,'hcHeader',1,.329,.264,.071,False)
 b.block(0,.133,11.635,w+.05,.604,.177,'hcStone')
 solid_xz(b,profile.intersection(rectangle(0,0,w,.641)),-.035,.134,'hcStone')
 for d in [-1,1]:
  x=d*4.883
  framed(b,x,.431,.449,9.573,hcD,.495,'hcFrame',1,(.392,.566,.877),'hcCap')
  b.block(x,.13,4.014,.446,.274,1.724,'hcCap',top='hcStone')
  b.block(d*6.313,2.527,-.119,.787,3.643,11.773,'hcGrey')
  b.block(d*6.314,2.369,-.287,.843,3.906,.883,'hcStone')
  b.block(d*3.723,.691,.023,.76,.593,8.141,'hcGrey')
 b.block(0,2.326,11.363,w-.436,4.175,.391,'hcStone',top='hcRoof')
 b.block(0,2.781,10.721,w-.443,3.091,.668,'hcCap')
 solid_xz(b,rectangle(0,0,w-.109,10.739)-p,.824,1.364,'hcGrey','hcSoffit')
 archglass(b,0,.022,warch-.026,zarch-.031,sag,2.003,'hcG3',6,5,'hcMullion',False)
 for x in [-1.087,1.087]:leaf_door(b,x,1.931,.028,2.117,2.736,side='anodized',panel='hcG5',glass=False)
 b.block(0,1.695,2.811,4.471,.448,.169,'hcIron')
 b.block(0,-.042,9.872,6.715,.124,.091,'hcCap')
 b.block(0,-.032,10.632,13.401,.107,1.099,'hcCap',top='hcStone')
 tight_text(b,'D',0,-.103,11.137,.57,.733,'hcThin',.086)
 stepbase(b,0,-1.007,-.338,6.714,.941,.363,3,'hcStone',hand=False)
 pave_rect(b,0,.949,.034,6.817,2.114,'grainlight',(.867,.551),2)
 place(b,0,-83.69,yc,0,pi/2)
 register(b,'D 区 · 拱券门厅与平开门',facades,'砌出弧形门洞，逐块排砖，装上金属门框、拉手和区号')
 b=Mesh()
 # Exposed south office façade begins beyond the glazed joint at the front of the court.
 st=len(b.v)
 glazedjoint(b,0,.038,4.69,22.117,1.358,4,22,side=.06,opening=True)
 b.block(0,1.594,22.036,4.719,.687,1.282,'hcGrey')
 b.block(0,1.47,23.293,4.7,.79,.204,'hcStone')
 b.block(0,1.236,7.621,4.688,.299,1.786,'hcCap')
 place(b,st,-87.816,18.742,0,pi/2)
 st=len(b.v)
 w=66.735-21.057
 ys=[23.739+1.686*k for k in range(25)]
 slotrow(b,w,[y-21.057-w/2 for y in ys],detail=0,brighter=True)
 for d in [-1,1]:b.block((w/2-.138)*d,1.553,.024,.326,2.132,23.997,'hcGrey')
 place(b,st,-87.816,21.057+w/2,0,pi/2)
 register(b,'D 区 · 内院侧二十五跨办公窗',facades,'按列退入铝窗，补每层窗楣、百叶和开启扇')
 b=Mesh()
 # The back long elevation follows the offices, recesses into a tall end window.
 for d in [-1,1]:
  st=len(b.v)
  if d<0:
   opening=rectangle(0,11.252,4.862,11.278)
   slotrow(b,25.87,[-8.49,-7.169,-5.431,5.431,7.169,8.49],extras=[opening,rectangle(0,0,7.753,10.27)])
   glazedjoint(b,0,11.25,4.931,11.299,1.281,5,13,opening=True)
   glazedjoint(b,0,.04,7.756,10.296,.636,6,9)
   leaf_door(b,0,.473,.036,2.308,2.785,side='hcFrame',panel='hcG0')
   stepbase(b,0,-1.027,-.329,7.854,1.266,.358,3,'hcStone',hand=False)
   place(b,st,xc,66.735,0,pi)
  else:
   wide=76.155
   slotrow(b,wide,[(k-20)*1.724 if k%9!=7 else ((k-20)*1.724,1.085)for k in range(41)])
   place(b,st,-113.677,28.6575,0,-pi/2)
 register(b,'D 区 · 北立面与东门',facades,'完成东侧玻璃入口和北墙，留出连廊接口')
 b=Mesh()
 # Rooftop gravel stop, set-back hand rail, elevator overrun and vent hoods.
 parapet(b,xc,28.6575,23.05,25.071,74.936,'hcCap',.845,.319)
 for x in [xc-12.184,xc+12.184]:roofrail(b,(x,-8.75,23.881),(x,65.83,23.881))
 for y in [-8.75,65.83]:roofrail(b,(xc-12.184,y,23.881),(xc+12.184,y,23.881))
 b.block(xc,56.838,23.034,12.136,9.277,3.177,'hcGrey',top='hcRoof')
 parapet(b,xc,56.838,26.118,12.361,9.428,'hcCap',.298,.249)
 grille(b,xc,52.143,24.341,8.529,1.068,dy=.102,th=.065,cl='hcMullion',bg='hcIron')
 for x0 in [xc+9.682,xc-9.683]:
  for y in [3.631,26.6,47.771]:
   b.block(x0,y,23.072,1.851,2.413,.369,'hcGrey',top='hcCap')
   b.block(x0,y,23.458,2.027,2.57,.126,'hcStone')
 register(b,'D 区 · 细栏杆和屋顶设备间',facades,'设置屋面女儿墙、细铁栏杆与设备屏风',True)


def glassrail(b,p,q,z,h=1.086,metal='hcIron',hand='timber',light=True):
 # Laminated glass set in a slender shoe and top groove, panels 1.2m nominal.
 l=math.dist(p,q);n=max(1,round(l/1.219))
 for k in range(n):
  u=mid(p,q,(k+.003)/n);v=mid(p,q,(k+.997)/n)
  b.poly([(*u,z+.063),(*v,z+.063),(*v,z+h-.013),(*u,z+h-.013)],'hcClear')
  if not light or k%3==0:b.cyl(*u,z-.01,.022,h,'hcMullion',6)
 b.beam((*p,z+.034),(*q,z+.034),.101,metal,.103)
 b.beam((*p,z+h-.056),(*q,z+h-.056),.038,metal,.074)
 b.beam((*p,z+h),(*q,z+h),.081,hand,.051)
def atrium():
 brickkit('hcSlate',['898379','817c73','87847f','90847e','847a73','797575'],'534e4b',.331,.093,.0063)
 material('hcFine','c5c1b8',.54,.141,0,.36,5.14,.0041)
 material('hcDark','4a4845',.41,.123,0,.27,3.64,.0036)
 material('hcLed','fff5ef',.34,.21,5.016)
 for i,(cl,dark) in enumerate([('aaadb1','797a7a'),('a9a9a8','82817e'),('acada9','818287'),('b1b0ad','79787d'),('a5a29e','79797b'),('abaeae','898783')]):
  aggregate('graincloud'+str(i),cl,dark,.61)
 aggregate('courtstrip','5d5e60','35373a')
 aggregate('courtstone','d9c7aa','978d7e')
 material('courtlight','e0dfdc',.472,.03,0,.08,3.8,.00076)
 material('courtmarker','b3ffb2',.46,.03,3.33)
 # Along the central north–south visual axis of the atrium (toward the stair).
 rec.chapter('共享中庭的连桥','GLASS AND SHADOW',hc.xyz(xc,27.05,8.183),34.924,28,-51,14,9,.219)
 rec.view=lambda f:(hc.xyz(xc+.414*cos(f*2.69),11.676+13.822*f,1.687+2.741*f),hc.xyz(xc,42.653,8.831+1.772*f),19.024-2.926*f)
 b=Mesh()
 b.block(xc,27.03,.016,14.212,50.627,.062,'hcFine')
 pave_rect(b,xc,26.087,.093,14.372,48.911,'graincloud',(.77,.624),2,grout='jointgrey',seed=721)
 for v in [13.012,20.496,27.98,35.464,42.948]:
  for d in [-1,1]:
   for slot,t in [(3.107,.228),(2.755,.098)]:
    b.block(xc+d*slot,v,.094,t,2*slot,.006,'courtstrip')
    b.block(xc,v+d*slot,.094,2*slot+t,t,.006,'courtstrip')
 for d in [-1,1]:
  xs=xc+d*7.037
  for y in [6.886,49.932]:
   b.block(xs,y,.082,.41,5.873,23.001,'hcSoffit')
  b.block(xs,27.883,.078,.268,44.583,.328,'courtstone')
  for j in range(42):b.block(xs-d*.128,6.98+j*1.054,.101,.024,.013,.298,'hcBasalt')
  for y in [16.918,26.928,42.289]:
   b.block(xs-d*.166,y,.421,.091,.348,.142,'hcIron')
   for v in [-.063,0,.063]:
    b.block(xs-d*.218,y+v,.469,.017,.041,.023,'courtmarker')
   b.block(xs-d*.218,y+.091*d,.449,.018,.027,.049,'courtmarker')
 register(b,'长庭 · 拼缝与双道方框',arcg,'把长庭灰石地坪分隔成方格，嵌入双道深灰石条')
 b=Mesh()
 r=3.992
 blocks=[8.51,15.994,23.478,30.962,38.446,45.93,51.474]
 for d in [-1,1]:
  xx=xc+r*d
  for k,y in enumerate(blocks):
   b.block(xx,y,-.038,.771,1.082,23.457,'hcSlate')
   b.block(xx,y,.092,.854,1.158,1.093,'courtstone',top='hcStone')
   b.block(xx,y,1.184,.891,1.172,.048,'hcStone')
   b.block(xx,y,1.238,.858,1.156,.028,'courtstone')
   if k in (0,2,4,5):
    for z in [3.644,12.063]:
     xlight=xx-d*.496
     b.block(xx-d*.432,y,z,.109,.418,1.791,'hcIron')
     b.block(xlight,y,z+.207,.186,.373,1.277,'hcLed')
     for tu in [-.179,.18]:
      for tx in [-.088,.088]:b.block(xlight+tx,y+tu,z+.179,.018,.021,1.331,'hcIron')
     for v in [z+.211,z+1.468]:
      b.block(xlight,y,v,.203,.397,.018,'hcIron')
     for dd in [-1,1]:
      b.beam((xlight+d*.117,y+.193*dd,z+.089),(xlight-d*.139,y+.193*dd,z+.259),.023,'hcIron')
      b.beam((xlight+d*.117,y+.193*dd,z+1.679),(xlight-d*.139,y+.193*dd,z+1.449),.023,'hcIron')
     for u in [-1,1]:
      b.block(xlight-u*.107,y+.196,z+.138,.016,.019,1.463,'hcFrame')
      for v in [z+.143,z+1.536]:
       b.block(xlight,y,v,.256,.457,.053,'hcIron')
      b.beam((xlight+d*.111,y+.19,z+1.575),(xlight-d*.112,y+.19,z+1.739),.019,'hcIron')
 register(b,'长庭 · 深灰砖柱和壁灯',arcg,'在七条轴线上立起灰砖柱，以石材包脚，朝向中庭安装壁灯')
 for d in [-1,1]:
  b=Mesh()
  for j,z0 in enumerate(levels[:-1]):
   z=.108 if j==0 else z0+.033
   xi=xc+d*6.912;sg=-d*pi/2
   for k in range(6):
    y=(blocks[k]+blocks[k+1])*.5
    m=2 if k%2 else 1
    for kk in range(m):
     pos=y+(kk-(m-1)/2)*3.117
     if d<0 and not j:
      ribbon(b,xi,pos,z,2.894,2.514,5,sg,'hcG4','hcMullion',split=.946,seed=k)
     else:
      unitdoor(b,xi,pos,z,1.121,2.294,sg)
      b.block(xi-d*.132,pos-.937,z+1.554,.037,.374,.159,'hcBasalt')
     if not j:
      b.block(xi-d*.073,pos+.793,z+1.14,.076,.104,.206,'red')
      b.block(xi-d*.115,pos+.793,z+1.214,.031,.073,.059,'white')
    for v in [-2.354,0,2.354]:
     b.cyl(xc+d*5.538,y+v,levels[j+1]-.399,.089,.044,'hcLed',10)
    if not j:
     grille(b,xc+d*3.951,y,levels[j+1]-.583,2.33,.137,sg,dy=.024,th=.009,deep=.061,cl='silver',edge='anodized',bg='hcIron')
  register(b,'长庭 · '+('右岸'if d>0 else '左岸')+'房门和廊道',arcg,'开出玻璃隔断与木门，按进深装入过道筒灯、风口和门把手')
 b=Mesh()
 for j in range(1,6):
  z=levels[j]
  for d in [-1,1]:
   xx=xc+d*4.178
   for k in range(6):
    ya=blocks[k];yb=blocks[k+1];y=(ya+yb)*.5;w=yb-ya
    b.block(xx,y,z-.658,.283,w,1.03,'hcSoffit')
    b.block(xx-d*.152,y,z-.511,.057,w,.791,'hcCap')
    for l in range(5):
     b.block(xx-d*.186,y+(l-2)*w/5,z-.501,.039,w/5-.011,.782,'courtlight')
    glassrail(b,(xx-.18*d,ya+.51),(xx-.18*d,yb-.51),z+.36,.775)
 for y in [8.708,51.018]:
  for j in range(1,6):
   z=levels[j]
   gap=2.647 if y>40 and j==1 else 0
   st=xc-4.043;en=xc+4.043-gap
   b.block((st+en)/2,y,z-.527,en-st,1.514,.587,'hcSoffit')
   glassrail(b,(st,y+(.72 if y<20 else -.72)),(en,y+(.72 if y<20 else -.72)),z+.06)
 register(b,'长庭 · 环廊白石与夹胶玻璃',arcg,'沿每层楼板收边，设置夹胶玻璃护栏和木质顶扶手')
 b=Mesh()
 # Bridges at staggered levels. Recess downlights on their undersides.
 for k,(j,y) in enumerate([(3,34.682),(5,23.229),(2,12.273)]):
  z=levels[j]
  b.block(xc,y,z-.706,8.568,2.377,.768,'hcLight',top='hcStone')
  for d in [-1,1]:
   b.block(xc,y+d*1.196,z-.513,8.346,.056,.479,'hcStone')
   for i in range(6):b.block(xc+(i-2.5)*1.366,y+1.239*d,z-.502,1.359,.039,.447,'hcLight')
   glassrail(b,(xc-4.074,y+d*1.148),(xc+4.074,y+1.148*d),z+.067)
  for i in [-1,0,1]:
   x=xc+2.413*i
   b.cyl(x,y,z-.718,.173,.063,'hcCap',16)
   b.cyl(x,y,z-.738,.111,.049,'hcLed',16)
   b.cyl(x,y,z-.741,.084,.031,'hcLed',24)
  hcfill(arcg,'长庭 · 连桥下照明',xc,y,z-.792,2.442,138,(1,.908,.811))
 register(b,'长庭 · 交错的短桥',arcg,'把三座短桥错层架入中庭，下缘配三盏嵌入灯')
 b=Mesh()
 # Black straight flight to the second floor. Handrails follow the pitch.
 for d in [-1,1]:
  y=51.382 if d>0 else 8.074
  b.block(xc,y,4.793,7.725,.736,18.925,'hcSlate')
  for j in range(52):
   if j in [13,31,43,44]:continue
   b.block(xc,y-d*.422,6.692+j*.316,6.03,.211,.154,'hcCap')
  for j in [9,19,31,46]:
   b.block(xc+(-1)**j*1.347,y-d*.591,6.681+j*.316,1.952,.176,.264,'hcIron')
 b.block(xc-1.219,50.963,.091,5.623,1.754,4.177,'hcLight')
 b.block(xc-1.218,50.027,.115,5.619,.16,.372,'hcCap')
 for j in range(5):
  b.block(xc-1.218+(j-2)*1.117,50.042,.467,1.11,.078,3.557,'courtlight')
  b.block(xc-1.218+(j-2)*1.117,50.093,4.071,1.11,.106,.61,'courtlight')
 glassrail(b,(xc-3.698,50.079),(xc+1.293,50.079),4.661,1.048)
 for h in [4.731,5.862,6.237]:b.block(xc-1.014,50.807,h,5.837,.221,.046,'hcStone')
 for j in [-1,0,1]:recessed(b,xc-1.228+1.238*j,50.148,7.592,.114)
 hcfill(arcg,'长庭 · 楼梯平台',xc-1.15,49.581,7.388,3.028,471,(1.,.968,.927))
 xs=xc+2.685
 steps(b,xs,41.606,.082,2.323,8.836,4.389,27,'courtstrip')
 for j in range(27):
  y=41.613+8.836*j/27;z=.082+(j+1)*4.389/27
  b.block(xs,y,z-.019,2.369,.054,.026,'hcCap')
  b.block(xs,y+.073,z-.004,2.311,.014,.013,'hcIron')
 for d in [-1,1]:
  x=xs+d*1.197
  b.beam((x,41.672,.16),(x,50.371,4.486),.181,'hcLight',.486)
  u=(x,41.652,1.248);v=(x,50.411,5.597)
  b.beam(u,v,.071,'timber',.063)
  for k in range(8):
   a0=mid(u,v,k/8);a1=mid(u,v,(k+1)/8)
   b.poly([a0,a1,(*a1[:2],a1[2]-1.137),(*a0[:2],a0[2]-1.137)],'hcClear')
   b.cyl(*a0[:2],a0[2]-1.31,.024,1.307,'hcIron',6)
 register(b,'长庭 · 黑色踏步与端墙横肋',arcg,'从地坪升到二层，每级加防滑条，栏杆斜率跟随梯段')
 b=Mesh()
 ya=6.176;yb=51.489
 for d in [-1,1]:
  b.block(xc+d*4.339,(ya+yb)/2,23.019,.519,yb-ya,1.817,'hcGrey')
  b.block(xc+d*4.357,(ya+yb)/2,24.776,.612,yb-ya+.017,.145,'hcFrame')
  b.block(xc,(yb if d>0 else ya),23.028,8.998,.421,1.826,'hcLight',top='hcCap')
 def arch(i,j):
  t=i/6
  return (xc+8.839*(t-.5),ya+(yb-ya)*j/28,24.871+.462*(1-(2*t-1)**2))
 for i in range(6):
  for j in range(28):
   p,q,t,v=arch(i,j),arch(i+1,j),arch(i+1,j+1),arch(i,j+1)
   b.poly([p,q,t,v],'hcClear')
   b.beam(p,q,.102,'hcMullion',.15)
   b.beam(p,v,.081,'hcMullion',.104)
   if j==27:b.beam(v,t,.104,'hcMullion',.14)
   if i==5:b.beam(q,t,.074,'hcMullion',.104)
 for y in [12.914,23.77,34.667,45.654]:
  hcfill(arcg,'长庭 · 采光顶环境光',xc,y,24.548,7.91,1357)
  for d in [-1,1]:
   hcfill(arcg,'长庭 · 柱廊环境光',xc+d*5.609,y,3.745,3.341,153,(1,.964,.927))
 register(b,'长庭 · 拱形天光 168 格',arcg,'以二十八跨钢架支撑浅拱天窗，留出真实天空光',True,10)
def admin():
 dblock();atrium()

