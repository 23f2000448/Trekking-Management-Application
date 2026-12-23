<template>
  <DashboardLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>Manage Trekkers</template>

    <div class="d-flex justify-content-between align-items-center mb-3">
      <span class="text-muted small">Total: {{ trekkers.length }}</span>
      <input
        v-model="search"
        type="text"
        class="form-control w-auto"
        placeholder="Search Trekkers..."
      >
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
        <TrekkerTable
          :trekkers="trekkers"
          @toggle-status="toggleTrekkerStatus"
        />
      </div>
    </div>

  </DashboardLayout>
</template>

<script setup>
import { onMounted, ref, watch } from 'vue';

import DashboardLayout from '@/layouts/DashboardLayout.vue';
import AdminSidebar from '@/components/admin/AdminSidebar.vue';
import TrekkerTable from '@/components/admin/TrekkerTable.vue';
import { apiFetch } from '@/services/api.js';
import { debounce } from '@/utils/debounce';

const trekkers = ref([]);
const search = ref('');
const error = ref(null);
const isLoading = ref(false);

async function loadTrekkers(searchTerm) {
  isLoading.value = true;
  error.value = null;

  try {

    await new Promise(resolve => setTimeout(resolve, 700)) //only for local demo - remove in production

    const response = await apiFetch(
      `/api/admin/trekkers?search=${searchTerm}`
    );
    
    const data = await response.json();
    if (!response.ok) {
      error.value = data.error || 'Could not load trekkers.';
      return;
    }

    trekkers.value = data;
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    isLoading.value = false;
  }
}

async function toggleTrekkerStatus(id) {
  const trekkerId = Number(id);

  error.value = null;

  try {
    const response = await apiFetch(
      `/api/admin/trekkers/${trekkerId}/status`,
      {
        method: 'PATCH',
      }
    );

    const data = await response.json();
    if (!response.ok) {
      error.value = data.error || 'Could not update trekker status.';
      return;
    }

    const trekker = trekkers.value.find((trekker) => trekker.id === trekkerId);
    if (trekker) trekker.status = data.new_status;
  } catch {
    error.value = 'Could not connect to the server.';
  }
}

const debouncedLoadTrekkers = debounce(loadTrekkers, 500);

watch(search, (newSearch) => {
  debouncedLoadTrekkers(newSearch);
});

onMounted(() => {
  loadTrekkers(search.value);
});
</script>