<script setup lang="ts">
import DefaultTheme from 'vitepress/theme'
import { inBrowser, onContentUpdated, useData, withBase } from 'vitepress'
import { computed, nextTick, onMounted, onUnmounted, ref, watchEffect } from 'vue'
import Comment from './components/Comment.vue'
import DocMasthead from './components/DocMasthead.vue'
import HomeHero from './components/HomeHero.vue'
import QuillInk from './components/QuillInk.vue'

const { Layout } = DefaultTheme
const { frontmatter, isDark, page } = useData()

const isHome = computed(() => frontmatter.value.layout === 'home')
const section = computed(() => page.value.relativePath.split('/')[0])
const catalogueLabels: Record<string, string> = { physics: 'Physics', maths: 'Mathematics', coding: 'Coding' }
const isReading = computed(() => Boolean(catalogueLabels[section.value]) && (!frontmatter.value.layout || frontmatter.value.layout === 'doc'))
const focusMode = ref(false)

/* --------------------------------------------------------------------------
   Mathematics: mark only the equations that actually overflow. This lets the
   stylesheet show a soft edge fade and a thin scrollbar for wide maths without
   touching short inline formulas or adding tab stops to every formula.
   -------------------------------------------------------------------------- */
let frame = 0
let documentObserver: ResizeObserver | undefined

function setMathScrollState(math: HTMLElement) {
  const atStart = math.scrollLeft <= 2
  const atEnd = math.scrollLeft + math.clientWidth >= math.scrollWidth - 2
  math.classList.toggle('is-at-start', atStart)
  math.classList.toggle('is-at-end', atEnd)
}

function setInlineMathScrollState(wrapper: HTMLElement) {
  const atStart = wrapper.scrollLeft <= 2
  const atEnd = wrapper.scrollLeft + wrapper.clientWidth >= wrapper.scrollWidth - 2
  wrapper.classList.toggle('is-at-start', atStart)
  wrapper.classList.toggle('is-at-end', atEnd)
}

function measureInlineMath(math: HTMLElement) {
  const wrapper = math.parentElement?.classList.contains('inline-math-scroll')
    ? math.parentElement
    : null
  const column = math.closest<HTMLElement>(
    'p, li, td, th, h1, h2, h3, h4, h5, h6, .custom-block, .vp-doc'
  )
  if (!column) return

  const style = getComputedStyle(column)
  const available = column.clientWidth - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight)
  const svg = math.querySelector('svg')
  const formulaWidth = Math.max(math.scrollWidth, svg?.getBoundingClientRect().width ?? 0)
  const scrollable = formulaWidth > available + 8

  // MathJax glyphs can overhang their own box (especially arrows and relation
  // signs). That is normal typography, not evidence of column overflow.
  if (!scrollable) {
    wrapper?.replaceWith(math)
    return
  }

  if (wrapper) {
    wrapper.classList.add('is-scrollable')
    wrapper.setAttribute('tabindex', '0')
    setInlineMathScrollState(wrapper)
    return
  }

  const scroller = document.createElement('span')
  scroller.className = 'inline-math-scroll is-scrollable'
  scroller.setAttribute('tabindex', '0')
  scroller.setAttribute('role', 'group')
  scroller.setAttribute('aria-label', 'Scrollable formula')
  math.parentNode?.insertBefore(scroller, math)
  scroller.appendChild(math)
  setInlineMathScrollState(scroller)
}

function measureMath() {
  for (const math of document.querySelectorAll<HTMLElement>('.vp-doc mjx-container')) {
    // Inline formulas must keep their intrinsic baseline; scrolling the
    // mjx-container itself changes an inline-block's baseline and lifts the
    // formula off the text. Wide ones get an inline-flex wrapper instead.
    if (!math.hasAttribute('display')) {
      measureInlineMath(math)
      continue
    }

    const scrollable = math.scrollWidth > math.clientWidth + 8
    math.classList.toggle('is-scrollable', scrollable)
    setMathScrollState(math)
  }
}

