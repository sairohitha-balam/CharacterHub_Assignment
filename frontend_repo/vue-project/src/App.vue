<template>
  <div v-if="isLoading" class="loading-state">Loading Movie...</div>
  <div v-if="error" class="error-state">{{ error }}</div>
  
  <div v-if="movieData">
    <MovieHeader :movie="movieData" />
    <main>
      <!-- <Recommendations /> -->
      <CriticsReviews />
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';
import MovieHeader from './components/MovieHeader.vue';
// import Recommendations from './components/Recommendations.vue'; // 1. Import the new component
import CriticsReviews from './components/CriticsReviews.vue';

const movieData = ref(null);
const isLoading = ref(true);
const error = ref(null);

onMounted(async () => {
  try {
    const response = await axios.get('http://www.omdbapi.com/?i=tt3896198&apikey=d2132124');
    if (response.data.Response === "True") {
      movieData.value = response.data;
    } else {
      throw new Error(response.data.Error);
    }
  } catch (err) {
    error.value = "Failed to fetch movie data. Please try again later.";
    console.error("API Fetch Error:", err);
  } finally {
    isLoading.value = false;
  }
});
</script>

<style>
.loading-state, .error-state {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  font-size: 1.5rem;
}
.error-state { color: #e74c3c; }
</style>