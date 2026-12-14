"""Inner faces of the sheltered arcade, brick by brick."""
from haichuan import *
def underarch(b,seed):
 # Laid on edge in four rings along the depth of the passage.
 w,h,sag=2.539,3.593,1.254
 z=.003
 r,c,da=arcparams(w,z+h,sag)
 rr=Random(7391+137*seed)
 da0=da+0.0003
 n=round(2*da*(r+.094)/.076);dy=.881/4
 r0=r-.016;gap=.0061
 def pts(r,a):return (r*sin(a),c+r*cos(a))
 for j in range(4):
  y=-.074+j*dy+.0029
  for i in range(n):
   ph0=da0*(2*i/n-1)+.5*gap/r
   ph1=da0*(2*(i+1)/n-1)-.5*gap/r
   lo=r0+rr.uniform(-.0014,.0015)
   for m in [0]:
    pg=Polygon([pts(lo,ph0),pts(lo+.032,ph0),pts(lo+.032,ph1),pts(lo,ph1)])
    solid_xz(b,pg,y,dy-gap,'hcHeader'+str(rr.randrange(6)))
   count['arch_soffit']+=1
  foot=c+r*cos(da)
  m=round((foot-z)/.068)
  dz=(foot-z)/m
  for d in (-1,1):
   x=d*w*.5
   for i in range(m):
    b.block(x,y+.5*dy,z+i*dz+.003,.036+rr.uniform(-.0018,.0018),dy-gap,dz-gap,'hcHeader'+str(rr.randrange(6)))
    count['jamb_return']+=1
 # A recessed bed in the joints so the blue outside light cannot leak through.
 nn=len(b.v)
 intrados=Polygon(arcpath(0,z+h,w,sag,60,-.005)+arcpath(0,z+h,w,sag,60,.049)[::-1]).buffer(0)
 solid_xz(b,intrados,-.063,.854,'hcHeadergrout')
 for d in (-1,1):b.block(d*w*.5,.372,z-.007,.012,.868,foot+.009,'hcHeadergrout')
def shaft(b,x1,x2,center,d):
 midx=.5*(x1+x2);L=(x2-x1)
 b.block(midx,center+1.967*d,.565,L,.811,4.287,'hcGrey')
 st=len(b.v)
 # Returns at both ends engage the bonded side walls. Courses are staggered.
 lim=rectangle(0,.715,L-.016,4.087)
 brickskin(b,lim,'hcGrey',2,seed=427+int(abs(x1)+d))
 b.block(0,.002,.671,L-.031,.097,.204,'hcStone')
 for i in range(13):b.block((i-6)*L/13,-.041,.722,L/13-.006,.027,.159,'hcBasalt')
 b.block(0,.0,4.724,L,.041,.029,'hcReveal')
 place(b,st,midx,center+(1.967-.4055)*d,0,0 if d==1 else pi)
def terminal(b,center):
 # Smaller panels catch the sky reflected in the entrance at the back.
 for x,d in [(-149.781,1.),(-114.176,-1.)]:
  st=len(b.v)
  for u in [-.638,-.162,.162,.638]:
   b.block(u,-.287,1.119,.019,.007,1.93,'hcCap')
  for u in [-.859,-.366,.366,.859]:
   b.block(u,-.253,.883,.059,.04,2.31,'hcFrame')
  for u in [-.712,.712]:
   b.block(u,-.231,.876,.198,.027,2.211,'hcG6')
   b.block(u,-.241,1.879,.229,.025,.049,'hcCop')
  for v in [.858,1.873,3.097]:
   b.block(0,-.242,v,1.931,.033,.033,'hcMullion')
  for u in [-.126,.126]:
   b.cyl(u,-.354,1.626,.024,.671,'anodized',12)
   for v in [1.649,2.244]:b.tube((u,-.241,v),(u,-.354,v),.019,'anodized',9)
  place(b,st,x,center,0,d*pi/2)
