<template>
  <li class="nav-item">
    <router-link class="nav-link text-white" :to="{ name: 'TrekkerDashboard' }">
      Dashboard
    </router-link>
  </li>

  <li class="nav-item">
    <router-link class="nav-link text-white" :to="{ name: 'TrekkerHistory' }">
      My History
    </router-link>
  </li>

  <li class="nav-item">
    <router-link class="nav-link text-white" :to="{ name: 'TrekkerProfile' }">
      My Profile
    </router-link>
  </li>
</template>