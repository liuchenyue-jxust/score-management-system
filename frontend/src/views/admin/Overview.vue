<template>
  <div class="page-container">
    <div class="scope-note">以下统计数据均面向全校（工业软件学院）汇总。</div>
    <el-row :gutter="16">
      <el-col :xs="12" :sm="6" v-for="card in cards" :key="card.label">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-icon" :style="{ background: card.bg, color: card.color }">
            <el-icon><component :is="card.icon" /></el-icon>
          </div>
          <div>
            <div class="stat-label">{{ card.label }}</div>
            <div class="stat-value">{{ overview[card.key] ?? 0 }}</div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="16" style="margin-top: 16px">
      <el-col :xs="24" :lg="16">
        <el-card header="全校各课程成绩统计">
          <el-table :data="courseStats" border stripe>
            <el-table-column prop="courseName" label="课程" min-width="160" />
            <el-table-column prop="studentCount" label="选课人数" width="100" />
            <el-table-column prop="avgScore" label="平均分" width="90" />
            <el-table-column prop="maxScore" label="最高分" width="90" />
            <el-table-column prop="minScore" label="最低分" width="90" />
            <el-table-column label="及格率" width="160">
              <template #default="{ row }">
                <el-progress :percentage="row.passRate ?? 0" :stroke-width="14" />
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
      <el-col :xs="24" :lg="8">
        <el-card header="全校成绩等级分布">
          <div v-for="g in gradeDist" :key="g.grade" class="dist-row">
            <span class="dist-label">{{ g.grade }}</span>
            <el-progress :percentage="distPercent(g.count)" :stroke-width="14" />
            <span class="dist-count">{{ g.count }} 人</span>
          </div>
          <el-empty v-if="!gradeDist.length" description="暂无数据" />
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { User, Avatar, Notebook, DocumentChecked } from '@element-plus/icons-vue'
import request from '../../api/request'

const overview = ref({})
const courseStats = ref([])
const gradeDist = ref([])

const cards = [
  { label: '全校学生', key: 'studentCount', icon: User, bg: '#e8f0ff', color: '#3b6ef6' },
  { label: '全校教师', key: 'teacherCount', icon: Avatar, bg: '#e6f7f4', color: '#13b8a6' },
  { label: '开设课程', key: 'courseCount', icon: Notebook, bg: '#fff3e2', color: '#f0a020' },
  { label: '成绩记录', key: 'scoreCount', icon: DocumentChecked, bg: '#f1ebff', color: '#9b6ff0' }
]

function distPercent(count) {
  const total = gradeDist.value.reduce((sum, g) => sum + Number(g.count), 0)
  return total ? Math.round((count / total) * 100) : 0
}

onMounted(async () => {
  overview.value = await request.get('/stats/overview')
  courseStats.value = await request.get('/stats/course-statistics')
  gradeDist.value = await request.get('/stats/grade-distribution')
})
</script>

<style scoped>
.scope-note {
  margin-bottom: 16px;
  color: #606266;
  font-size: 13px;
  background: #f5f7fb;
  border-left: 3px solid var(--primary);
  padding: 8px 12px;
  border-radius: 8px;
}

.dist-row {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 14px;
}

.dist-label {
  width: 50px;
}

.dist-count {
  width: 60px;
  text-align: right;
  color: #606266;
}
</style>
