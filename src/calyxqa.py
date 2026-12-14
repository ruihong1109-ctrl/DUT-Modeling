"""Collision check for the two plants nearest the camera. Distances in metres."""
import bpy, numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from collections import Counter
for nm in ('荷花 · 红边粉瓣','睡莲 · 浮水白莲'):
 o=bpy.data.objects[nm]
 z=.593 if nm.startswith('荷') else .018
 v=Vector((.054,-.346,.931)if z>.1 else(-.083,-.261,.965)).normalized()
 ct=Vector((0.,0.,z))
 verts=[p.co.copy()for p in o.data.vertices]
 m=[a.name for a in o.data.materials];cells={}
 for p in o.data.polygons:cells.setdefault(m[p.material_index],[]).append(tuple(p.vertices))
 def test(name):return BVHTree.FromPolygons(verts,cells[name])
 petals=test('荷 · 绢瓣')
 contacts=Counter();high=Counter()
 for k in cells:
  if k=='荷 · 绢瓣' or k.endswith(('莲萼','萼底','梗刺','莲梗')):continue
  cors=petals.overlap(test(k))
  for i,j in cors:
   contacts[k]+=1
   ht=min(v.dot(verts[ni]-ct)for ni in cells[k][j])
   if ht>.0039:high[k]+=1
 print('FLOWER',nm,len(verts),'contacts all',dict(contacts),'above calyx',dict(high))
 print('ACTION',o.data.shape_keys.name,len(o.data.shape_keys.key_blocks))
 assert not high

