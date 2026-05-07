<template>
  <div class="review-form">
    <h2>과외 후기 작성</h2>
    <form @submit.prevent="submitReview">
      <label for="rating">평점 (1-5)</label>
      <input type="number" v-model="review.rating" min="1" max="5" required />

      <label for="comment">코멘트</label>
      <textarea v-model="review.comment" rows="4" required />

      <button type="submit">후기 등록</button>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import axios from 'axios';

const review = ref({
  rating: 5,
  comment: '',
});

const submitReview = async () => {
  try {
    await axios.post('/api/reviews', review.value);
    alert('후기가 등록되었습니다.');
    review.value = { rating: 5, comment: '' };
  } catch (e) {
    console.error(e);
    alert('등록 실패');
  }
};
</script>

<style scoped>
.review-form {
  padding: 1rem;
}
form {
  display: flex;
  flex-direction: column;
}
label {
  margin-top: 0.5rem;
}
input, textarea {
  padding: 0.5rem;
  margin-top: 0.25rem;
}
button {
  margin-top: 1rem;
  padding: 0.5rem;
}
</style>