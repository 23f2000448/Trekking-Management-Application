import { ref, computed } from 'vue'
import { defineStore } from 'pinia'

export const useAuthStore = defineStore('auth', () => {


  const token = ref(localStorage.getItem('tokenValue'))

  const user = ref(
    JSON.parse(localStorage.getItem('userData')) || null
  )


  const isAuthenticated = computed(() => {
    return token.value !== null
  })

  const role = computed(() => {
    return user.value ? user.value.role : null
  })


  function login(tokenValue, userData) {
    token.value = tokenValue
    user.value = userData

    localStorage.setItem('tokenValue', tokenValue)
    localStorage.setItem('userData', JSON.stringify(userData))
  }

  function logout() {
    token.value = null
    user.value = null

    localStorage.removeItem('tokenValue')
    localStorage.removeItem('userData')
  }

  return {
    token,
    user,
    isAuthenticated,
    role,
    login,
    logout,
  }
})