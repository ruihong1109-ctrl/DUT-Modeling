"""Framing and partial Cycles renders, never save the loaded assembly."""
from pathlib import Path
import bpy,os,math,bmesh,numpy as np
from mathutils import Vector
from stillpoints import point,old
from production_rig import light,D,say
def view(key,s):
 i=key[0]
 if i!='B':return
 g=old
 views={
 'B32':((533.3222,583.8255,30.951),(534.026,584.7718,30.9109),65.81),
 'B33':((533.3845,583.6529,30.8565),(534.1938,584.5016,30.7254),56.226),
 'B34':((533.2415,583.9015,30.9893),(533.5989,584.473,30.9855),72.523),
 'B35':((533.4396,583.6783,30.9958),(534.2683,584.5183,30.9948),71.16),
 'B36':((533.4331,583.8101,31.0606),(534.2009,584.7045,31.1139),70.83),
 'B37':((532.9349,583.6282,30.5515),(534.13,584.666,30.91),45.135),
 'B38':((532.41,583.064,30.647),(534.014,584.479,30.747),50.153),
 'B39':((532.65,583.17,30.46),(534.125,584.71,30.889),60.627),
 'B21':((550.89,583.87,31.14),(551.38,586.09,30.91),32.7),
 'B22':((570.302,579.981,28.621),(570.817,581.224,28.059),49.27),
 'B23':((558.123,584.58,30.669),(558.363,585.851,30.426),47.34),
 'B24':((532.517,582.743,30.997),(534.35,584.783,30.66),61.3),
 'B25':((602.153,582.635,28.291),(602.105,584.577,28.238),57.65),
 'B26':((615.93,580.384,26.868),(617.19,582.072,26.967),57.71),
 'B27':((591.541,577.134,27.74),(586.384,580.907,27.357),61.743),
 'B28':((629.072,575.95,31.549),(583.076,586.429,29.052),39.877),
 'B29':((604.813,571.811,29.774),(590.739,584.831,28.968),26.639),
 'B30':((589.612,577.93,26.46),(583.707,581.07,27.395),36.282),
 'B31':((553.991,575.871,28.734),(558.466,585.541,30.731),33.054),
 'B15':(g(-7.812,12.364,1.673),g(-8.919,2.688,2.092),29.32),
 'B16':(g(-8.671,11.046,1.296),g(-9.223,2.544,1.943),25.342),
 'B17':(g(-9.087,11.472,1.263),g(-9.04,2.175,1.987),26.633),
 'B18':(g(-5.991,10.816,1.791),g(-8.738,2.574,2.181),24.954),
 'B19':(g(-3.482,14.824,2.384),g(-6.331,1.036,1.923),27.375),
 'B20':(g(-1.55,12.48,1.75),g(-2.575,.77,1.981),24.112),
 'B0':(g(-6.33,9.12,1.63),g(-9.38,1.478,2.153),28.9),
 'B10':(g(-7.2,8.21,1.67),g(-9.1,1.6,2.05),23.1),
 'B11':(g(-7.5,11.85,1.62),g(-9.2,1.5,2.017),32.4),
 'B12':(g(-10.65,9.821,1.73),g(-9.07,1.478,2.109),24.5),
 'B13':(g(-11.631,10.415,1.856),g(-9.63,1.323,2.119),27.2),
 'B14':(g(-10.149,5.812,2.486),g(-11.23,1.319,2.495),43.53),
 'B1':(g(-2.598,18.796,2.073),g(-3.241,.238,2.083),24.592),
 'B2':(g(-5.284,12.791,2.074),g(-8.992,1.497,2.218),32.762),
 'B3':(g(.423,13.149,1.454),g(-.015,-.187,2.128),24.441),
 'B4':(g(-5.756,10.333,2.321),g(-9.131,1.579,2.294),32.127),
 'B5':(g(.628,11.714,1.378),g(.818,-1.27,1.847),25.5),
 'B6':(point(5.74,-19.863,.231),point(-.4,1.281,3.848),25.74),
 'B7':(point(-10.736,-19.713,1.879),point(3.921,.821,4.716),29.63),
 'B8':(point(.296,-24.94,1.328),point(-.536,.721,3.628),33.47),
 'B9':(point(-6.117,-13.801,.681),point(1.,.014,3.91),21.65)
 }
 light.pos(s.camera,*views[key],.038)
 if os.getenv('STOP'):
  dp=s.camera.data.dof;dp.use_dof=True;dp.focus_distance=math.dist(*views[key][:2]);dp.aperture_fstop=float(os.getenv('STOP'));dp.aperture_blades=9
def extend(s,keys):
 from navlayers import SIMPLE
 # Use the actual point-cloud positions from the scene, keeping out-of-scope
 # points out of the temporary render dependency graph. Never save this file.
 if os.getenv("WIDETREES"):
  bounds=(-1174.,1224.,-1010.,1296.)
 elif all(k=='A03' or k[0]=='B' and not 6<=int(k[1:])<=9 for k in keys):
  bounds=(170.,796.,470.,1275.)
 elif set(keys)<=set(['A01','A02','B6','B7','B8','B9']):
  bounds=(-331.,276.,-384.,590.)
 else:
  bounds=(-536.,998.,-915.,1096.)
 l,r,a,b=bounds
 allowed=set()
 if os.getenv('FULLVISTA'):
  allowed.update(q.name for q in s.view_layers[SIMPLE].objects)
  allowed.update(q.name for q in D.collections['12 · 周边衬景'].all_objects if not q.get('母库'))
 pts=0
 for ob in s.objects:
  if ob.type!='MESH' or not ob.get('母库'):continue
  if not any(t in ob.name for t in ['行道树','乔木','林下','山外林线','山脊','林带','林木','谷地']):continue
  mesh=ob.data;N=len(mesh.vertices)
  if mesh.users>1:continue
  pos=np.empty(3*N,'f');mesh.vertices.foreach_get('co',pos)
  pos=np.einsum('ij,nj->ni',np.asarray(ob.matrix_world)[:3,:3],pos.reshape(N,3))+np.array(ob.matrix_world.translation)
  assert np.isfinite(pos).all() and np.abs(pos).max()<1.e5
  inside=(l<pos[:,0])&(r>pos[:,0])&(a<pos[:,1])&(b>pos[:,1])
  if not np.any(inside):continue
  if not np.all(inside):
   bm=bmesh.new();bm.from_mesh(mesh);bm.verts.ensure_lookup_table()
   bmesh.ops.delete(bm,geom=[bm.verts[i]for i in np.flatnonzero(~inside)],context='VERTS')
   bm.to_mesh(mesh);bm.free();mesh.update()
   assert len(mesh.vertices)==np.sum(inside)
  pts+=int(inside.sum())
  allowed.add(ob.name)
 say('NORTH CONTEXT',bounds,pts,len(allowed))
 return allowed

