# Moon Screen 研发文档

[研发概览](https://zhangmumu903-web.github.io/moon-screen-docs/) · [项目管理演示](https://zhangmumu903-web.github.io/moon-screen-docs/dev/project.html) · [分支与版本动态](docs/dev/current.md) · [部署记录](https://github.com/zhangmumu903-web/moon-screen-docs/actions/workflows/pages.yml)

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

首页和 [current.md](docs/dev/current.md) 来自同一份 [snapshot.json](docs/.vitepress/snapshot.json)。[历史版本](docs/dev/versions.md)、[分支沿革](docs/dev/branches.md) 和 [冲突说明](docs/dev/integration.md) 保留人工核对日期。负责人、客户与设备资料、本地目录、验收记录、补丁和产品源码不进入公开站点。分支名和版本名会公开，创建时请避免使用敏感信息。

维护者可以使用具备产品仓库读取权限的现有 Git 登录，在文档仓库根目录运行以下命令。建议使用 Python 3.11 以上及近期版本的 Git。脚本以临时裸仓库计算差异，不执行产品代码。

```sh
python -I -B scripts/collect.py --source https://github.com/zhangmumu903-web/moon-screen.git
python -I -B scripts/render.py
python -I -B scripts/render.py --check
python -B scripts/test_collect.py -v
npm test
git diff -- docs/.vitepress/snapshot.json docs/dev/current.md
```

远端未变时复用原快照。更新采集算法后可加 `--force` 重算。有异常时检查分支名、读取权限和版本格式。只提交审查过的文档文件。

### 定时检查与发布

[同步工作流](.github/workflows/sync.yml) 默认关闭采集。未启用时，手动运行只会用临时测试仓库模拟分支、版本和标签变化。查看[同步记录](https://github.com/zhangmumu903-web/moon-screen-docs/actions/workflows/sync.yml)，区分离线演示、跳过和实际采集。

1. 经产品仓库所有者同意后，给产品仓库单独添加只读部署密钥。密钥可以读取整个仓库，应严格保护文档主分支及工作流修改权限。
2. 在文档仓库创建 `moon-screen-source` 环境，只允许 `main` 分支访问。将专用私钥保存为该环境的 `MOON_SCREEN_DEPLOY_KEY`。密钥不得写入文件提交、工作流日志或仓库变量。
3. 将文档仓库的 Actions 变量 `MOON_SYNC_ENABLED` 设为 `true`，手动运行一次同步并检查结果。计划任务每十分钟检查，实际执行可能延后。
4. 变更时机器人只提交快照和动态页，随后发送 `moon-screen-revisions` 事件启动站点构建。无变化时检查当前文档提交是否已部署。失败时查看同步与 Pages 两份日志。
5. 暂停时将变量设为 `false`。永久停用还应从产品仓库撤销专用部署密钥，移除环境中的对应密钥。

## GitHub Pages

[工作流](.github/workflows/pages.yml) 对发往文档 `main` 的拉取请求执行构建和站内检查。主分支推送、同步事件或从主分支手动触发后，部署步骤上传静态站点。发布使用 GitHub 内置授权。文档构建只读取当前文档仓库。

部署参考 [VitePress 站点部署](https://vitepress.dev/zh/guide/deploy) 和 [GitHub Pages 自定义工作流](https://docs.github.com/zh/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)。
