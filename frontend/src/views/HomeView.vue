<template>
  <div class="home-view">
    <h1>과외 플랫폼에 오신 것을 환영합니다!</h1>
    <TutorList />
  </div>
</template>

<script setup>
import TutorList from '@/components/TutorList.vue';
</script>

<style scoped>
.home-view {
  padding: 1rem;
}
</style>