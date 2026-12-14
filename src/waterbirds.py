"""Black swans and ducks, inferred from the campus news photographs.
Movement follows a family of nonintersecting orbits inset from the bank."""
from lake_motion import *
from plumage import feathers,swan,mallard,bends
def wake(b,size,rr):
 for j in range(2):
  ripplering(b,.087,0,.261+.097*j,.024,-.0032,'water',.84,42,(-1.79,1.79),.008 if j==0 else .0052)
 for f in (-1,1):
  for i in range(3):
   k=len(b.v)
   for j in range(23):
    t=j/22
    x=.132-t*1.521-.154*i
    y=f*(.167+.114*i+.632*t+.039*sin(pi*3*t))
    for u,h in [(-.017,-.005),(0,.0053*(1-t**1.2)),(.023,-.006)]:b.v.append((x,y+u,h))
    if j:
     a=k+(j-1)*3
     for n in [a,a+1]:b.face((n,n+1,n+4,n+3),'water',True)
  for j in range(30):
   t=rr.random()*.74
   x=-.07-t;y=f*(.173+.212*t+rr.uniform(-.025,.029))
   b.sphere(x,y,.002,rr.uniform(.009,.035),.008,.003,'water',4,3)
def flock():
 rr=Random(2635)
 for key,c in {'obsidian':'23232a','quill':'24232a','swanwhite':'cfcac3','duckshell':'786f67','duckwing':'59595b','hen':'744e34','mallardgold':'986a40','drake':'613c2b','bottlehead':'0b413c','featherblue':'244783'}.items():material(key,c,.65,.018,0,.429,88.42,.00171)
 for key,c in {'swaneye':'9c4321','blackiris':'10131a','beak':'bd3937','ducky':'d89e33'}.items():material(key,c,.288,.12)
 feathers()
 rec.chapter('凌水湖的水鸟','BLACK SWANS',(-101.,75.28,6.19),15.42,13,-62,47,6,.453)
 # At frame 1 the flock is approximately abreast, swimming east on the southern arc.
 origin=(-101.1,84.2);birdxy=[]
 for k,(rx,ry,phi,sc)in enumerate([(15.4,8.84,.116,1.),(16.72,10.11,-.022,.941),(16.,9.24,-.153,.645),(16.39,9.785,-.216,.659),(15.69,8.335,-.239,.625),(14.46,7.735,-.329,.608),(14.15,6.571,.043,.959)]):
  b=Mesh()
  is_swan=k in (0,1,6)
  body=swan(b,2 if k==6 else k) if is_swan else mallard(b,k)
  wake(b,sc,rr)
  name=('黑天鹅'if is_swan else '野鸭')+' · '+str(k+1)
  o=b.emit(name,SURF,info={'参考':'https://xygzc.dlut.edu.cn/info/1034/15758.htm','运动':'椭圆形巡游，依切线方向定向，水线约 5.86 m'})
  o.scale=(sc,sc,sc)
  bends(o,body,k,s.render.fps)
  path=[];ts=[]
  for j in range(257):
   t=j/256;a=tau*t+phi-pi*.5
   x=origin[0]+rx*cos(a);y=origin[1]+ry*sin(a)
   loc=(x,y,5.86);yaw=atan2(ry*cos(a),-rx*sin(a))
   if path:
    while yaw<path[-1][2][2]-pi:yaw+=tau
    while yaw>path[-1][2][2]+pi:yaw-=tau
   path.append((1+(16*s.render.fps/24)*j,loc,(0.,0.,yaw)))
   ts.append((x,y))
  birdxy.append(np.array(ts))
  translate_keys(o,path,name+' · 湖面巡游','BEZIER')
  for cv in keys(o):
   mod=cv.modifiers.new('CYCLES')
   if cv.data_path=='rotation_euler' and cv.array_index==2:
    mod.mode_before='REPEAT_OFFSET';mod.mode_after='REPEAT_OFFSET'
  rec.take('构建'+name+'的形体、羽毛和两侧尾波',7,k==6,k==6)
 print('BIRD_MIN',min(np.min(np.linalg.norm(xxx-yyy,axis=1))for i,xxx in enumerate(birdxy)for yyy in birdxy[:i]),'SHORE_MIN',min(LineString(pts0).distance(waters.boundary)for pts0 in birdxy))

