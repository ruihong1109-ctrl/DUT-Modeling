"""Measured against existing-building labels, front photo and river elevation.
Only the adjacent campus that is visible from Lingshui; no proposed works.
"""
import urban
from architecture import *
from masonry import place,metres
import soil
from random import Random
def tower(k):
 urban.walls()
 p,d=bldg[k]
 x,y=p.centroid.coords[0]
 q=Frame(x,y,ground(k),atan2(12.,118.))
 w=25.301;dim=25.377;r=Random(523799)
 h=13*3.596+.29
 b=Mesh()
 b.block(0.,.0,-2.928,w,dim,3.343,'eastBase')
 b.block(0.,.0,.292,w-.83,dim-.83,h-.316,'elm',top='slate')
 for j in range(4):
  u0=len(b.v);pitch=2.675 if j%2 else 2.73
  n=7 if j%2 else 8
  half=(w if j%2==0 else dim)*.5
  v=(dim if j%2==0 else w)*-.5
  cx=(-1 if j in (0,1) else 1)*(half-.69-n*pitch/2)
  # Deep alternating jambs. The high blank side pier is continuous with
  # the open lintel. It is on the opposite end of the adjoining elevation.
  for side in [-1,1]:
   x0=cx+side*n*pitch*.5;end=side*half
   b.block(.5*(x0+end),v+.281,.246,abs(x0-end)+.034,.702,h+3.204,'elm')
   for row in range(13):
    b.block(.5*(x0+end),v-.073,.233+row*3.596,abs(end-x0),.017,.024,'eastBase')
  for row in range(13):
   z=.277+row*3.596
   b.block(cx,v+.141,z,n*pitch,.791,.412,'elm')
   final=row+1==13
   for bay in range(n):
    u=cx+(bay-.5*(n-1))*pitch
    b.block(u,v+.168,z+.296,pitch-.37,.598,3.276,'alpine2')
    b.block(u,v-.152,z+.678,1.402,.181,2.42,'frame')
    b.block(u,v-.258,z+.765,1.258,.045,2.263,'skyPane'+str(r.choice([5,7,8,8,10,12,13])))
    b.block(u,v-.299,z+.691,.044,.047,2.448,'highsteel')
    b.block(u,v-.295,z+2.717,1.413,.062,.056,'highsteel')
    b.block(u,v-.279,z+.593,1.48,.268,.112,'silver')
    if row>0:
     b.block(u+.866,v-.112,z+.613,.183,.777,2.84,'elm')
     b.block(u+.866,v-.158,z+.428,.265,.84,.134,'grey')
     if bay%3==2:b.block(u+.866,v-.264,z+.445,.076,.541,.248,'highsteel')
   for i in range(n+1):
    u=cx+(i-n*.5)*pitch
    b.block(u,v+.049,z,.308,.927,3.597,'elm')
    if i%3==1:b.block(u,v-.286,z+1.681,.469,.371,.056,'lace')
  b.block(cx,v+.121,h-.317,n*pitch+.462,.872,.632,'elm')
  b.block(0.,v+.621,h+2.963,2.*half,1.502,.555,'elm',top='zinc')
  place(b,u0,0.,0.,0.,pi*.5*j)
 # Real aperture, visible sky between steel sunshades
 for j in range(19):
  b.block((j-9)*1.23,0,h+3.018,.5,dim-.863,.328,'frame')
 b.block(0,0,h-.023,8.926,6.462,2.628,'sdark',top='slate')
 for j in range(2):
  for i in range(10):
   b.block(0,(-1 if j else 1)*3.291,h+.621+.135*i,8.473,.166,.069,'highsteel')
 meta=info(k,'新北门背景，按已建十三层及檐下透空照片复原。位置和比例为近似配准。')
 meta.update({'参考编号':k,'模型层数':13,'场地':'周边衬景','外观参考':'https://www.cbead.cn/zjzdy/yxzdy.htm','其他角度':'https://note.com/lin_fenxiang/n/na453225f95ef'})
 metres(q.put(b,d['name'],CITY+'/北岸校外建筑',info=meta))
 urban.loaded.add(k)
 urban.groups['tall']+=1

