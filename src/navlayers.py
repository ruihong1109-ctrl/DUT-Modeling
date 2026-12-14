"""Optional navigation-only view layers. All original geometry and render settings are preserved."""
import re,bpy
D=bpy.data
SIMPLE='浏览 · 建筑与道路'
GATES='浏览 · 北侧两处校门'
# Prefer omitting expensive plantings as coherent groups, to get a clean architectural plan.
STRIP=r'研教楼北坡|树冠|近楼树阵|月季花床|乔木与庭荫|南花坡|北花坡|弧形花带|绿篱|蒲公英|玉兰树阵|灌丛|银杏 · 十一月|南门树阵|入口花池|开架区|黄杨|常绿带|一串红|球形灌木|叶篱|木本|行道树与绿带|南段绿地|林荫道|道牙细草|阅览室东侧|满地金黄|近草|音乐喷泉旁|雪松|列植花钵|玉兰 · 四月|乔木|海山西侧|水杉林|卵石坡|书架|重瓣花|东廊林木|绿叶期|花坛草地|入口球篱|混合林|内院植栽|临水花境|井旁黄杨|花境|广场树池|海棠|侧院林地|常绿|造型柏|近景植株|路角绿球|街树|草坡花木|荷花池|莲花池|林下草地|台阶绿化|观众席座椅|音乐厅座椅|藏书|身后的树|转角花境|盆景|球场外缘/东侧看台'
def sets(s):
 assert len(s.view_layers)==1
 main=s.view_layers[0]
 main.use=True
 def make(key,test):
  v=s.view_layers.new(key)
  v.use=False
  chosen=[]
  def scan(layer,path=''):
   for child in layer.children:
    p=(path+'/'if path else '')+child.collection.name
    if test(p):
     chosen.append(p);child.exclude=True
    else:scan(child,p)
  scan(v.layer_collection)
  print('VIEW LAYER',key,len(v.objects),'of',len(s.objects),'objects','omitted',len(chosen),'branches',flush=True)
  return v
 simple=make(SIMPLE,lambda p:p.startswith(('11 ·','12 ·'))or bool(re.search(STRIP,p)) or p.endswith('/银杏书韵/廊道'))
 north=make(GATES,lambda p:p[:2]not in ['00','01','02','10','12','14'] or p.startswith('12 ·') and '/'in p and not any(c in p for c in ['北岸校外建筑','校园邻里','近邻 · 街块','远山轮廓']))
 assert len(s.objects)>len(simple.objects)>5000
 assert 1900<len(north.objects)<5000
 for key in ['新北门与红凌路','北门与研教楼前街']:
  check=D.collections[key]
  assert all(t.name in north.objects for t in check.all_objects),key
 assert [x.name for x in s.view_layers if x.use]==[main.name]
 assert all(s.camera.name in v.objects for v in [main,simple,north])
 if bpy.context.window:bpy.context.window.view_layer=main
 s['浏览视图']='右上角下拉切换。建筑与道路隐去密集花木和部分内景，北侧两处校门保留门区细部和周边楼群。仅“凌水 · 校园”参与渲染。'
def index(s):
 # cross-references live in each camera's custom properties
 from editlist import plan,registry
 for i,k,title,f,n in plan():
  cam=next(m.camera for m in s.timeline_markers if m.frame==f+1)
  cam['成片入点（分:秒:帧）']='%02d:%02d:%02d'%(f//1800,f//30%60,f%30)
  cam['机位说明']=title+'  /  横向传感器宽 36 mm'
  if k in ('wind','windtip'):cam['场景性质']='演示场景。水池内的漂浮式风机并非常设设备。'
  shot=registry[k]
  if shot.keep:cam['拍摄所用局部集合']=' | '.join(shot.keep)
  if k in ('daybreak','closing'):cam['制作说明']='航拍原片使用单独的可见范围裁剪和植被简化。'

