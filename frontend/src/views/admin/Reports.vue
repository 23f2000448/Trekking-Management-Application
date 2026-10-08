<template>
  <AppLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>
      Reports
    </template>

    <div v-if="error" class="alert alert-danger" role="alert">
      {{ error }}
    </div>

    <div v-if="isLoading" class="text-center my-4">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div v-else-if="!error" class="container-fluid">
      <div class="row g-4">

        <div class="col-12">
          <TrekStats :stats="reports.treks" />
        </div>

        <div class="col-12">
          <BookingStats :stats="reports.bookings" />
        </div>

        <div class="col-12">
          <PopularTreks :treks="reports.popular_treks" />
        </div>

      </div>
    </div>
    
  </AppLayout>
</template>

<script setup>
import { ref, onMounted } from "vue";

import { apiFetch } from "@/services/api.js";

import AppLayout from "@/components/AppLayout.vue";
import AdminSidebar from "@/components/admin/AdminSidebar.vue";

import TrekStats from "@/components/admin/reports/TrekStats.vue";
import BookingStats from "@/components/admin/reports/BookingStats.vue";
import PopularTreks from "@/components/admin/reports/PopularTreks.vue";


const reports = ref({
  treks: {
    easy: 0,
    moderate: 0,
    hard: 0,
  },

  bookings: {
    total_bookings: 0,
    booked: 0,
    cancelled: 0,
    completed: 0,
  },

  popular_treks: [],
});


const error = ref(null);
const isLoading = ref(false);


async function loadReports() {
  isLoading.value = true;
  error.value = null;

  try {
    const response = await apiFetch("/api/admin/reports");

    const data = await response.json();

    if (!response.ok) {
      error.value = data.error || "Could not load reports.";
      return;
    }

    reports.value = data;

  } catch (e) {
    error.value = "Could not connect to the server.";
  } finally {
    isLoading.value = false;
  }
}


onMounted(loadReports);
</script>