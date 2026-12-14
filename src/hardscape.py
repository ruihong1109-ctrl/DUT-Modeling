"""Ground-level architectural detailing. Plant beds are shared with the landscape stage."""
from facadekit import *
from botany import *
from valley import curve,section,offset,at,organic
planted=[];planter=[];clearspace=[];streetlighting=[]
def spec_tree(x,y,z,mode='plane',height=10.4,width=None,key=None,zone='',yaw=0):
 # Width is measured across the mature canopy, in model metres.
 planted.append((float(x),float(y),float(z),mode,height,width,key,zone,yaw))
def specimen(q,x,y,z,mode='plane',height=10.4,width=None,key=None,zone='',yaw=0):
 spec_tree(*q.xyz(x,y,z),mode,height,width,key,zone,yaw+q.a)
def exclude(q,pg):
 clearspace.append(q.pg(pg))
def constrain(pg):
 clearspace.append(pg)
def kerb(b,pg,z,h=.164,w=.16,top='curb',base='stone',pitch=1.1,mode=0):
 if mode==0:
  b.extrude(pg-pg.buffer(-w,quad_segs=2,join_style='mitre'),z-h,h,base,top,bottom=False)
  return
 for p in lines(pg.boundary):
  for a,c in zip(p.coords,list(p.coords)[1:]):
   ang=atan2(c[1]-a[1],c[0]-a[0])
   l=math.dist(a,c)
   n0=max(1,round(l/pitch))
   for i in range(n0):
    x,y=mid(a,c,(i+.5)/n0)
    b.block(x,y,z-h,l/n0-.009,w,h,base,ang,top)
    count['kerb']+=1
def bed(b,pg,z=.19,m='park',top='curb',h=.28,thick=.168,mod=0):
 b.extrude(pg.buffer(-thick*.43,quad_segs=2,join_style=2),z-h,h-.048,'stone',m,bottom=False)
 kerb(b,pg,z,h+.026,thick,top,'greystone',mode=mod)
def hedge(b,x,y,z,w,d,h,a=0,m='hedge',rr=None,tuft=.146):
 """Clipped boxwood hedge. Rounded upper shoulders, a dense interior and a fringe of sprigs."""
 if not rr:rr=Random(int(1000*(17+x+y)))
 i0=len(b.v)
 i=len(b.v)
 for dx,dz in [(0,0),(.015,h*.79),(.074,h*.942),(.143,h)]:
  dx=min(dx,min(w,d)*.217);u=w*.5-dx;v=d*.5-dx
  b.v.extend([(-u,-v,dz),(u,-v,dz),(u,v,dz),(-u,v,dz)])
 for k in range(4):
  for j in range(3):
   u=i+j*4+k;r=i+j*4+(k+1)%4
   b.face((u,r,r+4,u+4),m,j>0)
 b.face((i+12,i+13,i+14,i+15),m)
 if tuft:
  for j in range(min(362,max(7,round((w+d)/tuft*2.1)))):
   x0=rr.uniform(-w*.497,w*.497);y0=rr.uniform(-d*.497,d*.497);v=rr.uniform(.95*h,h+.037)
   c=m if rr.random()<.76 else 'leaf' if m in ('hedge','juniper','darkleaf')else 'olive'
   wd=t=rr.uniform(tuft*.23,tuft*.91)
   if rr.random()<.63:
    x1=x0+rr.uniform(-t,t)
    b.poly([(x0-wd,y0,v-.047),(x0+wd,y0,v-.057),(x1,y0+wd*.43,v+wd*.55)],c)
   else:b.sphere(x0,y0,v-.061,wd,wd*.89,wd*.842,c,5,3,True,.569,rr)
 place(b,i0,x,y,z,a)
def hedge_curve(b,ln,z,w=.811,h=.741,m='hedge',rr=None,step=2.984):
 if not rr:rr=Random(555)
 n=max(1,round(ln.length/step))
 for j in range(n):
  p=ln.interpolate(ln.length*j/n);q=ln.interpolate(ln.length*(j+1)/n)
  x,y=mid(p.coords[0],q.coords[0])
  hedge(b,x,y,z if not callable(z)else z(x,y),p.distance(q)+.043,w,h,atan2(q.y-p.y,q.x-p.x),m,rr)
def tilepier(b,x,y,z,w,d,h,row=.278,pitch=.574,a=0,tile='grainlight'):
 """Cut stone facing on the four sides of a structural base. Stagger alternate courses."""
 start=len(b.v)
 b.block(0,0,0,w,d,h,'jointgrey')
 rr=Random(int(x*10-y*22+724))
 n=max(1,round(h/row));dh=h/n
 for sign0 in [-1,1]:
  for side in [0,1]:
   width=(w if side==0 else d);distance=(d if side==0 else w)
   pitch0=width/max(1,round(width/pitch))
   for j in range(n):
    u=-width/2;step=pitch0*(.5 if j%2 else 1)
    while u<width*.5-.005:
     v=min(u+step,width/2);step=pitch0
     if v-u<.021:break
     xx=(u+v)*.5;yy=sign0*(distance*.5+.017)
     b.block(xx if side==0 else yy,yy if side==0 else xx,dh*j+.007,v-u-.011,.066,dh-.012,tile+str(rr.randrange(6)),side*pi/2)
     u=v;count['stone_facing']+=1
 b.block(0,0,h-.029,w+.144,d+.144,.109,'stone',top='greystone')
 place(b,start,x,y,z,a)
