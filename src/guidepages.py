"""Supplementary navigation plates. Images are generated strictly from this project."""
from pathlib import Path
from PIL import Image,ImageDraw
from lettering import line,measure
from editlist import plan
import json,math,hashlib,sys
out=Path('build/guide');out.mkdir(exist_ok=True)
pv=Path('preview')
night='#0c1c29';card='#142b3b';silk='#fcf8ea';fog='#bacfd7'
teal='#94e0d5';gold='#f0cb90';coral='#f6a474';rule='#335061'
H=3072
# Positions in local metres and the entry step for the corresponding building or site.
# Displaced callouts are orthogonal to or diagonally away from the object footprints.
sites=[
 ('南门校名石',615.73,-772.22,23,-72,75),
 ('中心体育场',463,-509.5,509,-96,-10),
 ('刘长春体育馆',580.2,-475.6,490,85,34),
 ('伯川图书馆',264,-430,116,-91,34),
 ('主楼',262,-244,57,96,24),
 ('第一教学馆',214,-150,246,102,-17),
 ('第二教学馆',132.8,-62,262,90,-18),
 ('学生文化中心',454,113,311,92,-20),
 ('船舶工程学院',9.74,14.49,1035,-84,70),
 ('船模拖曳水池',25.7,92,1042,96,24),
 ('海涵楼',1,185,1010,89,-18),
 ('海川楼',20,342,385,104,-32),
 ('修远路桥',-199,189,814,-94,-52),
 ('凌水湖',-118,93.6,833,-81,35),
 ('西山银杏路',-99,-118,989,-100,23),
 ('福佳足球场',-134,-257,556,-90,63),
 ('令希图书馆',-691,244,574,99,29),
 ('知顺楼',-516,479,759,-116,-12),
 ('西部田径场',-825,262.5,799,-90,-34),
 ('知方楼',-839.8,-65.9,1245,-91,38),
 ('知远楼',-683.55,-108.65,1249,98,41),
 ('北山生活区',438,752,1315,92,-79),
 ('海山楼',405,520,283,-92,-19),
 ('研教楼',578,558,1178,100,11),
 ('新北门',-66.74,485.325,1140,-94,-63),
 ('北门',505.205,588.525,1166,-14,-103),
 ('应用数学中心',642,-279,1195,99,37),
 ('先进成型多学科交叉中心',767,-215,1201,86,-60),
 ('先进技术创新平台',-581,19,1203,102,7),
 ('西部生活区三期',-435,786,1209,103,-67)]
def record():
 data=json.loads(Path('build/record_timing.json').read_text())
 return {n:f for n,ch,f,c,l in data['steps']}
def pixel(x,y):return round(H*(.5+x/2140)),round(H*(.5-(y-108)/2140))
def tag(i):return ('%02d'%i)if i<27 else 'ABCD'[i-27]
def shade(i):return gold if i in [1,25,26] else coral if i>=27 else teal
def pointer(d,p,q,color):
 x,y=p;u,v=q
 d.line((x,y,u,v),fill=night,width=13);d.line((x,y,u,v),fill=silk,width=6)
 d.ellipse((x-13,y-13,x+13,y+13),fill=night)
 d.ellipse((x-9,y-9,x+9,y+9),fill=color)
def marker(d,pt,i,r=39):
 x,y=pt
 d.ellipse((x-r-4,y-r-4,x+r+4,y+r+4),fill=night)
 d.ellipse((x-r,y-r,x+r,y+r),fill=shade(i))
 line(d,x,y+round(r*.34),tag(i),'heavy',round(r*.96),night,0,'c')
def mt(f):return f'{f//1800:02d}:{f//30%60:02d}'
def mff(f):return mt(f)+f':{f%30:02d}'
def save(page,name,path,im,accent,**values):
 p=out/path
 im.save(p,'JPEG',quality=96,subsampling=0,optimize=True)
 size=p.stat().st_size
 assert size>100000
 im.thumbnail((1540,1324),Image.Resampling.LANCZOS);im.save(pv/('guide'+str(page)+'.jpg'),quality=95,subsampling=0)
 info=dict(name=f'导览 {page:02d} · '+name,desc=accent,path=str(p),size=list(Image.open(p).size),bytes=size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),**values)
 print(info['name'],info['size'],info['bytes'])
 return info
