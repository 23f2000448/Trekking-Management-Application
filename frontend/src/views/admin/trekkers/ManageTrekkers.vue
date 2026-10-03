<template>
  <AppLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>Manage Trekkers</template>

    <div class="mb-3">
      <input
        type="text"
        v-model="search"
        placeholder="Search Trekkers..."
      >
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
import { ref, onMounted, watch } from 'vue';
import { apiFetch } from '@/services/api.js';
import { debounce } from '@/utils/debounce';
import AppLayout from '@/components/AppLayout.vue';
import AdminSidebar from '@/components/admin/AdminSidebar.vue';
import TrekkerTable from '@/components/admin/TrekkerTable.vue';

const trekkers = ref([]);
const search = ref("");

async function loadTrekkers(search) {
  const response = await apiFetch(
    `/api/admin/trekkers?search=${search}`
  );

  if (response.ok) {
    trekkers.value = await response.json();
  }
}

async function toggleTrekkerStatus(id) {
  const response = await apiFetch(`/api/admin/trekkers/${id}/status`, {
    method: "PATCH",
  });

  const data = await response.json();

  if (response.ok) {
    const trekker = trekkers.value.find(t => t.id === id);
    if (trekker) {
      trekker.status = data.new_status;
    }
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