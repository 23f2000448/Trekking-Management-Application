<template>
    <button @click="router.back()">Back to previous page</button>
    <h1>Create a Trek</h1>

    <form @submit.prevent="addTrek">
        <label for="name">name: </label>
        <input type="text" required id="name" v-model="data.name">
        <br><br>
        <label for="location">Location: </label>
        <input type="text" required id="location" v-model="data.location">
        <br><br>
        <label for="difficulty">Difficulty: </label>
        <select name="difficulty" id="difficulty" v-model="data.difficulty">
            <option value="EASY">Easy</option>
            <option value="MEDIUM">Medium</option>
            <option value="HARD">Hard</option>
        </select>
        <br><br>
        <label for="duration">Duration(in days): </label>
        <input type="text" required id="duration" v-model="data.duration">
        <br><br>
        <label for="slots">Slots: </label>
        <input type="text" id="slots" required v-model="data.slots">
        <br><br>
        <label for="startDate">Start Date: </label>
        <input type="date" id="startDate" required v-model="data.startDate">
        <br><br>
        <label for="endDate">End Date: </label>
        <input type="date" id="endDate" required v-model="data.endDate">
        <br><br>
        <button type="submit">Create</button>
    </form>
</template>

<script setup>
    import { reactive } from 'vue';
    import { useRouter } from 'vue-router';

    const router = useRouter();
    const data = reactive({
        name: "",
        location: "",
        difficulty: "EASY",
        duration: "",
        slots: "",
        startDate: "",
        endDate: "",
    });

    async function addTrek() {
        const response = await fetch("/api/admin/manage/treks/create", {
            method: "POST",
            headers: {
                "Content-Type" : "application/json"
            },
            body: JSON.stringify(data)
        });

        console.log(response);
        console.log("response value ahead...")
        router.push({name: "ManageTreks" })
    };
</script>