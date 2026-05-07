<template>
  <div class="tutor-list">
    <h2>과외 교사 목록</h2>
    <ul>
      <li v-for="tutor in tutors" :key="tutor.id" class="tutor-item">
        <router-link :to="{ name: 'TutorDetail', params: { id: tutor.id } }">
          <h3>{{ tutor.name }}</h3>
          <p>과목: {{ tutor.subject }}</p>
          <p>경력: {{ tutor.experience }}년</p>
          <p>평점: {{ tutor.rating }} / 5</p>
        </router-link>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';

const tutors = ref([]);

const fetchTutors = async () => {
  try {
    const response = await axios.get('/api/tutors');
    tutors.value = response.data;
  } catch (error) {
    console.error('Error fetching tutors:', error);
  }
};

onMounted(() => {
  fetchTutors();
});
</script>

<style scoped>
.tutor-list {
  padding: 1rem;
}
.tutor-item {
  border: 1px solid #ddd;
  border-radius: 4px;
  padding: 0.5rem;
  margin-bottom: 0.5rem;
}
</style>