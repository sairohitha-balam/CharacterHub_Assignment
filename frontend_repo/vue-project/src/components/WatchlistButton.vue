<template>
    <button :class="['watchlist-btn', { added: isAdded }]" @click="toggleWatchlist">
      <span v-if="!isAdded" class="icon">+</span>
      <span v-if="isAdded" class="icon">✓</span>
      {{ isAdded ? 'Added to Watchlist' : 'Add to Watchlist' }}
    </button>
  </template>
  
  <script setup>
  import { ref } from 'vue';
  
  const isAdded = ref(false);
  
  const toggleWatchlist = () => {
    isAdded.value = !isAdded.value;
  };
  </script>
  
  <style scoped>
  .watchlist-btn {
    display: flex;
    align-items: center;
    gap: 8px;
    background-color: rgba(0, 0, 0, 0.5);
    color: white;
    border: 1px solid white;
    border-radius: 20px;
    padding: 8px 16px;
    font-size: 0.9rem;
    font-weight: 600;
    cursor: pointer;
    transition: background-color 0.2s, color 0.2s;
  }
  .watchlist-btn:hover {
    background-color: white;
    color: black;
  }
  .icon {
    font-size: 1.2rem;
    font-weight: bold;
    line-height: 1;
  }
  .watchlist-btn.added {
    background-color: var(--color-primary);
    border-color: var(--color-primary);
    color: white;
  }
  </style>