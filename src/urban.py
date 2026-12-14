"""Context and everyday campus buildings. Elevation keys, independent outer and
courtyard skins, flashed roofs, entrances, and service volumes in metric coordinates."""
from masonry import *
from halls import hallfinishes,conditioner
import soil,re,hashlib
from dataclasses import dataclass
from collections import Counter
from shapely.affinity import translate
from shapely import make_valid
loaded=set()
groups=Counter()
def seed_for(tag):return int(hashlib.sha1(str(tag).encode()).hexdigest()[:7],16)
def walls():
 if 'campusBrick'in mats:return
 hallfinishes()
 for name,col,f in [('campusBrick','913e30 a74934 904432 98402d a84e35 954535 ab4834 b0523f','b88975'),('duskBrick','7f4737 794233 8b4735 8f4835 8b4132 9c5342 874431 9b523b','9f7564'),('ochreBrick','ad6d50 ad6145 ae6750 ba674a b26e4e ae6a54 bc654c c0795c','c5977b'),('hillsideTile','cabaaa c6bcb2 d4c8b5 c5ba9a ddd2b7 dbd0bd d5c59d ebe1c7','b9ae9f'),('greyBrick','909284 949389 a19f94 9e9e91 a2a199 8d8d85 ababa2 b6b5a6','bcbcb6')]:
  brickkit(name,col.split(),f,.239,.0794,.0073)
 for k,c in {'sodium':'f1c99f','iris':'91acc4','dawn':'bfd1d5','silk':'e1ded1','lace':'ceccd4','alpine':'e5e7e5','alpine2':'bbc6cf','elm':'cdc9b8','eastWall':'d3b5a2','eastBase':'9d938c','eastApron':'ceb6a8','sandcoat':'b19579','blueSlate':'485767','tileSienna':'995143','ceramic':'c7b9b2','paneStar':'d3dacb','sdark':'293e50'}.items():material(k,c,.524,.053,0,.116,4.22,.009)
 for j,c in enumerate('243845 3b505d 374d5e 374e5a 41576c 4d646f 425363 3b5060 56738a 7791a5 657d89 5d727d 798b9a 5b7382 32464c 4a5c60 919792 738486'.split()):
  material('skyPane'+str(j),c,.166,.394,0,.061,3.117,0,True)
 for j,c in enumerate('957d72 b59c85 ccc6b6 d2beab ded6bf b59072 b48367 d1bfa1 c1b596 978576 eaebda c0c1b6 cfa88f'.split()):
  material('courtWall'+str(j),c,.717,.021,0,.211,.389,.014)
@dataclass
class Order:
 floors:int
 storey:float
 pitch:float
 width:float
 window:float
 finish:str
 frame:str
 sill:str
 roof:str
 family:str
 entrance:bool=True
 assumed:bool=False
 variant:int=0
labelids={'后勤办公楼':'1381605732','三束实验室4号楼':'233806548','厚兴楼':'R19045796','体能训练中心':'1384290225'}
heightfix={'1381605722':4,'1381605721':4,'277569053':11,'277569369':13,'277568930':12,'277569291':2,
 '1381605735':3,'1381605730':1,'1381605729':2,'1381605727':4,'1381605728':4,'1381605732':4,
 '1381605744':7,'1381605738':3,'1381605739':2,'1381605718':8,'1381605742':4,'1381605743':5,
 '300180522':2,'1384290223':6,'233806536':3,'233806513':5,'1384296481':2,'219032067':12,'1381605725':5,
 'R2898296':3,'1384290231':3,'1384296474':6,'1384296475':6,'1381605753':11,'277569362':5,'277569519':9,
 '1384290225':3,'233806548':4,'543818292':5,'219032047':3,'1381605746':3,'1384296480':3,'1384296478':3,
 '1381605759':5,'1381605758':5,'1384296482':4,'1384290222':3,'1381605754':11,'1381605752':11}
