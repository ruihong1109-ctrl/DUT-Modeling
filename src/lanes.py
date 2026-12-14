"""Metric road traffic paint, recessed gratings and kerbs following the actual TIN.
The local X direction of a lane is the direction of travel and Y is left.
"""
from paving import *
from hardscape import streetlighting
from architecture import glyph,wordmark
from valley import section,offset,curve
from botany import strand
from shapely.ops import substring
import soil
import numpy as np
lined=[]
landscaped=[]
def coat():
 if '路漆 · 白'in mats:return
 for key,c,rough,metal,g in [('白','e5e4cf',.68,.0,.23),('黄','e5b367',.7,.0,.183),('灰','83807a',.75,.0,.364),('钢','8e999c',.354,.585,.081),('天蓝','1570a0',.492,.387,.112),('幕蓝','0b527d',.518,.051,.157),('白钢','dadbd4',.338,.553,.082),('青铁','4f514a',.528,.384,.183),('灰铁','67665e',.487,.451,.182),('石','b6b3ac',.75,.051,.275),('胎纹','525256',.86,.0,.243)]:
  material('路漆 · '+key,c,rough,metal,0,g,5.75,.0041)
def follow(b,st,end=None):
 if len(b.v)==st:return
 pts=np.asarray(b.v[st:end])
 flat,inv=np.unique(np.round(pts[:,:2],5),axis=0,return_inverse=True)
 zz=np.asarray([soil.floor(x,y) for x,y in flat])
 pts[:,2]+=zz[inv];b.v[st:end]=pts.tolist()
def cuboid(b,p,u,v,w,d,m='路漆 · 白',ztop=.0123,step=.637,h=.012):
 # Breaking the stripe into short segments stops the painted edge from spanning a crest.
 x,y,a=p
 s=len(b.v);n=max(1,round(w/step));nn=max(1,round(d/step))
 for i in range(n):
  for j in range(nn):
   xx,yy=move2(x,y,a,u+(i-(n-1)/2)*w/n,v+(j-(nn-1)/2)*d/nn)
   b.block(xx,yy,ztop-h,w/n+.00006,d/nn+.00006,h,m,a)
 follow(b,s)
def crossing(b,p,width=7.18,length=3.487,bars=9,d0=.0,stop=1,sides=2,shift=0.,lift=0.):
 coat();x,y,a=p
 c=(width-.259)/bars
 for j in range(bars):cuboid(b,p,d0,c*(j-(bars-1)/2)+shift,length,c*.517,ztop=.0152+lift)
 if stop:
  for j in range(sides):
   sg=1 if j==0 else -1
   cuboid(b,p,d0-sg*(length*.5+1.734),-sg*width*.247+shift,.294,width*.438,ztop=.014+lift)
 count['人行横道']+=1
def letters(b,ln,d,txt,y=-1.734,w=.935,h=1.73,pitch=2.828,invert=False):
 coat()
 st=len(b.v)
 for j,c in enumerate(txt):
  s=d+(-1 if invert else 1)*pitch*j
  x0,y0,a=section(ln,s);a+=pi if invert else 0.
  g=glyph(c);l,b0,r,t=g.bounds
  g=affinity.scale(affinity.translate(g,-.5*(r+l),-.5*(t+b0)),w/(r-l),h/(t-b0),origin=(0.,.0))
  # The horizontal baseline lies perpendicular to the road centreline.
  pp=Frame(*move2(x0,y0,a,.0,y),.0,a-pi*.5).pg(g)
  b.extrude(pp,.005,.009,'路漆 · 白')
 follow(b,st)
def stripe(b,ln,d0,d1,ofs,width=.125,mode='白',dash=0,gap=2.7,top=.013,step=.729):
 coat()
 t=d0;st=len(b.v)
 while t<d1-.01:
  end=min(t+dash,d1)if dash>.0 else d1
  n=max(1,round((end-t)/step));p0=None
  for u in np.linspace(t,end,n+1):
   x,y,a=section(ln,u)
   sp,ep=move2(x,y,a,0.,ofs-width*.5),move2(x,y,a,0.,ofs+width*.5)
   if p0:
    p,q=p0
    b.poly([(*p,top),(*sp,top),(*ep,top),(*q,top)],'路漆 · '+mode)
   p0=(sp,ep)
  t=end+gap
 follow(b,st)
def edge(b,ln,t0,t1,ofs,width=.144,h=.108,pitch=.909):
 coat()
 n=max(1,round((t1-t0)/pitch));st=len(b.v)
 for i in range(n):
  a=t0+(i+.006)*(t1-t0)/n;g=t0+(i+.994)*(t1-t0)/n
  p,q=offset(ln,a,ofs-width/2),offset(ln,a,ofs+width/2)
  v,w=offset(ln,g,ofs-width/2),offset(ln,g,ofs+width/2)
  pts=[p,v,w,q]
  b.extrude(Polygon(pts).buffer(0.),-.115,h+.115,'路漆 · 石',bottom=False)
  count['kerb']+=1
 follow(b,st)
