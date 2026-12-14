"""Brushed-metal letters and coloured relief at Haichuan. The current campus
photographs show the school name. The monument was kept when the lettering changed.
Identification marks reconstructed in geometric relief, not supplied logo artwork.
"""
from font_paths import font_path
from masonry import *
from shapely.affinity import rotate
from shapely.geometry import Point
from math import *
def inks():
 if 'semInk' in mats:return
 for k,c,rough,metal in [('semInk','182352',.316,.302),('semLetter','303133',.42,.42),('semWhite','f3f1ea',.364,.26),('semRed','c91329',.216,.29),('semLip','4d5964',.279,.631),('semSide','253136',.247,.731)]:
  material(k,c,rough,metal,0,.109,2.18,.00067)
 for k,c in [('semChisel','a8a8a3'),('semBasalt','c6c5c0')]:
  ma=material(k,c,.626,.136,0,.47,83.351,.00221)
  noise=next(v for v in ma.node_tree.nodes if v.type=='TEX_NOISE')
  noise.inputs['Detail'].default_value=3.08
  ramp=next(v for v in ma.node_tree.nodes if v.type=='VALTORGB').color_ramp
  ramp.elements[0].position=.361;ramp.elements[1].position=.631
def raised(b,txt,x,y,z,width,height,en=False,weight=.011,thickness=.053):
 gs=[];t=0
 for ch in txt:
  if ch==' ':
   t+=.308;continue
  shape=glyph(ch,font_path('Supplemental/Arial Bold.ttf')) if en else glyph(ch)
  if shape.is_empty:continue
  l,f,r,c=shape.bounds
  gs.append(translate(shape,t-l,-(c+f)*.5))
  t+=r-l+(.048 if en else .092)
 g=unary_union(gs).buffer(weight,quad_segs=1,join_style=2)
 # Dark sides, slightly brighter bevel, then the front of each pin-mounted character.
 a,v,c,d=g.bounds
 g=scale(translate(g,-(a+c)*.5,-(v+d)*.5),width/(c-a),height/(d-v),origin=(0,0))
 g=translate(g,x,z).simplify(.00031,preserve_topology=True)
 solid_xz(b,g,y-thickness,thickness+.003,'semSide')
 solid_xz(b,g.buffer(-.00078,quad_segs=1,join_style=2),y-thickness-.002,.003,'semLetter')
def gardenword(b):
 inks()
 # Relative dimensions measured from the winter front view, with the two
 # lock-ups and kerb perpendicular to the optical axis.
 outline=[(-4.071,.604),(-4.071,2.107),(-3.114,2.107),(-2.844,1.259),(-2.576,2.107),(-.729,2.107),(-.729,1.677),(-1.758,1.677),(-1.758,1.502),(-.729,1.502),(-.729,1.151),(-1.758,1.151),(-1.758,.963),(-.729,.963),(-.729,.604),(-2.347,.604),(-2.347,1.546),(-2.648,.604),(-3.021,.604),(-3.423,1.578),(-3.423,.604)]
 solid_xz(b,Polygon(outline),-.441,.831,'semChisel')
 # The slots of the E retain a granite web behind the recessed cuts.
 for u,v in [(1.494,1.687),(.957,1.157)]:
  b.block(-1.236,.049,u,1.035,.571,v-u,'semChisel')
 b.block(1.68,.046,.704,4.862,.544,1.118,'semBasalt')
 for x in [-3.782,-1.944,.374,3.697]:b.block(x,.028,-.422,.374,.426,1.173,'semChisel')
 raised(b,'大连理工大学经济管理学院',1.68,-.225,1.403,3.563,.283,weight=.0183,thickness=.055)
 raised(b,'DUT SCHOOL OF ECONOMICS AND MANAGEMENT',1.68,-.225,1.069,3.225,.138,True,.0074,.038)
 for xx in [-4.049,-.766]:
  b.block(xx,-.443,2.066,.009,.011,.036,'semBasalt')
def crest(b,x,y,z,r,a=0):
 inks()
 start=len(b.v)
 for back,front,rad,m in [(.061,-.064,1.,'semLip'),(-.059,-.084,.989,'semInk'),(-.081,-.089,.938,'semWhite'),(-.088,-.094,.771,'semInk')]:
  b.tube((0,back,0),(0,front,0),rad,m,96)
 # Letter positions are laid out along the arc. Preserve the local baseline
 # so descenders and the space between each word remain visible.
 txt='DUT SCHOOL OF ECONOMICS AND MANAGEMENT'
 angular=np.deg2rad(227.4)
 raw=[];total=0
 for c in txt:
  if c==' ':total+=.498;continue
  g=glyph(c,font_path('Supplemental/Times New Roman.ttf'))
  if g.is_empty:continue
  l,d,h,t=g.bounds
  w=h-l;u=total+w*.5
  raw.append((translate(g,-(l+h)*.5,-(d+t)*.5),u))
  total+=w+.071
 for g,u in raw:
  a0=(.5-u/total)*angular
  f=scale(g,angular*.846/total,.119,origin=(0,0))
  f=rotate(translate(f,0,.854),a0,origin=(0,0),use_radians=True)
  solid_xz(b,f.simplify(.00065,preserve_topology=True),-.095,.007,'semInk')
 white=Point(0,0).buffer(.867,quad_segs=32).intersection(box(-1,-.581,1,-.407))
 solid_xz(b,white,-.096,.009,'semWhite')
 sign(b,'大连理工大学经济管理学院',0,-.097,-.495,1.102,.081,'semInk',.0043)
 tight_text(b,'1980',0,-.094,-.849,.283,.096,'semInk',.005)
 for d in [-1,1]:b.tube((.226*d,-.088,-.817),(.226*d,-.099,-.817),.016,'semInk',10)
 # Three dots, then a glint. The striped lower arms stay open to the blue disc.
 for t,rad in [(.664,.062),(.539,.0463),(.45,.0301),(.376,.0165)]:
  b.tube((0,-.092,t),(0,-.101,t),rad,'semRed' if t>.4 else 'semWhite',32)
 main=Polygon([(-.466,-.323),(-.466,.426),(-.131,.426),(0,.167),(.126,.426),(.466,.426),(.466,-.323),(.258,-.323),(.258,.233),(.093,-.323),(-.083,-.323),(-.256,.233),(-.256,-.323)])
 for j in range(11):main-=box(-.359,-.315+.0394*j,.53,-.298+.0394*j)
 solid_xz(b,main,-.102,.009,'semWhite')
 # Red cursive e: two cubics define each side of the bowl and tapering diagonal.
 lines=[]
 def cubic(p,q,s,t):
  for v in np.linspace(0,1,29,endpoint=False):
   lines.append(tuple((1-v)**3*i+3*(1-v)**2*v*j+3*(1-v)*v**2*k+v**3*l for i,j,k,l in zip(p,q,s,t)))
 cubic((.044,.023),(.359,.223),(.341,.324),(.096,.203))
 cubic((.096,.203),(-.161,.082),(-.52,-.271),(-.152,-.259))
 cubic((-.152,-.259),(.073,-.243),(.416,.105),(.566,.221))
 cubic((.566,.221),(.366,.12),(.09,-.184),(-.128,-.209))
 cubic((-.128,-.209),(-.378,-.226),(-.031,.087),(.12,.163))
 cubic((.12,.163),(.294,.249),(.188,.14),(.044,.023))
 solid_xz(b,Polygon(lines).buffer(0),-.114,.013,'semRed')
 place(b,start,x,y,z,a,r)

