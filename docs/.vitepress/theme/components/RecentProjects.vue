<script setup lang="ts">
import { computed, ref } from 'vue'
import { withBase } from 'vitepress'

interface Project {
  title: string
  desc: string
  link: string
  tags?: string[]
}

const props = defineProps<{ projects: Project[] }>()
const categories = { all: 'All', physics: 'Physics', maths: 'Mathematics', coding: 'Coding' }
const category = ref<keyof typeof categories>('all')
const expanded = ref(false)
const initialCount = 8

function section(project: Project) {
  return project.link.split('/')[1] as keyof typeof categories
}

function selectCategory(value: keyof typeof categories) {
  category.value = value
  expanded.value = false
}

const matches = computed(() => props.projects.filter(
  project => category.value === 'all' || section(project) === category.value
))
const visibleProjects = computed(() => expanded.value ? matches.value : matches.value.slice(0, initialCount))
</script>

<template>
  <section id="recent" class="chronicle-section" aria-labelledby="recent-title">
    <header class="section-head-row">
      <h2 id="recent-title" class="section-title ink-heavy">Recent Chronicle</h2>
      <div class="filter-pills" role="group" aria-label="Filter recent notes by subject">
        <button
          v-for="(label, key) in categories"
          :key="key"
          class="ink-pill"
          :class="{ 'is-active': category === key }"
          type="button"
          :aria-pressed="category === key"
          @click="selectCategory(key)"
        >{{ label }}</button>
      </div>
    </header>

    <div id="chronicle-entries" class="chronicle-list">
      <a
        v-for="project in visibleProjects"
        :key="project.link"
        class="chronicle-row"
        :data-volume="section(project)"
        :href="withBase(project.link)"
      >
        <span class="chronicle-row__cat">{{ categories[section(project)] ?? 'Note' }}</span>
        <span class="chronicle-row__main">
          <span class="chronicle-row__title">{{ project.title }}</span>
          <span class="chronicle-row__desc">{{ project.desc }}</span>
        </span>
        <span v-if="project.tags?.length" class="chronicle-row__tags">
          <span v-for="tag in project.tags.slice(0, 2)" :key="tag" class="chronicle-row__tag">{{ tag }}</span>
        </span>
      </a>
      <p v-if="!visibleProjects.length" role="status" class="ledger-empty">No recent notes in this volume.</p>
    </div>
    <div v-if="matches.length > initialCount" class="chronicle-footer">
      <button
        class="tool-btn"
        type="button"
        :aria-expanded="expanded"
        aria-controls="chronicle-entries"
        @click="expanded = !expanded"
      >{{ expanded ? 'Show fewer notes' : 'Show all ' + matches.length + ' notes' }}</button>
    </div>
  </section>
</template>
