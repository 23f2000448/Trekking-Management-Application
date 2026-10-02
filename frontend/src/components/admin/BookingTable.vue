<template>
  <div class="table-responsive">
    <table class="table table-hover table-bordered align-middle mb-0">
      <thead class="table-light">
        <tr>
          <th>ID</th>
          <th>Trekker Name</th>
          <th>Trek</th>
          <th>Booking Date</th>
          <th>Status</th>
          <th>Payment Status</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="booking in bookings" :key="booking.id">
          <td>{{ booking.id }}</td>
          <td>{{ booking.user_name }}</td>
          <td>{{ booking.trek_name }}</td>
          <td>{{ booking.booking_date }}</td>
          <td>{{ booking.status }}</td>
          <td>{{ booking.payment_status }}</td>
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
defineProps({
  bookings: {
    type: Array,
    required: true
  }
})
</script>