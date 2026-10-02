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
        <table class="table mb-0">
          <thead>
            <tr>
              <th>ID</th>
              <th>Name</th>
              <th>Email</th>
              <th>Contact</th>
              <th>Status</th>
              <th>Actions</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="trekker in trekkers" :key="trekker.id">
              <td>{{ trekker.id }}</td>
              <td>{{ trekker.name }}</td>
              <td>{{ trekker.email }}</td>
              <td>{{ trekker.contact }}</td>
              <td>
                <span class="badge" :class="trekker.status === 'active' ? 'bg-success' : 'bg-secondary'">
                  {{ trekker.status }}
                </span>
              </td>
              <button class="btn btn-sm"
              :class="trekker.status === 'active' ? 'btn-warning' : 'btn-success'"
              @click="toggleTrekkerStatus(trekker.id)">
              {{ trekker.status === 'active' ? 'Blacklist' : 'Whitelist' }}
            </button>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

  </AppLayout>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import { apiFetch } from '@/services/api.js';
import { debounce } from '@/utils/debounce';
import AppLayout from '@/components/AppLayout.vue';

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