<template>
  <div class="login-wrap">
    <div class="blob blob-a"></div>
    <div class="blob blob-b"></div>
    <el-card class="login-card">
      <img class="login-logo" src="/logo.png" alt="江西理工大学校徽" />
      <h2 class="login-title">大学成绩管理系统</h2>
      <p class="login-sub">Score Management System</p>
      <el-form ref="formRef" :model="form" :rules="rules" label-position="top" @submit.prevent>
        <el-form-item label="账号" prop="username">
          <el-input v-model="form.username" placeholder="请输入账号" :prefix-icon="User" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="form.password" type="password" show-password placeholder="请输入密码" :prefix-icon="Lock" @keyup.enter="onLogin" />
        </el-form-item>
        <el-button type="primary" class="login-btn" :loading="loading" @click="onLogin">登 录</el-button>
      </el-form>
      <el-alert type="info" :closable="false" class="tip">
        演示账号：管理员 admin / admin123；教师 teacher1 / teach123；学生 student1 / stu123
      </el-alert>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { User, Lock } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import request from '../api/request'
import { useUserStore } from '../store/user'

const router = useRouter()
const userStore = useUserStore()
const formRef = ref()
const loading = ref(false)

const form = reactive({ username: '', password: '' })
const rules = {
  username: [{ required: true, message: '请输入账号', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }]
}

const homeByRole = {
  ADMIN: '/admin/overview',
  TEACHER: '/teacher/courses',
  STUDENT: '/student/scores'
}

async function onLogin() {
  await formRef.value.validate()
  loading.value = true
  try {
    const data = await request.post('/auth/login', form)
    userStore.setLogin(data)
    ElMessage.success('登录成功')
    router.push(homeByRole[data.role] || '/home')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-wrap {
  position: relative;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  background: linear-gradient(135deg, #3563e9 0%, #5a54d6 55%, #6a5cf0 100%);
}

.blob {
  position: absolute;
  border-radius: 50%;
  filter: blur(2px);
  opacity: 0.35;
}

.blob-a {
  width: 340px;
  height: 340px;
  background: rgba(255, 255, 255, 0.25);
  top: -90px;
  left: -80px;
}

.blob-b {
  width: 280px;
  height: 280px;
  background: rgba(255, 255, 255, 0.18);
  bottom: -70px;
  right: -60px;
}

.login-card {
  position: relative;
  z-index: 1;
  width: 400px;
  max-width: 92vw;
  border-radius: 20px;
  padding: 28px 26px;
  box-shadow: 0 20px 50px rgba(31, 45, 61, 0.28);
}

.login-logo {
  display: block;
  width: 76px;
  height: 76px;
  margin: 0 auto 12px;
  border-radius: 50%;
  border: 3px solid #eef3ff;
  box-shadow: 0 4px 12px rgba(31, 45, 61, 0.15);
}

.login-title {
  text-align: center;
  font-size: 24px;
  font-weight: 700;
  color: #1f2d3d;
}

.login-sub {
  text-align: center;
  color: #909399;
  margin: 8px 0 24px;
  font-size: 13px;
  letter-spacing: 1px;
}

.login-btn {
  width: 100%;
  margin-top: 8px;
  height: 40px;
  font-size: 15px;
  letter-spacing: 4px;
}

.tip {
  margin-top: 16px;
  font-size: 12px;
}

@media (max-width: 768px) {
  .login-card {
    width: 100%;
    padding: 22px 18px;
    border-radius: 16px;
  }

  .login-logo {
    width: 62px;
    height: 62px;
  }

  .login-title {
    font-size: 20px;
  }

  .login-sub {
    margin: 6px 0 18px;
    font-size: 12px;
  }

  .blob-a {
    width: 220px;
    height: 220px;
  }

  .blob-b {
    width: 180px;
    height: 180px;
  }
}

@media (max-width: 480px) {
  .login-wrap {
    padding: 12px;
  }

  .login-card {
    padding: 18px 14px;
  }

  .tip :deep(.el-alert__content) {
    font-size: 11px;
    line-height: 1.5;
  }
}
</style>
