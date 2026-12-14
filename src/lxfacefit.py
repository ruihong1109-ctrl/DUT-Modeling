"""Long-lens readback with cropped principal point. Coordinates in the official 1920 x 458 photo."""
from math import *
from scipy.optimize import least_squares as fit
import numpy as np
# half-width measured from x=956.5, y from the top edge
ref=[(33.61,-30.04,28.32,414,66,1),(17.468,-30.04,25.791,215,98,1.4),
 (12.379,-29.356,24.61,153,111,1.4),(31.779,-30.04,25.41,391.5,100,2.2),
 (12.379,-29.356,4.97,151.5,358,3.),
 (63.74,-27.526,23.515,763,125,2.4),(48.072,-27.526,23.515,568,125,4.),
 (10.236,-20.625,17.69,120,208,1.7),(10.236,-20.625,13.447,120,258,1.7),
 (5.022,-21.5,9.22,60.2,303,1.5),(5.022,-21.5,4.969,60.2,354,1.5),
 (15.82,-12.26,30.36,195,44,6.)]
X,Y,Z,U,V,W=np.array(ref).T
def fwd(P,x,y,z):
 D,H,f,a,k=P
 depth=(D+y)*cos(a)-(z-H)*sin(a)
 j=((z-H)*cos(a)+(D+y)*sin(a))
 return x*f/depth,k-j*f/depth
def err(p):
 x,y=fwd(p,X,Y,Z)
 return np.r_[(x-U)/W,(y-V)/W,(p[4]-229.)/192.,(p[1]-2.)/1.61]
t=fit(err,[190,2.1,2024.,.078,229.],loss='soft_l1').x
D,H,f,a,k=t
print('face',t.round(3),'error',np.median(abs(err(t))).round(3))
for y in [-30.,-37.,-40.,-42.,-50.,-60.,-70.,-80.,-90.,-100.]:
 x0,z=fwd(t,1,y,0.)
 print('Y=%3d m 1m=%5.2f px. u0=%5.1f mid=%5.1f. edge=%.2f parterre=%.2f badge=%.2f'% (y,x0,z,fwd(t,1,y,2.757)[1],496/x0,246/x0,131/x0))
print([round(float(x),1)for x in err(t)])