def g1():
 index=record()
 w=4384
 a=Image.new("RGB",(w,H),night)
 pic=Image.open(pv/'hand_map8/A12.png').convert('RGB');assert pic.size==(H,H)
 a.paste(pic)
 d=ImageDraw.Draw(a)
 circles=[];markers=[]
 for i,(name,sx,sy,n,dx,dy)in enumerate(sites,1):
  p=pixel(sx,sy);t=(p[0]+dx,p[1]+dy)
  circles.append((p,t,i));markers.append(dict(id=tag(i),name=name,xy=[sx,sy],step=n,timecode=mff(index[n])))
  pointer(d,p,t,shade(i))
 for p,t,i in circles:
  for p2,t2,j in circles:
   if i==j:continue
   assert math.dist(t,t2)>94 and math.dist(t,p2)>61,(i,j)
  marker(d,t,i)
 # A high-contrast north arrow and a two-division graphic scale.
 x=153;y=159
 d.ellipse((x-94,y-94,x+94,y+94),fill=night,outline=teal,width=3)
 line(d,x,y-37,'N','semi',37,silk,0,'c')
 d.polygon([(x,y-24),(x+37,y+57),(x,y+37),(x-37,y+57)],fill=silk)
 d.polygon([(x,y-24),(x+37,y+57),(x,y+37)],fill=teal)
 x=113;y=H-115;s=H/2140*100
 d.rectangle((x-52,y-103,x+2*s+109,y+48),fill=night)
 d.rectangle((x,y,x+s*2,y+13),fill=silk)
 d.rectangle((x+s,y+3,x+s*2-3,y+10),fill=night)
 for j,nm in enumerate(['0','100','200']):
  x0=x+s*j;line(d,x0,y-22,nm,'semi',33,silk,0,'c');d.line((x0,y-9,x0,y+14),fill=silk,width=3)
 line(d,x+2*s+45,y-22,'m','med',33,teal)
 left=H+80;right=w-80
 line(d,left,112,'大连理工大学    /    校园模型','bold',35,teal,4.1)
 line(d,right,112,'01    /    04','semi',31,fog,3,'r')
 d.line((left,151,right,151),fill=rule,width=3)
 line(d,left-4,302,'凌水总图','title',117,silk,12)
 line(d,right,294,'A12     俯视','sans',37,gold,3,'r')
 line(d,left,390,'按地点查找《从空场景开始》中的建模步骤','sans',39,fog,1.5)
 def tab(y,label):
  d.line((left,y-64,right,y-64),fill=rule,width=2)
  line(d,left,y,label,'bold',37,teal if y<1000 else coral,1.4)
  line(d,right-247,y,'步骤','sans',32,fog,1.9,'r')
  line(d,right,y,'分 / 秒','sans',32,fog,1.9,'r')
 tab(515,'地点')
 for j,(name,x,y,n,dx,dy)in enumerate(sites):
  i=j+1;y=596+j*73+(118 if j>=26 else 0)
  if i==27:tab(y-81,'在建工程    /    2026 年 11 月')
  line(d,left+40,y,tag(i),'semi',39,shade(i),1.1,'c')
  line(d,left+107,y,name,'bold'if i in (1,25,26)else 'sans',43,gold if i in(1,25,26)else silk,1.1,fit=642)
  line(d,right-247,y,f'{n:04d}','mono',37,fog,0,'r')
  line(d,right,y,mt(index[n]),'mono',38,shade(i),0,'r')
 y=H-186;d.line((left,y,right,y),fill=rule,width=2)
 line(d,left,y+71,'依据模型定位。正交俯视，水系高亮，部分花木已隐藏。','sans',33,fog,1.3,fit=right-left)
 line(d,left,y+130,'© OpenStreetMap contributors    ·    openstreetmap.org/copyright','med',31,fog,.8,fit=right-left)
 return save(1,'凌水总图','01_campus.jpg',a,'取景 A12。编号对应过程片入点，字母标示 2026 年 11 月在建组团。',markers=markers)

