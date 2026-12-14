"""Metric section through the running track and tennis steps.
The public photos show two flights on both sides of the eastern stand.
Datum and number of risers here approximate that visible drop.
"""
from math import sin,cos
import numpy as np
WZ=24.436
A=-.234;C=cos(A);S=sin(A)
def xy(x,y):return -825.+C*x-S*y,263.+S*x+C*y
def loc(x,y):return C*(x+825.)+S*(y-263.),C*(y-263.)-S*(x+825.)
def cuts(x,y,z):
 u,v=loc(x,y)
 # Stone and bleacher edges enclose a lower apron. Leave the carriageway beyond
 # the kerb on the existing grade. Raise only the actual berm, down to its foot.
 east=np.where(v<-89.9,53.921,51.192)
 north=87.482
 ramp=np.maximum(np.maximum((u-east)/.368,(-51.513-u)/10.597),np.maximum((v-north)/.68,(-128.485-v)/1.79))
 fade=np.clip(ramp,0.,1.)
 return z*fade+(1-fade)*(WZ-.143)
def seeds():
 for v in np.arange(-132.34,90.71,1.483):
  for u in [-56.6,-51.65,-51.512,-51.407,50.97,51.188,51.301,51.552,51.753,52.207,53.903,54.297,55.03]:yield xy(u,v)
 for u in np.arange(-53.4,55.66,1.611):
  for v in [-130.44,-128.471,-128.182,-90.193,-89.911,-89.881,-89.331,87.461,87.931,88.219,88.689]:yield xy(u,v)

