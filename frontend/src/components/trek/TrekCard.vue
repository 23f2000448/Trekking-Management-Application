<script setup>
import BaseButton from '@/components/base/BaseButton.vue'

defineProps({
  trek: { type: Object, required: true },
  to: [String, Object],
})
</script>

<template>
  <article class="card h-100">
    <img :src="trek.image" :alt="trek.name" class="card-img-top" loading="lazy" />
    <div class="card-body">
      <h3 class="h5 card-title fw-bold">{{ trek.name }}</h3>
      <p class="text-muted mb-0">{{ trek.location }}</p>
      <BaseButton v-if="to" :to="to" variant="outline" class="w-100 mt-3"> View Trek </BaseButton>
    </div>
  </article>
</template>

<style scoped>
.card-img-top {
  height: 220px;
  object-fit: cover;
}

.card {
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-card);
  overflow: hidden;
}

@media (prefers-reduced-motion: no-preference) {
  .card:has(a) {
    transition: transform 0.3s ease;
  }

  .card:has(a):hover {
    transform: translateY(-5px);
  }
}
</style>
