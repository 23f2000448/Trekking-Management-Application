<template>
    <h1>Manage Treks</h1>
   

    <DataTable
    :treks="treks"
    @edit="editTrek"
    @delete="deleteTrek"
    />

    <button @click="createTrek">Add New Trek</button>
</template>

<script setup>
import DataTable from '@/components/admin/TrekTable.vue';
import { ref, onMounted } from 'vue';
import { useRouter } from "vue-router";

const router = useRouter();
const treks = ref([]);

async function loadTreks() {
    const response = await fetch("/api/admin/treks");
    
    if (response.ok) {
        treks.value = await response.json();
    }

    console.log(treks.value);
};

function editTrek(id) {
    router.push({
        name: "EditTrek",
        params: { id }
    })
    console.log(id);
}

async function deleteTrek(id) {

    id = Number(id);

    console.log("ID received by parent:", id);
    const response = await fetch(`/api/admin/treks/${id}`, {
        method: "DELETE",
    });

    const data = await response.json();
    console.log(data);

    if (response.ok) {
        treks.value = treks.value.filter(trek => trek.id !== id);
    };
        

};

function createTrek() {
    console.log("working...")
    router.push({ name: "CreateTrek" })
}

onMounted(loadTreks);
</script>