<template>
  <div id="app">
    <router-view />
  </div>
</template>

<script setup>
import { createApp } from 'vue';
import App from './App.vue';
import router from './router';

createApp(App).use(router).mount('#app');
</script>

<style>
/* global styles */
#app {
  max-width: 800px;
  margin: 0 auto;
}
</style>