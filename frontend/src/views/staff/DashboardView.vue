<template>
  <DashboardLayout>

    <template #sidebar>
      <StaffSidebar />
    </template>

    <template #page-title>Dashboard</template>

    <div v-if="error" class="alert alert-danger" role="alert">
      {{ error }}
    </div>

    <div v-if="isLoading" class="text-center my-4">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <h5 class="mb-3">Welcome, {{ name }}</h5>

    <div class="row g-3 mb-4">
      <div class="col-md-4" v-for="stat in stats" :key="stat.title">
        <StatCard :title="stat.title" :value="stat.value" />
      </div>
    </div>

    <div class="card shadow-sm">
      <div class="card-header">My Assigned Treks</div>
      <div class="card-body p-0">
        <AssignedTreksTable :treks="assignedTreks" @manage="manageTrek" />
      </div>
    </div>

  </DashboardLayout>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';

import { apiFetch } from '@/services/api.js';
import DashboardLayout from '@/layouts/DashboardLayout.vue';
import StatCard from '@/components/StatCard.vue';
import StaffSidebar from '@/components/staff/StaffSidebar.vue';
import AssignedTreksTable from '@/components/staff/AssignedTreksTable.vue';

const router = useRouter();
const assignedTreks = ref([]);
const error = ref(null);
const isLoading = ref(false);
const name = ref('');

const stats = computed(() => [
  { title: 'Assigned Treks', value: assignedTreks.value.length },
  {
    title: 'Open Treks',
    value: assignedTreks.value.filter((trek) => trek.status === 'open').length,
  },
  {
    title: 'Total Participants',
    value: assignedTreks.value.reduce((sum, trek) => sum + trek.registered_count, 0),
  },
])

async function loadDashboard() {
  isLoading.value = true;
  error.value = null;

  try {
    
    const response = await apiFetch('/api/staff/dashboard');

    const data = await response.json()
    if (!response.ok) {
      error.value = data.error || 'Could not load dashboard.'
      return;
    }

    assignedTreks.value = data.assigned_treks;
    name.value = data.name;
  } catch {
    error.value = 'Could not connect to the server.'
  } finally {
    isLoading.value = false;
  }
}

function manageTrek(id) {
  router.push({ name: 'StaffTrekDetail', params: { id } });
}

onMounted(loadDashboard)
</script>