def heading(d,w,page,h1,h2):
 x=96;r=w-96
 line(d,x,96,'大连理工大学    /    凌水主校区','bold',36,teal,3.45)
 line(d,r,96,f'0{page}    /    04','semi',34,fog,3,'r')
 d.line((x,138,r,138),fill=rule,width=3)
 line(d,x-4,271,h1,'title',98,silk,9)
 line(d,r,262,h2,'sans',38,gold,2,'r')
def g2():
 cw=736;ch=414;colstep=cw+36;rowstep=ch+135
 w=5*colstep-36+192;h=346+7*rowstep+116
 a=Image.new("RGB",(w,h),night)
 d=ImageDraw.Draw(a)
 heading(d,w,2,'凌水流光   /   镜头表','35 个镜头    ·    3 分钟    ·    1920 × 1080    ·    每秒 30 帧')
 shots=[]
 for i,k,nm,f,count in plan():
  x=96+(i-1)%5*colstep;y=346+(i-1)//5*rowstep
  raw=Image.open(pv/'screencheck'/(k+'.jpg')).convert('RGB')
  assert raw.size==(1920,1080)
  raw=raw.resize((cw,ch),Image.Resampling.LANCZOS)
  a.paste(raw,(x,y))
  y+=ch
  line(d,x,y+53,f'{i:02d}','semi',42,gold)
  line(d,x+84,y+54,nm,'bold',38,silk,1.6,fit=cw-88)
  line(d,x+84,y+101,mff(f),'mono',31,teal)
  line(d,x+cw,y+101,f'{f+1:,} — {f+count:,}   帧','sans',30,fog,.7,'r')
  shots.append(dict(i=i,k=k,title=nm,time=mff(f),start=f+1,stop=f+count))
 assert len(shots)==35
 y=h-91;d.line((96,y,w-96,y),fill=rule,width=3)
 line(d,96,y+60,'图取自成片。时间按分、秒、帧显示，从 00:00:00 起算。工程从第 1 帧开始。','sans',33,fog,1.)
 line(d,w-96,y+60,'BLENDER     /     CYCLES','semi',30,teal,4.5,'r')
 return save(2,'凌水流光分镜表','02_shots.jpg',a,'35 镜成片画面、视频时间与 Blender 首尾帧。',shots=shots)
