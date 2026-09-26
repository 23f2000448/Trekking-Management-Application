<script setup>
import { ref, onMounted } from "vue";
import { apiFetch } from '@/services/api.js';
import StatCard from "@/components/admin/StatCard.vue";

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
  <a href="/admin/manage/treks">Manage Treks</a>
  <br>
  <a href="/admin/manage/staff">Manage Staff</a>
  <div>
    <h1>Admin Dashboard</h1>
    
    <StatCard
    v-for="stat in stats"
    :title="stat.title"
    :value="dashboard[stat.key]"
    />
    <p>Booking Cards</p>
    
  </div>
</template>