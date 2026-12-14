from font_paths import font_path
from PIL import ImageFile; ImageFile.LOAD_TRUNCATED_IMAGES=True
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import sys,math
folder=Path('ref/photos')
pics=[]
for path in sorted(folder.glob('*.jpg')):
 if path.stat().st_size<23000 or 'xyfg' in path.name:continue
 if len(sys.argv)>1 and not any(path.stem.startswith(t) for t in sys.argv[1:]): continue
 try:im=Image.open(path)
 except:continue
 if im.width>=470 and im.height>=280:pics.append(path)
font=ImageFont.truetype(font_path('Supplemental/Arial.ttf'),17)
for k in range(0,len(pics),32):
 p=pics[k:k+32]
 print(k,len(p),p[0],p[-1])
 sheet=Image.new('RGB',(1440,248*math.ceil(len(p)/4)),(25,25,25)); dr=ImageDraw.Draw(sheet)
 for j,f in enumerate(p):
  im=Image.open(f).convert('RGB');im.thumbnail((354,220));x=j%4*360;y=j//4*248
  sheet.paste(im,(x+(360-im.width)//2,y));dr.text((x+10,y+220),f.stem,font=font,fill='white')
 sheet.save(f'preview/photos{k//32}.jpg',quality=89)
