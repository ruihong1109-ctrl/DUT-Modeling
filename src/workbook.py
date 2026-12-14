"""Film the actual Blender build event archive, with its corresponding source snapshots."""
from lettering import *
from studiojob import allocate,readlog,groupbychapter,frames,pack,stock
from pathlib import Path
import math,os,sys,re,keyword,functools,io,tokenize,collections,time,json,subprocess
import cv2
ROOT=Path('capture/layoutstaging7')
OUT=Path('reel/process')
OUT.mkdir(parents=True,exist_ok=True)
PROJECT='大连理工大学'
ROW=readlog(ROOT/'record.jsonl')
RATE=2.18
FPS=30
TIMES=allocate(ROW,FPS,RATE)
START=[0]+np.cumsum([int(x[3])for x in TIMES]).tolist()
BODY=START[-1]
HEAD=72;W=1440;H=960
SECTIONS={
 1:'场地与地形',3:'南门',10:'主楼前广场',20:'伯川图书馆',41:'音乐喷泉',44:'一馆与二馆',53:'海山楼',57:'学生文化中心',68:'经管学院',81:'道路与园林',
 87:'体育场馆',101:'令希图书馆',109:'馆前花园',118:'西部校园景观',127:'综合教学楼与地下空间',136:'知顺楼与西部田径场',148:'修远路桥与凌水湖',
 161:'水生植物与水鸟',167:'西山生活区',179:'凌水河两岸',186:'银杏路与西山宿舍',194:'海涵楼',199:'船舶工程与实验水池',205:'修齐路与林下座椅',
 221:'新北门',227:'北门与研教楼',234:'在建工程',243:'教学楼与校史馆',251:'教学区与生活区',271:'北山与周边街区',291:'主楼绿岛与路灯',300:'校园边缘',314:'林木与山体',322:'远景与总览'}
CHAPTERS=list(SECTIONS)
BEGINS={e['ch']:START[e['step']-1]for e in reversed(ROW)}
def part(ch):
 return max(j for j in CHAPTERS if j<=ch)
def nextpart(ch):
 return min((j for j in CHAPTERS if j>ch),default=327)
def parts():
 for i,ch in enumerate(CHAPTERS):
  yield i+1,ch,nextpart(ch),BEGINS[ch],BEGINS.get(nextpart(ch),BODY),SECTIONS[ch]
