"""Streetscape, markings, modular components. Local x to right, y to rear."""
from font_paths import font_path
from architecture import *
def site_palette():
 for key,c in {'athletic':'b85a45','ath_blue':'348eac','ath_dark':'1f6d97','ath_sky':'57afbc','ath_soft':'a75543','line':'f8f7e7','tennis':'457cb3','basket':'3863a1','basket_orange':'c56a48','pitchgreen':'558633','pitchlight':'7fa441','tdust':'b9ab87','court_sky':'639dc7','court_blue':'285783','poolblue':'6395b6','darksoil':'574333','mulch':'60442f','midsoil':'836045','earth':'886b54','porphyry':'af675b','darktile':'7c7974','greystone':'b6b1a9','blacktile':'645e56','salmon':'c78773'}.items():
  material(key,c,.69,0,0,.11,1.8,.015)
 for key,c in {'meshgreen':'29564c','grassmetal':'437464','insulator':'5d605c','net':'dee5df','charcoal':'282e35','sportwhite':'d3d4cf','netred':'eb5434','redmetal':'bb3932','steelblue':'3386a3','bottle':'106756','dryreed':'ba9b52','bronzed':'815f3d','cladding':'b6b0a8'}.items():
  material(key,c,.34,.36)
def lay(b,pg,z,m):
 b.extrude(pg,z,0,m,bottom=False)
def stringline(b,pts,width,z,m='mark',loop=False):
 if loop:pts=list(pts)+[pts[0]]
 for p,q in zip(pts,pts[1:]):
  x,y=p;xx,yy=q;dx=xx-x;dy=yy-y;L=hypot(dx,dy)
  if L<.0001:continue
  u,v=-dy*width/(2*L),dx*width/(2*L)
  b.poly([(x-u,y-v,z),(xx-u,yy-v,z),(xx+u,yy+v,z),(x+u,y+v,z)],m)
def rectline(b,x,y,w,d,z,width=.06,m='mark'):
 stringline(b,[(x-w*.5,y-d*.5),(x+w*.5,y-d*.5),(x+w*.5,y+d*.5),(x-w*.5,y+d*.5)],width,z,m,True)
def place(b,i,x,y,z=0,a=0,sc=1):
 if not a and sc==1:
  for j in range(i,len(b.v)):
   u,v,w=b.v[j];b.v[j]=(x+u,y+v,z+w)
  return
 c,t=cos(a)*sc,sin(a)*sc
 for j in range(i,len(b.v)):
  u,v,w=b.v[j];b.v[j]=(x+c*u-t*v,y+t*u+c*v,z+w*sc)
def tilted(b,i,p,axis,ang):
 mat=Matrix.Rotation(ang,3,axis);v=Vector(p)
 for j in range(i,len(b.v)):b.v[j]=tuple(mat@(Vector(b.v[j])-v)+v)
def polygon_beam(b,p,q,w,h,m='pavers',top=None):
 L=math.dist(p,q)
 a=atan2(q[1]-p[1],q[0]-p[0])
 b.block((p[0]+q[0])*.5,(p[1]+q[1])*.5,p[2],L,w,h,m,a,top)
def drawmesh(b,pts,ht=4.2,gates=(),post=2.8,m='meshgreen',dense=False,bar=.05):
 for i,(p,q)in enumerate(zip(pts,pts[1:])):
  L=math.dist(p,q)
  if L<.05:continue
  n=max(1,round(L/post));gate=n//2 if i in gates else -1
  for j in range(n+1):
   x,y,z=mid(p,q,j/n)
   b.cyl(x,y,z-.07,bar,ht+.09,m,7)
   b.cyl(x,y,z-.18,bar*1.91,.29,'concrete',6)
   if j==n or j==gate:continue
   xx,yy,zz=mid(p,q,(j+1)/n)
   for h in [ht,.13,ht*.52]:
    b.beam((x,y,z+h),(xx,yy,zz+h),bar*.93,m,bar*1.01)
   if dense:
    # Woven wire silhouette without a transparent shadow plane.
    k=max(2,round(L/n/.18));u=1/k
    for s0 in range(1,k):
     a0,b0,c0=mid((x,y,z),(xx,yy,zz),u*s0)
     half=.0062*2
     dx=(xx-x)*half*n/L;dy=(yy-y)*half*n/L
     b.poly([(a0-dx,b0-dy,c0+.13),(a0+dx,b0+dy,c0+.13),(a0+dx,b0+dy,c0+ht),(a0-dx,b0-dy,c0+ht)],m)
    for t in np.arange(.35,ht,.26):b.poly([(x,y,z+t),(xx,yy,zz+t),(xx,yy,zz+t+.019),(x,y,z+t+.019)],m)
   else:
    for h in np.arange(.75,ht,.63):b.poly([(x,y,z+h),(xx,yy,zz+h),(xx,yy,zz+h+.022),(x,y,z+h+.022)],m)
