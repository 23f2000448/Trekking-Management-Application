<template>
    <button @click="router.back()">Back to previous page</button>

    <h1>{{ isEdit ? "Update Staff Details" : "Add New Staff" }}</h1>

    <form @submit.prevent="saveStaff">

        <label for="name">Full Name: </label>
        <input type="text" required id="name" v-model="data.name">
        <br><br>

        <label for="email">Email Address: </label>
        <input type="email" required id="email" v-model="data.email">
        <br><br>

        <label for="password">Password: </label>
        <input id="password" v-model="data.password">

        <br><br>

        <label for="experience">Experience: </label>
        <input type="text" required id="experience" v-model="data.experience">
        <br><br>

        <label for="specialization">Specialization: </label>
        <input type="text" required id="specialization" v-model="data.specialization">
        <br><br>

        <label for="contact">Contact: </label>
        <input type="tel" id="contact" v-model="data.contact">

        <button type="submit">
            {{ isEdit ? "Update" : "Add" }}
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
    email: "",
    password: "",
    experience: "",
    specialization: "",
    contact: "",
});

const isEdit = computed(function () {
    return !!route.params.id;
});

async function getStaff() {

    const response = await fetch(`/api/admin/staff/${route.params.id}`);

    if (!response.ok) {
        console.error("Failed to fetch staff detail.");
        return;
    }

    const result = await response.json();

    Object.assign(data, result);
}

async function saveStaff() {

    let response;

    if (isEdit.value) {

        response = await fetch(`/api/admin/staff/${route.params.id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

    } else {

        response = await fetch("/api/admin/staff", {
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
        router.push({ name: "ManageStaff" });
    } else {
        console.error(result.message);
    }
}

onMounted(function () {

    if (isEdit.value) {
        getStaff();
    }

});
</script>
