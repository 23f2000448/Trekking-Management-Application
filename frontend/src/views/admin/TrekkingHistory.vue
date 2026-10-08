<template>
  <AppLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>
      Trekking History
    </template>

    <div v-if="error" class="alert alert-danger" role="alert">
      {{ error }}
    </div>

    <div v-if="isLoading" class="text-center my-4">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div v-else-if="!error">
      <TrekkingHistoryTable :history="history" />
    </div>

  </AppLayout>
</template>

<script setup>
import { ref, onMounted } from "vue";

import { apiFetch } from "@/services/api.js";
import AppLayout from "@/components/AppLayout.vue";
import AdminSidebar from "@/components/admin/AdminSidebar.vue";
import TrekkingHistoryTable from "@/components/admin/history/TrekkingHistoryTable.vue";


const history = ref([]);

const error = ref(null);
const isLoading = ref(false);


async function loadHistory() {
  isLoading.value = true;
  error.value = null;

  try {
    const response = await apiFetch("/api/admin/trekking-history");

    const data = await response.json();

    if (!response.ok) {
      error.value = data.error || "Could not load trekking history.";
      return;
    }

    history.value = data;

  } catch (e) {
    error.value = "Could not connect to the server.";
  } finally {
    isLoading.value = false;
  }
}


onMounted(loadHistory);
</script>