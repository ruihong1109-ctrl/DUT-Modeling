"""Contact review of representative frames of each action and risk-ranked frames."""
from contact import *
import workbook as wk
import collections,numpy as np
def extract(file,items,dest):
 cap=cv2.VideoCapture(str(file))
 assert cap.isOpened()
 now=0
 for f,name,width in sorted(items):
  if f+1==now:pass
  else:
   while now<=f:
    assert cap.grab(),(str(file),now)
    now+=1
  ok,img=cap.retrieve()
  assert ok
  if width>0:
   img=cv2.resize(img[72:1032,:1440],(width,round(width/1.5)),interpolation=cv2.INTER_AREA)
  cv2.imwrite(str(dest/(name+'.jpg')),img,[cv2.IMWRITE_JPEG_QUALITY,93])
 cap.release()
def arranged(folder,rows,n=5,lines=5,w=273,cap=24):
 h=round(w/1.5);pad=4
 for i in range(0,len(rows),n*lines):
  q=rows[i:i+n*lines]
  im=Image.new('RGB',(n*(w+pad)+pad,((len(q)+n-1)//n)*(h+cap+pad)+pad),'#0c1721')
  d=ImageDraw.Draw(im)
  for j,(name,label)in enumerate(q):
   x=pad+(j%n)*(w+pad);y=pad+(j//n)*(h+cap+pad)
   tile=Image.open(folder/(name+'.jpg')).resize((w,h),Image.Resampling.LANCZOS)
   im.paste(tile,(x,y))
   if cap:line(d,x+4,y+h+17,label,'sans',14,'#d4e5e8',.3,fit=w-8)
  im.save(folder/('grid%02d.jpg'%(i//(n*lines))),quality=93,subsampling=0)
def run(mode,pset,tag):
 dest=Path('preview')/tag;dest.mkdir(exist_ok=True,parents=True);rows=[]
 for i,f,e,base,end,title in wk.parts():
  if pset and i not in pset:continue
  file=wk.OUT/f'part{i:02d}.mp4'
  if not file.exists():continue
  a=np.load(file.with_suffix('.npy'))
  req=[]
  def sample(index,desc=''):
   st=int(a[index,0])
   chapter=wk.ROW[st-1];label='%03d　%04d　%s'%(chapter['ch'],st,chapter['chapter'])
   name='%05d'%(index+base)
   rows.append((name,label))
   req.append((index,name,420 if mode!='risk'else 720))
  if mode=='risk':
   r=collections.Counter()
   for t in [a[:,2]/16.,a[:,3]/13.,(a[:,4]+a[:,5])/8.]:
    for k in np.argsort(t):
     if t[k]>=1:break
     z=int(a[k,0])
     if not r[z]:sample(k);r[z]+=1
   if i==3:sample(4142-base)
  elif mode=='chapters':
   for ch in range(f,e):
    s=wk.BEGINS[ch]-base;r=wk.BEGINS.get(ch+1,wk.BODY)-base
    idx=round(s+.807*(r-s))
    sample(idx)
  elif mode=='steps':
   for j in np.unique(a[:,0]):
    indices=np.where(a[:,0]==j)[0];sample(indices[len(indices)*2//3])
  if req:
   todo=[x for x in req if not (dest/(x[1]+'.jpg')).exists()]
   if todo:extract(file,todo,dest)
   print(mode,i,len(req),flush=True)
 if rows:
  arranged(dest,rows,4 if mode=='risk'else 5,4 if mode=='risk'else 6,340 if mode=='risk'else 280)
  print(tag,'records',len(rows),flush=True)
if __name__=='__main__':run(sys.argv[1],list(map(int,sys.argv[3:])),sys.argv[2])

