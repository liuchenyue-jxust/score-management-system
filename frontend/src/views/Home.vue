<template>
  <div class="page-container">
    <el-card class="welcome-card">
      <h2 class="welcome-title">欢迎，{{ userStore.realName }}</h2>
      <p class="desc">欢迎使用大学成绩管理系统，请通过左侧菜单进入对应功能模块。</p>
    </el-card>
  </div>
</template>

<script setup>
import { useUserStore } from '../store/user'
const userStore = useUserStore()
</script>

<style scoped>
.welcome-card {
  padding: 8px 4px;
}

.welcome-title {
  font-size: 22px;
  font-weight: 700;
  color: #1f2d3d;
}

.desc {
  margin-top: 10px;
  color: #606266;
  font-size: 14px;
}
</style>
