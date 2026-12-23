<template>
  <DashboardLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>Manage Staff</template>

    <div class="d-flex justify-content-between align-items-center mb-3">
      <span class="text-muted small">Total: {{ staff.length }}</span>

      <input
        v-model="search"
        type="text"
        placeholder="Search Staff..."
      >

      <button class="btn btn-primary btn-sm" @click="createStaff">
        + Add Staff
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
        <StaffTable
          :staff="staff"
          @edit="editStaff"
          @delete="deleteStaff"
          @toggle-status="toggleStaffStatus"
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
import StaffTable from '@/components/admin/StaffTable.vue';
import { apiFetch } from '@/services/api.js';
import { debounce } from '@/utils/debounce';

const router = useRouter();

const staff = ref([]);
const search = ref('');
const error = ref(null);
const isLoading = ref(false);

async function loadStaff(searchTerm) {
  isLoading.value = true;
  error.value = null;

  try {

    await new Promise(resolve => setTimeout(resolve, 700)) //added for local demo only - remove in production.

    const response = await apiFetch(
      `/api/admin/staff?search=${searchTerm}`
    );
    
    const data = await response.json();
    if (!response.ok) {
      error.value = data.error || 'Could not load staff.';
      return;
    }

    staff.value = data;
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    isLoading.value = false;
  }
}

const debouncedLoadStaff = debounce(loadStaff, 500);

watch(search, (newSearch) => {
  debouncedLoadStaff(newSearch);
});

function createStaff() {
  router.push({
    name: 'CreateStaff',
  });
}

function editStaff(id) {
  router.push({
    name: 'EditStaff',
    params: { id },
  });
}

async function deleteStaff(id) {
  const staffId = Number(id);

  if (!window.confirm('Are you sure you want to delete this staff member?')) {
    return;
  }

  error.value = null;

  try {
    const response = await apiFetch(`/api/admin/staff/${staffId}`, {
      method: 'DELETE',
    });

    if (!response.ok) {
      const data = await response.json();
      error.value = data.error || 'Could not delete staff member.';
      return;
    }

    staff.value = staff.value.filter((member) => member.id !== staffId);    
  } catch {
    error.value = 'Could not connect to the server.';
  }
}

async function toggleStaffStatus(id) {
  const staffId = Number(id);

  error.value = null;

  try {
    const response = await apiFetch(
      `/api/admin/staff/${staffId}/status`,
      {
        method: 'PATCH',
      }
    );

    const data = await response.json();
    if (!response.ok) {
      error.value = data.error || 'Could not update staff status.';
      return;
    }

    const member = staff.value.find((staffMember) => staffMember.id === staffId);
    if (member) member.status = data.new_status;
  } catch {
    error.value = 'Could not connect to the server.';
  }
}

onMounted(() => {
  loadStaff(search.value);
});
</script>