"""The first two teaching halls. The stepped heights, sash rhythm and rustication
are traced from the public elevations. Dimensions inferred from exterior views are approximate.
All geometry in metres. West room is camera-left from Chuyang Road.
"""
from masonry import *
from paving import *
from arbor import grow
from season import pair,setseason,switch
Q1=Frame(214.363,-163.32,4.217,.00715)
Q2=Frame(132.87,-76.03,4.45,.01489)
H1=CENTRE+'/第一教学馆 · 1952'
H2=CENTRE+'/第二教学馆 · 1952'
t1='304475349';t2='631277944'
def hallfinishes():
 if 'h1stone'in mats:return
 for k,c in {'h1stone':'d8cec2','h1soffit':'b6a897','h1veal':'9e9489','h1bleach':'e6d9c9','h1linen':'e1d8ca','h1band':'9a8677','h1floor':'a39785','h1buff':'b3a390','h1side':'b1a59a','h1in':'988974','h1door':'804238','h1red':'733528','h1grip':'c9a575','h1cream':'f4e3d4','h1mat':'e8e5d9','h1rust':'864e39','h1terra':'a2664e','h1black':'392e29','h1frame':'2f302c','h1pipe':'ece7df','h1drain':'524b40','h1gold':'d9b26c','h1warm':'cfbcb3','h1green':'374932','h1purp':'693437'}.items():
  if k in ['h1grip','h1gold']:material(k,c,.344,.702)
  elif k in ['h1mat','h1black','h1frame','h1pipe','h1drain']:material(k,c,.384,.34,0,.088,17,.0013)
  else:material(k,c,.685,.019,0,.21,6.937,.0064)
 for j,c in enumerate(['d7cebf','dcd3c4','dbd1c3','dbd0bd','dacfbd','dcd3c6','ddd3c4']):
  material('h1cut'+str(j),c,.669,.011,0,.251,14.937,.0027)
 for j,c in enumerate(['7c9298','617982','465766','657780','394956','495861','324040','434f5a','436485','455977']):
  material('h1sky'+str(j),c,.129,.434,0,.061,3.196,.00063,True)
def conditioner(b,x,y,z,s=1,colour='h1mat',detail=1,a=0):
 i=len(b.v)
 # Pairs of wall brackets, fan and bent refrigerant line.
 for d in [-.273,.273]:
  b.block(d,.196,0,.041,.04,.481,'anodized')
  b.block(d,.016,0,.057,.382,.042,'tin')
  if detail:b.beam((d,.18,.272),(d,-.054,.023),.03,'tin')
 b.block(0,0,.035,.828,.302,.526,colour)
 if detail:
  b.tube((-.094,-.139,.306),(-.094,-.166,.306),.218,'grey',18)
  b.tube((-.094,-.163,.306),(-.094,-.176,.306),.19,'midgrey',18)
  b.block(.192,-.161,.044,.021,.031,.497,'anodized')
  b.block(.305,-.168,.405,.119,.02,.048,'skyglass')
  for k in range(12):
   z1=(k-5.5)*.0311
   b.block(-.094,-.177,.301+z1,sqrt(.19**2-z1**2)*2,.013,.009,colour)
  b.tube((-.094,-.17,.306),(-.094,-.188,.306),.042,colour,12)
  b.rail([(.395,.017,.211),(.484,.017,.291),(.538,.17,.642),(.505,.261,.685)],.016,'palealum',6)
 else:b.block(-.071,-.158,.125,.428,.031,.358,'pewter')
 place(b,i,x,y,z,a,s)
 count['condenser']+=1
def drainpipe(b,x,y,z,h,high=True):
 p=[(x,y-.161,z+h),(x,y-.137,z+.478),(x,y-.164,z+.317),(x,y-.303,z+.193),(x,y-.337,z+.177)]
 strand(b,p,[.081,.076,.074,.076,.07],'h1pipe',11)
 for z0 in np.arange(.44,h-.171,1.28 if high else 3.72):
  b.cyl(x,y-.146,z+z0,.089,.048,'palealum',10)
  b.block(x,y-.066,z+z0,.033,.153,.034,'h1pipe')
 b.tube((x,y-.334,z+.177),(x,y-.351,z+.171),.056,'h1drain',9)
