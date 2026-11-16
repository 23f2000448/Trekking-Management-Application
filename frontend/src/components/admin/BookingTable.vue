<template>
  <div class="table-responsive">
    <table class="table table-hover table-bordered align-middle mb-0">
      <thead class="table-light">
        <tr>
          <th>#</th>
          <th>Trekker Name</th>
          <th>Trek</th>
          <th>Booking Date</th>
          <th>Status</th>
          <th>Payment Status</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="(booking, index) in bookings" :key="booking.id">
          <td>{{ index + 1 }}</td>
          <td>{{ booking.user_name }}</td>
          <td>{{ booking.trek_name }}</td>
          <td>
            {{ new Date(booking.booking_date).toLocaleDateString('en-IN', {
              day: '2-digit',
              month: 'short',
              year: 'numeric'
              }) 
            }}
          </td>
          <td><span class="badge" :class="statusColors[booking.status]">{{ booking.status }}</span></td>
          <td><span class="badge" :class="paymentColors[booking.payment_status]">{{ booking.payment_status }}</span></td>
        </tr>

        <tr v-if="bookings.length === 0">
          <td colspan="6" class="text-center text-muted">
            No bookings found.
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>

const statusColors = {
  booked: 'bg-success',
  cancelled: 'bg-danger',
  completed: 'bg-secondary'
}

const paymentColors = {
  pending: 'bg-warning',
  paid: 'bg-success',
  refunded: 'bg-secondary'
}

defineProps({
  bookings: {
    type: Array,
    required: true
  }
})
</script>