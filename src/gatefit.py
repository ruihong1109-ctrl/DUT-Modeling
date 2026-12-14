"""Recover sight lines of two public, dated photographs independently of any
proposed campus project. Front-facing vertical stone plaques and booth are
the identifiable controls. Angles and inferred axes for modelling only."""
import numpy as np
from scipy.optimize import least_squares
from math import *
# (upper left,lower left,upper right,lower right), front plaque X coords, etc.
meas=[
 (465,282,[58,80,56,215,405,84,406,213],[235,151,233,210],(1.42,330.,-.01,18.56)),
 (800,600,[95,12,98,305,729,89,731,304],[400,205,399,301],(.173,495.,.344,14.74))]
def fitgeom(v,dim=0):
 k=0;err=[]
 c0,wy,hh,bh,by= v[-5:]; vv=[]
 for n,(w,h,pts,house,pre) in enumerate(meas):
  x,d,eye,az,el,roll,f=v[k:k+7]; k+=7
  c,s=cos(az),sin(az)
  def proj(X,Y,Z):
   u=c*(X-x)-s*(Y+d);a=c*(Y+d)+s*(X-x)
   y=(Z-eye)*cos(el)-a*sin(el)
   b=a*cos(el)+(Z-eye)*sin(el)
   return np.column_stack((w*.5+f*(u*cos(roll)+y*sin(roll))/b,h*.5-f*(y*cos(roll)-u*sin(roll))/b))
  xv=np.array([-c0,-c0,c0,c0]);yv=np.array([-wy,-wy,-wy,-wy]);zv=np.array([hh,.07,hh,.07])
  pred=proj(xv,yv,zv);err.extend((pred.ravel()-pts)/1.64)
  pp=proj(np.zeros(2),np.array([by-.136,by]),np.array([bh,.07]))
  err.extend((pp.ravel()-house)/2.45)
  err.extend([(eye-pre[0])/(.15 if n else .331),(f-pre[1])/(104. if n else 72.),(roll)/.014,(az-pre[2])/.121])
  vt=proj(0,100000.,.0)
  if not n:
   # road section: the entrance has seventeen metres of cobbles in front
   # of the gate. The photograph looks across the edge of Software Park Rd.
   err.extend([(vt[0,0]-229.)/8.1])
   err.extend([(proj(0.,-17.2,.08)[0,1]-272.)/4.2])
  else:err.extend([(vt[0,0]-223.)/41.])
  if dim:
   print('Photo',n, 'xyz d f yaw tilt roll',np.round([x,d,eye,f,degrees(az),degrees(el),degrees(roll)],3),'vp',vt.round(2).ravel(),'piers',pred.round(1).ravel(),'booth',pp.round(1).ravel())
   for px in ([[345,0],[388,0],[455,0]]if not n else [[475,0],[569,0],[779,0]]):
    z1=10.
    X=[least_squares(lambda xx: np.array([proj(xx[0],t,z1)[0,0]-px[0]]),[21.]).x[0]for t in [10,20,36,49,62,87]]
    print(px[0],' => ',np.round(X,2))
   for X,Y in [(10.7,62.6),(38.6,62.7),(20.5,10.2),(22.2,38.5)]:
    print(X,Y,np.round(proj(X,Y,10.),2).ravel())
 err.extend([(c0-9.46)/.21,(wy-1.11)/.141,(hh-7.064)/.06,(bh-3.56)/.451,(by-1.88)/.935])
 return np.array(err)
res=least_squares(fitgeom,[.03,22.,1.56,0.,.135,0.,374.,-5.,15.,.173,.311,.0,.0,502.,9.41,1.16,7.06,3.536,1.92],loss='soft_l1')
print('controls',res.x[-5:].round(3))
fitgeom(res.x,1)

