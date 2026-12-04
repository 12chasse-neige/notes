<script setup lang="ts">
import { computed } from 'vue'
import { withBase } from 'vitepress'

type Section = 'physics' | 'maths' | 'coding'

const props = defineProps<{
  collections: { id: Section; subjects: number; notes: number }[]
}>()

const volumes = {
  physics: {
    name: 'Physics',
    description: 'Mechanics, electrodynamics, relativity, quantum physics, and astronomy.'
  },
  maths: {
    name: 'Mathematics',
    description: 'Advanced calculus, complex analysis, and mathematical physics equations.'
  },
  coding: {
    name: 'Coding',
    description: 'Python, C++, Qt, and deep learning notes and examples.'
  }
}

const totals = computed(() => props.collections.reduce(
  (total, collection) => ({
    subjects: total.subjects + collection.subjects,
    notes: total.notes + collection.notes
  }),
  { subjects: 0, notes: 0 }
))
</script>

<template>
  <section id="collections" class="volumes-section home-volumes" aria-labelledby="volumes-title">
    <header class="section-head-row">
      <h2 id="volumes-title" class="section-title ink-heavy">Three Volumes</h2>
      <p class="section-aside">{{ totals.subjects }} subjects · {{ totals.notes }} notes</p>
    </header>

    <div class="volumes-ledger">
      <a
        v-for="(collection, index) in collections"
        :key="collection.id"
        class="volume-col"
        :data-volume="collection.id"
        :href="withBase('/' + collection.id + '/')"
      >
        <div class="volume-col__top">
          <span class="volume-col__num">Vol. {{ ['I', 'II', 'III'][index] }}</span>
          <span class="volume-col__fleuron" aria-hidden="true">❧</span>
        </div>
        <h3 class="volume-col__name ink-medium">{{ volumes[collection.id].name }}</h3>
        <p class="volume-col__desc">{{ volumes[collection.id].description }}</p>
        <div class="volume-col__meta">
          <span>{{ collection.subjects }} subjects · {{ collection.notes }} notes</span>
          <span class="volume-col__enter" aria-hidden="true">Browse →</span>
        </div>
      </a>
    </div>
  </section>
</template>
