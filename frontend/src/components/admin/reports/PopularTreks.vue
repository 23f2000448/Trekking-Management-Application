<template>
  <div class="card shadow-sm h-100">
    <div class="card-body">
      <h5 class="card-title mb-4">
        Popular Treks
      </h5>

      <div v-if="treks.length === 0" class="text-muted">
        No booking data available.
      </div>

      <div v-else class="table-responsive">
        <table class="table table-hover align-middle mb-0">

          <thead>
            <tr>
              <th scope="col">#</th>
              <th scope="col">Trek</th>
              <th scope="col">Bookings</th>
            </tr>
          </thead>

          <tbody>
            <tr
              v-for="(trek, index) in treks"
              :key="trek.trek_id"
            >
              <td>{{ index + 1 }}</td>

              <td>
                {{ trek.trek_name }}
              </td>

              <td>
                {{ trek.bookings }}
              </td>
            </tr>
          </tbody>

        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  treks: {
    type: Array,
    required: true,
  },
});
</script>