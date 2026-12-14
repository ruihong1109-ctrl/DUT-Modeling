import bpy,numpy as np,sys,math
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'src'))
from light import *
s=bpy.context.scene
p=next(o for o in s.objects if o.name.startswith('水花 · 重'))
birds=[o for o in s.objects if o.name.startswith(('黑天鹅','野鸭'))]
samples=[];centroids=[];fps=s.render.fps
for f in range(1,2*fps+3):
 s.frame_set(f)
 dep=bpy.context.evaluated_depsgraph_get()
 me=p.evaluated_get(dep).data
 coords=np.empty(len(me.vertices)*3,dtype=np.float32);me.vertices.foreach_get('co',coords)
 avg=coords.reshape(-1,6,3).mean(axis=1);centroids.append(avg)
 samples.append([tuple(ob.location)for ob in birds])
p=np.stack(centroids)
print('LOOP',np.abs(p[:-fps]-p[fps:]).max())
print('VARS',np.min(np.abs(p[1:]-p[:-1]).mean(axis=(1,2))))
dz=p[2:,:,2]-2*p[1:-1,:,2]+p[:-2,:,2]
mask=(p[2:,:,2]>.012)&(p[1:-1,:,2]>.012)&(p[:-2,:,2]>.012)
acc=dz[mask]*fps**2
print('GRAVITY',acc.min(),acc.mean(),acc.max(),len(acc))
print('BIRD STEP',np.linalg.norm(np.diff(np.array(samples),axis=0),axis=2).min(),np.linalg.norm(np.diff(np.array(samples),axis=0),axis=2).max())
assert np.all(np.isfinite(p))
assert np.abs(p[:-fps]-p[fps:]).max()<1e-5
assert abs(acc.mean()+9.80665)<.003
assert np.max(abs(acc+9.80665))<.005
assert np.abs(np.array(samples)[:,:,2]-5.86).max()<.0001
print('PASS')
