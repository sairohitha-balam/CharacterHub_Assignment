<template>
    <div class="score-circle">
      <svg viewBox="0 0 36 36" class="circular-chart">
        <path class="circle-bg"
          d="M18 2.0845
            a 15.9155 15.9155 0 0 1 0 31.831
            a 15.9155 15.9155 0 0 1 0 -31.831"
        />
        <path class="circle"
          :stroke-dasharray="strokeDashArray"
          stroke-dashoffset="0"
          :stroke="circleColor"
          d="M18 2.0845
            a 15.9155 15.9155 0 0 1 0 31.831
            a 15.9155 15.9155 0 0 1 0 -31.831"
        />
        <text x="18" y="20.35" class="percentage">{{ formattedScore }}%</text>
      </svg>
    </div>
  </template>
  
  <script setup>
  import { computed } from 'vue';
  
  const props = defineProps({
    score: {
      type: Number,
      required: true,
      default: 0
    }
  });
  
  const formattedScore = computed(() => Math.round(props.score * 10));
  const strokeDashArray = computed(() => `${formattedScore.value}, 100`);
  const circleColor = computed(() => {
    if (formattedScore.value >= 70) return '#21d07a';
    if (formattedScore.value >= 40) return '#d2d531';
    return '#db2360';
  });
  </script>
  
  <style scoped>
  .score-circle {
    width: 70px;
    height: 70px;
    background-color: var(--color-dark-blue);
    border-radius: 50%;
    padding: 4px;
  }
  .circular-chart { display: block; }
  .circle-bg { fill: none; stroke: #204529; stroke-width: 3.8; }
  .circle { fill: none; stroke-width: 2.8; stroke-linecap: round; }
  .percentage { fill: #fff; font-size: 0.6em; text-anchor: middle; font-weight: bold; }
  </style>