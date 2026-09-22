<template>
    <button @click="router.back()">Back to previous page</button>

    <h1>{{ isEdit ? "Update Trek" : "Create a Trek" }}</h1>

    <form @submit.prevent="saveTrek">

        <label for="name">Name: </label>
        <input type="text" required id="name" v-model="data.name">
        <br><br>

        <label for="location">Location: </label>
        <input type="text" required id="location" v-model="data.location">
        <br><br>

        <label for="difficulty">Difficulty: </label>
        <select id="difficulty" v-model="data.difficulty">
            <option value="easy">Easy</option>
            <option value="moderate">Moderate</option>
            <option value="hard">Hard</option>
        </select>
        <br><br>

        <label for="duration">Duration (in days): </label>
        <input type="text" required id="duration" v-model="data.duration">
        <br><br>

        <label for="slots">Slots: </label>
        <input type="text" required id="slots" v-model="data.slots">
        <br><br>

        <label for="startDate">Start Date: </label>
        <input type="date" required id="startDate" v-model="data.startDate">
        <br><br>

        <label for="endDate">End Date: </label>
        <input type="date" required id="endDate" v-model="data.endDate">
        <br><br>

        <button type="submit">
            {{ isEdit ? "Update" : "Create" }}
        </button>

    </form>
</template>

<script setup>
import { reactive, computed, onMounted } from 'vue';
import { useRouter, useRoute } from 'vue-router';

const router = useRouter();
const route = useRoute();

const data = reactive({
    name: "",
    location: "",
    difficulty: "easy",
    duration: "",
    slots: "",
    startDate: "",
    endDate: "",
});

const isEdit = computed(function () {
    return !!route.params.id;
});

async function getTrek() {

    const response = await fetch(`/api/admin/treks/${route.params.id}`);

    if (!response.ok) {
        console.error("Failed to fetch trek");
        return;
    }

    const result = await response.json();

    Object.assign(data, result);
    console.log(result.difficulty);
    console.log(data.difficulty);
}

async function saveTrek() {

    let response;

    if (isEdit.value) {

        response = await fetch(`/api/admin/treks/${route.params.id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

    } else {

        response = await fetch("/api/admin/treks", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });
    }

    const result = await response.json();

    if (response.ok) {
        console.log(result.message);
        router.push({ name: "ManageTreks" });
    } else {
        console.error(result.message);
    }
}

onMounted(function () {

    if (isEdit.value) {
        getTrek();
    }

});
</script>
