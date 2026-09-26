<template>
    <h1>Manage Staff</h1>
   

    <StaffTable
    :staff="staff"
    @edit="editStaff"
    @delete="deleteStaff"
    />
    <br><br>
    <button @click="createStaff">Add New Staff</button>
</template>

<script setup>
    import StaffTable from '@/components/admin/StaffTable.vue';
    import { ref, onMounted } from 'vue';
    import { useRouter } from 'vue-router';
    import { apiFetch } from '@/services/api.js';

    const router = useRouter();
    const staff = ref([]);

    async function loadStaff() {
        const response = await apiFetch("/api/admin/staff")

        if (response.ok) staff.value = await response.json();
    };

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

onMounted(loadStaff);
</script>