"""Re-use the exact triangles of the project terrain for contact points.
Geometry is read once in the active construction process. No file dependencies."""
from math import hypot,cos,sin,pi
import numpy as np
import site_data as site
from mathutils.bvhtree import BVHTree
from mathutils import Vector
bvh=None
def hit(x,y):
 global bvh
 if not hasattr(site,'terrain_pts'):return (site.elev(x,y),(0,0,1))
 if bvh is None:
  bvh=BVHTree.FromPolygons(site.terrain_pts.tolist(),site.terrain_tri.tolist(),all_triangles=True)
 c,n,i,d=bvh.ray_cast((x,y,720.),(0,0,-1),1500)
 if i is None:return (site.elev(x,y),(0.,0.,1.))
 return float(c.z),tuple(n)
def floor(x,y):return hit(x,y)[0]
def hillslope(ob,normal,yaw,mix=1.):
 # Rotate a grass patch so its crown sits tangent to the actual ground.
 q=Vector((0,0,1)).rotation_difference(Vector(normal))
 from mathutils import Quaternion
 ob.rotation_mode='QUATERNION'
 ob.rotation_quaternion=Quaternion().slerp(q,mix)@Quaternion((0.,0.,1.),yaw)
 return ob
def boundary_z(x,y,r=.21):
 return min(floor(x+r*cos(pi*.5*i),y+r*sin(pi*.5*i)) for i in range(4))
