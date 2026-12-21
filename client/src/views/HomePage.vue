<script setup lang="ts">
import { computed, onMounted, reactive, ref } from 'vue';
import { ElMessage } from 'element-plus';
import { api } from '../api';
import { StatsDashboardInVue } from '../micro-react/vueAdapters';
import type {
  CategoryStat,
  Item,
  ItemListResponse,
  ItemStatus,
  TrendStat,
} from '../types/api';

const filters = reactive<{ keyword: string; category: string; status: ItemStatus | '' }>({
  keyword: '',
  category: '',
  status: '',
});
const items = ref<Item[]>([]);
const loading = ref(false);
const page = ref(1);
const pageSize = ref(9);
const total = ref(0);
const categoryStats = ref<CategoryStat[]>([]);
const trendStats = ref<TrendStat[]>([]);

const chartCategories = computed(() =>
  categoryStats.value.map((item) => ({
    name: item.category_name,
    value: item.item_count,
  })),
);
const chartTrend = computed(() =>
  trendStats.value.map((item) => ({
    date: item.date,
    count: item.item_count,
  })),
);

function statusLabel(status: ItemStatus): string {
  const labels: Record<ItemStatus, string> = {
    open: '开放',
    claimed: '已认领',
    closed: '已关闭',
  };
  return labels[status];
}

async function loadItems(): Promise<void> {
  loading.value = true;
  try {
    const response = await api.get<ItemListResponse>('/items', {
      params: {
        keyword: filters.keyword,
        category: filters.category,
        status: filters.status,
        page: page.value,
        pageSize: pageSize.value,
      },
    });
    items.value = response.data.items;
    total.value = response.data.pagination.total;
  } catch {
    ElMessage.error('物品列表加载失败');
  } finally {
    loading.value = false;
  }
}

async function loadStats(): Promise<void> {
  try {
    const [categories, trend] = await Promise.all([
      api.get<{ categories: CategoryStat[] }>('/stats/categories'),
      api.get<{ trend: TrendStat[] }>('/stats/trend', { params: { days: 7 } }),
    ]);
    categoryStats.value = categories.data.categories;
    trendStats.value = trend.data.trend;
  } catch {
    categoryStats.value = [];
    trendStats.value = [];
  }
}

function applyFilters(): void {
  page.value = 1;
  void loadItems();
}

function changePage(nextPage: number): void {
  page.value = nextPage;
  void loadItems();
}

onMounted(() => {
  void loadItems();
  void loadStats();
});
</script>

<template>
  <section>
    <h1>失物招领</h1>
    <ElForm inline label-position="top" class="filter-form">
      <ElFormItem label="关键词">
        <ElInput v-model="filters.keyword" placeholder="搜索物品" />
      </ElFormItem>
      <ElFormItem label="分类">
        <ElSelect v-model="filters.category" placeholder="全部分类" clearable>
          <ElOption label="证件" value="证件" />
          <ElOption label="电子产品" value="电子产品" />
          <ElOption label="书籍文具" value="书籍文具" />
          <ElOption label="其他" value="其他" />
        </ElSelect>
      </ElFormItem>
      <ElFormItem label="状态">
        <ElSelect v-model="filters.status" placeholder="全部状态" clearable>
          <ElOption label="开放" value="open" />
          <ElOption label="已认领" value="claimed" />
          <ElOption label="已关闭" value="closed" />
        </ElSelect>
      </ElFormItem>
      <ElFormItem label=" ">
        <ElButton type="primary" :loading="loading" @click="applyFilters">筛选</ElButton>
      </ElFormItem>
    </ElForm>

    <div v-loading="loading" class="item-grid">
      <ElCard v-for="item in items" :key="item.id" class="item-card">
        <RouterLink :to="`/items/${item.id}`">
          <h2>{{ item.title }}</h2>
          <p>{{ item.description }}</p>
          <p><strong>{{ item.category_name }}</strong> · {{ item.location }}</p>
          <ElTag>{{ statusLabel(item.status) }}</ElTag>
        </RouterLink>
      </ElCard>
    </div>
    <ElEmpty v-if="!loading && items.length === 0" description="暂无物品" />
    <ElPagination
      v-if="total > pageSize"
      v-model:current-page="page"
      :page-size="pageSize"
      :total="total"
      layout="prev, pager, next"
      @current-change="changePage"
    />

    <StatsDashboardInVue :categories="chartCategories" :trend="chartTrend" />
  </section>
</template>

<style scoped>
.filter-form {
  margin-top: 24px;
  padding: 20px;
  background: #fff;
  border-radius: 8px;
}
.item-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 16px;
  margin-top: 24px;
}
.item-card h2 {
  margin-top: 0;
}
</style>
