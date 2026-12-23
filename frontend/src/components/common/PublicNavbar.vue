<script setup>
import { computed, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const route = useRoute()
const expanded = ref(false)
const toggle = ref(null)
const dashboard = computed(
  () =>
    ({
      admin: 'AdminDashboard',
      staff: 'StaffDashboard',
      trekker: 'TrekkerDashboard',
    })[auth.role],
)

function closeMenu() {
  expanded.value = false
}

function dismissMenu() {
  if (expanded.value) {
    closeMenu()
    toggle.value.focus()
  }
}

function onFocusOut(event) {
  if (!event.currentTarget.contains(event.relatedTarget)) closeMenu()
}

watch(() => route.fullPath, closeMenu)
</script>

<template>
  <header @keydown.esc="dismissMenu" @focusout="onFocusOut">
    <nav aria-label="Main" class="bar">
      <RouterLink class="brand" :to="{ name: 'Index' }" @click="closeMenu">
        <svg width="40" height="36" viewBox="0 0 44 36" aria-hidden="true">
          <circle cx="32" cy="8" r="6" fill="#f5a93e" />
          <path fill="currentColor" d="M1 32 17 4l8 14 4-6 14 20H1Z" />
          <path fill="white" d="m10 23 7-12 6 11-6-4zM23 28l6-10 7 10-7-5z" />
        </svg>
        TrekManager
      </RouterLink>

      <button
        ref="toggle"
        class="toggle"
        type="button"
        aria-controls="public-links"
        :aria-expanded="expanded"
        :aria-label="expanded ? 'Close menu' : 'Open menu'"
        @click="expanded = !expanded"
      >
        <svg
          width="24"
          height="24"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          stroke-width="2"
          stroke-linecap="round"
          aria-hidden="true"
        >
          <path :d="expanded ? 'M5 5L19 19M19 5L5 19' : 'M3 5H21M3 12H21M3 19H21'" />
        </svg>
      </button>

      <div id="public-links" class="links" :class="{ expanded }" @click="closeMenu">
        <RouterLink :to="{ name: 'Index', hash: '#treks' }">Explore Treks</RouterLink>
        <RouterLink :to="{ name: 'Index', hash: '#destinations' }">Destinations</RouterLink>
        <div v-if="auth.isAuthenticated" class="actions">
          <RouterLink v-if="dashboard" :to="{ name: dashboard }">
            <span class="avatar" aria-hidden="true">{{ auth.user?.name?.[0] }}</span>
            Dashboard
          </RouterLink>
          <button type="button" @click="auth.logout()">Log out</button>
        </div>
        <div v-else class="actions">
          <RouterLink :to="{ name: 'Login' }">Log in</RouterLink>
          <RouterLink class="signup" :to="{ name: 'Register' }">Sign up</RouterLink>
        </div>
      </div>
    </nav>
  </header>
</template>

<style scoped>
header {
  position: sticky;
  top: 0;
  z-index: 1020;
  background: white;
  box-shadow: 0 1px 0 #123b291a;
  color: #20382e;
  font:
    600 1rem system-ui,
    sans-serif;
}

.bar,
.links,
.actions,
a,
button {
  display: flex;
  align-items: center;
}

.bar {
  max-width: 1440px;
  height: var(--header-height);
  margin: auto;
  padding: 0 clamp(16px, 4vw, 64px);
  justify-content: space-between;
  gap: clamp(24px, 5vw, 80px);
}

.links,
.actions {
  gap: clamp(16px, 2.2vw, 36px);
}

.links {
  flex: 1;
}
.actions {
  margin-left: auto;
}

a,
button {
  color: inherit;
  text-decoration: none;
  min-height: 44px;
  border: none;
  background: transparent;
  padding: 0;
  gap: 8px;
  font: inherit;
  cursor: pointer;
}

.brand {
  color: var(--forest);
  font-weight: 800;
  font-size: 1.4rem;
  letter-spacing: -0.9px;
}

a:hover,
button:hover {
  color: var(--accent);
}

.signup {
  background: var(--accent);
  color: white;
  padding: 0 24px;
  border-radius: 32px;
}

.signup:hover {
  background: var(--forest);
  color: white;
}

.avatar {
  display: grid;
  place-items: center;
  border-radius: 50%;
  width: 32px;
  height: 32px;
  background: #e0f2e7;
  color: var(--forest);
  text-transform: uppercase;
}

:focus-visible {
  outline: 3px solid var(--accent);
  outline-offset: 3px;
}

.toggle {
  display: none;
}

@media (max-width: 767px) {
  .toggle {
    display: flex;
    justify-content: center;
    width: 44px;
  }

  .links {
    display: none;
    position: absolute;
    inset: 100% 0 auto;
    flex-direction: column;
    align-items: stretch;
    gap: 4px;
    background: white;
    padding: 8px 20px 20px;
    box-shadow: 0 12px 16px #001d151a;
    max-height: calc(100dvh - var(--header-height));
    overflow-y: auto;
  }

  .links.expanded {
    display: flex;
  }

  .actions {
    margin: 8px 0 0;
    border-top: 1px solid #dde7e1;
    padding-top: 16px;
    justify-content: space-between;
  }
}
</style>
