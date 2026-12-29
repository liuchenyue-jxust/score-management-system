<template>
  <div class="page-container">
    <el-card>
      <div class="toolbar">
        <el-select v-model="filter.courseId" placeholder="选择课程" clearable filterable @change="loadScores">
          <el-option v-for="c in courses" :key="c.id" :label="c.courseName" :value="c.id" />
        </el-select>
        <el-input v-model="filter.keyword" placeholder="姓名 / 学号" clearable style="width: 200px" @keyup.enter="loadScores" />
        <el-button type="primary" @click="loadScores">查询</el-button>
      </div>
      <el-table :data="pagedScores" border stripe>
        <el-table-column prop="studentNo" label="学号" width="130" />
        <el-table-column prop="studentName" label="姓名" width="100" />
        <el-table-column prop="className" label="班级" min-width="110" />
        <el-table-column prop="courseName" label="课程" min-width="150" />
        <el-table-column prop="usualScore" label="平时" width="80" />
        <el-table-column prop="examScore" label="期末" width="80" />
        <el-table-column prop="totalScore" label="总评" width="80" sortable />
        <el-table-column label="等级" width="90">
          <template #default="{ row }">
            <el-tag :type="tagType(row.grade)">{{ row.grade }}</el-tag>
          </template>
        </el-table-column>
      </el-table>
      <div class="pager">
        <el-pagination
          v-model:current-page="currentPage"
          v-model:page-size="pageSize"
          :total="scores.length"
          :page-sizes="[10, 20, 30, 50]"
          layout="total, sizes, prev, pager, next, jumper"
          background
        />
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import request from '../../api/request'

const scores = ref([])
const courses = ref([])
const filter = reactive({ courseId: null, keyword: '' })
const currentPage = ref(1)
const pageSize = ref(20)

const pagedScores = computed(() => {
  const start = (currentPage.value - 1) * pageSize.value
  return scores.value.slice(start, start + pageSize.value)
})

function tagType(grade) {
  return { 优秀: 'success', 良好: '', 中等: 'info', 及格: 'warning', 不及格: 'danger' }[grade] || 'info'
}

async function loadScores() {
  currentPage.value = 1
  scores.value = await request.get('/admin/scores', { params: filter })
}

onMounted(async () => {
  courses.value = await request.get('/admin/courses')
  loadScores()
})
</script>

<style scoped>
.pager {
  margin-top: 16px;
  display: flex;
  justify-content: flex-end;
}
</style>
