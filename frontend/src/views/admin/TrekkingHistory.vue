<template>
  <DashboardLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>
      Trekking History
    </template>

    <div v-if="error" class="alert alert-danger" role="alert">
      {{ error }}
    </div>

    <div class="d-flex justify-content-end gap-2 mb-3">
      
      <div v-if="exportMessage" class="alert alert-success py-2 me-2 mb-0">
        {{ exportMessage }}
      </div>
      
      <button class="btn btn-outline-secondary btn-sm" @click="downloadCsv('/api/admin/export/history', 'trekking_history.csv')">
        Download CSV
      </button>
     
      <button class="btn btn-outline-primary btn-sm" :disabled="isEmailing" @click="emailCsv">
        {{ isEmailing ? 'Sending...' : 'Email CSV' }}
      </button>
    
    </div>

    <div v-if="isLoading" class="text-center my-4">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div v-else-if="!error">
      <TrekkingHistoryTable :history="history" />
    </div>

  </DashboardLayout>
</template>

<script setup>
import { ref, onMounted } from "vue";

import { apiFetch } from "@/services/api.js";
import DashboardLayout from "@/layouts/DashboardLayout.vue";
import AdminSidebar from "@/components/admin/AdminSidebar.vue";
import TrekkingHistoryTable from "@/components/admin/TrekkingHistoryTable.vue";


const history = ref([]);

const error = ref(null);
const isLoading = ref(false);

const isEmailing = ref(false);
const exportMessage = ref('');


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

  } catch {
    error.value = "Could not connect to the server.";
  } finally {
    isLoading.value = false;
  }
}

async function downloadCsv(endpoint, filename) {
  try {
    const response = await apiFetch(endpoint)
    if (!response.ok) {
      error.value = 'Could not download CSV.'
      return
    }
    const blob = await response.blob()
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = filename
    a.click()
    URL.revokeObjectURL(url)
  } catch {
    error.value = 'Could not connect to the server.'
  }
}

async function emailCsv() {
  isEmailing.value = true
  exportMessage.value = ''
  try {
    const response = await apiFetch('/api/admin/export/history/email', { method: 'POST' })
    const data = await response.json()
    if (!response.ok) {
      error.value = data.error || 'Could not send email.'
      return
    }
    exportMessage.value = data.message
  } catch {
    error.value = 'Could not connect to the server.'
  } finally {
    isEmailing.value = false
  }
}

onMounted(loadHistory);
</script>