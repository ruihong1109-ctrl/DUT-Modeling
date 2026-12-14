"""Opening log of the first Workbench captures; closing comparisons to the Cycles takes."""
from pathlib import Path
from workbook import *
from projector import x264,checksize,submit,grade
from filmtype import Overlay,pad,xy,cubic,fade
from post import read,master,slide
import cv2,numpy as np,json,time,sys,datetime,math,subprocess
cv2.setNumThreads(2)
PRELUDE=1170
POSTLUDE=1727
FINAL=PRELUDE+BODY+POSTLUDE
assert FINAL==67500 and len(ROW)==1476
ROOTD=Path('preview/diary');ROOTD.mkdir(exist_ok=True)
archive=[
 ('场地与地形','按高程数据铺开地形，接合校园和近山。','draft1',[0,1,5],['空场景','地形三角网','接入道路与水面']),
 ('主楼前广场','先定中轴和石基，再逐层架起主楼立面。','draft2',[6,8,11],['基座放样','檐口与壁柱','两翼与广场灯']),
 ('令希图书馆','把玻璃幕墙退到门框之后，留出中庭天光。','draft3',[19,20,22],['入口幕墙','屋面天窗','入口视角']),
 ('中心体育场','沿弧线排布玻璃与桁架，再放样跑道和看台。','draft7',[25,29,33],['体育馆曲面','跑道弯道','看台与照明']),
 ('修远路桥','两岸先落桥台，红色钢拱从四个拱座升起。','draft8',[59,60,63],['桥台与拱座','近湖侧主拱','主跨与河道']),
 ('凌水湖畔','从岸上的湖名石，一路做到荷叶和水鸟的尾波。','draft9',[92,97,106],['湖名石','荷花池','水鸟与波纹']),
 ('学生文化中心','从社团活动区转向玻璃门厅和广场台阶。','draft11',[128,135,146],['侧翼采光带','玻璃门厅','台地与广场']),
 ('从舞台到拱廊','校核琴身的支点、天窗的接缝和拱券的砌法。','draftin1',[10,19,54],['三角钢琴','八角天窗','拱券逐砖砌筑']),
 ('船舶楼西园','沿高差放置步道，把草花、灌木和乔木分层。','draftpark1',[4,7,9],['石板步道','沿墙花境','银杏与林下草地']),
]
# Revision cards preserve the assembly and all previously published in-points.
compare=[
 ('新北门的双柱','早期试渲','参照实拍修订后','preview/newnorth3/g0_0000.jpg','preview/compare8/A01.png',None,180,
  '按通车报道和两组实拍，收窄柱侧灯翼，补上岗亭分格、绿篱与马蹄石。','2019 年通车报道  ·  2021 与 2023 年实拍  ·  仍缺 2026 年同角度正面近照'),
 ('北侧的两处入口','新北门  /  经管楼北侧','北门  /  研教楼与海山楼之间','preview/compare8/A02.png','preview/facade8/A03.png',None,180,
  '沿校内交通图分清两处入口，再分别核对双柱和蓝瓦门房。','2025 年北门路域整治照片  ·  2026 年校园交通图  ·  上图均为模型试渲'),
 ('还在施工的校园','施工面与围挡','西部校区三期  /  宿舍外墙','preview/workscheck3/a0_0000.jpg','preview/workscheck3/a3_0000.jpg',None,180,
  '根据各栋楼的施工进度，保留防护网、塔吊和未铺完的外墙。','大连理工大学基建处  ·  2026 年 11 月工程进度简报  ·  上图均为局部模型'),
 ('树位与台阶','知顺楼前  /  分区合并后','同一机位  /  树位调整后','preview/treeside/before2.png','preview/treeside/after2.png',None,135,
  '把挡在台阶上的树移到旁边的绿地，再检查树根能否贴合坡面。','全场复核后调整 211 株，其中校内 82 株、外围 129 株。具体位置按模型地形推定。'),
 ('研教楼北坡的连翘','花期  /  四裂花冠','叶期  /  对生锯齿叶','preview/spring9/B39.png','preview/leaf9/B39.png',None,135,
  '三种枝形各做花期和叶期，沿坡种下 30 株连翘。','参照校方 2026 年 6 月绿化记录，北坡另补紫叶李 24 株、丁香 15 株。'),
 ('主楼前广场','早期工作台','成片镜头 03','capture/draft2/00011.jpg',None,'axes',120,
  '对齐窗格与柱距，让石板顺着广场的坡度铺开。','主楼  ·  花岗岩基座、柱头、檐口与广场铺地'),
 ('令希图书馆','早期工作台','成片镜头 29','capture/draft3/00022.jpg',None,'library',120,
  '加深门框，补齐幕墙竖梃和屋顶天窗。','令希图书馆  ·  入口、幕墙与前场'),
 ('一枝玉兰','建模步骤 0280','成片镜头 04','preview/mset8/0280.jpg',None,'april',105,
  '弯出三轮花被片，在花心布置花丝和花粉。','二馆  ·  花苞、花蕊与透光'),
 ('船模拖曳水池','建模步骤 1053','成片镜头 14','preview/mset8/1053.jpg',None,'basin',120,
  '沿水池两岸排布蓝色门架、管线和量尺。','船舶工程  ·  屋架与水面反射  ·  宣传片中的风机模型用于演示'),
 ('凌水湖上的天鹅','早期工作台','成片镜头 23','capture/draft9/00106.jpg',None,'cygnus',120,
  '从水线调整身体的浮姿，沿游动轨迹展开两侧的尾波。','凌水湖  ·  羽片、倒影与水纹'),
]
assert 107+sum(x[6] for x in compare)+225==POSTLUDE
def timed():
 blocks=[('head',180),*[(f'log{i}',90)for i in range(len(archive))],('how',180)]
 tail=[('bridge',107),*[(f'pair{i}',x[6])for i,x in enumerate(compare)],('end',225)]
 return blocks,tail
