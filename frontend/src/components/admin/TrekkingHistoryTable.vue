<template>
  <div class="card shadow-sm">
    <div class="card-body p-0">

      <div v-if="history.length === 0" class="p-4 text-muted">
        No trekking history found.
      </div>

      <div v-else class="table-responsive">
        <table class="table table-hover align-middle mb-0">
          <thead>
            <tr>
              <th>User</th>
              <th>Trek</th>
              <th>Location</th>
              <th>Start Date</th>
              <th>End Date</th>
              <th>Booking Status</th>
              <th>Trek Status</th>
            </tr>
          </thead>

          <tbody>
            <tr
              v-for="record in history"
              :key="record.booking_id"
            >
              <td>
                <div class="fw-semibold">
                  {{ record.user_name }}
                </div>

                <div class="text-muted small">
                  ID: {{ record.user_id }}
                </div>
              </td>

              <td>
                <div class="fw-semibold">
                  {{ record.trek_name }}
                </div>

                <div class="text-muted small">
                  ID: {{ record.trek_id }}
                </div>
              </td>

              <td>
                {{ record.location }}
              </td>

              <td>
                {{ record.start_date }}
              </td>

              <td>
                {{ record.end_date }}
              </td>

              <td>
                <span
                  class="badge"
                  :class="bookingStatusClass(record.booking_status)"
                >
                  {{ record.booking_status }}
                </span>
              </td>

              <td>
                <span
                  class="badge"
                  :class="trekStatusClass(record.trek_status)"
                >
                  {{ record.trek_status }}
                </span>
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
  history: {
    type: Array,
    required: true,
  },
});


function bookingStatusClass(status) {
  return {
    booked: "bg-primary",
    cancelled: "bg-danger",
    completed: "bg-success",
  }[status] || "bg-secondary";
}


function trekStatusClass(status) {
  return {
    pending: "bg-warning text-dark",
    approved: "bg-info text-dark",
    open: "bg-success",
    closed: "bg-secondary",
    completed: "bg-primary",
  }[status] || "bg-secondary";
}
</script>