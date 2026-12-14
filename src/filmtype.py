"""The typographic treatment for the 180 s silent-readable display version."""
import json,os,math,sys,time,cv2
import xml.etree.ElementTree as ET
from fontTools.pens.basePen import BasePen
from fontTools.svgLib.path import parse_path
from lettering import *
from post import lib,master,registry
from scipy.ndimage import gaussian_filter
from functools import lru_cache
class Lines(BasePen):
 def __init__(self):super().__init__(None);self.every=[];self.row=[]
 def _moveTo(self,p):self.row=[p]
 def _lineTo(self,p):self.row.append(p)
 def _curveToOne(self,c1,c2,b):
  a=self.row[-1]
  parts=max(6,min(55,round((math.dist(a,c1)+math.dist(c1,c2)+math.dist(c2,b))*1.21)))
  for t in np.arange(1,parts+1)/parts:
   u=1-t
   self.row.append(tuple(a[i]*u**3+3*u*u*t*c1[i]+3*t*t*u*c2[i]+b[i]*t**3 for i in (0,1)))
 def _closePath(self):
  if len(self.row)>=3:self.every.append(self.row)
  self.row=[]
 def _endPath(self):self._closePath()
@lru_cache(8)
def badge(w):
 k=max(8,w/282.*4)
 surface=np.zeros((round(74.13*k),round(282*k)),np.uint8)
 for el in ET.parse('ref/logo.svg').iter():
  if not el.tag.endswith('path'):continue
  p=Lines();parse_path(el.attrib['d'],p)
  if p.row:p._closePath()
  cv2.fillPoly(surface,[np.round(np.asarray(a)*k).astype(np.int32)for a in p.every],255,lineType=cv2.LINE_AA)
 m=Image.fromarray(surface).resize((w,round(w/282.*74.13)),Image.Resampling.LANCZOS)
 n=Image.new('RGBA',m.size,(255,253,244,255));n.putalpha(m)
 return n
def cubic(u):
 u=max(.0,min(1.,u));return u*u*(3.-2.*u)
def fade(t,t0,t1,attack=.58,release=.61):
 return min(cubic((t-t0)/attack),cubic((t1-t)/release))
