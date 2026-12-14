"""Registered images from the working archive and positions queried on reopening."""
import numpy as np
import studiojob as sj
import sys,json,subprocess,cv2
from pathlib import Path
ROOT=Path('capture/layoutstaging7')
workspace=Path('preview/treeside');workspace.mkdir(exist_ok=True)
views=[
 ((-551.,301.,61.),(-560.,363.,30.),41.),
 ((-529.,316.,78.),(-565.,364.,29.),43.),
 ((-589.,318.,85.),(-562.,361.,29.),42.),
 ((-559.,338.,119.),(-560.,364.,30.),52.),
 ((-543.,321.,47.),(-565.,365.,29.),47.),
 ((-187.,-212.,82.),(-118.,-257.,15.),37.),
 ((-157.,-238.,94.),(-120.,-255.,15.),29.),
 ((-135.,-187.,54.),(-106.,-263.,15.),33.),
 ((-140.,-239.,50.),(-108.,-245.,16.),31.),
 ((-136.,-337.,44.),(-111.,-252.,16.),39.),
]
def update(ob):
 l=json.load(open('capture/finalcheck/postprocess.json'))['changes']
 for t in l:
  item=ob[t['id']]
  assert item['name']==t['name'] and item['step']==t['step']
  assert np.allclose(np.take(item['m'],[3,7,11]),t['old'],atol=.0001)
  for k,i in enumerate((3,7,11)):item['m'][i]=t['actual'][k]
 assert len(l)==211
def run(w,options):
 h=round(w*9/16)
 ms,ob,rows=sj.stock(ROOT)
 fs=[(len(rows),500+key,0x200,0,*views[key][0],*views[key][1],views[key][2],0,.12,10.)for key in options]
 for name in ['before','after']:
  if name=='after':update(ob)
  job=workspace/(name+'.job')
  sj.pack(job,ms,ob,fs,w,h,4,2816)
  with subprocess.Popen(['env/studio',str(ROOT),str(job)],stdout=subprocess.PIPE)as pr:
   for key in options:
    im=np.frombuffer(pr.stdout.read(w*h*4),'uint8').reshape(h,w,4)
    assert cv2.imwrite(str(workspace/(name+str(key)+'.png')),im[:,:,:3])
   assert not pr.wait()
 for k in options:
  r=abs(cv2.imread(str(workspace/f'before{k}.png')).astype('i')-cv2.imread(str(workspace/f'after{k}.png')))
  print(k,'difference area',round(float((r.max(2)>12).mean()),4))
if __name__=='__main__':run(int(sys.argv[1]),list(map(int,sys.argv[2:]))or list(range(len(views))))
