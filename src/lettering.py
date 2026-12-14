"""Typography shared between the two film masters."""
from functools import lru_cache
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from font_paths import FONT_DIR as BASE
FONT={'sans':('Hiragino Sans GB.ttc',0),'bold':('Hiragino Sans GB.ttc',2),'song':('Supplemental/Songti.ttc',6),'title':('Supplemental/Songti.ttc',1),'black':('Supplemental/Songti.ttc',0),'book':('Avenir Next.ttc',7),'med':('Avenir Next.ttc',5),'semi':('Avenir Next.ttc',2),'heavy':('Avenir Next.ttc',0),'italic':('Avenir Next.ttc',4),'mono':('SFNSMono.ttf',0)}
@lru_cache(None)
def font(kind,size):
 name,index=FONT[kind]
 return ImageFont.truetype(str(BASE/name),size=size,index=index)
def measure(s,kind,size,track=0):
 f=font(kind,size)
 return f.getlength(s) if track==0 else sum(f.getlength(c)for c in s)+max(0,len(s)-1)*track
def line(d,x,y,s,kind='sans',size=22,clr='#e5ebec',track=0,align='l',fit=0,stroke=0,outline=None):
 s=str(s)
 if fit:
  while size>10 and measure(s,kind,size,track)>fit:size-=1
 ft=font(kind,size)
 if align!='l':
  x-=measure(s,kind,size,track)*(.5 if align=='c'else 1.)
 if not track:
  d.text((round(x),round(y)),s,font=ft,fill=clr,anchor='ls',stroke_width=stroke,stroke_fill=outline)
  return x+ft.getlength(s)
 for letter in s:
  d.text((round(x),round(y)),letter,font=ft,fill=clr,anchor='ls',stroke_width=stroke,stroke_fill=outline)
  x+=ft.getlength(letter)+track
 return x-track
def wrap(text,kind,size,width,maxlines=5):
 """Break on CJK phrase boundaries and keep punctuation together."""
 def choose(txt):
  n=1
  while n<len(txt)and measure(txt[:n+1],kind,size)<=width:n+=1
  if n>=len(txt):return n
  while n and (txt[n]in'，。？！；：）、」』”’〉》℃％… ,;./·×'or txt[n-1]in'（「『“‘〈《·'or ((txt[n-1]+txt[n]).isascii() and txt[n-1].isalnum() and txt[n].isalnum())):n-=1
  if n:
   cut=max(txt[:n].rfind(q)for q in '，。；')
   if cut>n*.56 and measure(txt[cut+1:],kind,size)<1.94*width:return cut+1
  return max(1,n)
 result=[]
 while text:
  k=choose(text)
  result.append(text[:k].strip());text=text[k:].strip()
 assert len(result)<=maxlines,(result,size,width)
 return result
def tobgra(im):
 return np.frombuffer(im.tobytes('raw','BGRA'),np.uint8).reshape(im.height,im.width,4).copy()
def pict(bgra):
 return Image.frombytes('RGBA',(bgra.shape[1],bgra.shape[0]),bgra.tobytes(),'raw','BGRA')
def erase(alpha,rect):
 x,y,w,h=rect;alpha[y:y+h,x:x+w]=0

