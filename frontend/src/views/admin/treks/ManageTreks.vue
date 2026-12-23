<template>
  <DashboardLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>Manage Treks</template>

    <div class="d-flex justify-content-between align-items-center mb-3">
      <span class="text-muted small">Total: {{ treks.length }}</span>

      <input
        type="text"
        v-model="search"
        placeholder="Search Treks..."
      >

      <button class="btn btn-primary btn-sm" @click="createTrek">
        + Add Trek
      </button>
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
        <TrekTable
          :treks="treks"
          @edit="editTrek"
          @delete="deleteTrek"
        />
      </div>
    </div>

  </DashboardLayout>
</template>


<script setup>
import { onMounted, ref, watch } from 'vue';
import { useRouter } from 'vue-router';

import DashboardLayout from '@/layouts/DashboardLayout.vue';
import AdminSidebar from '@/components/admin/AdminSidebar.vue';
import TrekTable from '@/components/admin/TrekTable.vue';
import { apiFetch } from '@/services/api.js';
import { debounce } from '@/utils/debounce';

const router = useRouter();

const treks = ref([]);
const search = ref('');
const error = ref(null);
const isLoading = ref(false);

async function loadTreks(searchTerm) {
  isLoading.value = true;
  error.value = null;

  try {

    await new Promise(resolve => setTimeout(resolve, 700)) //added for local demo only - remove in production.

    const response = await apiFetch(
      `/api/admin/treks?search=${searchTerm}`
    );
    
    const data = await response.json();
    if (!response.ok) {
      error.value = data.error || 'Could not load treks.';
      return;
    }

    treks.value = data;
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    isLoading.value = false;
  }
}

const debouncedLoadTreks = debounce(loadTreks, 500);

watch(search, (newSearch) => {
  debouncedLoadTreks(newSearch);
});

function editTrek(id) {
  router.push({
    name: 'EditTrek',
    params: { id },
  });
}

async function deleteTrek(id) {
  const trekId = Number(id);

  if (!window.confirm('Are you sure you want to delete this trek?')) {
    return;
  }

  error.value = null;

  try {
    const response = await apiFetch(`/api/admin/treks/${trekId}`, {
      method: 'DELETE',
    });

    if (!response.ok) {
      const data = await response.json();
      error.value = data.error || 'Could not delete the trek.';
      return;
    }

    treks.value = treks.value.filter((trek) => trek.id !== trekId);
  } catch {
    error.value = 'Could not connect to the server.';
  }
}

function createTrek() {
  router.push({
    name: 'CreateTrek',
  });
}

onMounted(() => {
  loadTreks(search.value);
});
</script>