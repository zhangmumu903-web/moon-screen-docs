# 版本交接与文档发布

Moon Screen 产品和本站各自维护 Git 历史。产品版本随软件代码和构建产物记录，文档以站点提交和 Pages 部署记录追溯。

## 核验软件版本 {#build}

1. 记录当前分支、完整提交号、工作区状态和构建环境。用[分支索引](./branches)确认目标分支。
2. 核对 `version.dart` 中的版本、构建号和日期，再查 `pubspec.yaml`、`CHANGELOG.md` 和相关回归断言。
3. 对照产物中的 `version.json`、OEM 返回值和设置页中的「软件版本」。若一项不同，回到[版本排查](./maintenance#version)追溯打包输入。
4. 记录本次构建的摘要和对应标签。附注标签需要解析到实际提交，参阅[标签索引](./versions#tags)。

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

| 发生变化 | 同步维护 |
| --- | --- |
| 分支新增、合并或删除 | [分支索引](./branches)、首页分支数量和对比结果 |
| 版本、标签或补丁变化 | [版本记录](./versions)、首页版本节点、来源说明与日期 |
| 主线、功能线或部署线前进 | 重算左右独有提交数与[文本合并预检](./integration#reproduce) |
| SDK 或测试约束变化 | [模块表](./maintenance)和[离线验证](./validation) |

首页显示人工核对日期。文档构建只读取文档仓内的数据，产品分支更新后需同步维护相应条目。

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
