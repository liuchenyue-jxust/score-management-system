<template>
  <div class="page-container">
    <el-card header="专业管理">
      <div class="toolbar">
        <el-button type="primary" :icon="Plus" @click="openMajor()">新增专业</el-button>
      </div>
      <el-table :data="majors" border stripe>
        <el-table-column prop="id" label="编号" width="80" />
        <el-table-column prop="majorName" label="专业名称" min-width="160" />
        <el-table-column prop="department" label="所属学院" min-width="160" />
        <el-table-column prop="description" label="专业简介" min-width="220" />
        <el-table-column label="操作" width="160" fixed="right">
          <template #default="{ row }">
            <el-button link type="primary" @click="openMajor(row)">编辑</el-button>
            <el-button link type="danger" @click="removeMajor(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-card header="班级管理" style="margin-top: 16px">
      <div class="toolbar">
        <el-select v-model="classFilter.majorId" placeholder="按专业筛选" clearable @change="loadClasses">
          <el-option v-for="m in majors" :key="m.id" :label="m.majorName" :value="m.id" />
        </el-select>
        <el-button type="primary" :icon="Plus" @click="openClass()">新增班级</el-button>
      </div>
      <el-table :data="classes" border stripe>
        <el-table-column prop="id" label="编号" width="80" />
        <el-table-column prop="className" label="班级名称" min-width="120" />
        <el-table-column prop="majorName" label="所属专业" min-width="160" />
        <el-table-column prop="grade" label="年级" width="100" />
        <el-table-column prop="advisor" label="班主任" min-width="120" />
        <el-table-column label="操作" width="160" fixed="right">
          <template #default="{ row }">
            <el-button link type="primary" @click="openClass(row)">编辑</el-button>
            <el-button link type="danger" @click="removeClass(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="majorDlg" :title="majorForm.id ? '编辑专业' : '新增专业'" width="440px">
      <el-form :model="majorForm" label-width="90px">
        <el-form-item label="专业名称"><el-input v-model="majorForm.majorName" /></el-form-item>
        <el-form-item label="所属学院"><el-input v-model="majorForm.department" /></el-form-item>
        <el-form-item label="专业简介"><el-input v-model="majorForm.description" type="textarea" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="majorDlg = false">取消</el-button>
        <el-button type="primary" @click="saveMajor">保存</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="classDlg" :title="classForm.id ? '编辑班级' : '新增班级'" width="440px">
      <el-form :model="classForm" label-width="90px">
        <el-form-item label="班级名称"><el-input v-model="classForm.className" /></el-form-item>
        <el-form-item label="所属专业">
          <el-select v-model="classForm.majorId" style="width: 100%">
            <el-option v-for="m in majors" :key="m.id" :label="m.majorName" :value="m.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="年级"><el-input v-model="classForm.grade" /></el-form-item>
        <el-form-item label="班主任"><el-input v-model="classForm.advisor" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="classDlg = false">取消</el-button>
        <el-button type="primary" @click="saveClass">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { Plus } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '../../api/request'

const majors = ref([])
const classes = ref([])
const classFilter = reactive({ majorId: null })

const majorDlg = ref(false)
const majorForm = reactive({ id: null, majorName: '', department: '', description: '' })

const classDlg = ref(false)
const classForm = reactive({ id: null, className: '', majorId: null, grade: '2024', advisor: '' })

async function loadMajors() {
  majors.value = await request.get('/admin/majors')
}

async function loadClasses() {
  classes.value = await request.get('/admin/classes', { params: { majorId: classFilter.majorId } })
}

function openMajor(row) {
  Object.assign(majorForm, row ? { ...row } : { id: null, majorName: '', department: '', description: '' })
  majorDlg.value = true
}

async function saveMajor() {
  if (majorForm.id) {
    await request.put(`/admin/majors/${majorForm.id}`, majorForm)
  } else {
    await request.post('/admin/majors', majorForm)
  }
  ElMessage.success('保存成功')
  majorDlg.value = false
  loadMajors()
}

async function removeMajor(row) {
  await ElMessageBox.confirm(`确认删除专业「${row.majorName}」？`, '提示', { type: 'warning' })
  await request.delete(`/admin/majors/${row.id}`)
  ElMessage.success('删除成功')
  loadMajors()
  loadClasses()
}

function openClass(row) {
  Object.assign(classForm, row ? { ...row } : { id: null, className: '', majorId: null, grade: '2024', advisor: '' })
  classDlg.value = true
}

async function saveClass() {
  if (classForm.id) {
    await request.put(`/admin/classes/${classForm.id}`, classForm)
  } else {
    await request.post('/admin/classes', classForm)
  }
  ElMessage.success('保存成功')
  classDlg.value = false
  loadClasses()
}

async function removeClass(row) {
  await ElMessageBox.confirm(`确认删除班级「${row.className}」？`, '提示', { type: 'warning' })
  await request.delete(`/admin/classes/${row.id}`)
  ElMessage.success('删除成功')
  loadClasses()
}

onMounted(() => { loadMajors(); loadClasses() })
</script>
