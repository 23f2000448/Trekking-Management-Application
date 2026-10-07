<template>
  <AppLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>Manage Staff</template>

    <div class="d-flex justify-content-between align-items-center mb-3">
      <h5 class="mb-0">All Staff</h5>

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

  </AppLayout>
</template>

<script setup>
import { onMounted, ref, watch } from 'vue';
import { useRouter } from 'vue-router';

import AppLayout from '@/components/AppLayout.vue';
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
    const response = await apiFetch(
      `/api/admin/staff?search=${searchTerm}`
    );

    if (response.ok) {
      staff.value = await response.json();
      return;
    }

    const data = await response.json();
    error.value = data.error || 'Could not load staff.';
  } catch (e) {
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

  error.value = null;

  try {
    const response = await apiFetch(`/api/admin/staff/${staffId}`, {
      method: 'DELETE',
    });

    if (response.ok) {
      staff.value = staff.value.filter(
        (member) => member.id !== staffId
      );
      return;
    }

    const data = await response.json();
    error.value = data.error || 'Could not delete staff member.';
  } catch (e) {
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

    if (response.ok) {
      const data = await response.json();

      const member = staff.value.find(
        (staffMember) => staffMember.id === staffId
      );

      if (member) {
        member.status = data.new_status;
      }

      return;
    }

    const data = await response.json();
    error.value = data.error || 'Could not update staff status.';
  } catch (e) {
    error.value = 'Could not connect to the server.';
  }
}

onMounted(() => {
  loadStaff(search.value);
});
</script>
