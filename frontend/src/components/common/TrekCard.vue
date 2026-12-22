<template>
    <div class="card h-100 shadow-sm">
        <img
            :src="image"
            :alt="name"
            class="card-img-top trek-image"
        />

        <div class="card-body">
            <h5 class="card-title fw-bold">{{ name }}</h5>
            <p class="text-muted">{{ location }}</p>

            <button class="btn btn-success w-100">
                View Trek
            </button>
        </div>
    </div>
</template>

<script setup>
defineProps({
  image: String,
  name: String,
  location: String
});
</script>

<style scoped>
.trek-image {
    height: 220px;
    object-fit: cover;
}

.card {
    border-radius: 12px;
    overflow: hidden;
    transition: transform 0.3s ease;
}

.card:hover {
    transform: translateY(-5px);
}
</style>