<template>
  <div class="page-container">
    <el-card header="我的课程">
      <el-table :data="courses" border stripe>
        <el-table-column prop="courseCode" label="课程编号" width="120" />
        <el-table-column prop="courseName" label="课程名称" min-width="160" />
        <el-table-column prop="credit" label="学分" width="80" />
        <el-table-column prop="hours" label="学时" width="80" />
        <el-table-column prop="majorName" label="专业" min-width="140" />
        <el-table-column prop="className" label="班级" min-width="110" />
        <el-table-column prop="semester" label="学期" width="130" />
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import request from '../../api/request'

const courses = ref([])
onMounted(async () => {
  courses.value = await request.get('/teacher/courses')
})
</script>
