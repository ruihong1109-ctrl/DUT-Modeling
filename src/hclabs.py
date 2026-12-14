"""Haichuan northmost laboratories. The access drive lies under the bar, beside the arch walk."""
from hcadmin import *
labgrp='09 · 北侧实验翼'
ack='10 · 架空连廊'
xlab=-180.798
# Laboratory basements are half a flight above the main court, following the east ramp.
basez=.986
def labglass(b,n=1):
 w=19.77
 holes=[rectangle(d*1.911,.082,3.244,13.83)for d in [-1,1]]
 punched(b,w,16.02,holes,'hcGrey',.832)
 for d in [-1,1]:
  x=d*1.911
  surround(b,x,.071,3.244,13.851,.692,1.251,.458)
  glazedjoint(b,x,.12,1.968,13.363,1.209,2,14,.06,glass='hcG2',opening=True)
  for sign0 in [-1,1]:
   # Angled glass returns start behind the brick cheek.
   xx=x+sign0*1.121;st=len(b.v)
   glazedjoint(b,0,3.187,.727,10.319,0.,1,11,.052,glass='hcG3')
   place(b,st,xx,.863,0,pi*.5+sign0*.371)
  b.block(5.138*d,.021,13.839,.113,.102,.044,'hcIron')
 b.block(0,.201,15.844,w+.038,.682,.238,'hcCap',top='hcStone')
