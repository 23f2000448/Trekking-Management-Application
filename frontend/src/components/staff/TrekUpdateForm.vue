
<template>
  <div class="card h-100">
    <div class="card-body">
      <h5 class="card-title">Update Trek</h5>

      <form @submit.prevent="submitForm">
        <div class="mb-3">
          <label for="slots" class="form-label">Available Slots</label>
          <input
            id="slots"
            v-model.number="slots"
            type="number"
            min="0"
            step="1"
            class="form-control"
            required
          />
        </div>

        <div class="mb-3">
          <label for="status" class="form-label">Status</label>
          <select
            id="status"
            v-model="status"
            class="form-select"
            required
          >
            <option
              v-for="option in statusOptions"
              :key="option"
              :value="option"
            >
              {{ option.charAt(0).toUpperCase() + option.slice(1) }}
            </option>
          </select>
        </div>

        <button
          type="submit"
          class="btn btn-primary"
          :disabled="saving"
        >
          {{ saving ? 'Saving...' : 'Save Changes' }}
        </button>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue';

const props = defineProps({
  trek: {
    type: Object,
    required: true,
  },
  saving: {
    type: Boolean,
    default: false,
  },
});

const emit = defineEmits(['update']);

const statusOptions = ['open', 'closed'];

const slots = ref(props.trek.slots);
const status = ref(props.trek.status);

watch(
  () => props.trek,
  (trek) => {
    slots.value = trek.slots;
    status.value = trek.status;
  },
);

function submitForm() {
  if (!Number.isInteger(slots.value) || slots.value < 0) {
    return;
  }

  emit('update', {
    slots: slots.value,
    status: status.value,
  });
}
</script>
