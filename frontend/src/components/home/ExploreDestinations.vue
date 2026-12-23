<script setup>
defineProps({
  destinations: { type: Array, required: true },
})
</script>

<template>
  <section class="container destinations">
    <h2>Explore by Destination</h2>

    <div class="destinations-grid">
      <div v-for="destination in destinations" :key="destination.id" class="destination">
        <img :src="destination.image" :alt="destination.name" loading="lazy" />

        <h3>{{ destination.name }}</h3>
      </div>
    </div>
  </section>
</template>

<style scoped>
.destinations {
  padding-top: 48px;
  padding-bottom: 72px;
}

.destinations h2 {
  font-size: 2rem;
  font-weight: 700;
  letter-spacing: -0.8px;
  margin-bottom: var(--space-lg);
}

.destinations-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr));
  gap: var(--space-lg);
}

.destination {
  position: relative;
  aspect-ratio: 4 / 3;
  border-radius: var(--radius-lg);
  overflow: hidden;
}

.destination img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s ease;
}

.destination::after {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(transparent 35%, rgba(0, 0, 0, 0.7));
}

.destination h3 {
  position: absolute;
  bottom: 22px;
  left: 22px;
  z-index: 1;
  color: var(--color-surface);
  font-size: 1.5rem;
  font-weight: 600;
  margin: 0;
}

.destination:hover img {
  transform: scale(1.06);
}

@media (prefers-reduced-motion: reduce) {
  .destination img {
    transition: none;
  }
}
</style>
