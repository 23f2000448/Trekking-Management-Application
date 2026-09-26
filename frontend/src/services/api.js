import { authStore } from '@/store/auth.js';

export async function apiFetch(path, options = {}) {
  const headers = {
    'Content-Type': 'application/json',
    ...(options.headers || {}),
  };

  if (authStore.token.value) {
    headers['Authorization'] = `Bearer ${authStore.token.value}`;
  };

  const response = await fetch(path, {
    ...options,
    headers,
  })

  return response;
}