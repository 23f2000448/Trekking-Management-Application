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
    </template>

    <template #page-title>Manage Treks</template>

    <div class="d-flex justify-content-between align-items-center mb-3">
      <h5 class="mb-0">All Treks</h5>

      <input
        type="text"
        v-model="search"
        placeholder="Search Treks..."
      >

      <button class="btn btn-primary btn-sm" @click="createTrek">
        + Add Trek
      </button>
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

  </AppLayout>
</template>

<script setup>

import TrekTable from '@/components/admin/TrekTable.vue';
import { ref, onMounted, watch } from 'vue';
import { useRouter } from 'vue-router';
import { apiFetch } from '@/services/api.js';
import { debounce } from '@/utils/debounce';
import AppLayout from '@/components/AppLayout.vue';

const router = useRouter();

const treks = ref([]);
const search = ref("");

async function loadTreks(search) {
    const response = await apiFetch(
        `/api/admin/treks?search=${search}`
    );

    if (response.ok) {
        treks.value = await response.json();
    }
};

const debouncedLoadTreks = debounce(loadTreks, 500);

watch(search, (newSearch) => {
    debouncedLoadTreks(newSearch);
});

function editTrek(id) {
    router.push({
        name: 'EditTrek',
        params: { id }
    });
}

async function deleteTrek(id) {
    id = Number(id);

    const response = await apiFetch(`/api/admin/treks/${id}`, {
        method: 'DELETE',
    });

    if (response.ok) {
        treks.value = treks.value.filter(trek => trek.id !== id);
    }
}

function createTrek() {
    router.push({ name: 'CreateTrek' });
}

onMounted(() => {
    loadTreks(search.value);
});
</script>