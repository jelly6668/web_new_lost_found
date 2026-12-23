import { flushPromises, shallowMount } from '@vue/test-utils';
import { createPinia, setActivePinia } from 'pinia';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import ItemDetailPage from './ItemDetailPage.vue';
import { useAuthStore } from '../stores/auth';

const mocks = vi.hoisted(() => ({
  apiGet: vi.fn(),
}));

vi.mock('../api', () => ({
  api: { get: mocks.apiGet },
  resolveImageUrl: (url: string) => url,
}));

vi.mock('vue-router', () => ({
  useRoute: () => ({ params: { id: '1' } }),
}));

vi.mock('../micro-react/vueAdapters', () => ({
  MatchRecommendInVue: { template: '<div data-testid="matches" />' },
}));

vi.mock('element-plus', () => ({
  ElMessage: {
    success: vi.fn(),
    error: vi.fn(),
    warning: vi.fn(),
  },
}));

describe('ItemDetailPage', () => {
  beforeEach(() => {
    localStorage.clear();
    setActivePinia(createPinia());
    mocks.apiGet.mockReset();
    mocks.apiGet.mockImplementation((url: string) => {
      if (url === '/items/1') {
        return Promise.resolve({
          data: {
            id: 1,
            user_id: 1,
            type: 'lost',
            category_id: 1,
            title: '遗失学生证',
            description: '蓝色卡套',
            location: '图书馆',
            happen_time: '2026-12-20 14:30:00',
            image_url: null,
            status: 'open',
            created_at: '2026-12-20 14:30:00',
            category_name: '证件',
            owner_username: 'owner',
          },
        });
      }
      return Promise.resolve({ data: { matches: [] } });
    });
  });

  it('renders item details and claim form for another authenticated user', async () => {
    useAuthStore().setAuth('token', { id: 2, username: 'claimant' });
    const wrapper = shallowMount(ItemDetailPage, {
      global: {
        directives: { loading: {} },
        stubs: {
          ElCard: {
            props: ['header'],
            template: '<div><h2>{{ header }}</h2><slot /></div>',
          },
          ElImage: true,
          ElInput: true,
          ElButton: true,
          ElTag: true,
          ElEmpty: true,
          MatchRecommendInVue: true,
        },
      },
    });

    await flushPromises();

    expect(wrapper.text()).toContain('遗失学生证');
    expect(wrapper.text()).toContain('蓝色卡套');
    expect(wrapper.text()).toContain('提交认领申请');
  });
});
