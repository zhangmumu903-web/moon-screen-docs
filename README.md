# Moon Screen 中文使用手册

[阅读在线手册](https://zhangmumu903-web.github.io/moon-screen-docs/) · [查看构建和发布记录](https://github.com/zhangmumu903-web/moon-screen-docs/actions/workflows/pages.yml)

这是面向 3D 打印机用户的独立 VitePress 文档站。使用指南覆盖触屏首页、网络配对、文件管理和系统信息。站内搜索在浏览器中完成。

## 维护文档

- [快速入门](docs/guide/getting-started.md)、[网络连接](docs/guide/network.md)、[打印文件](docs/guide/files.md)、[设备信息](docs/guide/system.md)
- [常见问题](docs/reference/faq.md)、[版本与功能对照](docs/reference/versions.md)
- [站点配置与目录](docs/.vitepress/config.mts)、[首页](docs/.vitepress/theme/Handbook.vue)、[主题样式](docs/.vitepress/theme/style.css)

建议使用 Node.js 24 和 npm。首次检出后在仓库根目录执行以下命令。

```sh
npm ci --ignore-scripts
npm run docs:dev
```

提交前运行 `npm test` 构建静态页面，检查站内链接、资源和锚点。用 `npm run docs:preview` 查看构建结果，浏览器路径应包含 `/moon-screen-docs/`。依赖锁文件随仓库维护。VitePress 1.6.4 的默认 Vite 依赖已覆盖为 6.4.6，升级 VitePress 时请复查此项并测试构建和搜索。

## 新增页面

1. 在 `docs/guide` 或 `docs/reference` 下新增 Markdown。一级标题写读者要完成的事，二级标题使用屏幕上的菜单和提示语。
2. 在站点配置中加入导航链接。跨页链接用相对路径，例如 `[网络连接](./network)`。被多处引用的标题可加固定锚点，例如 `{#received}`。
3. 核对适用机型、版本和可选功能。请勿提交内部测试材料、产品源代码、账号、访问码、序列号或真实客户数据。
4. 本地检查通过后提交拉取请求。涉及导航变动时，检查手机视图和中文关键词搜索。

## 自动发布

[GitHub Actions 工作流](.github/workflows/pages.yml) 对发往 `main` 的拉取请求执行构建和站内检查。推送到 `main` 后，构建通过的静态目录 `docs/.vitepress/dist` 会发布到 GitHub Pages。也可以在 Actions 页选择主分支手动运行。部署使用 GitHub 内置授权，工作流无需个人令牌。

若要撤回一次文档更新，提交对应的还原变更，合入主分支后重新发布。修改仓库名或站点路径时，同步更新站点配置、检查脚本与本页网址。

部署参考 [VitePress 站点部署](https://vitepress.dev/zh/guide/deploy) 和 [GitHub Pages 自定义工作流](https://docs.github.com/zh/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)。
