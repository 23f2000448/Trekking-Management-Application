<template>
  <DashboardLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>
      Manage Bookings
    </template>

    <div class="d-flex justify-content-between align-items-center mb-3">
      <span class="text-muted small">Total: {{ bookings.length }}</span>

      <div class="d-flex align-items-center gap-2">
        <input
          v-model="search"
          type="text"
          class="form-control"
          style="width: 200px"
          placeholder="Search bookings..."
        >
        <label for="statusFilter" class="mb-0">
          Status:
        </label>

        <select
          id="statusFilter"
          v-model="status"
          class="form-select"
          style="width: 180px"
        >
          <option value="">All</option>
          <option value="booked">Booked</option>
          <option value="cancelled">Cancelled</option>
          <option value="completed">Completed</option>
        </select>
        
        <button class="btn btn-outline-secondary btn-sm" @click="downloadCsv('/api/admin/export/bookings', 'bookings.csv')">
          Download CSV
        </button>

        <button class="btn btn-outline-primary btn-sm" :disabled="isEmailing" @click="emailCsv">
          {{ isEmailing ? 'Sending...' : 'Email CSV' }}
        </button>
      
      </div>
    </div>

    <div v-if="error" class="alert alert-danger" role="alert">
      {{ error }}
    </div>

    <div v-if="isLoading" class="text-center my-4">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div class="card shadow-sm">
      <div class="card-body p-0">
        <BookingTable :bookings="bookings" />
      </div>
    </div>

  </DashboardLayout>
</template>

<script setup>
import { onMounted, ref, watch } from 'vue';

import DashboardLayout from '@/layouts/DashboardLayout.vue';
import AdminSidebar from '@/components/admin/AdminSidebar.vue';
import BookingTable from '@/components/admin/BookingTable.vue';
import { apiFetch } from '@/services/api.js';
import { debounce } from '@/utils/debounce';

const bookings = ref([]);
const status = ref('');
const search = ref('');
const error = ref(null);
const isLoading = ref(false);
const isEmailing = ref(false);
const exportMessage = ref('');

async function loadBookings(selectedStatus, searchTerm = '') {
  isLoading.value = true;
  error.value = null;

  try {

    await new Promise(resolve => setTimeout(resolve, 700))

    const response = await apiFetch(
      `/api/admin/bookings?status=${selectedStatus}&search=${searchTerm}`
    );

    const data = await response.json();
    if (!response.ok) {
      error.value = data.error || 'Could not load bookings.';
      return;
    }
    
    bookings.value = data;
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    isLoading.value = false;
  }
}

const debouncedLoadBookings = debounce((s) => loadBookings(status.value, s), 500);

async function downloadCsv(endpoint, filename) {
  try {
    const response = await apiFetch(endpoint)
    if (!response.ok) {
      error.value = 'Could not download CSV.'
      return
    }
    const blob = await response.blob()
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = filename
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
    const response = await apiFetch('/api/admin/export/bookings/email', { method: 'POST' })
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

watch(status, (newStatus) => {
  loadBookings(newStatus, search.value);
});

watch(search, (newSearch) => {
  debouncedLoadBookings(newSearch);
});

onMounted(() => {
  loadBookings(status.value);
});


</script>