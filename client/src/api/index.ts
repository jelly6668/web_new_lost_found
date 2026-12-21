import axios from 'axios';

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:3000/api',
  timeout: 10_000,
});

api.interceptors.request.use((config) => {
  const raw = localStorage.getItem('new_lost_found_auth');
  if (!raw) return config;

  try {
    const parsed = JSON.parse(raw) as { token?: unknown };
    if (typeof parsed.token === 'string' && parsed.token) {
      config.headers.set('Authorization', `Bearer ${parsed.token}`);
    }
  } catch {
    localStorage.removeItem('new_lost_found_auth');
  }
  return config;
});

export function resolveImageUrl(url: string | null): string {
  if (!url) return '';
  if (/^https?:\/\//i.test(url)) return url;
  const baseUrl = api.defaults.baseURL ?? 'http://localhost:3000/api';
  return new URL(url, baseUrl).toString();
}