def spread(alpha,blur=6.,drop=2.9):
 h,w=alpha.shape
 a=cv2.resize(alpha,(w//4,h//4),interpolation=cv2.INTER_AREA).astype('f')/255.
 a=cv2.GaussianBlur(a,None,max(.65,blur/4))
 a=cv2.resize(a,(w,h),interpolation=cv2.INTER_LINEAR)
 a=np.roll(a,round(drop),axis=0)
 return np.ascontiguousarray(a)
class Overlay:
 def __init__(self,pic,shade,xy):
  n=np.array(pic)
  self.xy=xy
  self.alpha=n[:,:,3].copy()
  self.ink=n[:,:,:3][:,:,::-1].copy()
  self.shade=np.ascontiguousarray(np.minimum(.933,shade+.532*spread(self.alpha,5.47,2.22)+.437*spread(self.alpha,14.,5)),dtype='f')
 def put(self,im,amount=1.):
  if amount<.0001:return
  x,y=self.xy;h,w=self.alpha.shape
  if (x<0 or x+w>1920 or y<0 or y+h>1080):raise ValueError((self.xy,w,h))
  ptr=im[y:,x:].ctypes.data
  lib.overlay(ptr,self.ink.ctypes.data,self.alpha.ctypes.data,self.shade.ctypes.data,float(amount),w,h,im.strides[0])
def xy(w,h):return np.meshgrid(np.arange(w,dtype='f'),np.arange(h,dtype='f'))
def pad(w,h):
 im=Image.new('RGBA',(w,h),(0,0,0,0));return im,ImageDraw.Draw(im)
PEARL='#fffcf3';GOLD='#f5d8a1';MUTED='#e8eae8'
CAPTIONS={
 'axes':('主楼','MAIN BUILDING',.63,4.737),
 'hcarch':('海川楼','HAICHUAN BUILDING',.483,4.446),
 'rotunda':('海涵楼','HAIHAN BUILDING',.364,4.143),
 'openbook':('修齐路','XIUQI ROAD',.553,3.835),
 'basin':('船模拖曳水池','SHIP MODEL TOWING TANK',.516,4.847),
 'redbridge':('修远路桥','XIUYUAN ROAD BRIDGE',.419,4.097),
 'lakewide':('凌水湖','LINGSHUI LAKE',.46,4.334),
 'walk':('西山银杏路','GINKGO AVENUE  ·  XISHAN',.73,5.528),
 'track':('刘长春体育馆','LIU CHANGCHUN GYMNASIUM',.557,4.611),
 'library':('令希图书馆','LINGXI LIBRARY',.516,4.548),
 'arts':('学生文化中心','STUDENT CULTURAL CENTER',.523,4.874),
 'bochuan':('伯川图书馆','BOCHUAN LIBRARY',.429,3.871),
}
@lru_cache(24)
def caption(key):
 cn,en,a,b=CAPTIONS[key]
 w,h=1080,580
 pic,d=pad(w,h)
 x,y=xy(w,h)
 shade=.453*np.clip(1.-(x/(w-2))**1.16,0,1)**2*np.clip(y/h,0,1)**1.126
 shade+=.246*np.exp(-((x-219)/350)**2-((y-404)/124)**2)
 line(d,124,391,cn,'title',54,PEARL,5.21,stroke=1,outline=PEARL)
 d.line((126,427,174,427),fill=GOLD,width=2)
 line(d,193,434,en,'semi',19,PEARL,2.81)
 return Overlay(pic,shade,(0,500))
@lru_cache(4)
def beautiful(choice=0):
 p,d=pad(1920,1080);x,y=xy(1920,1080)
 if choice==0:
  shade=.286+.196*np.exp(-((x-960)/785)**2-((y-505)/275)**2)
  line(d,960,556,'凌水流光','title',144,PEARL,25,'c',stroke=2,outline=PEARL)
  d.line((673,623,761,623),fill=GOLD,width=2)
  d.line((1160,623,1248,623),fill=GOLD,width=2)
  line(d,960,635,'大连理工大学 · 凌水主校区','sans',28,PEARL,4.12,'c')
 elif choice==1:
  shade=.157+.458*np.clip((1-x/1920),0,1)**1.41*np.clip(y/897,0,1)+.096*np.exp(-((x-361)/504)**2-((y-791)/217)**2)
  d.line((134,651,207,651),fill=GOLD,width=3)
  line(d,234,663,'大连理工大学 · 凌水主校区','sans',34,PEARL,3.95)
  line(d,129,826,'凌水流光','title',135,PEARL,19,stroke=2,outline=PEARL)
  line(d,137,891,'DALIAN UNIVERSITY OF TECHNOLOGY','med',21,PEARL,4.62)
 else:
  shade=.381+.08*np.cos((y/1080-.5)*3.14)
  line(d,960,433,'DALIAN UNIVERSITY OF TECHNOLOGY','semi',23,GOLD,6.243,'c')
  line(d,961,592,'凌水流光','black',130,PEARL,24,'c')
  line(d,960,678,'大连理工大学    凌水主校区','sans',32,PEARL,3.3,'c')
 return Overlay(p,shade,(0,0))
@lru_cache(1)
def finale():
 p,d=pad(1920,1080);x,y=xy(1920,1080)
 shade=.294+.223*np.exp(-((x-960)/798)**2-((y-527)/273)**2)+.375*np.clip((y-893)/187,0,1)
 ins=badge(662)
 p.alpha_composite(ins,((1920-ins.width)//2,383))
 d.line((735,640,832,640),fill=GOLD,width=2)
 d.line((1088,640,1185,640),fill=GOLD,width=2)
 line(d,960,651,'凌水主校区','sans',32,PEARL,9,'c')
 line(d,960,972,'校园三维重建     /     地图数据 © OpenStreetMap contributors     ·     openstreetmap.org/copyright','sans',21,MUTED,.273,'c')
 return Overlay(p,shade,(0,0))
def title_frame(key,j,im,choice=1):
 t=(j+.5)/30
 # At the two largest exposure changes allow about half a second for the
 # change in illumination. There is no retiming or duplicated input frame.
 a=1.
 if key=='walk':a=1.+.102*cubic((t-6.89)/.61)
 if key=='track':a=.911+.089*cubic(t/.58)
 if key=='hcarch':a=1.-.064*cubic((t-5.55)/.45)
 if key=='arcade':a=1.+.078*(1.-cubic(t/.412))
 if a!=1.:
  levels=np.arange(256,dtype='f')/255.
  cv2.LUT(im,np.rint((levels+(a-1.)*levels*(1.-levels)*2.05)*255.).astype('uint8'),dst=im)
 if key in CAPTIONS:
  a,b=CAPTIONS[key][2:];amt=fade(t,a,b)
  if amt>0:caption(key).put(im,amt)
 if key=='daybreak':
  beautiful(choice).put(im,fade(t,.547,5.98,.897,.88))
  amount=cubic(t/.741)
  if amount<1:cv2.addWeighted(im,amount,im,0.,4.4*(1.-amount),dst=im)
 if key=='closing':
  finale().put(im,fade(t,1.371,7.435,.936,.57))
  amount=cubic((7.5-t)/.847)
  if amount<1:cv2.addWeighted(im,amount,im,0.,4.4*(1.-amount),dst=im)
 return im
if __name__=='__main__':
 dest=Path('preview/titles');dest.mkdir(exist_ok=True)
 for k in sys.argv[1:]or ['daybreak','closing','hcarch','walk','basin']:
  j=min(88,len(list((Path('reel/a')/k).glob('????.png')))-2)
  im=master(k,j)
  for q in (range(3)if k=='daybreak'else [0]):
   if k=='closing':j=112
   y=title_frame(k,j,im.copy(),q)
   cv2.imwrite(str(dest/(k+str(q)+'.jpg')),y,[cv2.IMWRITE_JPEG_QUALITY,96])
  print(k,j,flush=True)
