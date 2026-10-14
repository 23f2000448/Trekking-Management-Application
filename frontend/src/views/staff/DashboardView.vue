<template>
  <AppLayout>

    <template #sidebar>
      <StaffSidebar />
    </template>

    <template #page-title>Dashboard</template>

    <div v-if="error" class="alert alert-danger" role="alert">
      {{ error }}
    </div>

    <div v-if="isLoading" class="text-center my-4">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <h5 class="mb-3">Welcome, {{ name }}</h5>

    <div class="row g-3 mb-4">
      <div class="col-md-4" v-for="stat in stats" :key="stat.title">
        <StatCard :title="stat.title" :value="stat.value" />
      </div>
    </div>

    <div class="card shadow-sm">
      <div class="card-header">My Assigned Treks</div>
      <div class="card-body p-0">
        <AssignedTreksTable :treks="assignedTreks" @manage="manageTrek" />
      </div>
    </div>

  </AppLayout>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'

import { apiFetch } from '@/services/api.js'
import AppLayout from '@/components/AppLayout.vue'
import StatCard from '@/components/admin/StatCard.vue'
import StaffSidebar from '@/components/staff/StaffSidebar.vue'
import AssignedTreksTable from '@/components/staff/AssignedTreksTable.vue'

const assignedTreks = ref([])
const error = ref(null)
const isLoading = ref(false)
const name = ref('')

const stats = computed(() => [
  { title: 'Assigned Treks', value: assignedTreks.value.length },
  {
    title: 'Open Treks',
    value: assignedTreks.value.filter((trek) => trek.status === 'open').length,
  },
  {
    title: 'Total Participants',
    value: assignedTreks.value.reduce((sum, trek) => sum + trek.registered_count, 0),
  },
])

async function loadDashboard() {
  isLoading.value = true
  error.value = null

  try {
    await new Promise((resolve) => setTimeout(resolve, 700)) // only for local demo - remove in production

    const response = await apiFetch('/api/staff/dashboard')

    const data = await response.json()
    if (!response.ok) {
      error.value = data.error || 'Could not load dashboard.'
      return
    }

    assignedTreks.value = data.assigned_treks
    name.value = data.name
  } catch (e) {
    error.value = 'Could not connect to the server.'
  } finally {
    isLoading.value = false
  }
}

function manageTrek(id) {
  // TODO: push to the staff trek-detail route once it exists, e.g.
  // router.push({ name: 'StaffTrekDetail', params: { id } })
  console.log('manage trek', id)
}

onMounted(loadDashboard)
</script>