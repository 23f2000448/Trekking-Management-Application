<template>
  <DashboardLayout>

    <template #sidebar>
      <StaffSidebar />
    </template>

    <template #page-title>Participants</template>

    <div v-if="error" class="alert alert-danger">{{ error }}</div>

    <div v-if="isLoading" class="text-center my-4">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div class="card shadow-sm">
      <div class="card-body p-0">
        <div class="table-responsive">
          <table class="table table-hover table-bordered align-middle mb-0">
            <thead class="table-light">
              <tr>
                <th>Trek</th>
                <th>Name</th>
                <th>Email</th>
                <th>Contact</th>
                <th>Booked On</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(p, i) in participants" :key="i">
                <td>{{ p.trek_name }}</td>
                <td>{{ p.user_name }}</td>
                <td>{{ p.user_email }}</td>
                <td>{{ p.contact }}</td>
                <td>{{ formatDate(p.booking_date) }}</td>
                <td>
                  <span class="badge" :class="statusClass(p.status)">
                    {{ p.status }}
                  </span>
                </td>
              </tr>
              <tr v-if="participants.length === 0">
                <td colspan="6" class="text-center text-muted">No participants yet.</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
    
  </DashboardLayout>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { apiFetch } from '@/services/api.js'
import DashboardLayout from '@/layouts/DashboardLayout.vue'
import StaffSidebar from '@/components/staff/StaffSidebar.vue'

const participants = ref([])
const isLoading = ref(false)
const error = ref(null)

async function loadParticipants() {
  isLoading.value = true
  error.value = null
  try {
    const response = await apiFetch('/api/staff/participants')
    const data = await response.json()
    if (!response.ok) {
      error.value = data.error || 'Could not load participants.'
      return
    }
    participants.value = data
  } catch {
    error.value = 'Could not connect to the server.'
  } finally {
    isLoading.value = false
  }
}

function formatDate(iso) {
  if (!iso) return '-'
  return new Date(iso).toLocaleDateString('en-IN', {
    day: 'numeric', month: 'short', year: 'numeric',
  })
}

function statusClass(s) {
  return { booked: 'bg-success', completed: 'bg-primary' }[s] || 'bg-secondary'
}

onMounted(loadParticipants)
</script>