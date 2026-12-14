"""Dining Hall 5. Entrance on the south face of the main wing, on the uphill side.
The lower wing, stepped parapets, window groups and mechanicals face the DUT hedge."""
from residence import hallred
from masonry import *
from paving import *
import soil
from shapely.affinity import translate
q5=Frame(-226.385,101.601,13.566,pi-1.46663)
# C6 #1 shows the pergola at the SOUTH END of the main bar, occupying the western two thirds of the elevation.
high5=Frame(*q5.xyz(-25.257,6.51,0),q5.a-pi*.5-.02778)
refect=unary_union([high5.pg(box(-11.651,-6.241,11.641,.191)),high5.pg(box(-4.667,-21.618,4.678,-4.876))])
def fifth():
 q=q5;k='544330656';g=LIFE+'/西山 · 第五食堂';hallred()
 brickkit('dinewall',['843a29','9c422c','944831','984f39','7f362c','9e4026','934933','b4523e'],'a76a55',.228,.074,.0072)
 r=Random(45022)
 for key,code,rough,metal in [('refgrey','e1ddd6',.631,.056),('refletter','871d23',.436,.29),('refglass','1b303d',.174,.448),('refwall','9f503d',.671,.04),('refinox','b9c5db',.202,.79)]:
  if key not in mats:material(key,code,rough,metal)
 constrain(refect)
 rec.chapter('西山第五食堂','THE FIFTH DINING HALL',q.xyz(-2,-3,8.17),107,23,-14,36,7,.281)
 def done(b,nm,note,frame=q):
  d=info(k,'外墙形态和银色柱廊按校方照片推定，入口位置、高程和开窗尺寸为估计。')
  d['东侧']='https://news.dlut.edu.cn/info/1022/159115.htm'
  d['入口']='https://xszx.dlut.edu.cn/info/1007/4001.htm'
  d['方位参考']='https://xygzc.dlut.edu.cn/info/1005/10688.htm'
  metres(frame.put(b,'五食堂 · '+nm,g,info=d));rec.take(note,7)
 p=orient(Polygon([q.inv(*v)for v in bldg[k][0].exterior.coords]))
 cc=list(p.exterior.coords)
 b=Mesh()
 b.extrude(p.buffer(.17,join_style=2),-2.37,2.917,'base','stone')
 # Three tall storeys by the grass, four on the high shoulder of the plot.
 upper=p.intersection(box(-50,-10.979,46,25))
 b.extrude(p,.497,12.778,'dinewall','zinc')
 b.extrude(upper,13.256,2.071,'dinewall','zinc')
 for outline,h0 in [(p,13.27),(upper,15.325)]:
  lip=outline.buffer(.058,join_style=2)-outline.buffer(-.24,join_style=2)
  cap=outline.buffer(.103,join_style=2)-outline.buffer(-.292,join_style=2)
  surf=outline.buffer(-.292,join_style=2)
  if h0<14:lip=lip-upper;cap=cap-upper;surf=surf-upper
  b.extrude(lip,h0,.711,'dinewall','tile')
  b.extrude(cap,h0+.696,.098,'grey','aluframe')
  b.extrude(surf,h0-.013,.056,'tar',top='roof')
 done(b,'沿湖体块','第五食堂贴合高差，东墙向观景台形成折角')
 b=Mesh()
 def aperture(x,h,w=1.141,hh=2.37,denim='refglass',front=0.,split=1):
  b.block(x,front-.034,h-.05,w+.234,.182,hh+.106,'dormiron')
  b.block(x,front-.145,h,w,.088,hh,denim)
  for i in [-1,1]:b.block(x+i*(w-.061)*.5,front-.203,h,.062,.079,hh,'frame')
  for z in [h+.046,h+.728*hh,h+hh-.046]:b.block(x,front-.202,z-.036,w,.091,.072,'iron')
  if split:
   for j in range(1,split+1):b.block(x+w*(j/(split+1)-.5),front-.213,h,.052,.095,hh,'iron')
  b.block(x,front-.119,h-.114,w+.371,.412,.097,'dormcut')
 for idx,(a,c)in enumerate(zip(cc,cc[1:])):
  x,y=mid(a,c);w=math.dist(a,c);ang=atan2(c[1]-a[1],c[0]-a[0])
  i=len(b.v)
  if idx==3:
   # L1 #130: three narrow lights and alternating wide recesses.
   for x0,w0,proj,nc,winwidth,up0 in [(-13.588,6.819,1.507,1,3.079,.427),(-7.671,5.008,0,2,1.764,0.),(-1.497,7.342,.897,3,.816,.09),(4.433,3.924,.0,1,2.396,0.),(8.331,3.837,1.026,1,2.306,.284),(13.9,6.888,.0,2,2.212,0.)]:
    if proj:
     b.block(x0,-.5*proj+.019,.327,w0,proj+.047,13.674+up0,'dinewall',top='base')
     b.block(x0,-.5*proj,13.974+up0,w0+.041,proj+.101,.116,'refwall')
    for j in range(3):
     for k0 in range(nc):
      az=x0+(k0-(nc-1)*.5)*w0/nc
      aperture(az,1.102+4.391*j,winwidth,2.816 if winwidth<1.3 else 2.658,r.choice(('refglass','h1sky2','h1sky4','deepglass','tallglass2')),-proj,0 if winwidth<1.3 else 2 if winwidth>2.8 else 1)
   for xx in [-10.087,-5.325,2.328,10.51,16.517]:b.cyl(xx,-.111,.154,.067,13.938,'zinc',8)
  elif idx==4:
   b.block(.512,-.479,.246,8.814,1.062,16.28,'dinewall',top='tin')
   for j in range(3):
    for xx in [-2.213,1.389]:aperture(xx,1.103+j*4.37,2.297,2.622,r.choice(('refglass','h1sky6','tallglass5')),-1.019)
  elif idx==6:
   for l in range(15):
    x0=-10.19+l*1.456
    if not l%2:
     b.block(x0,-.041,1.112,1.476,.221,13.98,'refgrey')
    else:
     b.block(x0,-.073,.121,.705,.27,15.289,'dinewall')
     continue
    for j in range(4):aperture(x0,1.251+3.699*j,1.174,2.571,'refglass',-.143,0)
   b.block(0,-.039,14.724,25.036,.484,1.334,'dinewall')
   from halls import conditioner
   for ix,x0 in enumerate((-10.91,-7.472,-3.081,1.217,4.922,9.012)):
    conditioner(b,x0,-.391,11.967+(.486 if ix%3==0 else .0),.77,'h1mat',0)
  elif idx==7:
   for j in range(4):
    if j==0:
     ribbon(b,-2.681,-.071,.367,6.573,3.307,6,0,'refglass','frame',.077,.692)
     b.block(-2.683,-.953,3.846,7.331,2.599,.221,'whitegranite')
     b.block(-2.615,-.727,-.813,7.962,2.821,1.21,'stone')
     stepbase(b,-2.62,-2.954,.04,7.93,1.082,.361,3,'greystone',hand=False)
    else:
     for xx in [-4.132,-1.146,1.834,4.812]:aperture(xx,1.259+3.724*j,1.663,2.331,'refglass')
  elif idx==10:
   for j in range(4):
    for x0 in np.linspace(-w*.5+1.761,w*.5-1.747,21):
     if j<2 and abs(x0-30)<6.29:continue
     aperture(x0,1.275+j*3.697,1.712,2.083,r.choice(['steelglass','refglass','h1sky4']))
  elif w>7.74:
   m=max(2,round((w-1)/3.422))
   for j in range(4):
    for j0 in range(m):
     xx=(j0-(m-1)*.5)*(w-1)/m
     if idx==0 and (xx<7.641 or xx>12.773):continue
     if idx in (1,2) and j==3:continue
     if idx==1 and abs(xx-1.)<2:continue
     if idx==5:continue
     aperture(xx,1.184+j*3.695,min(1.748,w/m*.54),2.096,r.choice(['refglass','h1sky4','h1sky6']))
  if idx==5:
   for j,ch in enumerate('第五食堂'):
    sign(b,ch,0,-.034,12.386-j*2.015,1.611,1.417,'refletter',.217)
  place(b,i,x,y,0.,ang)
 done(b,'东墙与条窗','沿红砖墙细分四层高窗、三个出挑墙段和竖向楼名')
 b=Mesh()
 for x,y,w,d,h in [(-18.71,-2.525,8.318,6.547,1.734),(-4.33,.221,5.24,6.174,2.912),(18.236,.529,7.87,6.58,1.973),(34.42,12.25,6.7,4.671,2.66)]:
  b.block(x,y,15.346,w,d,h,'dinewall',top='tar');b.block(x,y,15.324+h,w+.428,d+.376,.18,'pewter')
  grille(b,x,y-.5*d,15.78,w*.7,h*.527,dy=.142,bg='inset')
 for j in range(5):
  x=1.842+3.793*j
  for y in [-3.775,6.92]:
   b.block(x,y,15.351,2.73,1.91,.193,'stone')
   b.block(x,y,15.529,2.36,1.721,1.161,'anodized',top='zinc')
   grille(b,x,y-.86,15.673,2.191,.94,dy=.112,deep=.068,cl='tin',bg='inset')
   b.beam((x,y+.862,16.16),(x,y+1.5,16.16),.517,'tin',.411)
   b.block(x,y+1.594,15.343,.521,.52,1.022,'tin')
 done(b,'屋顶设备','依据改造实景补设备百叶、风管和屋面压边')
 u=high5
 rec.chapter('第五食堂南端的银色柱廊','COLONNADE',u.xyz(0,-4.4,8.21),36,15,-107,29,6,.294)
 b=Mesh();hp=3.556
 b.block(0,-.079,.157,20.538,.382,15.94,'refgrey')
 for j,(h,hh)in enumerate([(1.056,1.623),(4.013,3.042),(8.52,3.079),(12.888,1.791)]):
  for i in range(15):
   xx=(i-7)*1.281
   if abs(xx)<3.299 and j==1:continue
   if abs(xx)<3.299 and j==3:h=13.478
   else:h=[1.056,4.013,8.52,12.888][j]
   aperture(xx,h,.563,hh,r.choice(['refglass','h1sky4','tallglass3']),-.279,0)
 ribbon(b,0,-.275,hp,5.891,3.844,6,panel='deepglass',edge='refinox',bar=.092,split=.72,shade=False)
 for x in [-1.882,0,1.882]:
  for sg in [-1,1]:b.cyl(x+sg*.127,-.572,hp+.744,.023,1.328,'refinox',7)
 b.block(0,-1.093,7.452,6.807,2.716,.31,'windowwhite')
 b.block(0,-2.327,7.742,6.848,.312,.773,'refgrey')
 sign(b,'大连理工大学    第五食堂',0,-2.508,8.13,6.244,.464,'dormiron',.071)
 for sg in (-1,1):
  b.block(sg*10.79,-2.407,-.284,.786,5.189,17.161,'dinewall',top='slate')
  b.block(sg*10.884,-4.912,-.318,.602,.451,17.192,'dinewall')
 for ix,x in enumerate([-10.141,-3.397,3.397,10.14]):
  b.cyl(x,-4.252,-.512,.378,17.093,'refinox',32)
  for h in [.032,hp,7.984,12.163,16.117]:b.cyl(x,-4.252,h,.387,.081,'midgrey',32)
 b.block(0,-4.562,16.141,22.128,.989,.743,'dinewall',top='tin')
 for i in range(21):b.block(-10.142+i*1.013,-2.212,16.09,.548,4.725,.432,'refgrey')
 b.block(0,-.521,15.824,20.65,1.04,.288,'refgrey')
 b.block(0,-4.349,15.96,20.62,.741,.212,'refgrey')
 # Skylight slats crown the approach. Recess the solid central soffit away from the front.
 done(b,'入口的四根银柱','按修缮照片安排四根银柱、竖窗、字牌和挑檐',u)
 b=Mesh();deck=6.876
 b.block(0,-2.367,hp-.454,19.882,4.831,.452,'grey',top='cream')
 for x in (-8.38,-5.611,5.611,8.38):
  b.block(x,-2.328,-.648,.461,.65,hp+.327,'refgrey')
 for sign0 in [-1,1]:
  railing(b,(sign0*9.337,-4.732,hp),(sign0*9.337,-.274,hp),1.091,'refinox',1.42)
  railing(b,(sign0*9.332,-4.713,hp),(sign0*(deck*.5-.081),-4.713,hp),1.092,'refinox',1.41)
 last=-20.764
 def zz(x,y):return hp+(.011+soil.floor(*u.xy(x,last))-u.z-hp)*min(1,max(0,(y+4.738)/(last+4.738)))
 for j in range(22):
  ya=-4.74+(last+4.74)*j/22;yb=-4.74+(last+4.74)*(j+1)/22
  v0=len(b.v)
  b.block(0,(ya+yb)*.5,-.336,deck,ya-yb-.005,.337,'stonebrick',top=r.choice(['sandstone','biscuit','limestone','grainwarm0']))
  for ix in range(v0,len(b.v)):
   x,y,z=b.v[ix];b.v[ix]=(x,y,z+zz(x,y))
  for sign0 in [-1.,1.]:
   x=sign0*(deck*.5-.101)
   if j%2==0:b.cyl(x,ya,zz(x,ya)-.036,.051,1.137,'refinox',8)
   for h in [.242,.582,.884,1.091]:b.beam((x,ya,zz(x,ya)+h),(x,yb,zz(x,yb)+h),.051,'refinox')
   if j in (3,10,16,20):b.block(sign0*2.17,ya,-.547,.622,.76,zz(sign0*2.17,ya)+.294,'grey')
 b.block(0,-21.446,hp-.324,7.227,1.418,.389,'stone',top='grainwarm0')
 for j in range(13):
  y=-22.147-j*.346
  b.block(0,y-.173,3.223,7.266,.349,.398+.1597*(j+1),'grey',top='pavers')
 for sg in [-1,1]:stair_rail(b,(sg*3.372,-22.15,3.76),(sg*3.372,-26.557,5.72),1.026,'refinox')
 done(b,'南侧入楼连桥','以梯度过渡衔接高侧门厅和南侧路面',u)
 rec.take('复核湖侧退台与高侧柱廊',7,True,True)

