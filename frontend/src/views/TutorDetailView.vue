<template>
  <div class="tutor-detail-view">
    <h2>{{ tutor.name }} ({{ tutor.subject }})</h2>
    <p>경력: {{ tutor.experience }}년</p>
    <p>평점: {{ tutor.rating }} / 5</p>
    <p>{{ tutor.bio }}</p>

    <h3>과외 예약</h3>
    <TutoringSessionForm :tutorId="tutor.id" />

    <h3>후기 작성</h3>
    <ReviewForm :tutorId="tutor.id" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';
import TutoringSessionForm from '@/components/TutoringSessionForm.vue';
import ReviewForm from '@/components/ReviewForm.vue';

const tutor = ref({});
const tutorId = ref(null);

const fetchTutor = async () => {
  try {
    const res = await axios.get(`/api/tutors/${tutorId.value}`);
    tutor.value = res.data;
  } catch (e) {
    console.error(e);
  }
};

onMounted(() => {
  tutorId.value = $route.params.id;
  fetchTutor();
});
</script>

<style scoped>
.tutor-detail-view {
  padding: 1rem;
}
</style>