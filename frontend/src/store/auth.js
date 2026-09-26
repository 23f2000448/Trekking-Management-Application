import { ref, computed } from 'vue'

const token = ref(null);
const user = ref(null);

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
  },

  logout: function () {
    token.value = null
    user.value = null
  },
};