<template>
  <DashboardLayout>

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

    <!-- On-demand monthly report email -->
    <div class="card shadow-sm mb-4">
      <div class="card-header fw-semibold">Email Monthly Report</div>
      <div class="card-body">
        <p class="text-muted small mb-3">
          Select any past month and year to receive a full activity report in your inbox.
        </p>

        <div class="d-flex flex-wrap gap-2 align-items-center">
          <select class="form-select" style="width: 150px;" v-model="selectedMonth">
            <option v-for="m in months" :key="m.value" :value="m.value">{{ m.label }}</option>
          </select>

          <select class="form-select" style="width: 100px;" v-model="selectedYear">
            <option v-for="y in years" :key="y" :value="y">{{ y }}</option>
          </select>

          <button
            class="btn btn-primary btn-sm"
            :disabled="isMonthlyEmailing"
            @click="emailMonthlyReport"
          >
            {{ isMonthlyEmailing ? 'Sending…' : 'Email Report' }}
          </button>
        </div>

        <div v-if="monthlyEmailError" class="alert alert-danger py-2 mt-3 mb-0">
          {{ monthlyEmailError }}
        </div>
        <div v-if="monthlyEmailMessage" class="alert alert-success py-2 mt-3 mb-0">
          {{ monthlyEmailMessage }}
        </div>
      </div>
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

  </DashboardLayout>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { apiFetch } from '@/services/api.js'
import DashboardLayout from '@/layouts/DashboardLayout.vue'
import AdminSidebar from '@/components/admin/AdminSidebar.vue'
import TrekStats from '@/components/admin/reports/TrekStats.vue'
import BookingStats from '@/components/admin/reports/BookingStats.vue'
import PopularTreks from '@/components/admin/reports/PopularTreks.vue'

// ── All-time reports ──────────────────────────────────────────────────────────

const reports = ref({
  treks: { easy: 0, moderate: 0, hard: 0 },
  bookings: { total_bookings: 0, booked: 0, cancelled: 0, completed: 0 },
  popular_treks: [],
})

const error         = ref(null)
const isLoading     = ref(false)
const isEmailing    = ref(false)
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
  isEmailing.value    = true
  exportMessage.value = ''
  error.value         = null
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

// ── On-demand monthly report email ───────────────────────────────────────────

const now = new Date()

const months = [
  { value: 1,  label: 'January'   }, { value: 2,  label: 'February' },
  { value: 3,  label: 'March'     }, { value: 4,  label: 'April'    },
  { value: 5,  label: 'May'       }, { value: 6,  label: 'June'     },
  { value: 7,  label: 'July'      }, { value: 8,  label: 'August'   },
  { value: 9,  label: 'September' }, { value: 10, label: 'October'  },
  { value: 11, label: 'November'  }, { value: 12, label: 'December' },
]

// Go back 5 years from current year
const years = Array.from({ length: 5 }, (_, i) => now.getFullYear() - i)

// Default to last month so the admin doesn't accidentally hit "current month"
const lastMonth     = now.getMonth() === 0 ? 12 : now.getMonth()
const lastMonthYear = now.getMonth() === 0 ? now.getFullYear() - 1 : now.getFullYear()

const selectedMonth      = ref(lastMonth)
const selectedYear       = ref(lastMonthYear)
const isMonthlyEmailing  = ref(false)
const monthlyEmailError  = ref(null)
const monthlyEmailMessage = ref('')

async function emailMonthlyReport() {
  isMonthlyEmailing.value  = true
  monthlyEmailError.value  = null
  monthlyEmailMessage.value = ''
  try {
    const response = await apiFetch('/api/admin/reports/monthly/email', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ month: selectedMonth.value, year: selectedYear.value }),
    })
    const data = await response.json()
    if (!response.ok) {
      monthlyEmailError.value = data.error || 'Could not send report.'
      return
    }
    monthlyEmailMessage.value = data.message
  } catch {
    monthlyEmailError.value = 'Could not connect to the server.'
  } finally {
    isMonthlyEmailing.value = false
  }
}

onMounted(loadReports)
</script>