@lru_cache(None)
def stamps(batch):
 rows=[json.loads(x)for x in (Path('capture')/batch/'record.jsonl').read_text().splitlines() if x.strip()]
 return {e['first']:datetime.datetime.fromisoformat(e['time'])for e in rows if e['count']>0}
@lru_cache(1)
def studio():
 im=Image.new('RGB',(1920,1080),NIGHT)
 d=ImageDraw.Draw(im)
 cube(d,112,80,23)
 line(d,158,89,'凌水主校区','bold',26,LIGHT,2.8)
 d.line((338,65,338,92),fill=RULE,width=2)
 line(d,366,87,'建模记录','sans',24,SILK,2.3)
 line(d,514,86,'BLENDER','semi',18,SUB,3.2)
 d.line((94,127,1826,127),fill=RULE)
 d.line((94,971,1826,971),fill=RULE,width=2)
 return im
def text(im,p,x,y):
 im.paste(p,(x,y))
def arr(im):return cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2BGR)
def cover(file,w,h,bright=1.,bias=.5):
 im=Image.open(file).convert('RGB');a,b=im.size;r=min(a/w,b/h)
 x=round((a-r*w)*.5);y=round((b-r*h)*bias)
 im=im.crop((x,y,x+round(w*r),y+round(h*r))).resize((w,h),Image.Resampling.LANCZOS)
 if bright!=1.:
  lut=[round(255*(u/255.)**(1/bright))for u in range(256)]
  im=im.point(lut*3)
 return im
def ticks(d,n,tot,start=94,end=1826,y=972):
 step=(end-start)/tot
 for i in range(tot):
  d.line((round(start+i*step),y,round(start+(i+1)*step)-5,y),fill=(BLUE if n>i else RULE),width=3)
def advance(pic,n,tot,j,length,y=972):
 # subpixel positions are rasterized before YUV conversion
 a=94+n*1732/tot;b=94+(n+cubic((j+.5)/length))*1732/tot
 if b>a+1:cv2.line(pic,(round(a*16),y*16),(round((b-1)*16),y*16),(208,213,131),2,cv2.LINE_AA,4)
def logcard(i):
 label,cap,batch,ids,s=archive[i]
 im=studio().copy();d=ImageDraw.Draw(im)
 line(d,1826,89,'早期工作台快照    /    %02d    —    09'%(i+1),'sans',23,BLUE,1.95,'r')
 line(d,92,220,label,'title',65,LIGHT,5)
 line(d,1826,211,cap,'sans',27,SILK,1.1,'r',fit=1106)
 for m,(q,x,y,w,h)in enumerate([(ids[0],94,266,504,279),(ids[1],94,611,504,279),(ids[2],635,266,1191,624)]):
  tag='draft0'if (i,m)==(0,0)else batch
  fname=Path('capture')/tag/f'{q:05}.jpg'
  when=stamps(tag)[q]
  label=s[m]
  img=cover(fname,w,h,1.102)
  text(im,img,x,y)
  ly=y+h+38
  line(d,x,ly,label,'sans',23,SILK,1)
  line(d,x+w,ly,when.strftime('%H:%M:%S.%f')[:-3],'mono',20,GOLD,0,'r')
  if m==0:
   line(d,94,1024,when.strftime('%Y  /  %m  /  %d'),'med',20,SUB,2.2)
 line(d,1826,1024,'快照按构建顺序排列    ·    时间取自工作站本地记录','sans',20,SUB,1.7,'r')
 ticks(d,i,9)
 return arr(im)
