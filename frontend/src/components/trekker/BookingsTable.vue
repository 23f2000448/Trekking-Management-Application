<template>
  <div class="card shadow-sm">
    <div class="card-header">My Bookings</div>
    <div class="card-body p-0">
      <div class="table-responsive">
        <table class="table table-hover table-bordered align-middle mb-0">
          <thead class="table-light">
            <tr>
              <th>Trek Name</th>
              <th>Location</th>
              <th>Trek Dates</th>
              <th>Booked On</th>
              <th>Trek Status</th>
              <th>Booking Status</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="booking in bookings" :key="booking.id">
              <td>{{ booking.trek_name }}</td>
              <td>{{ booking.location }}</td>
              <td>{{ formatDate(booking.start_date) }} – {{ formatDate(booking.end_date) }}</td>
              <td>{{ formatDate(booking.booking_date) }}</td>
              <td>
                <span class="badge" :class="trekStatusClass(booking.trek_status)">
                  {{ booking.trek_status }}
                </span>
              </td>
              <td>
                <span class="badge" :class="bookingStatusClass(booking.status)">
                  {{ booking.status }}
                </span>
              </td>
              <td>
                <button
                  v-if="booking.status === 'booked'"
                  class="btn btn-sm btn-outline-danger"
                  :disabled="cancellingId === booking.id"
                  @click="$emit('cancel', booking.id)"
                >
                  {{ cancellingId === booking.id ? 'Cancelling...' : 'Cancel' }}
                </button>
                <span v-else class="text-muted small">—</span>
              </td>
            </tr>
            <tr v-if="bookings.length === 0">
              <td colspan="7" class="text-center text-muted">No bookings yet.</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  bookings: { type: Array, required: true },
  cancellingId: { type: Number, default: null },
})

defineEmits(['cancel'])

const trekStatusClass = (s) => ({
  pending: 'bg-secondary',
  approved: 'bg-info text-dark',
  open: 'bg-success',
  closed: 'bg-danger',
  completed: 'bg-primary',
}[s] || 'bg-secondary')

const bookingStatusClass = (s) => ({
  booked: 'bg-success',
  cancelled: 'bg-danger',
  completed: 'bg-primary',
}[s] || 'bg-secondary')

function formatDate(isoDate) {
  if (!isoDate) return '-'
  return new Date(`${isoDate.slice(0, 10)}T00:00:00`).toLocaleDateString('en-IN', {
    day: 'numeric', month: 'short', year: 'numeric',
  })
}
</script>