"""Fine contour plumage and tips. Built in the same object as the animated head and wings."""
from botany import *
def coat(b,spline,k,contract,wild=False,sex=False,dark=False):
 # Small contour feathers. Work from back to front and from waterline to
 # mantle, so that lower rows overlap the breast at the join to the wings.
 r=Random(118224+261*k)
 X=np.asarray(spline.x)
 def ample(x,a,s,off):
  y,z,wr,hr=spline(x)
  return (x,(y+(wr+off)*cos(a))*s,z+(hr+off)*sin(a))
 sw=not wild
 for side in (-1,1):
  for j in range(12):
   frac=j/11.;ci=-.236+1.938*frac
   for i in range(32):
    t=i/32
    x=X[1]+(X[-2]-X[1])*t+(.011 if j%2 else 0.)+r.uniform(-.004,.004)
    if x<-.21 and ci>.764:continue
    if -.313<x<.109 and ci>1.223:continue
    a=ci+r.uniform(-.062,.062)
    dx=(.037 if sw else .026)*r.uniform(.771,1.214)
    x0=min(X[-1]-.001,x+dx*.8)
    x1=max(X[0],x-dx)
    norm=Vector((0,side*cos(a),sin(a)))
    lateral=Vector((0,-side*sin(a),cos(a)))
    start=ample(x0,a,side,-.0042)
    tip=ample(x1,a-.047-.137*max(.0,x),side,.00189+.00221*r.random())
    sz=r.uniform(.0138,.0195)
    if sw:
     color='幼绒'+str(r.choice([1,1,2,2,2,3,3,4]))
     edge='幼绒'+str(r.choice([3,4,5,6]))
    elif dark:
     color='幼绒'+str(r.choice([0,2,2,1,1,3]));edge='幼绒4'
    elif sex:
     if x>.122+r.uniform(-.017,.022):
      color='胸羽'+str(r.choice([1,2,2,3,4]));edge='胸羽4'
     elif x<-.326:
      color='幼绒1';edge='覆羽5'
     else:
      color='覆羽'+str(r.choice([5,6,6,7,7,7,8]));edge='覆羽7'
    else:
     color='斑羽'+str(r.choice([1,2,2,3,4,4,4,5]));edge='斑羽'+str(r.choice([6,7,7,8,8]))
    contract(b,start,tip,lateral,norm,sz,.00296,color,edge,3)
def whitebar(b,spline,sign,k,contract):
 # White primaries are mostly concealed under resting black scapulars.
 for j in range(8):
  x=-.146-j*.0267
  y0,z,w,h=spline(x)
  a=-.302+.08*sin(j*.579+k)
  q=(x,sign*(y0+w*cos(a)-.003),z+h*sin(a))
  y0,z,w,h=spline(x-.095)
  e=.734 if k==1 else .562 if k==0 else .931
  p=(x-.095,sign*(y0+w*cos(a)+.017*e),z+h*sin(a)-.009*e)
  contract(b,q,p,(0,.17*sign,1),(.0,.954*sign,-.34),.0093*e,.0046,'swanwhite','覆羽7',6)
def taper(b,rr,k,s,contract):
 # Curled coverts above the rump. Two staggered tracts. The tips turn up
 # before their trailing margin and bend laterally at a varying rate.
 for row in range(2):
  for j in range(12 if not row else 10):
   f=j/(11.-row*2)
   xx=-.247+.278*f+.022*row
   y0=s*(.051+.073*row+.017*sin(7*f+.427*k))
   z0=.145+.078*sin(3.14*f)-.028*row
   arc=rr.uniform(.79,1.043)*(.93+.17*(k==1))
   L=.177*rr.uniform(.713,1.147)
   w=rr.uniform(.035,.047)
   lift=rr.uniform(.074,.119)*(1.132-.521*f)*arc
   strip=len(b.v);n=9
   twist=rr.uniform(-.568,1.141)
   offset=rr.uniform(.37,1.169)
   col=rr.choice(['幼绒0','幼绒1','幼绒3','幼绒2','幼绒2','幼绒3'])
   for i in range(13):
    t=i/12
    shift=.316*t+.514*sin(2.18*t+twist)
    cx=xx-L*(1.136*t+.092*sin(4.11*t)-.147*t**3)
    cy=y0+s*(.034*t+.021*sin(5.331*t-1.424)*t+.034*twist*t*t)
    cz=z0+lift*(.53*t+.558*t**2+.22*sin((4.19+offset)*t+.31)*t+.21*offset*sin(7.35*t)*t)
    norm=Vector((.11+.711*t,s*shift,.912-.164*t)).normalized()
    side=Vector((-.15*t,s,-shift)).normalized()
    for jj in range(n):
     u=jj*2/(n-1)-1.
     rib=.96-.13*sin(t*1.829)
     wide=w*(.201+rib*max(0.,sin(pi*t**1.271))**.516)
     pt=Vector((cx,cy,cz))+side*(u*wide)+norm*(.172*(1-u*u)*wide-.00434*u*u*t*t)
     if jj==n//2:pt.z+=.000685
     if i in (9,10,11,12):pt.z+=rr.uniform(-.000462,.000461)
     b.v.append(tuple(pt))
     if i*jj:
      q=len(b.v)-n-2
      m='羽缘'+str((j+row)%3) if i==12 or jj==8 and i>=9 else col
      idx=(q,q+n,q+n+1,q+1)
      b.face(idx if s<0 else idx[::-1],m,True)
