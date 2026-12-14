"""New north entrance only, west of Haichuan. The service wing on the
west side of the former Hongling Road requires a smooth eastward bend.
The crossfall changes from a gentle ridge to the level median at the booth.
"""
from math import pi,sin,cos
import numpy as np
A=pi+.18076;X=-66.74;Y=485.325;Z=11.79
C=cos(A);S=sin(A)
def bend(v):
 a=np.clip((v-20.36)/42.995,0.,1.)
 b=np.clip((v-75.32)/51.63,0.,1.)
 return -2.72*a*a*(3.-2*a)-1.866*b*b*(3.-2*b)-np.maximum(0.,v-123.421)*.081
def pos(x,y):return X+C*(x+bend(y))-S*y,Y+S*(x+bend(y))+C*y
def local(x,y):
 v=(y-Y)*C-(x-X)*S
 return (x-X)*C+(y-Y)*S-bend(v),v
def grade(u,v):
 h=np.interp(v,[-40.,-25.,-17.,-6.,.0,11.,23.,77.,116.,150.,174.],[.172,.094,.073,.032,.0,-.056,-.152,-.703,-1.108,-1.635,-1.816])
 return h-.0117*np.clip(np.abs(u)-1.1,0.,7.)
def correct(x,y,z):
 u,v=local(x,y)
 f=np.clip(np.minimum(np.minimum((u+19.37)/6.134,(18.7-u)/5.7),np.minimum((v+29.645)/9.461,(160.31-v)/20.33)),0.,1.)
 f=f*f*(3.-2.*f)
 edge=v+17.194+.15486*u
 recessed=np.clip(edge*.728,0,1)*np.clip((138.15-v)/3.819,0.,1.)
 target=Z+grade(u,v)-recessed*.067+.0085*np.exp(-(edge/.878)**2)
 return f*target+(1-f)*z
def points():
 for u in [-18.744,-15.3,-12.54,-10.35,-8.11,-5.,-1.1,1.1,5.,8.11,10.35,12.54,13.58,16.44,18.933]:
  for v in [-24.,-21., -19.1,-17.194-.15486*u-.066,-17.194-.15486*u+.059,-15.,-12.,-8.,-4.,-1.55,0.,2.23,4.39,*np.arange(6.88,135.,2.524),136.41,138.16,142.,151.]:yield pos(u,v)

