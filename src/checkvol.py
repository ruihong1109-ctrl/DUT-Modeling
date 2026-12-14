"""Check access and interior clearance in an opened .blend by exact triangle versus rectangular volume overlap."""
import bpy,sys,os,math,mathutils
from mathutils import Vector,Matrix
from math import pi
deps=bpy.context.evaluated_depsgraph_get()
s=bpy.context.scene
from mathutils.bvhtree import BVHTree
import numpy as np
def bbox(origin,a,d):
 x,y,z,w,l,h=d;u=w/2;v=l/2;cz=math.cos(a);sz=math.sin(a)
 p=[(origin[0]+cz*(x+i)-sz*(y+j),origin[1]+sz*(x+i)+cz*(y+j),origin[2]+z+k)for i in [-u,u]for j in [-v,v]for k in [0,h]]
 return np.asarray(p),BVHTree.FromPolygons(p,[(0,1,3,2),(4,6,7,5),(0,2,6,4),(1,5,7,3),(0,4,5,1),(2,3,7,6)])
def clear(origin,a,boxes,mask,skip=None):
 for nm,data in boxes.items():
  verts,vol=bbox(origin,a,data)
  faults=[]
  for ob in s.objects:
   if ob.type!='MESH' or mask not in ob.name or (skip and skip in ob.name):continue
   corner=np.array([ob.matrix_world @ Vector(p) for p in ob.bound_box])
   if np.any((corner.min(axis=0)>verts.max(axis=0))|(corner.max(axis=0)<verts.min(axis=0))):continue
   me=ob.data
   va=np.empty(len(me.vertices)*3,dtype='f');me.vertices.foreach_get('co',va)
   va=va.reshape((-1,3));mat=np.asarray(ob.matrix_world)
   coords=np.einsum('ik,jk->ij',va,mat[:3,:3])+mat[:3,3]
   assert np.isfinite(coords).all(),ob.name
   bvh=BVHTree.FromPolygons(coords.tolist(),[list(p.vertices)for p in me.polygons])
   res=vol.overlap(bvh)
   if res:
    faces=sorted(set(j for i,j in res));o=coords[list({i for j in faces for i in me.polygons[j].vertices})]
    local=np.einsum('ij,jk->ik',o-np.asarray(origin),np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]))
    faults.append((ob.name,len(faces),np.round(local.min(0),3).tolist(),np.round(local.max(0),3).tolist()))
  print('CHECK',nm,'PASS' if not faults else faults)
if __name__=='__main__':
 clear((444.94,114.735,20.453),-pi/2+.01147,{'auditorium':(89.188,22.36,.158,42.467,34.184,14.517),'recital':(31.066,28.169,.217,27.612,19.386,10.227),'bridge':(-10.686,12.1,2.632,18,5.902,2.059)},'文化中心 ·')

 clear((17.751,265.982,10.517),-pi/2+.1261,{'octagon':(0,0,14.18,10.5,10.5,6.4),'court':(-100.7465,27.1,.163,6.112,27.6,6.193),'bridge hc':(0,25.13,.15,9.65,7.94,3.04),'portal':(-131.91,-.519,.831,30.78,1.9,2.457),'class':(-16.497,40.7,1.787,13.6,10.41,2.221)},'海川楼 ·')

