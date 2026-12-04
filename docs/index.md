---
layout: home
title: Chasse_neige
homeHero:
  lead: 'A living notebook of physics, mathematics, and code, with lecture notes, derivations, and working problems.'
  quoteLink: 'https://classical.music.apple.com/us/recording/franz-liszt-1811-pp48-1440779332'
---

<script setup>
import { data as physics } from './physics/posts.data.ts'
import { data as maths } from './maths/posts.data.ts'
import { data as coding } from './coding/posts.data.ts'
import HomeCollections from './.vitepress/theme/components/HomeCollections.vue'
import RecentProjects from './.vitepress/theme/components/RecentProjects.vue'
import recentData from './.vitepress/data/recent_projects.json'

const liveNotes = [...physics, ...maths, ...coding].flatMap(subject => subject.notes)
const recentProjects = recentData.flatMap(project => {
  const file = project.link.split('/').pop() + '.html'
  const section = project.link.split('/')[1]
  const exact = liveNotes.find(note => note.url === project.link + '.html')
  const sameTitle = liveNotes.filter(note => note.url.startsWith('/' + section + '/') && note.url.endsWith('/' + file))
  const note = exact ?? (sameTitle.length === 1 ? sameTitle[0] : undefined)
  return note ? [{ ...project, link: note.url }] : []
})

const collections = [
  {
    id: 'physics',
    subjects: physics.length,
    notes: physics.reduce((total, subject) => total + subject.count, 0)
  },
  {
    id: 'maths',
    subjects: maths.length,
    notes: maths.reduce((total, subject) => total + subject.count, 0)
  },
  {
    id: 'coding',
    subjects: coding.length,
    notes: coding.reduce((total, subject) => total + subject.count, 0)
  }
]
</script>

<HomeCollections :collections="collections" />

<RecentProjects :projects="recentProjects" />
