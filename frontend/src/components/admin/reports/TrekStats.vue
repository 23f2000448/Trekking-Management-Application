<template>
  <div class="card shadow-sm h-100">
    <div class="card-body">
      <h5 class="card-title mb-4">Trek Statistics</h5>

      <div class="row g-3">
        <div class="col-md-4">
          <div class="border rounded p-3 text-center">
            <div class="text-muted small">Easy</div>
            <div class="fs-2 fw-bold">{{ stats.easy }}</div>
          </div>
        </div>

        <div class="col-md-4">
          <div class="border rounded p-3 text-center">
            <div class="text-muted small">Moderate</div>
            <div class="fs-2 fw-bold">{{ stats.moderate }}</div>
          </div>
        </div>

        <div class="col-md-4">
          <div class="border rounded p-3 text-center">
            <div class="text-muted small">Hard</div>
            <div class="fs-2 fw-bold">{{ stats.hard }}</div>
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