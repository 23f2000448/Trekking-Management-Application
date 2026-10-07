<script setup>
import { ref, onMounted } from "vue";
import { apiFetch } from '@/services/api.js';
import StatCard from "@/components/admin/StatCard.vue";
import AppLayout from '@/components/AppLayout.vue';
import AdminSidebar from '@/components/admin/AdminSidebar.vue'

const dashboard = ref({
  total_users: 0,
  total_trekkers: 0,
  total_staff: 0,
  total_bookings: 0,
  total_treks: 0
});

const stats = [
  {
    title: "Total Users",
    key: "total_users"
  },
  {
    title: "Total Trekkers",
    key: "total_trekkers"
  },
  {
    title: "Total Staff",
    key: "total_staff"
  },
  {
    title: "Total Bookings",
    key: "total_bookings"
  },
  {
    title: "Total Treks",
    key: "total_treks"
  }
];

const error = ref(null);
const isLoading = ref(false);

async function loadDashboard() {
  isLoading.value = true;
  error.value = null;
  
  try {
    const response = await apiFetch("/api/admin/dashboard");

    if (response.ok) {
      dashboard.value = await response.json();
      return;
    }
    
    const data = await response.json();
    error.value = data.error || 'Could not load dashboard.';
  } catch (e) {
    error.value = 'Could not connect to the server.';
  } finally {
    isLoading.value = false;
  }
};

onMounted(loadDashboard);
</script>


<template>
  <AppLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>Dashboard</template>

    <div v-if="error" class="alert alert-danger" role="alert">
      {{ error }}
    </div>

    <div class="row g-3 mb-4">
      <div class="col-md-3" v-for="stat in stats" :key="stat.key">
        <StatCard :title="stat.title" :value="dashboard[stat.key]" />
      </div>
    </div>

    <div class="card shadow-sm">
      <div class="card-header">Recent Bookings</div>
      <div class="card-body text-muted">No bookings yet.</div>
    </div>

  </AppLayout>
</template>