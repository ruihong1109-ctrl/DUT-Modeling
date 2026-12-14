"""Lakeside frontage derived from https://news.dlut.edu.cn/info/1292/115224.htm"""
from bridge import *
def alumni():
 group=WATER+'/校友交流中心'
 q=Frame(-87,201.74,7.39,.085)
 rec.chapter('校友交流中心','ALUMNI COMMUNICATION CENTER',q.xyz(-3,-6,7.12),100,23,-89,38,12,.265)
 def send(b,n,note,bevel=0):
  q.put(b,'校友 · '+n,group,bevel=bevel,info=info('1381605761','四层，依校方 2025 年外观资料推定'))
  rec.take(note,7)
 b=Mesh()
 b.block(0,4.2,-1.28,70.67,8.4,1.63,'warmgrey')
 b.block(0,4.36,.26,70.39,8.41,14.47,'concrete',top='roof')
 b.block(.35,11.23,-.48,22.8,6.49,15.8,'plaster',top='zinc')
 b.block(0,.076,.18,70.54,.4,14.27,'frame')
 send(b,'四层沿湖立面','按凌水湖北岸的建筑轮廓拉出临水长墙')
 # Photographic bay count, dark inner bands and alternately placed terracotta screens.
 b=Mesh()
 rr=Random(341);pitch=70.16/21
 for f in range(4):
  h=.88+f*3.505
  b.block(0,-.117,h-.747,70.46,.346,.887,'cream')
  b.block(0,-.285,h+.122,70.5,.195,.148,'graphite')
  b.block(0,-.253,h+2.429,70.48,.14,.165,'graphite')
  b.block(0,-.311,h+2.572,70.47,.126,.122,'cream')
  for i in range(21):
   x=(i-10)*pitch
   if f==0 and abs(i-10)<2:continue
   mat='sienna' if (i+f*3)%8==0 and f!=0 else 'grey'
   b.block(x-1.174,-.194,h+.188,.973,.161,2.277,mat)
   b.block(x+.323,-.121,h+.17,2.045,.08,2.342,'iron')
   clr=rr.choice(['mossglass','steelglass','smoked','lakeglass'])
   win(b,x+.361,-.185,h+.222,2.062,2.08,clr,'graphite',0,2,False)
   b.block(x+.36,-.452,h+1.942,2.12,.083,.054,'silver')
 for i in [-6,-1,3,8]:
  x=(i+.47)*pitch
  b.cyl(x,-.523,.11,.078,14.69,'iron',9)
  for h in np.arange(.82,14.22,2.7):
   b.block(x,-.39,h,.21,.31,.061,'pewter')
 send(b,'带窗与落水管','交错排布褐红色饰板、深灰窗框和四层水平檐带')
 b=Mesh()
 for d in (-1,1):
  facade(b,35.24*d,4.49,.21,7.4,2,4,3.56,2.01,2.22,d*pi*.5,'graphite',2)
  facade(b,23.56*d,8.68,.28,22.98,7,4,3.56,2.16,2.07,pi,'frame',2)
  facade(b,d*11.51+.35,11.44,.21,5.69,2,4,3.56,2.14,1.64,d*pi*.5,'frame',2)
 facade(b,.35,14.58,.19,21.94,7,4,3.56,2.11,2.08,pi,'graphite',2)
 for d in (-1,1):
  b.block(d*35.19,-.293,.02,.44,.65,14.14,'plaster')
  for i in range(4):
   b.block(d*35.15,4.27,.08+3.544*i,.428,8.82,.907,'cream')
 send(b,'侧墙和背街窗阵','沿修远路补齐背街墙和两侧山墙开窗')
 b=Mesh()
 b.block(.28,-.851,6.893,11.5,1.54,.931,'cream')
 for d in [-1,1]:
  b.block(.28+d*5.41,-.83,.04,.61,1.52,7.23,'cream')
  b.block(.28+d*.992,-.279,.25,1.76,.377,2.82,'frame')
  gridwall(b,.28+d*.992,-.51,.294,1.684,2.772,2,1,0,'silver','deepglass',.064)
  for u in (-1,1):b.cyl(.28+d*.992+u*.121,-.776,1.11,.018,.725,'silver',7)
  win(b,.28+d*3.49,-.1,1.059,2.25,2.21,'glass','graphite',0,2)
 b.block(.28,-1.42,3.504,9.99,2.39,.273,'grey',top='zinc')
 for d in [-1,1]:
  b.beam((.28+d*4.01,-2.45,3.78),(.28+d*4.01,-.52,5.19),.057,'iron')
 b.block(.28,-1.53,7.71,11.48,.25,.182,'stone')
 steps(b,.28,-2.07,.018,10.89,1.54,.279,2,'greystone')
 for d in (-1,1):
  b.block(28.94*d,-.443,2.985,11.94,.863,.37,'white')
  gridwall(b,28.94*d,-.447,.22,3.25,2.64,4,1,0,'frame','smoked',.08)
 b.block(14.67,-1.1,-.21,3.22,2.69,15.75,'mossglass',top='silver')
 for x in [13.11,16.23]:
  gridwall(b,x,-1.18,.27,2.41,14.87,2,8,pi*.5 if x>15 else -pi*.5,'pewter','lakeglass',.085)
 gridwall(b,14.67,-2.506,.22,3.2,15.22,3,8,0,'pewter','glass',.095)
 b.block(14.67,-1.13,15.44,3.44,3.12,.162,'silver')
 send(b,'门厅与玻璃井道','校正挑檐和高门框，加入东侧蓝玻璃井道')
 b=Mesh()
 roof(b,0,4.41,14.68,70.52,8.79,'cream','roof',.32)
 roof(b,.34,11.37,15.22,23.1,6.77,'concrete','zinc')
 for x in [-26.52,-9.52,9.52,28.44]:
  vents(b,x,5.25,14.77,3,1.31,1.11)
 for x in [-8,8]:b.block(x,11.3,15.23,5.7,5.4,1.32,'stone',top='grey')
 for j in range(5):b.block(0,9.87+j*.63,15.26,10.07,.39,.17,'silver')
 send(b,'女儿墙和天台设备','依屋面高度收边，增加通风设备和金属顶盖')
 b=Mesh()
 for x in [-30.51,-26.85,-23.18,-19.51]:
  for y in [-6.61,-1.041]:
   b.block(x,y,-.46,.413,.47,3.28,'cream')
   b.block(x,y,2.73,.64,.613,.236,'whitegranite')
   b.block(x,y,-.06,.481,.54,.32,'stone')
 b.block(-25,-3.72,2.87,15.11,7.49,.533,'cream',top='greystone')
 b.block(-25,-3.72,3.15,15.14,7.54,.097,'frame')
 b.block(-25,-3.72,3.29,15.36,7.71,.21,'cream',top='stonebrick')
 bridge_guard(b,(-32.54,-7.41,3.5),(-17.49,-7.41,3.5),'silver','silver',1.077,1.42,0)
 bridge_guard(b,(-17.48,-7.41,3.5),(-17.48,-.52,3.5),'silver','silver',1.077,1.46,0)
 steel_stair(b,-39.73,-5.653,.04,2.96,7.34,3.46,21,'cream',-pi/2,length=1.35)
 b.block(-33.3,-2.09,2.86,1.9,3.266,.605,'cream',top='grey')
 b.block(-33.68,-2.09,-.13,.27,2.926,3.04,'cream')
 railing(b,(-32.49,-4.08,3.45),(-32.49,-.47,3.45),1.075,'silver',1.17)
 send(b,'西侧上人露台','在西侧入口架设上人平台，扶手与楼梯相接')
 from amphi import court,flight
 court()
 b=Mesh()
 for side in [-1,1]:
  b.block(6.09+2.99*side,-13.32,-.212,.106,.103,.642,'iron')
 b.block(5.66,-13.42,.036,13.02,3.45,.125,'curb',top='park')
 for edge in (-1,1):
  b.block(5.66+edge*6.44,-13.42,.09,.136,3.49,.11,'greystone')
  b.block(5.66,-13.42+edge*1.672,.09,12.79,.11,.11,'greystone')
 for i in range(3):
  for x in np.linspace(.1,11.2,24):
   if i<2 and 1.11<x<10.08:continue
   b.sphere(x,-14.416+.97*i,.205,rr.uniform(.21,.27),rr.uniform(.217,.34),rr.uniform(.094,.22),rr.choice(['fern','leaf','olive','hedge']),9,5,True,.283,rr)
 b.block(5.6,-13.35,.106,8.14,.393,.137,'iron')
 b.block(5.63,-13.329,.321,8.08,.101,.071,'frame')
 for x in (1.694,2.934,4.46,5.752,7.02,8.28,9.644):
  b.block(x,-13.363,.16,.067,.18,.56,'iron')
 b.block(5.63,-13.416,.636,8.08,.096,.086,'frame')
 seal(b,2.22,-13.54,.953,.525,0,'mahogany_dark','white',.154)
 sign(b,'校友交流中心',6.2,-13.46,.93,6.47,.855,'iron',.158)
 sign(b,'校友交流中心',6.2,-13.608,.93,6.47,.855,'cream',.024)
 tight_text(b,'Alumni Communication Center',5.69,-13.562,.329,7.77,.264,'white',.102)
 send(b,'双语庭院标识','依据校方正面近照制作校徽与中英文庭院标识')
 flight()
