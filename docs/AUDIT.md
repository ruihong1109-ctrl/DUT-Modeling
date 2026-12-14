# DUT-Modeling 发布检查记录

[返回项目首页](../README.md) · [模型与渲染图许可](../LICENSE-ASSETS.md)

## 模型

发布文件名为 `DUT-Lingshui-Campus.blend`。发布方在仓库外完成了 Blender 贴图审计，决定将原工程改名后作为 GitHub Release 附件上传。仓库不含模型，本次整理未另存清理版。

| 项目 | 原工程记录 | 依据 |
| --- | ---: | --- |
| Blender | 4.5.9 LTS | `work/log/task_release16.log` |
| 文件大小 | 907,084,330 字节（约 907 MB / 865 MiB） | `work/log/signoff_16.json` 的 `scene.bytes` |
| 网格面 | 22,527,472 | `work/build/validate_release.json` 的 `polygons` |
| 网格数据块 | 2,318 | 同文件的 `meshes` |
| 场景物件 | 20,476 | 同文件的 `objects` |
| 分镜与帧数 | 35 镜，5,400 帧 | 同文件的 `timeline`、`frames` |

[统计脚本](../src/verify_scene.py) 按有使用者的网格数据块累加多边形数，不展开实例。物件数取主场景的 `len(s.objects)`，没有将三个共用物件的场景相加。上表引用制作阶段留下的记录。原日志和中间文件未随仓库分发。

## 图片与材质

以下清单采用发布方提供的 Blender 审计结果。**9 个图片文件全部内嵌，外部图片引用 0 个，网络照片贴图 0 个。** 建筑、植物和地面采用程序化材质。没有需要替换的照片材质。

| Blender 图片名 | 对应生成文件（相对原工程的 `work/`） | 来源判断 | 处理方式 |
| --- | --- | --- | --- |
| 凌水 · 天光 · 初灯 | `build/dome/twilight.hdr` | 程序生成的天空 | 已打包，保留 |
| 凌水 · 天光 · 晚晴 | `build/dome/vesper.hdr` | 程序生成的天空 | 已打包，保留 |
| 凌水 · 天光 · 晴夏 | `build/dome/summer.hdr` | 程序生成的天空 | 已打包，保留 |
| 凌水 · 天光 · 海岚 | `build/dome/coast.hdr` | 程序生成的天空 | 已打包，保留 |
| 凌水 · 天光 · 蓝昼 | `build/dome/day.hdr` | 程序生成的天空 | 已打包，保留 |
| 导览 01 · 凌水总图 | `build/guide/01_campus.jpg` | 俯视渲染与地点标注，含 © OpenStreetMap contributors 署名 | 已打包，保留 |
| 导览 02 · 凌水流光分镜表 | `build/guide/02_shots.jpg` | 本项目 35 个镜头的渲染画面 | 已打包，保留 |
| 导览 03 · 北侧的两处入口 | `build/guide/03_north.jpg` | 北门和新北门的模型渲染 | 已打包，保留 |
| 导览 04 · 校园花木 | `build/guide/04_plants.jpg` | 48 款花木母本的模型渲染 | 已打包，保留 |
| Viewer Node | 无文件 | Blender 内置预览占位，不计入 9 个文件 | 保留，无需打包 |

天空由 [sky.py](../src/sky.py) 调用 [skylight.cpp](../src/skylight.cpp) 生成，导览图由 [guidepages.py](../src/guidepages.py) 排版。审计中没有需要另列为第三方 CC0 的图片。

校名和校徽使用了校方矢量标识的轮廓，湖名石的红字由 [inscription.py](../src/inscription.py) 从参考照片提取轮廓，再由 [monument.py](../src/monument.py) 建成几何体。这些标识和题字涉及的第三方权利需单独考虑。

**发布前的隐私提示。** 早期离线检查发现，原文件的文件选择器记录中有一处本机用户目录，图片路径字段末尾还有 18 处旧路径残留。这些内容不影响图片打包，直接改名上传会一并保留。仓库中没有收录这些路径。

## 首页渲染图

所有图片均来自原工程 `work/reel/a/` 下的无字幕 PNG 序列，等比例缩放并转为 1600 × 900 的 JPEG。帧号以各镜头内的第 0000 帧为起点。最后一列按 [editlist.py](../src/editlist.py) 的镜头起点换算，便于在 Blender 内定位。成片渲染的取景优化、季相和个别树位与最终工程重渲时可能略有差异。

| 位置 | 仓库图片 | 原始文件 | 字节数 | 时间线帧 |
| --- | --- | --- | ---: | ---: |
| 首页全景 | [campus.jpg](images/campus.jpg) | `work/reel/a/daybreak/0112.png` | 390,522 | 113 |
| 南门校名石 | [south-gate.jpg](images/south-gate.jpg) | `work/reel/a/stonegate/0067.png` | 395,673 | 293 |
| 主楼前广场 | [main-building.jpg](images/main-building.jpg) | `work/reel/a/axes/0090.png` | 392,834 | 451 |
| 凌水湖与红桥 | [lingshui-lake.jpg](images/lingshui-lake.jpg) | `work/reel/a/flock/0090.png` | 393,325 | 3,241 |
| 西山银杏路 | [ginkgo-walk.jpg](images/ginkgo-walk.jpg) | `work/reel/a/walk/0000.png` | 393,783 | 3,871 |
| 中心体育场 | [stadium.jpg](images/stadium.jpg) | `work/reel/a/track/0120.png` | 379,161 | 4,216 |
| 学生文化中心 | [arts-centre.jpg](images/arts-centre.jpg) | `work/reel/a/arts/0045.png` | 395,132 | 4,501 |
| 伯川图书馆 | [bochuan-library.jpg](images/bochuan-library.jpg) | `work/reel/a/mirror/0000.png` | 349,713 | 5,086 |
| 暮色鸟瞰 | [campus-dusk.jpg](images/campus-dusk.jpg) | `work/reel/a/closing/0224.png` | 355,356 | 5,400 |

## 源码检查

- 字体通过 [font_paths.py](../src/font_paths.py) 统一定位，支持 `DUT_FONT_DIR`。资料获取脚本沿用 curl 的代理环境变量。源码中未发现本机绝对路径、个人用户名、邮箱或凭据。
- 本地以 CPython 3.11.11 对 281 个 Python 文件运行 `python -m py_compile`，全部通过。[GitHub Actions](../.github/workflows/check.yml) 在 push 和 pull request 时执行同类检查。
- 6 个 C++ 文件（含以 Objective-C++ 解析的 `studio.cpp`）及 `apple_readback.m` 均通过 Clang 的 `-fsyntax-only` 检查。后者出现 3 条 AVFoundation API 弃用警告。未验证原生工具的链接、Metal 着色器编译或整套场景重建。

## 仓库清单

整理时共 306 个文件，合计约 5.68 MB。最大文件是 `docs/images/south-gate.jpg`，395,673 字节。以下按两层列出，源码和图片按目录汇总。

```text
DUT-Modeling/
├── .github/
│   └── workflows/        check.yml
├── .gitignore
├── LICENSE
├── LICENSE-ASSETS.md
├── README.md
├── docs/
│   ├── AUDIT.md
│   ├── height-sources.txt
│   └── images/           9 张 JPEG
└── src/                  281 个 Python、6 个 C++、1 个 Objective-C、1 个 Metal、1 个 JSON
```
