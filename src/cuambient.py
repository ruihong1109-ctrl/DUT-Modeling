"""Warm light in the foyer, physically positioned below the reflected ceiling plans."""
from culture import *
import hedgeball,hedgerow
CUE=CU+'/09 · 门厅与步道照明'
def practical(nm,p,target,w,d,power,tint=(1.,.711,.412),spread=142):
 data=bpy.data.lights.new(nm,'AREA')
 data.shape='RECTANGLE';data.size=w;data.size_y=d
 data.color=tint;data.energy=power;data.spread=radians(spread)
 ob=bpy.data.objects.new(nm,data);link(ob,CUE)
 ob.location=cq.xyz(*p)
 ob.rotation_euler=(Vector(cq.xyz(*target))-ob.location).to_track_quat('-Z','Y').to_euler()
 ob['光色参考']='https://jjc.dlut.edu.cn/index.htm'
 return ob
def cuambient():
 for j,c in enumerate(['d6ae7e','a99379','f8d699','b6af9a']):material('迎宾玻璃'+str(j),c,.156,.363,[.257,.226,.362,.298][j],.073,.472,.001,True)
 rec.chapter('在明德路点灯','FIRST LIGHTS ON MINGDE ROAD',cq.xyz(4.707,-8.433,3.714),55.76,9,-47,-34,6,.267)
 b=Mesh()
 for y,index,stop in [(8.844,0,7),(5.247,1,4),(1.524,2,4)]:
  x=8.621+8.393*index
  for z in [3.612,10.218]:
   # A soft luminous area behind the curtain wall. The top row is behind
   # the ceiling baffle, short wall washers help reveal the orange surface.
   if z>4.:
    practical('前厅 · 天花漫射',(x,y+2.237,z),(x,y+1.437,z-2.),5.823,2.163,491.,(1.,.686,.349))
    practical('前厅 · 橙墙反射',(x,y+2.931,8.342),(x,15.818,7.326),4.752,.371,355.,(1.,.729,.457))
   else:practical('前厅 · 回廊照明',(x,y+2.551,z),(x,y+2.351,1.003),6.535,1.051,382.,(1.,.758,.474))
   for u in range(4):
    xx=x+(u-1.5)*1.81
    b.block(xx,y+.973,z+.012,1.397,.139,.037,'frame')
    b.block(xx,y+.973,z-.012,1.311,.113,.041,'cu_lobby')
  for k in range(stop):
   u=x-3.99+k*1.268
   b.block(u,y+.081,9.691,.057,.115,.718,'transom')
   b.block(u,y+.081,7.621,.035,.152,2.732,'cu_dark')
   if k%3==1:b.block(u+.612,y+.174,9.77,1.17,.033,.641,'cu_lobby')
 for x in [-18.604,-10.217,-1.716]:
  for h in [4.591,9.591]:
   practical('廊下 · 反射光',(x,10.118,h),(x,9.914,h-2.261),6.49,1.71,313.14,(1.,.692,.399))
 for x in [33.884,42.253,50.116]:
  practical('侧厅 · 洗墙灯',(x,.93,4.27),(x,1.86,1.379),6.21,1.599,579.)
 cu(b,'门厅 · 吊顶光带和帘轨','在灯池下方安装分区面光源，照亮橙色内壁与两层连廊','09 · 门厅与步道照明')
 b=Mesh()
 for x in [-39.345,41.73,-13.557,14.737]:
  y=-23.823;h=elev(*cq.xy(x,y))-cq.z
  practical('庭灯 · 步道',(x,y-.03,h+3.425),(x,y,h),.341,.341,52.,(1.,.876,.659),142)
  b.cyl(x,y,h+3.552,.162,.235,'cu_bowl',18,.294)
 for side,x0,x1 in [(-1,-39.52,-14.84),(1,18.14,54.34)]:
  w=x1-x0;n=max(1,round(w/1.136))
  for k in range(n):
   x=x0+(k+.5)*w/n
   lower=-2.316 if (2<=k<n*.52 or k>=n*.71) else -2.874
   y=-21.741-.598+.336*(lower+3.234)
   if k%2==0:practical('挡墙 · 线性灯',(x+.47,y-.085,lower-.168),(x+.47,y+.159,lower+.638),.117,w/n*1.87,5.19,(1.,.889,.517),96)
  for j in range(2):
   x=(x0+x1)*.5+(1. if j else -1.)*w*.225
   y=-18.372
   hedgerow.run(cq,CUE+'/黄杨',x,y,.381,w*.47,1.72,.943,'常青',1,0,71283+j+side*4)
 cu(b,'庭灯 · 透光灯罩','按天色调节庭灯色温，将线性光带嵌入石墙凹口','09 · 门厅与步道照明')
 b=Mesh()
 for x in [-42.991,-36.104,-29.042]:
  practical('北端门斗 · 下照',(x,-2.587,3.57),(x,-2.44,.517),5.931,.796,119.,(1.,.836,.639))
 for x in [-17.129,-8.413,-2.207]:
  practical('过厅廊桥 · 柱侧反射',(x,8.407,4.46),(x,2.577,1.744),4.81,.742,88.,(1.,.758,.496))
 for q in range(15):
  x=-47.24+(q+.5)*22.075/15
  for lo,hi in [(.262,3.103),(3.343,4.927)]:
   if q not in [0,5,11]:
    b.block(x,-1.767,lo,1.357,.014,hi-lo,'迎宾玻璃'+str(q%4))
 for j in [2,7,10,12,15]:
  for level in ([.0,1.] if j in (7,10) else [.0]):
   x=-59.48+(j-7.5)*68.217/16
   w=68.217/16*(.816 if not level else .779)-.122
   z,h=(6.306,2.581)if not level else (10.242,2.347)
   for u in [-1,0,1]:
    xx=x+u*w/3
    b.block(xx,.102,z+.045,w/3-.092,.017,h*.745-.091,'迎宾玻璃'+str((j+1)%4))
    b.block(xx,.102,z+h*.762+.043,w/3-.092,.017,h*.223-.052,'迎宾玻璃'+str((j+1)%4))
 cu(b,'北端门斗 · 玻璃内侧光','让二层灯光从窗梃间透出，沿门厅挑檐增加筒灯','09 · 门厅与步道照明')
 b=Mesh()
 for j in range(20):
  y=-21.783+(j+.5)*7.212/20.;z=-3.234+3.265*(j+1)/20.
  for k in range(24):
   xx=1.65+(k-11.5)*32.98/24
   b.block(xx,y,z-.006,32.98/24-.009,.354,.0115,'greytiles'+str((k*3+j*7)%8))
 cu(b,'踏步 · 分块面板','逐级铺设防滑石板，校正嵌灯与踏步的相对位置','09 · 门厅与步道照明')

