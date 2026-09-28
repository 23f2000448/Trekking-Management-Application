<template>
  <AppLayout>

    <template #sidebar>
      <li class="nav-item">
        <RouterLink class="nav-link text-white" to="/admin/dashboard">Dashboard</RouterLink>
      </li>
      <li class="nav-item">
        <RouterLink class="nav-link text-white" to="/admin/manage/treks">Treks</RouterLink>
      </li>
      <li class="nav-item">
        <RouterLink class="nav-link text-white" to="/admin/manage/staff">Staff</RouterLink>
      </li>
    </template>

    <template #page-title>{{ isEdit ? 'Edit Staff' : 'Add Staff' }}</template>

    <div class="card shadow-sm mx-auto" style="max-width: 600px;">
      <div class="card-body">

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
            <input type="text" class="form-control" v-model="data.experience" required placeholder="e.g. 5 years">
          </div>

          <div class="mb-3">
            <label class="form-label">Specialization</label>
            <input type="text" class="form-control" v-model="data.specialization" required placeholder="e.g. High Altitude, First Aid">
          </div>

          <div class="mb-3">
            <label class="form-label">Contact Number</label>
            <input type="tel" class="form-control" v-model="data.contact">
          </div>

          <div class="d-flex gap-2">
            <button type="button" class="btn btn-outline-secondary" @click="router.back()">Cancel</button>
            <button type="submit" class="btn btn-primary">{{ isEdit ? 'Update Staff' : 'Add Staff' }}</button>
          </div>
        </form>

      </div>
    </div>

  </AppLayout>
</template>

<script setup>
import { reactive, computed, onMounted } from 'vue';
import { useRouter, useRoute } from 'vue-router';
import { apiFetch } from '@/services/api.js';
import AppLayout from '@/components/AppLayout.vue'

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

    const response = await apiFetch(`/api/admin/staff/${route.params.id}`);

    if (!response.ok) {
        console.error("Failed to fetch staff detail.");
        return;
    };

    const result = await response.json();

    Object.assign(data, result);
};

async function saveStaff() {

    let response;

    if (isEdit.value) {

        response = await apiFetch(`/api/admin/staff/${route.params.id}`, {
            method: "PUT",
            body: JSON.stringify(data)
        });

    } else {

        response = await apiFetch("/api/admin/staff", {
            method: "POST",
            body: JSON.stringify(data)
        });
    };

    const result = await response.json();

    if (response.ok)
        router.push({ name: "ManageStaff" });
};

onMounted(function () {

    if (isEdit.value) {
        getStaff();
    };

});
</script>
