# 圆明园·九州清晏

30 秒三维动画短片。镜头从前湖水面起，越过石栏和台基，沿庭院转入东廊，最后停在后湖。影片以清代宫苑为题材，楼阁、装饰与部分尺寸采用艺术推定，不作为考古测绘资料。

![十六幅镜头预览](sheet.jpg)

## 观看与下载

| 版本 | 画面 | 用途 |
| --- | --- | --- |
| [4K 成片](https://github.com/max201110/yuanmingyuan-jiuzhou-qingyan/releases/download/v1.0.0/cinema24.mp4) | 3840 × 2160 · 24 fps · 720 帧 | 大屏观看，保留原定帧率 |
| [流畅版](https://github.com/max201110/yuanmingyuan-jiuzhou-qingyan/releases/download/v1.0.0/preview60.mp4) | 1920 × 1080 · 60 fps · 1800 帧 | 查看东廊转向和近景推进 |
| [灰模预演](preview/axis.mp4) | 24 fps | 检查镜头、开口与尺度 |

两版成片用同一条相机轨迹分别渲染，最后半秒定格。视频采用 H.264，音频为 AAC 48 kHz 双声道。下载后可直接播放，或将两份 MP4 放入 `playback/`，打开 `play.html` 播放流畅版，在地址末尾加 `#4k` 切换至 4K。

### 本地完善版播放器

在 Windows PowerShell 中从仓库根目录启动本地播放器：

```powershell
. .\location.ps1
python -m http.server 8765 --directory .
```

然后打开 <http://127.0.0.1:8765/playback/play.html>。播放器默认使用 60fps 流畅版，可在右上角切换 4K/24fps 电影版；切换会保留当前播放时间。也可以直接访问 <http://127.0.0.1:8765/playback/play.html#4k> 启动 4K 版。不要直接双击 HTML 文件，否则浏览器可能限制本地视频加载。

[精细 Blender 工程](https://github.com/max201110/yuanmingyuan-jiuzhou-qingyan/releases/download/v1.0.0/palace.blend) 与两版成片均在 [v1.0.0](https://github.com/max201110/yuanmingyuan-jiuzhou-qingyan/releases/tag/v1.0.0) 中，下载校验值见 [SHA256SUMS](SHA256SUMS)。白模 [axis.blend](axis.blend) 和 [环境音轨](audio/ambient.wav) 随源码提供。

## 制作与复现

Blender 负责建模、相机与几何导出。成片使用 ModernGL 和 GLSL 渲染水面反射、阴影、景深和运动模糊，通过 OpenColorIO 应用 AgX。只在 Blender 中打开工程可以检查模型，最终画面由 `scripts/film.py` 生成。

在 Windows PowerShell 下，从仓库根目录执行。制作环境为 Blender 5.3.1、Python 3.13、支持 OpenGL 4.3 的显卡，以及可从命令行运行的 FFmpeg（含 libx264）与 FFprobe。下方路径按本机安装位置调整。重建会覆盖对应的工程、报告和输出视频，建议用独立工作副本。

```powershell
. .\location.ps1
$env:JZ_BLENDER = 'D:\blender\blender.exe'
$env:JZ_OCIO = 'D:\blender\5.3\datafiles\colormanagement\config.ocio'
python -m pip install -r requirements.txt

# 可选：重建相机路径与灰模预演，检查 preview/axis.mp4
python scripts/path.py
.\block.ps1

# 生成精细场景与渲染所需的 surface.bin
.\finish.ps1
# 可选：重新合成 audio/ambient.wav
python scripts/make_audio.py

# 可按需选择其中一个版本
python -X utf8 scripts/film.py --movie --preview60
python -X utf8 scripts/film.py --movie --cinema24
python scripts/delivery_check.py cinema24 preview60
```

若只生成一个版本，验证命令只传对应的版本名。仓库已提供 `path.npy` 和 WAV，可跳过可选步骤。渲染时若根目录已有早期成片 `圆明园·九州清晏.mp4`，会复用其中的 AAC 音轨，否则从 WAV 编码。工程不含逐帧缓存和早期成片。

[灰模轨迹](preview/block-audit.csv) · [精细场景轨迹](preview/final-audit.csv) · [4K 检测记录](playback/cinema24.json) · [流畅版检测记录](playback/preview60.json) · [后湖楼阁对比](review/lake-comparison.jpg)
