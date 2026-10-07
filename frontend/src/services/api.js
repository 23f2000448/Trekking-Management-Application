import { useAuthStore } from '@/stores/auth.js';

export async function apiFetch(path, options = {}) {
  const authStore = useAuthStore();
  
  const headers = {
    'Content-Type': 'application/json',
    ...(options.headers || {}),
  };

  if (authStore.token) {
    headers['Authorization'] = `Bearer ${authStore.token}`;
  }

  const response = await fetch(path, {
    ...options,
    headers,
  });

  return response;
}