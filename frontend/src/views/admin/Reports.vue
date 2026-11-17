<template>
  <AppLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>Reports</template>

    <!-- Export toolbar -->
    <div class="d-flex justify-content-end align-items-center gap-2 mb-4">
      <span v-if="exportMessage" class="text-success small fw-semibold">
        {{ exportMessage }}
      </span>
      <button class="btn btn-outline-secondary btn-sm" @click="downloadCsv">
        Download CSV
      </button>
      <button class="btn btn-outline-primary btn-sm" :disabled="isEmailing" @click="emailCsv">
        {{ isEmailing ? 'Sending…' : 'Email CSV' }}
      </button>
    </div>

    <!-- Loading spinner -->
    <div v-if="isLoading" class="text-center my-5">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading…</span>
      </div>
    </div>

    <!-- Error state -->
    <div v-else-if="error" class="alert alert-danger" role="alert">
      {{ error }}
    </div>

    <!-- Report sections -->
    <div v-else class="row g-4">
      <div class="col-12">
        <TrekStats :stats="reports.treks" />
      </div>
      <div class="col-12">
        <BookingStats :stats="reports.bookings" />
      </div>
      <div class="col-12">
        <PopularTreks :treks="reports.popular_treks" />
      </div>
    </div>

  </AppLayout>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { apiFetch } from '@/services/api.js'
import AppLayout from '@/components/AppLayout.vue'
import AdminSidebar from '@/components/admin/AdminSidebar.vue'
import TrekStats from '@/components/admin/reports/TrekStats.vue'
import BookingStats from '@/components/admin/reports/BookingStats.vue'
import PopularTreks from '@/components/admin/reports/PopularTreks.vue'

const reports = ref({
  treks: { easy: 0, moderate: 0, hard: 0 },
  bookings: { total_bookings: 0, booked: 0, cancelled: 0, completed: 0 },
  popular_treks: [],
})

const error        = ref(null)
const isLoading    = ref(false)
const isEmailing   = ref(false)
const exportMessage = ref('')

async function loadReports() {
  isLoading.value = true
  error.value = null
  try {
    const response = await apiFetch('/api/admin/reports')
    const data = await response.json()
    if (!response.ok) {
      error.value = data.error || 'Could not load reports.'
      return
    }
    reports.value = data
  } catch {
    error.value = 'Could not connect to the server.'
  } finally {
    isLoading.value = false
  }
}

async function downloadCsv() {
  error.value = null
  try {
    const response = await apiFetch('/api/admin/export/report')
    if (!response.ok) {
      error.value = 'Could not download report.'
      return
    }
    const blob = await response.blob()
    const url  = URL.createObjectURL(blob)
    const a    = document.createElement('a')
    a.href     = url
    a.download = 'report.csv'
    a.click()
    URL.revokeObjectURL(url)
  } catch {
    error.value = 'Could not connect to the server.'
  }
}

async function emailCsv() {
  isEmailing.value  = true
  exportMessage.value = ''
  error.value = null
  try {
    const response = await apiFetch('/api/admin/export/report/email', { method: 'POST' })
    const data = await response.json()
    if (!response.ok) {
      error.value = data.error || 'Could not send email.'
      return
    }
    exportMessage.value = data.message
  } catch {
    error.value = 'Could not connect to the server.'
  } finally {
    isEmailing.value = false
  }
}

onMounted(loadReports)
</script>