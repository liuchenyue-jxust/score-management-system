<template>
  <el-container class="layout">
    <div v-if="isNarrow && drawerOpen" class="aside-mask" @click="drawerOpen = false"></div>
    <el-aside :width="asideWidth" :class="['aside', { 'aside-fixed': isNarrow }]">
      <div class="logo">
        <img class="side-logo" src="/logo.png" alt="校徽" />
        <div v-if="!menuCollapsed" class="logo-text">
          <div class="logo-title">成绩管理系统</div>
          <div class="logo-sub">江西理工大学</div>
        </div>
      </div>
      <el-menu
        class="side-menu"
        :default-active="activeMenu"
        :collapse="menuCollapsed"
        router
        background-color="transparent"
        text-color="#cfd8dc"
        active-text-color="#ffd04b"
      >
        <el-menu-item v-for="item in menus" :key="item.path" :index="item.path">
          <el-icon><component :is="item.icon" /></el-icon>
          <span>{{ item.title }}</span>
        </el-menu-item>
      </el-menu>
    </el-aside>
    <el-container class="body">
      <el-header class="header">
        <el-icon class="collapse-btn" @click="onToggle">
          <Menu v-if="isNarrow" />
          <Fold v-else-if="!collapse" />
          <Expand v-else />
        </el-icon>
        <div class="header-right">
          <el-dropdown @command="onCommand">
            <span class="user">
              <span class="avatar"><el-icon><UserFilled /></el-icon></span>
              {{ userStore.realName }}（{{ roleText }}）
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="logout">退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>
      <el-main class="main">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '../store/user'
import {
  DataAnalysis, OfficeBuilding, User, Notebook, DocumentChecked, EditPen, Document, DataLine,
  Fold, Expand, UserFilled, Menu
} from '@element-plus/icons-vue'

const userStore = useUserStore()
const router = useRouter()
const route = useRoute()
const collapse = ref(false)

/* ---------- 响应式：窄屏侧栏改为抽屉 ---------- */
const isNarrow = ref(false)
const drawerOpen = ref(false)

function syncViewport() {
  const narrow = window.innerWidth < 1024
  if (narrow !== isNarrow.value) {
    isNarrow.value = narrow
    // 切换到窄屏时收起抽屉，回到宽屏时恢复展开
    drawerOpen.value = false
    collapse.value = false
  }
}

const asideWidth = computed(() => {
  if (isNarrow.value) return drawerOpen.value ? '220px' : '0px'
  return collapse.value ? '64px' : '220px'
})

// 窄屏抽屉打开时菜单必须展开；宽屏沿用折叠状态
const menuCollapsed = computed(() => (isNarrow.value ? !drawerOpen.value : collapse.value))

function onToggle() {
  if (isNarrow.value) {
    drawerOpen.value = !drawerOpen.value
  } else {
    collapse.value = !collapse.value
  }
}

let resizeTimer = null
function onResize() {
  clearTimeout(resizeTimer)
  resizeTimer = setTimeout(syncViewport, 120)
}

onMounted(() => {
  syncViewport()
  window.addEventListener('resize', onResize)
})

onBeforeUnmount(() => {
  window.removeEventListener('resize', onResize)
  clearTimeout(resizeTimer)
})

const menuMap = {
  ADMIN: [
    { path: '/admin/overview', title: '数据概览', icon: DataAnalysis },
    { path: '/admin/major-class', title: '专业与班级', icon: OfficeBuilding },
    { path: '/admin/people', title: '教师与学生', icon: User },
    { path: '/admin/course', title: '课程管理', icon: Notebook },
    { path: '/admin/score', title: '成绩查询', icon: DocumentChecked }
  ],
  TEACHER: [
    { path: '/teacher/courses', title: '我的课程', icon: Notebook },
    { path: '/teacher/scores', title: '成绩录入', icon: EditPen }
  ],
  STUDENT: [
    { path: '/student/scores', title: '我的成绩', icon: Document },
    { path: '/student/stats', title: '成绩概览', icon: DataLine }
  ]
}

const menus = computed(() => menuMap[userStore.role] || [])
const activeMenu = computed(() => route.path)
const roleText = computed(() => ({ ADMIN: '管理员', TEACHER: '教师', STUDENT: '学生' }[userStore.role] || ''))

function onCommand(cmd) {
  if (cmd === 'logout') {
    userStore.logout()
    router.push('/login')
  }
}
</script>

<style scoped>
.layout {
  height: 100%;
}

/* 窄屏：侧栏改为浮层抽屉 */
.aside-fixed {
  position: fixed;
  top: 0;
  left: 0;
  bottom: 0;
  height: 100%;
  z-index: 2001;
  box-shadow: 4px 0 18px rgba(31, 45, 61, 0.28);
}

.aside-mask {
  position: fixed;
  inset: 0;
  background: rgba(15, 25, 38, 0.45);
  z-index: 2000;
}

.body {
  min-width: 0;
}

.aside {
  background: linear-gradient(180deg, #1d2b3a 0%, #253648 100%);
  transition: width 0.2s;
  overflow: hidden;
  box-shadow: 2px 0 12px rgba(31, 45, 61, 0.18);
}

.logo {
  height: 64px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  color: #fff;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

.side-logo {
  width: 34px;
  height: 34px;
  border-radius: 50%;
  flex-shrink: 0;
  border: 1.5px solid rgba(255, 255, 255, 0.25);
}

.logo-text {
  text-align: left;
  line-height: 1.2;
}

.logo-title {
  font-weight: 600;
  font-size: 16px;
  white-space: nowrap;
}

.logo-sub {
  font-size: 11px;
  color: #9fb3c8;
  white-space: nowrap;
}

.side-menu {
  border-right: none;
  padding: 10px 0;
}

.side-menu :deep(.el-menu-item) {
  border-radius: 10px;
  margin: 4px 12px;
  height: 44px;
  line-height: 44px;
  color: #cfd8dc;
}

.side-menu :deep(.el-menu-item.is-active) {
  background: rgba(59, 110, 246, 0.2);
  color: #ffd04b;
}

.side-menu :deep(.el-menu-item:hover) {
  background: rgba(255, 255, 255, 0.06);
}

.side-menu :deep(.el-menu--collapse) {
  margin: 0 8px;
}

.header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: #fff;
  border-bottom: 1px solid var(--border);
  box-shadow: 0 1px 6px rgba(31, 45, 61, 0.06);
  padding: 0 20px;
}

.collapse-btn {
  font-size: 20px;
  cursor: pointer;
  color: #475669;
}

.header-right {
  display: flex;
  align-items: center;
}

.user {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  color: #1f2d3d;
  font-weight: 500;
}

.avatar {
  width: 30px;
  height: 30px;
  border-radius: 50%;
  background: linear-gradient(135deg, #3b6ef6, #5d8bff);
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 15px;
}

.main {
  background: transparent;
  padding: 20px;
  min-width: 0;
}

@media (max-width: 1024px) {
  .header {
    padding: 0 14px;
  }

  .main {
    padding: 14px;
  }

  .user {
    max-width: 46vw;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }
}

@media (max-width: 768px) {
  .header {
    padding: 0 10px;
  }

  .main {
    padding: 10px;
  }

  .avatar {
    width: 26px;
    height: 26px;
    font-size: 13px;
  }
}
</style>
