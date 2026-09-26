<template>
    <h1>Manage Treks</h1>
   

    <TrekTable
    :treks="treks"
    @edit="editTrek"
    @delete="deleteTrek"
    />

    <button @click="createTrek">Add New Trek</button>
</template>

<script setup>
    import TrekTable from '@/components/admin/TrekTable.vue';
    import { ref, onMounted } from 'vue';
    import { useRouter } from "vue-router";
    import { apiFetch } from '@/services/api.js';

    const router = useRouter();
    const treks = ref([]);

    async function loadTreks() {
        const response = await apiFetch("/api/admin/treks");
        
        if (response.ok) {
            treks.value = await response.json();
        }

    };

    function editTrek(id) {
        router.push({
            name: "EditTrek",
            params: { id }
        })
    };

    async function deleteTrek(id) {

        id = Number(id);

        const response = await apiFetch(`/api/admin/treks/${id}`, {
            method: "DELETE",
        });

        const data = await response.json();

        if (response.ok) {
            treks.value = treks.value.filter(trek => trek.id !== id);
        };
            

    };

    function createTrek() {
        router.push({ name: "CreateTrek" })
    }

onMounted(loadTreks);
</script>