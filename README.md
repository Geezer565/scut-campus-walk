<h1 align="center"><img src="docs/scut.png" width="52" height="52" alt="华南理工大学校徽" align="absmiddle"> 云游华园</h1>

<p align="center"><strong>SCUT Campus Walk</strong> · 华南理工大学三校区自由漫游 · 学生作品，非官方项目</p>

<p align="center">
  <a href="https://geezer565.github.io/scut-campus-walk/#wushan"><strong>从五山出发</strong></a>　·　
  <a href="https://geezer565.github.io/scut-campus-walk/#town"><strong>去大学城</strong></a>　·　
  <a href="https://geezer565.github.io/scut-campus-walk/#gzic"><strong>去广州国际</strong></a>
</p>

[![点击进入云游华园，画面为五山南门](docs/preview.jpg)](https://geezer565.github.io/scut-campus-walk/#wushan)

在浏览器里步行或鸟瞰，随时切换校区。共 **44 个视角**，电脑和手机都能逛，无需安装 Blender。点网页右上角的「Blender」，可直接下载各校区的最新模型。

**[下载离线漫游（约 71 MB）](https://github.com/Geezer565/scut-campus-walk/releases/latest/download/scut-campus-walk.html)**　·　[下载三个 Blender 工程](https://github.com/Geezer565/scut-campus-walk/releases/latest)　·　[查看建模方法](modeling/README.md)

## 选一处风景出发

点图片直达画面中的地点。在网页版选择底部的地标后，复制网址，就能邀请朋友从同一个地方开始逛。

| [五山校区](https://geezer565.github.io/scut-campus-walk/#wushan) | [大学城校区](https://geezer565.github.io/scut-campus-walk/#town) | [广州国际校区](https://geezer565.github.io/scut-campus-walk/#gzic) |
| :---: | :---: | :---: |
| [![南门题字](gallery/wstone.jpg)](https://geezer565.github.io/scut-campus-walk/#wushan/wstone)<br>南门题字 | [![正南门校名石](gallery/stone.jpg)](https://geezer565.github.io/scut-campus-walk/#town/stone)<br>正南门校名石 | [![中英文校名墙](gallery/namewall.jpg)](https://geezer565.github.io/scut-campus-walk/#gzic/namewall)<br>中英文校名墙 |
| [![百步梯](gallery/steps.jpg)](https://geezer565.github.io/scut-campus-walk/#wushan/steps)<br>百步梯 | [![中心广场](gallery/town0.jpg)](https://geezer565.github.io/scut-campus-walk/#town)<br>中心广场 | [![礼仪广场](gallery/gzic0.jpg)](https://geezer565.github.io/scut-campus-walk/#gzic)<br>礼仪广场 |
| [![湖中亭](gallery/island.jpg)](https://geezer565.github.io/scut-campus-walk/#wushan/island)<br>湖中亭 | [![人工湖木台](gallery/town5.jpg)](https://geezer565.github.io/scut-campus-walk/#town/town5)<br>人工湖木台 | [![红砖拱廊](gallery/gzic3.jpg)](https://geezer565.github.io/scut-campus-walk/#gzic/gzic3)<br>红砖拱廊 |

## 怎么逛

- 选上方校区名或按 **1、2、3** 传送，点底部图片直达地标。按 **R** 回到当前校区的起点。
- 拖动画面转向，用 **WASD** 或方向键走路，按住 **Shift** 快走。手机左侧摇杆移动，右侧滑动转向。
- 选「鸟瞰」升空，用滚轮、**E / Q** 或加减按钮调整高度。选「步行」回到地面。
- 离线版下载后用支持 WebGL 2 的新版浏览器打开 **scut-campus-walk.html**，即可在三个校区间传送。

## 推荐路线与模型下载

| 校区 | 推荐路线 | 可编辑模型 |
| --- | --- | --- |
| 五山 | 南门 → 林荫道 → 一号楼 → 百步梯 → 日晷台 → 十二号楼。西湖边可走上金银岛石拱桥 | [wushan.blend](https://github.com/Geezer565/scut-campus-walk/releases/latest/download/wushan.blend) |
| 大学城 | 正南门 → 中心广场 → 图书馆。A1 教学楼附近的步桥通往人工湖木台 | [town.blend](https://github.com/Geezer565/scut-campus-walk/releases/latest/download/town.blend) |
| 广州国际 | 礼仪广场 → E3 图书馆 → 曲水步桥 → 双创中心 | [gzic.blend](https://github.com/Geezer565/scut-campus-walk/releases/latest/download/gzic.blend) |

五山依据公开地图轮廓和照片制作。大学城、广州国际以校园示意图和地标照片为主。部分楼高、道路、桥梁、景观及远处楼群按画面估算，普通校舍有重复设计，室内和地形有简化。适合游览和二次创作，不能用于测量或导航。

## 参与改进

如果发现楼高不对、树木穿墙或走不通的路，请在 [Issues](https://github.com/Geezer565/scut-campus-walk/issues) 贴上最近的地标链接，写下你面朝哪里、看到了什么。请避免上传含个人信息或无权分享的照片。

[网页文件](docs/)可以直接修改。在项目根目录运行 `python -m http.server 8000 --bind 127.0.0.1 --directory docs`，然后打开 [本地漫游页](http://127.0.0.1:8000/)。[重建与打包说明](modeling/README.md)介绍如何修改模型。

## 授权

- 原创程序使用 [GPL-3.0-only](LICENSE)。原创模型、网页中的原创几何和预览图使用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，署名为 [Geezer565 / 云游华园](https://github.com/Geezer565/scut-campus-walk)，修改后请说明改动。
- 五山地图数据 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)。整理后的 [layout.json](modeling/wushan/layout.json) 和 [surroundings.json](modeling/wushan/surroundings.json) 按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。
- [Liuxingy 拍摄的五山南门碑文](https://commons.wikimedia.org/wiki/File:华南理工大学五山校区南门石碑后文字.jpg)经透视校正、区分墨色和朱印后转成[三维刻字轮廓](modeling/wushan/tablet.json)。该部分改编按 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 提供。
- [华南理工大学校徽](https://www.scut.edu.cn/new/9017/list.htm)、校名、商标、第三方建筑设计、字体和参考资料的权利归各自权利人。上述原创内容授权不包含这些权利。详见[来源与署名](SOURCES.md)。

An unofficial, explorable 3D recreation of the Wushan, University Town and Guangzhou International campuses of South China University of Technology. [Walk online](https://geezer565.github.io/scut-campus-walk/) or [download the editable scenes](https://github.com/Geezer565/scut-campus-walk/releases/latest).
