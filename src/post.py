"""Colour timing, temporal denoise and bloom. RGB in and out of a full-range 8-bit pipe."""
from pathlib import Path
from functools import lru_cache
import ctypes as ct
import numpy as np,cv2,json,os,sys,time
from scipy.interpolate import PchipInterpolator
from editlist import *
V=ct.c_void_p;I=ct.c_int;F=ct.c_float
lib=ct.CDLL(str(Path('env/finish.dylib').resolve()))
lib.colour.argtypes=[V,V,V,V,V,V,V,V,V,I];lib.colour.restype=None
lib.overlay.argtypes=[V,V,V,V,F,I,I,I];lib.overlay.restype=None
cv2.setNumThreads(int(os.getenv('CVTHREADS',2)))
W=1920;H=1080
coords=np.array([0,16,40,72,105,140,174,196,222,244,255])
# output curve, warmth and cool in code values, chroma, corner falloff,
# halation, local contrast and maximum contribution from clean neighbours.
PRESETS={
 'island':([5,11,27,59,99,143,183,210,233,248,253],[2.38,3.73,1.083,.067,.074,.063,1.02]),
 'day':([6,15,36,69,104,142,183,207,231,247,253],[1.334,3.15,1.016,.051,.073,.044,.938]),
 'white':([6,13,31,66,104,143,184,205,228,247,253],[.91,3.4,1.079,.068,.089,.049,1.031]),
 'arch':([8,22,53,91,126,158,188,209,230,247,253],[1.382,3.49,.973,.04,.089,.037,1.072]),
 'interior':([7,18,45,81,115,148,181,202,226,245,253],[.81,2.647,.975,.047,.083,.034,.953]),
 'green':([6,23,54,91,127,159,186,206,228,247,253],[1.17,3.321,.922,.041,.072,.032,1.068]),
 'water':([6,15,39,77,113,153,187,205,230,247,253],[1.883,2.374,.976,.043,.082,.04,1.063]),
 'petal':([6,14,30,66,101,143,182,207,229,247,253],[1.94,3.848,1.07,.075,.111,.044,1.045]),
 'fall':([7,20,51,89,128,162,193,212,234,247,253],[.67,6.083,.947,.061,.102,.04,1.117]),
 'low':([6,17,41,75,110,146,181,202,227,246,253],[1.133,3.96,.954,.062,.126,.036,1.076]),
 'stage':([6,18,46,81,117,149,181,201,225,245,251],[.0,5.624,.894,.056,.159,.029,1.103]),
 'blue':([5,18,43,79,114,150,183,204,229,247,253],[1.247,2.947,.973,.057,.192,.043,1.063]),
 'evening':([4,12,34,72,109,149,184,208,232,247,252],[1.849,1.435,1.087,.101,.168,.064,1.063])
}
CHOICES={'daybreak':'island','axes':'day','april':'petal','wings':'white','hcarch':'white','arcade':'arch','court':'interior','class':'interior',
 'lantern':'interior','rotunda':'interior','openbook':'green','naval':'day','basin':'water','wind':'water','windtip':'water','lakewide':'white',
 'lotus':'petal','scarlet':'petal','flock':'white','cygnus':'white','steps':'white','pedals':'fall','fan':'fall','walk':'fall',
 'track':'white','library':'low','arts':'blue','ivory':'stage','hall':'stage','bochuan':'blue','mirror':'blue','closing':'evening'}
@lru_cache(36)
def settings(key):
 values,p=PRESETS[CHOICES.get(key,'day')]
 lut=PchipInterpolator(coords,values)(np.arange(0,4081)/16.)
 return lut.astype('f'),np.array(p,dtype='f')
@lru_cache(1)
def data():
 x=np.linspace(-1.,1.,W,dtype='f');y=np.linspace(-1.,1.,H,dtype='f')
 r=x[None,:]**2*.563+y[:,None]**2*.437
 shade=r**1.697
 xx,yy=np.meshgrid(np.arange(W,dtype='f'),np.arange(H,dtype='f'))
 original=np.stack((xx,yy),axis=-1)
 flow=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
 flow.setFinestScale(0);flow.setPatchSize(8);flow.setPatchStride(4);flow.setGradientDescentIterations(10);flow.setVariationalRefinementIterations(1)
 return shade,original,flow
def read(key,j):
 p=Path(os.getenv('UNCUT','reel/a'))/key/f'{j:04}.png'
 if not p.exists():return None
 frame=cv2.imread(str(p))
 assert frame is not None and tuple(frame.shape)==(1080,1920,3)
 grey=cv2.cvtColor(cv2.resize(frame,(640,360),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
 return frame,grey
def blend(key,now,before=None,after=None):
 lut,params=settings(key)
 shade,original,flow=data()
 frame,gray=now
 def warp(frame_src):
  if frame_src is None:return
  displacement=flow.calc(gray,frame_src[1],None)
  if not np.isfinite(displacement).all():raise ValueError('invalid flow')
  displacement*=3
  src=cv2.resize(displacement,(W,H),interpolation=cv2.INTER_LINEAR)
  cv2.add(src,original,dst=src)
  return cv2.remap(frame_src[0],src,None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT101)
 left,right=warp(before),warp(after)
 # Two radii for the same light mask. Distant sources are not repainted.
 g=gray.astype('f')
 cloud=np.minimum(78.,np.maximum(g-168.,0)**1.48/7.94)
 small=cv2.GaussianBlur(cloud,(17,17),2.31)
 wide=cv2.GaussianBlur(cv2.resize(cloud,(160,90),interpolation=cv2.INTER_AREA),(25,25),4.44)
 mask=cv2.resize(small,(W,H))*.67+cv2.resize(wide,(W,H))*.49
 soft=cv2.resize(cv2.GaussianBlur(g,(19,19),2.88),(W,H))
 rgb=np.empty_like(frame)
 args=(frame,left,right,lut,mask,soft,shade,params,rgb)
 assert all(x.flags.c_contiguous for x in args if x is not None)
 lib.colour(*(None if x is None else x.ctypes.data for x in args),H*W)
 return rgb
def master(key,f):
 return blend(key,read(key,f),read(key,f-1),read(key,f+1))
def slide(key,seq=None):
 if seq is None:seq=range(registry[key].count)
 lo=seq[0]
 prev,now=read(key,lo-1),read(key,lo)
 for f in seq:
  nxt=read(key,f+1);yield f,blend(key,now,prev,nxt);prev,now=now,nxt
def preview(keys):
 dest=Path('preview/timing');dest.mkdir(exist_ok=True)
 for x in keys:
  key=x.split(':')[0];f=int(x.split(':')[1])if ':'in x else registry[key].count//2
  t=time.perf_counter();a=read(key,f)[0];b=master(key,f)
  thumb=np.vstack([cv2.resize(img,(635,357),interpolation=cv2.INTER_AREA)for img in (a,b)])
  cv2.imwrite(str(dest/(key+'.jpg')),thumb,[cv2.IMWRITE_JPEG_QUALITY,96])
  cv2.imwrite(str(dest/(key+'_full.jpg')),b,[cv2.IMWRITE_JPEG_QUALITY,96])
  print(key,round(b.mean(),3),round(b.std(),3),round(time.perf_counter()-t,4),flush=True)
if __name__=='__main__':
 preview(sys.argv[1:]or[k for _,k,_,_,_ in plan()if k!='closing'])

