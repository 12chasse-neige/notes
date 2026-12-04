<script setup lang="ts">
import { computed, nextTick, ref, watch } from 'vue'
import { useData, withBase } from 'vitepress'
import type { NoteKind, NoteLink, SubjectOverview } from '../../data/section-overview'

const props = defineProps<{ subjects: SubjectOverview[] }>()
const { frontmatter } = useData()

const kinds = {
  all: 'All',
  lecture: 'Lectures & Topics',
  exercise: 'Exercises',
  project: 'Projects & Reviews'
}
const kindLabels: Record<NoteKind, string> = { lecture: 'Lecture', exercise: 'Exercise', project: 'Project' }
const query = ref('')
const kind = ref<keyof typeof kinds>('all')
const display = ref<'ledger' | 'grid'>('ledger')
const openSubjects = ref(new Set<string>())
const selectedUrl = ref('')
const previewCard = ref<HTMLElement | null>(null)

const allNotes = computed(() => props.subjects.flatMap(subject => subject.notes))
const counts = computed(() => ({
  all: allNotes.value.length,
  lecture: allNotes.value.filter(note => note.kind === 'lecture').length,
  exercise: allNotes.value.filter(note => note.kind === 'exercise').length,
  project: allNotes.value.filter(note => note.kind === 'project').length
}))

const visibleSubjects = computed(() => {
  const words = query.value.toLowerCase().trim().split(/\s+/).filter(Boolean)
  return props.subjects.flatMap((subject, index) => {
    const notes = subject.notes.filter(note => {
      if (kind.value !== 'all' && kind.value !== note.kind) return false
      const searchable = [subject.name, note.subgroup, note.title, ...note.headings].join(' ').toLowerCase()
      return words.every(word => searchable.includes(word))
    })
    return notes.length ? [{ ...subject, index, notes }] : []
  })
})

const preview = computed(() => {
  for (const subject of visibleSubjects.value) {
    const note = subject.notes.find(note => note.url === selectedUrl.value)
    if (note) return { subject: subject.name, note }
  }
  const first = visibleSubjects.value[0]
  return first ? { subject: first.name, note: first.notes[0] } : undefined
})

const allExpanded = computed(() => visibleSubjects.value.every(subject => openSubjects.value.has(subject.name)))

watch(visibleSubjects, (subjects, previous) => {
  if (!previous || query.value.trim() || kind.value !== 'all') {
    openSubjects.value = new Set(
      (previous ? subjects : subjects.slice(0, 1)).map(subject => subject.name)
    )
  }
}, { immediate: true })

function toggleSubject(name: string) {
  if (openSubjects.value.has(name)) openSubjects.value.delete(name)
  else openSubjects.value.add(name)
}

function toggleAll() {
  if (allExpanded.value) {
    visibleSubjects.value.forEach(subject => openSubjects.value.delete(subject.name))
  } else {
    visibleSubjects.value.forEach(subject => openSubjects.value.add(subject.name))
  }
}

function noteGroups(notes: NoteLink[]) {
  const groups = new Map<string, NoteLink[]>()
  for (const note of notes) {
    const group = groups.get(note.subgroup) ?? []
    group.push(note)
    groups.set(note.subgroup, group)
  }
  return [...groups].sort(([left], [right]) => left.localeCompare(right))
}

async function openPreview(url: string) {
  selectedUrl.value = url
  await nextTick()
  previewCard.value?.focus({ preventScroll: true })
  previewCard.value?.scrollIntoView({ block: 'nearest' })
}
function moveBetweenNotes(event: KeyboardEvent) {
  const current = event.target
  if (!(current instanceof HTMLElement) || !current.matches('.toc-note-row__link')) return
  const workspace = event.currentTarget as HTMLElement
  const links = [...workspace.querySelectorAll<HTMLElement>('.toc-note-row__link')]
    .filter(link => link.getClientRects().length > 0)
  const index = links.indexOf(current)
  const next = links[index + (event.key === 'ArrowDown' ? 1 : -1)]
  if (next) {
    event.preventDefault()
    next.focus()
  }
}
</script>

