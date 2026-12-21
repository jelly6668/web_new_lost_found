<script setup lang="ts">
import { reactive, ref } from 'vue';
import { useRouter } from 'vue-router';
import { ElMessage } from 'element-plus';
import { api } from '../api';
import { useAuthStore } from '../stores/auth';
import type { LoginResponse } from '../types/api';

const router = useRouter();
const auth = useAuthStore();
const loading = ref(false);
const form = reactive({ username: '', password: '' });

async function submit(): Promise<void> {
  loading.value = true;
  try {
    const response = await api.post<LoginResponse>('/auth/login', form);
    auth.setAuth(response.data.token, response.data.user);
    ElMessage.success('登录成功');
    await router.push('/');
  } catch {
    ElMessage.error('登录失败，请检查用户名和密码');
  } finally {
    loading.value = false;
  }
}
</script>

<template>
  <ElCard header="登录" class="auth-card">
    <ElForm :model="form" label-position="top" @submit.prevent="submit">
      <ElFormItem label="用户名">
        <ElInput v-model="form.username" autocomplete="username" />
      </ElFormItem>
      <ElFormItem label="密码">
        <ElInput v-model="form.password" type="password" autocomplete="current-password" />
      </ElFormItem>
      <ElButton type="primary" :loading="loading" @click="submit">登录</ElButton>
    </ElForm>
  </ElCard>
</template>

<style scoped>
.auth-card {
  max-width: 440px;
  margin: 40px auto;
}
</style>
