<template>
    <div class="recommendations-container">
      <h3>Recommendations</h3>
      <div class="scroller">
        <div class="rec-card" v-for="rec in recommendations" :key="rec.title">
          <img :src="rec.img" :alt="rec.title">
          <div class="rec-info">
            <p>{{ rec.title }}</p>
            <span>{{ rec.score }}%</span>
          </div>
          <div class="rec-hover-info">
            <h4>{{ rec.title }}</h4>
            <p>An exciting adventure with great action and humor.</p>
            <button>View Details</button>
          </div>
        </div>
      </div>
    </div>
  </template>
  
  <script setup>
  import { ref } from 'vue';
  const recommendations = ref([
    { title: 'Guardians of the Galaxy', score: 79, img: 'https://www.themoviedb.org/t/p/w250_and_h141_face/5zvVp2f5l3O6t1eP6s22AsoVPIc.jpg' },
    { title: 'Spider-Man: Homecoming', score: 74, img: 'https://www.themoviedb.org/t/p/w250_and_h141_face/tX0o4ACbpcP93fU6p523wEo2B2.jpg' },
    { title: 'Captain America: Civil War', score: 74, img: 'https://www.themoviedb.org/t/p/w250_and_h141_face/dK12GagC3O0d4a9XhIe4i2L3NqI.jpg' },
    { title: 'Thor: Ragnarok', score: 76, img: 'https://www.themoviedb.org/t/p/w250_and_h141_face/kaIfm5ryEOwYg8mLbq8HkPuM1Fo.jpg' },
  ]);
  </script>
  
  <style scoped>
  .recommendations-container {
    max-width: 1300px;
    margin: 0 auto;
    padding: 30px 40px;
    background-color: white;
    color: black;
  }
  h3 { font-size: 1.4rem; margin-bottom: 20px; }
  .scroller { display: flex; overflow-x: auto; gap: 20px; padding-bottom: 15px; }
  .rec-card {
    position: relative;
    flex: 0 0 250px;
    border-radius: 8px;
    overflow: hidden;
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    cursor: pointer;
    transition: transform 0.3s ease;
  }
  .rec-card:hover {
    transform: scale(1.05);
  }
  .rec-card img { width: 100%; display: block; }
  .rec-info { display: flex; justify-content: space-between; padding: 10px; }
  .rec-info p { font-weight: 600; }
  
  /* The hover overlay styles */
  .rec-hover-info {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(3, 37, 65, 0.9);
    color: white;
    padding: 20px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    opacity: 0;
    transition: opacity 0.3s ease;
  }
  .rec-card:hover .rec-hover-info {
    opacity: 1;
  }
  .rec-hover-info h4 { margin-bottom: 10px; }
  .rec-hover-info p { margin-bottom: 20px; font-size: 0.9rem; }
  .rec-hover-info button { padding: 8px 15px; border: none; border-radius: 15px; cursor: pointer; }
  
  @media (max-width: 768px) {
    .recommendations-container {
      padding: 20px;
    }
  }
  </style>