<template>
  <main class="manuscript-catalogue" aria-labelledby="catalogue-title">
    <header class="catalogue-hero">
      <div class="catalogue-hero__meta">
        <span>{{ frontmatter.volume }}</span>
        <span>{{ subjects.length }} subjects · {{ counts.all }} notes</span>
      </div>
      <h1 id="catalogue-title" class="catalogue-hero__title ink-heavy">{{ frontmatter.title }}</h1>
      <p class="catalogue-hero__lead">{{ frontmatter.description }}</p>
    </header>

    <div class="catalogue-toolbar">
      <div class="filter-pills" role="group" aria-label="Filter catalogue by note type">
        <button
          v-for="(label, key) in kinds"
          :key="key"
          type="button"
          class="ink-pill"
          :class="{ 'is-active': kind === key }"
          :aria-pressed="kind === key"
          @click="kind = key"
        >{{ label }} <span>{{ counts[key] }}</span></button>
      </div>

      <div class="catalogue-controls">
        <input v-model="query" class="ledger-search__input" type="search"
          aria-label="Search this catalogue" placeholder="Find a note or section…" />
        <button
          v-if="display === 'ledger'"
          class="tool-btn"
          type="button"
          :disabled="!visibleSubjects.length"
          @click="toggleAll"
        >{{ allExpanded ? 'Collapse all' : 'Expand all' }}</button>
        <button
          class="tool-btn"
          type="button"
          aria-label="Use grid view"
          :aria-pressed="display === 'grid'"
          @click="display = display === 'ledger' ? 'grid' : 'ledger'"
        >{{ display === 'ledger' ? 'Grid view' : 'Ledger view' }}</button>
      </div>
    </div>

    <div v-if="visibleSubjects.length" class="catalogue-workspace" :class="{ 'is-grid-mode': display === 'grid' }"
      @keydown.up="moveBetweenNotes" @keydown.down="moveBetweenNotes">
      <div :class="display === 'grid' ? 'catalogue-grid-cards' : 'subject-ledger'">
        <section
          v-for="subject in visibleSubjects"
          :key="subject.name"
          :class="display === 'grid' ? 'grid-subject-box' : 'subject-block'"
        >
          <h2>
            <button
              v-if="display === 'ledger'"
              type="button"
              class="subject-header"
              :aria-expanded="openSubjects.has(subject.name)"
              :aria-controls="'subject-notes-' + subject.index"
              @click="toggleSubject(subject.name)"
            >
              <span class="subject-header__title">{{ subject.name }}</span>
              <span class="subject-header__right">
                {{ subject.notes.length }} {{ subject.notes.length === 1 ? 'note' : 'notes' }}
                <span class="subject-header__chevron" aria-hidden="true">▸</span>
              </span>
            </button>
            <span v-else class="subject-header__title">{{ subject.name }}</span>
          </h2>
          <div v-show="display === 'grid' || openSubjects.has(subject.name)"
            :id="'subject-notes-' + subject.index" class="subject-body">
            <a v-if="subject.hasIndex" class="subject-index-link" :href="withBase(subject.url)">Subject index →</a>
            <div v-for="[subgroup, notes] in noteGroups(subject.notes)" :key="subgroup">
              <h3 v-if="subgroup" class="subgroup-label">{{ subgroup }}</h3>
              <ul class="catalogue-notes">
                <li v-for="note in notes" :key="note.url" class="toc-note-row"
                  :class="{ 'is-selected': display === 'ledger' && preview?.note.url === note.url }">
                  <a class="toc-note-row__link" :href="withBase(note.url)"
                    @focus="selectedUrl = note.url" @pointerenter="selectedUrl = note.url">
                    <span class="toc-note-row__title">{{ note.title }}</span>
                    <span class="kind-badge" :class="'kind-badge--' + note.kind">{{ kindLabels[note.kind] }}</span>
                  </a>
                  <button v-if="display === 'ledger'" type="button" class="preview-trigger"
                    :aria-label="'Preview ' + note.title" @click="openPreview(note.url)">Preview</button>
                </li>
              </ul>
            </div>
          </div>
        </section>
      </div>

      <aside
        v-if="preview && display === 'ledger'"
        ref="previewCard"
        class="reading-slip"
        aria-label="Reading slip"
        tabindex="-1"
      >
        <div class="reading-slip__label">
          <span aria-hidden="true">❧</span>
          <span>Reading Slip</span>
          <span class="kind-badge" :class="'kind-badge--' + preview.note.kind">{{ kindLabels[preview.note.kind] }}</span>
        </div>
        <div class="reading-slip__content">
          <p class="reading-slip__crumb">{{ preview.subject }}<template v-if="preview.note.subgroup"> / {{ preview.note.subgroup }}</template></p>
          <h2 class="reading-slip__title ink-medium">{{ preview.note.title }}</h2>
          <div v-if="preview.note.previewHtml" class="reading-slip__preview" v-html="preview.note.previewHtml" />
        </div>
        <div class="reading-slip__foot">
          <a class="tool-btn reading-slip__open" :href="withBase(preview.note.url)">Open this note →</a>
        </div>
      </aside>
    </div>
    <p v-else role="status" class="ledger-empty">No notes match these filters.</p>
  </main>
</template>
