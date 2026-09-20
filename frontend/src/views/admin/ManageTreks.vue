<template>
    <h1>Manage Treks</h1>
    <span><button @click="">Add New Trek</button></span>

    <DataTable
    :treks="treks"
    @edit="editTreks"
    @delete="deleteTreks"
    />
</template>

<script setup>
import DataTable from '@/components/admin/DataTable.vue';
import { ref, onMounted } from 'vue';


const treks = ref([]);

async function loadTreks() {
    const response = await fetch("/api/admin/manage/treks");
    
    if (response.ok) {
        treks.value = await response.json();
    }

    console.log(treks.value);
};

function editTreks(id) {
    console.log(id);
}

async function deleteTreks(id) {

    id = Number(id);

    console.log("ID received by parent:", id);
    const response = await fetch(`/api/admin/manage/treks/${id}`, {
        method: "DELETE",
    });

    const data = await response.json();
    console.log(data);

    if (response.ok) {
        treks.value = treks.value.filter(trek => trek.id !== id);
    };
        

};

onMounted(loadTreks);
</script>