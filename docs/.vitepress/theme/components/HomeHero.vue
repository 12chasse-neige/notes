<script setup lang="ts">
import { useData, withBase } from 'vitepress'

const { frontmatter, site } = useData()
const scoreEdition = 'https://s9.imslp.org/files/imglnks/usimg/3/3f/IMSLP83042-PMLP02567-desktop.pdf#page=100'
</script>

<template>
  <div class="manuscript-home">
    <section class="frontispiece" aria-labelledby="home-title">
      <div>
        <p class="frontispiece__kicker">Atelier of Physics, Mathematics &amp; Musica</p>
        <h1 id="home-title" class="frontispiece__title ink-heavy">{{ site.title }}</h1>
        <p class="frontispiece__lead">{{ frontmatter.homeHero.lead }}</p>
        <a
          class="liszt-footnote"
          :href="frontmatter.homeHero.quoteLink"
          target="_blank"
          rel="noopener noreferrer"
        >
          <span class="liszt-footnote__clef" aria-hidden="true">♩</span>
          <span>Franz Liszt · Étude d’exécution transcendante No. 12, “Chasse-neige” in B♭ minor<svg class="liszt-footnote__arrow" width="12" height="12" viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M3.25 8.75L8.75 3.25M4.25 3.25H8.75V7.75" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round" /></svg></span>
        </a>
      </div>
      <figure class="incipit-plate">
        <img
          class="incipit-score"
          :src="withBase('/scores/chasse-neige-incipit.png')"
          width="2690"
          height="690"
          alt="Opening piano system of Liszt’s Chasse-neige in B-flat minor, marked Andante con moto in 6/8."
        />
        <figcaption class="incipit-plate__caption">
          <span>Opening measures · S. 139 No. 12</span>
          <a :href="scoreEdition" target="_blank" rel="noopener noreferrer">Breitkopf &amp; Härtel, 1852</a>
        </figcaption>
      </figure>
    </section>
  </div>
</template>
