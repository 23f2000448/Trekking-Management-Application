<template>
  <div class="table-responsive">
    <table class="table table-hover table-bordered align-middle mb-0">
      <thead class="table-light">
        <tr>
          <th>#</th>
          <th>Trek Name</th>
          <th>Location</th>
          <th>Difficulty</th>
          <th>Slots</th>
          <th>Status</th>
          <th>Actions</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="(trek, index) in treks" :key="trek.id">
          <td>{{ index + 1 }}</td>
          <td>{{ trek.name }}</td>
          <td>{{ trek.location }}</td>
          <td>{{ trek.difficulty }}</td>
          <td>{{ trek.slots }}</td>
          <td>
            <span class="badge" :class="getStatusClass(trek.status)">
              {{ trek.status }}
            </span>
          </td>
          <td>
            <button class="btn btn-sm btn-outline-primary me-1" @click="$emit('edit', trek.id)">
              Edit
            </button>

            <button class="btn btn-sm btn-outline-danger" @click="$emit('delete', trek.id)">
              Delete
            </button>
          </td>
        </tr>

        <tr v-if="treks.length === 0">
          <td colspan="7" class="text-center text-muted">
            No treks found.
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
defineProps({ treks: { type: Array, required: true } })
defineEmits(['edit', 'delete'])

const statusClasses = {
  pending: 'bg-secondary',
  approved: 'bg-info',
  open: 'bg-success',
  closed: 'bg-danger',
  completed: 'bg-primary',
};

function getStatusClass(status) {
  return statusClasses[status] || 'bg-secondary';
}
</script>