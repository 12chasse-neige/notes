<script setup lang="ts">
import { useData, useRoute } from 'vitepress'
import { nextTick, onMounted, onUnmounted, ref, watch } from 'vue'

const { isDark } = useData()
const route = useRoute()

const commentContainer = ref<HTMLElement | null>(null)
const giscusReady = ref(false)

function currentTheme() {
  return isDark.value ? 'transparent_dark' : 'noborder_light'
}

function renderGiscus() {
  if (!commentContainer.value) return

  giscusReady.value = false
  commentContainer.value.innerHTML = ''

  const script = document.createElement('script')
  script.src = 'https://giscus.app/client.js'
  script.setAttribute('data-repo', '12chasse-neige/notes')
  script.setAttribute('data-repo-id', 'R_kgDONmGlrg')
  script.setAttribute('data-category', 'Announcements')
  script.setAttribute('data-category-id', 'DIC_kwDONmGlrs4CtuTT')
  script.setAttribute('data-mapping', 'pathname')
  script.setAttribute('data-strict', '0')
  script.setAttribute('data-reactions-enabled', '1')
  script.setAttribute('data-emit-metadata', '0')
  script.setAttribute('data-input-position', 'top')
  script.setAttribute('data-lang', 'en')
  script.setAttribute('data-loading', 'lazy')
  script.crossOrigin = 'anonymous'
  script.async = true
  script.setAttribute('data-theme', currentTheme())

  commentContainer.value.appendChild(script)
}

function onGiscusMessage(event: MessageEvent) {
  if (event.origin !== 'https://giscus.app') return
  if (typeof event.data === 'object' && event.data !== null && 'giscus' in event.data) {
    giscusReady.value = true
  }
}

onMounted(() => {
  window.addEventListener('message', onGiscusMessage)
})

onUnmounted(() => {
  window.removeEventListener('message', onGiscusMessage)
})

watch(
  () => route.path,
  () => {
    nextTick(() => {
      renderGiscus()
    })
  },
  { immediate: true }
)

watch(isDark, () => {
  const iframe = commentContainer.value?.querySelector('iframe.giscus-frame') as HTMLIFrameElement | null
  if (iframe && giscusReady.value && iframe.contentWindow) {
    iframe.contentWindow.postMessage(
      { giscus: { setConfig: { theme: currentTheme() } } },
      'https://giscus.app'
    )
    return
  }
  renderGiscus()
})
</script>

<template>
  <section class="comments-wrapper" aria-labelledby="comments-title">
    <header class="comments-head">
      <div>
        <p class="comments-eyebrow">Marginalia</p>
        <div id="comments-title" class="comments-title" role="heading" aria-level="2">Comments</div>
      </div>
      <p class="comments-note">Discussion powered by GitHub</p>
    </header>
    <div class="comments-frame" :class="{ 'is-ready': giscusReady }">
      <div ref="commentContainer" class="comments-mount" />
    </div>
  </section>
</template>

<style scoped>
.comments-wrapper {
  max-width: var(--reading-width);
  margin-top: 3.5rem;
  padding-top: 2.4rem;
}

.comments-head {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  justify-content: space-between;
  gap: 0.75rem 1.5rem;
  margin-bottom: 1.4rem;
}

.comments-eyebrow {
  margin: 0 0 0.35rem;
  color: var(--rubric);
  font-family: var(--font-sc);
  font-size: 0.88rem;
  letter-spacing: 0.08em;
  line-height: 1.4;
}

.comments-title {
  margin: 0;
  color: var(--ink);
  font-family: var(--font-display);
  font-size: 2rem;
  font-weight: 400;
  line-height: 1;
}

.comments-note {
  margin: 0 0 0.15rem;
  color: var(--ink-3);
  font-family: var(--font-display);
  font-style: italic;
  font-size: 0.92rem;
}

.comments-frame {
  position: relative;
  min-height: 170px;
  padding: 1.05rem 1.15rem;
  border: 1px solid var(--rule);
  border-top: 1.5px solid var(--rule-strong);
  border-radius: var(--radius-xs);
  background: var(--paper-surface);
  color-scheme: light;
  display: flex;
  align-items: center;
  justify-content: center;
}

.dark .comments-frame {
  color-scheme: dark;
}

.comments-mount {
  width: 100%;
}

.comments-frame:not(.is-ready) :deep(.giscus),
.comments-frame:not(.is-ready) :deep(iframe.giscus-frame) {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  opacity: 0;
  pointer-events: none;
}

.comments-frame :deep(iframe.giscus-frame) {
  color-scheme: light;
}

.dark .comments-frame :deep(iframe.giscus-frame) {
  color-scheme: dark;
}

.comments-frame:not(.is-ready)::before {
  color: var(--ink-3);
  font-family: var(--font-serif);
  font-size: 0.95rem;
  font-style: italic;
  content: 'Fetching the discussion from GitHub…';
}

.comments-frame.is-ready {
  display: block;
  min-height: 0;
}

@media (max-width: 640px) {
  .comments-frame {
    padding: 0.65rem;
  }
}
</style>
