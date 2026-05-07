<template>
  <router-view />
</template>

<script setup>
import { createRouter, createWebHistory } from 'vue-router';
import HomeView from '@/views/HomeView.vue';
import TutorDetailView from '@/views/TutorDetailView.vue';

const routes = [
  { path: '/', name: 'Home', component: HomeView },
  { path: '/tutor/:id', name: 'TutorDetail', component: TutorDetailView, props: true },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
</script>

<style>
/* global styles */
body {
  font-family: Arial, sans-serif;
  margin: 0;
  padding: 0;
}
</style>