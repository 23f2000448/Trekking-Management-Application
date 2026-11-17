import { useAuthStore } from '@/stores/auth.js';
import router from '@/router/index.js';

export async function apiFetch(path, options = {}) {
  const authStore = useAuthStore();
  
  const headers = {
    'Content-Type': 'application/json',
    ...(options.headers || {}),
  };

  if (authStore.token) {
    headers['Authorization'] = `Bearer ${authStore.token}`;
  }

  const response = await fetch(path, { ...options, headers });

  if (response.status === 403) {
    const data = await response.clone().json();
    if (data.error === 'Your account has been deactivated.') {
      authStore.logout();
      router.push({ name: 'Login', query: { reason: 'deactivated' } });
    }
  }

  return response;
}