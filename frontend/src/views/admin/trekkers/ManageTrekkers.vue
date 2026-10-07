<template>
  <AppLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>Manage Trekkers</template>

    <div class="mb-3">
      <input
        v-model="search"
        type="text"
        placeholder="Search Trekkers..."
      >
    </div>

    <div v-if="error" class="alert alert-danger" role="alert">
      {{ error }}
    </div>

    <div class="card shadow-sm">
      <div class="card-body p-0">
        <TrekkerTable
          :trekkers="trekkers"
          @toggle-status="toggleTrekkerStatus"
        />
      </div>
    </div>

  </AppLayout>
</template>

<script setup>
import { onMounted, ref, watch } from 'vue';

import AppLayout from '@/components/AppLayout.vue';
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
    const response = await apiFetch(
      `/api/admin/trekkers?search=${searchTerm}`
    );

    if (response.ok) {
      trekkers.value = await response.json();
      return;
    }

    const data = await response.json();
    error.value = data.error || 'Could not load trekkers.';
  } catch (e) {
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

    if (response.ok) {
      const data = await response.json();

      const trekker = trekkers.value.find(
        (trekker) => trekker.id === trekkerId
      );

      if (trekker) {
        trekker.status = data.new_status;
      }

      return;
    }

    const data = await response.json();
    error.value = data.error || 'Could not update trekker status.';
  } catch (e) {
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