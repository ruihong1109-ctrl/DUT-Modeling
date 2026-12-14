from PIL import Image,ImageOps,ImageDraw,ImageFile
from pathlib import Path
import sys
ImageFile.LOAD_TRUNCATED_IMAGES=True
files=[Path(p)for p in sys.argv[1:]]
k=3 if len(files)>7 else 2 if len(files)>1 else 1
im=Image.new('RGB',(k*510,355*((len(files)+k-1)//k)),'#222625');d=ImageDraw.Draw(im)
for i,f in enumerate(files):
 x=i%k*510;y=i//k*355
 a=Image.open(f);a.thumbnail((507,327));im.paste(a,(x,y));d.text((x+5,y+330),f.stem,fill='white')
im.save('preview/check.jpg',quality=91)
