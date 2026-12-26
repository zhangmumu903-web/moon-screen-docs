import { defineConfig } from 'vitepress'

const base = '/moon-screen-docs/'
const repo = 'https://github.com/zhangmumu903-web/moon-screen-docs'
const guide = [
  { text: '触屏快速入门', link: '/guide/getting-started' },
  { text: '网络与局域网访问码', link: '/guide/network' },
  { text: '打印文件与历史', link: '/guide/files' },
  { text: '设备信息与软件版本', link: '/guide/system' }
]
const reference = [
  { text: '常见问题', link: '/reference/faq' },
  { text: '版本与功能对照', link: '/reference/versions' }
]

export default defineConfig({
  base,
  lang: 'zh-CN',
  title: 'Moon Screen',
  description: 'Moon Screen 3D 打印机触屏使用手册。了解设备状态、网络连接、打印文件和软件版本。',
  cleanUrls: false,
  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: base + 'moon.svg' }],
    ['meta', { name: 'theme-color', content: '#127460' }]
  ],
  markdown: {
    container: { tipLabel: '提示', warningLabel: '注意', infoLabel: '说明', dangerLabel: '警告', detailsLabel: '展开阅读' }
  },
  themeConfig: {
    logo: '/moon.svg',
    nav: [
      { text: '使用指南', link: guide[0].link, activeMatch: '^/guide/' },
      ...reference
    ],
    sidebar: [
      { text: '使用指南', items: guide },
      { text: '查阅', items: reference }
    ],
    outline: { level: [2, 3], label: '本页目录' },
    socialLinks: [{ icon: 'github', link: repo, ariaLabel: '在 GitHub 查看文档仓库' }],
    editLink: { pattern: repo + '/edit/main/docs/:path', text: '在 GitHub 上改进此页' },
    docFooter: { prev: '上一篇', next: '下一篇' },
    darkModeSwitchLabel: '切换主题',
    lightModeSwitchTitle: '切换到浅色模式',
    darkModeSwitchTitle: '切换到深色模式',
    sidebarMenuLabel: '文档目录',
    returnToTopLabel: '返回顶部',
    skipToContentLabel: '跳到正文',
    notFound: {
      title: '没有找到这一页',
      quote: '链接可能已经变更。请从手册首页选择主题，或搜索屏幕上的提示语。',
      linkText: '回到手册首页', linkLabel: '返回首页'
    },
    search: {
      provider: 'local',
      options: {
        disableQueryPersistence: true,
        miniSearch: {
          options: {
            // Index adjacent Chinese characters for exact phrase searches inside long labels.
            tokenize: (value: string) => (value.match(/[\u3400-\u9fff]+|[a-z0-9]+/gi) || []).flatMap(part =>
              /^[\u3400-\u9fff]/.test(part) && part.length > 1
                ? [...part].slice(1).map((_, i) => part.slice(i, i + 2))
                : [part])
          },
          searchOptions: { fuzzy: false, prefix: true, combineWith: 'AND' }
        },
        translations: {
          button: { buttonText: '搜索手册', buttonAriaLabel: '搜索手册' },
          modal: {
            displayDetails: '显示详细内容', resetButtonTitle: '清空搜索', backButtonTitle: '关闭搜索',
            noResultsText: '没有找到相关内容',
            footer: { selectText: '选择', navigateText: '切换', closeText: '关闭',
              selectKeyAriaLabel: '回车', navigateUpKeyAriaLabel: '向上',
              navigateDownKeyAriaLabel: '向下', closeKeyAriaLabel: '退出' }
          }
        }
      }
    }
  }
})
