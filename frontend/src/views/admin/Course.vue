<template>
  <div class="page-container">
    <el-card>
      <div class="toolbar">
        <el-select v-model="filter.majorId" placeholder="专业" clearable @change="loadCourses">
          <el-option v-for="m in majors" :key="m.id" :label="m.majorName" :value="m.id" />
        </el-select>
        <el-input v-model="filter.keyword" placeholder="课程名 / 编号" clearable style="width: 200px" @keyup.enter="loadCourses" />
        <el-button type="primary" @click="loadCourses">查询</el-button>
        <div class="spacer" />
        <el-button type="primary" :icon="Plus" @click="openCourse()">新增课程</el-button>
      </div>
      <el-table :data="courses" border stripe>
        <el-table-column prop="courseCode" label="课程编号" width="120" />
        <el-table-column prop="courseName" label="课程名称" min-width="150" />
        <el-table-column prop="credit" label="学分" width="80" />
        <el-table-column prop="hours" label="学时" width="80" />
        <el-table-column prop="majorName" label="专业" min-width="140" />
        <el-table-column prop="teacherName" label="授课教师" width="100" />
        <el-table-column prop="className" label="班级" min-width="110" />
        <el-table-column prop="semester" label="学期" width="130" />
        <el-table-column label="操作" width="150" fixed="right">
          <template #default="{ row }">
            <el-button link type="primary" @click="openCourse(row)">编辑</el-button>
            <el-button link type="danger" @click="removeCourse(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dlg" :title="form.id ? '编辑课程' : '新增课程'" width="520px">
      <el-form :model="form" label-width="90px">
        <el-form-item label="课程名称"><el-input v-model="form.courseName" /></el-form-item>
        <el-form-item label="课程编号"><el-input v-model="form.courseCode" /></el-form-item>
        <el-form-item label="学分"><el-input-number v-model="form.credit" :min="0.5" :max="6" :step="0.5" /></el-form-item>
        <el-form-item label="学时"><el-input-number v-model="form.hours" :min="8" :max="96" /></el-form-item>
        <el-form-item label="所属专业">
          <el-select v-model="form.majorId" style="width: 100%">
            <el-option v-for="m in majors" :key="m.id" :label="m.majorName" :value="m.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="授课教师">
          <el-select v-model="form.teacherId" style="width: 100%">
            <el-option v-for="t in teachers" :key="t.id" :label="t.realName" :value="t.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="开班班级">
          <el-select v-model="form.classId" style="width: 100%">
            <el-option v-for="c in classes" :key="c.id" :label="c.className" :value="c.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="开课学期"><el-input v-model="form.semester" placeholder="如 2026-2027-1" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dlg = false">取消</el-button>
        <el-button type="primary" @click="save">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { Plus } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '../../api/request'

const courses = ref([])
const majors = ref([])
const teachers = ref([])
const classes = ref([])
const filter = reactive({ majorId: null, keyword: '' })
const dlg = ref(false)
const form = reactive({ id: null, courseName: '', courseCode: '', credit: 2.0, hours: 32, majorId: null, teacherId: null, classId: null, semester: '2026-2027-1' })

async function loadCourses() {
  courses.value = await request.get('/admin/courses', { params: filter })
}

function openCourse(row) {
  Object.assign(form, row ? { ...row } : { id: null, courseName: '', courseCode: '', credit: 2.0, hours: 32, majorId: null, teacherId: null, classId: null, semester: '2026-2027-1' })
  dlg.value = true
}

async function save() {
  if (form.id) {
    await request.put(`/admin/courses/${form.id}`, form)
  } else {
    await request.post('/admin/courses', form)
  }
  ElMessage.success('保存成功')
  dlg.value = false
  loadCourses()
}

async function removeCourse(row) {
  await ElMessageBox.confirm(`确认删除课程「${row.courseName}」？`, '提示', { type: 'warning' })
  await request.delete(`/admin/courses/${row.id}`)
  ElMessage.success('删除成功')
  loadCourses()
}

onMounted(async () => {
  majors.value = await request.get('/admin/majors')
  teachers.value = await request.get('/admin/teachers')
  classes.value = await request.get('/admin/classes')
  loadCourses()
})
</script>
