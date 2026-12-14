from font_paths import font_path
from site_data import *
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from fontTools.svgLib.path import parse_path
import xml.etree.ElementTree as ET
from functools import lru_cache
from shapely.geometry import LineString
from shapely.ops import unary_union
from shapely.affinity import translate,scale
class Outline(BasePen):
 def __init__(self,g=None):
  super().__init__(g);self.chains=[];self.line=[]
 def _moveTo(self,p):self.line=[p]
 def _lineTo(self,p):self.line.append(p)
 def _curveToOne(self,p,q,t):
  a=np.array([self.line[-1],p,q,t]);self.line.extend(tuple(w@a)for w in self.basis)
 def _closePath(self):
  if len(self.line)>2:self.chains.append(self.line)
  self.line=[]
 def _endPath(self):self._closePath()
 def shape(self):
  out=Polygon()
  for line in self.chains:
   q=Polygon(line).buffer(0)
   if not q.is_empty:out=out.symmetric_difference(q)
  return out
Outline.basis=[np.array([(1-v)**3,3*v*(1-v)**2,3*v*v*(1-v),v**3])for v in np.arange(1,6)/5]
@lru_cache(None)
def font(ttc):
 f=TTFont(ttc,fontNumber=0);return f.getGlyphSet(),f.getBestCmap(),f['head'].unitsPerEm
@lru_cache(None)
def glyph(c,ttc=font_path('STHeiti Medium.ttc')):
 gs,cmap,u=font(ttc)
 if ord(c) not in cmap:return Polygon()
 pen=Outline(gs);gs[cmap[ord(c)]].draw(pen)
 return scale(pen.shape(),1/u,1/u,origin=(0,0))
def sign(b,txt,x,y,z,w,h,m='gold',thick=.07,ang=0,ttc=None):
 out=[]
 for i,c in enumerate(txt):
  if c.isspace():continue
  g=glyph(c,ttc)if ttc else glyph(c)
  if not g.is_empty:
   l,t,r,u=g.bounds;out.append(translate(g,i*1.15-(l+r)*.5,-.45))
 if out:lettermesh(b,unary_union(out),x,y,z,w,h,m,thick,ang)
def lettermesh(b,g,x,y,z,w,h,m,thick=.06,ang=0):
 if g.is_empty:return
 l,t,r,u=g.bounds
 g=scale(translate(g,-(r+l)*.5,-(t+u)*.5),w/(r-l),h/(u-t),origin=(0,0))
 g=g.simplify(min(h*.003,.011),preserve_topology=True)
 n=len(b.v);b.extrude(g,0,thick,m)
 for j in range(n,len(b.v)):
  xx,zz,d=b.v[j];b.v[j]=(x+xx*cos(ang)+d*sin(ang),y+xx*sin(ang)-d*cos(ang),z+zz)
@lru_cache(None)
def wordmark():
 shapes=[]
 for node in ET.parse('ref/logo.svg').iter():
  if not node.tag.endswith('path'):continue
  pen=Outline();parse_path(node.attrib['d'],pen)
  g=pen.shape()
  if g.is_empty:continue
  if g.bounds[0]>73 and g.bounds[3]<53:shapes.append(g)
 if not shapes:return None
 return scale(unary_union(shapes),1,-1,origin=(0,0))
def word(b,x,y,z,w,h,m='gold',thick=.065,ang=0):
 g=wordmark()
 if g==None:sign(b,'大连理工大学',x,y,z,w,h,m,thick,ang)
 else:lettermesh(b,g,x,y,z,w,h,m,thick,ang)
def steps(b,x,y,z,w,run,rise,n,m='pavers',a=0):
 for j in range(n):
  u,v=move2(x,y,a,0,run*(j+.5)/n)
  b.block(u,v,z-.08,w,run/n+.015,.08+rise*(j+1)/n,m,a)
def win(b,x,y,z,w,h,m='glass',fr='enamel',a=0,detail=2,sill=True):
 c,t=cos(a),sin(a)
 def add(dx,depth,dz,W,D,H,col):
  b.block(x+dx*c+depth*t,y+dx*t-depth*c,z+dz,W,D,H,col,a)
 # thickness is measured on the exterior side
 if detail==0:
  add(0,.04,0,w,.105,h,m);return
 add(0,.073,-.035,w+.17,.16,h+.14,fr)
 add(0,.167,.036,w-.045,.042,h-.072,m)
 if detail>=2:
  add(0,.211,0,.06,.067,h,fr);add(0,.211,h*.68,w,.067,.058,fr)
  if sill:add(0,.17,-.115,w+.32,.38,.123,fr)
 if detail>=3:
  for side in (-1,1):
   add(side*(w/2+.07),.204,-.08,.125,.15,h+.2,fr)
  add(0,.212,h+.086,w+.28,.16,.118,fr)
  if w>2.2:
   for f in (-.27,.27):add(w*f,.219,.03,.052,.089,h-.03,fr)
 count['windows']+=1
