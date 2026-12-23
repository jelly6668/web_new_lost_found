import { shallowMount } from '@vue/test-utils';
import { createPinia, setActivePinia } from 'pinia';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import LoginPage from './LoginPage.vue';
import { useAuthStore } from '../stores/auth';

const mocks = vi.hoisted(() => ({
  apiPost: vi.fn(),
  routerPush: vi.fn(),
}));

vi.mock('../api', () => ({
  api: { post: mocks.apiPost },
}));

vi.mock('vue-router', () => ({
  useRouter: () => ({ push: mocks.routerPush }),
}));

vi.mock('element-plus', () => ({
  ElMessage: {
    success: vi.fn(),
    error: vi.fn(),
  },
}));

interface LoginSetup {
  form: { username: string; password: string };
  submit: () => Promise<void>;
}

describe('LoginPage', () => {
  beforeEach(() => {
    localStorage.clear();
    setActivePinia(createPinia());
    mocks.apiPost.mockReset();
    mocks.routerPush.mockReset();
    mocks.routerPush.mockResolvedValue(undefined);
  });

  it('logs in, stores auth, and navigates home', async () => {
    mocks.apiPost.mockResolvedValue({
      data: {
        token: 'test-token',
        user: { id: 3, username: 'demo_user' },
      },
    });

    const wrapper = shallowMount(LoginPage, {
      global: {
        stubs: {
          ElCard: { template: '<div><slot /></div>' },
          ElForm: { template: '<form><slot /></form>' },
          ElFormItem: { template: '<div><slot /></div>' },
          ElInput: true,
          ElButton: true,
        },
      },
    });
    const setup = wrapper.vm as unknown as LoginSetup;
    setup.form.username = 'demo_user';
    setup.form.password = '123456';

    await setup.submit();

    expect(mocks.apiPost).toHaveBeenCalledWith('/auth/login', {
      username: 'demo_user',
      password: '123456',
    });
    expect(useAuthStore().isAuthenticated).toBe(true);
    expect(mocks.routerPush).toHaveBeenCalledWith('/');
  });
});
