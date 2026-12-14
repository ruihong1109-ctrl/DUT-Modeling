"""Notes and navigation included as non-executable Blender text datablocks."""
import sys,re,collections,os,json
from pathlib import Path
from editlist import registry,plan
from stillpoints import STILLS
READ_ME="""大连理工大学　｜　凌水主校区
校园三维模型与分镜工程　　2026 年 12 月

四幅导览图

  切换到“校园导览”工作区，左侧是总图，右侧可以浏览模型。鼠标移到左图按 Home 适应窗口，
  滚轮缩放，按住鼠标中键拖动。通过图像名称旁的下拉菜单查找“导览”切换图版。
  也可以将任意区域切换为图像编辑器（Shift + F10），从图像列表中选择下列图版。
  导览 01 · 凌水总图              26 处地点和 4 个在建组团，可按步骤和时间定位到建模记录。
  导览 02 · 凌水流光分镜表        35 个成片画面，配有时间码和起止帧。
  导览 03 · 北侧的两处入口        从北向南看北门与新北门，附两处近景、实景参考年份。
  导览 04 · 校园花木              48 款可复用母本和种植高度，编号与资产浏览器中的物件对应。
  选择 Layout 回到默认相机视图。若看不到导览工作区，可直接使用图像编辑器。

浏览校园

  保存时使用 Blender 4.5.9 LTS，长度单位为米。X 向东，Y 向北，Z 向上。
  以东经 121.520°、北纬 38.881° 附近为本地水平原点。
  地面由地形高程、道路纵坡、台地和楼前台阶共同调整，采用本地高程基准。
  打开后进入实体视图。模型中有大批共享植被和较密的砖石、窗框与室内网格。
  完整场景渲染时会载入全部母本和材质，浏览时可先切换轻量视图层。需要看分镜时，按下方帧号跳转。
  右上角有两处下拉菜单。场景菜单用来切换分镜、取景和总图，视图层菜单用来控制浏览范围。
  三个场景共用同一套校园物件和材质。在其中一处编辑楼体，其他场景也会同步更新。
  默认视图层“凌水 · 校园”保留完整场景，负责输出渲染。
  选择“浏览 · 建筑与道路”可临时隐去密集花木、远景与部分室内陈设，查看路网与楼群。
  选择“浏览 · 北侧两处校门”可聚焦门区和附近教学楼。两个浏览层仅供查看和编辑。
  切回“凌水 · 校园”可以看到完整的季相和周边环境。三层共用同一份几何数据。
  近看某栋楼时，可在大纲视图选择相应集合，再使用局部视图隔离它。
  复用花木时，将任一区域切换为资产浏览器，选“当前文件”，搜索“凌水”即可拖入。
  图像、灯光、材质、关键帧和几何节点都保存在本文件内。无需安装插件或运行脚本。

从哪里看起

  01 至 12 号集合收纳地形、道路、水系、运动场、主楼、教学楼、生活区、
  植物和远景，14 号集合存放在建工程。建筑按区域和楼名编组。选择物件后，可在自定义属性中
  查看已记录的位置依据、材质做法或资料链接。19,728 个网格物件另有“建模记录入点”、
  “所属章节”和“构建步骤”，可按分、秒、帧定位到建模记录的相应位置。
  文本 05 中搜索“步骤 1148”，可以查看新北门马蹄石铺地在录像 27:31 处的构建记录。
  “00 · 摄影与日光”放置分镜相机。其子集合“取景参考”内另有 12 个固定视角。
  单独出图时请先在右上角场景菜单选择“取景 · 校园静帧”，默认使用 A01 新北门正面机位。
  在属性编辑器的场景属性里更换相机，搜索 A01 至 A11。切换到建议帧可选光照和季相。
  若需切换进相机视图，按小键盘 0。选择“渲染 > 渲染图像”或按 F12 输出单张。
  静帧取景保留天空、阳光和季相，关闭运动模糊与影片的远景薄雾，便于看清建筑。
  A11 是向北看的全校鸟瞰。A12 可在“总图 · 正北俯视”场景中直接渲染正方形俯视图。
  总图默认 3210 × 3210 像素，覆盖 2140 m × 2140 m。上北下南，每 150 像素约为 100 米。
  总图视野与“导览 01”一致，保留完整植被，不含图版上的编号、图例和文字。
  如果在横屏取景场景选用 A12，画面只覆盖总图的中段。
  回到“凌水 · 大连理工大学”，相机会按 35 个时间标记自动切换。保存修改前建议先另存副本。

快速定位

  北部两处入口彼此分开。选择“新北门与红凌路”查看经管楼北侧双柱和马蹄石。
  选择“北门与研教楼前街”查看研教楼与海山楼之间的门房。
  取景参考 A01、A02 拍新北门，A03 拍北门，A04 交代二者在校园内的位置。
  新北门和两处同框建议使用第 1 帧的早晨光线，蓝瓦北门建议使用第 856 帧的晴日光线。
  2019 年学校发布了新北门通车报道。门面主要参照 2021 年正面和 2023 年斜向照片。
  接近镜头的牌面、灯翼、栏杆、绿篱和铺地按上述材料估计，仍缺 2026 年同机位近照。
  蓝瓦门房依 2025 年 10 月校方整治后照片搭建。原大工桥已拆除，模型中保留新绿地。
  在建工程以 2026 年 11 月校方进度简报为参照，保留架体、围挡与未收口外墙。
  查看配套建模记录时可跳转至 27:18 新北门，27:57 北门，28:39 在建工程。
  36:36 起回看入口和施工状态，36:54 看知顺楼台阶，36:58 看研教楼北坡的连翘。
  详见“03 · 搭建记录”中的完整时间表。

时间线和摄影

  1—5,400 帧，30 帧每秒，共 180 秒。按时间标记切换 35 台相机。
  “01 · 镜头表”列出各镜头首尾帧。相机的位置、旋转、焦距、焦点和光圈可编辑。
  动态对象按镜头对齐。银杏落叶、旗面、花瓣、鸟群与风机的原始局部动作仍留在
  动作库中，以“原段”开头。镜头中的位移和相位已经转到成片时间线上。
  “季相”属性控制有季节替换的乔木。近景树木、草花和水生植物以母本、阵列、
  共享网格与几何节点实例组合，编辑共享网格会同时影响多个位置。
  网格回放记录分区总装过程。总装后复核了两处门区的屋檐、墙面分缝和道路交接，
  另在“回看与修订”中展示调整后的门房和入口。外观补校物件带有“总装修订”属性。
  总装后再核对了 52,639 处乔木和远景树位，将 211 株移到邻近绿地。
  其中校内 82 株，外围 129 株。调整过的对象带有“种植复核”属性，位置为推定。
  按 2026 年 6 月校方报道在研教楼北坡种植紫叶李 24 株、连翘 30 株、丁香 15 株，
  门区另补行道树 9 株。数量与点位依据可查“北坡绿化”和植物对象自定义属性。
  连翘共用三种枝形，每种两套季相。可切换第 541 帧（花期）和第 856 帧（叶期）对比。
  过程片近景的相机坐标为 (532.650, 583.170, 30.460)，朝向 (534.125, 584.710, 30.889)，
  传感器宽 36 mm、焦距 60.63 mm、光圈 f/8.4。以上为临时取景，机位没有写进影片时间线。
  原片按镜头分别渲染，使用可见范围裁剪、远景简化、薄雾、调色和后期合成。
  这个工程保留完整场景，直接重渲时，个别树位、反射、远处细节和亮度可能有差异。
  若想流畅连看，播放随附的宣传片。时间线上预览大量网格时可以跳帧。
  输出设置为相对路径下的逐帧 PNG。音乐、片名和地点字幕保留在成片中。

精度和范围

  地图与建模台账中 276 个记录项均已在搭建时处理，包含楼群、组合轮廓和估计体块。
  重点区域包括南门与主楼、伯川与令希图书馆、海川楼、海涵楼、学生文化中心、
  修齐路、船模水池、修远路桥、凌水湖、西山林荫路及体育场馆。部分室内按照片布置。
  材质、砖板尺寸、植株、树龄、窗格、室内构造与水鸟动作均有推定。
  船模拖曳水池中的漂浮风机取材自学院活动照片，用于演示，装置尺寸、姿态与转速按比例估计。
  雕像位置保留台基。外围街区采用简化轮廓，远山和天空按环境重建。
  作品用于展示。场地高程、单体尺寸与施工进度需以现场测量和竣工材料为准。

阅读附页

  01 · 镜头表               35 个分镜和 12 个补充视角
  02 · 资料索引             地图署名、主要图文出处与实景年份
  03 · 搭建记录             过程片时间表、分步脚本位置和各模块网格量
  04 · 花木母本             资产浏览、母本原点、网格名称和尺寸
  05 · 逐步摘录             97 份建模脚本中的 1,476 处记录点、当时的时间及上下文
"""
SOURCES="""凌水主校区　｜　主要图文依据

地图与地形
  © OpenStreetMap contributors
  道路和部分建筑轮廓源自 OpenStreetMap，数据按 ODbL 1.0 提供。
  https://www.openstreetmap.org/copyright
  https://opendatacommons.org/licenses/odbl/1-0/
  https://www.openstreetmap.org/#map=16/38.881/121.520
  地势采用 Terrarium 编码的 Terrain Tiles，按楼基、路面与水体二次调整。
  https://registry.opendata.aws/terrain-tiles/
  https://github.com/tilezen/joerd/blob/master/docs/attribution.md
  校园地图与校名标识
  https://its.dlut.edu.cn/index/jsfw/fwzn/xy/xydt.htm
  https://www.dlut.edu.cn/

两处校门与近期施工
  2026 年校内交通示意
  https://gach.dlut.edu.cn/info/1077/21825.htm
  2026 届毕业生合影通行通知，明确记载新北门车辆驶入路线
  https://gach.dlut.edu.cn/info/1077/21865.htm
  2021 年校方文件分别列出了新北门和北门，并说明新北门设有四条车道
  https://gach.dlut.edu.cn/info/1087/3254.htm
  新北门通车与尺寸资料，2019
  https://xygzc.dlut.edu.cn/info/1006/7186.htm
  实景参照，2021 年正面与 2023 年到校侧拍
  https://news.sina.com.cn/c/2021-06-30/doc-ikqcfnca4196737.shtml
  https://note.com/lin_fenxiang/n/na453225f95ef
  研教楼一侧的北门路域整治
  https://news.dlut.edu.cn/info/1026/128464.htm
  2026 年 11 月建设简报及现场照片。新楼按当时进度处理。
  https://jjc.dlut.edu.cn/info/1085/4757.htm
  https://jjc.dlut.edu.cn/info/1018/4707.htm
  北辰路和绿地更新，原大工桥拆除后补植及研教楼北侧的植物记录
  https://news.dlut.edu.cn/info/1022/143385.htm
  连翘花冠、叶缘与分枝，参考中国科学院植物研究所
  https://ib.cas.cn/2019gb/kepu/yuandi/201603/t20160330_4577137.html

教学与公共建筑
  主楼广场、海山楼、海宇楼、知方楼、知远楼
  https://news.dlut.edu.cn/info/1011/133585.htm
  https://xszx.dlut.edu.cn/info/1007/2661.htm
  https://news.dlut.edu.cn/info/1022/127164.htm
  https://news.dlut.edu.cn/info/1261/88754.htm
  https://news.dlut.edu.cn/info/1022/131405.htm
  伯川图书馆、令希图书馆馆舍布局
  https://lib.dlut.edu.cn/gqgk/gsbj1/bctsggsbj.htm
  https://lib.dlut.edu.cn/gqgk/gsbj1/lxtsggsbj.htm
  学生文化中心设计资料、校园报道与音乐厅
  https://www.aatu.com.cn/project/post/301/
  https://news.dlut.edu.cn/info/1261/88984.htm
  https://news.dlut.edu.cn/info/1292/133095.htm
  经济管理学院楼平、立、剖面及摄影
  https://www.archdaily.com/zh/925099/da-lian-li-gong-da-xue-guan-li-yu-jing-ji-xue-bu-lou-zhe-jiang-da-xue-jian-zhu-she-ji-yan-jiu-yuan
  海涵楼、校史馆、厚兴楼与厚邦楼
  https://xszx.dlut.edu.cn/info/1007/4121.htm
  https://news.dlut.edu.cn/info/1011/103324.htm
  https://dangan.dlut.edu.cn/
  https://sche.dlut.edu.cn/info/1384/38600.htm
  https://sche.dlut.edu.cn/info/1384/29870.htm

  知顺楼弧形广场与红砖拱门
  https://zcglc.dlut.edu.cn/info/1060/2618.htm
  https://news.dlut.edu.cn/info/1292/160305.htm
  福佳足球场、海洋工程相关教学建筑
  https://sie.dlut.edu.cn/info/1019/1313.htm
  https://gs.dlut.edu.cn/info/2671/49082.htm
  https://naoe.dlut.edu.cn/info/1069/3201.htm

船舶、水岸和绿地
  船模拖曳水池的尺寸及室内图文
  https://naoe.dlut.edu.cn/info/1671/15571.htm
  https://naoe.dlut.edu.cn/info/2021/14111.htm
  https://naoe.dlut.edu.cn/info/1069/14641.htm
  风能实验演示的参考图文
  https://naoe.dlut.edu.cn/info/1069/13041.htm
  凌水湖面积、栈道与水岸
  https://jjc.dlut.edu.cn/info/1018/3286.htm
  https://xygzc.dlut.edu.cn/info/1034/11028.htm
  https://alumni.dlut.edu.cn/info/1004/12152.htm
  书型椅、花境与玉兰大道
  https://news.dlut.edu.cn/info/1022/119284.htm
  https://dutdice.dlut.edu.cn/info/1406/11143.htm
  五食堂与西山生活区
  https://news.dlut.edu.cn/info/1022/159115.htm
  https://xszx.dlut.edu.cn/info/1007/4001.htm

声音
  配套两部影片使用独立编写的配乐。单音采样来自 Versilian Studios 的 CC0 音色库。
  VCSL     https://versilian-studios.com/vcsl/
  VSCO 2 CE     https://versilian-studios.com/vsco-community/

以上图文用于比对与建模。地表、建筑、花木、天空、水波和影片中的光照均由三维场景生成。
"""
def editorial():
 out=['凌水主校区　｜　分镜与参考机位','','镜号     首帧     尾帧     时间       景别与地点','']
 for i,k,title,f,n in plan():
  name=title if title else registry[k].focus
  out.append('%02d     %5d    %5d     %02d′%04.1f″    %s'%(i,f+1,f+n,f//1800,(f/30)%60,name))
 out.extend(['','取景参考　｜　位置按米计','','  在“取景 · 校园静帧”场景中使用 A01 至 A11，另有“总图 · 正北俯视”使用 A12。更改帧号可调整季相和光照。',''])
 for i,(nm,p,q,l)in enumerate(STILLS,1):
  lightframe={3:856,5:361,6:4951,7:4276,8:856,9:2746,10:856,11:1,12:856}.get(i,1)
  out.append('A%02d    %s    /    建议光线 第 %d 帧'%(i,nm,lightframe))
  if i<12:out.append('      位置 ( %.2f, %.2f, %.2f )    焦距 %.1f mm'%(*p,l))
  else:out.append('      位置 ( %.2f, %.2f, %.2f )    正交投影，“总图 · 正北俯视”场景覆盖 2140 m × 2140 m'%p)
 return '\n'.join(out)
def building():
 root=Path('capture/layoutstaging7')
 section=json.loads((root/'assembly.json').read_text())
 data=[json.loads(x)for x in (root/'record.jsonl').read_text().splitlines()]
 timing=json.loads(Path('build/record_timing.json').read_text())
 assert timing['frames']==67500 and timing['fps']==30 and len(timing['steps'])==len(data)==1476
 def code(f):return '%02d:%02d:%02d'%(f//1800,f//30%60,f%30)
 out=['凌水主校区　｜　建模记录索引','','《从空场景开始》  37 分 30 秒  ·  每秒 30 帧',
  '时间码采用整部过程片的 分:秒:帧，从 00:00:00 起算。视频中网格回放栏的计时从正片起算。',
  '早期画面取自工作台快照。主体根据脚本执行时记录的网格和变换离线重绘，未连续录制桌面。',
  '步骤编号与视频右侧一致。面数按原始网格统计，不重复展开实例。',
  '单个步骤也可能仅检查视角、校核位置或写入动画。','','时间码      分区','00:00:00    序   早期工作台快照']
 for i,ch,c1,start,end,label in timing['part']:
  out.append('%s    %02d   %s'%(code(start+timing['begin']),i,label))
 out.extend([code(timing['finish'])+'    尾   回看与修订',code(timing['finish']+107)+'         新北门的双柱',
             code(timing['finish']+287)+'         两处入口',code(timing['finish']+467)+'         在建工程',
             code(timing['finish']+647)+'         知顺楼台阶与全场树位复核',
             code(timing['finish']+782)+'         研教楼北坡的连翘',
             code(timing['finish']+917)+'         重点镜头对照','','时间码      步骤   搭建动作与源文件行号',''])
 previous=0
 for j,e in enumerate(data):
  if e['ch']!=previous:
   out.extend(['','%03d    %s'%(e['ch'],e['chapter'])]);previous=e['ch']
  st,ch,f,src,line=timing['steps'][j]
  assert st==e['step'] and ch==e['ch']
  out.append('%s    %04d   %s   [%s · %d]'%(code(f),st,e['action'],src,line))
 out.extend(['','按模块统计','','  步骤范围      新增面数       模块'])
 for m in section:
  out.append(' %04d—%04d    %9d      %s   /   %s'%(m['lo'],m['hi'],m['faces'],m['sector'],m['module']))
 return '\n'.join(out)
def install(s):
 import bpy
 texts=[]
 for title,body in [('00 · 打开与浏览',READ_ME),('01 · 镜头表',editorial()),('02 · 资料索引',SOURCES),('03 · 搭建记录',building())]:
  t=bpy.data.texts.new(title);t.write(body);t.use_module=False;t.use_fake_user=True
  t.cursor_set(0,character=0);texts.append(t)
 for scr in bpy.data.screens:
  for area in scr.areas:
   if area.type=='TEXT_EDITOR':
    sp=area.spaces.active;sp.text=texts[0];sp.show_line_numbers=False;sp.show_syntax_highlight=False;sp.show_word_wrap=True;sp.font_size=14
 s['说明']='在文本编辑器中选择“00 · 打开与浏览”，可读到镜头表、建模范围和资料出处。'
 s['图像导览']='在校园导览工作区查看总图、分镜表、北侧入口对照及花木图鉴。可在图像编辑器内搜索“导览”。'
 s['地理底图']='© OpenStreetMap contributors · ODbL 1.0 · https://www.openstreetmap.org/copyright'
 s['版本依据']='凌水主校区 · 公开资料重建。施工状态采用 2026 年 11 月简报。'
 s['画幅与时长']='1920 × 1080　30 fps　3′00″'
 s['拍摄模式']='35 个镜头与 12 个固定参考视角'
 s['工程记录']=f"回放主体共 1,476 步、326 章，累计 89,450 次实例放置。门区及绿化补校后共 {s['总装面数']:,} 个网格面。"
 for cn,source,date in [('新北门与红凌路','https://xygzc.dlut.edu.cn/info/1006/7186.htm','2019 年通车报道，2021 年正面和 2023 年侧面实景，2026 年参考交通图。缺近期正面近照。'),('北门与研教楼前街','https://news.dlut.edu.cn/info/1026/128464.htm','2025 年路域整治图文，2026 年参考交通图。')]:
  c=bpy.data.collections.get(cn)
  assert c
  c['参考年代']=date;c['来源']=source
  c['位置依据']='https://gach.dlut.edu.cn/info/1077/21825.htm'
  for ob in c.all_objects:
   if ob.type=='MESH':ob['现场依据']=date