def fold_seat(b,x,y,z,angle,m='blue'):
 i=len(b.v)
 b.block(0,0,0,.28,.27,.303,'zinc');b.block(0,0,.286,.45,.477,.115,m)
 b.block(.179,0,.377,.086,.475,.28,m)
 b.block(.194,0,.653,.066,.448,.036,m)
 place(b,i,x,y,z,angle)
def bench(b,x,y,z,a=0,size=1.72,m='teak',back=True,legs='iron'):
 i=len(b.v)
 for dr in [-1,1]:
  loc=dr*size*.34
  b.block(loc,0,0,.077,.5,.05,legs)
  for r in [-.155,.155]:b.block(loc,r,.02,.064,.066,.377,legs)
  b.block(loc,0,.344,.065,.455,.055,legs)
  if back:b.beam((loc,.177,.359),(loc,.285,.875),.051,legs)
 for j in range(5):b.block(0,(j-2)*.096,.392,size,.08,.051,m)
 if back:
  for j in range(3):b.block(0,.17+.022*j,.565+j*.108,size,.044,.096,m)
 place(b,i,x,y,z,a)
def sport_light(b,x,y,z=0,h=10,a=0,n=4):
 i=len(b.v)
 b.cyl(0,0,-.34,.357,.485,'concrete',10);b.cyl(0,0,.105,.236,.165,'graphite',10)
 b.cyl(0,0,.26,.174,h-.25,'silver',10,.084)
 row=3 if n>4 else 2 if n>1 else 1
 cols=ceil(n/row)
 b.block(0,0,h-.82,cols*.62,.104,.084,'graphite')
 b.block(0,0,h-.25,cols*.62,.104,.068,'graphite')
 for u in [-1,1]:b.block(u*(cols*.31-.08),0,h-.82,.072,.09,.97,'graphite')
 for j in range(n):
  c=j%cols;r=j//cols
  xx=(c-(cols-1)*.5)*.61;zz=h+.15-.412*r
  b.block(xx,-.074,zz-.357,.52,.18,.36,'frame')
  b.block(xx,-.174,zz-.328,.462,.032,.321,'sportwhite')
  b.block(xx,-.192,zz-.178,.46,.012,.016,'silver')
  b.block(xx,-.189,zz-.327,.02,.019,.322,'silver')
 place(b,i,x,y,z,a)
def steel_stair(b,x,y,z,w,run,rise,n,m='pavers',a=0,rail='silver',length=1.25):
 # Two open flights around a short rest landing, with beams below the treads.
 i=len(b.v);n0=n//2;run0=(run-length)/n;up=rise/n
 for j in range(n):
  t=(j+.5)*run0+(length if j>=n0 else 0);v=up*j
  b.block(0,t,v-.125,w,run0+.014,up+.125,m)
  b.block(0,t-run0/2,v+up-.028,w+.016,.06,.033,'enamel')
 y0=n0*run0;z0=up*n0
 b.block(0,y0+length*.5,z0-.39,w,length,.39,m)
 for s0 in [-1,1]:
  b.block(s0*(w*.5-.18),y0+length*.5,z0-.545,.45,length+.2,1.02,m)
  railing(b,(s0*(w*.5-.18),y0,z0+.4),(s0*(w*.5-.18),y0+length,z0+.4),.58,rail)
  b.block(s0*(w*.5-.55),y0+length*.5,-z-.27,.45,.607,z0+z+.061,m)
  for u,v,p,q in [(0,y0,0,z0),(y0+length,run,z0,rise)]:
   for xx,width,depth,off in [(s0*(w/2-.19),.428,1.05,.02),(s0*(w*.5-1.22),.36,.428,-.246)]:
    b.beam((xx,u,p+off),(xx,v,q+off),width,m,depth)
   railing(b,(s0*(w/2-.18),u,p+.43),(s0*(w/2-.18),v,q+.43),.59,rail,1.12)
 place(b,i,x,y,z,a)

