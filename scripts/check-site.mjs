import { readFileSync, readdirSync } from 'node:fs'
import { join, relative, sep } from 'node:path'

const dist = 'docs/.vitepress/dist'
const site = new URL('https://zhangmumu903-web.github.io/moon-screen-docs/')
const files = new Set(readdirSync(dist, { recursive: true, withFileTypes: true })
  .filter(entry => entry.isFile())
  .map(entry => relative(dist, join(entry.parentPath, entry.name)).split(sep).join('/')))
const pages = new Map()
const errors = new Set()

for (const file of files) {
  if (!file.endsWith('.html')) continue
  const html = readFileSync(join(dist, file), 'utf8')
    .replace(/<!--[\s\S]*?-->|<(script|style)\b[^>]*>[\s\S]*?<\/\1>/gi,
      (tag, type) => type ? tag.slice(0, tag.indexOf('>') + 1) : '')
  const ids = new Set([...html.matchAll(/\sid=["']([^"']+)["']/gi)].map(m => m[1]))
  pages.set(file, { html, ids })
}

for (const file of ['index', 'dev/current', 'dev/project', 'dev/versions', 'dev/branches', 'dev/integration',
  'dev/maintenance', 'dev/validation', 'dev/release',
  'guide/getting-started', 'guide/network', 'guide/system',
  'guide/files', 'reference/faq', 'reference/versions']) {
  if (!pages.get(file + '.html')?.html.trim()) errors.add('缺少或空白页面 ' + file + '.html')
}

for (const [file, { html }] of pages) {
  for (const [, raw] of html.matchAll(/\s(?:href|src)=["']([^"']*)["']/gi)) {
    try {
      const url = new URL(raw.replaceAll('&amp;', '&'), new URL(file, site))
      if (url.origin !== site.origin) continue
      const path = decodeURIComponent(url.pathname)
      if (!path.startsWith(site.pathname)) throw Error('路径不在站点目录内')
      const target = path.slice(site.pathname.length) + (path.endsWith('/') ? 'index.html' : '')
      if (!files.has(target)) throw Error('目标文件不存在')
      const anchor = decodeURIComponent(url.hash.slice(1))
      if (anchor && pages.has(target) && !pages.get(target).ids.has(anchor)) {
        throw Error('找不到页内锚点')
      }
    } catch (error) {
      errors.add(file + ' → ' + raw + ' · ' + error.message)
    }
  }
}

if (errors.size) {
  console.error([...errors].join('\n'))
  process.exitCode = 1
} else {
  console.log('站内链接、资源与锚点检查通过，共检查 ' + pages.size + ' 个 HTML 文件。')
}
