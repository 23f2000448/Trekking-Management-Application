<template>
  <li class="nav-item">
    <router-link class="nav-link text-white" :to="{ name: 'AdminDashboard' }">
      Dashboard
    </router-link>
  </li>

  <li class="nav-item">
    <router-link class="nav-link text-white" :to="{ name: 'ManageTreks' }">
      Treks
    </router-link>
  </li>

  <li class="nav-item">
    <router-link class="nav-link text-white" :to="{ name: 'ManageStaff' }">
      Staff
    </router-link>
  </li>

  <li class="nav-item">
    <router-link class="nav-link text-white" :to="{ name: 'ManageTrekkers' }">
      Trekkers
    </router-link>
  </li>

  <li class="nav-item">
    <router-link class="nav-link text-white" :to="{ name: 'ManageBookings' }">
      Bookings
    </router-link>
  </li>

  <li class="nav-item">
    <router-link class="nav-link text-white" :to="{ name: 'Reports'}">
      Reports
    </router-link> 
  </li>

  <li class="nav-item">
    <router-link class="nav-link text-white" :to="{ name: 'TrekkingHistory' }">
    Trekking History
    </router-link>
  </li>
</template>