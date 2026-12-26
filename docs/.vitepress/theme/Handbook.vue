<script setup lang="ts">
import { computed, ref } from 'vue'
import { withBase } from 'vitepress'
import snapshot from '../snapshot.json'

const featureName = 'feat/moon-screen-version-catalog'
const deployName = 'feat/bundle-moon-receive-and-clean-restart'
const main = snapshot.branches.find(branch => branch.name === 'main')
  ?? snapshot.branches.find(branch => branch.name === snapshot.defaultBranch)
const feature = snapshot.branches.find(branch => branch.name === featureName)
const primary = [
  { key: 'main', label: main && main.name !== 'main' ? '默认分支' : '主线', branch: main },
  { key: 'feature', label: '功能线', branch: feature }
]

const updatedAt = Date.parse(snapshot.updatedAt)
const capture = 'captureRun' in snapshot ? String(snapshot.captureRun) : ''
const runLink = /^\d+$/.test(capture)
  ? 'https://github.com/zhangmumu903-web/moon-screen-docs/actions/runs/' + capture : ''
const updated = Number.isFinite(updatedAt)
  ? new Intl.DateTimeFormat('sv-SE', {
      timeZone: 'Asia/Shanghai', year: 'numeric', month: '2-digit', day: '2-digit',
      hour: '2-digit', minute: '2-digit', hourCycle: 'h23'
    }).format(updatedAt)
  : ''
const branchLabel = (name: string) => {
  if (name === 'main') return '主线'
  if (name === featureName) return '功能线'
  if (name === deployName) return '部署线'
  return name
}
const versionLabel = (version: string | null) => version ? 'v' + version : '版本未标注'
const refs = [
  ...snapshot.branches.map(branch => ({ ...branch, id: 'branch:' + branch.name })),
  ...snapshot.tags.map(tag => ({ ...tag, id: 'tag:' + tag.name }))
]
const refId = ref(main ? 'branch:' + main.name : refs[0]?.id ?? '')
const selection = computed(() => refs.find(entry => entry.id === refId.value))

const nodes = [
  {
    key: 'root', lane: '共同基线', version: '1.2.22', source: '17495d0',
    detail: '主线和功能线在这里分开。之后的三个版本号出现重复，追溯时要一起核对分支和提交。',
    path: 'versions.html#overlap'
  },
  {
    key: 'main', lane: '主线', version: '1.2.25', source: 'a08bac2',
    detail: 'main 对应 v1.2.25 标签。相对功能线独有 4 个提交，覆盖发布联动和正式构建的模拟模式限制。',
    path: 'branches.html#main'
  },
  {
    key: 'lan', lane: '局域网配对', version: '1.2.23', source: '83754ec',
    detail: '引入局域网访问码。功能线已经包含这一提交，之后又增加了 19 个提交。',
    path: 'branches.html#lan'
  },
  {
    key: 'feature', lane: '功能分支', version: '1.2.30', source: '3e97375',
    detail: '功能分支包含局域网配对、四路 Z 监控、版本选择和工时修复。功能提交是 bd2462f，后续提交更新了交接文档。',
    path: 'versions.html#feature'
  },
  {
    key: 'model', lane: '型号联动', version: '1.2.31', source: '本地补丁',
    detail: '基于 3e97375 引入 15 款标准型号及设备名称设置。这个版本和 v1.2.32 各自从同一个提交恢复。',
    path: 'versions.html#patches'
  },
  {
    key: 'bed', lane: '热床与型号', version: '1.2.32', source: '本地补丁',
    detail: '基于 3e97375 更新热床升降图标与暂停限制，设备命名改由客户端绑定处理。还原时只应用这一份补丁。',
    path: 'versions.html#patches'
  }
]
const selected = ref('feature')
const active = computed(() => nodes.find(node => node.key === selected.value)!)

const resources = [
  ['模块定位', '按故障现象查找源码与回归用例', 'maintenance'],
  ['离线验证', '配置模拟环境并核对版本一致性', 'validation'],
  ['合并处理', '逐项检查冲突文件及保留逻辑', 'integration'],
  ['版本交接', '记录来源、更新快照与发布文档', 'release']
]
const dev = (path: string) => withBase('/dev/' + path)
</script>

