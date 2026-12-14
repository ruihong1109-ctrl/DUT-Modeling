from pathlib import Path
import sys,subprocess,time,os
import numpy as np
import cv2
from PIL import Image
def bake(mode,width=1536,prec=18,var=0,workers=2,label=None):
 name=label or ('day','morning','eve','dusk','coast','summer','twilight','vesper')[mode]
 f=Path('build/dome')
 f.mkdir(exist_ok=True)
 raw=f/(name+'.rgbf')
 t=time.perf_counter()
 subprocess.run(['env/skylight',str(mode),str(width),str(prec),str(var),str(workers),str(raw)],check=True)
 rgb=np.fromfile(raw,dtype=np.float32).reshape(width//2,width,3)
 assert np.isfinite(rgb).all() and rgb.min()>=0.
 raw.unlink()
 cv2.imwrite(str(f/(name+'.hdr')),rgb[:,:,::-1])
 x=rgb[:width//4]
 y=x*np.cos((np.arange(len(x))+.5)/len(x)*np.pi/2.-np.pi/2.)[:,None,None]
 print(name,round(time.perf_counter()-t,2),np.around(y.mean((0,1))*np.pi/2.,3),np.median(x,axis=(0,1)),rgb.max(),flush=True)
 pic=np.clip(1.115*(x/(.664+x))**.589-.041,0.,1.)
 Image.fromarray((pic*255).astype('uint8')).save('preview/dome_'+name+'.jpg',quality=96)
if __name__=='__main__':
 for mode in sys.argv[1].split(','):
  bake(int(mode),*map(int,sys.argv[2:]))

