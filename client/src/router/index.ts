import { createRouter, createWebHistory } from 'vue-router';
import HomePage from '../views/HomePage.vue';
import LoginPage from '../views/LoginPage.vue';
import RegisterPage from '../views/RegisterPage.vue';
import ItemDetailPage from '../views/ItemDetailPage.vue';
import PublishPage from '../views/PublishPage.vue';
import MyPage from '../views/MyPage.vue';

export const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', name: 'home', component: HomePage },
    { path: '/login', name: 'login', component: LoginPage },
    { path: '/register', name: 'register', component: RegisterPage },
    { path: '/items/:id', name: 'item-detail', component: ItemDetailPage },
    { path: '/publish', name: 'publish', component: PublishPage },
    { path: '/my', name: 'my', component: MyPage },
  ],
});
