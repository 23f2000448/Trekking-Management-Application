<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';

const router = useRouter();

const name = ref("");
const email = ref("");
const password = ref("");
const confirmPassword = ref("");
const error = ref("");

async function register() {
    error.value = "";

    if (password.value !== confirmPassword.value) {
        error.value = "Passwords do not match!";
        return;
    };

    try {
        const response = await fetch("/api/auth/register", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                name: name.value,
                email: email.value,
                password: password.value
            })
        });

        const data = await response.json();

        if (!response.ok) {
            error.value = data.error || "Registration failed. Please try again.";
            return;
        };

        router.push({ name: "Login" });
    } catch (err) {
        error.value = "Something went wrong. Please try again.";
    };
};
</script>

<template>
    <h1>This is registration page.</h1>

    <form @submit.prevent="register">
        <label for="name">Full Name:</label>
        <input
            type="text"
            id="name"
            v-model="name"
            required
            placeholder="John Doe"
        >

        <br><br>

        <label for="email">Email:</label>
        <input
            type="email"
            id="email"
            v-model="email"
            required
            placeholder="johndoe@gmail.com"
        >

        <br><br>

        <label for="password">Password:</label>
        <input
            type="password"
            id="password"
            v-model="password"
            required
            placeholder="Enter your password"
        >

        <br><br>

        <label for="confirm-password">Confirm Password:</label>
        <input
            type="password"
            id="confirm-password"
            v-model="confirmPassword"
            required
            placeholder="Confirm your password"
        >

        <br><br>

        <p v-if="error" style="color: red;">
            {{ error }}
        </p>

        <button type="submit">Register</button>
    </form>

    <p>
        Already have an account?
        <a href="/login">Login</a>
    </p>
</template>