def gable(b,x,y,z,w,d,rise,mat='slate',flashing='anodized'):
 i=len(b.v);u=w*.5;v=d*.5
 for c in [-1,1]:
  roof0=[(-u,c*v,0),(u,c*v,0),(u,0,rise),(-u,0,rise)]
  if c>0:roof0.reverse()
  b.poly(roof0,mat)
  b.block(0,c*v,-.086,w+.071,.084,.116,flashing)
 for c in [-1,1]:
  b.poly([(c*u,-v,0),(c*u,v,0),(c*u,0,rise)][::c],mat)
 b.beam((-u-.06,0,rise),(u+.06,0,rise),.12,flashing,.108)
 place(b,i,x,y,z)
def rusticate(b,x,y,z,w,h,rr,depth=.124,pitch=.512):
 k=max(2,round(h/pitch));d=h/k
 b.block(x,y+.031,z,w,.073,h,'h1veal')
 for j in range(k):
  c='h1cut'+str(rr.randrange(7))
  b.block(x,y-depth/2+.006,z+j*d+.007,w,depth+.01,d-.012,c)
def teachdoor(b,x,y,z,total,first):
 i=len(b.v);w=total*.5-.041
 c='h1black'if first else 'h1frame'
 b.block(0,.327,-.037,total+.041,.164,3.781,'recess')
 low=2.724 if first else 2.692
 for j in [-1,1]:
  xx=j*(w+.014)/2
  b.block(xx,.197,0,w,.092,low,c)
  if first:
   for k in [-1,1]:b.block(xx+k*(w*.5-.063),.125,.017,.11,.078,low-.033,c)
   for k in range(4):
    f0=.19+k*.602
    b.block(xx,.138,f0,w-.214,.068,.505,'h1black')
    b.block(xx,.11,f0+.037,w-.272,.057,.416,'h1sky6')
    for u in [0,.461]:b.block(xx,.091,f0+.023+u,w-.263,.051,.029,'h1door')
   for k in range(2):
    x2=xx+(k-.5)*.5*w
    for i2 in range(2):b.block(x2,.17,low+.094+i2*.398,w*.5-.061,.048,.336,'h1sky4')
  else:
   b.block(xx,.156,.126,w-.113,.047,low-.27,'h1sky6')
   b.block(xx,.108,1.333,w-.126,.013,.107,'redmetal')
   b.block(xx,.109,.018,w-.026,.042,.114,'anodized')
   for u in [-1,1]:b.block(xx+u*(w/2-.042),.11,.01,.075,.052,low-.017,'palealum')
  u=j*.106
  for h in [.998,1.689]:b.tube((u,.15,h),(u,-.028,h),.018,'h1grip'if first else 'silver',9)
  b.cyl(u,-.027,.903,.021,.874,'h1grip'if first else 'inox',10)
 if not first:b.block(0,.141,low+.109,total,.072,.841,'h1sky5')
 b.block(0,.094,low,total+.068,.141,.097,'h1black'if first else 'anodized')
 for d in [-1,1]:b.block(d*total*.5,.087,0,.068,.147,3.754,c)
 place(b,i,x,y,z)
def teachwing(b,w0,n,first=False,depth=.726,facing=True):
 # Width of the cover varies so the divisions stay aligned with the windows below.
 rr=Random(5899+n*29+int(first)+int(facing)*119)
 w=w0;pitch=w/n;ww=pitch*.5512;wh=2.652 if first else 2.733
 base=1.43;floor=3.987 if first else 4.062
 top=floor*4+1.0
 holes=[];xs=[(i+.5)*pitch-w/2 for i in range(n)]
 for x in xs:
  for i in range(4):holes.append(rectangle(x,base+floor*i,ww,wh))
 punched(b,w,top,holes,'h1soffit' if facing else 'h1linen',depth,z=0)
 b.block(0,.02,-1.93,w,.43,2.471,'h1band')
 for r in range(n+1):
  pw=pitch-ww;xt=r*pitch-w/2
  if r==0 or r==n:xt+=pw*(.25 if r==0 else -.25);pw*=.5
  if facing:rusticate(b,xt,-.01,.562,pw-.007,top-.574,rr,.178,.509)
  else:b.block(xt,-.053,.566,pw-.047,.13,top-.566,'h1stone')
 for j,x in enumerate(xs):
  for k in range(4):
   z0=base+k*floor
   b.block(x,-.033,z0-.198,ww+.095,.141,.181,'h1buff')
   col='h1sky'+str(rr.choice([0,1,2,3,8,9]if k>1 else[1,2,3,4,5,6,7]))
   if facing or k==0:
    frame='h1frame'if first else 'h1pipe'
    framed(b,x,z0,ww,wh,[col,'h1sky'+str(rr.choice([0,1,3,8,9]))],.22,frame,2,(.669,) if first else ((.784,)if k==0 else (.363,.787)), 'h1side',rr.uniform(.21,.683)if rr.random()<.212 else 0,rr.random()<.055,True,.058)
    if k<=(1 if first else 0):
     for c in np.arange(-ww*.5+.059,ww*.5,.116):
      b.block(x+c,-.033,z0-.031,.019,.022,wh+.058,'h1black')
     for h0 in [wh*.174,wh*.682]:b.block(x,-.037,z0+h0,ww+.013,.025,.032,'h1black')
   else:
    b.block(x,.268,z0,ww+.062,.138,wh+.069,col)
    b.block(x,.166,z0,.083,.072,wh,'h1frame')
    b.block(x,.166,z0+.671*wh,ww+.102,.078,.071,'h1frame')
   if k==1 and ((first and j in (1,2,4,5,6,9,10)) or (not facing and j%4==1)):
    conditioner(b,x,-.247,z0-1.103,1,detail=facing)
   if k<3 and j in (1,6)and first and k==0:
    for f in [-1,1]:b.block(x+f*.42,-.041,z0+wh+.421,.038,.09,.439,'palealum')
  count['hall_window']+=4
 for zp,d,h,mat in [(.527,.313,.093,'h1side'),(top-.32,.31,.259,'h1bleach'),(top-.073,.477,.089,'h1stone'),(top,.361,.535,'h1band'),(top+.514,.473,.087,'h1linen')]:
  b.block(0,-.042,zp,w,d,h,mat)
 if facing:
  for i in (3,n-2):drainpipe(b,i*pitch-w*.5,-.199,.18,top+.4)
