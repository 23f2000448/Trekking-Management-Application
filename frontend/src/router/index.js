import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    redirect: '/login',
  },

  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/auth/LoginView.vue'),
  },

  {
    path: '/register',
    name: 'Register',
    component: () => import('@/views/auth/RegisterView.vue'),
  },


  {
    path: '/trekker',
    name: 'Trekker',
    children: [
      {
        path: '',
        redirect: '/trekker/dashboard',
      },
      {
        path: 'dashboard',
        name: 'TrekkerDashboard',
        component: () => import('@/views/trekker/DashboardView.vue'),
      },
    ],
  },


  {
    path: '/admin',
    name: 'Admin',
    children: [
      {
        path: '',
        redirect: '/admin/dashboard',
      },
      {
        path: 'dashboard',
        name: 'AdminDashboard',
        component: () => import('@/views/admin/DashboardView.vue'),
      },
      {
        path: 'manage/treks',
        name: 'ManageTreks',
        component: () => import('@/views/admin/ManageTreks.vue')
      }
    ],
  },


  {
    path: '/staff',
    name: 'Staff',
    children: [
      {
        path: '',
        redirect: '/staff/dashboard',
      },
      {
        path: 'dashboard',
        name: 'StaffDashboard',
        component: () => import('@/views/staff/DashboardView.vue'),
      },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
