<script setup lang="ts">
import { computed } from 'vue'
import { useData, withBase } from 'vitepress'

defineProps<{ focused: boolean }>()
defineEmits<{ toggleFocus: [] }>()

const { page, site } = useData()
const sectionLabels: Record<string, string> = { physics: 'Physics', maths: 'Mathematics', coding: 'Coding' }
const trail = computed(() => {
  const [section, subject] = page.value.relativePath.split('/')
  return { href: withBase('/' + section + '/'), label: sectionLabels[section], subject }
})
</script>

<template>
  <div class="doc-masthead">
    <nav class="doc-masthead__trail" aria-label="Breadcrumb">
      <a :href="withBase('/')">{{ site.title }}</a>
      <span aria-hidden="true">/</span>
      <a :href="trail.href">{{ trail.label }}</a>
      <span v-if="trail.subject" aria-hidden="true">/</span>
      <span class="doc-masthead__subject">{{ trail.subject }}</span>
    </nav>
    <button class="tool-btn" type="button" aria-label="Focus mode" :aria-pressed="focused" @click="$emit('toggleFocus')">
      {{ focused ? 'Exit focus mode' : 'Focus mode' }}
    </button>
  </div>
</template>
