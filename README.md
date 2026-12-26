# Moon Screen 研发文档

[研发概览](https://zhangmumu903-web.github.io/moon-screen-docs/) · [版本沿革](docs/dev/versions.md) · [分支索引](docs/dev/branches.md) · [部署记录](https://github.com/zhangmumu903-web/moon-screen-docs/actions/workflows/pages.yml)

本仓库维护 Moon Screen 的研发文档和触屏操作附录。网站使用 VitePress，文档主分支为 `main`。产品分支与版本关系按核对日期记录，页面上的日期指向数据快照。

## 从哪里开始

| 需要确认 | 入口 |
| --- | --- |
| 同一版本号为什么有不同改动，补丁基线如何选择 | [版本沿革与同号差异](docs/dev/versions.md) |
| 某项功能在哪个分支，主线是否包含它 | [分支与提交索引](docs/dev/branches.md) |
| 合并冲突如何复现，哪些逻辑要保留 | [合并冲突与处理](docs/dev/integration.md) |
| 工时、收件或设备身份异常从哪里查 | [模块定位与故障排查](docs/dev/maintenance.md) |
| 模拟环境、版本号与回归用例如何检查 | [离线验证与合并检查](docs/dev/validation.md) |
| 研发快照怎样维护，文档怎样发布 | [版本交接与文档发布](docs/dev/release.md) |

触屏使用资料保留在 [guide](docs/guide/) 和 [reference](docs/reference/) 目录，原有页面地址可直接访问。

## 本地运行

推荐使用 Node.js 24 和 npm，在文档仓库根目录运行以下命令。

```sh
npm ci --ignore-scripts
npm run docs:dev
```

运行 `npm test` 构建静态页面并校验站内链接、资源和锚点，运行 `npm run docs:preview` 查看生产构建。访问路径包含 `/moon-screen-docs/`。VitePress 1.6.4 的构建依赖已固定为 Vite 6.4.6，升级时请复查覆盖项、锁文件与搜索功能。

## 更新分支资料

1. 用产品仓库的新鲜引用核对分支头、共同基线、左右独有提交数和标签指向。试合并使用独立副本，注明核对日期。
2. 同步修改 [版本记录](docs/dev/versions.md)、[分支索引](docs/dev/branches.md)、[冲突说明](docs/dev/integration.md) 和 [首页数据](docs/.vitepress/theme/Handbook.vue)。检查本地补丁与已推送提交的标识。
3. 公开内容仅使用可公开的版本、分支名、短提交号、功能关系和维护方法。内部目录、设备信息、验收记录、补丁与产品源码保存在内部资料中。
4. 新页面加入 [站点目录](docs/.vitepress/config.mts) 与 [必需页面清单](scripts/check-site.mjs)。对外引用的标题使用固定锚点。用版本号、短提交号、完整分支名和中文关键词检查搜索。

## GitHub Pages

[工作流](.github/workflows/pages.yml) 对发往文档 `main` 的拉取请求执行构建和站内检查。主分支推送或从主分支手动触发后，部署步骤上传静态站点。发布使用 GitHub 内置授权。文档构建只读取当前文档仓库。

部署参考 [VitePress 站点部署](https://vitepress.dev/zh/guide/deploy) 和 [GitHub Pages 自定义工作流](https://docs.github.com/zh/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)。