def order(k,pg0,d,ctx=False):
 name=d.get('name','');tag=d.get('building','')
 doc=heights.get(name,{})
 if not doc:
  doc=heights.get(next((n for n,f in labelids.items()if f==k),''),{})
 n1=re.search(r'(?:地上|主体|前楼|共)?\s*(\d+)\s*层',doc.get('floors')or '')
 n2=re.search(r'^(\d+)',str(d.get('building:levels','')))
 n=int(n1.group(1)) if n1 else int(n2.group(1))if n2 else 0
 certified=n>0
 if k in heightfix:n=heightfix[k]
 x,y=pg0.centroid.coords[0]
 area=pg0.area
 rd=Random(seed_for(k))
 def param(n0,dh,p,w,h,f,fr,ledge,roof0,style,door=True):
  return Order(max(1,n or n0),dh,p,w,h,f,fr,ledge,roof0,style,door,not certified,rd.randrange(7))
 if '经理学院' in name:
  if n>=9:return param(13,3.636,3.276,.638,.664,'elm','aluframe','grey','slate','tall')
  return param(4,4.123,3.312,.695,.627,'hillsideTile','frame','white','slate','neighbour')
 if k in ('W1','W2','W3','W4'):
  return param(5,4.45 if k!='W2' else 4.827,3.067,.602,.676,'silk','frame','alpine2','zinc','clinical',k!='W4')
 if k=='1381605735':return param(3,6.821,4.281,.731,.428,'duskBrick','frame','sdark','blueSlate','lab')
 if tag=='house':return param(2,3.293,3.163,.518,.576,'sandstone','ivorytile','chalk','redtile','house')
 if '西山' in name and '舍' in name:
  f=rd.choice(('duskBrick','campusBrick','ochreBrick'))
  if k in ('1384296474','1383545737'):f='campusBrick'
  return param(6,3.238,3.482,.544,.545,f,'enamel','cream','blueSlate','westDorm')
 if '博留' in name and not '餐厅' in name:
  return param(8 if k not in ('277569208','277568570')else 6,3.343,3.553,.614,.603,'campusBrick','alpine','white','grey','international')
 if '北山' in name or '东山' in name or (tag=='dormitory'and not k.startswith('WD')):
  return param(6,3.193,3.294,.511,.553,rd.choice(['ochreBrick','campusBrick','eastWall']),'enamel','windowwhite','slate','res')
 if k[:2]=='WD' and d.get('style')=='dormnew':
  storey=((51.60 if n==13 else 30.0)-1.794)/n if k in ['WD00','WD01','WD02','WD03','WD04','WD05'] else 3.665
  return param(12,storey,3.627,.659,.608,'duskBrick' if k[:3]=='WD0' else 'campusBrick','frame','highsteel','tar','newDorm')
 if k=='WDH':return param(3,5.483,3.364,.638,.708,'duskBrick','frame','highsteel','zinc','food')
 if k=='WD11':return param(4,5.815,3.832,.577,.668,'duskBrick','frame','highsteel','roof','food')
 if k=='WD13':return param(3,6.11,4.21,.416,.613,'duskBrick','frame','highsteel','roof','arena')
 if not name or ctx:
  sz=2 if area<220 else 5 if area<420 else 6
  h=rd.choice((sz,sz,sz+1,sz))
  return param(h,3.102,3.396,.594,.534,'courtWall'+str(rd.randrange(13)),'enamel','cream',rd.choice(['tar','zinc','blueSlate','redtile','tileSienna','tileSienna']),'hood',area>372)
 if name.startswith('知')or '西部' in name or '医工' in name or name in ('综合教学2号楼','海映楼','海晖楼','海宇楼','建筑艺术馆','科技园大厦','研究生教育大楼','后勤办公楼','工程力学楼','学生创新实践中心','海晏楼'):
  return param(5,4.021,3.733,.778,.611,rd.choice(['campusBrick','campusBrick','duskBrick']),'frame','slate','roof','new')
 if name.startswith('厚')or any(c in name for c in ['六角楼','山上礼堂','大工食府','海洋工程研究所','网络与信息化中心','校史馆','博物馆']):
  return param(4,3.746,3.601,.557,.593,'hillsideTile','windowwhite','silk','slate','historic')
 if any(q in name for q in ('食堂','商店','餐厅','购物','店','超市')):
  return param(3,4.036,3.552,.764,.64,'duskBrick','frame','windowwhite','zinc','food')
 if any(q in name for q in ('实验','训练','池','研究所','测试','起重','创新实验','中心 · 实验','操场'))and n<=4:
  return param(2,5.248 if n>1 else 9.294,4.029,.705,.581,rd.choice(['greyBrick','hillsideTile','plaster']),'frame','aluframe','blueSlate','lab')
 return param(5,3.796,3.618,.631,.573,rd.choice(['hillsideTile','plaster','greyBrick','ivorytile','cream']),'frame','alpine','zinc','campus')

