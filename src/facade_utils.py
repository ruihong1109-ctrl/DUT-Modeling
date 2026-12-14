"""Stateless subset of our project geometry, for additive detailing on an open .blend."""
from math import *
import bpy
from mathutils import Vector
mats={}
def srgb(c):
 if isinstance(c,str):c=[int(c.lstrip('#')[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(t/12.92 if t<=.04045 else ((t+.055)/1.055)**2.4 for t in c)
def material(name,c,rough=.63,metal=0.,emit=0.,grain=0,scale=.55,bump=0.,glass=False):
 m=bpy.data.materials.new(name);rgb=srgb(c);m.diffuse_color=(*rgb,1);m.use_nodes=True
 nt=m.node_tree;nodes=nt.nodes;wire=nt.links.new
 p=nodes.get('Principled BSDF');p.location=(0,100)
 p.inputs['Base Color'].default_value=(*rgb,1)
 p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
 if emit:
  p.inputs['Emission Color'].default_value=(*rgb,1);p.inputs['Emission Strength'].default_value=emit
 if glass:
  p.inputs['Coat Weight'].default_value=.42;p.inputs['Coat Roughness'].default_value=.085
 if grain or bump:
  tc=nodes.new('ShaderNodeTexCoord');tc.location=(-950,100)
  no=nodes.new('ShaderNodeTexNoise');no.location=(-700,150);no.inputs['Scale'].default_value=scale;no.inputs['Detail'].default_value=4;no.inputs['Roughness'].default_value=.62
  wire(tc.outputs['Object'],no.inputs['Vector'])
  ramp=nodes.new('ShaderNodeValToRGB');ramp.location=(-425,200)
  for i,k in enumerate([1-grain,1+grain]):
   ramp.color_ramp.elements[i].position=[.17,.82][i];ramp.color_ramp.elements[i].color=tuple(max(.0001,x*k)for x in rgb)+(1,)
  wire(no.outputs['Fac'],ramp.inputs['Fac']);wire(ramp.outputs[0],p.inputs['Base Color'])
  if bump:
   bu=nodes.new('ShaderNodeBump');bu.location=(-240,-160);bu.inputs['Strength'].default_value=.34;bu.inputs['Distance'].default_value=bump
   wire(no.outputs[0],bu.inputs['Height']);wire(bu.outputs['Normal'],p.inputs['Normal'])
 mats[name]=m;return m
class Mesh:
 def __init__(self):
  self.v=[];self.f=[];self.mi=[];self.slots={};self.smooth=[]
 def idx(self,m):
  if m not in self.slots:self.slots[m]=len(self.slots)
  return self.slots[m]
 def poly(self,pts,m,smooth=False):
  j=len(self.v);self.v.extend(pts);self.f.append(tuple(range(j,len(self.v))));self.mi.append(self.idx(m))
  if smooth:self.smooth.append(len(self.f)-1)
 def face(self,fc,m,smooth=False):
  self.f.append(tuple(fc));self.mi.append(self.idx(m))
  if smooth:self.smooth.append(len(self.f)-1)
 def block(self,x,y,z,w,d,h,m,a=0,top=None):
  # z at bottom
  i=len(self.v);u=w*.5;v=d*.5
  if not a:base=((x-u,y-v),(x+u,y-v),(x+u,y+v),(x-u,y+v))
  else:
   ux,uy=u*cos(a),u*sin(a);vx,vy=-v*sin(a),v*cos(a)
   base=((x-ux-vx,y-uy-vy),(x+ux-vx,y+uy-vy),(x+ux+vx,y+uy+vy),(x-ux+vx,y-uy+vy))
  self.v.extend((r,t,z)for r,t in base);self.v.extend((r,t,z+h)for r,t in base)
  self.f.extend(((i+3,i+2,i+1,i),(i,i+1,i+5,i+4),(i+1,i+2,i+6,i+5),(i+2,i+3,i+7,i+6),(i+3,i,i+4,i+7),(i+4,i+5,i+6,i+7)))
  self.mi.extend([self.idx(m)]*5+[self.idx(top or m)])
 def beam(self,p,q,w,m,h=None,up=(0,0,1)):
  a=Vector(p);b=Vector(q);t=b-a
  if t.length<.00001:return
  t.normalize();u=t.cross(Vector(up))
  if u.length<.00001:u=t.cross(Vector((1,0,0)))
  u.normalize();v=t.cross(u);u*=w/2;v*=(h if h!=None else w)/2
  i=len(self.v)
  for r in (a,b):self.v.extend([tuple(r-u-v),tuple(r+u-v),tuple(r+u+v),tuple(r-u+v)])
  self.f.extend(((i+3,i+2,i+1,i),(i,i+1,i+5,i+4),(i+1,i+2,i+6,i+5),(i+2,i+3,i+7,i+6),(i+3,i,i+4,i+7),(i+4,i+5,i+6,i+7)))
  self.mi.extend([self.idx(m)]*6)
 def tube(self,p,q,r,m,n=10,r2=None,smooth=True):
  a=Vector(p);b=Vector(q);t=b-a
  if t.length<.00001:return
  t.normalize();u=t.cross(Vector((0,0,1)if abs(t.z)<.98 else (1,0,0))).normalized();v=t.cross(u);i=len(self.v)
  basis=[u*cos(2*pi*j/n)+v*sin(2*pi*j/n)for j in range(n)]
  self.v.extend(tuple(a+d*r) for d in basis);self.v.extend(tuple(b+d*(r2 if r2!=None else r))for d in basis)
  self.face(range(i+n-1,i-1,-1),m);self.face(range(i+n,i+2*n),m)
  for j in range(n):
   k=i+j;l=i+(j+1)%n;self.face((k,l,l+n,k+n),m,smooth)
 def cyl(self,x,y,z,r,h,m,n=16,r2=None,smooth=True):self.tube((x,y,z),(x,y,z+h),r,m,n,r2,smooth)
 def rail(self,points,r,m,n=7,close=False):
  if close:points=points+[points[0]]
  for a,b in zip(points,points[1:]): self.tube(a,b,r,m,n)
