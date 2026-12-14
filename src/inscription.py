"""Vector geometry of the three painted characters. Restrict the red-ink extraction to the stone."""
from PIL import Image
from scipy import ndimage
import numpy as np
from shapely.ops import unary_union
from shapely.geometry import box
from pathlib import Path
import json
im=np.array(Image.open('ref/land/L066.jpg').convert('RGB')).astype(float)
# Red paint on the face of the ochre stone.
r,g,b=np.moveaxis(im,-1,0)
a=(r>28)&(r/(g+2)>2.64)&(g<39)&(b<40)
chars=[]
for x0,y0,x1,y1 in [(315,402,433,517),(322,542,419,624),(301,641,426,748)]:
 s,t=int(x0*1654/1400),int(y0*930/787);u,v=int(x1*1654/1400),int(y1*930/787)
 patt=a[t:v,s:u]
 m,nn=ndimage.label(patt,np.ones((3,3)))
 masses=np.bincount(m.ravel())
 mask=(masses[m]>9)&(m>0)
 for row in mask[::5]:print(''.join('*' if c else' ' for c in row[::2]))
 runs=[]
 for y,line in enumerate(mask):
  ch=np.where(np.diff(np.r_[0,line,0]))[0]
  runs.extend(box(x0,-y-1,x1,-y)for x0,x1 in ch.reshape((-1,2)))
 pg=unary_union(runs).buffer(1.3,quad_segs=5).buffer(-1.14,quad_segs=4).simplify(.81)
 print(len(runs),pg.bounds,pg.area,pg.is_valid)
 chars.append(pg.wkt)
Path('build/lake_letters.json').write_text(json.dumps(chars))
