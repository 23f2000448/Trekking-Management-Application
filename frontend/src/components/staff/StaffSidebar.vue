<template>
  <li class="nav-item">
    <router-link class="nav-link text-white" :to="{ name: 'StaffDashboard' }">
      Dashboard
    </router-link>
  </li>
  
  <li class="nav-item">
    <router-link class="nav-link text-white" :to="{ name: 'StaffProfile' }">
      My Profile
    </router-link>
  </li>
  
  <li class="nav-item">
  <router-link class="nav-link text-white" :to="{ name: 'StaffParticipants' }">
    Participants
  </router-link>
</li>

</template>