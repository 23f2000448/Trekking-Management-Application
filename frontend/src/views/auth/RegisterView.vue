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
  <div class="min-vh-100 d-flex align-items-center justify-content-center bg-light">
    <div class="card shadow-sm" style="width: 420px;">
      <div class="card-body p-4">

        <h4 class="card-title text-center mb-1">Create Account</h4>
        <p class="text-center text-muted mb-4">Register as a Trekker</p>

        <form @submit.prevent="register">
          <div class="mb-3">
            <label for="name" class="form-label">Full Name</label>
            <input type="text" id="name" class="form-control" v-model="name" required placeholder="John Doe">
          </div>

          <div class="mb-3">
            <label for="email" class="form-label">Email</label>
            <input type="email" id="email" class="form-control" v-model="email" required placeholder="you@example.com">
          </div>

          <div class="mb-3">
            <label for="password" class="form-label">Password</label>
            <input type="password" id="password" class="form-control" v-model="password" required placeholder="Password">
          </div>

          <div class="mb-3">
            <label for="confirm-password" class="form-label">Confirm Password</label>
            <input type="password" id="confirm-password" class="form-control" v-model="confirmPassword" required placeholder="Confirm Password">
          </div>

          <div v-if="error" class="alert alert-danger py-2">{{ error }}</div>

          <button type="submit" class="btn btn-primary w-100">Register</button>
        </form>

        <p class="text-center text-muted small mt-3 mb-0">
          Already have an account?
          <RouterLink to="/login">Login here</RouterLink>
        </p>

      </div>
    </div>
  </div>
</template>