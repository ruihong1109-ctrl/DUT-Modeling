"""Inverting three public perspectives. Units in metres. First image cropped at x338 y89.
External dimensions estimated from a restored facade in the university home page,
the library's courtyard view and a pre-renovation image, with the five-floor sheet
and the roof opening used to constrain the fit."""
from math import *
from scipy.optimize import least_squares as solve
import numpy as np
# y=0 where front roof signage sits. The two windows above stairs are outside of the recessed glass.
prior=[
('x1',20.21,1.32),('x2',26.594,1.45),('x3',30.17,1.314),
('h',23.369,1.224),('h2',22.713,1.217),('h3',23.518,1.131),('beam',.867,.329),('rh',4.313,.25),
('y1',3.731,1.24),('y2',7.446,1.461),('y3',49.143,3.351),('xe',44.121,1.791),
('xtab',11.981,1.414),('ytab',-1.42,.818),('ztab',19.592,1.079),('tabw',2.371,.451),('tabh',2.821,.381),
('xhole',13.927,1.521),('yhole',-.816,.813),('zhole',17.41,1.22),('ywall',4.627,1.14),('zwall',8.777,.842),
('xwindow',17.564,1.514),('zwindow',20.938,.912),('zopen',14.321,.96),
('ys',-9.451,1.914),('xs',11.442,1.091),('zm',2.852,.477),('ym',-3.422,1.451),('xs2',4.361,.827),('zt',5.191,.726),('yt',1.571,1.75),
('width0',57.461,1.484)]
base={k:v for k,v,s in prior}
cams=[
[(47.,40.),(-38.,41.),(1.61,1.16),(.928,.8),(1060,426.),(686.,97.),(588.,31.),(.0,.002),(0.,.001)],
[(-11.,16.),(-56.,31.),(.51,.76),(-.267,.55),(651.,442.),(512.,57.),(342.,31.),(.0,.018),(.0,.087)],
[(49.,45.),(-73.,45.),(1.51,1.116),(.752,.59),(789.,472.),(460.,45.),(444.,32.),(.0,.024),(.0,.043)]]
# Coordinates X east / Y north / Z up. azimuth positive toward -X. pitch positive up.
def project(p,x,y,z):
 u,v,h,theta,f,k,l,r,a=p
 depth=(u-x)*sin(theta)+(y-v)*cos(theta)
 t=(z-h)*sin(a)+depth*cos(a)
 dx=f*((x-u)*cos(theta)+(y-v)*sin(theta))/t
 dy=f*(depth*sin(a)-(z-h)*cos(a))/t
 return np.array([k+cos(r)*dx-sin(r)*dy,l+sin(r)*dx+cos(r)*dy])
