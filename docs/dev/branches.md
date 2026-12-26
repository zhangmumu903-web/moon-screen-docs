# 分支与提交索引 · 2026-12-26 快照

查找最新分支头，请看[自动同步的分支列表](./current#branches)。

本页保留 2026 年 12 月 26 日产品仓库的 **9 条远端分支**及其提交关系。维护网站时使用[独立文档仓库](./release#docs)。

## 主线 {#main}

`main` · `a08bac2` · v1.2.25

该提交包含发布联动目标、变量兼容和正式构建的模拟模式限制。回查这一版的正式构建行为时，从 `a08bac2` 开始。它与当时功能分支的共同基线为 `17495d0`。

## 功能线与版本目录 {#feature}

`feat/moon-screen-version-catalog` · `3e97375` · v1.2.30

截至 `3e97375`，局域网配对、Z 监控整合、设备登记、版本选择和累计工时均已进入功能线。与 `a08bac2` 比较，功能线独有 20 个提交，主线独有 4 个提交。数量包含合并和文档提交。

| 开发任务 | 从哪里开始 |
| --- | --- |
| 找工时显示回归 | 对比 `bbd5c58` 与 `bd2462f`，核对[校正值和原始值](./maintenance#hours) |
| 找版本选择改动 | 查 `75484cd`，再核对后续用例对版本号的固定预期 |
| 接续型号或热床界面 | 以 `3e97375` 和指定的[本地补丁](./versions#patches)构成完整输入 |
| 合入主线改动 | 查看[五个冲突文件](./integration#product)，同时复核发布工作流 |

## 局域网配对分支 {#lan}

`codex/moon-screen-20261221-ce35e6db` · `83754ec` · v1.2.23

这是局域网访问码最初的开发提交。它已经是 `3e97375` 的祖先，后者还包含 19 个后续提交。回查最初的配对实现可使用此分支，基于功能线继续时可直接复用已有改动。

## 部署分支与 PR #1 {#deploy}

`feat/bundle-moon-receive-and-clean-restart` · `daa0bc7` · PR #1

2026 年 12 月 26 日核对时，PR #1 处于开启状态，目标为 `main`，分支头为 `daa0bc7`。该分支从 `da72c93` 分出，聚焦收件服务、安装脚本、重启复核与中间件打包。该提交中的应用版本字段仍有占位值。查部署改动时按提交和 PR 追溯。

- 相对主线，它独有 4 个提交，主线独有 19 个。
- 相对功能线，它独有 4 个提交，功能线独有 35 个。
- 两个目标的合并结果不同，详见[部署分支合入检查](./integration#deploy)。

## 已被主线包含的历史分支 {#historical}

下列分支头都能从 `a08bac2` 追溯到。最后一列为主线相对该分支多出的可达提交数。

| 分支 | 提交 | 主线多出 |
| --- | --- | ---: |
| `12.12更新` | `07260eb` | 13 |
| `12.11版本` | `7231ab4` | 18 |
| `剩余时间测试` | `d206bd1` | 132 |
| `feat/factory-mode` | `35b6510` | 173 |
| `feat/transfer-progress` | `6ef30bc` | 179 |

## 如何识别本地工作区 {#local}

采样时，本地分支 `codex/107-model-131` 的 HEAD 指向 `3e97375`，工作区的版本定义为 v1.2.32。单独检出 `3e97375` 会得到 v1.2.30，恢复 v1.2.32 还需核对[补丁来源](./versions#patches)。

```sh
git status --short --branch --untracked-files=all
git log -1 --format="%h %cs %s"
git branch -vv
git worktree list
```

`git diff` 默认只列出已跟踪文件的未暂存差异。做交接时另看 `git diff --cached` 和 `git ls-files --others --exclude-standard`，避免遗漏新增的型号目录与回归用例。

## 复核远端与祖先关系 {#compare}

在产品仓库先核对远端和本地跟踪引用。第一行查询远端分支头，第二行查看本地缓存。

```sh
git ls-remote --heads origin
git branch --remotes --verbose
```

若两者不一致，在独立副本中用 `git fetch --no-tags origin` 更新跟踪引用。复现当日结果时使用以下固定提交。比较最新分支时，把前两行的短号替换为分支列表中对应的提交。

```sh
git merge-base a08bac2 3e97375
git rev-list --left-right --count a08bac2...3e97375
git merge-base --is-ancestor 83754ec 3e97375
```

上述两个固定提交的共同基线以 `17495d0` 开头，左右计数为 `4 20`。最后一条退出码为 0 表示存在祖先关系，1 表示不存在，其他退出码需先排查引用或历史是否完整。
