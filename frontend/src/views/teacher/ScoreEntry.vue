<template>
  <div class="page-container">
    <el-card>
      <div class="toolbar">
        <el-select v-model="courseId" placeholder="选择课程" filterable @change="loadData">
          <el-option v-for="c in courses" :key="c.id" :label="c.courseName" :value="c.id" />
        </el-select>
        <div class="spacer" />
        <el-button type="primary" :icon="Plus" :disabled="!courseId" @click="openAdd">录入成绩</el-button>
      </div>
      <el-table :data="scores" border stripe v-if="courseId">
        <el-table-column prop="studentNo" label="学号" width="130" />
        <el-table-column prop="studentName" label="姓名" width="100" />
        <el-table-column prop="usualScore" label="平时" width="90" />
        <el-table-column prop="examScore" label="期末" width="90" />
        <el-table-column prop="totalScore" label="总评" width="90" />
        <el-table-column label="等级" width="90">
          <template #default="{ row }">
            <el-tag :type="tagType(row.grade)">{{ row.grade }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="remark" label="备注" min-width="120" />
        <el-table-column label="操作" width="100" fixed="right">
          <template #default="{ row }">
            <el-button link type="primary" @click="openEdit(row)">修改</el-button>
          </template>
        </el-table-column>
      </el-table>
      <el-empty v-else description="请先选择课程" />
    </el-card>

    <el-dialog v-model="dlg" :title="form.id ? '修改成绩' : '录入成绩'" width="440px">
      <el-form :model="form" label-width="90px">
        <el-form-item label="学生" v-if="!form.id">
          <el-select v-model="form.studentId" style="width: 100%" placeholder="选择学生">
            <el-option v-for="s in availableStudents" :key="s.id" :label="`${s.studentNo} ${s.realName}`" :value="s.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="平时成绩">
          <el-input-number v-model="form.usualScore" :min="0" :max="100" :step="1" />
        </el-form-item>
        <el-form-item label="期末成绩">
          <el-input-number v-model="form.examScore" :min="0" :max="100" :step="1" />
        </el-form-item>
        <el-form-item label="备注"><el-input v-model="form.remark" type="textarea" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dlg = false">取消</el-button>
        <el-button type="primary" @click="save">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, reactive, onMounted } from 'vue'
import { Plus } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import request from '../../api/request'

const courses = ref([])
const courseId = ref(null)
const scores = ref([])
const students = ref([])
const dlg = ref(false)
const form = reactive({ id: null, studentId: null, usualScore: 60, examScore: 60, remark: '' })

const availableStudents = computed(() => {
  const entered = new Set(scores.value.map(s => s.studentId))
  return students.value.filter(s => !entered.has(s.id))
})

function tagType(grade) {
  return { 优秀: 'success', 良好: '', 中等: 'info', 及格: 'warning', 不及格: 'danger' }[grade] || 'info'
}

async function loadData() {
  if (!courseId.value) return
  scores.value = await request.get('/teacher/scores', { params: { courseId: courseId.value } })
  students.value = await request.get('/teacher/course-students', { params: { courseId: courseId.value } })
}

function openAdd() {
  Object.assign(form, { id: null, studentId: null, usualScore: 60, examScore: 60, remark: '' })
  dlg.value = true
}

function openEdit(row) {
  Object.assign(form, { id: row.id, studentId: row.studentId, usualScore: row.usualScore, examScore: row.examScore, remark: row.remark })
  dlg.value = true
}

async function save() {
  if (form.id) {
    await request.put(`/teacher/scores/${form.id}`, form)
  } else {
    await request.post('/teacher/scores', { ...form, courseId: courseId.value })
  }
  ElMessage.success('保存成功')
  dlg.value = false
  loadData()
}

onMounted(async () => {
  courses.value = await request.get('/teacher/courses')
})
</script>
