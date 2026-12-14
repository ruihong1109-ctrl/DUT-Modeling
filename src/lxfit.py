"""Coordinate readback from the winter view on the university homepage.
Numbers entered in displayed 1268 x 845 frame. A least-squares camera fit
keeps the vanishing point constrained by the front corners of the main library.
The flanking buildings have different survey confidence; use a soft prior."""
import numpy as np
import math
from scipy.optimize import least_squares
from math import *
# Offset along view axis. Camera coordinates relative to the library.
data=[
 [-63.74,-27.526,23.53,441.5,346.4,1.4],[63.74,-27.526,23.53,829.5,346.7,1.4],
 [-33.61,-30.04,28.32,531.7,333.8,.9],[33.61,-30.04,28.32,741.3,334.2,.9],
 [-15.82,-12.26,30.36,582,306,1.5],[15.82,-12.26,30.36,689,306,1.5],
 [-33.61,35.69,28.32,547.8,308.3,2.],[33.61,35.69,28.32,721.4,308.2,2.],
 [-63.74,14.86,23.53,462,328,1.8],[63.74,14.86,23.53,808.,328.,1.8],
 [-33.61,-30.04,2.76,534,411,3.],[33.61,-30.04,2.76,739,411.6,3.],
 [-12.379,-29.356,4.969,596.5,403.0,1.5],[12.379,-29.356,4.969,674.6,403.,1.5],
 [-44.436,-178.32,0,430,585,11.],[55.21,-177.38,0,870,587,19.],
 [-44.436,-121.46,23.4,458.3,416,12.],[55.21,-120.6,25.5,827,417,12.],
 [-44.436,-178.32,23.4,412,476,14.],[55.21,-177.38,25.5,865,476,17.]]
X,Y,Z,U,V,W=np.asarray(data).T
def forward(P,x,y,z):
 D,H,f,a,b,k=P
 depth=(D+y)*cos(a)-(z-H)*sin(a)
 j=((z-H)*cos(a)+(D+y)*sin(a))
 return (x-b)*f/depth+k,422.5-j*f/depth
def cost(p):
 x,y=forward(p,X,Y,Z)
 return np.r_[(x-U)/W,(y-V)/W,(p[5]-634.)/13.,p[4]/7.1]
p=least_squares(cost,[491,81,1373,.206,2.8,634.],loss='soft_l1').x
D,H,f,a,b,k=p
def back(u,v,z=0):
 theta=a+atan((v-422.5)/f)
 y=(H-z)/tan(theta)-D
 x=(u-k)*((D+y)*cos(a)-(z-H)*sin(a))/f+b
 return (round(x,2),round(y,2))
print('fit',p.round(3),'error',np.median(abs(cost(p))).round(3))
for pt in [(590,411,4.2),(555,417,3.7),(598,432,2.76),(560,445,2.76),(687,452,3.5),(588.6,468),(538,469),(521,469),(489,506),(472,545),(731,585),(574,613),(647,644),(633,689),(456,756,-3.7)]:
 print(pt,' -> ',back(*pt))

