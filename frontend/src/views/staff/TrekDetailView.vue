
<template>
  <DashboardLayout>

    <template #sidebar>
      <StaffSidebar />
    </template>

    <template #page-title>
      Trek Details
    </template>

    <button class="btn btn-outline-secondary mb-3" @click="router.back()">
      &larr; Back
    </button>

    <div v-if="loading" class="text-center py-5">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div v-else-if="error && !trek" class="alert alert-danger">
      {{ error }}
    </div>

    <template v-else-if="trek">
      <h2 class="mb-1">{{ trek.name }}</h2>

      <p class="text-muted mb-4">
        {{ trek.location }} — {{ trek.difficulty }}
      </p>

      <div v-if="error" class="alert alert-danger">
        {{ error }}
      </div>

      <div v-if="successMsg" class="alert alert-success">
        {{ successMsg }}
      </div>

      <div class="row g-4 mb-4">
        <div class="col-md-5">
          <TrekInfoCard :trek="trek" />
        </div>

        <div v-if="trek.status !== 'completed'" class="col-md-7">
          <TrekUpdateForm
            :trek="trek"
            :saving="isSaving"
            @update="updateTrek"
          />
        </div>
      </div>

      <div v-if="trek.status === 'closed'" class="mb-4">
        <button class="btn btn-success" :disabled="isCompleting" @click="completeTrek">
          {{ isCompleting ? 'Completing...' : 'Mark Trek as Completed' }}
        </button>
      </div>

      <div v-if="trek.status === 'completed'" class="alert alert-info mb-4">
        This trek has been completed and can no longer be modified.
      </div>

      <ParticipantsTable :participants="trek.participants" />
    </template>

  </DashboardLayout>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';

import { apiFetch } from '@/services/api.js';
import DashboardLayout from '@/layouts/DashboardLayout.vue';
import StaffSidebar from '@/components/staff/StaffSidebar.vue';

import TrekInfoCard from '@/components/staff/TrekInfoCard.vue';
import TrekUpdateForm from '@/components/staff/TrekUpdateForm.vue';
import ParticipantsTable from '@/components/staff/ParticipantsTable.vue';

const route = useRoute();
const router = useRouter();

const trek = ref(null);
const error = ref('');
const successMsg = ref('');
const loading = ref(true);
const isSaving = ref(false);
const isCompleting = ref(false);

async function fetchTrek() {
  loading.value = true;
  error.value = '';

  try {
    const response = await apiFetch(
      `/api/staff/treks/${route.params.id}`,
    );
    const data = await response.json();

    if (!response.ok) {
      error.value = data.error || 'Failed to load trek.';
      return;
    }

    trek.value = data;
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    loading.value = false;
  }
}

async function updateTrek(changes) {
  error.value = '';
  successMsg.value = '';
  isSaving.value = true;

  try {
    const response = await apiFetch(
      `/api/staff/treks/${route.params.id}`,
      {
        method: 'PUT',
        body: JSON.stringify(changes),
      },
    );

    const data = await response.json();

    if (!response.ok) {
      error.value = data.error || 'Update failed.';
      return;
    }

    successMsg.value = data.message || 'Trek updated successfully.';
    await fetchTrek();
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    isSaving.value = false;
  }
}

async function completeTrek() {
  const confirmed = window.confirm(
    'Mark this trek and its active bookings as completed?',
  );

  if (!confirmed) return;

  error.value = '';
  successMsg.value = '';
  isCompleting.value = true;

  try {
    const response = await apiFetch(
      `/api/staff/treks/${route.params.id}/complete`,
      { method: 'PUT' },
    );

    const data = await response.json();

    if (!response.ok) {
      error.value = data.error || 'Failed to complete trek.';
      return;
    }

    successMsg.value =
      data.message || 'Trek completed successfully.';

    await fetchTrek();
  } catch {
    error.value = 'Could not connect to the server.';
  } finally {
    isCompleting.value = false;
  }
}

onMounted(fetchTrek);
</script>