def entryhall(b,q,hw,first):
 # T3 / 50. Three recessed doorways, no projecting canopy.
 # The two room-height shoulders have only one vertical window axis each.
 rr=Random(3577 if first else 1612)
 pitch=3.415 if first else 3.452;fh=3.987 if first else 4.062
 at=-1.212 if first else -.18;top=4*fh+.901
 i0=len(b.v);w=3*pitch+1.224
 ww=2.112 if first else 2.159
 holes=[]
 for x in (-pitch,0.,pitch):
  holes.append(rectangle(x,.759,ww,3.784))
  for f in range(1,4):holes.append(rectangle(x,1.529+fh*f,ww,2.781))
 punched(b,w,top+2.248,holes,'h1band',depth=2.247)
 for j,x in enumerate((-pitch,0.,pitch)):
  teachdoor(b,x,.233,.773,ww-.083,first)
  for f in range(1,4):
   z=1.529+fh*f
   framed(b,x,z,ww,2.781,['h1sky1','h1sky8','h1sky9'],.184,'h1frame'if first else 'h1pipe',3,(.69,)if first else(.365,.801), 'h1side',bar=.064)
   b.block(x,.015,z-1.17,ww+.041,.155,1.096,'h1band'if first else 'h1buff')
   for v in [z-1.218,z-.113]:b.block(x,-.108,v,ww+.14,.267,.107,'h1stone')
 for i in range(4):
  x=(i-1.5)*pitch
  rusticate(b,x,-.027,.711,pitch-ww-.004,top-.711,rr,.329,.542)
  if not first or i==1:
   colour='palealum' if i not in (1,2)else 'anodized'
   b.block(x,-.383,2.964,.735,.085,.524,colour)
   b.block(x,-.382,2.919,.752,.093,.039,'pewter')
   if i==1:sign(b,'第一教学馆'if first else '第二教学馆',x,-.436,3.298,.601,.139,'h1frame',.012)
   else:sign(b,'大连理工大学',x,-.431,3.316,.479,.088,'h1frame',.009)
   for j in range(3):
    b.block(x,-.431,3.043+.047*j,.294 if j==1 else .398,.008,.013,'h1frame')
   for f in [-1,1]:
    for u in [-1,1]:b.tube((x+.315*f,-.418,3.218+.215*u),(x+.315*f,-.447,3.218+.215*u),.014,'silver',6)
 b.block(0,-.204,top-.075,w+.007,.437,.112,'h1bleach')
 b.block(0,-.198,top+.024,w+.045,.516,.101,'h1stone')
 b.block(0,-.014,top+.109,w-.019,.616,2.108,'h1side')
 b.block(0,-.183,top+2.171,w+.052,.477,.148,'h1stone')
 b.block(0,.223,top+2.267,w+.091,2.139,.155,'h1band')
 b.block(0,-1.364,-.361,w+.227,3.522,1.111,'h1floor')
 for j in range(5):b.block(0,-5.556+.4838*j,.056+(j+1)*.1428-.041,w+.099,.016,.022,'stonecold')
 pave_rect(b,0,-1.471,.772,w+.117,3.213,'grainlight',(.753,.55),1,withbase=False)
 run=2.419
 stepbase(b,0,-5.551,.056,w+.017,run,.714,5,'h1side',hand=False)
 for j in range(5):
  for i in range(11):
   b.block((i-5)*w/11,-5.551+run/5*(j+.5),.056+.714*(j+1)/5-.045,w/11-.0085,run/5-.006,.0472,'grainlight'+str(rr.randrange(6)))
 for side in [-1,1]:
  x=side*(w*.5+.408)
  b.block(x,-3.395,-.336,.839,4.275,1.123,'h1side')
  b.block(x,-3.395,.787,.861,4.278,.064,'h1stone')
  if first or side==1:stair_rail(b,(x,-5.34,.789),(x,-1.721,.789),.851,'anodized',.172)
 if not first:
  # Accessible side approach returning to the western walk.
  bx=-.5*w-.962;run=9.31;ri=.719
  ii=len(b.v)
  b.block(-run/2,0,-.292,run,1.829,.335,'h1stone')
  for id0,(x,y,z) in enumerate(b.v[ii:]):
   if z>0:b.v[ii+id0]=(x,y,z+ri*max(0.,x+run)/run)
  for fg in [-1,1]:stair_rail(b,(-run,fg*.821,.055),(0,fg*.821,.768),.912,'anodized',.135)
  b.block(.639,0,-.177,1.318,1.823,.939,'h1side')
  place(b,ii,bx,-3.533,0)
  # Guard the landing wherever the ramp meets the steps.
  stair_rail(b,(bx,-4.389,.77),(-5.794,-4.389,.77),.92,'anodized',.151)
 place(b,i0,0,at,0)
 bump=1.927 if not first else 1.858
 for side in [-1,1]:
  i0=len(b.v);wid=hw-.5*w
  ww=1.116 if not first else 1.227;wh=2.718
  windows=[(0,1.498+f*fh)for f in range(4)]
  punched(b,wid,top+2.854,[rectangle(x,z,ww,wh) for x,z in windows],'h1buff',depth=bump+1.226)
  for x,z in windows:
   framed(b,x,z,ww,wh,['h1sky5','h1sky1'],.193,'h1pipe' if not first else 'h1frame',2,(.36,.792,),'h1buff')
   if z<2:
    for u in np.arange(-ww*.5+.076,ww*.5,.111):b.block(u,-.013,z,.019,.024,wh,'h1black')
  b.block(0,.051,-1.244,wid+.061,.332,2.753,'h1stone')
  for h0 in (.296,.813,1.288):b.block(0,-.114,h0,wid+.052,.036,.011,'h1side')
  for z0,d0,f0 in [(top-.058,.353,.081),(top+.028,.452,.086),(top+2.668,.719,.19),(top+2.821,.837,.163)]:
   b.block(0,-.084,z0,wid+.189,d0,f0,'h1stone')
  for end in [-1,1]:b.block((wid*.5-.054)*end,bump*.49,.037,.121,bump-.026,top+2.736,'h1buff')
  if side>0:
   b.block(1.547,-.208,5.602,.722,.451,.769,'indigo')
   sign(b,'A1区',1.547,-.445,6.163,.52,.149,'porcelain',.02)
   sign(b,'08'if first else '16',1.547,-.445,5.841,.447,.314,'porcelain',.02)
  place(b,i0,side*(hw-wid/2),-bump,0)
