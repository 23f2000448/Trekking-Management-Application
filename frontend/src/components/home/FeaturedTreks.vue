<script setup>
import TrekCard from '@/components/trek/TrekCard.vue'

defineProps({
  treks: { type: Array, required: true },
})
</script>

<template>
  <section class="container py-5">
    <h2 class="fw-bold mb-4">Featured Treks</h2>

    <div class="row g-4">
      <div v-for="trek in treks" :key="trek.id" class="col-12 col-md-6 col-lg-4">
        <TrekCard :trek="trek" />
      </div>
    </div>
  </section>
</template>
