<template>
  <div class="page-container">
    <el-card>
      <el-tabs v-model="tab">
        <el-tab-pane label="教师" name="teacher">
          <el-table :data="teachers" border stripe>
            <el-table-column prop="teacherNo" label="工号" width="120" />
            <el-table-column prop="realName" label="姓名" width="120" />
            <el-table-column prop="title" label="职称" width="120" />
            <el-table-column prop="department" label="所属学院" min-width="160" />
          </el-table>
        </el-tab-pane>
        <el-tab-pane label="学生" name="student">
          <div class="toolbar">
            <el-select v-model="filter.majorId" placeholder="专业" clearable @change="loadStudents">
              <el-option v-for="m in majors" :key="m.id" :label="m.majorName" :value="m.id" />
            </el-select>
            <el-select v-model="filter.classId" placeholder="班级" clearable @change="loadStudents">
              <el-option v-for="c in classes" :key="c.id" :label="c.className" :value="c.id" />
            </el-select>
            <el-input v-model="filter.keyword" placeholder="姓名 / 学号" clearable style="width: 200px" @keyup.enter="loadStudents" />
            <el-button type="primary" @click="loadStudents">查询</el-button>
          </div>
          <el-table :data="pagedStudents" border stripe>
            <el-table-column prop="studentNo" label="学号" width="130" />
            <el-table-column prop="realName" label="姓名" width="100" />
            <el-table-column prop="gender" label="性别" width="80" />
            <el-table-column prop="majorName" label="专业" min-width="150" />
            <el-table-column prop="className" label="班级" min-width="120" />
            <el-table-column prop="enrollYear" label="入学年份" width="100" />
          </el-table>
          <div class="pager">
            <el-pagination
              v-model:current-page="currentPage"
              v-model:page-size="pageSize"
              :total="students.length"
              :page-sizes="[10, 20, 30, 50]"
              layout="total, sizes, prev, pager, next, jumper"
              background
            />
          </div>
        </el-tab-pane>
      </el-tabs>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import request from '../../api/request'

const tab = ref('teacher')
const teachers = ref([])
const students = ref([])
const majors = ref([])
const classes = ref([])
const filter = reactive({ majorId: null, classId: null, keyword: '' })
const currentPage = ref(1)
const pageSize = ref(20)

const pagedStudents = computed(() => {
  const start = (currentPage.value - 1) * pageSize.value
  return students.value.slice(start, start + pageSize.value)
})

async function loadTeachers() {
  teachers.value = await request.get('/admin/teachers')
}

async function loadStudents() {
  currentPage.value = 1
  students.value = await request.get('/admin/students', { params: filter })
}

onMounted(async () => {
  await loadTeachers()
  majors.value = await request.get('/admin/majors')
  classes.value = await request.get('/admin/classes')
  loadStudents()
})
</script>

<style scoped>
.pager {
  margin-top: 16px;
  display: flex;
  justify-content: flex-end;
}
</style>