def shell(q,first):
 hallfinishes()
 k=t1 if first else t2
 label='第一教学馆' if first else '第二教学馆'
 group=H1 if first else H2
 w=111.67 if first else 109.52;hw=10.865 if first else 10.977
 d=19.201 if first else 17.69;fh=3.987 if first else 4.062;h=1.+4*fh
 dep=33.497 if first else 31.686
 doc=info(k,'按校方四层与公开轮廓，参考教学馆外立面照片与相邻同年代建筑估建')
 def done(b,n,t,bv=0):
  o=q.put(b,label+' · '+n,group+'/01 · 馆舍',bevel=bv,info=doc)
  rec.take(t,5)
  return o
 rec.chapter(label,'TEACHING HALL '+('I' if first else 'II'),q.xyz(0,4.1,h*.36),131,27,-103 if first else -77,32,8,.24)
 b=Mesh()
 b.block(0,d*.5,-1.306,w-.265,d-1.446,h+1.231,'h1band',top='roof')
 # Cut back the roof so sill lights and the projecting centre never overlap the main slab.
 b.block(0,d/2,-1.63,w+.32,d+.086,2.17,'h1floor')
 b.block(0,d+.737,-.939,22.27,3.414,h+1.017,'h1stone')
 b.block(0,(d+dep)/2,-.718,12.686,dep-d,h+.741,'h1side')
 done(b,'结构与楼梯间','按建筑轮廓先放两翼、楼梯间和北部出挑')
 for side in [-1,1]:
  b=Mesh();width=.5*w-hw
  teachwing(b,width,15,first)
  place(b,0,side*(hw+width/2),0)
  done(b,('西'if side<0 else '东')+'侧大窗',('西'if side<0 else '东')+'翼切真窗洞，逐层装横档、护栏及雨水管')
 b=Mesh()
 for side in [-1,1]:
  i=len(b.v)
  teachwing(b,.5*w-11.135,15,first,facing=False)
  place(b,i,side*(.25*w+5.5675),d,0,pi)
  facade(b,side*w*.5,d/2,.46,d-1.83,5,4,fh,2.626,1.42,side*pi*.5,'h1stone',2,col=False,seed=760)
  facade(b,side*6.384,(dep+d)/2+.937,.5,dep-d-3.,3,4,fh,2.436,1.807,side*pi*.5,'h1linen',2)
  facade(b,side*8.622,d+2.449,.5,4.309,2,4,fh,2.451,1.404,pi,'h1stone',2)
  for i in range(6):
   x=(i-2.5)*(d/6);b.block(side*(w/2+.016),d/2+x,.517,.233,.491,h-.311,'h1stone')
  b.block(side*w*.5,d/2,.05,.174,d,16.961,'h1soffit')
  b.block(side*w*.5,d/2,h-.282,.51,d+.284,.371,'h1cream')
  b.block(side*w*.5,d/2,h+.021,.483,d+.132,.54,'h1band')
  b.block(side*w*.5,d/2,h+.55,.597,d+.319,.086,'h1stone')
 facade(b,0,dep+.022,.566,12.238,4,4,fh,2.651,2.04,pi,'h1linen',2,col=True)
 done(b,'山墙与背立面','延续开间节奏，在次要立面设置室外机')
 b=Mesh();entryhall(b,q,hw,first)
 # Fill foundation under entrance, leaving the edges and lettering clear.
 b.block(0,-1.379 if first else -.763,-1.217,11.82,2.391,1.979,'h1buff')
 done(b,'入口','组装中央门厅、双侧高窗、门楣与阶梯')
 b=Mesh()
 roof(b,0,d/2,h+.01,w-.39,d-.422,'h1bleach','tar',.397)
 roof(b,0,d+1.023,h+.177,22.138,3.088,'h1stone','zinc',.317)
 roof(b,0,(d+dep)/2,h+.168,12.509,dep-d-.051,'h1stone','roof',.483)
 b.block(0,.227,h-.071,21.884,4.149,.642,'h1stone',top='roof')
 b.block(0,d*.862,h,8.976,4.138,1.392,'h1buff',top='tar')
 for r in range(-16,17):
  x=r*(w-1.109)/33
  b.block(x,d/2,h+.044,.107,d-.839,.052,'roof')
 for side in [-1,1]:
  for i in range(12):
   x=(14.453+i*3.473)*side
   b.cyl(x,d-.952,h,.122,.763,'tin',10)
   b.cyl(x,d-.952,h+.763,.167,.093,'silver',10)
  vents(b,side*15.379,d*.632,h+.041,3,1.071,.938)
  b.block(side*43.249,d*.417,h+.037,3.563,1.912,1.517,'h1side')
  grille(b,side*43.249,d*.417-.966,h+.489,2.742,.878,dy=.121,bg='frame')
  b.block(side*43.249,d*.417,h+1.541,3.781,2.079,.196,'concrete',top='roof')
 done(b,'屋檐','接通屋面防水层、压顶和通风井')
 b=Mesh()
 for side in [-1,1]:
  b.block(side*(w/2-.129),d*.5,-1.018,.56,d+.376,1.827,'h1buff')
  b.block(side*8.387,-.579,h+.638,4.939,3.321,2.039,'h1buff',top='roof')
 b.block(0,.85,h+.558,11.698,2.031,1.715,'h1side',top='roof')
 done(b,'中央檐口','补足两处高出屋面的肩墙')
 return w,d