PW,PH=848,477
def paircard(i):
 title,left,right,src,dest,key,n,cap,sub=compare[i]
 im=studio().copy();d=ImageDraw.Draw(im)
 line(d,1826,89,'回看与修订    /    %02d    —    %02d'%(i+1,len(compare)),'sans',23,BLUE,1.95,'r')
 line(d,91,218,title,'title',62,LIGHT,5)
 for j,(text,x)in enumerate(((left,94),(right,978))):
  line(d,x+1,284,text,'sans',25,BLUE if j else SILK,1.72)
  # Same vertical and horizontal scales in both frames. No perspective manipulation.
  file=src if not j else dest
  if file:im.paste(cover(file,PW,PH,1.08 if str(file).startswith('capture') else 1.,.485),(x,309))
 line(d,94,869,cap,'sans',34,LIGHT,1.37,fit=1732)
 line(d,95,927,sub,'sans',23,SUB,1.43,fit=1730)
 ticks(d,i,len(compare))
 line(d,94,1024,'大连理工大学','sans',20,SUB,3.5)
 line(d,1826,1024,'LINGSHUI     /     MODEL STUDIES','med',17,SUB,3.4,'r')
 return arr(im)
def words(k):
 im=Image.new('RGB',(1920,1080),NIGHT);d=ImageDraw.Draw(im)
 if k=='how':
  cube(d,971,207,39)
  line(d,960,377,'从脚本到模型','title',82,LIGHT,8.5,'c')
  line(d,960,470,'按实际构建顺序，离线回放 1,476 个步骤','sans',34,BLUE,2.6,'c')
  d.line((430,560,1490,560),fill=RULE,width=2)
  line(d,960,664,'左侧重绘当时的网格，右侧标出脚本中的记录位置。','sans',31,LIGHT,1.8,'c')
  line(d,960,738,'早期画面为工作台快照，建模时未连续录制桌面。','sans',27,SUB,1.5,'c')
  line(d,960,916,'326 个建模章节     /     34 个分区     /     30 帧每秒','sans',23,GOLD,1.65,'c')
 else:
  line(d,960,381,'LINGSHUI   /   FIELD NOTES','med',24,BLUE,5.4,'c')
  line(d,960,566,'回看与修订','title',94,LIGHT,10.7,'c')
  d.line((901,648,1019,648),fill=GOLD,width=3)
  line(d,960,751,'核对门区、施工和种植，再看五处成片细节','sans',31,SILK,2.5,'c')
 return arr(im)
@lru_cache(2)
def titles(k):
 im,d=pad(1920,1080);x,y=xy(1920,1080)
 if k=='head':
  shade=.334+.33*np.exp(-((x-941)/1030)**2-((y-492)/356)**2)
  line(d,960,360,'大连理工大学    /    凌水主校区','sans',32,'#f2f1e8',4.9,'c')
  line(d,960,562,'从空场景开始','title',123,'#fffcef',13.3,'c',stroke=1,outline='#fffcef')
  d.line((895,637,1025,637),fill='#ecc894',width=3)
  line(d,960,735,'BLENDER   ·   建模记录','sans',28,'#fffffa',5.7,'c')
 else:
  shade=.346+.289*np.exp(-((x-960)/1278)**2-((y-527)/401)**2)+.224*np.clip((y-807)/273,0,1)
  line(d,960,275,'大连理工大学    /    凌水主校区','sans',32,'#e9f5ee',5.03,'c')
  line(d,960,450,'凌水流光','title',111,'#fffcef',15.63,'c')
  d.line((902,527,1018,527),fill='#ecc894',width=3)
  stats=json.loads(Path('build/validate_release.json').read_text())
  label=f"{stats['polygons']:,} 个网格面     /     {stats['timeline']} 个分镜     /     {stats['views']-stats['timeline']} 处参考机位"
  line(d,960,633,label,'sans',30,'#fffff5',2.04,'c')
  line(d,960,732,'模型按公开资料重建，部分尺寸及细节依据照片推定。','sans',26,'#d6e4e8',1.56,'c')
  line(d,960,912,'地图数据  © OpenStreetMap contributors     ·     openstreetmap.org/copyright','sans',21,'#dfebe8',.53,'c')
  line(d,960,963,'配乐单音  Versilian Studios    /    VCSL  +  VSCO 2 CE    /    CC0','sans',20,'#dfebe8',.67,'c')
 return Overlay(im,shade,(0,0))
