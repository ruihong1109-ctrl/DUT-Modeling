from PIL import Image,ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES=True
import sys
for t in sys.argv[1:]:
 im=Image.open('ref/'+('land/L'+t.zfill(3) if t.isdecimal()else'photos/'+t)+'.jpg').convert('RGB')
 im.thumbnail((1400,920));im.save('preview/R'+t+'.jpg',quality=92)
