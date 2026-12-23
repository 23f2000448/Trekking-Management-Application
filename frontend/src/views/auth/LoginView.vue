<template>
  <div class="p-3 d-flex align-items-center justify-content-center bg-light">
    <div class="card shadow-sm" style="width: 420px;">
      <div class="card-body p-4">

        <h4 class="card-title text-center mb-1">Trekking Management</h4>
        <p class="text-center text-muted mb-4">Login to your account</p>

        <form @submit.prevent="login">
          <div class="mb-3">
            <label for="email" class="form-label">Email</label>
            <input type="email" id="email" class="form-control" v-model="email" required placeholder="you@example.com">
          </div>

          <div class="mb-3">
            <label for="password" class="form-label">Password</label>
            <input type="password" id="password" class="form-control" v-model="password" required placeholder="Password">
          </div>

          <div v-if="errorMessage" class="alert alert-danger py-2">{{ errorMessage }}</div>

          <BaseButton type="submit" class="w-100" :loading="submitting">Login</BaseButton>
        </form>

        <p class="text-center text-muted small mt-3 mb-0">
          Don't have an account?
          <RouterLink to="/register">Register as Trekker</RouterLink>
        </p>

      </div>
    </div>
  </div>
</template>


<script setup>
import BaseButton from '@/components/base/BaseButton.vue';
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { useRoute } from 'vue-router';

import { apiFetch } from '@/services/api';
import { useAuthStore } from '@/stores/auth.js';

const route = useRoute();
const router = useRouter();
const submitting = ref(false);
const authStore = useAuthStore();

const email = ref('');
const password = ref('');
const errorMessage = ref('');

errorMessage.value = route.query.reason === 'deactivated'
  ? 'Your account has been deactivated.'
  : errorMessage.value;

async function login() {
  if (submitting.value) return;
  errorMessage.value = '';

  submitting.value = true;
  try {
    const response = await apiFetch('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify({
        email: email.value,
        password: password.value,
      }),
    });

    const data = await response.json();
    if (!response.ok) {
      errorMessage.value = data.error || 'Login failed. Please try again.';
      return;
    }

    authStore.login(data.token, data.user);
    router.push(`/${data.user.role}/dashboard`);
  } catch {
    errorMessage.value = 'Something went wrong. Please try again.';
  } finally {
    submitting.value = false;
  }
}
</script>