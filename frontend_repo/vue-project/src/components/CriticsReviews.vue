<template>
    <div class="reviews-section">
      <div class="reviews-header">
        <h2>Critics Reviews</h2>
        <button class="view-more-btn">VIEW MORE (23)</button>
      </div>
      <div class="reviews-scroller">
        <div v-for="review in reviews" :key="review.critic" class="review-card">
          <div class="critic-info">
            <img :src="review.avatar" class="critic-avatar" />
            <div>
              <span class="critic-name">{{ review.critic }}</span>
              <span class="critic-source">{{ review.source }}</span>
            </div>
            <span v-if="review.isTopCritic" class="top-critic-badge">★ TOP CRITIC</span>
          </div>
          <p class="review-text">{{ review.text }}</p>
          <div class="review-footer">
            <span class="rating">★ Rated: {{ review.rating }} &bull; {{ review.timestamp }}</span>
            <a href="#" class="full-review-link">Full Review</a>
          </div>
        </div>
      </div>
    </div>
  </template>
  
  <script setup>
  import { ref } from 'vue';

const reviews = ref([
  {
    critic: 'Candice Frederick',
    source: 'Reel Talk Online',
    avatar: 'https://images.rottentomatoes.com/identity/critics/default_critic_user.gif',
    isTopCritic: true,
    text: 'The comedic timing, coupled with his ability to maintain the authenticity of the characters, is worthy of praise...',
    rating: 'B+',
    timestamp: 'Sep 8, 2017',
  },
  {
    critic: 'David Stratton',
    source: 'At the Movies (Australia)',
    avatar: 'https://images.rottentomatoes.com/identity/critics/critic_183.jpg',
    isTopCritic: true,
    text: 'Downey\'s Stark/Iron Man steals the show because the actor is capable of making the tritest dialogue sound witty.',
    rating: '3.5/5',
    timestamp: 'Jul 7, 2015',
  },
  {
    critic: 'Leigh Paatsch',
    source: 'Herald Sun (Australia)',
    avatar: 'https://images.rottentomatoes.com/identity/critics/critic_1117.jpg',
    isTopCritic: false,
    text: 'This is not the kind of movie you want to be thinking about too much. Just have a good time with it and move on.',
    rating: '3/5',
    timestamp: 'May 4, 2017',
  }
]);
  </script>
  
  <style scoped>
  .reviews-section {
    max-width: 1300px;
    margin: 0 auto;
    padding: 30px 40px;
    background-color: #fff;
    color: #000;
    border-top: 1px solid #dcdcdc;
  }
  .reviews-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;
  }
  .reviews-header h2 {
    font-size: 1.5rem;
  }
  .view-more-btn {
    background-color: #f0f0f0;
    border: 1px solid #dcdcdc;
    border-radius: 15px;
    padding: 8px 16px;
    font-weight: 600;
    cursor: pointer;
  }
  .reviews-scroller {
    display: flex;
    overflow-x: auto;
    gap: 20px;
    padding-bottom: 20px;
  }
  .review-card {
    flex: 0 0 400px;
    border: 1px solid #dcdcdc;
    border-radius: 8px;
    padding: 20px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  }
  .critic-info {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 15px;
  }
  .critic-avatar {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    background-color: #eee;
  }
  .critic-name {
    font-weight: 700;
    display: block;
  }
  .critic-source {
    font-size: 0.8em;
    color: #666;
  }
  .top-critic-badge {
    margin-left: auto;
    color: red;
    font-weight: 700;
    font-size: 0.8em;
  }
  .review-text {
    line-height: 1.6;
    height: 100px;
    overflow: hidden;
  }
  .review-footer {
    border-top: 1px solid #eee;
    padding-top: 15px;
    margin-top: 15px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .rating {
    font-size: 0.9em;
    color: #333;
  }
  .full-review-link {
    font-weight: 600;
    color: var(--color-primary);
    text-decoration: none;
  }
  @media(max-width: 768px) {
    .reviews-section {
      padding: 20px;
    }
    .review-card {
      flex: 0 0 300px;
    }
  }
  </style>