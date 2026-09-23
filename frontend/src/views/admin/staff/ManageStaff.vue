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

    const router = useRouter();
    const staff = ref([]);

    async function loadStaff() {
        const response = await fetch("/api/admin/staff")

        if (response.ok) staff.value = await response.json();
        console.log(staff.value);
    };

    function createStaff() {
        router.push({ name: "CreateStaff" })
    };

    
    function editStaff(id) {
    router.push({
        name: "EditStaff",
        params: { id }
    })
    console.log(id);
    };

    async function deleteStaff(id) {

        id = Number(id);

        console.log("ID received by parent:", id);
        const response = await fetch(`/api/admin/staff/${id}`, {
            method: "DELETE",
        });

        const data = await response.json();
        console.log(data);

        if (response.ok) {
            staff.value = staff.value.filter(staff => staff.id !== id);
        };

    };

onMounted(loadStaff);
</script>