def gridded(b,x,z,w,h,mat,y=-.055):
 # Tangent along +X, outward face toward -Y.
 t=.5*w
 b.poly([(x-t,y,z),(x+t,y,z),(x+t,y,z+h),(x-t,y,z+h)],mat)
def lightbay(b,r,x,z,w,h,fr,sill,depth,style,detail=1,light=False):
 # A chamfered reveal, exterior sill and separate sash glass. Detail 0
 # retains the frame and solar shade silhouette at district scale.
 idx=r.randrange(1,13 if style in ('new','lab')else 17)
 if r.random()<.359:idx=r.choice([1,2,4,5])
 gl='skyPane'+str(idx)
 if light and r.random()<.143:gl='sodium'
 if not detail:
  gridded(b,x,z-.066,w+.165,h+.128,fr,y=-.056)
  gridded(b,x,z,w,h,gl,y=-.071)
  if w>1.92:gridded(b,x,z,.071,h,fr,y=-.078)
  return
 if detail>1:
  b.block(x,-.059,z-.047,w+.193,.188,h+.158,fr)
  b.block(x,-.153,z,w,.061,h,gl)
  b.block(x,-.113,z-.147,w+.39,.476,.131,sill)
  y=-.194
  if r.randint(0,7)==0 and w>1.2:
   drape=r.uniform(.119,.541)*h
   gridded(b,x,z+h-drape,w,drape,'elm',y)
  for k0 in [-.228,.228]if w>2.327 else [0.]:
   b.block(x+k0*w,y,z,.071,.078,h,fr)
  b.block(x,y,z+.694*h,w,.086,.08,fr)
 else:
  # Solid four-sided return avoids a floating pane on end views.
  y0=-.018;y=-.132;dx=w/2+.078;dz=h+.114;z1=z-.044
  p=[(x-dx,z1),(x+dx,z1),(x+dx,z1+dz),(x-dx,z1+dz)]
  for i,(xx,zz) in enumerate(p):
   u,v=p[(i+1)%4]
   b.poly([(xx,y,zz),(xx,.017,zz),(u,.017,v),(u,y,v)],sill if i==0 else fr)
  gridded(b,x,z1,w+.156,dz,fr,y)
  gridded(b,x,z,w,h,gl,y-.012)
  for xx in [-.213*w,.213*w] if w>2.423 else [0.]:
   gridded(b,x+xx,z,.067,h,fr,y-.022)
  gridded(b,x,z+h*.723,w,.06,fr,y-.034)
  if style in ('historic','westDorm','lab'):b.block(x,-.116,z-.089,w+.259,.368,.102,sill)
 count['windows']+=1
