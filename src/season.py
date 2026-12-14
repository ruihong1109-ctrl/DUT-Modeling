"""Visibility of the few explicit seasonal variants. Other scenery is evergreen
or in leaf, as seen in the individual parts of the film."""
import bpy
# + means only in that season, - means all except it.
def allowed(code,mode):
 return not code or (code[1:]==mode)==(code[0]=='+')
def switch(ob,mode,show=True,active='summer'):
 code=('+'if show else '-')+mode
 ob['季相']=code
 ob.hide_render=not allowed(code,active)
 return ob
def setseason(s,mode='summer',viewport=False):
 for ob in s.objects:
  code=ob.get('季相')
  if code:
   ob.hide_render=not allowed(code,mode)
   if viewport:ob.hide_viewport=ob.hide_render
def pair(q,x,y,z,species,height,width,seed,angle,lod,group,variant=None,active='summer'):
 from arbor import grow
 from random import Random
 if species=='yulan':other='magnolia';season='spring';member='玉兰 · 四月'
 elif species=='gold':other='ginkgo';season='autumn';member='银杏 · 十一月'
 else:raise ValueError(species)
 p=q.xyz(x,y,z);yaw=q.a+angle
 v=Random(seed+1296).randrange([4,3,2,1][lod])if variant==None else variant
 # Use a shared trunk seed in each season. Only the high-detail foreground trees use
 # the closest mesh, which keeps this export practical on a portable machine.
 var=grow(*p,species,height,width,seed,group+'/'+member,yaw,lod,v)
 green=grow(*p,other,height,width,seed,group+'/绿叶期',yaw,min(1,lod),v)
 switch(var,season,True,active);switch(green,season,False,active)
 green['对应季相']=var.name;var['对应季相']=green.name
 return var,green

