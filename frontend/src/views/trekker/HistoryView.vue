<template>
  <DashboardLayout>

    <template #sidebar>
      <TrekkerSidebar />
    </template>

    <template #page-title>My History</template>

    <div v-if="error" class="alert alert-danger">{{ error }}</div>

    <div v-if="isLoading" class="text-center my-4">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div v-else class="card shadow-sm">
      <div class="card-body p-0">
        <div class="table-responsive">
          <table class="table table-hover table-bordered align-middle mb-0">
            <thead class="table-light">
              <tr>
                <th>Trek</th>
                <th>Location</th>
                <th>Difficulty</th>
                <th>Start Date</th>
                <th>End Date</th>
                <th>Booked On</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="b in history" :key="b.id">
                <td>{{ b.trek_name }}</td>
                <td>{{ b.location }}</td>
                <td class="text-capitalize">{{ b.difficulty }}</td>
                <td>{{ formatDate(b.start_date) }}</td>
                <td>{{ formatDate(b.end_date) }}</td>
                <td>{{ formatDate(b.booking_date) }}</td>
                <td>
                  <span class="badge" :class="statusClass(b.status)">
                    {{ b.status }}
                  </span>
                </td>
              </tr>
              <tr v-if="history.length === 0">
                <td colspan="7" class="text-center text-muted">No history yet.</td>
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
import TrekkerSidebar from '@/components/trekker/TrekkerSidebar.vue'

const history = ref([])
const isLoading = ref(false)
const error = ref(null)

async function loadHistory() {
  isLoading.value = true
  error.value = null
  try {
    const response = await apiFetch('/api/trekker/history')
    const data = await response.json()
    if (!response.ok) {
      error.value = data.error || 'Could not load history.'
      return
    }
    history.value = data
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
  return { completed: 'bg-primary', cancelled: 'bg-danger' }[s] || 'bg-secondary'
}

onMounted(loadHistory)
</script>