def rooftop(b,p,h,style,det,r,k):
 # Inset ledge follows both courtyard and exterior rings.
 cage=p.buffer(-.229,join_style=2,mitre_limit=2.138)
 if cage.area<.4:return
 lip=p.buffer(.036,join_style=2,mitre_limit=2.1)-cage
 b.extrude(lip,h-.013,.474,style.finish,style.sill,bottom=False)
 ring=p.buffer(.117,join_style=2,mitre_limit=2.1)-p.buffer(-.27,join_style=2,mitre_limit=2.1)
 b.extrude(ring,h+.433,.147,style.sill,'grey',bottom=False)
 if style.family in ('westDorm','res','historic','house','hood') and len(p.interiors)==0 and p.area/p.minimum_rotated_rectangle.area>.872 and style.roof not in ('zinc','tar'):
  rect=p.minimum_rotated_rectangle
  v=list(rect.exterior.coords)
  a,c=max(zip(v,v[1:]),key=lambda pair:math.dist(*pair))
  u=atan2(c[1]-a[1],c[0]-a[0]);x,y=rect.centroid.coords[0]
  w=math.dist(a,c);d=rect.area/w
  if w/d>=1.18:
   st=len(b.v);dz=min(3.047,d*.149)
   corners=[(-w/2-.136,-d/2-.11,h+.541),(w/2+.136,-d/2-.11,h+.541),(w/2+.136,d/2+.11,h+.541),(-w/2-.136,d/2+.11,h+.541)]
   ridge=[(.5*(w-d*.75)*sg,0,h+.541+dz)for sg in (-1,1)]
   b.poly([*corners[:2],ridge[1],ridge[0]],style.roof)
   b.poly([*corners[1:3],ridge[1]],style.roof)
   b.poly([*corners[2:],ridge[0],ridge[1]],style.roof)
   b.poly([corners[3],corners[0],ridge[0]],style.roof)
   b.beam(*ridge,.202,'slate',.183)
   for j,v in enumerate(corners):
    b.beam(v,corners[(j+1)%4],.146,style.sill,.165)
    b.beam(v,ridge[int(j in (1,2))],.139,style.roof,.176)
   if det:
    for i in range(max(1,round((w-d*.85)/1.754))):
     u0=-.5*(w-d*.85)+i*1.754
     for sg in [-1,1]:b.beam((u0,sg*d*.5,h+.546),(u0,0,h+.558+dz),.066,style.roof,.059)
   place(b,st,x,y,0,u)
   return
 if p.area<110 or style.family in ('lab','house'):return
 base=p.buffer(-1.156,join_style=2)
 if base.is_empty:return
 occupied=[]
 for i in range(min(13,max(1,round(p.area/(296. if det else 552.))))):
  ok=False
  for j in range(24):
   hw,hd=(r.uniform(3.899,6.7),r.uniform(3.1,5.238)) if i==0 else (r.uniform(1.,2.29),r.uniform(.841,1.943))
   low,s0,high,t=base.bounds
   x,y=r.uniform(low,high),r.uniform(s0,t)
   fp=box(x-.5*hw,y-.5*hd,x+.5*hw,y+.5*hd)
   if base.contains(fp) and not any(fp.distance(obj)<.518 for obj in occupied):
    ok=True;occupied.append(fp);break
  if not ok:continue
  if not i:
   hh=r.uniform(1.61,2.94)
   b.block(x,y,h-.01,hw,hd,hh,style.finish,top=style.roof)
   b.block(x,y,h+hh-.014,hw+.272,hd+.272,.19,'grey',top='slate')
   if det:grille(b,x,y-.5*hd,h+.318,hw*.573,hh*.613,dy=.17,bg='inset')
  else:
   b.block(x,y,h-.014,hw+.11,hd+.11,.237,'concrete')
   b.block(x,y,h+.198,hw,hd,.947,'anodized',top='pewter')
   if det:
    b.cyl(x,y,h+1.141,min(hw,hd)*.335,.046,'frame',9)
    for j in range(4):b.block(x,y-hd*.494,h+.332+j*.184,hw*.849,.04,.085,'midgrey')


def loops(pg):
 for ring in (pg.exterior,*pg.interiors):
  for a,c in zip(ring.coords,ring.coords[1:]):
   w=math.dist(a,c)
   if w<.06:continue
   x,y=mid(a,c);ang=atan2(c[1]-a[1],c[0]-a[0])
   yield x,y,w,ang
