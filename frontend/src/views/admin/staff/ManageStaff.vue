<template>
  <AppLayout>

    <template #sidebar>
      <li class="nav-item">
        <RouterLink class="nav-link text-white" to="/admin/dashboard">Dashboard</RouterLink>
      </li>
      <li class="nav-item">
        <RouterLink class="nav-link text-white" to="/admin/manage/treks">Treks</RouterLink>
      </li>
      <li class="nav-item">
        <RouterLink class="nav-link text-white" to="/admin/manage/staff">Staff</RouterLink>
      </li>
    </template>

    <template #page-title>Manage Staff</template>

    <div class="d-flex justify-content-between align-items-center mb-3">
      <h5 class="mb-0">All Staff</h5>
      <input type="text" placeholder="Search Staff..." v-model="search">
      <button class="btn btn-primary btn-sm" @click="createStaff">+ Add Staff</button>
    </div>

    <div class="card shadow-sm">
      <div class="card-body p-0">
        <StaffTable :staff="staff" @edit="editStaff" @delete="deleteStaff" @toggle-status="toggleStaffStatus"/>
      </div>
    </div>

  </AppLayout>
</template>

<script setup>
    import StaffTable from '@/components/admin/StaffTable.vue';
    import { ref, onMounted, watch } from 'vue';
    import { useRouter } from 'vue-router';
    import { apiFetch } from '@/services/api.js';
    import { debounce } from '@/utils/debounce';
    import AppLayout from '@/components/AppLayout.vue';

    const router = useRouter();
    const staff = ref([]);
    const search = ref("");

    async function loadStaff(search) {
        const response = await apiFetch(`/api/admin/staff?search=${search}`)

        if (response.ok) staff.value = await response.json();
    };

    const debouncedLoadStaff = debounce(loadStaff, 500);

    watch(search, (newSearch) => {
      debouncedLoadStaff(newSearch);
    });
    function createStaff() {
        router.push({ name: "CreateStaff" })
    };

    
    function editStaff(id) {
        router.push({
            name: "EditStaff",
            params: { id }
        })
    };

    async function deleteStaff(id) {

        id = Number(id);

        const response = await apiFetch(`/api/admin/staff/${id}`, {
            method: "DELETE",
        });

        const data = await response.json();

        if (response.ok) {
            staff.value = staff.value.filter(staff => staff.id !== id);
        };

    };

    async function toggleStaffStatus(id) {
    
      const response = await apiFetch(`/api/admin/staff/${id}/status`, {
        method: "PATCH",
      
      });

    const data = await response.json();

    if (response.ok) {
      const member = staff.value.find(s => s.id === id);
      if (member) {
        member.status = data.new_status;
      }
    }
  };

onMounted(() => {
  loadStaff(search.value)
});

</script>