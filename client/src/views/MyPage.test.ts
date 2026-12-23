import { flushPromises, shallowMount } from '@vue/test-utils';
import { createPinia, setActivePinia } from 'pinia';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import MyPage from './MyPage.vue';
import { useAuthStore } from '../stores/auth';

const mocks = vi.hoisted(() => ({
  apiGet: vi.fn(),
  apiPatch: vi.fn(),
  routerReplace: vi.fn(),
}));

vi.mock('../api', () => ({
  api: {
    get: mocks.apiGet,
    patch: mocks.apiPatch,
  },
}));

vi.mock('vue-router', () => ({
  useRouter: () => ({ replace: mocks.routerReplace }),
}));

vi.mock('element-plus', () => ({
  ElMessage: {
    success: vi.fn(),
    error: vi.fn(),
  },
}));

describe('MyPage', () => {
  beforeEach(() => {
    localStorage.clear();
    setActivePinia(createPinia());
    mocks.apiGet.mockReset();
    mocks.apiPatch.mockReset();
    mocks.routerReplace.mockReset();
    mocks.apiGet.mockImplementation((url: string) => {
      if (url === '/items/mine') {
        return Promise.resolve({
          data: {
            items: [
              {
                id: 1,
                title: '遗失学生证',
                status: 'open',
              },
            ],
          },
        });
      }
      if (url === '/claims/my') {
        return Promise.resolve({ data: { claims: [] } });
      }
      return Promise.resolve({
        data: {
          claims: [
            {
              id: 2,
              item_id: 1,
              claimant_id: 3,
              claimant_username: 'claimant',
              claimant_contact: 'claimant@example.com',
              message: '这是我的学生证',
              status: 'pending',
              created_at: '2026-12-20',
            },
          ],
        },
      });
    });
  });

  it('loads personal items and claim requests', async () => {
    useAuthStore().setAuth('token', { id: 1, username: 'owner' });
    const wrapper = shallowMount(MyPage, {
      global: {
        stubs: {
          ElCard: {
            props: ['header'],
            template: '<div><h2>{{ header }}</h2><slot /></div>',
          },
          ElEmpty: true,
          ElTag: { template: '<span><slot /></span>' },
          ElButton: true,
          RouterLink: { template: '<a><slot /></a>' },
        },
      },
    });

    await flushPromises();

    expect(wrapper.text()).toContain('我的');
    expect(wrapper.text()).toContain('遗失学生证');
    expect(wrapper.text()).toContain('claimant');
    expect(mocks.apiGet).toHaveBeenCalledWith('/items/mine');
    expect(mocks.apiGet).toHaveBeenCalledWith('/claims/my');
    expect(mocks.apiGet).toHaveBeenCalledWith('/items/1/claims');
  });
});
