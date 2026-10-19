
<template>
  <div class="card h-100">
    <div class="card-body">
      <h5 class="card-title">Trek Information</h5>

      <ul class="list-unstyled mb-0">
        <li><strong>Start:</strong> {{ trek.start_date }}</li>
        <li><strong>End:</strong> {{ trek.end_date }}</li>
        <li><strong>Available Slots:</strong> {{ trek.slots }}</li>
        <li><strong>Registered:</strong> {{ trek.registered_count }}</li>
        <li>
          <strong>Status:</strong>
          <span class="badge ms-1" :class="statusClass">
            {{ trek.status }}
          </span>
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue';

const props = defineProps({
  trek: {
    type: Object,
    required: true,
  },
});

const statusClass = computed(() => ({
  'bg-success': props.trek.status === 'open',
  'bg-secondary': props.trek.status === 'closed',
  'bg-primary': props.trek.status === 'completed',
  'bg-info text-dark': props.trek.status === 'approved',
  'bg-warning text-dark': props.trek.status === 'pending',
}));
</script>
