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

    <template #page-title>{{ isEdit ? 'Edit Trek' : 'Create Trek' }}</template>

    <div class="card shadow-sm mx-auto" style="max-width: 600px;">
      <div class="card-body">

        <form @submit.prevent="saveTrek">
          <div class="mb-3">
            <label class="form-label">Trek Name</label>
            <input type="text" class="form-control" v-model="data.name" required>
          </div>

          <div class="mb-3">
            <label class="form-label">Location</label>
            <input type="text" class="form-control" v-model="data.location" required>
          </div>

          <div class="mb-3">
            <label class="form-label">Difficulty</label>
            <select class="form-select" v-model="data.difficulty">
              <option value="easy">Easy</option>
              <option value="moderate">Moderate</option>
              <option value="hard">Hard</option>
            </select>
          </div>

          <div class="row">
            <div class="col mb-3">
              <label class="form-label">Duration (days)</label>
              <input type="number" class="form-control" v-model="data.duration" required>
            </div>
            <div class="col mb-3">
              <label class="form-label">Available Slots</label>
              <input type="number" class="form-control" v-model="data.slots" required>
            </div>
          </div>

          <div class="row">
            <div class="col mb-3">
              <label class="form-label">Start Date</label>
              <input type="date" class="form-control" v-model="data.startDate" required>
            </div>
            <div class="col mb-3">
              <label class="form-label">End Date</label>
              <input type="date" class="form-control" v-model="data.endDate" required>
            </div>
          </div>

          <div class="d-flex gap-2">
            <button type="button" class="btn btn-outline-secondary" @click="router.back()">Cancel</button>
            <button type="submit" class="btn btn-primary">{{ isEdit ? 'Update Trek' : 'Create Trek' }}</button>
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
    location: "",
    difficulty: "easy",
    duration: "",
    slots: "",
    startDate: "",
    endDate: "",
});

const isEdit = computed(function () {
    return !!route.params.id;
});

async function getTrek() {

    const response = await apiFetch(`/api/admin/treks/${route.params.id}`);

    if (!response.ok) {
        console.error("Failed to fetch trek");
        return;
    };

    const result = await response.json();

    Object.assign(data, result);
};

async function saveTrek() {

    let response;

    if (isEdit.value) {

        response = await apiFetch(`/api/admin/treks/${route.params.id}`, {
            method: "PUT",
            body: JSON.stringify(data)
        });

    } else {

        response = await apiFetch("/api/admin/treks", {
            method: "POST",
            body: JSON.stringify(data)
        });
    };

    const result = await response.json();

    if (response.ok)
        router.push({ name: "ManageTreks" });
};

onMounted(function () {

    if (isEdit.value) {
        getTrek();
    }

});
</script>