def entrancebay(b,r,w,h,style,surface,det):
 # Front recessed entry and sill at grade. Only regular openings where an
 # approach would cross an already occupied part of a complex plan.
 if w<2.877:return
 col=style.frame;w=min(w,7.64)
 hh=min(3.78,h*.832);wh=min(w-.788,5.83)
 b.block(0,-.21,.222,w-.24,.635,hh,style.sill)
 if det:
  ribbon(b,0,-.61,.27,wh,hh-.169,max(4,round(wh/.93)),0,'smoked',col,.073,.739,.097,r.randint(1,183),False)
  for sg in (-1,1):b.cyl(.17*sg,-.772,.972,.032,1.162,'silver',6)
 else:b.block(0,-.623,.268,wh,.197,hh-.125,'smoked')
 depth=2.346 if w>5.6 else 1.916
 b.block(0,-depth*.5+.07,hh+.218,w+.49,depth,.286,style.sill,top=style.roof)
 b.block(0,-depth*.5+.081,hh+.476,w+.56,depth+.112,.118,'grey')
 b.block(0,-depth*.5,-1.3,w+.473,depth+.32,1.56,'stone',top='grey')
 rise=.26-surface
 if rise>.06 and rise<2.4:
  n=max(1,ceil(rise/.171));step=rise/n
  for i in range(n):
   b.block(0,-depth-.346-i*.341,surface-.859,w*.893,.365,.86+rise-i*step,'stonebrick',top='pavers')
 if w>5.8:
  for sg in (-1,1):
   b.block(sg*(w*.5-.263),-depth+.386,.199,.375,.352,hh+.029,style.sill)
   if det:b.block(sg*(w*.5-.263),-depth+.168,2.683,.186,.112,.471,'warmstrip')
def choosefront(p,q,style):
 can=[]
 for x,y,w,ang in loops(p):
  if w<8.69:continue
  f=Frame(*q.xyz(x,y,0),q.a+ang)
  p0=Point(f.xy(0,-3.34))
  if p0.distance(bunion)<2.67 or p0.distance(waters)<1.083:continue
  flow=roadpg.distance(p0)
  grade=abs(soil.floor(*f.xy(0,-2.86))-q.z)
  score=min(64,w)-min(flow,41)*.854+7*cos(ang+q.a)-grade*23
  can.append((score,x,y,w,ang))
 if not can:return
 return max(can)[1:]
