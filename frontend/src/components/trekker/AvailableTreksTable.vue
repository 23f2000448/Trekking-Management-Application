<template>
  <div class="card shadow-sm mb-4">
    <div class="card-header d-flex justify-content-between align-items-center flex-wrap gap-2">
      <span>Available Treks</span>
      <div class="d-flex gap-2 flex-wrap">
        <input
          type="text"
          class="form-control form-control-sm"
          placeholder="Search by name..."
          v-model="search"
          style="width: 160px;"
        />
        <select class="form-select form-select-sm" v-model="filterDifficulty" style="width: 130px;">
          <option value="">All Difficulties</option>
          <option value="easy">Easy</option>
          <option value="moderate">Moderate</option>
          <option value="hard">Hard</option>
        </select>
        <select class="form-select form-select-sm" v-model="filterDuration" style="width: 130px;">
          <option value="">Any Duration</option>
          <option v-for="d in uniqueDurations" :key="d" :value="d">
            {{ d }} {{ d === 1 ? 'day' : 'days' }}
          </option>
        </select>
      </div>
    </div>
    <div class="card-body p-0">
      <div class="table-responsive">
        <table class="table table-hover table-bordered align-middle mb-0">
          <thead class="table-light">
            <tr>
              <th>Trek Name</th>
              <th>Location</th>
              <th>Difficulty</th>
              <th>Duration</th>
              <th>Available Slots</th>
              <th>Dates</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="trek in filteredTreks" :key="trek.id">
              <td>{{ trek.name }}</td>
              <td>{{ trek.location }}</td>
              <td>
                <span class="badge" :class="difficultyClass(trek.difficulty)">
                  {{ trek.difficulty }}
                </span>
              </td>
              <td>{{ trek.duration }} day{{ trek.duration > 1 ? 's' : '' }}</td>
              <td>{{ trek.available_slots }}</td>
              <td>{{ formatDate(trek.start_date) }} – {{ formatDate(trek.end_date) }}</td>
              <td>
                <span v-if="trek.already_booked" class="badge bg-success">Booked</span>
                <button
                  v-else
                  class="btn btn-sm btn-primary"
                  :disabled="trek.available_slots === 0 || bookingId === trek.id"
                  @click="$emit('book', trek.id)"
                >
                  {{ bookingId === trek.id ? 'Booking...' : 'Book' }}
                </button>
              </td>
            </tr>
            <tr v-if="filteredTreks.length === 0">
              <td colspan="7" class="text-center text-muted">No treks available.</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'

const props = defineProps({
  treks: { type: Array, required: true },
  bookingId: { type: Number, default: null },
})

defineEmits(['book'])

const search = ref('')
const filterDifficulty = ref('')
const filterDuration = ref('')

const filteredTreks = computed(() => {
  return props.treks.filter(t => {
    const matchSearch = !search.value || t.name.toLowerCase().includes(search.value.toLowerCase())
    const matchDifficulty = !filterDifficulty.value || t.difficulty === filterDifficulty.value
    const matchDuration = !filterDuration.value || t.duration === Number(filterDuration.value)
    return matchSearch && matchDifficulty && matchDuration
  })
})

const difficultyClass = (d) => ({
  easy: 'bg-success',
  moderate: 'bg-warning text-dark',
  hard: 'bg-danger',
}[d] || 'bg-secondary')

function formatDate(isoDate) {
  if (!isoDate) return '-'
  return new Date(`${isoDate.slice(0, 10)}T00:00:00`).toLocaleDateString('en-IN', {
    day: 'numeric', month: 'short', year: 'numeric',
  })
}

const uniqueDurations = computed(() =>
  [...new Set(props.treks.map(t => t.duration))].sort((a, b) => a - b)
)

</script>