def target(x1,x2,x3,h,h2,h3,beam,rh,y1,y2,y3,xe,xtab,ytab,ztab,tabw,tabh,xhole,yhole,zhole,ywall,zwall,xwindow,zwindow,zopen,ys,xs,zm,ym,xs2,zt,yt,**_):
 pts={}
 def add(name,p,*v):pts[name]=(p,v)
 def sym(name,x,y,z,uv1,uv2,uv3=(),uv4=(),uv5=(),uv6=()):
  add('L'+name,(-x,y,z),uv1,uv3,uv5);add('R'+name,(x,y,z),uv2,uv4,uv6)
 sym('frame',x1,0.,h,(247,296,1.7),(611,79,1.4),(229,26,5.),(701,72,1.9),(223,297,4.),(469,244,2.7))
 sym('front',x1,0.,.0,(247,597,4.),(611,622,2.),(227,343,7.),(701,340,4.),(226,475,4.),(470,476,3.))
 for i,y in enumerate([514,416,323,228]):
  sym('line'+str(i),x1,0.,beam+(i+1)*rh,(248,539-53.1*i,3.3),(611,y,2.4),(228,276-61*i,3.3),(703,285-49.7*i,3.5))
 sym('column',x2,y1,h2,(225,343,5.),(744,49,1.8),(118,48,7.),(758,95,2.3),(199,302,3.),(524,249,3.6))
 sym('entry',x2,y1,.0,(225,598,4.),(743,627,2.6),(),(758,341,5.),(199,471,4.),(522,475,4.))
 sym('knee',x2,y2,h2,(),(779,85,4.))
 sym('tube',x3,y2,h3,(),(860,46,1.41),(),(770,110,6.),(),(571,237,3.))
 sym('bottom',x3,y2,.0,(),(859,629,2.0),(),(),(),(571,475,2.7))
 for i,(y,a,b) in enumerate(zip((505,401,304,200),(506,398,289,180),(425,380,335,290))):
  sym('rail'+str(i),x2,y1,beam+(i+1)*rh,(),(744,y,2.5))
  sym('band'+str(i),x3,y2,beam+(i+1)*rh,(),(859,a,2.09),(),(),(),(571,b,4.))
 sym('wing',xe,y3,h3,(),(1287,317,2.4),(),(),(),(826,293,5.))
 sym('wingbottom',xe,y3,.0,(),(1287,615,2.5),(),(),(),(827,472,4.))
 sym('join',x3,y3,h3,(),(1070,351,6.),(),(),(),(713,324,3.9))
 sym('wing2',x3,y3,.0,(),(1074,610,8.5),(),(),(),(715,472,4.))
 sym('tab',xtab,ytab,ztab,(279,322,3.),(476,226,2.2),(342,78,2.1),(618,101,1.9),(262,306,3.),(401,288,2.9))
 sym('glass',xwindow,0,zwindow,(266,326,2.),(560,176,1.9),(276,68,3.),(666,103,2.1),(240,318,2.),(442,278,2.1))
 sym('panel',xwindow,.0,.477,(266,592,5.),(560,610,5.),(276,340,4.),(666,335,3.),(240,468,3.),(442,471,3.))
 sym('aperture',xhole,yhole,zhole,(282,373,2.),(526,273,2.),(310,121,1.9),(641,143,2.),(254,335,2.8),(422,316,2.))
 sym('slab',xhole,ywall,zwall,(322,484,3.),(526,448,4.),(315,230,2.),(630,241,2.),(276,394,3.),(420,385,3.))
 sym('office',xhole,ywall,zopen,(322,424,4.),(526,369,4.),(313,174,2.6),(631,193,2.6))
 sym('steps',xs,ys,0,(60,629,2.1),(421,620,7.5),(),(),(157,478,8.),(363,477,6.))
 sym('mid',xs*.707,ym,zm,(184,568,6.),(367,564,6.),(368,312,7.),(587,312,7.))
 sym('top',xs2,yt,zt,(367,527,4.),(431,522,4.),(439,277,3.),(521,278,3.))
 return pts
def unpack(z):
 n=len(prior)
 params={k:v for (k,u,s),v in zip(prior,z[:n])}
 return params,[z[n+i*9:n+i*9+9] for i in range(len(cams))]
def err(z,report=0):
 pr,cam=unpack(z)
 pts=target(**pr)
 rows=[]
 for i,c in enumerate(cam):
  for name,(pt,refs) in pts.items():
   if len(refs)<=i or not refs[i]:continue
   x,y,s=refs[i]
   u,v=project(c,*pt);rows.extend(((u-x)/s,(v-y)/s))
   if report and i==report-1:print('%12s %4d %4d %5.1f %5.1f'%(name,x,y,u-x,v-y))
 return np.r_[rows,(z-start)/weight,(pr['x3']-pr['width0']*.5)/.68,(pr['xe']-pr['x3']-14.26)/1.24]
start=np.array([u for k,u,w in prior]+[u for specs in cams for u,w in specs])
weight=np.array([w for k,u,w in prior]+[w for specs in cams for u,w in specs])
out=solve(err,start,loss='soft_l1',max_nfev=170,x_scale='jac')
z=out.x;v,cp=unpack(z)
def invz(x,y,Z=0,c=None):
 if c is None:c=cp[0]
 u,v,h,theta,f,k,l,r,a=c
 x0=(x-k)*cos(r)+(y-l)*sin(r);y0=-(x-k)*sin(r)+(y-l)*cos(r)
 d=(Z-h)*(cos(a)*f+sin(a)*y0)/(f*sin(a)-cos(a)*y0)
 side=x0*((Z-h)*sin(a)+d*cos(a))/f
 return u-d*sin(theta)+side*cos(theta), v+d*cos(theta)+side*sin(theta)
if __name__=='__main__':
 print(out.nfev,'med',np.median(np.abs(err(z))).round(2))
 print({k:round(float(n),3)for k,n in v.items()})
 for p in cp:print(p.round(3))
 err(z,1)