def lab():
 rec.chapter('北端的实验室','LABORATORY COURT',hc.xyz(-178.838,-1.343,9.26),83.685,26,209,53,8,.231)
 b=Mesh()
 b.extrude(hclabs,-4.349,4.349+basez,'hcCap','hcStone')
 for j in range(1,5):
  pl=hclabs.buffer(-.91,join_style='mitre')
  if j<4:pl=pl-box(-209.36,-17.024,-193.001,-15.191)-box(-168.321,-17.014,-151.998,-15.197)
  if j<=2:pl=pl-box(-186.023,-11.956,-175.615,-9.093)
  b.extrude(pl,levels[j]+basez-.321,.312,'hcSoffit','hcRoof'if j==4 else'hcSoffit')
 for x0 in [-201.396,-160.096]:
  b.block(x0,-2.488,basez,16.229,24.865,15.013,'hcLight')
 b.block(xlab,.029,basez,23.992,12.228,15.294,'hcSoffit')
 register(b,'实验翼 · 四层双院西面和挑台',labgrp,'顺地面标高抬升北部实验区，以两翼夹住内收入口')
 for k,x0 in enumerate([-201.396,-160.096]):
  b=Mesh()
  labglass(b)
  place(b,0,x0,-16.904,basez)
  # End returns meet the central entrance wall.
  for d in [-1,1]:
   st=len(b.v)
   if (d<0 and k==0)or(d>0 and k==1):
    if d<0:
     slotrow(b,30.129,[-8.443,-5.883,-3.414,3.414,5.883,8.443],n=4,h=15.927,extras=[rectangle(0,.093,1.965,13.78)])
     glazedjoint(b,0,.106,1.991,13.813,.608,2,14,.061,opening=True)
    else:
     pair=[rectangle(x,.333,1.464,13.564) for x in [-10.624,-8.042,8.042,10.624]]
     slotrow(b,30.129,[-5.139,-3.597,3.597,5.139],n=4,h=15.936,extras=pair)
     for x1 in [-10.624,-8.042,8.042,10.624]:glazedjoint(b,x1,.333,1.464,13.564,.574,2,12,.058)
    place(b,st,x0+d*9.836,-1.868,basez,d*pi/2)
   else:
    for y0,w in [(-14.197,5.429),(9.212,7.825)]:
     j0=len(b.v)
     punched(b,w,15.982,[rectangle(0,.231,1.173,13.698)],'hcGrey',.721)
     glazedjoint(b,0,.242,1.183,13.662,.492,1,14,.056,opening=True)
     place(b,j0,x0+d*9.811,y0,basez,d*pi/2)
  st=len(b.v)
  holes=[rectangle(d*6.424,.141,3.381,13.658) for d in [-1,1]]
  holes+= [rectangle(0,4.979,3.127,8.832),rectangle(0,.223,3.128,3.71)]
  slotrow(b,19.937,[-3.981,3.981],n=4,h=15.832,extras=holes)
  for q in holes:
   x=(q.bounds[0]+q.bounds[2])/2;z=q.bounds[1];h=q.bounds[3]-z
   glazedjoint(b,x,z,3.362 if abs(x)>3 else 3.154,h,.533,3,max(4,round(h)),.059,opening=True)
  place(b,st,x0,13.147,basez,pi)
  register(b,'实验翼 · '+('北'if k==0 else '南')+'端的双竖窗',labgrp,'在两端围起砖墙，把成对的深窗和侧面玻璃嵌入窗洞')
 b=Mesh()
 w=21.824
 pts=[arched(0,-.047,8.497,6.659,1.366)]+[rectangle(0,8.783,17.643,4.996)]
 for d in [-1,1]:
  for j in range(5):pts.append(rectangle(d*7.747,.548+1.399*j,3.469,.529))
 punched(b,w,15.971,pts,'hcGrey',.793,0,1,rectangle(0,0,w,7.584))
 fanarch(b,0,-.081,.013,8.493,6.586,1.348,'hcHeader',2,.232,.319,.075)
 archglass(b,0,.021,8.439,6.576,1.331,2.324,'hcG2',9,5,'hcFrame',True,.069)
 glazedjoint(b,0,8.787,17.659,4.986,.538,17,5,.061,opening=True)
 for d in [-1,1]:
  for j in range(5):
   framed(b,d*7.747,.548+1.399*j,3.469,.529,'hcG0',.413,'hcMullion',1,(),'hcCap')
  b.block(d*4.456,1.518,.016,.499,2.214,6.464,'hcGrey')
  b.block(d*4.479,1.323,0,.578,2.47,.884,'hcStone')
 b.block(0,1.694,6.569,9.374,2.961,2.176,'hcGrey')
 b.block(0,.165,15.827,w+.122,.521,.217,'hcCap',top='hcStone')
 stepbase(b,0,-3.157,-.31,8.53,1.389,.362,3,'hcStone',hand=False)
 pave_rect(b,0,-.026,.057,8.589,3.545,'grainlight',(.79,.537),1)
 b.block(0,-1.196,-1.514,8.587,3.72,1.469,'hcBasalt')
 place(b,0,xlab,-11.946,basez)
 register(b,'实验翼 · 宽券入口与水平窄窗',labgrp,'按西立面作出中心浅拱和两组水平窗缝')
 b=Mesh()
 slotrow(b,21.171,[-8.709,-6.73,-4.591,-2.921,2.921,4.591,6.73,8.709],n=4,h=15.924,extras=[rectangle(0,0,2.864,14.112)])
 glazedjoint(b,0,.014,2.899,14.133,.289,2,13,.067,opening=True)
 leaf_door(b,0,.226,.017,2.179,2.66,side='hcFrame',panel='hcG0')
 place(b,0,xlab,6.737,basez,pi)
 register(b,'实验翼 · 后庭墙面',labgrp,'补足后庭高窗和通向停车区的玻璃门')
 b=Mesh()
 roofpg=hclabs.buffer(-.498,join_style='mitre')
 b.extrude(roofpg-roofpg.buffer(-.279,join_style='mitre'),basez+15.535,.424,'hcGrey','hcCap')
 for x0 in [-201.396,-160.096]:
  for d in [-1,1]:
   roofrail(b,(x0+d*9.159,-16.219,basez+15.951),(x0+d*9.159,12.59,basez+15.951),.45,.21)
  b.block(x0,1.114,basez+15.614,6.374,2.377,.421,'hcGrey',top='hcStone')
  for y in [-9.104,-3.039,3.801,8.473]:
   b.block(x0,y,basez+15.618,17.693,.028,.011,'hcCap')
 b.block(xlab,2.642,basez+15.619,4.613,2.539,.844,'hcGrey',top='hcStone')
 register(b,'实验翼 · 屋面和防护栏',labgrp,'在屋顶合围矮墙，按两翼分出设备井和分仓缝',True)
