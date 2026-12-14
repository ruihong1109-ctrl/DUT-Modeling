from pathlib import Path
import cv2,json,os,sys
import numpy as np
from math import ceil
def sheet(group,key,files,labels,cols=4,nx=245,ar=1.5,nmax=32):
 ny=round(nx/ar)
 paths=[]
 for ab in range(0,len(files),nmax):
  li=files[ab:ab+nmax]
  rows=ceil(len(li)/cols)
  frame=np.zeros((rows*(ny+18),cols*nx,3),np.uint8)+22
  for i,t in enumerate(li):
   y=i//cols*(ny+18);x=i%cols*nx
   im=cv2.imread(str(t))
   if im is not None:frame[y:y+ny,x+1:x+nx-1]=cv2.resize(im,(nx-2,ny),interpolation=cv2.INTER_AREA)
   cv2.putText(frame,str(labels[i+ab]),(x+7,y+ny+14),cv2.FONT_HERSHEY_SIMPLEX,.445,(216,226,227),1,cv2.LINE_AA)
  path=Path('preview')/f'{key}_{ab//nmax}.jpg'
  cv2.imwrite(str(path),frame,[cv2.IMWRITE_JPEG_QUALITY,93]);paths.append(path)
 return paths
if __name__=='__main__':
 name,collection=sys.argv[1:3]
 root=Path('preview')/name
 files=sorted(root.glob('*.jpg'))
 if collection=='film':tags=[f.stem for f in files]
 else:
  rows=[json.loads(l)for l in (Path('capture')/collection/'record.jsonl').read_text().splitlines()]
  tags=['%03d %s'%(rows[int(f.stem)-1]['ch'],f.stem)for f in files]
 cols=int(os.getenv('COLS',4));w=int(os.getenv('NW',252))
 paths=sheet(name,name+'res',files,tags,cols,w,16/9 if collection=='film'else 1.5,int(os.getenv('NMAX',24)))
 print(' '.join(str(z)for z in paths))

