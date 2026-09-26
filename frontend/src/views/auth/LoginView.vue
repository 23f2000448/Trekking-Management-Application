<script setup>
    import { ref } from 'vue';
    import { useRouter } from 'vue-router';
    import { authStore } from '@/store/auth.js';

    const router = useRouter();
    const email = ref('');
    const password = ref('');
    const errorMessage = ref('');

    async function login() {
        errorMessage.value = '';

        const response = await fetch('/api/auth/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
            email: email.value,
            password: password.value,
            }),
        });

        const data = await response.json();

        if (response.ok) {
            authStore.login(data.token, data.user)
            router.push(`/${data.user.role}/dashboard`)
        } else errorMessage.value = data.error;
    };
</script>

<template>
  <form @submit.prevent="login">
    <h1>This is login page.</h1>

    <label for="email">Email: </label>
    <input type="email" v-model="email" id="email" required>
    <br><br>

    <label for="password">Password: </label>
    <input type="password" v-model="password" id="password" required>
    <br><br>

    <p v-if="errorMessage" style="color: red;">{{ errorMessage }}</p>

    <button type="submit">Login</button>
    <p>Don't have an account? <a href="/register">register</a></p>
  </form>
</template>