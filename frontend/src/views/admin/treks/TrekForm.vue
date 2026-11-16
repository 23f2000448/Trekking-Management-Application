<template>
  <AppLayout>

    <template #sidebar>
      <AdminSidebar />
    </template>

    <template #page-title>
      {{ isEdit ? 'Edit Trek' : 'Create Trek' }}
    </template>

    <div class="card shadow-sm mx-auto" style="max-width: 600px;">
      <div class="card-body">

        <div v-if="loadError" class="alert alert-danger" role="alert">
          {{ loadError }}
        </div>

        <div v-if="saveError" class="alert alert-danger" role="alert">
          {{ saveError }}
        </div>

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
              <input type="number" class="form-control" v-model="data.duration" readonly>
            </div>

            <div class="col mb-3">
              <label class="form-label">Available Slots</label>
              <input type="number" class="form-control" v-model="data.slots" required>
            </div>
          </div>

          <div class="row">
            <div class="col mb-3">
              <select name="assignedStaffName" id="assignedStaffName" v-model="data.staff_id">
                <option :value="null">
                  Staff not assigned yet.
                </option>

                <option v-for="staff in staffList" :key="staff.id" :value="staff.id">
                  {{ staff.name }}
                </option>
              </select>
            </div>
          </div>

          <div v-if="isEdit" class="mb-3">
            <label class="form-label">Trek Status</label>
            <select class="form-select" v-model="data.status">
              <option value="pending">Pending</option>
              <option value="approved">Approved</option>
              <option value="open">Open</option>
              <option value="closed">Closed</option>
              <option value="completed">Completed</option>
            </select>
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
            <button type="button" class="btn btn-outline-secondary" @click="router.back()">
              Cancel
            </button>

            <button type="submit" class="btn btn-primary">
              {{ isEdit ? 'Update Trek' : 'Create Trek' }}
            </button>
          </div>
        </form>

      </div>
    </div>

  </AppLayout>
</template>

<script setup>
import { computed, onMounted, reactive, ref, watch } from 'vue';
import { useRoute, useRouter } from 'vue-router';

import AppLayout from '@/components/AppLayout.vue';
import AdminSidebar from '@/components/admin/AdminSidebar.vue';
import { apiFetch } from '@/services/api.js';

const router = useRouter();
const route = useRoute();

const data = reactive({
  name: '',
  location: '',
  difficulty: 'easy',
  staff_id: null,
  duration: '',
  slots: '',
  startDate: '',
  endDate: '',
  status: '',
});

watch(
  () => [data.startDate, data.endDate],
  ([start, end]) => {
    if (start && end) {
      const diff = Math.round((new Date(end) - new Date(start)) / (1000 * 60 * 60 * 24))
      data.duration = diff > 0 ? diff : ''
    }
  }
)

const assignedStaffName = ref('');
const staffList = ref([]);

const loadError = ref(null);
const saveError = ref(null);

const isEdit = computed(function () {
  return !!route.params.id;
});

async function getTrek() {
  loadError.value = null;

  try {
    const response = await apiFetch(
      `/api/admin/treks/${route.params.id}`
    );

    const result = await response.json();

    if (!response.ok) {
      loadError.value = result.error || 'Could not load trek.';
      return;
    }

    assignedStaffName.value = result.staff_name;
    data.name = result.name;
    data.location = result.location;
    data.difficulty = result.difficulty;
    data.staff_id = result.staff_id;
    data.duration = result.duration;
    data.slots = result.slots;
    data.startDate = result.startDate;
    data.endDate = result.endDate;
    data.status = result.status;
  } catch (e) {
    loadError.value = 'Could not connect to the server.';
  }
}

async function saveTrek() {
  saveError.value = null;

  try {
    let response;

    if (isEdit.value) {
      response = await apiFetch(`/api/admin/treks/${route.params.id}`, {
        method: 'PUT',
        body: JSON.stringify(data),
      });
    } else {
      response = await apiFetch('/api/admin/treks', {
        method: 'POST',
        body: JSON.stringify(data),
      });
    }

    const result = await response.json();

    if (!response.ok) {
      saveError.value = result.error || 'Could not save trek.'
      return;
    }

    router.push({ name: 'ManageTreks' });
  } catch (e) {
    saveError.value = 'Could not connect to the server.';
  }
}

async function loadStaff() {
  loadError.value = null;

  try {
    const response = await apiFetch('/api/admin/staff/dropdown');

    const result = await response.json();

    if (!response.ok) {
      loadError.value = result.error || 'Could not load staff.';
      return;
    }

    staffList.value = result;
  } catch (e) {
    loadError.value = 'Could not connect to the server.';
  }
}

onMounted(function () {
  if (isEdit.value) {
    getTrek();
  }

  loadStaff();
});
</script>