def title_on(k,j,n,v):
 x=(j+.5)/30
 titles(k).put(v,fade(x,.335,n/30-.248,.745,.622))
 m=fade(x,0.,n/30,.51,.511 if k=='head'else .71)
 if m<1:
  if k=='head'and j>n//2:
   bg=(33,23,12)
  else:bg=(4,4,4)if k=='head'or j>n//2 else (33,23,12)
  cv2.addWeighted(v,m,np.full_like(v,bg),1-m,0,dst=v)
 return v
def frames_for(k,n,sample=False):
 indices=[n//2]if sample else range(n)
 if k in ('head','end'):
  key='daybreak'if k=='head'else 'closing'
  if sample:
   f=min(n//2,len(list((Path('reel/a')/key).glob('????.png')))-2)
   yield title_on(k,n//2,n,master(key,f))
  else:
   for j,v in slide(key,range(n)):yield title_on(k,j,n,v)
 elif k in ('how','bridge'):
  still=words(k)
  for j in indices:
   g=fade((j+.5)/30,0,n/30,.35,.32)
   yield cv2.addWeighted(still,g,np.full_like(still,(33,23,12)),1.-g,0) if g<1 else still
 elif k.startswith('log'):
  i=int(k[3:]);still=logcard(i)
  for j in indices:
   v=still.copy();advance(v,i,len(archive),j,n)
   yield v
 else:
  i=int(k[4:]);still=paircard(i);key=compare[i][5]
  if key:
   it=[(n//2,master(key,n//2))]if sample else slide(key,range(n))
  else:it=((j,None)for j in indices)
  for j,film in it:
   v=still.copy()
   if film is not None:v[309:309+PH,978:978+PW]=cv2.resize(film,(PW,PH),interpolation=cv2.INTER_AREA)
   advance(v,i,len(compare),j,n)
   yield v
def encode(section):
 data=timed()[section];name=('prologue','epilogue')[section];target=(PRELUDE,POSTLUDE)[section]
 f=OUT/(name+'.mp4');tmp=OUT/(name+'.part.mp4')
 start=time.time();summary={};mf=0
 with subprocess.Popen(x264(tmp,pix='bgr24',crf='15.3',cores=4,preset='medium'),stdin=subprocess.PIPE,bufsize=16*1024*1024)as enc:
  for k,n in data:
   t=time.time();nf=0;stats=[]
   for q,frame in enumerate(frames_for(k,n)):
    assert frame.shape==(1080,1920,3) and frame.flags.c_contiguous
    submit(enc.stdin,frame)
    if q==n//2:cv2.imwrite(str(ROOTD/(k+'.jpg')),frame,[cv2.IMWRITE_JPEG_QUALITY,96])
    stats.append(grade(frame)[:2]);nf+=1
   assert nf==n
   summary[k]=dict(first=mf,frames=n,minstd=round(min(s[1] for s in stats),3),sec=round(time.time()-t,3))
   print(k,summary[k],flush=True)
   mf+=n
  enc.stdin.close()
  if enc.wait()!=0:raise RuntimeError('encode')
 assert mf==target and checksize(tmp,mf)
 tmp.replace(f)
 report=dict(name=name,frames=mf,size=f.stat().st_size,time=round(time.time()-start,2),segments=summary)
 f.with_suffix('.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
 print('FINISHED',name,mf,report['size'],report['time'],flush=True)
def export():
 out={'fps':30,'frames':FINAL,'begin':PRELUDE,'finish':PRELUDE+BODY,'part':list(parts()),'post':list(timed()[1]),'steps':[[e['step'],e['ch'],START[j]+PRELUDE,e['source'],e['line']]for j,e in enumerate(ROW)]}
 Path('build/record_timing.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
if __name__=='__main__':
 export()
 if len(sys.argv)==1 or sys.argv[1]=='preview':
  for section in timed():
   for k,n in section:
    if len(sys.argv)>2 and k not in sys.argv[2:]:continue
    frame=next(frames_for(k,n,True))
    cv2.imwrite(str(ROOTD/(k+'.jpg')),frame,[cv2.IMWRITE_JPEG_QUALITY,96])
    print(k,n,frame.shape)
 elif sys.argv[1]=='export':pass
 else:
  for name in sys.argv[1:]:encode(int(name))

