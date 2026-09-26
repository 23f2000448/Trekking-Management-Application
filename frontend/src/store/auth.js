import { ref, computed } from 'vue'

const token = ref(localStorage.getItem('tokenValue'))
const user = ref(
  JSON.parse(localStorage.getItem('userData')) || null
)

export const authStore = {
  token: token,
  user: user,

  isAuthenticated: computed(function () {
    return token.value !== null
  }),

  role: computed(function () {
    if (user.value) {
      return user.value.role
    }

    return null
  }),

  login: function (tokenValue, userData) {
    token.value = tokenValue
    user.value = userData

    localStorage.setItem('tokenValue', tokenValue)
    localStorage.setItem('userData', JSON.stringify(userData))
  },

  logout: function () {
    token.value = null
    user.value = null

    localStorage.removeItem('tokenValue')
    localStorage.removeItem('userData')
  },
}
