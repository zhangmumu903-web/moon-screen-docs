<script setup lang="ts">
import { withBase } from 'vitepress'

const topics = [
  { path: 'getting-started', title: '认识触屏', detail: '找到常用菜单，读懂首页的状态提示。', color: '#0b7966', bg: '#def5eb',
    icon: 'M3 11 12 3l9 8M5 10v10h5v-6h4v6h5V10' },
  { path: 'network', title: '网络连接', detail: '连接 Wi-Fi，查找 IP 地址和局域网访问码。', color: '#315eb2', bg: '#e7eeff',
    icon: 'M2 8Q12 0 22 8M5.5 12Q12 6.5 18.5 12M9 16Q12 13.5 15 16M11.8 19.5h.4' },
  { path: 'files', title: '打印文件', detail: '导入 U 盘文件，查看传输进度与打印历史。', color: '#a55b14', bg: '#fff1d9',
    icon: 'M3 18V6Q3 4 5 4h5l2 3h7q2 0 2 2v9q0 2-2 2H5q-2 0-2-2Zm0-8h18' },
  { path: 'system', title: '设备与系统', detail: '核对设备型号、累计打印时间和触屏版本。', color: '#784cbb', bg: '#f0eaff',
    icon: 'M5 4h14q2 0 2 2v9q0 2-2 2H5q-2 0-2-2V6q0-2 2-2ZM8 21h8M12 17v4M7 8h3M7 12h8' }
]
const popular = [
  ['在哪里查看局域网访问码？', 'guide/network.html'],
  ['发送成功，为什么找不到文件？', 'reference/faq.html#received'],
  ['如何确认触屏软件版本？', 'guide/system.html']
]
</script>

