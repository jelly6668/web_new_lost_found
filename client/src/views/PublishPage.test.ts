import { shallowMount } from '@vue/test-utils';
import { createPinia, setActivePinia } from 'pinia';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import PublishPage from './PublishPage.vue';
import { useAuthStore } from '../stores/auth';

const mocks = vi.hoisted(() => ({
  apiPost: vi.fn(),
  routerPush: vi.fn(),
  routerReplace: vi.fn(),
}));

vi.mock('../api', () => ({
  api: { post: mocks.apiPost },
}));

vi.mock('vue-router', () => ({
  useRouter: () => ({
    push: mocks.routerPush,
    replace: mocks.routerReplace,
  }),
}));

vi.mock('element-plus', () => ({
  ElMessage: {
    success: vi.fn(),
    error: vi.fn(),
  },
}));

interface PublishSetup {
  form: {
    type: 'lost' | 'found';
    category_id: number;
    title: string;
    description: string;
    location: string;
    happen_time: string;
  };
  submit: () => Promise<void>;
}

describe('PublishPage', () => {
  beforeEach(() => {
    localStorage.clear();
    setActivePinia(createPinia());
    mocks.apiPost.mockReset();
    mocks.routerPush.mockReset();
    mocks.routerReplace.mockReset();
    mocks.routerPush.mockResolvedValue(undefined);
  });

  it('submits a publish form and navigates to the created item', async () => {
    useAuthStore().setAuth('token', { id: 1, username: 'publisher' });
    mocks.apiPost.mockResolvedValue({ data: { id: 9 } });
    const wrapper = shallowMount(PublishPage, {
      global: {
        stubs: {
          ElCard: { template: '<div><slot /></div>' },
          ElForm: { template: '<form><slot /></form>' },
          ElFormItem: { template: '<div><slot /></div>' },
          ElRadioGroup: true,
          ElRadioButton: true,
          ElSelect: true,
          ElOption: true,
          ElInput: true,
          ElButton: true,
        },
      },
    });
    const setup = wrapper.vm as unknown as PublishSetup;
    setup.form.type = 'found';
    setup.form.category_id = 2;
    setup.form.title = '拾到耳机';
    setup.form.description = '白色无线耳机';
    setup.form.location = '教学楼';
    setup.form.happen_time = '2026-12-20T16:10';

    await setup.submit();

    expect(mocks.apiPost).toHaveBeenCalledWith(
      '/items',
      expect.any(FormData),
    );
    expect(mocks.routerPush).toHaveBeenCalledWith('/items/9');
  });
});
