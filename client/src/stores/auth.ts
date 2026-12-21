import { computed, ref } from 'vue';
import { defineStore } from 'pinia';

export interface AuthUser {
  id: number;
  username: string;
}

interface StoredAuth {
  token: string;
  user: AuthUser;
}

const storageKey = 'new_lost_found_auth';

function readStoredAuth(): StoredAuth | null {
  const value = localStorage.getItem(storageKey);
  if (!value) return null;

  try {
    const parsed = JSON.parse(value) as Partial<StoredAuth>;
    if (
      typeof parsed.token === 'string' &&
      typeof parsed.user?.id === 'number' &&
      typeof parsed.user.username === 'string'
    ) {
      return { token: parsed.token, user: parsed.user };
    }
  } catch {
    localStorage.removeItem(storageKey);
  }
  return null;
}

export const useAuthStore = defineStore('auth', () => {
  const stored = readStoredAuth();
  const token = ref(stored?.token ?? '');
  const user = ref<AuthUser | null>(stored?.user ?? null);
  const isAuthenticated = computed(() => Boolean(token.value && user.value));

  function setAuth(nextToken: string, nextUser: AuthUser): void {
    token.value = nextToken;
    user.value = nextUser;
    localStorage.setItem(
      storageKey,
      JSON.stringify({ token: nextToken, user: nextUser }),
    );
  }

  function logout(): void {
    token.value = '';
    user.value = null;
    localStorage.removeItem(storageKey);
  }

  return { token, user, isAuthenticated, setAuth, logout };
});
