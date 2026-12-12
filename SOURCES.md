# 资料与署名

作者为 [Geezer565](https://github.com/Geezer565)。项目使用生成式 AI 协助编写建模与漫游程序。漫游截图来自本项目的三维场景。下列实景照片单独展示，未作为场景贴图。

[华南理工大学校徽](docs/scut.png)取自学校官网的[学校标识](https://www.scut.edu.cn/new/9017/list.htm)页面，保留原图，用于标明游览对象。校徽及预览图中的校徽归华南理工大学所有，不在项目开源许可范围内。云游华园为个人作品，与学校无官方隶属关系。

## 导览图与游览方式

三张导览图按本项目的校园模型绘制，底图所用地图数据来自 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，数据来源与处理见下文各校区说明。图上的点代表漫游取景位置，方向与距离只适用于模型内游览。

设计时查阅了[华工早期虚拟校园研究](https://dhdz.cbpt.cnki.net/portal/journal/portal/client/paper/8706794d79bb08c2294434db7110aaa1)、[2017 年迎新报道](https://news.scut.edu.cn/2017/0907/c59a33501/page.htm)和[2020 年三校区全景游览介绍](https://www.thepaper.cn/newsDetail_forward_8641436)，也参考了 [Pannellum](https://pannellum.org/documentation/examples/tour/) 与 [Marzipano](https://www.marzipano.net/demos.html) 的场景跳转示例。导览沿用本项目的模型、视角与照片，未引入这些项目的程序或图像。

## 校园实景摄影

以下九张实景照片均由 **Tim Wu** 拍摄，来自 Wikimedia Commons。首页、漫游相册及离线版使用原站提供的 960 像素宽缩略图，未另行裁剪或调色。照片遵循 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)，与项目原创截图分开授权。点击作品名可查看原图和拍摄信息。

| 校区 | 画面 | 拍摄年份 | 原作 |
| --- | --- | --- | --- |
| 五山校区 | [十二号楼与日晷](docs/photos/twelve.jpg) | 2019 | [SCUT Building No. 12.jpg](https://commons.wikimedia.org/wiki/File:SCUT_Building_No._12.jpg) |
| 五山校区 | [校训石与励吾楼](docs/photos/mottoname.jpg) | 2020 | [SCUT New Motto Stone.jpg](https://commons.wikimedia.org/wiki/File:SCUT_New_Motto_Stone.jpg) |
| 五山校区 | [西湖金银岛与湖中亭](docs/photos/island.jpg) | 2019 | [SCUT Treasure Island.jpg](https://commons.wikimedia.org/wiki/File:SCUT_Treasure_Island.jpg) |
| 大学城校区 | [正南门校名石](docs/photos/stone.jpg) | 2016 | [SCUT University Town Campus Namestone.jpg](https://commons.wikimedia.org/wiki/File:SCUT_University_Town_Campus_Namestone.jpg) |
| 大学城校区 | [中心广场与图书馆](docs/photos/town0.jpg) | 2022 | [华南理工大学大学城校区中心广场 20220212.jpg](https://commons.wikimedia.org/wiki/File:华南理工大学大学城校区中心广场_20220212.jpg) |
| 大学城校区 | [教学区湖畔的黄昏](docs/photos/town5.jpg) | 2017 | [SCUT Lake at dusk.jpg](https://commons.wikimedia.org/wiki/File:SCUT_Lake_at_dusk.jpg) |
| 广州国际校区 | [南门校名墙](docs/photos/namewall.jpg) | 2022 | [SCUT GZIC South Entrance 20220918-2.jpg](https://commons.wikimedia.org/wiki/File:SCUT_GZIC_South_Entrance_20220918-2.jpg) |
| 广州国际校区 | [从南门望向校园中轴线](docs/photos/gzic0.jpg) | 2022 | [SCUT GZIC South Entrance 20220918-1.jpg](https://commons.wikimedia.org/wiki/File:SCUT_GZIC_South_Entrance_20220918-1.jpg) |
| 广州国际校区 | [建设中的 E3 图书馆](docs/photos/gzic2.jpg) | 2022 | [SCUT GZIC E3 20220227.jpg](https://commons.wikimedia.org/wiki/File:SCUT_GZIC_E3_20220227.jpg) |

## 校名、校训和铭文

- [校名、校训和校徽轮廓](modeling/inscriptions.json)以学校官网的[学校标识](https://www.scut.edu.cn/new/9017/list.htm)为依据。校名石保留手写字的大小与相对位置。相关标识仅用于校园再现，权利归原权利人所有，不适用项目原创内容许可。
- [Liuxingy 拍摄的五山南门碑文](https://commons.wikimedia.org/wiki/File:华南理工大学五山校区南门石碑后文字.jpg)经透视校正、区分墨色和朱印后转成[三维刻字轮廓](modeling/wushan/tablet.json)。该部分改编按 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 提供。小字按照片轮廓表现，没有逐字释读。五山校训石的轮廓与排版参照 [Tim Wu 的照片](https://commons.wikimedia.org/wiki/File:SCUT_New_Motto_Stone.jpg)。
- [大学城校名石](https://xyh.univs.cn/a/xyh_xyh_hnlgdxxszx/240305/1879908.shtml)、[图书馆西塔](https://www.scut.edu.cn/en/741/list.htm)及[广州国际校区校名墙](https://huacheng.gz-cmc.com/pages/2024/06/14/SF12130067bbfd19e1148b4704b38fba.html)参照公开照片。楼名、导向牌和英文部分用 Noto Sans SC 和 Noto Serif SC 近似重排，字体文件未分发。
- [一号楼花坛](https://zfcj.gz.gov.cn/gzcc/bgjy/201803/2d90b5eba74043238fb62c30a68e333f/images/e18d846cb3bb479eb19a14a6c3e1ec0b.jpg)、[学术大讲堂](https://www2.scut.edu.cn/_upload/article/files/db/23/b020b2834af988739455a97173ba/fa61d421-2418-4772-bc7f-d9d521fb3eb2.pdf#page=1)、[国际校区建筑](https://5bur.cscec.com/5bur/oa/zyxw/202212/3607796.html)与[双创中心](https://www.archiposition.com/items/20240715042133)参考公开图像。E3、E5 和体育馆等部分标牌按外观近似复原。

## 五山

- 百步梯上方的楼群参考[设计院的坡顶航拍](https://i.mooool.com/img/2023/11/20.jpg)和[工商管理学院图集](https://cnsba.scut.edu.cn/xyfc/list.htm)。22、23 号楼参考航拍中可见的两排楼翼、连廊和窗列，清清文理楼参考玻璃入口与坡下的遮阳格栅。楼层高度、被树遮住的部分、背面和 24 号楼外观按位置与周边风格估算。照片仅供对照，未打包。

- 校内路网、水岸、建筑和运动场轮廓取自 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，参见[校区范围](https://www.openstreetmap.org/relation/9087908)和[日晷位置](https://www.openstreetmap.org/node/5230415459)。对数据做了筛选、坐标变换、简化与局部调整。[校内数据](modeling/wushan/layout.json)及[周边数据](modeling/wushan/surroundings.json)均遵循 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)。
- [校园平面图](https://sce.scut.edu.cn/_upload/article/files/57/20/4a2dbb74494e81084b7bc6bdb5d4/a1c6b0c9-3367-45f4-9f55-b2a68562e604.pdf)、[校史馆介绍](https://www2.scut.edu.cn/xsg/2017/0421/c10057a164988/page.psp)、[南门广场](https://xxgk.scut.edu.cn/2022/1214/c96a46063/page.htm)、[场馆介绍](https://www2.scut.edu.cn/spe/shfw/list.htm)。
- [南门知新园](https://mooool.com/beautifying-the-campus-a-landscape-improvement-project-at-south-china-university-of-technologys-south-gate-area-and-surrounding-area-by-architecture-design-research-institute-south.html)、[西湖石桥和励吾科技楼参考图](https://www.sohu.com/a/799604504_121124300)。百步梯按四段高差建模，周围山坡、建筑进深和桥拱曲线为估算。
- 林荫道车辆由几何体建模，外形参考 [Red Dot 设计资料](https://www.red-dot.org/project/didi-bike-vm60-70122)。开源版未使用车身品牌图案。

## 大学城与广州国际

- [大学城地图数据](modeling/south/town-map.json)和[广州国际地图数据](modeling/south/gzic-map.json)来自 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。依据[大学城校界](https://www.openstreetmap.org/relation/13970408)和[广州国际校界](https://www.openstreetmap.org/way/775445537)筛选建筑、水岸、道路及运动场轮廓。将经纬度换算成米，以各校区南门和中轴线对齐模型。局部道路与铺装为方便通行做了调整。
- 大学城的[韵湖](https://www.openstreetmap.org/way/307102540)、[博学桥](https://www.openstreetmap.org/way/308238864)和[琴湖](https://www.openstreetmap.org/relation/4100850)参考地图轮廓，并对照校方的[教学楼群与韵湖照片](https://www2.scut.edu.cn/scutnxq/8512/list.htm)和[琴湖周边介绍](https://www2.scut.edu.cn/scutnxq/rhlmyjd/list.htm)。
- 广州国际的[河岸](https://www.openstreetmap.org/way/1165135830)、[西侧步桥](https://www.openstreetmap.org/way/1298775034)和[东侧步桥](https://www.openstreetmap.org/way/1298775035)参考地图。E5 双创中心的玻璃连廊、圆庭和屋顶参考[华工设计院的设计说明与明境建筑摄影的实景照片](https://www.archiposition.com/items/20240715042133)及 [Tim Wu 拍摄的中轴线](https://commons.wikimedia.org/wiki/File:SCUT_GZIC_Central_Axis_Area_20220227.jpg)。这些参考照片不随项目分发。
- 对照[大学城校园图](https://www.gdinsa.org/uploadfile/2022/0526/20220526104016264.pdf)、[大学城图书馆侧面](https://commons.wikimedia.org/wiki/File:华南理工大学大学城校区图书馆2010Side.jpg)和[校方三馆介绍](https://www.lib.scut.edu.cn/bggk/list.htm)制作弧形立面和入口。
- 对照[广州国际校区示意图，第 15 页](https://euro-acad.eu/CMS/tinymce/js/tinymce/plugins/filemanager/source/Dateien/Conference%20Programme.pdf#page=15)、[校方图书馆报道](https://news.scut.edu.cn/2023/1211/c160a48064/page.htm)和[施工方介绍](https://5bur.cscec.com/5bur/oa/dtxw/202104/3309342.html)制作 E3 图书馆、滨水路径和楼群。
- 主跑道采用[世界田联标准场地示意](https://worldathletics.org/download/download?filename=90af96aa-3d93-4e8f-a295-40c0c971c20f.pdf&urlslug=IAAF%2BTrack%2Band%2BField%2BFacilities%2BManual%2B2008%2BEdition%2B-%2BMarking%2BPlan%2B400m%2BStandard%2BTrack)的直道和弯道比例。附属场有缩放。以上均为视觉重建，未经现场测量。

程序版权 © 2026 Geezer565，按 [GPL 3.0](LICENSE) 发布。原创模型及预览图按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 发布。使用任一校区场景时，请同时保留地图数据署名与许可链接。项目与校方及车辆品牌没有隶属或代言关系。

## 五山中山广场

塑像、石座与花坛按公开资料手工建模。像身按约 5.3 米制作，石座尺寸、花坛、树木和广场范围按照片估算，沿原场景中轴放置。人物为固定的混凝土雕塑。下面的照片只用来核对外观，未作为贴图或新相册图片分发。实物原作及照片的权利归各自权利人。

- [华工新闻网《华南理工与孙中山先生》](https://news.scut.edu.cn/2016/1111/c59a33485/page.htm)，核对雕塑的历史、材质和外形。
- [∞屿，2017 年中山像正面](https://commons.wikimedia.org/wiki/File:华南理工大学孙中山先生像（2017）.jpg)，核对林荫、花坛和台阶。
- [Tim Wu，中山像广场全景](https://commons.wikimedia.org/wiki/File:SCUT_Sun_Yat-sen_Statue_Photosphere.jpg)，核对杖、衣襟、回纹和竖排铭文「孫中山先生像」。
- [中山像](https://www.openstreetmap.org/node/3646549738)和[旗杆](https://www.openstreetmap.org/node/3699894980)的位置据 OpenStreetMap 贡献者提供的地图，沿用项目地图署名和许可。
