"""Detailed cladding, openings and curtain-wall kits for the Lingshui architectural models.
The local front is -Y. Pattern sizes are layout estimates in metres."""
from craft import *
def architectural_palette():
 for prefix,cols in {
  'onyx':['252a33','222631','212733','292c36','282d36','30313a','242832','2c2e39'],
  'whitesilver':['c5c6c2','cbcac8','c3c6c6','c6c5bf','c1c4c7','c2c5c4','c7c7c5','c6cacb'],
  'copperpanel':['b95e44','b05a3b','c46d4b','b85d3f','b66542','b86144','c66848','c8724b'],
  'greytiles':['9b9792','a7a29b','a4a39d','979594','99958e','95918a','9d9c97','a9a6a2'],
  'ivoryboard':['dcd6c6','ddd7c9','ddd6c9','e1dacb','d8d3c4','e0d9cb','ded7c9','d9d3c5']
 }.items():
  for j,c in enumerate(cols):material(prefix+str(j),c,.328 if prefix not in ('greytiles','ivoryboard') else .637,.315 if prefix in ('onyx','copperpanel','whitesilver')else .012,0,.085,3.85,.0021)
 for i,c in enumerate(['7d939f','587586','415d6b','86a1b0','9dacae','637c86','6488a4','486478','849398','b4c0bb','477292','587986','b3b9b8','7d97a8','3f576d','a6bbbb']):
  material('curtain'+str(i),c,.109+.017*(i%4),.349+(i%5)*.059,0,.08,1.43,0,True)
 for i,c in enumerate(['455d70','547287','4a667c','426371','364b60','305169','365973','3d536b','526779']):
  material('tallglass'+str(i),c,.154,.443,0,.056,4,0,True)
 for i,c in {'recess':'171f2a','sidelight':'506b7c','aluframe':'c8cece','inset':'141922','anthracite':'20232c','midgrey':'586676','anodized':'a9b5b7','paneljoint':'5b6061','opal':'b5ccc8','tin':'bfcacc','highsteel':'f1f2e6','stonecold':'828181','panelcream':'dbd6c6','curtainwhite':'d1d6d0','windowwhite':'ddded5','biscuit':'e2d1b3','palealum':'c7c5bd'}.items():
  material(i,c,.32 if i!='stonecold' else .651,.37 if i not in ('inset','biscuit','panelcream','stonecold')else .017,0,.041,5,.002)
 material('warmstrip','ffdfa4',.42,.07,1.103)
def clap(b,x,y,z,w,h,size,pattern='onyx',a=0,depth=.081,gap=.023,seed=54,detail=1,mask=None):
 """Individual cassettes, square return edges and visible seams."""
 nx=max(1,round(w/size[0]));nz=max(1,round(h/size[1]));dx=w/nx;dz=h/nz
 rr=Random(seed)
 i0=len(b.v)
 if not mask:b.block(0,0,0,w,depth*.683,h,'inset'if pattern=='onyx'else 'paneljoint')
 for j in range(nz):
  for k in range(nx):
   xx=(k-(nx-1)*.5)*dx;zz=j*dz
   if mask and not mask(xx,zz):continue
   tint=pattern+str(rr.randrange(8))
   if detail:b.block(xx,-depth*.5,zz+gap*.5,dx-gap,depth*.489,dz-gap,tint)
   else:
    df=depth*.745
    b.poly([(xx-(dx-gap)*.5,-df,zz+gap*.5),(xx+(dx-gap)*.5,-df,zz+gap*.5),(xx+(dx-gap)*.5,-df,zz+dz-gap*.5),(xx-(dx-gap)*.5,-df,zz+dz-gap*.5)],tint)
 count['panel_cassettes']+=nx*nz
 place(b,i0,x,y,z,a)
def ribbon(b,x,y,z,w,ht,n,a=0,panel='skyglass',edge='anodized',bar=.069,split=.68,deep=.12,seed=0,shade=True):
 """A backed continuous strip of glazing split into individual panes."""
 j=len(b.v);rr=Random(seed)
 b.block(0,0,0,w,.129,ht,'inset')
 pitch=w/n
 for k in range(n):
  xx=(k-(n-1)*.5)*pitch
  c=rr.choice(panel) if type(panel)!=str else panel
  b.block(xx,-.066,.023,pitch-.021,.073,ht-.046,c)
  if shade and rr.random()<.082:
   wd=(pitch-.073)/9
   for i in range(9):b.block(xx+(i-4)*wd,-.108,.044,wd*.27,.013,ht-.088,'curtainwhite')
 for k in range(n+1):b.block((k-n*.5)*pitch,-.123,0,bar,deep,ht,edge)
 for v in [0,ht-bar]+([ht*split]if split else []):b.block(0,-.123,v,w+bar,deep+.003,bar,edge)
 place(b,j,x,y,z,a);count['panels']+=n
