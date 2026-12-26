# 版本交接与文档发布

Moon Screen 产品和本站各自维护 Git 历史。产品版本随软件代码和构建产物记录，文档以站点提交和 Pages 部署记录追溯。

## 核验软件版本 {#build}

1. 记录当前分支、完整提交号、工作区状态和构建环境。用[远端分支表](./current#branches)确认目标分支。
2. 核对 `version.dart` 中的版本、构建号和日期，再查 `pubspec.yaml`、`CHANGELOG.md` 和相关回归断言。
3. 对照产物中的 `version.json`、OEM 返回值和设置页中的「软件版本」。若一项不同，回到[版本排查](./maintenance#version)追溯打包输入。
4. 记录本次构建的摘要和对应标签。附注标签需要解析到实际提交，参阅[版本标签](./current#versions)。

主线的产品发布工作流由版本标签或手动运行触发。审阅工作流时确认输入标签与软件版本一致，核对分析、测试、ARM64 打包和下游联动各步骤的独立结果。

## 交接需要哪些信息 {#handoff}

以下模板用于团队内部记录。公开更新时提取版本、分支、短提交号和可公开的功能变化。

```text
变更目的与适用版本
来源分支、基线、候选提交
新增、修改、删除的文件
未提交的改动及其恢复依据
依赖版本、操作系统、复现步骤
静态分析、通过数、失败数、跳过数和原因
验证范围、待复核项
交付物摘要、回退基线
本地、远端及备份状态
```

### 如何交接未提交的改动

检查暂存区、工作树和未跟踪项。保留补丁适用的准确基线和文件清单。在独立干净副本先做 `git apply --check`，再逐项比对恢复后的文件内容。只对已有工作区做反向应用检查，无法确认补丁之外还有哪些新增文件。

两份补丁若使用同一个基线，应分别从该基线恢复，再比较两份结果。参见 [v1.2.31 和 v1.2.32 的关系](./versions#patches)。

## 如何更新研发快照 {#snapshot}

首页和[版本动态](./current)共用一份快照。日期表示最近一次收录变化的时间。要确认是否正在检查，请查看[同步记录](https://github.com/zhangmumu903-web/moon-screen-docs/actions/workflows/sync.yml)中的采集任务。跳过或离线演示都表示这次没有访问产品仓库。

启用云端同步后，GitHub Actions 计划每十分钟检查一次，执行时间可能延后。检测到变化后，程序重新计算分支、版本标签、短提交号、提交差距和主要分支的文本冲突数，更新文档并触发 Pages 构建。检查期间发生新推送时，保留原快照，下一轮重新采集。

研发在推送前检查分支命名，避免将客户信息、地址和设备编号写入分支或版本号。本地补丁、任务负责人、验收结论和设备安装情况由团队单独跟进。维护人员按需补写[历史版本说明](./versions)、[模块表](./maintenance)和[离线验证](./validation)。

同步未启用时，维护人员可使用已有只读访问权限，按[仓库说明](https://github.com/zhangmumu903-web/moon-screen-docs#更新分支资料)手动生成并审查公开快照。

## 发布文档站 {#docs}

在 [moon-screen-docs](https://github.com/zhangmumu903-web/moon-screen-docs) 仓库根目录使用 Node.js 24。首次检出后安装锁定依赖，再运行本地预览。

```sh
npm ci --ignore-scripts
npm run docs:dev
```

修改 Markdown、导航或首页后运行以下检查。预览地址需带 `/moon-screen-docs/` 前缀。

```sh
npm test
npm run docs:preview
```

- 发往文档 `main` 的拉取请求执行构建和站内检查。
- 合入文档 `main` 后，GitHub Actions 将构建产物发布到 Pages。核对工作流对应的提交、构建结果和部署结果。
- 打开[线上首页](https://zhangmumu903-web.github.io/moon-screen-docs/)，验证节点选择、分支跳转和关键词搜索。构建失败时从 [Actions 记录](https://github.com/zhangmumu903-web/moon-screen-docs/actions/workflows/pages.yml) 查看失败步骤。
- 若需回退网站，在文档仓提交还原改动，按相同流程重新部署。回退后重新核对来源提交和在线页面。
