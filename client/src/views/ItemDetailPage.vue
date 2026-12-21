<script setup lang="ts">
import { computed, onMounted, ref } from 'vue';
import { useRoute } from 'vue-router';
import { ElMessage } from 'element-plus';
import { api, resolveImageUrl } from '../api';
import { MatchRecommendInVue } from '../micro-react/vueAdapters';
import { useAuthStore } from '../stores/auth';
import type { Item, ItemClaim, ItemStatus, MatchItem } from '../types/api';

const route = useRoute();
const auth = useAuthStore();
const itemId = String(route.params.id);
const item = ref<Item | null>(null);
const claims = ref<ItemClaim[]>([]);
const matches = ref<MatchItem[]>([]);
const claimMessage = ref('');
const loading = ref(false);

const isOwner = computed(
  () => item.value !== null && item.value.user_id === auth.user?.id,
);

function statusLabel(status: ItemStatus): string {
  const labels: Record<ItemStatus, string> = {
    open: '开放',
    claimed: '已认领',
    closed: '已关闭',
  };
  return labels[status];
}

async function loadItem(): Promise<void> {
  loading.value = true;
  try {
    const [itemResponse, matchResponse] = await Promise.all([
      api.get<Item>(`/items/${itemId}`),
      api.get<{ matches: MatchItem[] }>(`/items/${itemId}/matches`),
    ]);
    item.value = itemResponse.data;
    matches.value = matchResponse.data.matches;
    if (item.value.user_id === auth.user?.id) {
      await loadClaims();
    }
  } catch {
    ElMessage.error('物品详情加载失败');
  } finally {
    loading.value = false;
  }
}

async function loadClaims(): Promise<void> {
  const response = await api.get<{ claims: ItemClaim[] }>(
    `/items/${itemId}/claims`,
  );
  claims.value = response.data.claims;
}

async function submitClaim(): Promise<void> {
  if (!auth.isAuthenticated) {
    ElMessage.warning('请先登录');
    return;
  }
  try {
    await api.post(`/items/${itemId}/claims`, { message: claimMessage.value });
    claimMessage.value = '';
    ElMessage.success('认领申请已提交');
  } catch {
    ElMessage.error('认领申请提交失败');
  }
}

async function reviewClaim(
  claimId: number,
  status: 'approved' | 'rejected',
): Promise<void> {
  try {
    await api.patch(`/claims/${claimId}`, { status });
    await loadItem();
    ElMessage.success(status === 'approved' ? '已通过' : '已拒绝');
  } catch {
    ElMessage.error('审核失败');
  }
}

onMounted(() => {
  void loadItem();
});
</script>

<template>
  <section v-loading="loading">
    <ElCard v-if="item" :header="item.title">
      <ElImage
        v-if="item.image_url"
        :src="resolveImageUrl(item.image_url)"
        fit="cover"
        class="item-image"
      />
      <p>{{ item.description }}</p>
      <p><strong>分类：</strong>{{ item.category_name }}</p>
      <p><strong>地点：</strong>{{ item.location }}</p>
      <p><strong>状态：</strong>{{ statusLabel(item.status) }}</p>
      <p><strong>发布者：</strong>{{ item.owner_username }}</p>

      <div v-if="auth.isAuthenticated && !isOwner && item.status === 'open'">
        <h3>提交认领申请</h3>
        <ElInput v-model="claimMessage" type="textarea" :rows="3" />
        <ElButton type="primary" @click="submitClaim">提交申请</ElButton>
      </div>

      <div v-if="isOwner">
        <h3>认领申请审核</h3>
        <ElEmpty v-if="claims.length === 0" description="暂无认领申请" />
        <div v-for="claim in claims" :key="claim.id" class="claim">
          <p>{{ claim.claimant_username }} · {{ claim.claimant_contact }}</p>
          <p>{{ claim.message }}</p>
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

    <MatchRecommendInVue :matches="matches" />
  </section>
</template>

<style scoped>
.item-image {
  width: 240px;
  height: 180px;
  margin-bottom: 16px;
}
.claim {
  padding: 12px 0;
  border-bottom: 1px solid #e5e7eb;
}
</style>
