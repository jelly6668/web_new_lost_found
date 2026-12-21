<script setup lang="ts">
import { reactive, ref } from 'vue';
import { useRouter } from 'vue-router';
import { ElMessage } from 'element-plus';
import { api } from '../api';
import type { AuthUser } from '../types/api';

const router = useRouter();
const loading = ref(false);
const form = reactive({ username: '', password: '', contact: '' });

async function submit(): Promise<void> {
  loading.value = true;
  try {
    await api.post<AuthUser>('/auth/register', form);
    ElMessage.success('注册成功，请登录');
    await router.push('/login');
  } catch {
    ElMessage.error('注册失败，用户名可能已存在');
  } finally {
    loading.value = false;
  }
}
</script>

<template>
  <ElCard header="注册" class="auth-card">
    <ElForm :model="form" label-position="top" @submit.prevent="submit">
      <ElFormItem label="用户名">
        <ElInput v-model="form.username" autocomplete="username" />
      </ElFormItem>
      <ElFormItem label="密码（至少 6 位）">
        <ElInput v-model="form.password" type="password" autocomplete="new-password" />
      </ElFormItem>
      <ElFormItem label="联系方式">
        <ElInput v-model="form.contact" />
      </ElFormItem>
      <ElButton type="primary" :loading="loading" @click="submit">注册</ElButton>
    </ElForm>
  </ElCard>
</template>

<style scoped>
.auth-card {
  max-width: 440px;
  margin: 40px auto;
}
</style>
