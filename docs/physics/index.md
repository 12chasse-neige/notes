---
title: Physics Notes
layout: page
volume: Vol. I
sidebar: false
description: "Notes on physics, including analytical mechanics, atomic and molecular physics, electrodynamics, the Feynman lectures on physics, quantum mechanics, statistical mechanics, general relativity, and some topics on QFT."
comments: false
---

<script setup>
import { data as subjects } from './posts.data.ts'
import SectionOverview from '../.vitepress/theme/components/SectionOverview.vue'
</script>

<SectionOverview :subjects="subjects" />