def park_lamp(b,x,y,z,h=3.89,a=0,m='iron',warm=False):
 start=len(b.v)
 b.block(0,0,-.213,.385,.398,.363,'stone')
 b.cyl(0,0,.085,.123,.266,m,8)
 b.cyl(0,0,.257,.078,h-.314,m,10,.0467)
 b.block(0,0,h-.127,.272,.233,.126,m)
 b.block(0,0,h-.099,.254,.235,.23,'lamp'if warm else 'enamel')
 b.block(0,0,h+.085,.163,.169,.101,m)
 i=len(b.v)
 b.block(0,0,h+.184,.488,.462,.051,m)
 b.block(0,0,h+.233,.447,.425,.014,'tallglass0')
 tilted(b,i,(0,0,h+.211),'X',.382)
 place(b,start,x,y,z,a)
def stepbase(b,x,y,z,w,d,rise,n,m='pavers',a=0,hand=True):
 st=len(b.v)
 steps(b,0,0,0,w,d,rise,n,m)
 for i in range(n):
  b.block(0,(i+.131)*d/n,(i+1)*rise/n-.011,w-.134,.053,.014,'base')
 for f in [-1,1]:
  if hand:
   railing(b,(f*(w/2-.206),d*.35/n,.801*rise/n),(f*(w/2-.206),d-.231/n,rise),1.02,'silver',1.38)
 place(b,st,x,y,z,a)
def stair_rail(b,p,q,ht=1.061,paint='anodized',gap=.136):
 L=math.dist(p,q);n=max(1,round(L/1.515))
 for j in range(n+1):
  x,y,z=mid(p,q,j/n)
  b.cyl(x,y,z-.23,.034,ht+.217,paint,8)
  b.cyl(x,y,z-.021,.082,.064,'grey',8)
 for m in [.153,ht-.116,ht]:
  b.tube((*p[:2],p[2]+m),(*q[:2],q[2]+m),.034 if m==ht else .018,paint,8)
 if gap:
  n=max(1,round(L/gap))
  for k in range(n):
   x,y,z=mid(p,q,(k+.5)/n)
   b.cyl(x,y,z+.14,.014,ht-.242,paint,6)
def pedestal_block(b,p,low,high,m,top):
 b.extrude(p,low,high-low,m,top)


footway_exclusions=[];special_turf=[]
def handwalk(q,local):
 footway_exclusions.append(q.pg(local))
def drape(b,start,q=None,ofs=0,grade=None):
 if start>=len(b.v):return
 # Work at full precision over local geometry before applying the object transform.
 pts=np.asarray(b.v[start:],dtype=np.float64)
 xx,yy=pts[:,0],pts[:,1]
 if q:
  u=q.x+q.co*xx-q.si*yy;v=q.y+q.si*xx+q.co*yy
 else:u,v=xx,yy
 zz=(grade(u,v) if grade else zgrid(u,v))-(q.z if q else 0)
 pts[:,2]+=zz+ofs
 b.v[start:]=pts.tolist()
def kerbline(b,l,q=None,height=.126,width=.164,style='curb',unit=.882,gap=.012,near=1):
 n=max(1,round(l.length/unit))
 start=len(b.v)
 for j in range(n):
  u,v,theta=section(l,l.length*(j+.5)/n)
  b.block(u,v,-.06,l.length/n-gap,width,height+.06,style,theta,'greystone'if near else style)
  count['kerb']+=1
 drape(b,start,q)
def ringstones(b,c,z,sector,radii,colors,steps=65,grout=.011,rng=None,thick=.067):
 if not rng:rng=Random(987)
 a0,a1=sector;cx,cy=c
 def pp(r,a):return (cx+r*cos(a),cy+r*sin(a))
 for n,(r1,r2)in enumerate(zip(radii,radii[1:])):
  w=(r1+r2)*.5;N=max(3,round((a1-a0)*w/steps)) if steps<5 else int(steps)
  spread=(a1-a0)/N
  offset=.5*spread if n%2 else 0
  for j in range(-1 if offset else 0,N):
   u=max(a0,a0+j*spread+offset)+grout*.5/w
   v=min(a1,a0+(j+1)*spread+offset)-grout*.5/w
   if v-u<.001:continue
   clr=colors[n%len(colors)]
   if clr.startswith('grain'):clr+=str(rng.randrange(6))
   quad=[pp(r1+.5*grout,u),pp(r2-.5*grout,u),pp(r2-.5*grout,v),pp(r1+.5*grout,v)]
   if thick:
    k=len(b.v)
    for h in [z-thick,z]:b.v.extend((x,y,h)for x,y in quad)
    b.face((k+3,k+2,k+1,k),clr)
    b.face((k+4,k+5,k+6,k+7),clr)
    for t in range(4):b.face((k+t,k+(t+1)%4,k+(t+1)%4+4,k+t+4),clr)
   else:b.poly([(*p,z)for p in quad],clr)
   count['paver']+=1


# Parking centres: world x, y, tyre contact level, vehicle bearing (front +Y), campus sector.
carsites=[]

