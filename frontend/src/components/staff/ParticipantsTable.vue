
<template>
  <div class="card">
    <div class="card-body">
      <h5 class="card-title mb-3">
        Participants
        <span class="badge bg-secondary ms-2">
          {{ participants.length }}
        </span>
      </h5>

      <p v-if="participants.length === 0" class="text-muted mb-0">
        No participants yet.
      </p>

      <div v-else class="table-responsive">
        <table class="table table-hover mb-0">
          <thead>
            <tr>
              <th>Name</th>
              <th>Email</th>
              <th>Booked On</th>
              <th>Status</th>
            </tr>
          </thead>

          <tbody>
            <tr
              v-for="participant in participants"
              :key="participant.booking_id"
            >
              <td>{{ participant.user_name }}</td>
              <td>{{ participant.user_email }}</td>
              <td>{{ formatDate(participant.booking_date) }}</td>
              <td>
                <span
                  class="badge"
                  :class="bookingStatusClasses[participant.status] || 'bg-secondary'"
                >
                  {{ participant.status }}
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
  participants: {
    type: Array,
    required: true,
  },
});

const bookingStatusClasses = {
  booked: 'bg-success',
  cancelled: 'bg-danger',
  completed: 'bg-primary',
};

function formatDate(iso) {
  if (!iso) return '-'
  return new Date(iso).toLocaleDateString('en-IN', {
    day: 'numeric', month: 'short', year: 'numeric',
  })
}
</script>