def parkseat(b,x,y,z,a=0):
 # Slender painted steel back and seat slats, curved legs and cast ends.
 i0=len(b.v)
 for pos0 in [-.738,.738]:
  for s0 in [-1,1]:
   p=[(pos0,s0*.241,-.062),(pos0,s0*.211,.068),(pos0,s0*.063,.286),(pos0,s0*.164,.416)]
   strand(b,p,[.036,.034,.043,.034],'h1frame',7)
   b.block(pos0,s0*.241,0,.176,.071,.028,'h1black')
  strand(b,[(pos0,-.158,.411),(pos0,-.222,.638),(pos0,-.181,.671),(pos0,.189,.65),(pos0,.236,.604),(pos0,.227,.419)],.024,'h1black',7)
  strand(b,[(pos0,-.261,.397),(pos0,.195,.393),(pos0,.29,.481),(pos0,.384,.749),(pos0,.381,.918)],.027,'h1frame',8)
 for x1 in [-.865,.865]:
  strand(b,[(x1,-.273,.434),(x1,.242,.451),(x1,.327,.564),(x1,.39,.95)],.018,'h1black',8)
 for yy,zz in [(-.276,.452),(.197,.435),(.302,.522),(.399,.929)]:b.tube((-.878,yy,zz),(.878,yy,zz),.023,'h1black',8)
 for j in range(38):
  x1=(j-18.5)*.046
  strand(b,[(x1,-.262,.45),(x1,.065,.433),(x1,.201,.44),(x1,.296,.521),(x1,.37,.779),(x1,.392,.934)],.013,'h1frame',5)
 place(b,i0,x,y,z,a)
