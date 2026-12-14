from font_paths import font_path
from editlist import *
from PIL import Image,ImageDraw,ImageFont
def moviegrid(keys,pname,t=.49,width=322,cols=4,tag='a'):
 from math import ceil
 h=round(width*9/16)
 out=Image.new('RGB',(cols*width,ceil(len(keys)/cols)*(h+19)),(15,16,17))
 ft=ImageFont.truetype(font_path('Supplemental/Arial.ttf'),14)
 for i,(ix,key,title,start,n)in enumerate(keys):
  frame=round(min(n-1,max(0,t*n)))
  p=Path(f'reel/{tag}/{key}/{frame:04d}.png')
  u,v=i%cols*width,i//cols*(h+19)
  if p.exists():
   im=Image.open(p);out.paste(im.resize((width-2,h-1),Image.Resampling.LANCZOS),(u+1,v))
  ImageDraw.Draw(out).text((u+5,v+h),'%02d  /  %s     %d'%(ix,key,frame),font=ft,fill='#dfe7ee')
 out.save('preview/'+pname+'.jpg',quality=92)
if __name__=='__main__':
 shots0=list(plan())[1:-1]
 for i in range(3):moviegrid(shots0[i*12:(i+1)*12],'finished'+str(i),.46,353 if i<2 else 388,4 if i<2 else 3)