def skin(b,p,q,style,r,det=1,ignore=None):
 h=style.floors*style.storey+.286
 front=choosefront(p,q,style)if style.entrance and det else None
 shades=style.family in ('res','westDorm','international','newDorm','hood','house')
 for ix,(x,y,w,ang)in enumerate(loops(p)):
  if w<2.3 or (ignore and ignore(x,y,w,ang,ix)):continue
  i0=len(b.v)
  door=front==(x,y,w,ang)
  edge=.462 if w>5.52 else .335
  wide=w-2.*edge
  n=max(1,round(wide/style.pitch));pitch=wide/n
  if pitch<1.152:continue
  ww=min(pitch-.459,style.width*pitch);hh=style.window*style.storey
  if ww<.61:continue
  if style.family=='newDorm':
   dh=style.storey
   base=2 if style.floors>9 else 1
   b.block(0,-.157,.073,w+.17,.353,dh*base,'chalk',top='ledge' if 'ledge' in mats else 'silver')
   b.block(0,-.22,dh*base+.034,w+.143,.526,.261,'chalk')
   b.block(0,-.107,h-.137,w+.167,.39,1.429,style.finish)
   if w>11.:
    for j in range(n):
     x0=(j-(n-1)*.5)*pitch
     if w<21. and j not in (1,n-2):continue
     for z0 in range(style.floors):
      z=.427+z0*dh
      m='skyPane'+str(r.randrange(5,14))
      if z0<base:
       b.block(x0,-.363,z+.153,ww*.832,.107,dh-.533,m)
       b.block(x0,-.442,z+dh-.58,ww,.185,.115,'chalk')
      elif z0==style.floors-1:
       b.block(x0,-.149,z+.398,pitch-.608,.302,dh+.476,'sdark')
       b.block(x0,-.323,z+.552,pitch-1.227,.073,dh-.215,m)
      else:
       b.block(x0,-.097,z+.039,ww+.315,.219,dh-.613,m)
       b.block(x0,-.249,z+.732,ww+.313,.093,.068,'frame')
       if det:b.block(x0,-.235,z+.113,.083,.092,dh-.685,'silver')
       b.block(x0,-.243,z+.032,ww+.39,.223,.186,'highsteel')
    for j in range(n+1):
     x0=(j-n*.5)*pitch
     if j in (0,n)or (n>6 and j%6==0):b.block(x0,-.229,dh*base+.196,.33,.552,h+1.059-dh*base,style.finish)
   if door:entrancebay(b,r,min(5.327,wide*.562),style.storey,style,0.,det)
   place(b,i0,x,y,0.,ang)
   continue
  if style.family=='clinical':
   dh=style.storey
   b.block(0,-.195,h-.276,w+.174,.47,.521,'chalk')
   if w>11:
    for j in range(n):
     xx=(j-(n-1)*.5)*pitch
     keep=(n>=11 and j in (n//2-1,n//2,n//2+1))
     if keep:
      b.block(xx,-.152,.387,pitch+.019,.324,h-.69,'sdark')
     for f in range(style.floors):
      if door and abs(xx)<3.38 and f==0:continue
      z=dh*f+.331
      if keep:
       b.block(xx,-.341,z+.269,pitch-.061,.088,dh-.483,'skyPane'+str(r.randrange(1,6)))
       for sg in [-1,1]:b.block(xx+sg*pitch*.201,-.387,z+.271,.064,.075,dh-.381,'frame')
      else:lightbay(b,r,xx,z+.737,ww,hh,style.frame,'alpine2',.1,'new',det)
     if not keep and w>=16.35 and (not door or abs(xx)>3.1):
      b.block(xx-ww/2-.253,-.187,.141,.316,.631,h-.117,'silk')
   else:
    b.block(.761,-.054,.213,w*.473,.137,h-.571,'elm')
   if w>22 and style.floors>=4:
    for j in range(n+1):
     xx=(j-n*.5)*pitch
     b.block(xx,-.048,h+.189,.278,.71,1.513,'silk')
    b.block(0,-.059,h+1.595,n*pitch+.32,.792,.213,'alpine2')
  elif style.family=='tall':
   # Pale trusses and the deep rectangular screened slot at the crown of
   # the towers behind the Alumni Centre, as seen from the lake.
   b.block(0,-.101,.147,w-.02,.52,h+.154,'alpine2')
   for j in range(style.floors):
    z=.27+j*style.storey
    b.block(0,-.146,z,w-.03,.687,.37,'alpine')
    for ix0 in range(n):
     xx=(ix0-(n-1)*.5)*pitch
     if door and abs(xx)<3.613 and j==0:continue
     z0=z+.51
     b.block(xx,-.377,z0,pitch*.669,.091,style.storey*.76,'skyPane'+str(r.randrange(6,14)))
     if det:
      gridded(b,xx,z0,.073,style.storey*.76,'white',-.462)
      gridded(b,xx,z0+1.844,pitch*.697,.081,'white',-.474)
     if r.random()<.689:gridded(b,xx,z0-.066,pitch*.746,.46,'pewter',-.477)
   for j in range(n+1):
    u=(j-n*.5)*pitch
    b.block(u,-.236,.104,.493,.862,h+.367,'alpine')
   b.block(0,-.177,h-.38,w,.732,3.59,'inset')
   for j in range(n*2+1):
    b.block((j-n)*pitch/2,-.712,h-.33,.264,1.496,3.612,'frame'if j%2 else 'slate')
   for j in (-1,1):b.block(j*(w-.816)*.5,-.316,.21,1.122,2.038,h+3.128,'alpine')
   b.block(0,-.511,h+2.946,w+.519,2.64,.534,'highsteel')
   b.block(0,1.07,h-.128,w,2.143,3.558,'alpine2',top='zinc')
  else:
   if style.family in ('lab','new','international','neighbour','food')and w>7.78:
    cadence=1 if style.family in ('lab','neighbour','food')else 3 if style.variant%2 else 2
    for j in range(0,n+1,cadence):
     x0=(j-n*.5)*pitch
     if door and abs(x0)<3.45:continue
     b.block(x0,-.153,.223,.364 if w<40 else .459,.446,h-.032,style.finish if style.family=='new' else style.sill)
    if style.family in ('food','new','neighbour') and det:
     for j in range(1,style.floors+1):
      ht=.246+j*style.storey
      b.block(0,-.132,ht-.264,w-.023,.235,.174,style.sill)
   if style.family in ('historic','westDorm','house'):
    b.block(0,-.087,h-.486,w+.146,.221,.266,style.sill)
    b.block(0,-.132,style.storey+.011,w+.121,.256,.156,style.sill)
   if style.family in ('westDorm','res','international','newDorm') and n>=7:
    for j in range(0,n,4):
     x0=(j-(n-1)*.5)*pitch
     if door and abs(x0)<3.451:continue
     b.block(x0,-.144,.212,ww+.527,.407,h-.164,style.sill if style.variant%3==1 else style.finish)
   for j in range(n):
    x0=(j-(n-1)*.5)*pitch
    wing=shades and style.family!='house'and n>=7 and j%4==0 and (not door or abs(x0)>=3.451)
    if style.family=='westDorm' and w<22 and n>3 and j not in (1,n-2):continue
    if style.family=='house' and w<7.1 and j==n-1:continue
    for f in range(style.floors):
     if f==0 and door and abs(x0)<min(3.485,wide*.397)+.5*ww:continue
     z=.239+style.storey*f+(style.storey-hh)*(.451 if style.family!='lab'else .47)
     start=len(b.v)
     lightbay(b,r,x0,z,ww,hh,style.frame,style.sill,.128,style.family,det)
     if wing:
      place(b,start,0.,-.361,0.)
      if det:
       b.block(x0,-.417,z-.15,ww+.522,.837,.141,style.sill)
       b.block(x0,-.797,z+.728,ww+.38,.088,.051,style.frame)
       for j1 in range(7):b.block(x0+(j1-3)*(ww+.322)/6,-.773,z-.072,.043,.04,.816,style.frame)
     elif det>=1 and shades and style.family!='house' and (j+f*4+style.variant)%5==1 and ww<pitch-.843:
      if det==2:conditioner(b,x0+ww*.5+.461,-.218,z+.118,.796,'h1mat',0)
      else:b.block(x0+ww*.5+.436,-.274,z+.086,.787,.489,.582,'alpine2')
    if det and j%6==0 and n>5:
     xx=x0-.5*pitch
     if door and abs(xx)<3.793:continue
     b.cyl(xx,-.268,.184,.064,h+.14,style.sill,7)
     for f in range(style.floors):b.block(xx,-.141,.913+f*style.storey,.101,.307,.046,'pewter')
  if door:
   xf,yf=move2(x,y,ang,0,-2.919);grade=soil.floor(*q.xy(xf,yf))-q.z
   entrancebay(b,r,min(6.556,wide*.772),style.storey,style,grade,det)
  place(b,i0,x,y,0.,ang)
def record_block(k,label,group,q,mp,sty,det=1,md=None,restricted=None,src=None):
 r=Random(seed_for(k));b=Mesh()
 for p in mp:
  p=orient(p.simplify(.075),1.)
  hh=sty.floors*sty.storey+.28
  lip=p.buffer(.147,join_style=2,mitre_limit=1.5)
  base=min([soil.floor(*q.xy(*v))for v in p.exterior.coords]+[q.z])-q.z-1.042
  b.extrude(lip,base,.333-base,'eastBase','stone')
  b.extrude(p,.294,hh-.294,sty.finish,sty.roof)
  if det and sty.family in ('lab','historic','food','new','neighbour'):
   b.extrude(p.buffer(.118,join_style=2,mitre_limit=2)-p.buffer(-.025),.284,.29,'sandstone','silver',False)
  rooftop(b,p,hh,sty,det,r,k)
  skin(b,p,q,sty,r,det,restricted)
 data={'参考编号':k,'分区类型':sty.family,'模型层数':sty.floors,'推定层高':sty.storey,
 '层数说明':'按同类建筑或照片推定' if sty.assumed else '参考校方楼宇资料或地图标签','依据':'https://www.openstreetmap.org/copyright'}
 if md:data.update(md)
 if src:data['外观参考']=src
 ob=metres(q.put(b,label,group,info=data))
 groups[sty.family]+=1
 if k in loaded:raise ValueError('duplicate '+k)
 loaded.add(k)
 return ob
def division(k):
 p,d=bldg[k]
 x,y=p.centroid.coords[0]
 n=d.get('name','')
 if '经理学院'in n:return '北岸校外建筑'
 if x<-456:return '西部教学区'
 if '西山'in n or x<-50 and y<0:return '西山生活区'
 if not n:return '校园邻里'
 if y>561:return '北山生活区'
 if x>507 and y>2:return '东山与博留'
 if y<-220 and x<476:return '主楼两侧'
 if x>=477 and y<5:return '东部教学区'
 if y>242:return '北部教学区'
 return '中心教学区'
def block(k,det=1,group=None,style=None,restricted=None,src=None):
 walls()
 p,d=bldg[k];x,y=p.centroid.coords[0]
 q=Frame(x,y,ground(k))
 sty=style or order(k,p,d)
 nm=d.get('name','')or '街区 · '+k
 if not group:
  field=division(k)
  zone={'西部教学区':WEST,'西山生活区':LIFE,'北山生活区':LIFE,'校园邻里':CITY,'北岸校外建筑':CITY,'东山与博留':EAST,'主楼两侧':AXIS,'东部教学区':EAST,'北部教学区':NORTH,'中心教学区':CENTRE}[field]
  group=zone+'/'+field
 mp=list(parts(translate(p,-x,-y)))
 data=info(k,'按地图轮廓和可得层数重建，非特写立面按所属区域推定。')
 return record_block(k,nm,group,q,mp,sty,det,data,restricted,src)
northside=['1381605721','277569053','277569369','277568930','277569291','1381605722']
def beyond():
 rec.chapter('北岸天际线','THE NORTHERN SKYLINE',(-118.,354.,21.),274.63,21,-81,27,4,.177)
 for ix,k in enumerate(northside):
  if k in mgrOutline:
   if k=='277569369':
    from northview import tower
    tower(k)
   else:
    ob=block(k,1,src=bldg[k][1]['source'])
    ob['层数说明']='高新区2023年第17号规划公示图中标注的现状建筑层数。平面向软件园路近似配准。'
    ob['现场参考']='https://www.cbead.cn/zjzdy/yxzdy.htm'
  else:block(k,1 if ix<3 else 0,src='https://news.dlut.edu.cn/info/1292/115224.htm')
  if ix in (0,2,5):rec.take(['校友交流中心北侧补齐院落轮廓','参照湖岸照片恢复两栋塔楼的顶部阴影和竖向分格','补充校外背景楼体、层间窗带和屋顶'][[0,2,5].index(ix)],6)
 rec.chapter('第五食堂以西','THE WESTERN RIDGE',(-315.,36.,26.),226.,29,-29,39,4,.201)
 for k in ['1383545737','1384296474','1384296475','543818290','1384290235','1384290234','1383539387','1384290233','1384290236','1383545736','1384290232']:
  block(k,1)
  if k in ('1384296475','1384290234','1384290232'):rec.take('沿山坡调整成排宿舍的窗带和坡屋顶 · '+bldg[k][1]['name'],6)
 rec.take('对照西山宿舍位置，核对山坡上、下两层入口',6,True,True)