function scheduleMathMeasure() {
  if (typeof window === 'undefined') return
  cancelAnimationFrame(frame)
  frame = requestAnimationFrame(measureMath)
}

function observeDoc() {
  documentObserver?.disconnect()
  const doc = document.querySelector('.vp-doc')
  if (doc && typeof ResizeObserver !== 'undefined') {
    documentObserver = new ResizeObserver(scheduleMathMeasure)
    documentObserver.observe(doc)
  }
  scheduleMathMeasure()
}

function onMathScroll(event: Event) {
  const target = event.target
  if (!(target instanceof HTMLElement)) return
  if (target.matches('mjx-container.is-scrollable')) {
    setMathScrollState(target)
  } else if (target.matches('.inline-math-scroll.is-scrollable')) {
    setInlineMathScrollState(target)
  }
}

/* --------------------------------------------------------------------------
   Tables get a dedicated scroll container so wide derivations and comparison
   tables can be read on small screens without stretching the page.
   -------------------------------------------------------------------------- */
function wrapTables() {
  for (const table of document.querySelectorAll<HTMLTableElement>('.vp-doc table')) {
    if (table.parentElement?.classList.contains('table-scroll')) continue
    const wrapper = document.createElement('div')
    wrapper.className = 'table-scroll'
    table.parentNode?.insertBefore(wrapper, table)
    wrapper.appendChild(table)
  }
}

function closeSidebarMenu() {
  window.dispatchEvent(new KeyboardEvent('keyup', { key: 'Escape' }))
}

function refreshPage() {
  nextTick(() => {
    wrapTables()
    observeDoc()
    document.fonts?.ready.then(scheduleMathMeasure)
  })
}

onContentUpdated(refreshPage)

watchEffect(() => {
  if (!inBrowser) return
  document.documentElement.toggleAttribute('data-reading-focus', isReading.value && focusMode.value)
})

watchEffect(() => {
  if (!inBrowser) return
  const dark = isDark.value
  document.documentElement.dataset.theme = dark ? 'dark' : 'light'
  let themeMeta = document.querySelector<HTMLMetaElement>('meta[name="theme-color"][data-dynamic]')
  if (!themeMeta) {
    document.querySelectorAll('meta[name="theme-color"]').forEach((node) => node.remove())
    themeMeta = document.createElement('meta')
    themeMeta.name = 'theme-color'
    themeMeta.dataset.dynamic = 'true'
    document.head.appendChild(themeMeta)
  }
  themeMeta.content = dark ? '#19130d' : '#e5d3b3'
})

onMounted(() => {
  document.addEventListener('scroll', onMathScroll, true)
  window.addEventListener('resize', scheduleMathMeasure, { passive: true })
  refreshPage()
})

onUnmounted(() => {
  cancelAnimationFrame(frame)
  documentObserver?.disconnect()
  document.removeEventListener('scroll', onMathScroll, true)
  window.removeEventListener('resize', scheduleMathMeasure)
  document.documentElement.removeAttribute('data-reading-focus')
})
</script>

<template>
  <Layout>
    <template #layout-top>
      <QuillInk />
    </template>

    <template #home-hero-before>
      <HomeHero v-if="isHome" />
    </template>

    <template #sidebar-nav-before>
      <button class="tool-btn sidebar-close" type="button" @click="closeSidebarMenu">Close ×</button>
      <a v-if="catalogueLabels[section]" class="sidebar-catalogue" :href="withBase('/' + section + '/')">
        ← {{ catalogueLabels[section] }} Catalogue
      </a>
    </template>

    <template #doc-before>
      <DocMasthead v-if="isReading" :focused="focusMode" @toggle-focus="focusMode = !focusMode" />
    </template>

    <template #doc-after>
      <Comment v-if="frontmatter.comments !== false" />
    </template>
  </Layout>
</template>
