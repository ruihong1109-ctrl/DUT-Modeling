"""Test animation and clearances in a reopened .blend, metrical coordinates."""
from math import *
import bpy,sys
import numpy as np
from mathutils import Vector, Euler
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
from filmplan import *
s=bpy.context.scene
P=bpy.data.objects['风能试验 · 浮台与测杆'];R=bpy.data.objects['风能试验 · 三翼叶轮']
assert R.parent==P
def channels(db):
 ad=db.animation_data
 return [f for lay in ad.action.layers for st in lay.strips for bag in st.channelbags if bag.slot==ad.action_slot for f in bag.fcurves]
def fvalues(db,na):
 fs=sorted([f for f in channels(db) if f.data_path==na],key=lambda f:f.array_index)
 assert len(fs)==3
 return np.array([[f.evaluate(i)for f in fs]for i in range(1,722)])
def xyz(obj):
 values=np.empty(len(obj.data.vertices)*3,'f')
 obj.data.vertices.foreach_get('co',values);return values.reshape((-1,3)).astype('d')
def rot(v):return np.asarray(Euler(v).to_matrix())
positions=fvalues(P,'location'); rotations=fvalues(P,'rotation_euler')
prop=fvalues(R,'rotation_euler')
W=8.606
dt=1./s.render.fps
assert max(abs(positions[-1]-positions[0]))<.0001
assert max(abs(rotations[-1]-rotations[0]))<.0001
rpm=np.diff(prop[:,1])*60/tau/dt
assert np.all((rpm>16.)&(rpm<19.))
v=xyz(R);hinge=tuple(R.location);m0=np.linalg.norm(v[:,[0,2]],axis=1)
min_gap=1.;shaft=1.;max_z=0.
for k in range(721):
 a=np.einsum('ij,kj->ik',v,rot(prop[k]))+hinge
 h=np.einsum('ij,kj->ik',a,rot(rotations[k]))+positions[k]
 assert np.isfinite(a).all() and np.isfinite(h).all()
 min_gap=min(min_gap,h[:,2].min()-W)
 lo=a[:,2]<1.129
 shaft=min(shaft,np.linalg.norm(a[lo,:2],axis=1).min()-.043)if lo.any()else shaft
 max_z=max(max_z,h[:,2].max())
print('Rotor',len(prop),'hub',hinge,'radius',m0.max(),'rpm',rpm.min(),rpm.max(),'mast gap',shaft,'water gap',min_gap,'height',max_z-W)
assert min_gap>.415 and shaft>.06
Q=bpy.data.objects['船池 · 池体和水面']
assert abs(Q['池面长']-160.)<.001 and abs(Q['池面宽']-7.)<.001
water=next(j for j,m in enumerate(Q.data.materials) if m.name=='poolCalm')
wet=np.array([i for f in Q.data.polygons if f.material_index==water for i in f.vertices])
v=xyz(Q)[wet]
print('Basin box',np.ptp(v,axis=0),v[:,2].max()+Q.location.z)
assert max(abs(np.ptp(v,axis=0)-[7.,160.,.0]))<.0001
assert abs(v[:,2].max()+Q.location.z-W)<.0001
allverts=xyz(Q)
under=allverts[(np.abs(allverts[:,0])==3.5)&(np.abs(allverts[:,1])==80.)]
assert np.any(abs(under[:,2]-.081)<.0001)
floor=allverts[(abs(abs(allverts[:,0])-3.802)<.001)&(abs(abs(allverts[:,1])-80.308)<.001)]
assert abs(v[:,2].max()-floor[:,2].max()-4)<.0001
for key in ['basin','renew','wind','windtip']:
 t=registry[key]
 eyes=np.array([relative('tank',t.here(i)[0])for i in range(t.count)])
 clear=np.linalg.norm(eyes[:,:2]-[.167,-31.917],axis=1)
 print(key,len(eyes),'closest instrument axis',clear.min(),'min height',eyes[:,2].min(),'max speed',(np.linalg.norm(np.diff(eyes,axis=0),axis=1)/dt).max())
 assert clear.min()>1.36 and np.max(abs(eyes[:,0]))<3.1 and eyes[:,2].min()>.397 and eyes[:,2].max()<4.52
print('BASIN QA PASS')
