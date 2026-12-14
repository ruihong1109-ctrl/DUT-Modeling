import bpy,math
from mathutils import Vector
from math import *
s=bpy.context.scene
def local(ob,x,y,a):
 u,v=ob.location.x-x,ob.location.y-y
 return u*cos(a)+v*sin(a),-u*sin(a)+v*cos(a)
for ob in s.objects:
 if ob.type!='MESH' or 'species' not in ob.data:continue
 u,v=local(ob,-199.45,189.01,atan2(22.5,84.5))
 r,t=local(ob,-87.,201.74,.085)
 l,b=local(ob,-104.5,165.81,.431)
 if (abs(u)<57. and abs(v)<15.6) or (-45<r<36 and -27.5<t<5.6)or(abs(l)<28 and -2.34<b<13):
  print(ob.name,ob.users_collection[0].name, 'xyz %.2f %.2f %.3f'%tuple(ob.location),'bridge %.1f %.1f'%(u,v),'court %.1f %.1f'%(r,t),'A %.1f %.1f diff %.1f'%(l,b,ob.dimensions.z))

