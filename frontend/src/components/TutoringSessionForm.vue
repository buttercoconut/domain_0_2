<template>
  <div class="session-form">
    <h2>과외 예약</h2>
    <form @submit.prevent="submitForm">
      <label for="tutor">교사 선택</label>
      <select v-model="form.tutorId" required>
        <option v-for="tutor in tutors" :key="tutor.id" :value="tutor.id">
          {{ tutor.name }} ({{ tutor.subject }})
        </option>
      </select>

      <label for="date">날짜</label>
      <input type="date" v-model="form.date" required />

      <label for="time">시간</label>
      <input type="time" v-model="form.time" required />

      <label for="price">가격</label>
      <input type="number" v-model="form.price" required />

      <button type="submit">예약하기</button>
    </form>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';

const tutors = ref([]);
const form = ref({
  tutorId: '',
  date: '',
  time: '',
  price: 0,
});

const fetchTutors = async () => {
  try {
    const res = await axios.get('/api/tutors');
    tutors.value = res.data;
  } catch (e) {
    console.error(e);
  }
};

const submitForm = async () => {
  try {
    await axios.post('/api/tutoring_sessions', form.value);
    alert('예약이 완료되었습니다.');
  } catch (e) {
    console.error(e);
    alert('예약 실패');
  }
};

onMounted(() => {
  fetchTutors();
});
</script>

<style scoped>
.session-form {
  padding: 1rem;
}
form {
  display: flex;
  flex-direction: column;
}
label {
  margin-top: 0.5rem;
}
input, select {
  padding: 0.5rem;
  margin-top: 0.25rem;
}
button {
  margin-top: 1rem;
  padding: 0.5rem;
}
</style>