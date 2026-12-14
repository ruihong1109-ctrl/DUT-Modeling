"""A smooth local section from the graduate building to the existing north gate.
The access drive meets the angled edge of Software Park Road.
"""
from math import pi,sin,cos
import numpy as np
A=pi-.013625;X=505.205;Y=588.525;Z=31.52
C=cos(A);S=sin(A)
def pos(x,y):return X+C*x-S*y,Y+S*x+C*y
def local(x,y):return (x-X)*C+(y-Y)*S,(y-Y)*C-(x-X)*S
def grade(u,v):
 # Given heights refer to finished stone or asphalt at the crown.
 h=np.interp(v,[-33.,-17.,-11.,-3.,.0,4.,12.,18.,26.,99.,117.,129.,136.,147.,164.,190.],[1.94,1.117,.728,.091,.0,-.037,-.457,-.861,-1.415,-6.471,-7.538,-8.126,-8.29,-8.396,-8.565,-9.067])
 return h-.0117*np.maximum(0.,np.minimum(7.,np.abs(u)-1.1))
def correct(x,y,z):
 u,v=local(x,y)
 east=np.clip((u+21.219)/7.822,0.,1.)
 west=np.clip((17.48-u)/6.753,0.,1.)
 north=np.clip((v+32.839)/12.821,0.,1.)
 south=np.clip((162.416-v)/23.588,0.,1.)
 f=np.minimum(np.minimum(east,west),np.minimum(north,south))
 f=f*f*(3-2*f)
 target=Z+grade(u,v)-np.clip((v+18.2)/2.748,0,1)*np.clip((138.-v)/4.113,0.,1.)*.073
 z=f*target+(1-f)*z
 # Two lower terraces. Keep the basketball court horizontal and the
 # graduate building's front court clear of the approach, even at its edges.
 e=np.clip(np.minimum(np.minimum((u-9.68)/2.84,(67.3-u)/11.3),np.minimum((v-2.2)/12.6,(156.1-v)/19.4)),0,1)
 w=np.clip(np.minimum(np.minimum((-u-10.44)/6.04,(u+132.)/13.),np.minimum((v-3.9)/11.6,(147.-v)/18.8)),0,1)
 e=e*e*(3-2*e);w=w*w*(3-2*w)
 return z*(1-e-w)+23.10*e+24.4948*w
def points():
 for u in [-21.324,-17.94,-15.7,-13.555,-12.8,-11.45,-10.44,-8.166,-5.,-1.1,1.1,5.,8.17,9.595,9.681,10.166,11.189,12.51,13.474,16.703,22.183,28.143,42.612]:
  for v in [-26.,-21.,-18.,-17.,-15.43,-12.,-8.,-4.,-2.,.0,2.45,4.5,11.94,17.46,*np.arange(21.,132.,2.677),134.,136.173,138.2,143.257]:
   yield pos(u,v)

