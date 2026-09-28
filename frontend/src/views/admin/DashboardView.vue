<script setup>
import { ref, onMounted } from "vue";
import { apiFetch } from '@/services/api.js';
import StatCard from "@/components/admin/StatCard.vue";
import AppLayout from '@/components/AppLayout.vue';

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

async function loadDashboard() {
  const response = await apiFetch("/api/admin/dashboard");

  if (response.ok) {
    dashboard.value = await response.json();
  };
};

onMounted(loadDashboard);
</script>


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

    <template #page-title>Dashboard</template>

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