<template>
  <div class="page-container">
    <el-card header="我的成绩">
      <el-table :data="scores" border stripe>
        <el-table-column prop="courseName" label="课程名称" min-width="180" />
        <el-table-column prop="className" label="班级" min-width="110" />
        <el-table-column prop="usualScore" label="平时成绩" width="100" />
        <el-table-column prop="examScore" label="期末成绩" width="100" />
        <el-table-column prop="totalScore" label="总评成绩" width="100" sortable />
        <el-table-column label="等级" width="100">
          <template #default="{ row }">
            <el-tag :type="tagType(row.grade)">{{ row.grade }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="remark" label="备注" min-width="120" />
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import request from '../../api/request'

const scores = ref([])

function tagType(grade) {
  return { 优秀: 'success', 良好: '', 中等: 'info', 及格: 'warning', 不及格: 'danger' }[grade] || 'info'
}

onMounted(async () => {
  scores.value = await request.get('/student/scores')
})
</script>