def garden_tiles(b,x,y,z,w,d,rr,dec=.008):
 # The pavers visible at the first hall have a small dog-bone joint.
 # A complementary 12-corner profile means the interlocks fit the adjacent course.
 nx=round(w/.242);ny=round(d/.137);dx=w/nx;dy=d/ny
 for j in range(ny):
  cy=y+(j-ny*.5)*dy
  for k in range(nx):
   cx=x+(k-nx*.5)*dx
   rise=rr.uniform(-.00031,.00031)
   off=0 if j==0 else .021
   off2=0 if j==ny-1 else .021
   pts=[(cx+u*dx,cy+v*dy+dep,z+rise)for u,v,dep in [(.013,.026,0),(.209,.026,0),(.294,.026,off),(.705,.026,off),(.791,.026,0),(.987,.026,0),(.987,.974,0),(.791,.974,0),(.705,.974,off2),(.294,.974,off2),(.209,.974,0),(.013,.974,0)]]
   b.poly(pts,'grainred'+str(rr.randrange(6)))
   count['interlock']+=1
 b.block(x,y,z-.169,w,d,.162,'jointred')

def climber(b,x0,z0,half,y0,rr):
 # Clusters of hand-folded Virginia creeper leaves spread out from the eastern riser.
 # New wood clings to masonry, never crosses a window in the adjacent bay.
 base=(x0,y0+.016,z0)
 pts=[base]
 for j in range(1,29):
  t=j/28
  pts.append((x0-.28+.272*cos(t*7.9)+rr.uniform(-.082,.082),y0-.1*rr.random(),z0+t*14.834))
 strand(b,pts,np.linspace(.035,.006,len(pts)),'bark',6)
 for j in range(48):
  index=rr.randint(3,26)
  x,y,z=pts[index];l=rr.uniform(.181,2.323)
  if 5.197<z<6.548:continue
  far=max(x0-half,x-l);ang=rr.uniform(-1,1)
  points=[]
  for v in range(9):
   t=v/8
   points.append((x+(far-x)*t,y0-rr.uniform(.021,.16),z+sin(t*4)*.107+ang*t*.679))
  strand(b,points,np.linspace(.011,.002,9),'twigshade',4)
  for k in range(36):
   x,y,z=rr.choice(points);u=rr.uniform(-.109,.112);z1=rr.uniform(-.206,.223)
   if x>9.079 and 5.286<z<6.757:continue
   p=(x+u,y-.041,z+z1)
   b.tube((x,y,z),p,.002,'twigshade',3)
   for j2 in range(rr.choice([1,1,3])):
    a0=rr.uniform(-2.512,-.711)
    epiphyte(b,*p,a0,rr.uniform(.061,.157),rr.uniform(.045,.091),rr.uniform(-.171,-.05),'boxleaf'+str(rr.randrange(1,8)),.029)
