<template>

  <DashboardLayout>
    <template #sidebar>
      <TrekkerSidebar />
    </template>

    <template #page-title>Dashboard</template>

    <div v-if="error" class="alert alert-danger">{{ error }}</div>

    <div v-if="isLoading" class="text-center my-4">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div class="row g-3 mb-4">
      <div
        v-for="stat in stats"
        :key="stat.title"
        class="col-md-4"
      >
        <StatCard :title="stat.title" :value="stat.value" />
      </div>
    </div>
    
    <div class="d-flex justify-content-end mb-3">
      <div v-if="exportMessage" class="alert alert-success py-2 me-3 mb-0">
        {{ exportMessage }}
      </div>
      
      <button class="btn btn-outline-secondary btn-sm" @click="downloadCsv('/api/trekker/export/download', 'my_history.csv')">
        Download CSV
      </button>

      <button class="btn btn-outline-secondary btn-sm" :disabled="isExporting" @click="exportHistory">
        {{ isExporting ? 'Exporting...' : 'Export My History' }}
      </button>
    </div>

    <AvailableTreksTable
      :treks="treks"
      :bookingId="bookingId"
      @book="bookTrek"
    />

    <BookingsTable
      :bookings="bookings"
      :cancellingId="cancellingId"
      @cancel="cancelBooking"
    />
  </DashboardLayout>
  
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { apiFetch } from '@/services/api.js';
import DashboardLayout from '@/layouts/DashboardLayout.vue';
import StatCard from '@/components/StatCard.vue';
import TrekkerSidebar from '@/components/trekker/TrekkerSidebar.vue';
import AvailableTreksTable from '@/components/trekker/AvailableTreksTable.vue';
import BookingsTable from '@/components/trekker/BookingsTable.vue';

const treks = ref([]);
const bookings = ref([]);
const isLoading = ref(false);
const error = ref('');
const bookingId = ref(null);
const cancellingId = ref(null);
const isExporting = ref(false);
const exportMessage = ref('');

const stats = computed(() => [
  { title: 'Available Treks', value: treks.value.length },
  {
    title: 'My Bookings',
    value: bookings.value.filter((b) => b.status === 'booked').length,
  },
  {
    title: 'Completed Treks',
    value: bookings.value.filter((b) => b.status === 'completed').length,
  },
]);

async function loadData() {
  isLoading.value = true;
  error.value = '';

  try {
    const [treksResponse, bookingsResponse] = await Promise.all([
      apiFetch('/api/trekker/treks'),
      apiFetch('/api/trekker/bookings'),
    ]);

    const treksData = await treksResponse.json();
    const bookingsData = await bookingsResponse.json();

    if (!treksResponse.ok) {
      error.value = treksData.error || 'Failed to load treks.';
      return;
    }

    if (!bookingsResponse.ok) {
      error.value = bookingsData.error || 'Failed to load bookings.';
      return;
    }

    treks.value = treksData;
    bookings.value = bookingsData;
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    isLoading.value = false;
  }
}

async function bookTrek(id) {
  bookingId.value = id;
  error.value = '';

  try {
    const response = await apiFetch(`/api/trekker/treks/${id}/book`, {
      method: 'POST',
    });

    const data = await response.json();

    if (!response.ok) {
      error.value = data.error || 'Booking failed.';
      return;
    }

    await loadData();
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    bookingId.value = null;
  }
}

async function cancelBooking(id) {
  if (!window.confirm('Cancel this booking?')) {
    return;
  }

  cancellingId.value = id;
  error.value = '';

  try {
    const response = await apiFetch(`/api/trekker/bookings/${id}/cancel`, {
      method: 'PUT',
    });

    const data = await response.json();

    if (!response.ok) {
      error.value = data.error || 'Cancellation failed.';
      return;
    }

    await loadData();
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    cancellingId.value = null;
  }
}

async function exportHistory() {
  isExporting.value = true;
  exportMessage.value = '';

  try {
    const response = await apiFetch('/api/trekker/export-history', {
      method: 'POST',
    })
    const data = await response.json()

    if (!response.ok) {
      error.value = data.error || 'Export failed.';
      return;
    }
    exportMessage.value = data.message;
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    isExporting.value = false;
  }

}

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

onMounted(loadData);
</script>