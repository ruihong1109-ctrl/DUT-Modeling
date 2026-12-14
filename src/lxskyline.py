"""The skyline beyond Lingxi. Depth solved by overlap in two distant views.
The three pale towers are off-campus and modelled only for their silhouettes.
"""
from lingxi import *
import soil
glass='https://dutdice.dlut.edu.cn/en/index.htm'
def towers():
 import northshore
 lgm()
 rec.chapter('校外的三座远楼','THE WESTERN HORIZON',Q.xyz(318,433,56),245,24,-9,64,4,.197)
 for j,c in enumerate('5b6f88 647a93 6c829a 6d869e 587289 45677f 5a7a92'.split()):
  material('远楼 · 窗'+str(j),c,.221,.317,.094)
 material('远楼 · 白框','c4cdd2',.433,.161,.062)
 material('远楼 · 顶线','9ba5b3',.559,.283,.046)
 for j,(u,v,w,d,n,m,floors) in enumerate([(268.18,423.58,29.73,18.353,8,5,33),(319.726,425.726,30.018,18.354,8,5,33),(373.317,427.686,42.732,18.6,12,5,33)]):
  x,y=Q.xy(u,v)
  q=Frame(x,y,soil.floor(x,y),Q.a-.074)
  lot=q.pg(box(-w*.5,-d*.5,w*.5,d*.5))
  assert not lot.intersects(unary_union([roadpg,walkpg,bunion,*northshore.citylots]))
  northshore.citylots.append(lot)
  b=Mesh();rr=Random(37214+j)
  plinth=min(soil.floor(*v)for v in lot.exterior.coords)-q.z-1.741
  pitch=3.171;h=floors*pitch+1.139
  frame='远楼 · 白框';trim='远楼 · 顶线'
  b.block(0,0,plinth,w,d,h-plinth,trim,top='roof')
  for a,length,breadth,k in [(0,w,d,n),(pi/2,d,w,m),(pi,w,d,n),(-pi/2,d,w,m)]:
   i0=len(b.v)
   dx=(length-.48)/k
   for l in range(k+1):b.block((l-.5*k)*dx,-.117,.018,.418,.773,h+.317,frame)
   for row in range(floors):
    z=.435+pitch*row
    b.block(0,-.137,z,length-.581,.758,.603,frame)
    for col in range(k):
     xx=(col-.5*(k-1))*dx
     win='远楼 · 窗'+str(rr.randrange(7))
     b.block(xx,-.136,z+.52,dx-.349,.358,pitch-.697,win)
     b.block(xx,-.359,z+.517,.067,.142,pitch-.53,'silver')
     b.block(xx,-.347,z+pitch-.734,dx-.417,.064,.067,trim)
   b.block(0,-.153,h-1.04,length,.601,1.081,frame)
   for l in range(k+1):
    b.block((l-.5*k)*dx,-.165,h-.342,.276,.598,1.616,trim)
   b.block(0,-.175,h+1.158,length,.641,.257,frame)
   place(b,i0,sin(a)*breadth*.5,-cos(a)*breadth*.5,0,a)
  b.block(0,0,h-.438,w*.429,d*.515,2.858,'alpine2',top='zinc')
  q.put(b,'西望 · 白色远楼 '+str(j+1),CITY+'/图书馆以西',info={'参考照片':glass,'冬季参考':aerial,'位置说明':'校园外远景。朝向、楼层和位置由照片比例估计。'})
  rec.take('依照两张校方照片中的遮挡位置，排入第'+str(j+1)+'座远楼',5)
 rec.take('核查西部山坡与三座白楼的天际线',7,True,True)
def near():
 rec.chapter('西部教学区 · 后场','WEST QUARTER',Q.xyz(0,56,14),432,31,-36,29,5,.229)
 for k in ['1381605717','1381605718','1381605719']:
  if k not in urban.loaded:
   sty=urban.order(k,*bldg[k])
   if k=='1381605717':sty.floors=7
   if k=='1381605719':sty.floors=5
   sty.finish='campusBrick'
   urban.block(k,1,style=sty,src=aerial)
   rec.take('根据西部路网、拐角和屋顶关系铺开'+bldg[k][1]['name'],6)
 rec.take('从图书馆西侧看两座楼之间的高差',7,True,True)
def lxskyline():
 near();towers()