def drain(b,p,d=3.273,m=.81,top=.0148):
 x,y,a=p
 st=len(b.v)
 u,v=move2(x,y,a,.0,d)
 b.block(.0,.0,.0,m,.438,top,'路漆 · 青铁',top='black')
 for i in (-1,1):
  b.block(.0,i*.194,top-.002,m,.033,.006,'路漆 · 灰铁')
  b.block(i*(m/2-.019),0,top-.002,.031,.432,.006,'路漆 · 灰铁')
 for j in range(13):
  b.block((j-6)*(m-.093)/13,.0,top-.001,.024,.389,.004,'路漆 · 灰铁')
 place(b,st,u,v,0,a)
 follow(b,st)
def lid(b,x,y,a,top=.013):
 st=len(b.v)
 b.cyl(.0,.0,-.027,.372,.012+top,'路漆 · 灰铁',40)
 b.cyl(.0,.0,top-.02,.357,.021,'路漆 · 青铁',40)
 b.cyl(.0,.0,top-.003,.339,.008,'路漆 · 灰铁',40)
 for i in range(6):
  z=top+.004
  pts=[(*p,z)for p in circle(0,0,.058+.048*i,32)]
  b.rail(pts,.0032,'路漆 · 青铁',4,True)
 for i in range(17):
  yaw=i*tau/17
  b.block(.169*cos(yaw),.169*sin(yaw),top+.003,.211,.014,.003,'路漆 · 青铁',yaw)
 for j in (-1,1):b.cyl(.0,j*.263,top+.004,.013,.003,'black',10)
 place(b,st,x,y,0.,a);follow(b,st)
def pole(b,x,y,z,a=0,h=7.33,m='路漆 · 白钢',banner=False,detail=1,flag=False):
 coat()
 st=len(b.v)
 b.cyl(.0,.0,-.382,.197,.422,'stone',16)
 b.cyl(.0,.0,.033,.158,.056,m,10,.151)
 b.cyl(.0,.0,.082,.119,.211,'路漆 · 天蓝',14,.094)
 b.cyl(.0,.0,.292,.093,h-.324,m,14,.049)
 b.cyl(.0,.0,.15,.103,.893,'路漆 · 天蓝',14,.094)
 for j in (-1,1):
  for i in (-1,1):b.cyl(i*.094,j*.087,.088,.016,.029,'路漆 · 灰铁',6)
 strand(b,[(.0,.0,h-.841),(.0,-.156,h-.463),(0,-.384,h-.236),(0,-.626,h-.074),(.0,-1.156,h+.09),(.0,-1.79,h+.169)],[.049,.046,.042,.041,.039,.034],m,8)
 b.beam((.0,-1.629,h+.159),(.0,-2.379,h+.257),.271,'路漆 · 钢',.081)
 b.beam((.0,-1.769,h+.132),(.0,-2.251,h+.192),.223,'enamel',.042)
 b.cyl(.0,.0,h-.094,.051,.096,'路漆 · 钢',12,.071)
 b.cyl(.0,.0,h-.009,.064,.074,'路漆 · 钢',12,.006)
 if banner:
  zz=h*.596
  for dh in (-.691,.69):b.tube((.0,.147,zz+dh),(.0,-.808,zz+dh),.021,'路漆 · 白钢',8)
  b.block(.0,-.419,zz-.674,.021,.649,1.341,'路漆 · 幕蓝')
  for side in (-1,1):
   if detail:
    vw=wordmark()
    if vw and not vw.is_empty:lettermesh(b,vw,.013*side,-.419,zz+.291,.562,.106,'enamel',.003,side*pi/2)
    tight_text(b,'DUT',side*.015,-.419,zz+.088,.433,.16,'enamel',.002,side*pi/2)
   for j in range(3):
    b.block(.013*side,-.418,zz-.42+j*.049,.007,.401-.038*j,.016,'路漆 · 天蓝'if j!=2 else'enamel')
 elif flag:
  b.block(.0,-.221,h-.91,.164,.399,.793,'路漆 · 天蓝')
 if detail:
  for zz in [1.0,1.196,h-.927,h-.752]:b.cyl(.0,.0,zz,.098 if zz<h/2 else .069,.023,'路漆 · 钢',12)
  b.block(.0,.089,.409,.071,.031,.303,'路漆 · 钢')
 place(b,st,x,y,z,a)
 streetlighting.append((x,y,z,h,a))
def marked(b,ln,curves,width,sides=(-1.,1.),k=''):
 for aa,bb in curves:
  for side in sides:
   stripe(b,ln,aa,bb,side*(width/2-.224),.094,'黄')
   edge(b,ln,aa,bb,side*(width/2+.043))
   for t in np.arange(aa+8.355,bb-2.3,18.174):drain(b,section(ln,t),side*(width/2-.369))
  if k:lined.append((k,aa,bb,tuple(sides)))

