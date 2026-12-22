<script setup>
import TrekCard from '../common/TrekCard.vue';

const featuredTreks = [
    {
        id: 1,
        image: '/images/kedarkantha.webp',
        name: 'Kedarkantha',
        location: 'Uttarakhand'
    },
    {
        id: 2,
        image: '/images/triund.webp',
        name: 'Triund',
        location: 'Himachal Pradesh'
    },
    {
        id: 3,
        image: '/images/hampta-pass.webp',
        name: 'Hampta Pass',
        location: 'Himachal Pradesh'
    }
];
</script>

<template>
    <section class="container py-5">
        <h2 class="fw-bold mb-4">Featured Treks</h2>

        <div class="row g-4">
            <div
                v-for="trek in featuredTreks"
                :key="trek.id"
                class="col-12 col-md-6 col-lg-4"
            >
                <TrekCard
                    :image="trek.image"
                    :name="trek.name"
                    :location="trek.location"
                />
            </div>
        </div>
    </section>
</template>