def cervix(b,r,pts,widths,contract):
 # Neck feathers form overlapping slanting rows. The centreline and the
 # outer colour grade are continuous throughout the length of the neck.
 length=len(pts)
 for j in range(2,length-1):
  p=Vector(pts[j]);n=(Vector(pts[j+1])-Vector(pts[j-1])).normalized()
  lateral=n.cross(Vector((0.,1.,0.))).normalized()
  forward=lateral.cross(n)
  count=round(1.106*tau*widths[j]/.01296)
  for i in range(count):
   alpha=tau*(i+.443*(j%2)+r.uniform(-.157,.157))/count-.0876*j
   out=cos(alpha)*forward+sin(alpha)*lateral;v=out.cross(n)
   off=r.uniform(-.0056,.0049)+.00261*sin(alpha*2.181+j*.474)
   base=p+out*(widths[j]-.00211)+n*off
   end=Vector(pts[j-1])+out*(widths[j-1]+r.uniform(.00058,.00154))-n*(r.uniform(.00421,.00846)-off)+v*r.uniform(-.003,.003)
   col=r.choice([1,1,1,2,2,2,3,3,3,4])
   m='幼绒'+str(col)
   edge='幼绒'+str(min(6,col+1+(1 if r.random()<.162 else 0)))
   contract(b,base,end,v,out,r.uniform(.0068,.00924),.000832,m,edge if r.random()<.72 else None,4)
   if r.random()<.65:
    a0=end+.00061*out
    b.tube(end-.004*v,.5*(end+a0)+v*.003-n*r.uniform(.00126,.00336),.000362,edge,3,.000163)
def headcap(b,P,sw,male,ink,contract):
 r=Random(1893+int(sw)*2)
 for sd in (-1,1):
  for j in range(12):
   a0=-.818+j*.218
   for i in range(12):
    x=-.054+.0093*i+.00232*(j%2)
    a=a0+r.uniform(-.058,.059)
    if -.26<a<.605 and x>-.006:continue
    if x>.034 and a<.941:continue
    if x<-.036 and a<-.038:continue
    def ring(x0,a0,dr):
     y,z,w,h=P(x0)
     return (x0,sd*(y+(w+dr)*cos(a0)),z+(h+dr)*sin(a0))
    start=ring(x+.006,a,-.00197);tip=ring(max(x-.0136,-.069),a-.019,.0011)
    color='幼绒'+str(r.choice([1,1,2,2,3,3]))if sw else ('绿头'+str(r.randrange(1,5))if male else '斑羽'+str(r.randrange(1,5)))
    contract(b,start,tip,(0,-sd*sin(a),cos(a)),(0,sd*cos(a),sin(a)),.00682,.001116,color,None,3)
def sailduck(b,sg,r,male,dark,body,contract,surface):
 wingmat=body[3] if not male else '覆羽4' if not dark else '幼绒1'
 # Slightly raised above the flank. Sample each cover from the curved base
 # at its own x position; otherwise the last angular row cuts through the back.
 wing=surface(b,[(-.421,.073*sg,.122,.007,.007),(-.366,.084*sg,.124,.062,.038),(-.24,.097*sg,.117,.082,.071),(-.117,.106*sg,.121,.093,.086),(-.021,.106*sg,.121,.094,.086),(.097,.104*sg,.109,.069,.058),(.161,.093*sg,.092,.012,.014)],wingmat,24,4)
 def loc(x,a,rad):
  y,z,w,h=wing(x)
  return (x,y+(w+rad)*sg*cos(a),z+(h+rad)*sin(a))
 for i in range(8):
  a=-.573+.346*i
  for j in range(13):
   x=.099-.036*j-.014*(i%2);alpha=a+r.uniform(-.05,.05)
   if male:
    c='覆羽'+str(r.randrange(3,7))if not dark else '幼绒'+str(r.randrange(1,5))
    if i==1 and j in (6,7,8,9,10,11):c='水禽翅'+str(r.randrange(2,5))
    if i==0:c=body[2]
    if i>5:c=body[3]if dark else '覆羽'+str(r.choice([2,3,3,4]))
   else:c='斑羽'+str(r.randrange(0,5) if dark else r.randrange(0,5))
   edge='斑羽7' if not male and not dark else '幼绒1'if dark else '覆羽7'
   if i==1 and j in (5,11) and male:edge='水禽翅6'
   q=loc(min(.154,x+.04),alpha,-.012)
   t=loc(max(-.413,x-.069),alpha-.093,.0082)
   contract(b,q,t,(.0,-sg*sin(a),cos(a)),(.0,sg*cos(a),sin(a)),.02246,.0062,c,edge,5)

