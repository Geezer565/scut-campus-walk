# 重建与打包

首次发布使用 Windows、Python 3.13、bpy 5.3.1、NumPy 2.5.5 和 Pillow 13.0.0。可直接在 Blender 5.3.1 中打开发布页提供的三个工程。请在单独的 Python 进程中运行建模脚本。脚本会初始化一个空场景，请勿在有未保存工作的 Blender 窗口里执行。

## 重建

除上述依赖，题字需要 mapbox-earcut 2.1.0。路牌和建筑字使用 Noto Sans SC、Noto Serif SC 两款可变字体。默认读取 Windows 字体目录下的 NotoSansSC-VF.ttf 和 NotoSerifSC-VF.ttf。其他系统可分别设置环境变量 SCUT_FONT 和 SCUT_SERIF，指向对应字体文件的绝对路径。学校手写题字和石碑背文采用项目内的轮廓数据，无需单独下载图片。

```sh
python modeling/wushan/make.py
python modeling/south/make.py town
python modeling/south/make.py gzic
python tools/maps.py
python tools/package.py
```

只修改一个校区时，运行该校区的命令和最后两行即可。导览图由已打包的三维场景绘制，保存在 docs/maps。生成的 Blender 文件和离线网页保存在 build。仅修改网页时只需运行最后一行。更改视角后应更新 docs 下对应的 WebP 缩略图，有实景对照的地点还需更新 gallery 下的同名 JPG。打包时会将这九张截图复制到 docs/views。

- 五山从南门中心量起，正 Y 沿中山路。时间线为 24 段连续镜头，另有 24 个地标近景机位。发布的工程不含音轨。
- 大学城与广州国际的 Blender 工程各有 9 个主视角，按帧切换。[大学城地图](south/town-map.json)和[广州国际地图](south/gzic-map.json)都以米为单位，南门为对齐基准，正 Y 指向校内。
- [网页版](https://scut.bbroot.com/)和离线版共 49 个视角，五山 22 个、大学城 13 个、广州国际 14 个，包含地标近景和鸟瞰。
- 三个工程内的「题字近景」集合各有 10、7、7 个相机，可查看校名、校训、路牌和建筑标注。
- 网页端使用按距离简化的树木、近似光影和步行范围。浏览器画面与 Blender 直接渲染会有差异。
- 发布的是可编辑的建模源文件和三校区网页。影片剪辑、参考照片和本地工作文件不属于本项目。

如需再分发，请保留[项目授权和地图署名](../README.md#授权)。
