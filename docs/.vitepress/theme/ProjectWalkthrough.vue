<script setup lang="ts">
import { ref } from 'vue'

const stages = [
  {
    stage: '提需求', owner: '你来定要求', title: '操作员看不懂 Z＋、Z－',
    evidence: '你希望操作员一看图标，就知道热床会往哪个方向走。',
    decision: '交给一位研发同事。要求上箭头代表热床上升，下箭头代表热床下降，暂停时原来的限制要保留。',
    state: '待开发'
  },
  {
    stage: '改代码', owner: '研发同事', title: '同事说「我改好了」',
    evidence: '他发来一张新图标的截图。你还需要知道，换一台电脑能不能用同一份代码打出安装包。',
    decision: '请他把代码交到私有仓库，在任务卡写明版本号、代码短号和安装包。你可以在版本动态里核对短号。',
    state: '开发中'
  },
  {
    stage: '验收', owner: '测试同事', title: '图标改对了，能给客户装吗？',
    evidence: '假设图标已确认，热床实际运动方向和暂停限制还没验。',
    decision: '先不发。任务留在「待验收」，请测试同事核对同一份安装包，补齐这两项结果。',
    state: '待验收'
  },
  {
    stage: '决定发布', owner: '你来拍板', title: '验收通过，先给谁用？',
    evidence: '假设测试同事已确认图标、运动方向和暂停限制都符合要求，研发也准备好了回退用的旧版本。',
    decision: '你可以只批准一款机型小批试用。把机型、批次和批准的版本记下来，等交付确认后再关掉任务。',
    state: '待批准'
  }
]
const index = ref(0)
</script>

<template>
  <div class="walkthrough">
    <div class="walk-title">示例任务 · 热床升降图标</div>
    <div class="steps" role="group" aria-label="选择任务阶段">
      <button v-for="(stage, i) in stages" :key="stage.stage" :aria-pressed="index === i"
        type="button" @click="index = i">{{ stage.stage }}</button>
    </div>
    <div class="task" aria-live="polite">
      <div class="who">{{ stages[index].owner }} · {{ stages[index].state }}</div>
      <strong>{{ stages[index].title }}</strong>
      <p>{{ stages[index].evidence }}</p>
      <p class="decision">{{ stages[index].decision }}</p>
    </div>
    <div class="foot">
      <span>{{ index + 1 }} / {{ stages.length }} · 流程演示</span>
      <button type="button" class="next-stage" @click="index = (index + 1) % stages.length">
        {{ index === stages.length - 1 ? '回到第一步' : '下一步 · ' + stages[index + 1].stage }} →
      </button>
    </div>
  </div>
</template>

<style scoped>
.walkthrough { margin: 24px 0; padding: 22px; border: 1px solid var(--vp-c-divider); border-radius: 16px; }
.walk-title { font-weight: 650; font-size: 19px; }
.steps { display: grid; grid-template-columns: repeat(4,1fr); gap: 4px; padding: 4px; background: var(--vp-c-bg-alt); border-radius: 9px; margin: 18px 0; }
.steps button { font-size: 14px; padding: 7px 0; border-radius: 7px; color: var(--vp-c-text-2); }
.steps button[aria-pressed=true] { background: var(--vp-c-brand-3); color: white; }
.task strong { font-size: 18px; }
.who { color: var(--vp-c-brand-1); font-size: 14px; margin-bottom: 5px; }
.task p { font-size: 15px; margin: 10px 0; line-height: 1.75; }
.decision { background: var(--vp-c-brand-soft); border-radius: 10px; padding: 12px 15px; }
.foot { display: flex; justify-content: space-between; color: var(--vp-c-text-2); align-items: center; font-size: 13px; padding-top: 5px; }
.foot button { font-weight: 600; color: var(--vp-c-brand-1); padding: 6px 0; }
@media (max-width: 580px) {
  .walkthrough { padding: 14px; }
  .steps button { font-size: 12px; }
  .walk-title { font-size: 17px; }
}
</style>
