<template>
  <AppLayout>

    <template #sidebar>
      <li class="nav-item">
        <RouterLink class="nav-link text-white" to="/admin/dashboard">
          Dashboard
        </RouterLink>
      </li>

      <li class="nav-item">
        <RouterLink class="nav-link text-white" to="/admin/manage/treks">
          Treks
        </RouterLink>
      </li>

      <li class="nav-item">
        <RouterLink class="nav-link text-white" to="/admin/manage/staff">
          Staff
        </RouterLink>
      </li>

      <li class="nav-item">
        <RouterLink class="nav-link text-white" to="/admin/manage/trekkers">
          Trekkers
        </RouterLink>
      </li>

      <li class="nav-item">
        <RouterLink class="nav-link text-white" to="/admin/manage/bookings">
          Bookings
        </RouterLink>
      </li>
    </template>

    <template #page-title>
      Manage Bookings
    </template>

    <div class="d-flex justify-content-between align-items-center mb-3">
      <h5 class="mb-0">All Bookings</h5>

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

    <div class="card shadow-sm">
      <div class="card-body p-0">
        <BookingTable
          :bookings="bookings"
        />
      </div>
    </div>

  </AppLayout>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';

import BookingTable from '@/components/admin/BookingTable.vue';
import AppLayout from '@/components/AppLayout.vue';
import { apiFetch } from '@/services/api.js';

const bookings = ref([]);
const status = ref("")

async function loadBookings(status) {

  const response = await apiFetch(`/api/admin/bookings?status=${status}`);

  if (response.ok) {
    bookings.value = await response.json();
  }
}

watch(status, (newStatus) => {
  loadBookings(newStatus);
});

onMounted(() => {
  loadBookings(status.value);
});
</script>