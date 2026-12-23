<script setup>
import HeroSection from '@/components/home/HeroSection.vue'
import FeaturedTreks from '@/components/home/FeaturedTreks.vue'
import ExploreDestinations from '@/components/home/ExploreDestinations.vue'
import { featuredTreks, destinations } from '@/data/home'
</script>

<template>
  <HeroSection />
  <FeaturedTreks id="treks" :treks="featuredTreks" />
  <ExploreDestinations id="destinations" :destinations="destinations" />
</template>
