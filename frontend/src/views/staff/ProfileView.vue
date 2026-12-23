<template>
  <DashboardLayout>

    <template #sidebar>
      <StaffSidebar />
    </template>

    <template #page-title>My Profile</template>

    <div v-if="loading" class="text-center py-5">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div v-else class="row justify-content-center">
      <div class="col-md-7">

        <div v-if="error" class="alert alert-danger">{{ error }}</div>
        <div v-if="successMsg" class="alert alert-success">{{ successMsg }}</div>

        <div class="card shadow-sm mb-4">
          <div class="card-body">
            <h5 class="card-title mb-3">Account Info</h5>
            <p class="mb-1"><strong>Name:</strong> {{ profile.name }}</p>
            <p class="mb-1"><strong>Email:</strong> {{ profile.email }}</p>
            <p class="mb-0">
              <strong>Status:</strong>
              <span class="badge ms-1" :class="profile.status === 'active' ? 'bg-success' : 'bg-danger'">
                {{ profile.status }}
              </span>
            </p>
          </div>
        </div>

        <div class="card shadow-sm">
          <div class="card-body">
            <h5 class="card-title mb-3">Staff Details</h5>

            <form @submit.prevent="saveProfile">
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
                >
              </div>

              <div class="mb-3">
                <label class="form-label">Experience</label>
                <select class="form-select" v-model="form.experience">
                  <option value="">Select experience (optional)</option>
                  <option value="0-1 years">0 - 1 years</option>
                  <option value="1-2 years">1 - 2 years</option>
                  <option value="2-3 years">2 - 3 years</option>
                  <option value="3-5 years">3 - 5 years</option>
                  <option value="5-10 years">5 - 10 years</option>
                  <option value="10+ years">10+ years</option>
                </select>
              </div>

              <div class="mb-3">
                <label class="form-label">Specialization</label>
                <input
                  type="text"
                  class="form-control"
                  v-model="form.specialization"
                  placeholder="e.g. High Altitude, First Aid"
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
import StaffSidebar from '@/components/staff/StaffSidebar.vue';

const profile = ref({});
const form = reactive({ contact: '', experience: '', specialization: '' });
const loading = ref(true);
const saving = ref(false);
const error = ref('');
const successMsg = ref('');

async function fetchProfile() {
  loading.value = true;
  error.value = '';
  try {
    const response = await apiFetch('/api/staff/profile');
    const data = await response.json();
    if (!response.ok) {
      error.value = data.error || 'Failed to load profile.';
      return;
    }
    profile.value = data;
    form.contact = data.contact;
    form.experience = data.experience;
    form.specialization = data.specialization;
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
    const response = await apiFetch('/api/staff/profile', {
      method: 'PUT',
      body: JSON.stringify({
        contact: form.contact,
        experience: form.experience,
        specialization: form.specialization,
      }),
    });
    const data = await response.json();
    if (!response.ok) {
      error.value = data.error || 'Update failed.';
      return;
    }
    successMsg.value = data.message || 'Profile updated successfully.';
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    saving.value = false;
  }
}

onMounted(fetchProfile);
</script>