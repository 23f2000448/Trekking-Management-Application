<template>
  <div class="table-responsive">
    <table class="table table-hover table-bordered align-middle mb-0">
      <thead class="table-light">
        <tr>
          <th>#</th>
          <th>Name</th>
          <th>Email</th>
          <th>Contact</th>
          <th>Status</th>
          <th>Actions</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="(trekker, index) in trekkers" :key="trekker.id">
          <td>{{ index + 1 }}</td>
          <td>{{ trekker.name }}</td>
          <td>{{ trekker.email }}</td>
          <td>{{ trekker.contact }}</td>

          <td>
            <span
              class="badge"
              :class="
                trekker.status === 'active'
                  ? 'bg-success'
                  : 'bg-secondary'
              "
            >
              {{ trekker.status }}
            </span>
          </td>

          <td>
            <button
              class="btn btn-sm"
              :class="
                trekker.status === 'active'
                  ? 'btn-warning'
                  : 'btn-success'
              "
              @click="$emit('toggle-status', trekker.id)"
            >
              {{ trekker.status === 'active' ? 'Blacklist' : 'Whitelist' }}
            </button>
          </td>
        </tr>

        <tr v-if="trekkers.length === 0">
          <td colspan="6" class="text-center text-muted">
            No trekkers found.
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
defineProps({
  trekkers: {
    type: Array,
    required: true,
  },
})

defineEmits(['toggle-status'])
</script>