<script setup lang="ts">
import { onMounted, reactive, ref } from 'vue';
import { useRouter } from 'vue-router';
import { ElMessage } from 'element-plus';
import { api } from '../api';
import { useAuthStore } from '../stores/auth';
import type { Item, ItemClaim, MyClaim } from '../types/api';

const router = useRouter();
const auth = useAuthStore();
if (!auth.isAuthenticated) {
  void router.replace('/login');
}

const mineItems = ref<Item[]>([]);
const myClaims = ref<MyClaim[]>([]);
const claimsByItem = reactive<Record<number, ItemClaim[]>>({});

async function loadMyData(): Promise<void> {
  try {
    const [itemsResponse, claimsResponse] = await Promise.all([
      api.get<{ items: Item[] }>('/items/mine'),
      api.get<{ claims: MyClaim[] }>('/claims/my'),
    ]);
    mineItems.value = itemsResponse.data.items;
    myClaims.value = claimsResponse.data.claims;

    const entries = await Promise.all(
      mineItems.value.map(async (item) => {
        const response = await api.get<{ claims: ItemClaim[] }>(
          `/items/${item.id}/claims`,
        );
        return [item.id, response.data.claims] as const;
      }),
    );
    for (const [itemId, claims] of entries) {
      claimsByItem[itemId] = claims;
    }
  } catch {
    ElMessage.error('个人数据加载失败');
  }
}

async function reviewClaim(
  claimId: number,
  status: 'approved' | 'rejected',
): Promise<void> {
  try {
    await api.patch(`/claims/${claimId}`, { status });
    await loadMyData();
    ElMessage.success(status === 'approved' ? '已通过' : '已拒绝');
  } catch {
    ElMessage.error('审核失败');
  }
}

onMounted(() => {
  void loadMyData();
});
</script>

<template>
  <section>
    <h1>我的</h1>
    <ElCard header="我的发布">
      <ElEmpty v-if="mineItems.length === 0" description="暂无发布" />
      <div v-for="item in mineItems" :key="item.id" class="mine-item">
        <RouterLink :to="`/items/${item.id}`">
          <h2>{{ item.title }}</h2>
        </RouterLink>
        <ElTag>{{ item.status }}</ElTag>
        <div v-for="claim in claimsByItem[item.id] ?? []" :key="claim.id" class="claim">
          <p>{{ claim.claimant_username }}：{{ claim.message }}</p>
          <ElTag>{{ claim.status }}</ElTag>
          <template v-if="claim.status === 'pending'">
            <ElButton type="success" @click="reviewClaim(claim.id, 'approved')">
              通过
            </ElButton>
            <ElButton type="danger" @click="reviewClaim(claim.id, 'rejected')">
              拒绝
            </ElButton>
          </template>
        </div>
      </div>
    </ElCard>

    <ElCard header="我的认领申请" class="claims-card">
      <ElEmpty v-if="myClaims.length === 0" description="暂无认领申请" />
      <div v-for="claim in myClaims" :key="claim.id" class="claim">
        <RouterLink :to="`/items/${claim.item_id}`">
          <strong>{{ claim.item_title }}</strong>
        </RouterLink>
        <p>{{ claim.message }}</p>
        <ElTag>{{ claim.status }}</ElTag>
      </div>
    </ElCard>
  </section>
</template>

<style scoped>
.claims-card {
  margin-top: 24px;
}
.mine-item,
.claim {
  padding: 12px 0;
  border-bottom: 1px solid #e5e7eb;
}
</style>
