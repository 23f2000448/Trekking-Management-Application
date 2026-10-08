<template>
  <div class="card shadow-sm h-100">
    <div class="card-body">
      <h5 class="card-title mb-4">Booking Statistics</h5>

      <div class="row g-3">
        <div class="col-md-3">
          <div class="border rounded p-3 text-center">
            <div class="text-muted small">Total</div>
            <div class="fs-2 fw-bold">{{ stats.total_bookings }}</div>
          </div>
        </div>

        <div class="col-md-3">
          <div class="border rounded p-3 text-center">
            <div class="text-muted small">Booked</div>
            <div class="fs-2 fw-bold">{{ stats.booked }}</div>
          </div>
        </div>

        <div class="col-md-3">
          <div class="border rounded p-3 text-center">
            <div class="text-muted small">Cancelled</div>
            <div class="fs-2 fw-bold">{{ stats.cancelled }}</div>
          </div>
        </div>

        <div class="col-md-3">
          <div class="border rounded p-3 text-center">
            <div class="text-muted small">Completed</div>
            <div class="fs-2 fw-bold">{{ stats.completed }}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  stats: {
    type: Object,
    required: true,
  },
});
</script>