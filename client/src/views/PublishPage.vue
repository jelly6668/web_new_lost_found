<script setup lang="ts">
import { reactive, ref } from 'vue';
import { useRouter } from 'vue-router';
import { ElMessage } from 'element-plus';
import { api } from '../api';
import { useAuthStore } from '../stores/auth';
import type { Item, ItemType } from '../types/api';

const router = useRouter();
const auth = useAuthStore();
if (!auth.isAuthenticated) {
  void router.replace('/login');
}

const loading = ref(false);
const imageFile = ref<File | null>(null);
const form = reactive<{
  type: ItemType;
  category_id: number;
  title: string;
  description: string;
  location: string;
  happen_time: string;
}>({
  type: 'lost',
  category_id: 1,
  title: '',
  description: '',
  location: '',
  happen_time: '',
});

function onImageChange(event: Event): void {
  const input = event.target as HTMLInputElement;
  imageFile.value = input.files?.[0] ?? null;
}

async function submit(): Promise<void> {
  loading.value = true;
  try {
    const data = new FormData();
    data.append('type', form.type);
    data.append('category_id', String(form.category_id));
    data.append('title', form.title);
    data.append('description', form.description);
    data.append('location', form.location);
    data.append('happen_time', form.happen_time);
    if (imageFile.value) data.append('image', imageFile.value);

    const response = await api.post<Item>('/items', data);
    ElMessage.success('发布成功');
    await router.push(`/items/${response.data.id}`);
  } catch {
    ElMessage.error('发布失败，请检查必填项和登录状态');
  } finally {
    loading.value = false;
  }
}
</script>

<template>
  <ElCard header="发布物品">
    <ElForm :model="form" label-position="top">
      <ElFormItem label="类型">
        <ElRadioGroup v-model="form.type">
          <ElRadioButton value="lost">丢失</ElRadioButton>
          <ElRadioButton value="found">拾到</ElRadioButton>
        </ElRadioGroup>
      </ElFormItem>
      <ElFormItem label="分类">
        <ElSelect v-model="form.category_id">
          <ElOption label="证件" :value="1" />
          <ElOption label="电子产品" :value="2" />
          <ElOption label="书籍文具" :value="3" />
          <ElOption label="其他" :value="4" />
        </ElSelect>
      </ElFormItem>
      <ElFormItem label="标题"><ElInput v-model="form.title" /></ElFormItem>
      <ElFormItem label="描述">
        <ElInput v-model="form.description" type="textarea" :rows="4" />
      </ElFormItem>
      <ElFormItem label="地点"><ElInput v-model="form.location" /></ElFormItem>
      <ElFormItem label="发生时间">
        <ElInput v-model="form.happen_time" type="datetime-local" />
      </ElFormItem>
      <ElFormItem label="图片">
        <input type="file" accept="image/*" @change="onImageChange" />
      </ElFormItem>
      <ElButton type="primary" :loading="loading" @click="submit">发布</ElButton>
    </ElForm>
  </ElCard>
</template>
