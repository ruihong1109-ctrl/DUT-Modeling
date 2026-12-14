"""Contour-fit the pebbles to each other using a planar power diagram.
Each pebble is contained in an individual convex cell. Its shoulder is rounded
inside that cell and the underside is buried in the mortar bed.
"""
from math import *
import numpy as np
from scipy.spatial import cKDTree
from random import Random
def clipped(poly,nx,ny,q):
 out=[];a=poly[-1];d0=nx*a[0]+ny*a[1]-q
 for b in poly:
  d=nx*b[0]+ny*b[1]-q
  if (d<0)!=(d0<0):
   w=d0/(d0-d)
   out.append((a[0]+w*(b[0]-a[0]),a[1]+w*(b[1]-a[1])))
  if d<0:out.append(b)
  a=b;d0=d
 return out
def cells(sites,L,h,l,r):
 ar=np.asarray(sites)
 # Neighbour search is only used to reduce the number of half-plane tests.
 # All centres beyond the diameter of the preliminary support are irrelevant.
 tree=cKDTree(ar[:,:2])
 links=tree.query_ball_point(ar[:,:2],.386,workers=1)
 area=0.;num=0
 for k,(x,y,w) in enumerate(sites):
  radius=min(.161,w*1.83+.027)
  # Horizontal limit, front / rear, and returns of the batter.
  poly=[(-radius,-radius),(radius,-radius),(radius,radius),(-radius,radius)]
  if y<radius:poly=clipped(poly,0.,-1.,y)
  if h-y<radius:poly=clipped(poly,0.,1.,h-y)
  if x-l*y/h<.432:poly=clipped(poly,-1.,l/h,x-l*y/h)
  if L+(r-L)*y/h-x<.432:poly=clipped(poly,1.,(L-r)/h,L+(r-L)*y/h-x)
  for j in links[k]:
   if j==k:continue
   px,py,pw=sites[j];dx=px-x;dy=py-y
   d2=dx*dx+dy*dy
   if d2>(radius+pw+.067)**2:continue
   b=(d2+.866*(w*w-pw*pw))*.5
   if b>=radius*(abs(dx)+abs(dy)):continue
   poly=clipped(poly,dx,dy,b)
   assert poly
  # Remove consecutive, almost coincident vertices.
  poly=[p for j,p in enumerate(poly) if dist(p,poly[j-1])>.000371]
  if len(poly)<3:continue
  cell=sum(poly[i-1][0]*p[1]-poly[i-1][1]*p[0]for i,p in enumerate(poly))*.5
  assert cell>.00004
  num+=1;area+=cell
  yield x,y,w,poly,cell
 print('INLAY',num,'CELL COVERAGE',round(area/(h*(r-l+L)*.5),6),flush=True)

def inlay(sites,L,h,l,r,seed,b):
 rng=Random(seed);u=rng.uniform
 count=0;total=0
 for x,y,w,poly,area in cells(sites,L,h,l,r):
  edge=[];U=u(.181,.344);rad=sqrt(area/pi)
  cx=sum(p[0]for p in poly)/len(poly)*.571;cy=sum(p[1]for p in poly)/len(poly)*.571
  # One corner-cutting pass, then pull long corners inward. Nothing can cross
  # the convex boundary. This gives a varied, flattened river-washed profile.
  for j,(bx,by) in enumerate(poly):
   ax,ay=poly[j-1]
   for k in (U,1.-U):
    xx=ax+(bx-ax)*k-cx;yy=ay+(by-ay)*k-cy
    d=hypot(xx,yy)
    curve=min(1.,.85+.163*rad/d)*max(.826,1.-.00166/d)
    edge.append((curve*xx,curve*yy))
  n=len(edge);vert=len(b.v)
  m='southPebble'+str(rng.choice([0,1,2,3,4,5,6,7,8,9,10,11,11,12,12,13,14,15,16,18,19,21,22,23,24]))
  top=rad*u(.574,1.094)
  bendx=u(-.168,.168);bendy=u(-.132,.132)
  a=u(0,tau);b0=u(0,tau)
  c0=u(.884,.992)
  # A common cyclic vertex order also continues over the buried part of the stone.
  profile=[(-.754,.643),(-.139,.986),(.321,c0),(.773,.749),(.963,.446)]
  for t,fac in profile:
   for j,(dx,dy) in enumerate(edge):
    lx=cx+dx*fac+t*bendx*rad*.306
    ly=cy+dy*fac+t*bendy*rad*.306
    dz=(dx*bendx+dy*bendy)*.937+top*t*(1+.036*sin(j*tau/n+a)+.042*sin(j*2*tau/n+b0))
    b.v.append((x+lx,y+ly,dz))
  b.face(range(vert+n-1,vert-1,-1),m,True)
  for j in range(len(profile)-1):
   for i in range(n):
    t=vert+j*n+i;tn=vert+j*n+(i+1)%n
    b.face((t,tn,tn+n,t+n),m,True)
  b.face(range(vert+(len(profile)-1)*n,vert+len(profile)*n),m,True)
  count+=1
  total+=sum(edge[i-1][0]*p[1]-edge[i-1][1]*p[0]for i,p in enumerate(edge))*.5
 print('STONE PLAN COVERAGE',round(total/(h*(r-l+L)*.5),6))
 return count