def g3():
 w=2880;h=3236
 a=Image.new('RGB',(w,h),night)
 d=ImageDraw.Draw(a)
 heading(d,w,3,'北侧的两处入口','A04    /    从北向南看校园')
 m=96;y0=338
 l=Image.open(pv/'shared_view8/A04.png').convert('RGB')
 assert l.size==(2688,1512)
 q=json.load(open(pv/'shared_view8/examples.json'))[0]['project']
 a.paste(l,(m,y0))
 def label(pt,dx,dy,n,t):
  p=(m+round(q[pt][0]*l.width),y0+round((1.-q[pt][1])*l.height))
  c=(p[0]+dx,p[1]+dy)
  pointer(d,p,c,shade(n))
  x,y=c
  ext=round(measure(t,'bold',45,3))+76
  s,u=(x,x+ext)if dx>0 else (x-ext,x)
  d.rectangle((s,y-51,u,y+50),fill=night)
  d.ellipse((x-51,y-51,x+51,y+50),fill=night)
  marker(d,c,n,39)
  line(d,x+61 if dx>0 else x-61,y+17,t,'bold',45,silk,3,'l'if dx>0 else'r')
 label('north',185,-126,26,'北门')
 label('new',-143,-122,25,'新北门')
 y=1906;step=1360;cw=1328;ch=747
 for j,(name,k,photo,f,desc) in enumerate([
   ('北门','研教楼与海山楼之间','facade8/A03.png','A03',[
    '蓝瓦门房、红砖步道和外廊参照校方 2025 年 10 月整治后照片。',
    '原大工桥已拆除，研教楼北坡的花木依 2026 年 6 月报道补植。']),
   ('新北门','海川楼北侧','compare8/A01.png','A01',[
    '2019 年通车。双柱与牌面参照 2021 年正面、2023 年侧面照片。',
    '2026 年 5 月校方通知仍列此入口，尚缺当年同一机位正面近照。'])]):
  x=m+j*step
  img=Image.open(pv/photo).convert('RGB')
  assert abs(img.width/img.height-16/9)<.001
  a.paste(img.resize((cw,ch),Image.Resampling.LANCZOS),(x,y))
  line(d,x,y+ch+91,f,'semi',45,gold,3)
  d.line((x+153,y+ch+48,x+153,y+ch+96),fill=rule,width=3)
  line(d,x+209,y+ch+98,name,'title',76,silk,5.5)
  line(d,x+cw,y+ch+90,k,'sans',43,teal,1.22,'r')
  for i,t in enumerate(desc):
   line(d,x,y+ch+194+74*i,t,'sans',38,silk,1.2,fit=cw)
 y=h-174
 d.line((96,y,w-96,y),fill=rule,width=3)
 line(d,96,y+72,'画面均由三维模型渲染。门区近景收录在《从空场景开始》36:36 起的修订对照中。','sans',35,fog,1.3)
 line(d,w-96,y+72,'资料链接见  02 · 资料索引','sans',35,teal,1.1,'r')
 line(d,96,y+129,'© OpenStreetMap contributors    ·    openstreetmap.org/copyright','med',30,fog,.7)
 line(d,w-96,y+129,'LINGSHUI     /     NORTH ENTRANCES','semi',28,fog,4.1,'r')
 return save(3,'北侧的两处入口','03_north.jpg',a,'26 北门与 25 新北门。北向南俯视，以及两处模型近景与实景参照年份。')
def g4():
 import herbarium as h
 rows=h.checked();side=504;dx=side+29;dy=side+103;w=8*dx-29+192;height=347+6*dy+182
 a=Image.new("RGB",(w,height),night);d=ImageDraw.Draw(a)
 heading(d,w,4,'校园花木','48 款母本    /    资产浏览器    ·    当前文件    ·    搜索“凌水”')
 for row in rows:
  i=row['i'];u=(i-1)%8;v=(i-1)//8;x=96+u*dx;y=347+v*dy
  tile=Image.open(h.photo(i)).convert('RGB');assert tile.size==(560,560)
  a.paste(tile.resize((side,side),Image.Resampling.LANCZOS),(x,y))
  line(d,x,y+side+61,f'{i:02d}','semi',40,gold)
  line(d,x+73,y+side+60,row['label'],'bold',37,silk,1,fit=side-223)
  line(d,x+side,y+side+59,("%.2f"%row['height']).rstrip('0').rstrip('.')+' m','med',32,teal,.39,'r',fit=138)
 y=height-146
 d.line((96,y,w-96,y),fill=rule,width=3)
 line(d,96,y+66,'每格单独取景，数字表示母本从地表或水面到最高点的高度。季相和形态变体各占一格。','sans',34,fog,1.25)
 line(d,w-96,y+66,'01–44    地表         /         45–48    水面','sans',34,teal,1.81,'r')
 line(d,96,y+123,'LINGSHUI     /     PLANT COLLECTION','semi',28,teal,4.)
 line(d,w-96,y+123,'可用“文件 > 追加”从 Object 分组选择对应编号。','sans',32,fog,.93,'r')
 return save(4,'校园花木','04_plants.jpg',a,'48 款花木，含花期、叶期和枝形变体。编号与当前文件中的植物资产一致。',plants=[{'name':r['name'],'height':r['height'],'mesh':r['mesh']}for r in rows])
if __name__=='__main__':
 arr=[g1(),g2(),g3(),g4()]
 (out/'manifest.json').write_text(json.dumps(arr,ensure_ascii=False,indent=2))

