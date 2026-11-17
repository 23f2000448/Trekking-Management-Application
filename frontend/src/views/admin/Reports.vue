<template>
  <AppLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>Reports</template>

    <div v-if="error" class="alert alert-danger" role="alert">
      {{ error }}
    </div>

    <!-- All-time report toolbar -->
    <div class="d-flex justify-content-end align-items-center gap-2 mb-3">
      <div v-if="exportMessage" class="alert alert-success py-2 me-2 mb-0">
        {{ exportMessage }}
      </div>
      <button class="btn btn-outline-secondary btn-sm" @click="downloadCsv">
        Download CSV
      </button>
      <button class="btn btn-outline-primary btn-sm" :disabled="isEmailing" @click="emailCsv">
        {{ isEmailing ? 'Sending...' : 'Email CSV' }}
      </button>
    </div>

    <!-- All-time reports -->
    <div v-if="isLoading" class="text-center my-4">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div v-else-if="!error" class="container-fluid">
      <div class="row g-4">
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
    </div>

    <hr class="my-4">

    <!-- Monthly report by month/year -->
    <div class="card shadow-sm">
      <div class="card-header fw-semibold">Monthly Report</div>
      <div class="card-body">

        <div class="d-flex flex-wrap gap-2 align-items-center mb-3">
          <select class="form-select" style="width: 150px;" v-model="selectedMonth">
            <option v-for="m in months" :key="m.value" :value="m.value">{{ m.label }}</option>
          </select>
          <select class="form-select" style="width: 100px;" v-model="selectedYear">
            <option v-for="y in years" :key="y" :value="y">{{ y }}</option>
          </select>
          <button class="btn btn-primary btn-sm" :disabled="isMonthlyLoading" @click="loadMonthlyReport">
            {{ isMonthlyLoading ? 'Loading...' : 'View Report' }}
          </button>
        </div>

        <div v-if="monthlyError" class="alert alert-danger py-2">{{ monthlyError }}</div>

        <div v-if="monthlyReport">
          <h6 class="text-muted mb-3">Results for {{ monthlyReport.period }}</h6>

          <div class="row g-3 mb-3">
            <div class="col-sm-4">
              <StatCard title="Treks Conducted" :value="monthlyReport.completed_treks" />
            </div>
            <div class="col-sm-4">
              <StatCard title="Total Bookings" :value="monthlyReport.total_bookings" />
            </div>
            <div class="col-sm-4">
              <StatCard title="Unique Participants" :value="monthlyReport.total_participants" />
            </div>
          </div>

          <div class="table-responsive">
            <table class="table table-sm table-bordered align-middle mb-0">
              <thead class="table-light">
                <tr>
                  <th>#</th>
                  <th>Trek Name</th>
                  <th>Bookings</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="(t, i) in monthlyReport.popular_treks" :key="t.trek_id">
                  <td>{{ i + 1 }}</td>
                  <td>{{ t.trek_name }}</td>
                  <td>{{ t.bookings }}</td>
                </tr>
                <tr v-if="monthlyReport.popular_treks.length === 0">
                  <td colspan="3" class="text-center text-muted">No data for this period.</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

      </div>
    </div>

  </AppLayout>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { apiFetch } from '@/services/api.js'
import AppLayout from '@/components/AppLayout.vue'
import AdminSidebar from '@/components/admin/AdminSidebar.vue'
import StatCard from '@/components/StatCard.vue'
import TrekStats from '@/components/admin/reports/TrekStats.vue'
import BookingStats from '@/components/admin/reports/BookingStats.vue'
import PopularTreks from '@/components/admin/reports/PopularTreks.vue'

// ── All-time reports ─────────────────────────────────────────────────────────

const reports = ref({
  treks: { easy: 0, moderate: 0, hard: 0 },
  bookings: { total_bookings: 0, booked: 0, cancelled: 0, completed: 0 },
  popular_treks: [],
})

const error = ref(null)
const isLoading = ref(false)
const isEmailing = ref(false)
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
  try {
    const response = await apiFetch('/api/admin/export/report')
    if (!response.ok) {
      error.value = 'Could not download report.'
      return
    }
    const blob = await response.blob()
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = 'report.csv'
    a.click()
    URL.revokeObjectURL(url)
  } catch {
    error.value = 'Could not connect to the server.'
  }
}

async function emailCsv() {
  isEmailing.value = true
  exportMessage.value = ''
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

// ── Monthly report ───────────────────────────────────────────────────────────

const now = new Date()
const selectedMonth = ref(now.getMonth() + 1)
const selectedYear = ref(now.getFullYear())
const monthlyReport = ref(null)
const monthlyError = ref(null)
const isMonthlyLoading = ref(false)

const months = [
  { value: 1,  label: 'January'   }, { value: 2,  label: 'February' },
  { value: 3,  label: 'March'     }, { value: 4,  label: 'April'    },
  { value: 5,  label: 'May'       }, { value: 6,  label: 'June'     },
  { value: 7,  label: 'July'      }, { value: 8,  label: 'August'   },
  { value: 9,  label: 'September' }, { value: 10, label: 'October'  },
  { value: 11, label: 'November'  }, { value: 12, label: 'December' },
]

const years = Array.from({ length: 5 }, (_, i) => now.getFullYear() - i)

async function loadMonthlyReport() {
  monthlyError.value = null
  monthlyReport.value = null
  isMonthlyLoading.value = true
  try {
    const response = await apiFetch(
      `/api/admin/reports/monthly?month=${selectedMonth.value}&year=${selectedYear.value}`
    )
    const data = await response.json()
    if (!response.ok) {
      monthlyError.value = data.error || 'Could not load monthly report.'
      return
    }
    monthlyReport.value = data
  } catch {
    monthlyError.value = 'Could not connect to the server.'
  } finally {
    isMonthlyLoading.value = false
  }
}

onMounted(loadReports)
</script>