def aproncourt(q,w,first):
 half=w/2;label='一馆'if first else'二馆';group=(H1 if first else H2)+'/02 · 庭院'
 rec.chapter(label+'门前','THE OLD COURTYARD',q.xyz(0,-7.,4.177),54.22,23,-102,49,8,.26)
 b=Mesh();rr=Random(813 if first else 9271)
 total=box(-half-.394,-23.583,half+.394,.084)
 exclude(q,total.buffer(.58));handwalk(q,total)
 beds=[]
 for sign0 in [-1,1]:
  x=sign0*((half+11.44)/2)
  p=rect(x,-12.859,half-10.892,14.508)
  if not first and sign0<0:p=p-box(-18,-7,-6,-4)
  p=p.buffer(-.29).buffer(.29,quad_segs=3)
  beds.append(p)
  bed(b,p,.218,'park',h=.322,mod=1)
  qp=rect(x,-1.319,half-10.836,2.633);beds.append(qp)
  bed(b,qp,.211,'green',h=.286)
 wide=total-unary_union(beds)
 q.put(b,label+' · 门前花池',group);rec.take('在教室与道路之间分出铺地、树池和草坪',5)
 b=Mesh()
 near=box(-19.57,-23.586,19.57,.131) if not first else box(-13,-23.585,13,.12)
 def schedule(i,j,x,y):
  if j in (-43,-41,-11) or i in (-17,16,-15,14):return 'graindark'
  return 'grainlight' if abs(x)<9 else ('grainlight','grainwarm')
 tessellate(b,wide.intersection(near),.061,.642,.484,schedule,detail=(lambda i,j,x,y:2 if abs(x)<9.33 and y>=-9 else 1),pitch=.0083)
 tessellate(b,wide-near,.06,.614,.423,'grainlight',detail=0,stagger=.5,pitch=.009)
 q.put(b,label+' · 入口铺砌',group)
 rec.take('从门厅中线向两侧排砖，收边处裁成相应轮廓',7)
 b=Mesh()
 # Stair podium, planters and permeable path beyond the main pavers.
 for sign0 in [-1,1]:
  y= -4.522 if first else -3.019
  if sign0>0 or first:
   dx=3.742 if first else 4.185
   p=rect(sign0*(6.341+dx*.5),y,dx,2.216)
   b.extrude(p,-.27,.969,'h1floor','darksoil')
   kerb(b,p,.867,.907,.293,'h1linen','h1stone',.928,1)
   for j in range(9):
    tx=sign0*(6.736+j*(dx-.793)/8)
    clipped_shrub(b,tx,y+rr.uniform(-.22,.282),.679,.69,.621,rr.uniform(.421,.874),['juniper','leaf'],rr,1)
  for j in range(8):
   x=sign0*(13.132+j*5.273)
   hedge(b,x,-1.313,.146,5.34,1.056,.668,0,'h1purp' if j%4<2 else 'hedge',rr,.213)
   if not first and sign0>0 and j==0:continue
   clipped_shrub(b,x,-1.516,.273,1.216,1.547,1.144,['hedge','juniper'],rr,1)
 if first:
  garden_tiles(b,0,-24.411,.058,111.815,1.679,rr)
 else:
  pave_rect(b,0,-24.411,.057,109.571,1.682,'grainred',(.31,.162),0,stagger=.5)
 q.put(b,label+' · 绿篱与花钵',group);rec.take('放置入口抬高花钵、石沿和窗下矮篱',5)
 b=Mesh()
 for side in [-1,1]:
  for i in range(5):
   x=(14.718+i*8.631)*side
   parkseat(b,x,-20.857,.064,0)
  for x in [11.689,30.761,49.042]:
   park_lamp(b,x*side,-18.978,.157,3.634,pi*.41)
  b.block(side*11.473,-20.806,.061,.391,.408,.917,'anodized')
  b.block(side*11.473,-20.806,.741,.412,.423,.132,'h1black')
  b.block(side*11.473,-20.806,.941,.401,.416,.043,'palealum')
 q.put(b,label+' · 长椅、路灯与果皮箱',group)
 rec.take('把铁艺长椅放在步道边，留出通行净宽',6)
 if not first:
  b=Mesh();boxwood()
  if 'twigshade'not in mats:material('twigshade','604932',.68)
  climber(b,10.852,.135,2.773,-2.064,rr)
  q.put(b,'二馆 · 入口东侧藤蔓',group)
  rec.take('在东侧墙面制作细藤和展叶',6)
  sculpture(q,group)
 b=Mesh()
 for sign0 in [-1,1]:
  for j in range(8):
   x=sign0*(13.197+j*5.69);y=rr.uniform(-8.11,-16.71)
   clipped_shrub(b,x,y,.181,1.932,1.933,1.024,['hedge'],rr,0)
  for i in range(6):
   x=sign0*(14.53+i*6.93)
   hedge(b,x,-18.989,.183,6.147,.941,rr.uniform(.587,.774),0,'hedge' if i%2 else 'h1purp',rr)
 q.put(b,label+' · 绿岛',group);rec.take('补入庭院下层的错列灌木与修剪色带',5)
