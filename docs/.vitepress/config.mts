import { defineConfig } from 'vitepress'

const base = '/moon-screen-docs/'
const repo = 'https://github.com/zhangmumu903-web/moon-screen-docs'
const history = [
  { text: '远端分支与版本动态', link: '/dev/current' },
  { text: '负责人怎么管项目', link: '/dev/project' },
  { text: '版本沿革与同号差异', link: '/dev/versions' },
  { text: '分支与提交索引', link: '/dev/branches' },
  { text: '合并冲突与处理', link: '/dev/integration' }
]
const maintenance = [
  { text: '模块定位与故障排查', link: '/dev/maintenance' },
  { text: '离线验证与合并检查', link: '/dev/validation' },
  { text: '版本交接与文档发布', link: '/dev/release' }
]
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
  title: 'Moon Screen 研发文档',
  description: '查询 Moon Screen 触屏程序的版本来源、分支关系、合并冲突、代码维护和验证方法。',
  cleanUrls: false,
  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: base + 'moon.svg' }],
    ['meta', { name: 'theme-color', content: '#2454d3' }]
  ],
  markdown: {
    container: { tipLabel: '提示', warningLabel: '注意', infoLabel: '说明', dangerLabel: '警告', detailsLabel: '展开阅读' }
  },
  themeConfig: {
    logo: '/moon.svg',
    siteTitle: 'Moon Screen',
    nav: [
      { text: '概览', link: '/', activeMatch: '^/index.md$' },
      { text: '分支与版本', link: '/dev/current' },
      { text: '项目怎么管', link: '/dev/project' },
      { text: '研发维护', items: [...history.slice(2), ...maintenance], activeMatch: '^/dev/(maintenance|validation|integration|release|versions|branches)' },
      { text: '触屏手册', items: [...guide, ...reference], activeMatch: '^/(guide|reference)/' }
    ],
    sidebar: [
      { text: '版本与分支', items: history },
      { text: '研发维护', items: maintenance },
      { text: '附录 · 触屏手册', collapsed: true, items: [...guide, ...reference] }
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
      quote: '可搜索版本号、分支名称或模块名称，也可从研发概览重新进入。',
      linkText: '回到研发概览', linkLabel: '返回首页'
    },
    search: {
      provider: 'local',
      options: {
        disableQueryPersistence: true,
        miniSearch: {
          options: {
            // Keep semantic versions intact, with or without a leading v.
            tokenize: (value: string) => {
              const parts = value.match(/[\u3400-\u9fff]+|v?\d+\.\d+\.\d+|[a-z0-9]+/gi) || []
              return parts.flatMap(part => {
                if (/^v?\d+\.\d+\.\d+$/i.test(part)) return [part.replace(/^v/i, '')]
                if (!/^[\u3400-\u9fff]/.test(part) || part.length === 1) return [part]
                return [...part].slice(1).map((_, i) => part.slice(i, i + 2))
              })
            }
          },
          searchOptions: { fuzzy: false, prefix: true, combineWith: 'AND' }
        },
        translations: {
          button: { buttonText: '搜索研发文档', buttonAriaLabel: '搜索研发文档' },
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