def at(ts):return '%02d:%02d.%02d'%(ts//1800,ts//30%60,ts%30)
NIGHT='#0c1721';DEEP='#111f2b';RULE='#2c414e';LIGHT='#ebefed';SILK='#cad8dc';SUB='#95afb9';BLUE='#83d5d0';GOLD='#efbc72';SLATE='#718e9e'
def cube(draw,x,y,r=18):
 pts=[(x+round(r*math.cos((i+.5)*math.pi/3)),y+round(r*math.sin((i+.5)*math.pi/3)))for i in range(6)]
 draw.line(pts+[pts[0]],fill=BLUE,width=2)
 for k in [1,3,5]:draw.line([(x,y),pts[k]],fill=BLUE,width=2)
 for b in [4.5,9]:
  a=pts[3];c=pts[5]
  draw.line([(a[0],round(a[1]+b)),(x,round(y+b)),(c[0],round(c[1]+b))],fill=BLUE,width=1)
@lru_cache(128)
def source(rel):
 f=ROOT/'code'/rel
 lines=f.read_text().splitlines()
 attrs=[[SILK]*len(line)for line in lines]
 r=tokenize.generate_tokens(io.StringIO(f.read_text()).readline)
 for tk in r:
  if tk.start[0]!=tk.end[0] or tk.start[0]>len(lines):continue
  s=tk.string;typ=tk.type;lc=tk.start[0]-1
  col=GOLD if typ==tokenize.NUMBER else '#94c0e7' if s in ('Frame','Vector','Mesh','Polygon','range','min','max','len','round','float','int','sum','abs','cos','sin','degrees','radians')else '#8bd3c6' if typ==tokenize.STRING else '#8199a4' if typ==tokenize.COMMENT else '#cba8dc' if keyword.iskeyword(s)else '#93a8b4' if typ==tokenize.OP else SILK
  for i in range(tk.start[1],min(len(lines[lc]),tk.end[1])):attrs[lc][i]=col
 return lines,attrs
@lru_cache(8192)
def glyph(ch,col):
 box=Image.new('RGBA',(22,27),(0,0,0,0))
 wid=10 if ord(ch)<128 else 18
 ft=font('mono' if wid==10 else 'sans',17 if wid==10 else 16)
 d=ImageDraw.Draw(box);d.text((1,20),ch,fill=col,font=ft,anchor='ls',stroke_width=0)
 return box,wid
def code_excerpt(pic,d,e):
 lines,attrs=source(e['revision']);i=e['line']-1
 first=max(0,min(len(lines)-14,i-8))
 last=min(len(lines),first+14)
 skip=min(len(t)-len(t.lstrip())for t in lines[first:last] if t.strip())
 y=435
 for j in range(first,last):
  row=y+29*(j-first)
  if j==i:
   d.rectangle((1456,row-21,1903,row+6),fill='#223942')
   d.rectangle((1456,row-21,1458,row+6),fill=BLUE)
  line(d,1512,row,j+1,'mono',15,BLUE if j==i else SLATE,0,'r')
  x=1526
  for k in range(skip,len(lines[j])):
   ch=lines[j][k]
   if x+(18 if ord(ch)>127 else 10)>1882 and k+1<len(lines[j]):
    line(d,x,row,'…','sans',15,SLATE);break
   if ch==' ':x+=10;continue
   icon,w=glyph(ch,attrs[j][k]);pic.alpha_composite(icon,(x,row-20));x+=w
def bench_static():
 im=Image.new('RGBA',(1920,1080),NIGHT);d=ImageDraw.Draw(im)
 d.rectangle((W,72,1919,1031),fill=DEEP)
 cube(d,48,36,19)
 line(d,86,44,PROJECT,'bold',23,LIGHT,2)
 d.line((262,24,262,48),fill=RULE,width=2)
 line(d,286,44,'凌水主校区','sans',22,SILK,2)
 line(d,443,43,'LINGSHUI CAMPUS','med',15,SUB,3.4)
 d.ellipse((1197,32,1205,40),fill=BLUE)
 line(d,1221,43,'建模记录','sans',19,SILK,1)
 line(d,1334,42,'BLENDER','semi',14,SUB,1.4)
 d.line((W,21,W,50),fill=RULE)
 line(d,1474,43,'网格回放','sans',19,LIGHT,2)
 line(d,1886,43,'GEOMETRY PLAYBACK','semi',14,SUB,2.2,'r')
 for y in [343,856]:d.line((1474,y,1885,y),fill=RULE)
 line(d,1474,900,'网格面数','sans',17,SUB,1)
 line(d,1734,900,'实例数','sans',17,SUB,1)
 d.line((1706,888,1706,946),fill=RULE)
 d.line((1474,973,1885,973),fill=RULE)
 line(d,1474,1011,'构建步骤','sans',18,SUB,1)
 line(d,1885,1011,'/  1,476','med',19,SUB,1,'r')
 d.line((0,1032,1919,1032),fill=RULE,width=1)
 return im
@lru_cache(1)
def desktop():return bench_static()
def right(e,chaptere=None):
 im=desktop().crop((1440,72,1920,1032))
 sheet=Image.new('RGBA',(1920,1032),DEEP)
 sheet.paste(im,(1440,72));d=ImageDraw.Draw(sheet)
 line(d,1474,121,'CHAPTER','semi',15,BLUE,2.55)
 line(d,1589,121,'%03d'%e['ch'],'semi',18,BLUE,1)
 line(d,1640,121,'/  326','med',16,SLATE,1)
 if e['inside']:line(d,1885,120,'近距视角','sans',15,SUB,1,'r')
 line(d,1472,184,e['chapter'],'title',39,LIGHT,1,fit=412)
 line(d,1474,216,e['en'].replace('  ',' '),'med',15,SUB,2,fit=417)
 for k,t in enumerate(wrap(e['action'],'sans',22,408,3)):line(d,1473,263+31*k,t,'sans',22,LIGHT)
 line(d,1474,386,e['source'],'semi',20,GOLD,0)
 line(d,1885,385,e['fn']+'()','mono',16,SUB,0,'r',fit=224)
 code_excerpt(sheet,d,e)
 line(d,1472,942,'{:,}'.format(e['faces']),'med',30,LIGHT,.65)
 line(d,1733,942,'{:,}'.format(e['instances']),'med',30,LIGHT,.65)
 line(d,1790,1011,'{:,}'.format(e['step']),'semi',23,BLUE,.45,'r')
 return tobgra(sheet.crop((1440,72,1920,1032)))
@lru_cache(64)
def bottom(ch):
 im=desktop().crop((0,1032,1920,1080));d=ImageDraw.Draw(im)
 n=CHAPTERS.index(ch)+1
 line(d,30,31,'%02d'%n,'semi',18,BLUE,1)
 line(d,76,31,SECTIONS[ch],'sans',18,SILK,1)
 line(d,1886,31,at(BODY).split('.')[0],'med',18,SUB,1,'r')
 line(d,1794,31,'/','med',17,SLATE)
 d.line((360,24,1676,24),fill=RULE,width=2)
 for c in CHAPTERS:
  x=360+round(1316*BEGINS[c]/BODY)
  d.line((x,19,x,29),fill=SLATE)
 return tobgra(im)
@lru_cache(400)
def counter(sec):
 im=Image.new('RGBA',(87,40),NIGHT);d=ImageDraw.Draw(im)
 line(d,83,28,'%02d:%02d'%(sec//60,sec%60),'semi',18,LIGHT,1,'r')
 return tobgra(im)
class Session:
 def __init__(self):
  self.array=tobgra(desktop())
  self.step=-1;self.p=-1;self.base=None
 def frame(self,step,frame,view,*,fixed=False):
  im=self.array
  if self.step!=step:
   self.step=step;e=ROW[step-1]
   # Fixed exteriors can jump over entire chapters. Suppress the recorded
   # close-up badge and restore the bar to clear the previous playhead.
   im[72:1032,1440:]=right(dict(e,inside=False) if fixed else e)
   if fixed or part(e['ch'])!=self.p:
    self.p=part(e['ch']);im[1032:]=bottom(self.p)
  im[72:1032,:1440]=view
  x=360+round(1316*frame/BODY)
  im[1050:1063,max(360,x-3):x+4]=bottom(self.p)[18:31,max(360,x-3):x+4]
  im[1055:1058,360:x+1]=(208,213,131,255)
  im[1050:1063,x:x+2]=(215,236,230,255)
  im[1035:1075,1690:1777]=counter(frame//30)
  return im
def preview(ids,path):
 s=Session()
 for step in ids:
  test=Path('preview/mset9/%04d.jpg'%step)
  if not test.exists():test=Path('preview/mset8/%04d.jpg'%step)
  if not test.exists():test=Path('preview/stepaudit/%04d.jpg'%step)
  vi=cv2.imread(str(test));vi=cv2.resize(vi,(1440,960),interpolation=cv2.INTER_CUBIC)
  sam=s.frame(step,START[step-1],cv2.cvtColor(vi,cv2.COLOR_BGR2BGRA))
  cv2.imwrite(str(path/f'{step:04}.jpg'),sam[:,:,:3],[cv2.IMWRITE_JPEG_QUALITY,96])
if __name__=='__main__':
 path=Path('preview/ui');path.mkdir(exist_ok=True)
 if sys.argv[1]=='preview':preview(list(map(int,sys.argv[2:])),path)
 elif sys.argv[1]=='test':
  t=time.monotonic()
  for e in ROW:right(e)
  print('Checked',len(ROW),'annotations',time.monotonic()-t)
 else:
  print('parts',len(CHAPTERS),'duration',BODY,at(BODY))
  for a in parts():print(*a)