def sculpture(q,group):
 # Rusted feather-like steel fins form an abstract accent; the exact work is not traced.
 b=Mesh();rr=Random(9091)
 x,y=-12.769,-15.107
 b.block(x,y,.168,1.197,.789,.097,'stonecold')
 for j in range(5):
  t=j/4
  b.beam((x+.173*j-.363,y-.172+j*.082,.241),(x-.341+.076*j,y-.082+j*.044,1.379+.283*t),.171,'h1rust',.138)
 for j in range(7):
  x1=x-.289+.067*j;z0=1.227+j*.113
  pts=[(x1,z0),(x1+.21,z0+.199),(x1+.373+1.32*j/6,z0+.216+.091*j),(x1+.571+.598*j/6,z0+.011+.059*j)]
  solid_xz(b,Polygon(pts).convex_hull,y-.103+j*.03,.092,'h1rust' if j%2 else 'h1terra')
 q.put(b,'二馆 · 锈钢羽翼意象',group,bevel=.009,info={'说明':'依据门前照片，仅用原创的抽象钢片表现羽翼轮廓。'})
 rec.take('以锈钢片表现门前羽翼雕塑的轮廓',5)
def oldgrove(q,first=False):
 label='一馆'if first else '二馆'
 group=(H1 if first else H2)+'/03 · 玉兰'
 rr=Random(91+131*first)
 rec.chapter(label+'白玉兰','WHITE MAGNOLIA',q.xyz(0,-7.846,4.383),62.41,23,-97 if first else -131,36,6,.31)
 for side in [-1,1]:
  for j in range(7):
   x=side*(12.911+6.455*j)+rr.uniform(-1.036,1.05)
   y=rr.uniform(-10.932,-8.171)
   H=rr.uniform(5.18,8.493);W=rr.uniform(4.619,6.674)
   yaw=rr.uniform(-pi,pi);seed=2329+side*111+117*j
   lod=0 if first else 1 if j<4 else 0
   if side==1 and j==0 and not first:
    x,y=13.646,-10.328
    H=7.492;W=6.221;yaw=0;lod=3;seed=284
   elif j==0 and not first:lod=2
   tree=pair(q,x,y,.163,'yulan',H,W,seed,yaw,lod,group,active='spring')[0]
   if lod==3:closeup=tree
  rec.take('按春日照片栽植'+('西' if side<0 else '东')+'侧玉兰，开花时保留裸枝',7)
 for side in [-1,1]:
  for j in range(7):
   x=side*(14.162+6.315*j)+rr.uniform(-1.12,1.054)
   y=rr.uniform(-17.951,-14.833)
   if j==0 and not first:continue
   species=rr.choice(['cypress','pine','cedar','pine'])
   h=rr.uniform(6.17,9.175) if species!='cypress' else rr.uniform(3.661,4.223)
   w=h*(.291 if species=='cypress'else .582)
   grow(*q.xyz(x,y,.163),species,h,w,rr.randrange(1,4507),group+'/常绿配植',rr.uniform(-pi,pi),1 if not first and j<3 else 0)
 rec.take('补入常绿松柏与玉兰树后的层次',7)
 if not first:
  rec.chapter('花苞与花蕊','PETALS AND STAMENS',q.xyz(13.646,-12.57,4.744),3.138,4,-83,14,2,.2)
  rec.view=lambda t:(q.xyz(10.812+.588*t,-14.187,5.609+.176*t),q.xyz(11.398,-13.127,5.804),49.95+t*18.8)
  from magnolia import sprig
  sprig(q,group+'/枝头特写',closeup)
 rec.chapter(label+'夏荫','SEASONAL FOLIAGE',q.xyz(0,-5.036,5.093),114,22,-80,17,1,.1)
 setseason(s,'summer')
 rec.take('切换至绿叶期，核对相同树位的两套季相',6,True,True)
def pairhalls():
 onehall();twohall()
def onehall():
 w,d=shell(Q1,True);aproncourt(Q1,w,True);oldgrove(Q1,True)
def twohall():
 w,d=shell(Q2,False);aproncourt(Q2,w,False);oldgrove(Q2)

