import { shallowMount } from '@vue/test-utils';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import RegisterPage from './RegisterPage.vue';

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

interface RegisterSetup {
  form: { username: string; password: string; contact: string };
  submit: () => Promise<void>;
}

describe('RegisterPage', () => {
  beforeEach(() => {
    mocks.apiPost.mockReset();
    mocks.routerPush.mockReset();
    mocks.routerPush.mockResolvedValue(undefined);
  });

  it('registers a new account and navigates to login', async () => {
    mocks.apiPost.mockResolvedValue({ data: { id: 4, username: 'new_user' } });
    const wrapper = shallowMount(RegisterPage, {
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
    const setup = wrapper.vm as unknown as RegisterSetup;
    setup.form.username = 'new_user';
    setup.form.password = '123456';
    setup.form.contact = 'new@example.com';

    await setup.submit();

    expect(mocks.apiPost).toHaveBeenCalledWith('/auth/register', {
      username: 'new_user',
      password: '123456',
      contact: 'new@example.com',
    });
    expect(mocks.routerPush).toHaveBeenCalledWith('/login');
  });
});
