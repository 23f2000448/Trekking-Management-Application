<template>
  <div class="d-flex min-vh-100">

    <!-- Sidebar -->
    <nav class="bg-dark text-white p-3 d-flex flex-column" style="width: 220px;">
      <div class="fw-bold fs-5 mb-4">⛰ TrekManager</div>
      <ul class="nav flex-column gap-1 flex-grow-1">
        <slot name="sidebar" />
      </ul>
      <button class="btn btn-outline-light btn-sm mt-3" @click="handleLogout">Logout</button>
    </nav>

    <!-- Main area -->
    <div class="flex-grow-1 d-flex flex-column bg-light">

      <!-- Topbar -->
      <div class="bg-white border-bottom px-4 py-2 d-flex justify-content-between align-items-center">
        <span class="fw-semibold"><slot name="page-title" /></span>
        <span class="text-muted small">{{ authStore.user?.name }}</span>
      </div>

      <!-- Page content -->
      <main class="p-4 flex-grow-1">
        <slot />
      </main>

    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

function handleLogout() {
  authStore.logout()
  router.push({ name: 'Login' })
}
</script>