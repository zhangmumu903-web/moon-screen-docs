<script setup lang="ts">
import { computed, ref } from 'vue'
import { withBase } from 'vitepress'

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

const comparisons = [
  { left: '主线', right: '功能线', base: '17495d0', a: 4, b: 20, conflicts: 5, id: 'product' },
  { left: '主线', right: '部署线', base: 'da72c93', a: 19, b: 4, conflicts: 0, id: 'deploy' },
  { left: '功能线', right: '部署线', base: 'da72c93', a: 35, b: 4, conflicts: 1, id: 'monitor' }
]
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
      <span class="snapshot">数据截至 <time datetime="2026-12-26">2026.12.26</time></span>
    </header>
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

    <section class="compare" aria-labelledby="compare-title">
      <div class="section-title">
        <h2 id="compare-title">分支对比</h2>
        <a :href="dev('branches.html')">全部 9 条远端分支<span aria-hidden="true"> →</span></a>
      </div>
      <div class="pairs">
        <div class="pair columns" aria-hidden="true">
          <span>对比分支</span><span>共同基线</span><span>左侧独有提交</span><span>右侧独有提交</span><span>文本合并预检</span>
        </div>
        <a v-for="pair in comparisons" :key="pair.id" class="pair data-row"
          :href="dev('integration.html#' + pair.id)">
          <span class="pair-name">{{ pair.left }}<span class="versus">↔</span>{{ pair.right }}</span>
          <span class="base-sha"><span class="measure">基线 </span>{{ pair.base }}</span>
          <span class="count"><span class="measure">{{ pair.left }}独有 </span>{{ pair.a }}</span>
          <span class="count"><span class="measure">{{ pair.right }}独有 </span>{{ pair.b }}</span>
          <span class="state" :class="{ clean: !pair.conflicts }">
            {{ pair.conflicts ? pair.conflicts + ' 个文件冲突' : '无文本冲突' }}
          </span>
          <span aria-hidden="true" class="chevron">›</span>
        </a>
      </div>
    </section>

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