def colonnade():
 # Approximate rhythm of the smaller arched walkway. The ground storey remains open to the street.
 from brickvault import underarch,shaft,terminal
 midx=(-150.26-113.677)/2;w=36.583
 rec.chapter('五道砖拱的纵深','THE ARCADE',hc.xyz(midx,-1.102,8.917),58.471,19,146,59,7,.315)
 b=Mesh()
 b.block(midx,-.862,4.816,w+.557,16.814,.634,'hcSoffit')
 b.block(midx,-.768,5.128,w-.636,15.569,10.762,'hcLight',top='hcRoof')
 b.block(midx,-.735,16.431,w+.243,16.751,.276,'hcSoffit',top='hcRoof')
 b.block(midx,-.823,15.704,w-.632,15.777,.872,'hcLight')
 for d in [-1,1]:
  for x in [-15.218,-8.512,-1.171,7.563,10.227,15.271]:
   b.block(midx+x,d*7.59-.731,-1.063,.738,.738,6.214,'hcGrey')
   b.block(midx+x,d*7.59-.731,-1.037,.833,.833,2.347,'hcStone')
 # Smooth plaster above the five openings. Narrow battens remain over the flanking bays.
 for j in range(83):
  yy=7.322-.196*j
  if abs(yy+.519)<2.063:continue
  b.block(midx,yy,4.761,w,.109,.102,'hcClay')
 b.block(midx,-.519,4.748,w+.036,4.274,.094,'hcLinen')
 register(b,'架空层 · 柱础、托梁和金属吊顶',ack,'架起北侧通行底层，打通实验楼与办公区')
 for d in [-1,1]:
  b=Mesh()
  idx=[-16.503,-14.638,-11.484,-8.762,-7.518,-4.229,4.229,7.518,8.762,11.484,14.638,16.503]
  slotrow(b,w,idx,n=4,h=11.624,z=4.163,start=1,extras=[rectangle(0,5.721,3.398,8.394)])
  glazedjoint(b,0,5.686,3.406,8.409,.427,3,9,.052,opening=True,glass='hcG2')
  for x in [-12.973,-5.961,5.961,12.973]:
   b.block(x,-.433,4.132,.967,1.241,11.822,'hcGrey',top='hcStone')
   b.block(x,-.478,4.118,1.015,1.298,.842,'hcCap')
   j=len(b.v);hc_spout(b,x,14.644,.362);place(b,j,0,-1.014)
  place(b,0,midx,-9.41 if d<0 else 7.695,.861,0 if d<0 else pi)
  register(b,'架空层 · '+('沿街墙和铜落水口'if d<0 else '东侧连窗'),ack,'把四处凸出的竖向砖垛与分组窗带接在架空梁上')
 b=Mesh()
 # Upper gallery access takes the site level at x=-136 as its datum.
 center=-.519
 b.block(midx,center,-.895,w,4.812,1.618,'hcCap',top='hcStone')
 pave_rect(b,midx,center,.738,w,4.428,'grainlight',(.664,.889),2,seed=241)
 for d in [-1,1]:
  for x0,w0 in [(midx-7.985,20.468),(midx+12.04,12.324)]:b.block(x0,center+2.245*d,.713,w0,.089,.102,'hcBasalt')
  for x1,x2 in [(-146.519,-140.423),(-124.311,-118.141)]:
   shaft(b,x1,x2,center,d)
 for x0 in [-145.051,-136.491,-128.617,-120.272]:
  recessed(b,x0,center,4.754,.081,'hcSoffit')
  hcfill(ack,'连廊 · 灯光',x0,center,4.593,2.749,13.5 if x0<-141 or x0>-123 else 43,(1,.924,.875))
 # Door and stoop at each end of the sheltered walk.
 for x0,d in [(-150.226,1),(-113.711,-1)]:
  b.block(x0+.147*d,center,.731,.478,2.41,2.847,'hcGrey')
  leaf_door(b,x0+.413*d,center,.752,1.974,2.44,a=d*pi/2,side='hcMullion',panel='hcG2')
  b.block(x0+.53*d,center,.284,.915,3.209,.471,'hcStone')
 terminal(b,center)
 register(b,'架空层 · 石地和灰砖夹墙',ack,'沿两翼之间布置短段夹墙，保留侧向天光')
 rec.chapter('向里逐券砌筑','BRICK BY BRICK',hc.xyz(midx,center,2.519),31.714,17,166,31,3,.317)
 rec.view=lambda t:(hc.xyz(-115.268-12.666*t,center,2.254),hc.xyz(-149.789,center,2.945),32.744-1.743*t)
 for group in range(3):
  b=Mesh()
  for j in range(group*2,min(group*2+2,5)):
   pos=[-117.462,-124.227,-131.982,-139.733,-146.438][j]
   start=len(b.v)
   holes=[arched(0,-.069,2.539,3.67,1.254)]
   punched(b,5.11,4.181,holes,'hcGrey',.746,-.034,detail=2,seed=191+j)
   fanarch(b,0,-.074,.003,2.539,3.593,1.254,'hcHeader',2,.188,.179,.076)
   # Reverse intrados.
   for d in [-1,1]:
    b.block(1.842*d,.369,-.037,1.069,.742,.416,'hcStone')
   pivot=len(b.v)
   fanarch(b,0,-.061,.005,2.538,3.598,1.259,'hcHeader',1,.166,.18,.073)
   place(b,pivot,0,.746,0,pi)
   underarch(b,j)
   place(b,start,pos,center,.724,pi/2)
  register(b,'架空层 · 券洞 %d'%(group+1),ack,'沿弧心逐块砌券，两面做出不同深度的收口',group==2)
def hclabsbuild():
 lab();colonnade()

