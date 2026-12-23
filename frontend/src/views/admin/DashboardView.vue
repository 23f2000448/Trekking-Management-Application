<template>
  <DashboardLayout>

    <template #sidebar>
      <AdminSidebar />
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

    <div class="row g-3 mb-4">
      <div class="col-md-3" v-for="stat in stats" :key="stat.key">
        <StatCard :title="stat.title" :value="dashboard[stat.key]" />
      </div>
    </div>

    <div class="card shadow-sm">
      <div class="card-header">Recent Bookings</div>
      <BookingTable :bookings="recentBookings" />
    </div>

  </DashboardLayout>
</template>


<script setup>
import { ref, onMounted } from "vue";
import { apiFetch } from '@/services/api.js';
import StatCard from "@/components/StatCard.vue";
import DashboardLayout from '@/layouts/DashboardLayout.vue';
import AdminSidebar from '@/components/admin/AdminSidebar.vue'
import BookingTable from "@/components/admin/BookingTable.vue";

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
const recentBookings = ref([]);
const limit = ref(5);

async function loadDashboard() {
  isLoading.value = true;
  error.value = null;
  
  try {

    await new Promise(resolve => setTimeout(resolve, 700)) // only for local demo - remove in production

    const response = await apiFetch("/api/admin/dashboard");
    
    const data = await response.json();
    if (!response.ok) {
      error.value = data.error || 'Could not load dashboard.';
      return;
    }
    
    dashboard.value = data;

    const bookingsResponse = await apiFetch(`/api/admin/bookings?limit=${limit.value}`)
    
    const bookingsData = await bookingsResponse.json();
    if (!bookingsResponse.ok) {
      error.value = bookingsData.error || 'Could not load dashboard'
      return;
    }

    recentBookings.value = bookingsData;
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    isLoading.value = false;
  }
};

onMounted(loadDashboard);
</script>