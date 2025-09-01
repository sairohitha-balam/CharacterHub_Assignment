<template>
    <header class="movie-header" :style="{ backgroundImage: `url(${movie.Poster})` }">
      <div class="header-overlay">
        <div class="header-content">
          <div class="poster">
            <img :src="movie.Poster" :alt="movie.Title + ' Poster'">
          </div>
          <div class="details">
            <h2>{{ movie.Title }} <span class="year">({{ movie.Year }})</span></h2>
            
            <div class="facts">
              <span class="certification">{{ movie.Rated }}</span>
              <span>{{ movie.Released }}</span>
              <span>&bull; {{ movie.Genre }}</span>
              <span>&bull; {{ movie.Runtime }}</span>
            </div>
            
            <div class="actions">
              <div class="user-score">
                <ScoreCircle :score="imdbScore" />
                <span class="score-text">User<br>Score</span>
              </div>
              <div class="action-icon" title="Add to List">☰</div>
              <div class="action-icon" title="Favorite">❤</div>
              
              <div class="action-icon" title="Rate It!">★</div>
              <button class="play-trailer">► Play Trailer</button>
              <WatchlistButton />
            </div>
            
            <p class="tagline"><i>{{ movie.Awards }}</i></p>
  
            <h3>Overview</h3>
            <p class="overview">{{ movie.Plot }}</p>
  
            <div class="credit-list">
              <div class="credit-item">
                <span class="credit-label">Director</span>
                <a href="#" class="credit-name">{{ movie.Director }}</a>
              </div>
              <div class="credit-item">
                <span class="credit-label">Writers</span>
                <span class="credit-name-group">
                  <a v-for="(writer, index) in writers" :key="writer" href="#">
                    {{ writer }}<span v-if="index < writers.length - 1"> &middot; </span>
                  </a>
                </span>
              </div>
              <div class="credit-item">
                <span class="credit-label">Stars</span>
                <span class="credit-name-group">
                  <a v-for="(actor, index) in actors" :key="actor" href="#">
                    {{ actor }}<span v-if="index < actors.length - 1"> &middot; </span>
                  </a>
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </header>
  </template>
  
  <script setup>
  import { computed } from 'vue';
  import ScoreCircle from './ScoreCircle.vue';
  import WatchlistButton from './WatchlistButton.vue';
  
  const props = defineProps({
    movie: {
      type: Object,
      required: true
    }
  });
  
  const imdbScore = computed(() => {
    const score = parseFloat(props.movie.imdbRating);
    return isNaN(score) ? 0 : score;
  });
  
  const writers = computed(() => props.movie.Writer.split(', '));
  const actors = computed(() => props.movie.Actors.split(', '));
  </script>
  
  <style scoped>
  .movie-header {
    background-size: cover;
    background-position: top center;
    color: white;
  }
  .header-overlay {
    background: linear-gradient(to right, rgba(13, 37, 63, 1) 150px, rgba(13, 37, 63, 0.8) 100%);
  }
  .header-content {
    display: flex;
    max-width: 1300px;
    margin: 0 auto;
    padding: 30px 40px;
    gap: 40px;
  }
  .poster img {
    width: 300px;
    border-radius: 8px;
  }
  .details {
    padding-top: 20px;
  }
  .details h2 {
    font-size: 2.2rem;
  }
  .year {
    font-weight: 400;
    opacity: 0.8;
  }
  .facts {
    margin: 5px 0 24px;
    display: flex;
    gap: 10px;
    align-items: center;
    flex-wrap: wrap;
  }
  .certification {
    border: 1px solid rgba(255, 255, 255, 0.6);
    padding: 2px 5px;
  }
  .actions {
    display: flex;
    align-items: center;
    gap: 20px;
    margin-bottom: 24px;
    flex-wrap: wrap;
  }
  .user-score {
    display: flex;
    align-items: center;
    gap: 15px;
  }
  .score-text {
    font-weight: 700;
  }
  
  .action-icon {
    background-color: var(--color-dark-blue);
    border-radius: 50%;
    width: 46px;
    height: 46px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 1.2rem;
    cursor: pointer;
    transition: transform 0.2s ease;
  }
  .action-icon:hover {
    transform: scale(1.1);
  }
  .play-trailer {
    background: none;
    border: none;
    color: white;
    font-size: 1rem;
    font-weight: bold;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 8px;
  }
  .play-trailer:hover {
    opacity: 0.8;
  }
  
  .tagline {
    font-style: italic;
    opacity: 0.9;
    margin-bottom: 1rem;
  }
  h3 {
    margin: 20px 0 10px;
  }
  .overview {
    line-height: 1.6;
    margin-bottom: 24px;
  }
  
  .credit-list {
    border-top: 1px solid rgba(255, 255, 255, 0.2);
    padding-top: 10px;
  }
  .credit-item {
    display: flex;
    padding: 10px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.2);
  }
  .credit-label {
    font-weight: 700;
    flex-basis: 100px;
  }
  .credit-name-group a,
  .credit-name {
    color: #b0b0b0;
    text-decoration: none;
  }
  .credit-name-group a:hover,
  .credit-name:hover {
    text-decoration: underline;
  }
  .credit-name-group span {
    color: #b0b0b0;
    padding: 0 5px;
  }
  
  @media (max-width: 768px) {
    .header-content {
      flex-direction: column;
      padding: 20px;
    }
    .poster {
      text-align: center;
    }
    .poster img {
      width: 60%;
      max-width: 250px;
    }
    .details {
      padding-top: 0;
    }
    .credit-item {
      flex-direction: column;
    }
    .credit-label {
      margin-bottom: 5px;
    }
  }
  </style>