"""Decode real presentation samples and make a small visual index for review."""
from editlist import *
from lettering import *
import json,sys,os,cv2,time,math
from pathlib import Path
cv2.setNumThreads(1)
def pull(file,ids,dest):
 cap=cv2.VideoCapture(str(file))
 assert cap.isOpened()
 cap.set(cv2.CAP_PROP_BUFFERSIZE,1)
 for f,name in sorted(ids):
  if f!=int(cap.get(cv2.CAP_PROP_POS_FRAMES)):
   cap.set(cv2.CAP_PROP_POS_FRAMES,f)
  ok,img=cap.read()
  assert ok and img.shape==(1080,1920,3),(f,name)
  assert int(cap.get(cv2.CAP_PROP_POS_FRAMES))==f+1
  cv2.imwrite(str(dest/(name+'.jpg')),img,[cv2.IMWRITE_JPEG_QUALITY,96])
 cap.release()
def sheets(folder,rows,n=3,lines=4,w=458,pad=7):
 h=round(w*9/16)
 for i in range(0,len(rows),n*lines):
  q=rows[i:i+n*lines]
  im=Image.new('RGB',(n*(w+pad)+pad,((len(q)+n-1)//n)*(h+30+pad)+pad),'#0c1721')
  d=ImageDraw.Draw(im)
  for j,(name,label)in enumerate(q):
   x=pad+(j%n)*(w+pad);y=pad+(j//n)*(h+30+pad)
   im.paste(Image.open(folder/(name+'.jpg')).resize((w,h),Image.Resampling.LANCZOS),(x,y))
   line(d,x+4,y+h+21,label,'sans',15,'#d4e5e8',1,fit=w-14)
  im.save(folder/('sheet%02d.jpg'%(i//(n*lines))),quality=94,subsampling=0)
def campus():
 dest=Path('preview/screencheck');dest.mkdir(exist_ok=True)
 targets=[];rows=[]
 for i,k,cn,f,n in plan():
  sec=(f+n//2)/30
  targets.append((f+n//2,k))
  rows.append((k,'%02d    %s     %02d:%04.1f'%(i,cn,sec//60,sec%60)))
 targets+= [(t,'cut'+str(t))for t in [16,180,222,225,231,374,731,2100,2463,5174,5176,5310,5371]]
 pull('reel/masters/campus.mp4',targets,dest)
 sheets(dest,rows)
def inprogress(parts,idxs,tag):
 dest=Path('preview')/tag;dest.mkdir(exist_ok=True)
 import workbook as wk
 rows=[]
 for i,first,last,a,b,parttitle in wk.parts():
  if parts and i not in parts:continue
  file=Path('reel/process')/f'part{i:02d}.mp4'
  if not file.exists():continue
  q=json.load(open(file.with_suffix('.json')))
  d=[];lastch=-1
  for st in range(q['first_step'],q['last_step']+1):
   e=wk.ROW[st-1]
   ch=e['ch'];frame=wk.START[st-1]+(wk.TIMES[st-1][3]//2)
   if idxs and st not in idxs:continue
   if not idxs and ch==lastch:continue
   lastch=ch
   name=str(st).zfill(4);d.append((frame-a,name));rows.append((name,f'{name}    {e["chapter"]}'))
  pull(file,d,dest)
 if rows:sheets(dest,rows,w=430)
if __name__=='__main__':
 if len(sys.argv)==1:campus()
 else:inprogress(list(map(int,sys.argv[1:])),None,'diarycheck')
