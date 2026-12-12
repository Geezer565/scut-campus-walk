# 一起补全华园

## 记得某处的样子

先在[已有反馈](https://github.com/Geezer565/scut-campus-walk/issues)里搜地名。有人提过，可以直接回复补充。没找到就[报一处地标](https://github.com/Geezer565/scut-campus-walk/issues/new?template=landmark.yml)。只凭记忆也能提，记不准的地方说一声就好。

在漫游页点一下最近的地标，复制网址，再写明站在哪里、朝哪边看。比如「从[五山一号楼](https://geezer565.github.io/scut-campus-walk/#wushan/hall)往楼门看，想核对孙中山像和旗杆的相对位置」。沿路走动后，网址仍指向刚选的地标。

照片可选。请注明大致拍摄时间和方向，只上传自己拍摄或获准公开的照片，先遮住人脸、车牌和学号等信息。别人的照片可以只贴原网页链接。若同意项目使用照片本身，请说明可用范围和署名方式。

## 想自己改一处

1. 在反馈下面说一声准备改哪里，方便其他人接着补。也可以直接提交修改。
2. 在 GitHub 上点 **Fork**，把自己的副本下载到本地，从最新版 `main` 新建分支。一次改一处，尽量保留其他人的修改。
3. 修改下表对应的文件。建模环境和各校区命令见[重建说明](modeling/README.md)。建模脚本会清空当前场景，请在单独的 Python 进程里运行。

| 想改的地方 | 从哪里找 |
| --- | --- |
| 五山一号楼和楼前广场 | [楼体](modeling/wushan/mainhall.py)、[林荫道与校训](modeling/wushan/avenue.py)、[中山广场](modeling/wushan/zhongshan_garden.py)、[中山像](modeling/wushan/zhongshan.py)、[场景装配](modeling/wushan/make.py) |
| 大学城、广州国际 | [两个校区的建模文件](modeling/south/make.py)中的 `town()` 和 `international()` |
| 漫游视角与行走 | [网页漫游](docs/walk.js) |

以五山为例，在仓库根目录依次运行以下命令。只改网页交互时可以跳过第一行。

```sh
python modeling/wushan/make.py
python tools/package.py
python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

打开[本地一号楼](http://127.0.0.1:8000/#wushan/hall)，从正面和侧面各看一次，走过附近的路，看看有没有遮挡或穿过模型。用同一视角截取修改前后的画面。

## 提交修改

把改过的源文件提交到自己的分支，向原项目的 `main` 发起 **Pull Request（PR）**。写清位置、改动和参考依据，把对比图贴在 PR 里。生成的 `.blend`、`.bin`、`docs/geometry.js`、`docs/town.js`、`docs/gzic.js` 和离线网页留在本地，便于维护者合并后统一生成。

引入他人素材时，请先确认允许修改和公开分发，在[来源记录](SOURCES.md)写明作者、原链接和授权条件。原创贡献沿用[项目授权](README.md#授权)。如果只会在 Blender 里改模型，先在反馈中贴效果图，说明改了哪些物件，方便大家一起把改动写回源文件。