def grille(b,x,y,z,w,h,a=0,dy=.193,th=.056,deep=.164,cl='silver',edge='frame',bg=None):
 j=len(b.v);n=ceil(h/dy);dy=h/n
 if bg:b.block(0,.07,0,w+.018,.126,h,bg)
 for k in range(n):b.block(0,-deep*.51,(k+.5)*dy,w,deep,th,cl)
 for k in range(ceil(w/1.56)+1):
  b.block(-w*.5+w*k/ceil(w/1.56),-.024,0,.044,deep,h,edge)
 place(b,j,x,y,z,a)
def hinged(b,x,y,z,w,h,ang,gl='smoked',m='iron',th=.052):
 j=len(b.v)
 b.block(x,y,z,w,.08,h,gl)
 for d in [-1,1]:b.block(x+d*.5*(w-th),y-.036,z,th,.076,h,m)
 for z0 in [z,z+h-th]:b.block(x,y-.041,z0,w-th,.083,th,m)
 tilted(b,j,(x,y,z+h),'X',-ang)
def tallcurtain(b,x,y,z,w,h,n,m,a=0,seed=774,detail=2,bright=True):
 # Photographs after the 2024 Haishan reglazing show silver caps, dark ventilation sashes and intermittent blinds.
 rr=Random(seed);dx=w/n;dz=h/m
 i0=len(b.v)
 b.block(0,.158,0,w,.455,h,'recess')
 if bright:
  cols=['curtain'+str(k)for k in [0,0,3,3,4,5,6,7,9,8,0,1,10,13,5,8,4,1]]
 else:cols=['tallglass'+str(k)for k in range(9)]
 edge='aluframe' if bright else 'midgrey';ss='tin' if bright else 'frame'
 for j in range(m):
  v=dz*j;rh=dz*.287
  # Recessed slab band and a flush top light.
  b.block(0,-.027,v,w,.149,rh,ss)
  for k in range(n):
   xx=(k-(n-1)*.5)*dx;shade=rr.choice(cols);color='midgrey' if not bright else rr.choice(('anodized','pewter','anodized','whitesilver3','midgrey','pewter'))
   b.block(xx,-.101,v+.032,dx-.031,.081,rh-.044,color)
   b.block(xx,-.107,v+rh,dx-.038,.104,dz-rh-.023,shade)
   if k%2:
    v0=v+rh+.727
    if rr.random()<.134 and detail:
     hinged(b,xx,-.208,v0,dx-.117,1.159,rr.uniform(.062,.197),'tallglass3','frame',.054)
     b.block(xx,-.184,v0-.049,dx-.07,.091,.077,'iron')
    else:
     for hv in [.709,1.871]:b.block(xx,-.191,v+rh+hv,dx-.023,.077,.057,'graphite')
     for s1 in (-1,1):b.block(xx+s1*(dx/2-.073),-.187,v+rh+.699,.053,.073,1.23,'frame')
   if detail and (not k%2) and rr.random()<.24:
    c=rr.choice(['silver','curtainwhite','skyglass','aluframe','steelglass'])
    n0=rr.randint(4,10);a0=rr.uniform(-.09,.07)
    for j0 in range(n0):
     h=(dz-rh-.173)
     b.block(xx+(j0-(n0-1)*.5)*(dx-.22)/n0,-.159,v+rh+.082,(dx-.29)/n0*.422,.018,h,c,a0)
   count['curtain_pane']+=1
  for offset,d,h0 in [(.037,.261,.061),(rh-.023,.245,.075),(dz*.492,.28,.071),(dz-.076,.238,.063)]:
   b.block(0,-.172,v+offset,w+.046,d,h0,edge)
  b.block(0,-.211,v+rh-.071,w+.091,.237,.043,'anodized')
  if detail==2:
   # Small end returns at the horizontal fins.
   for s1 in [-1,1]:b.block(s1*w*.5,.24,v+rh-.071,.076,1.214,.069,edge)
 for j in range(n+1):
  xx=(j-n*.5)*dx
  b.block(xx,-.171,-.015,.06,.174,h+.033,edge)
  if j%6==0 and detail==2:b.block(xx,-.312,-.1,.046,.041,h+.547,ss)
 b.block(0,-.145,h-.029,w+.097,.397,.094,ss)
 b.block(0,-.128,-.065,w+.089,.392,.089,ss)
 place(b,i0,x,y,z,a)
def leaf_door(b,x,y,z,w,h,a=0,side='silver',panel='deepglass',glass=True):
 k=len(b.v)
 b.block(0,.036,0,w+.172,.173,h+.125,'frame')
 for d in (-1,1):
  b.block(.25*w*d,-.054,.063,w*.5-.117,.09,h-.131,panel)
  for off in [0,w*.48*d]:b.block(off,-.115,.014,.081,.093,h,side)
  b.block(d*.25*w,-.122,0,w*.5-.08,.108,.152,side)
  if glass:b.block(d*.25*w,-.127,h*.466,w*.5-.08,.086,.049,side)
  for v in [h*.323,h*.57]:b.tube((d*.131,-.094,v),(d*.131,-.227,v),.021,side,8)
  b.cyl(d*.131,-.224,.319*h,.019,h*.26,side,9)
 b.block(0,-.101,h-.044,w,.126,.088,side)
 place(b,k,x,y,z,a)

