<template>
    <section class="hero">
        <img
            src="/images/hero-1.webp"
            alt="A hiker walking along a forest trail"
        />

        <div class="hero-content">
            <h1>Find your next adventure</h1>
            <p>
                Discover scenic trails, meet fellow trekkers,
                and explore the great outdoors.
            </p>
        </div>
    </section>
</template>

<style scoped>
.hero {
    position: relative;
    height: 75vh;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
}

.hero img {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    filter: brightness(55%);
}

.hero-content {
    position: relative;
    text-align: center;
    color: white;
    padding: 20px;
}

.hero-content h1 {
    font-size: clamp(2.5rem, 6vw, 5rem);
    font-weight: 800;
    letter-spacing: -1.5px;
}

.hero-content p {
    font-size: clamp(1rem, 2vw, 1.3rem);
    margin-top: 16px;
}
</style>