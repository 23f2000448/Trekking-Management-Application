<template>
  <DashboardLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>{{ isEdit ? 'Edit Staff' : 'Add Staff' }}</template>

    <div class="card shadow-sm mx-auto" style="max-width: 600px;">
      <div class="card-body">

        <div v-if="loadError" class="alert alert-danger" role="alert">
          {{ loadError }}
        </div>

        <div v-if="saveError" class="alert alert-danger" role="alert">
          {{ saveError }}
        </div>

        <form @submit.prevent="saveStaff">
          <div class="mb-3">
            <label class="form-label">Full Name</label>
            <input type="text" class="form-control" v-model="data.name" required>
          </div>

          <div class="mb-3">
            <label class="form-label">Email Address</label>
            <input type="email" class="form-control" v-model="data.email" required>
          </div>

          <div class="mb-3">
            <label class="form-label">Password</label>
            <input type="password" class="form-control" v-model="data.password">
          </div>

          <div class="mb-3">
            <label class="form-label">Experience</label>
            <select class="form-select" v-model="data.experience">
              <option value="" selected>Select experience (optional)</option>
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
            <input type="text" class="form-control" v-model="data.specialization" required placeholder="e.g. High Altitude, First Aid">
          </div>

          <div class="mb-3">
            <label class="form-label">Contact Number</label>
            <input 
              type="tel" 
              class="form-control" 
              v-model="data.contact"
              pattern="[0-9]{10}"
              maxlength="10"
              placeholder="10-digit number"
              @input="data.contact = data.contact.replace(/[^0-9]/g, '')"
            >
          </div>

          <div class="d-flex gap-2">
            <button type="button" class="btn btn-outline-secondary" @click="router.back()">Cancel</button>
            <button type="submit" class="btn btn-primary">{{ isEdit ? 'Update Staff' : 'Add Staff' }}</button>
          </div>
        </form>

      </div>
    </div>

  </DashboardLayout>
</template>

<script setup>
import { computed, onMounted, reactive, ref } from 'vue';
import { useRoute, useRouter } from 'vue-router';

import DashboardLayout from '@/layouts/DashboardLayout.vue';
import AdminSidebar from '@/components/admin/AdminSidebar.vue';
import { apiFetch } from '@/services/api.js';


const router = useRouter();
const route = useRoute();

const data = reactive({
  name: '',
  email: '',
  password: '',
  experience: '',
  specialization: '',
  contact: '',
});

const loadError = ref(null);
const saveError = ref(null);

const isEdit = computed(function () {
  return !!route.params.id;
});

async function getStaff() {
  loadError.value = null;

  try {
    const response = await apiFetch(
      `/api/admin/staff/${route.params.id}`
    );

    const result = await response.json();

    if (!response.ok) {
      loadError.value = result.error || 'Could not load staff.';
      return;
    }

    Object.assign(data, result);
  } catch {
    loadError.value = 'Could not connect to the server.';
  }
}

async function saveStaff() {
  saveError.value = null;

  try {
    let response;

    if (isEdit.value) {
      response = await apiFetch(`/api/admin/staff/${route.params.id}`, {
        method: 'PUT',
        body: JSON.stringify(data),
      });
    } else {
      response = await apiFetch('/api/admin/staff', {
        method: 'POST',
        body: JSON.stringify(data),
      });
    }

    const result = await response.json();

    if (!response.ok) {
      saveError.value = result.error || 'Could not save staff member.';
      return;
    }

    router.push({ name: 'ManageStaff' });
  } catch {
    saveError.value = 'Could not connect to the server.';
  }
}

onMounted(function () {
  if (isEdit.value) {
    getStaff();
  }
});
</script>