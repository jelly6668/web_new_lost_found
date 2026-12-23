import { createPinia, setActivePinia } from 'pinia';
import { beforeEach, describe, expect, it } from 'vitest';
import { useAuthStore } from './auth';

describe('auth store', () => {
  beforeEach(() => {
    localStorage.clear();
    setActivePinia(createPinia());
  });

  it('stores authentication data and exposes authenticated state', () => {
    const auth = useAuthStore();

    auth.setAuth('test-token', { id: 7, username: 'tester' });

    expect(auth.token).toBe('test-token');
    expect(auth.user).toEqual({ id: 7, username: 'tester' });
    expect(auth.isAuthenticated).toBe(true);
    expect(JSON.parse(localStorage.getItem('new_lost_found_auth') ?? '{}')).toEqual({
      token: 'test-token',
      user: { id: 7, username: 'tester' },
    });
  });

  it('clears authentication data on logout', () => {
    const auth = useAuthStore();
    auth.setAuth('test-token', { id: 7, username: 'tester' });

    auth.logout();

    expect(auth.token).toBe('');
    expect(auth.user).toBeNull();
    expect(auth.isAuthenticated).toBe(false);
    expect(localStorage.getItem('new_lost_found_auth')).toBeNull();
  });
});