def pave_palette():
 variants={'grainlight':['c7c4ba','d2cfc4','c2beb2','c9c5bc','cbc7bb','bfbcaf'],'grainwarm':['dac9b4','d7c9b7','e1d3bf','d9cdba','d8cab8','dfd5c8'],'grainrose':['b99383','b98c7c','af8477','b58478','c29180','ba8e7c'],'graindark':['78746e','867e78','796e61','8e857e','857e75','80766b'],'grainred':['ba755b','ac6a56','b27457','a76956','b2644d','ad6955'],'graincream':['e7dac5','e0d7c9','d9cab4','ded0b9','e1d6c1','e3d7c1']}
 for key,r in variants.items():
  for i,c in enumerate(r):
   material(key+str(i),c,.627,.017,0,.22,5.2,.0014)
 material('jointgrey','746d62',.79,.02,0,.2,6.1,.004)
 material('jointred','8a6354',.8,.015,0,.23,8.1,.005)
 material('jointpale','978f80',.82,.025,0,.14,14,.004)
 material('jointlight','b7aea0',.82,.03,0,.2,11,.002)
def paver(b,x,y,z,w,d,clr,gap=.009,cut=.005,thick=.051,mode=1):
 # Independent rectangular paver, chamfered top on the hero layer. Z is finished level.
 i=len(b.v);u=(w-gap)*.5;v=(d-gap)*.5
 if not mode:
  b.poly([(x-u,y-v,z),(x+u,y-v,z),(x+u,y+v,z),(x-u,y+v,z)],clr);count['paver']+=1;return
 if mode==1:b.block(x,y,z-thick,w-gap,d-gap,thick,clr)
 else:
  for a,c,h in ((u,v,z-thick),(u,v,z-cut),(u-cut,v-cut,z)):
   b.v.extend(((x-a,y-c,h),(x+a,y-c,h),(x+a,y+c,h),(x-a,y+c,h)))
  for k in range(4):
   a=i+k;q=i+(k+1)%4
   b.face((a,q,q+4,a+4),clr)
   b.face((a+4,q+4,q+8,a+8),clr)
  b.face((i+8,i+9,i+10,i+11),clr);b.face((i+3,i+2,i+1,i),clr)
 count['paver']+=1
def pave_rect(b,x,y,z,w,d,palette='grainwarm',size=(.84,.56),mode=1,rule=None,stagger=0,grout='jointpale',seed=43,withbase=True):
 n=max(1,round(w/size[0]));m=max(1,round(d/size[1]));px,py=w/n,d/m
 if withbase:b.block(x,y,z-.138,w,d,.127,grout)
 rng=Random(seed)
 for j in range(m):
  yy=y+(j-(m-1)/2)*py
  offset=((j*stagger)%1)*px
  for i in range(-1 if offset>.003 else 0,n):
   xmin=max(0.,i*px+offset)
   xmax=min(w,(i+1)*px+offset)
   if xmax-xmin<.036:continue
   xx=x-w/2+(xmin+xmax)*.5
   k=rule(xx,yy,i,j) if rule else palette
   if not k:continue
   clr=k+str(rng.randrange(6)) if k.startswith('grain')else k
   paver(b,xx,yy,z+rng.uniform(-.00051,.00051),xmax-xmin,py,clr,mode=mode)
@lru_cache(None)
def university_mark():
 pp=[]
 for node in ET.parse('ref/logo.svg').iter():
  if not node.tag.endswith('path')or not node.attrib.get('d'):continue
  pen=Outline();parse_path(node.attrib['d'],pen)
  g=pen.shape()
  if not g.is_empty and g.bounds[2]<74.5:pp.append(g)
 if not pp:return Polygon()
 return scale(unary_union(pp),1,-1,origin=(0,0))
def seal(b,x,y,z,r,ang=0,m='white',base='indigo',thickness=.07):
 p=(x-cos(ang-pi/2)*thickness,y-sin(ang-pi/2)*thickness,z)
 b.tube(p,(x,y,z),r,base,64)
 g=university_mark()
 if not g.is_empty:lettermesh(b,g,x,y,z,r*1.912,r*1.912,m,thickness*.284,ang)
def tight_text(b,txt,x,y,z,w,h,m='iron',thick=.038,ang=0):
 fpath=font_path('Supplemental/Arial.ttf')
 pen=0;out=[]
 for c in txt:
  if c==' ':pen+=.322;continue
  pg=glyph(c,fpath)
  if pg.is_empty:continue
  mn,bottom,mx,top=pg.bounds;out.append(translate(pg,pen-mn,0));pen+=mx-mn+.07
 if out:letterm=unary_union(out);lettermesh(b,letterm,x,y,z,w,h,m,thick,ang)

