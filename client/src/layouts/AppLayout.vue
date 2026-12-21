<script setup lang="ts">
import { useRouter } from 'vue-router';
import { useAuthStore } from '../stores/auth';

const router = useRouter();
const auth = useAuthStore();

function logout(): void {
  auth.logout();
  void router.push('/');
}
</script>

<template>
  <div class="app-shell">
    <header class="topbar">
      <RouterLink class="brand" to="/" aria-label="寻物失物招领首页">
        <img src="/lost-found-logo.svg" alt="" />
      </RouterLink>
      <nav class="nav">
        <RouterLink to="/">首页</RouterLink>
        <RouterLink to="/publish">发布</RouterLink>
        <RouterLink v-if="auth.isAuthenticated" to="/my">我的</RouterLink>
        <template v-if="auth.isAuthenticated">
          <span>{{ auth.user?.username }}</span>
          <ElButton link type="primary" @click="logout">退出</ElButton>
        </template>
        <template v-else>
          <RouterLink to="/login">登录</RouterLink>
          <RouterLink to="/register">注册</RouterLink>
        </template>
      </nav>
    </header>
    <main class="content">
      <RouterView />
    </main>
  </div>
</template>

<style scoped>
.app-shell {
  min-height: 100vh;
}

.topbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  height: 64px;
  background: #fff;
  border-bottom: 1px solid #e5e7eb;
}

.brand {
  display: inline-flex;
  align-items: center;
}

.brand img {
  display: block;
  width: 236px;
  height: 56px;
}

.nav {
  display: flex;
  align-items: center;
  gap: 20px;
}

.content {
  max-width: 1100px;
  margin: 0 auto;
  padding: 24px;
}
</style>