<template>
  <main class="overview">
    <header class="page-head">
      <h1>Moon Screen 研发文档</h1>
      <div class="snapshot">
        <span v-if="updated">数据更新于 <time :datetime="snapshot.updatedAt">{{ updated }}</time> 北京时间</span>
        <a v-if="runLink" :href="runLink" target="_blank" rel="noopener noreferrer">本次云端采集 ↗</a>
      </div>
    </header>

    <a class="project-intro" :href="dev('project.html')">
      <strong>负责人怎么管项目？</strong>
      <span>用热床升降图标走一遍从提需求到交付的过程 →</span>
    </a>

    <section class="tree live-dashboard" aria-labelledby="sync-title">
      <div class="sync-head">
        <h2 id="sync-title">远端版本</h2>
        <nav aria-label="远端数据">
          <a class="branch-count" :href="dev('current.html#branches')">{{ snapshot.branches.length }} 条分支</a>
          <a class="tag-count" :href="dev('current.html#versions')">{{ snapshot.tags.length }} 个标签</a>
          <a class="sync-log" href="https://github.com/zhangmumu903-web/moon-screen-docs/actions/workflows/sync.yml" target="_blank" rel="noopener noreferrer">自动同步记录 ↗</a>
        </nav>
      </div>
      <div class="current-lines">
        <article v-for="item in primary" :key="item.key" :class="'current-' + item.key">
          <h3>{{ item.label }}</h3>
          <template v-if="item.branch">
            <div class="current-tip">
              <strong>{{ versionLabel(item.branch.version) }}</strong>
              <code>{{ item.branch.sha }}</code>
            </div>
            <p>{{ item.branch.name }}</p>
          </template>
          <p v-else class="no-line">远端暂无此分支</p>
        </article>
      </div>
      <div class="latest-change">
        <h3>本次变化</h3>
        <p>{{ snapshot.changes[0] || '已记录远端分支和版本标签。' }}</p>
        <a :href="dev('current.html#changes')">{{ snapshot.changes.length > 1 ? '全部 ' + snapshot.changes.length + ' 项' : '查看详情' }} →</a>
      </div>
    </section>

    <section v-if="refs.length" class="ref-lookup" aria-label="查找分支或版本">
      <label for="ref-select">分支与标签查询</label>
      <div class="select-wrap">
        <select id="ref-select" v-model="refId" aria-controls="ref-detail">
          <optgroup v-if="snapshot.branches.length" label="远端分支">
            <option v-for="branch in snapshot.branches" :key="branch.name" :value="'branch:' + branch.name">{{ branch.name }}{{ branch.version ? ' · v' + branch.version : '' }}</option>
          </optgroup>
          <optgroup v-if="snapshot.tags.length" label="版本标签">
            <option v-for="tag in snapshot.tags" :key="tag.name" :value="'tag:' + tag.name">{{ tag.name }} · {{ tag.sha }}</option>
          </optgroup>
        </select>
      </div>
      <div id="ref-detail" class="ref-detail" aria-live="polite">
        <template v-if="selection">
          <span>{{ versionLabel(selection.version) }}</span>
          <code>{{ selection.sha }}</code>
          <span v-if="'build' in selection && selection.build">构建 {{ selection.build }}</span>
          <span v-if="'date' in selection && selection.date">{{ selection.date }}</span>
          <a :href="dev('current.html#' + ('ahead' in selection ? 'branches' : 'versions'))">详情 →</a>
        </template>
      </div>
    </section>

    <section class="compare" aria-labelledby="compare-title">
      <div class="section-title">
        <h2 id="compare-title">分支对比</h2>
        <a :href="dev('current.html#branches')">全部 {{ snapshot.branches.length }} 条远端分支<span aria-hidden="true"> →</span></a>
      </div>
      <div v-if="snapshot.comparisons.length" class="pairs">
        <div class="pair columns" aria-hidden="true">
          <span>对比分支</span><span>共同基线</span><span>左侧独有提交</span><span>右侧独有提交</span><span>文本合并预检</span>
        </div>
        <a v-for="pair in snapshot.comparisons" :key="pair.left + ' ' + pair.right" class="pair data-row"
          :title="pair.left + ' ↔ ' + pair.right" :href="dev('current.html#compare')">
          <span class="pair-name">{{ branchLabel(pair.left) }}<span class="versus">↔</span>{{ branchLabel(pair.right) }}</span>
          <span class="base-sha"><span class="measure">基线 </span>{{ pair.base ?? '—' }}</span>
          <span class="count"><span class="measure">左侧独有 </span>{{ pair.a ?? '—' }}</span>
          <span class="count"><span class="measure">右侧独有 </span>{{ pair.b ?? '—' }}</span>
          <span class="state" :class="{ clean: pair.conflicts === 0, unknown: pair.conflicts == null }">
            {{ pair.conflicts == null ? '暂无结果' : pair.conflicts === 0 ? '无文本冲突' : pair.conflicts + ' 个文件冲突' }}
          </span>
          <span aria-hidden="true" class="chevron">›</span>
        </a>
      </div>
      <p v-else>本次快照暂无可比较的分支。</p>
    </section>

    <details class="archive">
      <summary>2026.12.26 历史版本关系</summary>
      <section class="tree" aria-labelledby="tree-title">
        <div class="tree-head">
          <h2 id="tree-title">版本关系</h2>
          <div class="legend"><span>Git 提交</span><span>本地补丁</span></div>
        </div>
        <div class="canvas">
          <div class="wire fork"></div>
          <div class="wire history"></div>
          <div class="wire patches"></div>
          <button v-for="node in nodes" :key="node.key" type="button"
            class="node" :class="node.key" :aria-pressed="selected === node.key"
            @click="selected = node.key" aria-controls="release-detail">
            <span class="lane">{{ node.lane }}</span>
            <strong>v{{ node.version }}</strong>
            <span class="hash">{{ node.source }}</span>
          </button>
        </div>
        <div id="release-detail" class="tree-detail" aria-live="polite">
          <span class="picked">v{{ active.version }}</span>
          <p>{{ active.detail }}</p>
          <a :href="dev(active.path)">查看记录<span aria-hidden="true"> →</span></a>
        </div>
      </section>
    </details>

    <section class="field-guide" aria-labelledby="maint-title">
      <h2 id="maint-title">维护指南</h2>
      <div class="resources">
        <a v-for="[title, detail, page] in resources" :key="page" :href="dev(page + '.html')">
          <h3>{{ title }}<span aria-hidden="true"> →</span></h3>
          <p>{{ detail }}</p>
        </a>
      </div>
    </section>
    <footer>
      <a :href="dev('versions.html#overlap')">同号版本怎么区分？</a>
      <a :href="withBase('/guide/getting-started.html')">触屏操作手册 →</a>
    </footer>
  </main>
</template>
