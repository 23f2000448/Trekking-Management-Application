import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const routes = [
  {
    path: '/',
    component: () => import('@/layouts/PublicLayout.vue'),
    children: [
      {
        path: '',
        name: 'Index',
        component: () => import('@/views/public/HomeView.vue'),
      },
      {
        path: 'login',
        name: 'Login',
        component: () => import('@/views/auth/LoginView.vue'),
      },
      {
        path: 'register',
        name: 'Register',
        component: () => import('@/views/auth/RegisterView.vue'),
      },
    ],
  },
  {
    path: '/trekker',
    name: 'Trekker',
    meta: { requiresAuth: true, role: 'trekker' },
    children: [
      { name: 'TrekkerHome', path: '', redirect: '/trekker/dashboard' },
      {
        path: 'dashboard',
        name: 'TrekkerDashboard',
        component: () => import('@/views/trekker/DashboardView.vue'),
      },
      {
        path: 'profile',
        name: 'TrekkerProfile',
        component: () => import('@/views/trekker/ProfileView.vue'),
      },
      {
        path: 'history',
        name: 'TrekkerHistory',
        component: () => import('@/views/trekker/HistoryView.vue'),
      }
    ],
  },


  {
    path: '/admin',
    name: 'Admin',
    meta: { requiresAuth: true, role: 'admin' },
    children: [
      { name: 'AdminHome', path: '', redirect: '/admin/dashboard' },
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
        component: () => import('@/views/admin/treks/TrekForm.vue'),
      },
      {
        path: 'manage/staff',
        name: 'ManageStaff',
        component: () => import('@/views/admin/staff/ManageStaff.vue'),
      },
      {
        path: 'manage/staff/create',
        name: 'CreateStaff',
        component: () => import('@/views/admin/staff/StaffForm.vue'),
      },
      {
        path: 'manage/staff/:id/edit',
        name: 'EditStaff',
        component: () => import('@/views/admin/staff/StaffForm.vue'),
      },
      {
        path: 'manage/trekkers',
        name: 'ManageTrekkers',
        component: () => import ('@/views/admin/trekkers/ManageTrekkers.vue'),
      },
      {
        path: 'manage/bookings',
        name: 'ManageBookings',
        component: () => import ('@/views/admin/bookings/ManageBookings.vue')
      },
      {
        path: 'reports',
        name: 'Reports',
        component: () => import ('@/views/admin/ReportsView.vue')
      },
      {
        path: 'trekking-history',
        name: 'TrekkingHistory',
        component: () => import('@/views/admin/TrekkingHistory.vue'),
      }
    ],
  },


  {
    path: '/staff',
    name: 'Staff',
    meta: { requiresAuth: true, role: 'staff' },
    children: [
      { name: 'StaffHome', path: '', redirect: '/staff/dashboard' },
      {
        path: 'dashboard',
        name: 'StaffDashboard',
        component: () => import('@/views/staff/DashboardView.vue'),
      },
      {
        path: 'treks/:id',
        name: 'StaffTrekDetail',
        component: () => import('@/views/staff/TrekDetailView.vue'),
      },
      {
        path: 'profile',
        name: 'StaffProfile',
        component: () => import ('@/views/staff/ProfileView.vue'),
      },
      {
        path: 'participants',
        name: 'StaffParticipants',
        component: () => import ('@/views/staff/ParticipantsView.vue'),
      }
    ],
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) return savedPosition
    if (to.hash === '#treks' || to.hash === '#destinations') {
      return { el: to.hash, top: document.querySelector('header')?.offsetHeight ?? 0 }
    }
    return { top: 0 }
  },
})

router.beforeEach((to) => {
  const authStore = useAuthStore(); //if we put this at top level then this will be imported before pinia is created

  const requiresAuth = to.matched.some((record) => record.meta.requiresAuth)

  if (!requiresAuth) return true

  if (!authStore.isAuthenticated) {
    return { name: 'Login' }
  }

  const requiredRole = to.matched.find((record) => record.meta.role)?.meta.role
  if (requiredRole && authStore.role !== requiredRole) {
    return { name: 'Login' }
  }

  return true
})

export default router