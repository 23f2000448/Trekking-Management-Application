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
        name: 'TrekkerHome',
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
        name: 'AdminHome',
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
        component: () => import('@/views/admin/treks/ManageTreks.vue'),
      },
      {
        path: 'manage/treks/create',
        name: 'CreateTrek',
        component: () => import('@/views/admin/treks/TrekForm.vue'),
      },
      {
        path: 'manage/treks/:id/edit',
        name: 'EditTrek',
        component: () => import('@/views/admin/treks/TrekForm.vue')
      },
      {
        path: 'manage/staff',
        name: 'ManageStaff',
        component: () => import('@/views/admin/staff/ManageStaff.vue')
      },
      {
        path: 'manage/staff/create',
        name: 'CreateStaff',
        component: () => import('@/views/admin/staff/StaffForm.vue'),
      },
      {
        path: 'manage/staff/:id/edit',
        name: 'EditStaff',
        component: () => import('@/views/admin/staff/StaffForm.vue')
      },
    ],
  },


  {
    path: '/staff',
    name: 'Staff',
    children: [
      {
        name: 'StaffHome',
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
