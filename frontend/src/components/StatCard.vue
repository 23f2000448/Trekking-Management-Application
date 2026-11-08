<script setup>
defineProps({ title: String, value: Number })
</script>

<template>
  <div class="card shadow-sm text-center">
    <div class="card-body">
      <h3 class="fw-bold text-primary mb-1">{{ value }}</h3>
      <p class="text-muted mb-0 small">{{ title }}</p>
    </div>
  </div>
</template>