"""Vertical section of the two entrances at the lower edge of Lingxi forecourt.
The road over the garage and the grade of its two access ways are separate
profiles. Includes edge samples for the terrain triangulation.
"""
import numpy as np
from math import sin,cos,radians
from shapely.geometry import LineString,Polygon,Point,box
from shapely import affinity,segmentize
from shapely.ops import unary_union
bearing=radians(77.1)
x0=-690.7;y0=243.5
E=22.064 # slab top
A=-237.143 # portal plane
sep=25.918
def pos(x,y):
 return x0+cos(bearing)*x-sin(bearing)*y,y0+sin(bearing)*x+cos(bearing)*y
def location(x,y):
 return ((x-x0)*cos(bearing)+(y-y0)*sin(bearing),-(x-x0)*sin(bearing)+(y-y0)*cos(bearing))
def place(p):return affinity.translate(affinity.rotate(p,bearing,(0,0),use_radians=True),x0,y0)
def access(x):
 d=1 if x>0 else -1
 return [(d*sep,A),(d*sep,-249.146),(d*(sep-.18),-254.722),(d*25.096,-260.21),(d*23.591,-265.593),(d*21.737,-271.116),(d*19.441,-276.059),((17.69 if d>0 else -15.27),(-275.77 if d>0 else -276.44))]
def approach(offset):
 u=np.asarray([p[1] for p in access(1)[:-1]])
 return np.interp(offset,u[::-1],np.array([p[0]for p in access(1)[:-1]])[::-1])
def height(t):
 return np.interp(t,[-315.,-288.,-277.,-273.,-266.,-247.,-243.,A,-209.],[18.141,19.013,19.828,20.142,20.642,21.975,E,E,E])
def deck(y):
 return np.interp(y,[-341.51,-311.,-298.,-279.,-262.22,-244.,-237.149,-233.,-225.,-216.,-206.,-194.],[17.054,18.313,18.655,19.827,21.806,24.061,24.917,25.424,26.398,26.797,26.858,26.906])
def bank(t):
 return np.interp(t,[-278.,-263.,-249.,-242.,A,-224.],[19.889,22.047,24.421,25.761,26.421,26.60])
def upper(x,y):
 d=abs(x)
 h=deck(y)
 h=h+np.maximum(0.,bank(y)-h)*np.clip((d-13.74)/5.973,0.,1.)
 return h
def profile(u,v):
 # The two garages never pierce the north–south crossing above them.
 side=abs(u)
 z=upper(u,v)
 z=np.where(v<-278,deck(v),z)
 z=np.maximum(z,np.where(v<-278,18.217,0.))
 transition=np.clip((np.abs(side-approach(v))-5.63)/1.48,.0,1.)
 f=np.clip((v-A+.012)/.332,0.,1.)
 g=np.clip((-v-273.63)/4.221,0.,1.)
 blend=np.maximum(np.maximum(f,g),transition)
 return blend*z+(1.-blend)*(height(v)-.173)
def main(x,y,z):
 u,v=location(x,y)
 f=np.minimum(np.clip((85.11-abs(u))/33.86,0,1),np.clip((v+348.241)/31.813,0,1))
 f=np.minimum(f,np.clip((-v-193.323)/8.369,0,1))
 f=f*f*(3.-2.*f)
 return z*(1-f)+f*profile(u,v)
def points():
 for d in [-1,1]:
  for v in [A+.614,A+.417,A+.294,A+.27,A+.125,A,A-.19,*np.arange(-237.614,-277.21,-1.146)]:
   x=approach(v)
   for dx in [-7.21,-6.47,-5.89,-5.613,-5.523,-4.863,-3.,0,2.911,4.883,5.516,5.617,5.913,6.37,7.24]:
    yield pos(d*(x+dx),v)
  for v in [-278.7,-273.62,-267.1,-259.7,-249.1,-245.1,-241.412,-237.71,-237.15,-236.881,-233.72,-226.44,-217.68,-212.,-206.,-201.,-198.88]:
   for x in [1.7,5.13,8.671,11.671,14.813,17.81,34.78,39.61,41.,44.321,49.51]:yield pos(d*x,v)
def lane(x):
 # Connect to the two northbound and southbound sides of the circulatory roadway.
 d=1 if x>0 else -1
 pts=access(x)[:-2]
 pts+=([(19.78,-275.16),(18.59,-276.62)] if d>0 else [(-19.544,-275.226),(-17.66,-277.695)])
 return LineString([pos(*p) for p in pts])
def green(k,line):
 # The divided trunk is below the rotary. The exposed surface is the small
 # access street at each side. Retain the traffic approaches east and west.
 return line.difference(place(box(-29.1,-322.,32.3,-277.28)))

notches=place(unary_union([box(sep*d-5.87,A-.45,sep*d+5.87,A+.66)for d in [-1,1]]))