def facade(b,x,y,z,width,n,floors,floor=3.9,wh=2.15,ww=None,a=0,fr='white',style=2,shade=('smoked','steelglass','deepglass','glass'),col=False,seed=7,start=0):
 rng=Random(seed);pitch=width/n;ww=ww or pitch*.58
 for i in range(n):
  u,v=move2(x,y,a,(i-(n-1)*.5)*pitch,0)
  for j in range(start,floors):
   win(b,u,v,z+j*floor+(floor-wh)*.46,ww,wh,rng.choice(shade),fr,a,style)
 if col:
  for i in range(n+1):
   u,v=move2(x,y,a,(i-n*.5)*pitch,-.13)
   b.block(u,v,z,.35,.43,floors*floor,fr,a)
def gridwall(b,x,y,z,w,h,cols,rows,a=0,fr='frame',gl='skyglass',depth=.13,sub=0,seed=4):
 rng=Random(seed)
 b.block(x,y,z,w,.17,h,gl,a)
 for j in range(rows):
  for k in range(cols):
   if rng.random()<.35:
    u,v=move2(x,y,a,w*((k+.5)/cols-.5),-.10)
    b.block(u,v,z+j*h/rows,w/cols-.04,.042,h/rows-.04,rng.choice(['lakeglass','skyglass','jadeglass','steelglass']),a)
 for i in range(cols+1):
  u,v=move2(x,y,a,w*(i/cols-.5),-.15)
  b.block(u,v,z,depth,.22,h,fr,a)
 for i in range(rows+1):
  u,v=move2(x,y,a,0,-.15)
  b.block(u,v,z+i*h/rows-.05,w,.26,.12,fr,a)
  if i<rows and sub:b.block(u,v,z+(i+sub)*h/rows-.04,w,.185,.075,fr,a)
 count['panels']+=cols*rows
def parapet(b,x,y,z,w,d,m='limestone',h=.54,t=.28,a=0):
 for side in (-1,1):
  xx,yy=move2(x,y,a,side*(w-t)/2,0);b.block(xx,yy,z,t,d,h,m,a)
  xx,yy=move2(x,y,a,0,side*(d-t)/2);b.block(xx,yy,z,w-t*2,t,h,m,a)
def roof(b,x,y,z,w,d,m='chalk',surface='roof',h=.58):
 b.block(x,y,z-.32,w+.65,d+.65,.35,m,top=surface)
 parapet(b,x,y,z,w+.46,d+.46,m,h)
def vents(b,x,y,z,n,w=1.65,d=1.16,a=0):
 for i in range(n):
  u,v=move2(x,y,a,(i-(n-1)*.5)*(w+.42),0)
  b.block(u,v,z,w,d,.93,'zinc',a);b.block(u,v,z+.9,w+.08,d+.08,.11,'silver',a)
  b.cyl(u,v,z+1.01,min(w,d)*.37,.065,'iron',12);b.cyl(u,v,z+1.08,.101,.05,'silver',8)
  for j in range(5):
   b.block(*move2(u,v,a,0,(j-2)*.132),z+1.078,.71,.036,.038,'zinc',a)
def railing(b,p,q,ht=1.16,m='iron',space=1.7,midrail=.5):
 L=math.dist(p,q);ns=max(1,round(L/space))
 for j in range(ns+1):
  x,y,z=mid(p,q,j/ns);b.cyl(x,y,z,.042,ht,m,6)
 for h in [ht,ht*midrail]:
  b.beam((p[0],p[1],p[2]+h),(q[0],q[1],q[2]+h),.062,m,.064)
def slab(b,points,z,h,m,top=None):b.extrude(Polygon(points),z,h,m,top)
identified=set()
def info(k,style='地标建筑 · 依据公开外观重建'):
 identified.add(k)
 p,d=bldg[k];name=d.get('name','');doc=heights.get(name,{})
 return {'原型':name,'描述':style,'平面来源':d.get('source','OpenStreetMap · '+str(k)),'校方楼宇资料':doc.get('url',''),'建成年代':str(doc.get('year','')),'地理参考':'凌水主校区 | 东 +X，北 +Y'}
