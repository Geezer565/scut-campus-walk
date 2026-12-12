# 重建与打包

首次发布使用 Windows、Python 3.13、bpy 5.3.1、NumPy 2.5.5 和 Pillow 13.0.0。可直接在 Blender 5.3.1 中打开发布页提供的三个工程。请在单独的 Python 进程中运行建模脚本。脚本会初始化一个空场景，请勿在有未保存工作的 Blender 窗口里执行。

## 重建

在仓库根目录安装对应的 Python 包。中文标注默认读取 Windows 的 NotoSansSC-VF.ttf。其他系统请把环境变量 SCUT_FONT 设为本地中文字体文件的绝对路径。可将 SCUT_BRUSH 设为 [Ma Shan Zheng](https://github.com/google/fonts/tree/main/ofl/mashanzheng) 的绝对路径，用于五山南门石刻。留空时沿用正文字体。字体文件没有打包进项目。

```sh
python modeling/wushan/make.py
python modeling/south/make.py town
python modeling/south/make.py gzic
python tools/package.py
```

只修改一个校区时，运行该校区的命令和最后的打包命令即可。命令会更新 docs 里对应的模型文件及描述，生成的 Blender 文件和离线网页保存在 build。仅修改网页时只需运行最后一行。更改视角后应以新视角截图更新 docs 下对应的 WebP 缩略图。

- 五山从南门中心量起，正 Y 沿中山路。时间线为 24 段连续镜头，另有 24 个地标近景机位。发布的工程不含音轨。
- 大学城与广州国际各有 9 个独立视角，按帧切换。场景以米为单位，局部坐标服务于漫游，没有实测定位精度。
- 网页端使用按距离简化的树木、近似光影和步行范围。浏览器画面与 Blender 直接渲染会有差异。
- 发布的是可编辑的建模源文件和三校区网页。影片剪辑、参考照片和本地工作文件不属于本项目。

如需再分发，请保留[项目授权和地图署名](../README.md#授权)。
