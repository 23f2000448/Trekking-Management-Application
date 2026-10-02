<template>
  <div class="table-responsive">
    <table class="table table-hover table-bordered align-middle mb-0">
      <thead class="table-light">
        <tr>
          <th>ID</th>
          <th>Name</th>
          <th>Email</th>
          <th>Contact</th>
          <th>Status</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="s in staff" :key="s.id">
          <td>{{ s.id }}</td>
          <td>{{ s.name }}</td>
          <td>{{ s.email }}</td>
          <td>{{ s.contact }}</td>
          <td>
            <span class="badge" :class="s.status === 'active' ? 'bg-success' : 'bg-secondary'">
              {{ s.status }}
            </span>
          </td>
          <td>
            <button class="btn btn-sm btn-outline-primary me-1" @click="$emit('edit', s.id)">Edit</button>
            <button class="btn btn-sm btn-outline-danger" @click="$emit('delete', s.id)">Delete</button>
            <button class="btn btn-sm ms-1"
            :class="s.status === 'active' ? 'btn-warning' : 'btn-success'"
            @click="$emit('toggle-status', s.id)">
            {{ s.status === 'active' ? 'Blacklist' : 'Whitelist' }}
            </button>
          </td>
        </tr>
        <tr v-if="staff.length === 0">
          <td colspan="6" class="text-center text-muted">No staff found.</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
defineProps({ staff: { type: Array, required: true } })
defineEmits(['edit', 'delete', 'toggle-status'])
</script>