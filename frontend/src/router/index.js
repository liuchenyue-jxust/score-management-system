import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '../store/user'

const routes = [
  { path: '/login', name: 'Login', component: () => import('../views/Login.vue') },
  {
    path: '/',
    component: () => import('../views/Layout.vue'),
    redirect: '/home',
    children: [
      { path: 'home', name: 'Home', component: () => import('../views/Home.vue') },
      // 管理员
      { path: 'admin/overview', name: 'AdminOverview', component: () => import('../views/admin/Overview.vue'), meta: { roles: ['ADMIN'] } },
      { path: 'admin/major-class', name: 'MajorClass', component: () => import('../views/admin/MajorClass.vue'), meta: { roles: ['ADMIN'] } },
      { path: 'admin/people', name: 'People', component: () => import('../views/admin/People.vue'), meta: { roles: ['ADMIN'] } },
      { path: 'admin/course', name: 'AdminCourse', component: () => import('../views/admin/Course.vue'), meta: { roles: ['ADMIN'] } },
      { path: 'admin/score', name: 'AdminScore', component: () => import('../views/admin/ScoreQuery.vue'), meta: { roles: ['ADMIN'] } },
      // 教师
      { path: 'teacher/courses', name: 'TeacherCourses', component: () => import('../views/teacher/MyCourses.vue'), meta: { roles: ['TEACHER'] } },
      { path: 'teacher/scores', name: 'TeacherScores', component: () => import('../views/teacher/ScoreEntry.vue'), meta: { roles: ['TEACHER'] } },
      // 学生
      { path: 'student/scores', name: 'StudentScores', component: () => import('../views/student/MyScores.vue'), meta: { roles: ['STUDENT'] } },
      { path: 'student/stats', name: 'StudentStats', component: () => import('../views/student/Stats.vue'), meta: { roles: ['STUDENT'] } }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 角色对应的首页
const homeByRole = {
  ADMIN: '/admin/overview',
  TEACHER: '/teacher/courses',
  STUDENT: '/student/scores'
}

router.beforeEach((to) => {
  const userStore = useUserStore()
  if (to.path === '/login') {
    return userStore.token ? homeByRole[userStore.role] : true
  }
  if (!userStore.token) return '/login'
  const roles = to.meta.roles
  if (roles && !roles.includes(userStore.role)) {
    return homeByRole[userStore.role] || '/login'
  }
  return true
})

export default router
