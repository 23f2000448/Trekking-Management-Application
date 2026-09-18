<script setup>
    import { ref } from 'vue';
    import { useRouter } from 'vue-router';

    const router = useRouter();

    const email = ref("");
    const password = ref("");
    
    async function login() {
        console.log("Logging in...")

        const response = await fetch("/api/auth/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                email:email.value,
                password:password.value
            }),
        });

        const data = await response.json();

        console.log(response)
        console.log(data)

        if (response.ok) {
            const role = data.user.role;

            router.push(`/${role}/dashboard`)
        };

    }
</script>

<template>
    <form @submit.prevent="login">
    <h1>This is login page.</h1>
    <label for="email">Email: </label>
    <input type="email" v-model="email" id="email">
    <br><br>
    <label for="password">password: </label>
    <input type="password" v-model="password" id="password" required>
    <br><br>
    <button type="submit">Login</button>
    <p>Don't have an account? <a href="/register">register</a></p>
    </form>
</template>