import { flushPromises, shallowMount } from '@vue/test-utils';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import HomePage from './HomePage.vue';

const mocks = vi.hoisted(() => ({
  apiGet: vi.fn(),
}));

vi.mock('../api', () => ({
  api: { get: mocks.apiGet },
}));

vi.mock('../micro-react/vueAdapters', () => ({
  StatsDashboardInVue: { template: '<div data-testid="stats" />' },
}));

vi.mock('element-plus', () => ({
  ElMessage: { error: vi.fn() },
}));

describe('HomePage', () => {
  beforeEach(() => {
    mocks.apiGet.mockReset();
    mocks.apiGet.mockImplementation((url: string) => {
      if (url === '/items') {
        return Promise.resolve({
          data: {
            items: [
              {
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
                owner_username: 'demo_user',
              },
            ],
            pagination: { page: 1, pageSize: 9, total: 1 },
          },
        });
      }
      if (url === '/stats/categories') {
        return Promise.resolve({
          data: { categories: [{ category_id: 1, category_name: '证件', item_count: 1 }] },
        });
      }
      return Promise.resolve({
        data: { trend: [{ date: '2026-12-20', item_count: 1 }] },
      });
    });
  });

  it('loads and renders item list and filter controls', async () => {
    const wrapper = shallowMount(HomePage, {
      global: {
        directives: { loading: {} },
        stubs: {
          ElCard: { template: '<div><slot /></div>' },
          ElForm: { template: '<form><slot /></form>' },
          ElFormItem: { template: '<div><slot /></div>' },
          ElInput: true,
          ElSelect: true,
          ElOption: true,
          ElButton: true,
          ElTag: { template: '<span><slot /></span>' },
          ElEmpty: true,
          ElPagination: true,
          RouterLink: { template: '<a><slot /></a>' },
          StatsDashboardInVue: true,
        },
      },
    });

    await flushPromises();

    expect(wrapper.text()).toContain('失物招领');
    expect(wrapper.text()).toContain('遗失学生证');
    expect(wrapper.text()).toContain('证件');
    expect(mocks.apiGet).toHaveBeenCalledWith(
      '/items',
      expect.objectContaining({ params: expect.any(Object) }),
    );
    expect(mocks.apiGet).toHaveBeenCalledWith('/stats/categories');
    expect(mocks.apiGet).toHaveBeenCalledWith('/stats/trend', {
      params: { days: 7 },
    });
  });
});
