<template>
  <AppLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>
      Manage Bookings
    </template>

    <div class="d-flex justify-content-between align-items-center mb-3">
      <span class="text-muted small">Total: {{ bookings.length }}</span>

      <div class="d-flex align-items-center gap-2">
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

  </AppLayout>
</template>

<script setup>
import { onMounted, ref, watch } from 'vue';

import AppLayout from '@/components/AppLayout.vue';
import AdminSidebar from '@/components/admin/AdminSidebar.vue';
import BookingTable from '@/components/admin/BookingTable.vue';
import { apiFetch } from '@/services/api.js';

const bookings = ref([]);
const status = ref('');
const error = ref(null);
const isLoading = ref(false);

async function loadBookings(selectedStatus) {
  isLoading.value = true;
  error.value = null;

  try {

    await new Promise(resolve => setTimeout(resolve, 700))

    const response = await apiFetch(
      `/api/admin/bookings?status=${selectedStatus}`
    );

    const data = await response.json();
    if (!response.ok) {
      error.value = data.error || 'Could not load bookings.';
      return;
    }
    
    bookings.value = data;
  } catch (e) {
    error.value = 'Could not connect to the server.';
  } finally {
    isLoading.value = false;
  }
}

watch(status, (newStatus) => {
  loadBookings(newStatus);
});

onMounted(() => {
  loadBookings(status.value);
});
</script>