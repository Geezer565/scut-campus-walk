# 华园漫步 · SCUT Campus Walk

[从五山出发](https://geezer565.github.io/scut-campus-walk/#wushan)　·　[去大学城](https://geezer565.github.io/scut-campus-walk/#town)　·　[去广州国际](https://geezer565.github.io/scut-campus-walk/#gzic)　·　[下载离线版和 Blender 工程](https://github.com/Geezer565/scut-campus-walk/releases/latest)

沿中山路走进五山，在大学城人工湖边看水，再去广州国际校区走一段红砖拱廊。三个校区可以互相传送，共有 34 个可选视角。个人制作的华南理工大学室外漫游，非学校官方项目。

[![从五山校区南门进入华园](gallery/gate.jpg)](https://geezer565.github.io/scut-campus-walk/#wushan)

| 五山 · 湖中亭 | 大学城 · 中心广场 | 广州国际 · 礼仪广场 |
| --- | --- | --- |
| [![湖中亭](gallery/island.jpg)](https://geezer565.github.io/scut-campus-walk/#wushan) | [![弧形图书馆](gallery/town0.jpg)](https://geezer565.github.io/scut-campus-walk/#town) | [![E3 图书馆](gallery/gzic0.jpg)](https://geezer565.github.io/scut-campus-walk/#gzic) |

## 怎么逛

- 选上方校区名或按 **1、2、3** 传送，点底部图片直达地标。按 **R** 回到当前校区的起点。
- 拖动画面转向，用 **WASD** 或方向键走路，按住 **Shift** 快走。手机左侧摇杆移动，右侧滑动转向。
- 选「鸟瞰」升空，用滚轮、**E / Q** 或加减按钮调整高度。选「步行」回到地面。
- 离线参观只需下载发布页中的 **scut-campus-walk.html**，用支持 WebGL 2 的新版浏览器打开。无需安装 Blender。

## 从哪里开始

| 校区 | 推荐路线 | 可编辑模型 |
| --- | --- | --- |
| 五山 | 南门 → 林荫道 → 一号楼 → 百步梯 → 日晷台 → 十二号楼。西湖边可走上金银岛石拱桥 | [wushan.blend](https://github.com/Geezer565/scut-campus-walk/releases/latest/download/wushan.blend) |
| 大学城 | 正南门 → 中心广场 → 图书馆。A1 教学楼附近的步桥通往人工湖木台 | [town.blend](https://github.com/Geezer565/scut-campus-walk/releases/latest/download/town.blend) |
| 广州国际 | 礼仪广场 → E3 图书馆 → 曲水步桥 → 双创中心 | [gzic.blend](https://github.com/Geezer565/scut-campus-walk/releases/latest/download/gzic.blend) |

五山依据公开地图轮廓和照片制作。大学城、广州国际以校园示意图和地标照片为主。部分楼高、道路、桥梁、景观及远处楼群按画面估算，普通校舍有重复设计，室内和地形有简化。适合游览和二次创作，不能用于测量或导航。

## 参与改进

[网页](docs/)可直接修改。若发现比例、位置或通行问题，欢迎在 [Issues](https://github.com/Geezer565/scut-campus-walk/issues) 留下校区、最近的地标、观察方向和可公开的参考资料。请避免上传含个人信息或无权分享的照片。

本地预览可在项目根目录运行 `python -m http.server 8000 --bind 127.0.0.1 --directory docs`，然后打开 [本地漫游页](http://127.0.0.1:8000/)。[重建与打包说明](modeling/README.md)介绍如何修改模型。

## 授权

- 原创程序使用 [GPL-3.0-only](LICENSE)。原创模型、网页中的原创几何和预览图使用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，署名为 [Geezer565 / 华园漫步](https://github.com/Geezer565/scut-campus-walk)，修改后请说明改动。
- 五山地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)。整理后的 [layout.json](modeling/wushan/layout.json) 和 [surroundings.json](modeling/wushan/surroundings.json) 按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。
- 校名、商标、第三方建筑设计、字体和参考资料的权利归各自权利人。上述原创内容授权不包含这些权利。详见[来源与署名](SOURCES.md)。

An unofficial, explorable 3D recreation of the Wushan, University Town and Guangzhou International campuses of South China University of Technology. [Walk online](https://geezer565.github.io/scut-campus-walk/) or [download the editable scenes](https://github.com/Geezer565/scut-campus-walk/releases/latest).
