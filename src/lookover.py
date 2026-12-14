from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import cv2,json,math
import numpy as np
from collections import Counter
cv2.setNumThreads(1)
seen=set(); scored=[]; q='lookover'
for f in sorted(Path('ref/search').glob('*.review.json'),key=lambda a:a.stat().st_mtime):
 for i,x in enumerate(json.load(open(f))):
  if 'digest'not in x or x['digest']in seen:continue
  seen.add(x['digest'])
  if 'dlut.edu.cn' not in x['source']:continue
  w,h=x['size']
  if w*h<180000 or w<535 or h<303:continue
  im=cv2.imread(str(x['file']),cv2.IMREAD_REDUCED_COLOR_4)
  if im is None:continue
  a=cv2.resize(im,(192,120),interpolation=cv2.INTER_AREA)
  b,g,r=cv2.split(a)
  grey=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
  green=(g>=r*1.065)&(g>=b*1.063)&(g>28)
  golden=(g>1.196*b)&(r>1.013*g)&(r>112)
  water=(b>=g*.993)&(g>r*1.04)&(g>35)&(b>80)
  if green.mean()+golden.mean()*.25<.045:continue
  edges=cv2.Canny(grey,81,143)
  ed=(edges/255).reshape(6,20,8,24).mean((1,3))
  sc=ed[:4].mean()*.52+ed[3:].mean()*.59+.131*green.mean()+.026*golden.mean()+.136*water[:60].mean()+.124*(b[:50].mean()/255)
  sc-=.133*(grey>240).mean()
  scored.append((sc,x['file'],f.name.split('.')[0],i))
scored.sort(reverse=True)
w,h=117,87;m=10;n=8
print(len(scored))
for page in range(min(8,math.ceil(len(scored)/m/n))):
 can=Image.new('RGB',(w*m,h*n))
 dr=ImageDraw.Draw(can)
 for k,(score,z,folder,i)in enumerate(scored[page*m*n:][:m*n]):
  with Image.open(z) as im:
   im.draft('RGB',(w-1,h-15));im.thumbnail((w-1,h-15))
   u=k%m*w;v=k//m*h
   can.paste(im,(u,v));dr.text((u,v+h-14),folder+' '+str(i))
 can.save('preview/'+q+str(page)+'.jpg',quality=91)

