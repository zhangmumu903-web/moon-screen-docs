---
editLink: false
---

# 远端分支与版本动态

数据更新于 **2026-12-26 18:34**（北京时间）。共 **9** 条远端分支、**5** 个版本标签。

这份数据来自[云端采集记录](https://github.com/zhangmumu903-web/moon-screen-docs/actions/runs/51935353877)。计划每 10 分钟检查一次。分支和版本未变时，页面保留上次更新日期。

第一次使用可先看[负责人怎么管项目](./project)。需要核对本地补丁时，查看[历史版本记录](./versions#patches)。

## 最近一次变化 {#changes}

- 分支 codex/moon-screen-20261221-ce35e6db 从 v1.2.23 · 83754ec 更新至 v1.2.33 · 31b72a2

## 远端分支 {#branches}

比较基准为 `main`。领先表示该分支独有的提交，落后表示默认分支独有的提交。

| 分支与短提交号 | 版本与构建号 | 领先 / 落后 |
| --- | --- | --- |
| `main` · `a08bac2` | v1.2.25 · 20261225 | 0 / 0 |
| `feat/moon-screen-version-catalog` · `3e97375` | v1.2.30 · 20261230 | 20 / 4 |
| `feat/bundle-moon-receive-and-clean-restart` · `daa0bc7` | 未标注 | 4 / 19 |
| `12.11版本` · `7231ab4` | 未标注 | 0 / 18 |
| `12.12更新` · `07260eb` | v1.2.15 · 20261214 | 0 / 13 |
| `codex/moon-screen-20261221-ce35e6db` · `31b72a2` | v1.2.33 · 20261234 | 2 / 4 |
| `feat/factory-mode` · `35b6510` | 未标注 | 0 / 173 |
| `feat/transfer-progress` · `6ef30bc` | 未标注 | 0 / 179 |
| `剩余时间测试` · `d206bd1` | 未标注 | 0 / 132 |

版本优先取自版本定义，缺少定义时尝试读取包版本。只有默认占位版本的旧分支标为「未标注」。

## 版本标签 {#versions}

标签对应的提交与同号开发分支可以不同。附注标签已解析到提交。

| 标签 | 提交 | 触屏版本 |
| --- | --- | --- |
| `v1.2.25` | `a08bac2` | v1.2.25 |
| `v1.2.23` | `fc2d108` | v1.2.23 |
| `v1.2.22` | `17495d0` | v1.2.22 |
| `v1.2.21` | `29e3a00` | v1.2.21 |
| `v1.2.20` | `d9a85f6` | v1.2.20 |

## 主要分支对比 {#compare}

下表统计 Git 对两侧提交模拟合并时出现文本冲突的文件数。合并后的功能行为仍要经过[离线验证](./validation)。

### main 与 feat/moon-screen-version-catalog

共同基线 `17495d0`，左侧独有 4 个提交，右侧独有 20 个提交。预检发现 **5** 个文件冲突。

### main 与 feat/bundle-moon-receive-and-clean-restart

共同基线 `da72c93`，左侧独有 19 个提交，右侧独有 4 个提交。预检发现 **0** 个文件冲突。

### feat/moon-screen-version-catalog 与 feat/bundle-moon-receive-and-clean-restart

共同基线 `da72c93`，左侧独有 35 个提交，右侧独有 4 个提交。预检发现 **1** 个文件冲突。

[查看历史冲突处理示例](./integration) · [了解文档同步方式](./release#snapshot)
