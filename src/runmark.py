"""Loop inscription and paint. North faces left in the campaign sketch.
https://xygzc.dlut.edu.cn/info/1034/9834.htm
https://alumni.dlut.edu.cn/info/1004/12422.htm
The start position, transitions and type sizes are inferred. Four commemorative zones.
"""
from lakeside import *
margin=1.719
start_at=pier.length+64.871
def project(t,x=0.):
 u=(start_at-t)%lakerun.length
 return (*offset(lakerun,u,x),walkz+rise_track(u-pier.length))
def label(b,s,x,t,w,h):
 i=len(b.v)
 sign(b,s,0,0,0,w,h,'环湖 · 白色橡胶漆',.0039)
 for j in range(i,len(b.v)):
  u,d,v=b.v[j]
  xx,yy,zz=project(t+v,x+u)
  b.v[j]=xx,yy,zz+.0094-d
def stripes():
 material('环湖 · 白色橡胶漆','e4ded0',.611,.006,0,.07,66.6,.0011)
 b=Mesh();p=Mesh();col='环湖 · 白色橡胶漆'
 for k in range(4):
  t=[0.,100.,200.,400.][k]
  zone=['I 区   起 跑 区','D 区   加 速 区','U 区   奔 跑 区','T 区   腾 飞 区'][k]
  label(b,zone,0.,t,2.31,.397)
  if k==1:label(b,'TOTAL LENGTH: 200M',0.,t-.413,1.695,.156)
  if k>0:
   label(b,str(int(t))+'M',1.332,t+.443,.521,.214)
   tmp=Mesh()
   # Reverse lane text is read from the opposite side.
   sign(tmp,str(int(t))+'M',0.,0.,0.,.52,.209,col,.0038)
   j0=len(b.v)
   for u,d,v in tmp.v:
    x,y,z=project(t+.443-v,-1.332-u);b.v.append((x,y,z+.0094-d))
   for f in tmp.f:b.face([j0+j for j in f],col)
  a0=[-.074,-.043,-.043,-.043][k]
  for i in range(12):
   x0=-margin+2*margin*i/12;x1=x0+margin/6
   pts=[project(t+dt,x) for x,dt in [(x0,-.713+a0),(x1,-.713+a0),(x1,-.713-a0),(x0,-.713-a0)]]
   b.poly([(x,y,z+.014)for x,y,z in pts],col)
 # Peaked track sections use short strokes instead of a sharp bend along z.
 count0=round(lakerun.length/1.723)
 for t in np.arange(count0)*lakerun.length/count0:
  if min(abs(t-p) for p in (0.,100.,200.,400.,lakerun.length))<1.14:continue
  # The white centre paint is best seen on the red walkway between I and U.
  if t<59.1 or t>228.21:continue
  for u in (t-.276,t+.0):
   xyz=[project(u+v,x) for x,v in [(-.027,0.),(.027,0.),(.027,.276),(-.027,.276)]]
   p.poly([(x,y,z+.012)for x,y,z in xyz],col)
 g=POND+'/环湖跑道与水上栈道'
 b.emit('环湖 · 起跑 加速 奔跑 腾飞',g,origin=(-97.,96.,6.796),info={'字图参考':'https://alumni.dlut.edu.cn/info/1004/12422.htm','分区参考':'https://xygzc.dlut.edu.cn/info/1034/9834.htm','说明':'区名与方向参考校方图示，长度、字体和分区位置为视觉估计。'})
 rec.take('把认捐图的北向转回校园坐标，在环跑道上标注四段名称',6)
 p.emit('栈道 · 中央分道线',g,origin=(-125,98,6.71))
 rec.take('按加速区跑道照片，把中央白色虚线沿栈道逐段投下',6,True,True)
