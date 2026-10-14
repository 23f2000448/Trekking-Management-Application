<template>
  <div class="table-responsive">
    <table class="table table-hover table-bordered align-middle mb-0">
      <thead class="table-light">
        <tr>
          <th>Trek Name</th>
          <th>Location</th>
          <th>Dates</th>
          <th>Participants</th>
          <th>Slots</th>
          <th>Status</th>
          <th>Actions</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="trek in treks" :key="trek.id">
          <td>{{ trek.name }}</td>
          <td>{{ trek.location }}</td>
          <td>{{ formatDate(trek.start_date) }} – {{ formatDate(trek.end_date) }}</td>
          <td>{{ trek.registered_count }}</td>
          <td>{{ trek.slots }}</td>
          <td>
            <span class="badge" :class="getStatusClass(trek.status)">
              {{ trek.status }}
            </span>
          </td>
          <td>
            <button class="btn btn-sm btn-outline-primary" @click="$emit('manage', trek.id)">
              Manage
            </button>
          </td>
        </tr>

        <tr v-if="treks.length === 0">
          <td colspan="7" class="text-center text-muted">No treks have been assigned to you yet.</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
defineProps({ treks: { type: Array, required: true } })
defineEmits(['manage'])

const statusClasses = {
  pending: 'bg-secondary',
  approved: 'bg-info',
  open: 'bg-success',
  closed: 'bg-danger',
  completed: 'bg-primary',
}

function getStatusClass(status) {
  return statusClasses[status] || 'bg-secondary'
}

// API sends "YYYY-MM-DD"; adding a time keeps it in local time instead of shifting by timezone
function formatDate(isoDate) {
  if (!isoDate) return '-'
  return new Date(`${isoDate}T00:00:00`).toLocaleDateString('en-IN', {
    day: 'numeric',
    month: 'short',
    year: 'numeric',
  })
}
</script>