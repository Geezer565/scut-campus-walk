# 云游华园贡献指南

## 反馈问题（Issue）

先[搜索已有问题](https://github.com/Geezer565/scut-campus-walk/issues)，重复问题请在原帖补充。

- [地标补充与纠错](https://github.com/Geezer565/scut-campus-walk/issues/new?template=landmark.yml)　注明校区、位置、朝向及实景差异。可附最近的地标链接，并标明估算或存疑之处。
- [网页故障](https://github.com/Geezer565/scut-campus-walk/issues/new)　注明设备、浏览器、复现步骤、预期结果和实际表现。

直接用 Blender 修改模型的贡献者，可在 Issue 中说明改动并附前后对比图。

## 提交修改（Pull Request）

1. Fork 本仓库，从最新的 `main` 创建分支。每个 PR 聚焦一项改动。
2. 修改对应文件并在本地验证。模型改动请参阅[重建说明](modeling/README.md)。
3. 向本仓库的 `main` 提交 PR，说明改动、依据和验证结果。如有相关 Issue，请附编号。

**源码入口**　[五山校区](modeling/wushan/) · [大学城与广州国际校区](modeling/south/make.py) · [漫游网页](docs/)

> 建模脚本会清空当前场景，请在独立进程中运行。

### 提交前检查（按需）

- [ ] 模型改动已检查遮挡和通行情况，并附同一视角的前后截图。
- [ ] 仅提交相关源文件。生成的模型、场景数据和离线包由维护者统一更新。
- [ ] 第三方素材已确认允许修改和公开分发，并在[资料与署名](SOURCES.md)中注明作者、原始链接及许可。

## 照片与授权

请仅上传本人拍摄或获准公开的照片，注明拍摄时间和方向，遮挡人脸、车牌和学号。无公开授权时，请提供原网页链接。若允许项目使用照片，请注明使用范围和署名方式。

原创贡献遵循[项目授权](README.md#授权)。
