<script setup>
import PublicNavbar from '@/components/common/PublicNavbar.vue'
</script>

<template>
  <div class="public-layout">
    <PublicNavbar />
    <main :class="{ auth: $route.name === 'Login' || $route.name === 'Register' }">
      <RouterView />
    </main>
  </div>
</template>

<style scoped>
.public-layout {
  --header-height: 72px;
  --forest: #124b35;
  --accent: #197449;
}

.auth {
  display: grid;
  min-height: calc(100dvh - var(--header-height));
}

@media (max-width: 767px) {
  .public-layout {
    --header-height: 64px;
  }
}
</style>