<template>
  <main class="handbook">
    <section class="intro">
      <div class="copy">
        <span class="eyebrow"><span></span> 3D 打印机触屏手册</span>
        <h1>Moon Screen</h1>
        <p>从接入网络到查看打印进度，<br />跟着屏幕上的菜单，一步步操作。</p>
        <div class="actions">
          <a class="start" :href="withBase('/guide/getting-started.html')">快速入门
            <svg viewBox="0 0 24 24"><path d="M4 12h16m-7-7 7 7-7 7"/></svg>
          </a>
          <a class="faq" :href="withBase('/reference/faq.html')">常见问题</a>
        </div>
      </div>
      <div class="hardware" aria-hidden="true">
        <div class="raster"></div>
        <svg viewBox="0 0 560 360" fill="none" class="display">
          <defs>
            <linearGradient id="case" x2="0.95" y2="1">
              <stop stop-color="#536575"/><stop offset=".46" stop-color="#202c3a"/><stop offset="1" stop-color="#0d1523"/>
            </linearGradient>
            <linearGradient id="panel" x1="0" y1="0" x2="1" y2="1">
              <stop stop-color="#243445"/><stop offset="1" stop-color="#151e2a"/>
            </linearGradient>
            <linearGradient id="filament" x1=".2" y1="0" x2="1" y2=".9">
              <stop stop-color="#a3ffdd"/><stop offset="1" stop-color="#19bda0"/>
            </linearGradient>
            <pattern id="layers" width="3" height="4" patternUnits="userSpaceOnUse">
              <path d="M0 1H3" stroke="#dbfff6" stroke-opacity=".34"/>
            </pattern>
          </defs>
          <g transform="matrix(.97 -.07 .15 .96 25 49)">
            <rect x="15" y="13" width="457" height="274" rx="27" fill="#0c1b29"/>
            <rect x="14" y="9" width="457" height="274" rx="27" fill="#334455"/>
            <rect x="12" y="3" width="457" height="274" rx="27" stroke="#637785" stroke-width="1.5" fill="url(#case)"/>
            <rect x="23" y="14" width="435" height="252" rx="18" fill="#080f1c"/>
            <rect x="31" y="22" width="419" height="236" rx="12" fill="url(#panel)"/>
            <g stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke="#93a6b7">
              <rect x="41" y="35" width="35" height="36" rx="10" stroke="none" fill="#184c48"/>
              <path d="M49 52l9-8 9 8m-16-1v10h5v-6h4v6h5V51" stroke="#6cf0c3"/>
              <path d="M49 94h6l3 3h9v12H49zM49 100h17M58 138v20m-10-10h20m-13-7 3-3 3 3m-6 14 3 3 3-3m-10-10-3 3 3 3m14-6 3 3-3 3"/>
              <circle cx="58" cy="196" r="8"/><circle cx="58" cy="196" r="2.4"/>
              <path d="M58 185v3m0 16v3m-11-11h3m16 0h3"/>
              <path d="M86 34v210" stroke="#364959" stroke-width="1"/>
            </g>
            <g font-family="system-ui, sans-serif" fill="#ebf4fc">
              <text x="103" y="54" font-size="15" font-weight="650">Moon Screen</text>
              <path d="M384 45q8-7 16 0m-13 3q5-4 10 0m-5 4h.2" stroke="#acbfcf" stroke-linecap="round" stroke-width="2"/>
              <text x="407" y="52" font-size="12">14:20</text>
              <rect x="102" y="72" width="179" height="165" rx="12" fill="#304253"/>
              <path d="M116 188l75-37 76 37-76 38Z" fill="#203446" stroke="#638496" stroke-width="1.2"/>
              <g stroke="#516f84" stroke-width=".8">
                <path v-for="n in 5" :key="n" :d="'M'+(116+n*12.5)+' '+(188-n*6.15)+'l75 38M'+(266-n*12.5)+' '+(188-n*6.15)+'l-75 38'"/>
              </g>
              <path d="M142 138l49-24 50 24v45l-50 24-49-24Z" fill="url(#filament)"/>
              <path d="M191 162l50-24v45l-50 24Z" fill="#11917e"/>
              <path d="M142 138l49 24v45l-49-24Z" fill="#41d7ac"/>
              <path d="M142 138l49 24 50-24v45l-50 24-49-24Z" fill="url(#layers)"/>
              <path fill-rule="evenodd" d="M142 138l49-24 50 24-50 24Zm21 0 28 13 28-13-28-14Z" fill="#95fbd5"/>
              <path d="M163 138l28-14 28 14-28 13Z" fill="#087f72"/>
              <path d="M191 124v27l28-13Z" fill="#25b493"/>
              <path d="M165 72h52v23h-52Z" fill="#638096"/>
              <path d="M176 95h30v10l-12 9h-6l-12-9Z" fill="#d1dfe9"/>
              <path d="M188 114h6v6h-6Z" fill="#ffc370"/>
              <circle cx="307" cy="87" r="4" fill="#71edc1"/>
              <text x="319" y="92" font-size="13" fill="#8cefc9">打印中</text>
              <text x="301" y="145" font-weight="650" font-size="47">68<tspan font-size="24"> %</tspan></text>
              <rect x="303" y="163" width="127" height="7" rx="3.5" fill="#3e5160"/>
              <rect x="303" y="163" width="86" height="7" rx="3.5" fill="#6ee9be"/>
              <text x="303" y="199" font-size="12" fill="#9eb3c3">剩余时间</text>
              <text x="303" y="223" font-size="18" font-weight="600">01:24:36</text>
            </g>
          </g>
        </svg>
      </div>
    </section>
    <section aria-labelledby="topics">
      <div class="section-header">
        <h2 id="topics">按主题查阅</h2>
        <a :href="withBase('/reference/versions.html')">版本与功能对照
          <svg viewBox="0 0 24 24"><path d="M4 12h16m-7-7 7 7-7 7"/></svg>
        </a>
      </div>
      <div class="grid">
        <a v-for="topic in topics" :key="topic.path" class="topic" :href="withBase('/guide/' + topic.path + '.html')">
          <span class="icon" :style="{ backgroundColor: topic.bg, color: topic.color }">
            <svg viewBox="0 0 24 24"><path :d="topic.icon"/></svg>
          </span>
          <h3>{{ topic.title }}</h3>
          <p>{{ topic.detail }}</p>
        </a>
      </div>
    </section>
    <section class="questions">
      <h2>常用查询</h2>
      <div>
        <a v-for="[question, url] in popular" :key="url" :href="withBase('/' + url)">
          {{ question }}<svg viewBox="0 0 24 24"><path d="m9 5 7 7-7 7"/></svg>
        </a>
      </div>
    </section>
  </main>
</template>
