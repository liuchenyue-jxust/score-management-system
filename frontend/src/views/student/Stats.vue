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
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Notebook, DataLine, Trophy, Warning } from '@element-plus/icons-vue'
import request from '../../api/request'

const stats = ref({})
const cards = [
  { label: '修读门数', key: 'courseCount', icon: Notebook, bg: '#e8f0ff', color: '#3b6ef6' },
  { label: '平均成绩', key: 'avgScore', icon: DataLine, bg: '#e6f7f4', color: '#13b8a6' },
  { label: '最高分', key: 'maxScore', icon: Trophy, bg: '#fff3e2', color: '#f0a020' },
  { label: '不及格门数', key: 'failCount', icon: Warning, bg: '#fdecec', color: '#f56c6c' }
]

onMounted(async () => {
  stats.value = await request.get('/student/stats')
})
</script>

<style scoped>
</style>
