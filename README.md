# DUT-Modeling · 大连理工大学凌水主校区

![从伯川图书馆和中心体育场上空望向凌水主校区，远处是连绵的山脊](docs/images/campus.jpg)

从南门的校名石走到主楼，再去凌水湖看黑天鹅。这里的楼、树、桥，连同傍晚图书馆前的倒影，都来自同一个可编辑的 Blender 工程。

2026 年 12 月 12 日起，GPT-6.3 Astra 在 Codex 持续模式下用了 24 小时，从空场景开始重建大连理工大学凌水主校区。地图提供楼群和道路的位置，高程数据给出校园的起伏。再看校方公开的照片和图纸，逐栋调整窗格、台阶与屋檐。近看湖名石，红色的字也有刻入石面的深度。

**[去 Releases 下载 DUT-Lingshui-Campus.blend](https://github.com/ruihong1109-ctrl/DUT-Modeling/releases)** · [图片来源和模型审计](docs/AUDIT.md) · [素材使用与署名](LICENSE-ASSETS.md)

**看视频：** 口播正片《24小时！我让 GPT-6.3 Astra，重建了我的大学…》和宣传片《凌工路二号》  
B站 [正片](https://www.bilibili.com/video/BV15pCQzhEzy/) · [宣传片](https://www.bilibili.com/video/BV1xoCUz6E51/) · [主页](https://space.bilibili.com/521567477)｜[抖音主页](https://www.douyin.com/user/MS4wLjABAAAAkSzFdM9xt1q-FD9wMk3Fjy5KFNEYxrxCPPv8A-tDZ0IVOQS9GjynanOiMVTEMhiO)｜小红书、微信视频号：搜「卑微小宏」

觉得有意思的话，点右上角的 ⭐ **Star** 支持一下。也欢迎大工的同学提 Issue 或 Pull Request，一起把校园补得更完整。

工程约 **907 MB**，有 **22,527,472 个网格面**和 **20,476 个场景物件**。三个场景共用这套物件，统计面数时共享网格只算一次。数字来自原工程的 `build/validate_release.json` 和交付记录。

## 逛一圈凌水

| 南门校名石 | 主楼前广场 |
| :---: | :---: |
| [![南门校名石和旗台](docs/images/south-gate.jpg)](docs/images/south-gate.jpg) | [![从广场看主楼正立面](docs/images/main-building.jpg)](docs/images/main-building.jpg) |
| **凌水湖与修远路红桥** | **西山银杏路** |
| [![黑天鹅游过红桥和湖心亭](docs/images/lingshui-lake.jpg)](docs/images/lingshui-lake.jpg) | [![红砖宿舍旁铺满落叶的银杏路](docs/images/ginkgo-walk.jpg)](docs/images/ginkgo-walk.jpg) |
| **中心体育场与刘长春体育馆** | **学生文化中心** |
| [![隔着跑道和看台看体育馆的弧形屋顶](docs/images/stadium.jpg)](docs/images/stadium.jpg) | [![傍晚亮起灯的学生文化中心入口](docs/images/arts-centre.jpg)](docs/images/arts-centre.jpg) |
| **伯川图书馆** | **暮色中的校园** |
| [![伯川图书馆在水中的倒影](docs/images/bochuan-library.jpg)](docs/images/bochuan-library.jpg) | [![从体育场上空俯瞰入夜的校园](docs/images/campus-dusk.jpg)](docs/images/campus-dusk.jpg) |

## 打开模型

用 **Blender 4.5.9 LTS** 打开下载的文件，无需安装插件或运行脚本。模型单独放在 Releases，下载仓库源码不含模型。

- **先看全校。** 在右上角切换到「取景 · 校园静帧」，在场景属性里把相机换成 **A11 · 全校 · 北向鸟瞰**，跳到第 1 帧。按小键盘 `0` 进入相机视图。想找自己的楼，切到「总图 · 正北俯视」，默认的 A12 上北下南。
- **走近一点。** 静帧场景里选 A09，跳到第 2,746 帧看凌水湖和红桥。换成 A07，在第 4,276 帧看令希图书馆东广场。浏览吃力时，可选「浏览 · 建筑与道路」视图层暂时隐藏密集花木。
- **跟着镜头走。** 「凌水 · 大连理工大学」场景有 35 个镜头，共 5,400 帧，按每秒 30 帧播放为 3 分钟。时间标记会自动切换相机。切换到「校园导览」工作区，还能查看总图、分镜表、两处北侧入口和花木图册。

发布方核对了工程内的 **9 张图片，已全部打包**。其中 5 张天空 HDR 由 [sky.py](src/sky.py) 和 [skylight.cpp](src/skylight.cpp) 生成，4 张导览图由 [guidepages.py](src/guidepages.py) 用本项目渲染图制作，总图标有 © OpenStreetMap contributors。另有一个 Blender 内置的 Viewer Node 占位。建筑、植物和地面使用程序化材质，没有把网上下载的照片贴到模型上。

## 从空场景重建

模型由 Python 脚本在 Blender 内逐步生成。原工程用的是 Apple M5（10 核 GPU）。24 小时包括资料比对、编写脚本、试渲、修订和交付。已有输入和缓存时，原工程一次总装并写出未压缩底模约用了 85 秒，见原记录 `log/layoutstaging7.log`。

下面的命令生成**基础校园场景**。发布版还包含后续的树位修订、校门细节、相机动画、花木资产和导览。只想浏览完整效果，直接下载模型即可。

<details>
<summary><strong>1. 准备输入数据和 Python 环境</strong></summary>

从仓库根目录执行命令。原工程的 `work/` 对应这里的仓库根目录。下列数据和环境均由使用者在本地准备。

| 输入 | 获取方式和用途 |
| --- | --- |
| `ref/geo.osm`、`ref/west.osm` | 分别保存 OpenStreetMap 的[主区 XML](https://api.openstreetmap.org/api/0.6/map?bbox=121.515,38.864,121.542,38.893) 和[西区 XML](https://api.openstreetmap.org/api/0.6/map?bbox=121.500,38.870,121.516,38.895)。保留节点、道路、建筑与关系 ID。 |
| `ref/dem13/{x}_{y}.png` | [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) 的 Terrarium 高程瓦片。缩放层级 13，x 为 6860–6862，y 为 3133–3135，共 9 张 256 × 256 的 PNG。[示例瓦片](https://s3.amazonaws.com/elevation-tiles-prod/terrarium/13/6861/3134.png)保存为 `6861_3134.png`。 |
| `ref/heights/*.htm` | 按[原工程采用的 55 个资料页](docs/height-sources.txt)保存大工新闻网的 HTML，保留数字文件名。脚本提取层数、面积和建成年份。 |
| `ref/logo.svg` | [学校官网的矢量标识](https://www.dlut.edu.cn/images/logo.svg)。使用前请确认授权，脚本按原图坐标提取校名与校徽轮廓。 |
| `ref/land/L066.jpg` | [学校官网](https://www.dlut.edu.cn/)曾展示的凌水湖名石正面图，原尺寸 1654 × 930。`inscription.py` 按固定区域提取三个字，需自行取得可用的同版图片。也可直接提供 `build/lake_letters.json`，内容为按「凌、水、湖」排序的三个 WKT 面几何字符串，跳过图片提取。 |

外部 Python 需要 Beautiful Soup 4、lxml、NumPy、Pillow、SciPy 和 Shapely。Blender 使用内置 Python 3.11 和 NumPy，`src/kernel.py` 会从 `env/geom/` 加载与其平台和 Python 版本匹配的包。原工程版本为 Shapely 2.0.7、SciPy 1.13.1、mapbox-earcut 1.0.3、triangle 20250106、Pillow 11.3.0、fonttools 4.60.2。

下列示例使用 macOS、Clang 和可在命令行调用的 Blender。字体从 `DUT_FONT_DIR` 读取，未设置时使用仓库下的 `env/fonts/`。原模型用到 `STHeiti Medium.ttc` 及 `Supplemental/` 中的 Arial、Arial Bold、Arial Black、Times New Roman。字体文件不随仓库提供。

```sh
mkdir -p env/geom build ref/dem13 ref/heights ref/land
export DUT_FONT_DIR="${DUT_FONT_DIR:-/System/Library/Fonts}"
export BLENDER="${BLENDER:-blender}"
```

若把 Blender.app 放在仓库的 `env/` 下，可把最后一行换成 `export BLENDER="$PWD/env/Blender.app/Contents/MacOS/Blender"`。

</details>

<details>
<summary><strong>2. 生成基础场景</strong></summary>

输入就位后，在同一终端从仓库根目录运行。先检查两份地图，再生成楼宇资料、刻字轮廓和旗面形变缓存。

```sh
(
  set -e
  python3 src/geodata.py
  python3 src/catalog.py
  if [ ! -s build/lake_letters.json ]; then
    python3 src/inscription.py
  fi
  clang++ -O3 -std=c++17 src/flagwind.cpp -o env/flagwind
  env/flagwind build/hoist.bin 0.824
  TAKE=off ALLCACHE=campus-base "$BLENDER" --background --factory-startup \
    --offline-mode --disable-autoexec --python-exit-code 1 --python src/compile_model.py
)
```

输出为 `build/campus-base.blend`。`TAKE=off` 跳过过程画面的录制，`ALLCACHE` 指定保存文件的名称。[compile_model.py](src/compile_model.py) 调用 [orchestra.py](src/orchestra.py)，先建地形，再按 [segments.py](src/segments.py) 的顺序搭起南门、主楼、图书馆、各片区和周边环境。

**复现范围。** 原始参考照片和当时的地图快照未随仓库发布。楼体尺寸、窗格、绿化和部分室内布置含目测估计。新版地图若改动了脚本引用的要素 ID，需要对照 [geodata.py](src/geodata.py) 和 [site_data.py](src/site_data.py) 更新映射。缺少同版题字图或对应轮廓时，湖名石步骤无法完成。

原工程在总装后还用 [release.py](src/release.py) 做最终整理。这个步骤依赖当时的 `capture/layoutstaging7/` 记录、树位校正表、时间表、天空 HDR、导览图和花木预览等中间文件。它们没有随源码发布，上面的命令不会生成与 Release 完全相同的工程。

</details>

<details>
<summary><strong>3. 原生工具的用途与编译命令（macOS）</strong></summary>

基础场景只需要上一步的 `flagwind.cpp`，用于模拟旗帜。下面是原工程制作天空、检查几何、回放建模过程和制作视频的辅助工具。需要 macOS SDK 和 Clang。

```sh
mkdir -p env
# 海岸天空和云层，由 src/sky.py 调用并写出 HDR
clang++ -O3 -std=c++17 src/skylight.cpp -o env/skylight
# 几何间距、支撑面和射线检查，供 src/spatial.py 加载
clang++ -O3 -std=c++17 -dynamiclib src/spatial.cpp -o env/spatial.dylib
# 画面调色、时域降噪和叠加，供 src/post.py 加载
clang++ -O3 -std=c++17 -dynamiclib src/finish.cpp -o env/finish.dylib
# 固定机位回放的 CPU 构图检查
clang++ -O3 -std=c++17 src/fixed_probe.cpp -o env/fixed_probe
# 用 Metal 回放逐步网格记录。studio.cpp 是 Objective-C++ 源文件
clang++ -O3 -std=c++17 -x objective-c++ -fobjc-arc src/studio.cpp \
  -framework Foundation -framework Metal -o env/studio
# 通过 AVFoundation 检查影片的帧、音轨和章节
clang -O2 -fobjc-arc src/apple_readback.m -framework Foundation \
  -framework CoreFoundation -framework AVFoundation -framework CoreMedia \
  -framework CoreVideo -o env/apple_readback
```

`studio` 在运行时从仓库根目录读取并编译 [src/studio.metal](src/studio.metal)，它负责投影、阴影和着色，无需单独生成着色器库。回放还需要原制作阶段的网格记录。

</details>

## 目录

- [src/](src/) 收录建模、相机、材质、渲染、回放和校验脚本。
- [docs/images/](docs/images/) 存放本页的 9 张无字幕渲染图。[审计报告](docs/AUDIT.md) 列出了每一帧的来源。
- [.github/workflows/check.yml](.github/workflows/check.yml) 在 push 和 pull request 时用 Python 3.11 编译检查所有 Python 源文件，无需安装 Blender。

## 数据来源与致谢

- 道路、部分建筑轮廓与校区边界采用 [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) 的数据，按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。
- 地形来自 [Mapzen Terrain Tiles · AWS Open Data](https://registry.opendata.aws/terrain-tiles/)，按楼基、道路和水岸作了局部调整。高程数据按各上游来源分别授权，具体许可与署名要求见 [Tilezen / Joerd 数据源清单](https://github.com/tilezen/joerd/blob/master/docs/attribution.md)。本项目未再分发原始高程瓦片。
- 感谢大连理工大学公开的[校园地图](https://its.dlut.edu.cn/index/jsfw/fwzn/xy/xydt.htm)、[场馆与楼宇资料](docs/height-sources.txt)、[图书馆布局](https://lib.dlut.edu.cn/gqgk/gsbj1/bctsggsbj.htm)及[建设进度简报](https://jjc.dlut.edu.cn/info/1085/4757.htm)。北侧楼群也参考了[大连高新区公示图](https://www.dlhitech.gov.cn/news/view_72121.html)。更多图文出处见 [src/readcampus.py](src/readcampus.py) 的 `SOURCES`。参考照片、校方原图和字体文件均未随仓库发布。

本项目为个人作品，非大连理工大学官方出品。校名、校徽等标识归大连理工大学所有。

代码采用 [MIT 许可](LICENSE)。模型文件与渲染图中的项目原创部分采用 [CC BY 4.0](LICENSE-ASSETS.md)，使用时请署名 **DUT-Modeling contributors**，保留数据来源并注明修改。

## English

DUT-Modeling is an unofficial, editable Blender reconstruction of Dalian University of Technology’s Lingshui campus. GPT-6.3 Astra built it from scratch in 24 hours using Codex in continuous mode. [Download the model](https://github.com/ruihong1109-ctrl/DUT-Modeling/releases) and open it in Blender 4.5.9 LTS. For an aerial view, choose the still scene “取景 · 校园静帧” and camera A11. Code is licensed under MIT and original model assets and renders under CC BY 4.0. Map data © OpenStreetMap contributors, ODbL 1.0.

Watch the videos on Bilibili (more on Douyin, Xiaohongshu and WeChat Channels under “卑微小宏”): [the 24-hour build](https://www.bilibili.com/video/BV15pCQzhEzy/) and [the campus film “Linggong Road No. 2”](https://www.bilibili.com/video/BV1xoCUz6E51/). If you like the project, a ⭐ Star helps.
