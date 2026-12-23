<template>
  <DashboardLayout>

    <template #sidebar>
      <TrekkerSidebar />
    </template>

    <template #page-title>My Profile</template>

    <div v-if="loading" class="text-center py-5">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div v-else class="row justify-content-center">
      <div class="col-md-6">
        <div v-if="error" class="alert alert-danger">{{ error }}</div>
        <div v-if="successMsg" class="alert alert-success">{{ successMsg }}</div>

        <div class="card shadow-sm mb-4">
          <div class="card-body">
            <h5 class="card-title mb-3">Account Info</h5>
            <p class="mb-0"><strong>Email:</strong> {{ profile.email }}</p>
          </div>
        </div>

        <div class="card shadow-sm">
          <div class="card-body">
            <h5 class="card-title mb-3">Edit Profile</h5>
            <form @submit.prevent="saveProfile">
              <div class="mb-3">
                <label class="form-label">Name</label>
                <input
                  type="text"
                  class="form-control"
                  v-model="form.name"
                  minlength="2"
                  maxlength="120"
                  placeholder="Your name"
                  required
                />
              </div>
              <div class="mb-3">
                <label class="form-label">Contact Number</label>
                <input
                  type="tel"
                  class="form-control"
                  v-model="form.contact"
                  pattern="[0-9]{10}"
                  maxlength="10"
                  placeholder="10-digit number"
                  @input="form.contact = form.contact.replace(/[^0-9]/g, '')"
                />
              </div>
              <button type="submit" class="btn btn-primary" :disabled="saving">
                {{ saving ? 'Saving...' : 'Save Changes' }}
              </button>
            </form>
          </div>
        </div>
      </div>
    </div>

  </DashboardLayout>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue';
import { apiFetch } from '@/services/api.js';
import DashboardLayout from '@/layouts/DashboardLayout.vue';
import TrekkerSidebar from '@/components/trekker/TrekkerSidebar.vue';

const profile = ref({});
const form = reactive({ name: '', contact: '' });
const loading = ref(true);
const saving = ref(false);
const error = ref('');
const successMsg = ref('');

async function fetchProfile() {
  loading.value = true;
  error.value = '';

  try {
    const response = await apiFetch('/api/trekker/profile');
    const data = await response.json();

    if (!response.ok) {
      error.value = data.error || 'Failed to load profile.';
      return;
    }

    profile.value = data;
    form.name = data.name;
    form.contact = data.contact;
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    loading.value = false;
  }
}

async function saveProfile() {
  error.value = '';
  successMsg.value = '';
  saving.value = true;

  try {
    const response = await apiFetch('/api/trekker/profile', {
      method: 'PUT',
      body: JSON.stringify({ name: form.name, contact: form.contact }),
    });

    const data = await response.json();

    if (!response.ok) {
      error.value = data.error || 'Update failed.';
      return;
    }

    profile.value.name = form.name;  // keep displayed email in sync
    successMsg.value = data.message || 'Profile updated successfully.';
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    saving.value = false;
  }
}

onMounted(fetchProfile);
</script>