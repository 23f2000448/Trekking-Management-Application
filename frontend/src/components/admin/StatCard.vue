<script setup>
defineProps({
  title: String,
  value: Number
})

</script>

<template>
  <div>
    <h3>{{ title }}</h3>
    <p>{{ value }}</p>
  </div>
</template>
