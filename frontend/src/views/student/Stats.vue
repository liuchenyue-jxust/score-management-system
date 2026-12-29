<template>
  <div class="page-container">
    <el-row :gutter="16">
      <el-col :xs="12" :sm="6" v-for="card in cards" :key="card.key">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-icon" :style="{ background: card.bg, color: card.color }">
            <el-icon><component :is="card.icon" /></el-icon>
          </div>
          <div>
            <div class="stat-label">{{ card.label }}</div>
            <div class="stat-value">{{ stats[card.key] ?? '—' }}</div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-card style="margin-top: 16px">
      <template #header>个人信息</template>
      <el-descriptions :column="2" border>
        <el-descriptions-item label="学号">{{ stats.studentNo }}</el-descriptions-item>
        <el-descriptions-item label="姓名">{{ stats.realName }}</el-descriptions-item>
        <el-descriptions-item label="专业">{{ stats.majorName }}</el-descriptions-item>
        <el-descriptions-item label="班级">{{ stats.className }}</el-descriptions-item>
      </el-descriptions>
    </el-card>

    <el-card style="margin-top: 16px" header="各门课总评成绩">
      <div class="bar-list">
        <div class="bar-row" v-for="s in myScores" :key="s.courseId">
          <span class="bar-name" :title="s.courseName">{{ s.courseName }}</span>
          <div class="bar-track">
            <div
              class="bar-fill"
              :style="{ width: (s.totalScore ?? 0) + '%', background: scoreColor[s.grade] || '#3b6ef6' }"
            ></div>
          </div>
          <span class="bar-val">{{ s.totalScore }}</span>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Notebook, DataLine, Trophy, Warning } from '@element-plus/icons-vue'
import request from '../../api/request'

const stats = ref({})
const myScores = ref([])

const cards = [
  { label: '修读门数', key: 'courseCount', icon: Notebook, bg: '#e8f0ff', color: '#3b6ef6' },
  { label: '平均成绩', key: 'avgScore', icon: DataLine, bg: '#e6f7f4', color: '#13b8a6' },
  { label: '最高分', key: 'maxScore', icon: Trophy, bg: '#fff3e2', color: '#f0a020' },
  { label: '不及格门数', key: 'failCount', icon: Warning, bg: '#fdecec', color: '#f56c6c' }
]

const scoreColor = {
  优秀: '#13b8a6',
  良好: '#3b6ef6',
  中等: '#f0a020',
  及格: '#909399',
  不及格: '#f56c6c'
}

onMounted(async () => {
  stats.value = await request.get('/student/stats')
  myScores.value = await request.get('/student/scores')
})
</script>

<style scoped>
.bar-list {
  max-height: 300px;
}

.bar-row {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 14px;
}

.bar-name {
  width: 150px;
  flex-shrink: 0;
  font-size: 12px;
  color: #475669;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.bar-track {
  flex: 1;
  height: 16px;
  background: #f0f3fa;
  border-radius: 8px;
  overflow: hidden;
}

.bar-fill {
  height: 100%;
  border-radius: 8px;
}

.bar-val {
  width: 44px;
  text-align: right;
  font-size: 12px;
  color: #475669;
}
</style>
