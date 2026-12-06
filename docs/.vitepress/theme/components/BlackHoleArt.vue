<script setup lang="ts">
// A Schwarzschild black hole seen at 76° from the disk normal (14° above the
// plane, r = 6M..24.8M). Every orbit is drawn twice, because the line of sight
// wraps around the hole: the far half of the disk is lensed up over the shadow,
// the near half crosses it in front, and no part of the disk is ever seen
// where it would be if the light went straight. The rim of the shadow is those
// same orbits piling up against b = 3√3 M, and the photon ring on top of that is
// the whole stack of higher-order images, integrated separately and baked into
// nested bands (see bh-ring.ts). Geometry comes from a backwards null-geodesic
// integration.
import { ORBITS, VIEW } from './bh-geometry'
import { RING_BANDS } from './bh-ring'

const shadowRadius = VIEW.bCrit * VIEW.scale

// Each ring band is a list of closed polygons; joining the `d` strings gives one
// path with several subpaths.
const bandPath = (segs: string[]) => segs.join('')

// The disk's major axis in view space runs along the alpha axis, which is the
// projected line of nodes; the approaching (left) end is negative alpha.
const BEAM = {
  x1: VIEW.cx - 470 * Math.cos((VIEW.roll * Math.PI) / 180),
  y1: VIEW.cy - 470 * Math.sin((VIEW.roll * Math.PI) / 180),
  x2: VIEW.cx + 470 * Math.cos((VIEW.roll * Math.PI) / 180),
  y2: VIEW.cy + 470 * Math.sin((VIEW.roll * Math.PI) / 180)
}

// Surface brightness of a thin disk, ∝ r^-2.4 and faded below the ISCO.
const emission = (r: number) => {
  const e = (r / 6) ** -2.4
  return Math.min(1, r < 6 ? e * Math.exp(-(6 - r)) : e)
}

const orbits = ORBITS.map((orbit, i) => {
  const e = emission(orbit.r)
  const width = 0.5 + 0.9 * e ** 0.35
  return {
    ...orbit,
    key: i,
    opacity: 0.16 + 0.78 * e,
    width,
    hazeWidth: 5 + 2.6 * width,
    hazeOpacity: 0.05 + 0.5 * (0.16 + 0.78 * e) * e,
    dash: `${150 + (i * 37) % 90} ${30 + (i * 11) % 26} ${6 + (i % 4)} ${90 + (i * 29) % 70}`,
    duration: `${18 + i * 1.4}s`,
    delay: `${-i * 1.9}s`
  }
})
</script>

<template>
  <svg class="black-hole" viewBox="40 145 640 330" fill="none" aria-hidden="true">
    <defs>
      <radialGradient id="bh-glare" :cx="VIEW.cx" :cy="VIEW.cy" r="330" gradientUnits="userSpaceOnUse">
        <stop offset="0" style="stop-color: var(--bh-glare)" stop-opacity=".22" />
        <stop offset=".16" style="stop-color: var(--bh-glare)" stop-opacity=".12" />
        <stop offset=".44" style="stop-color: var(--bh-glare)" stop-opacity=".05" />
        <stop offset="1" style="stop-color: var(--bh-glare)" stop-opacity="0" />
      </radialGradient>
      <!-- Along the line of nodes: the gas on the left swings toward us, so
           relativistic beaming makes that limb far brighter (g^3, a factor ~27
           between the limbs at the inner edge) and the right one dim. -->
      <linearGradient id="bh-gold" :x1="BEAM.x1" :y1="BEAM.y1" :x2="BEAM.x2" :y2="BEAM.y2"
        gradientUnits="userSpaceOnUse">
        <stop offset="0" style="stop-color: var(--bh-beam-hot)" />
        <stop offset=".22" style="stop-color: var(--bh-hot)" />
        <stop offset=".45" style="stop-color: var(--bh-mid)" />
        <stop offset=".68" style="stop-color: var(--bh-far)" />
        <stop offset="1" style="stop-color: var(--bh-beam-far)" />
      </linearGradient>
      <!-- The photon ring shares the line of nodes, so it beams too; its far end
           keeps a floor colour, otherwise the halo vanishes on a dark page. -->
      <linearGradient id="bh-ring-gold" :x1="BEAM.x1" :y1="BEAM.y1" :x2="BEAM.x2" :y2="BEAM.y2"
        gradientUnits="userSpaceOnUse">
        <stop offset="0" style="stop-color: var(--bh-beam-hot)" />
        <stop offset=".26" style="stop-color: var(--bh-hot)" />
        <stop offset=".52" style="stop-color: var(--bh-ring-mid)" />
        <stop offset=".78" style="stop-color: var(--bh-ring-far)" />
        <stop offset="1" style="stop-color: var(--bh-ring-far)" />
      </linearGradient>
      <linearGradient id="bh-shadow" x1="310" y1="260" x2="395" y2="390" gradientUnits="userSpaceOnUse">
        <stop stop-color="#080c12" />
        <stop offset="1" stop-color="#020407" />
      </linearGradient>
      <filter id="bh-bloom" x="-50%" y="-50%" width="200%" height="200%">
        <feGaussianBlur stdDeviation="7" />
      </filter>
      <filter id="bh-haze" x="-40%" y="-40%" width="180%" height="180%">
        <feGaussianBlur stdDeviation="5" />
      </filter>
      <filter id="bh-ring" x="-80%" y="-80%" width="260%" height="260%">
        <feGaussianBlur stdDeviation="3" />
      </filter>
      <radialGradient id="bh-fade" :cx="VIEW.cx" :cy="VIEW.cy" r="390" gradientUnits="userSpaceOnUse">
        <stop offset="0" stop-color="#fff" />
        <stop offset=".5" stop-color="#fff" />
        <stop offset=".78" stop-color="#8a8a8a" />
        <stop offset="1" stop-color="#000" />
      </radialGradient>
      <mask id="bh-fade-mask">
        <rect x="20" y="130" width="680" height="360" fill="url(#bh-fade)" />
      </mask>
    </defs>

    <!-- Light is confined to the disk; this is its scattered glare, nothing more. -->
    <ellipse :cx="VIEW.cx" :cy="VIEW.cy" rx="330" ry="150" fill="url(#bh-glare)"
      :transform="`rotate(${VIEW.roll} ${VIEW.cx} ${VIEW.cy})`" filter="url(#bh-bloom)" />

    <!-- Far half of the disk: lensed above the shadow, so it stays behind it. -->
    <g mask="url(#bh-fade-mask)" stroke="url(#bh-gold)" stroke-linecap="round">
      <path v-for="orbit in orbits" :key="`back-haze-${orbit.key}`" :d="orbit.back"
        :stroke-width="orbit.hazeWidth" :opacity="orbit.hazeOpacity" filter="url(#bh-haze)" />
      <path v-for="orbit in orbits" :key="`back-${orbit.key}`" :d="orbit.back"
        :stroke-width="orbit.width" :opacity="orbit.opacity" :stroke-dasharray="orbit.dash"
        :style="{ animationDuration: orbit.duration, animationDelay: orbit.delay }" class="black-hole__orbit" />
    </g>

    <!-- Ring, far half: sits at the rim, so the shadow disc occludes its inner
         edge. -->
    <g class="black-hole__ring-band">
      <path v-for="(band, i) in RING_BANDS" :key="`ring-back-glow-${i}`" :d="bandPath(band.back)"
        :fill-opacity="band.weight * 0.5" filter="url(#bh-ring)" />
      <path v-for="(band, i) in RING_BANDS" :key="`ring-back-${i}`" :d="bandPath(band.back)"
        :fill-opacity="band.weight" />
    </g>

    <circle :cx="VIEW.cx" :cy="VIEW.cy" :r="shadowRadius" fill="url(#bh-shadow)" />

    <!-- Photon ring: the whole stack of unresolved higher-order images, baked as
         nested brightness bands. The half below beta = 0 crosses in front. -->
    <g class="black-hole__ring-band">
      <path v-for="(band, i) in RING_BANDS" :key="`ring-front-glow-${i}`" :d="bandPath(band.front)"
        :fill-opacity="band.weight * 0.5" filter="url(#bh-ring)" />
      <path v-for="(band, i) in RING_BANDS" :key="`ring-front-${i}`" :d="bandPath(band.front)"
        :fill-opacity="band.weight" />
    </g>

    <!-- The critical curve itself: the unresolved images pile up against b_c, so
         the eye gets a hard edge exactly there. -->
    <circle :cx="VIEW.cx" :cy="VIEW.cy" :r="shadowRadius + 0.8" class="black-hole__rim" stroke-width="1.35" />

    <!-- Near half: crosses the shadow, so it is painted after it. -->
    <g mask="url(#bh-fade-mask)" stroke="url(#bh-gold)" stroke-linecap="round">
      <path v-for="orbit in orbits" :key="`front-haze-${orbit.key}`" :d="orbit.front"
        :stroke-width="orbit.hazeWidth * 0.85" :opacity="orbit.hazeOpacity * 0.8" filter="url(#bh-haze)" />
      <path v-for="orbit in orbits" :key="`front-${orbit.key}`" :d="orbit.front"
        :stroke-width="orbit.width" :opacity="orbit.opacity + 0.06" :stroke-dasharray="orbit.dash"
        :style="{ animationDuration: orbit.duration, animationDelay: orbit.delay }" class="black-hole__orbit" />
    </g>
  </svg>
</template>

<style scoped>
.black-hole {
  /* Light theme: bronze on cream. Dark theme: the palette the art was drawn for. */
  --bh-beam-hot: #f7e6c4;
  --bh-hot: #e8c793;
  --bh-mid: #c9a066;
  --bh-far: #9a7746;
  --bh-beam-far: #6c5530;
  --bh-ring-mid: #b08a52;
  --bh-ring-far: #7a633b;
  --bh-glare: #b98a45;
  display: block;
  width: 100%;
  height: auto;
  overflow: visible;
  user-select: none;
}

:global(.dark .black-hole) {
  --bh-beam-hot: #fffdf6;
  --bh-hot: #fdf1d8;
  --bh-mid: #e3c69b;
  --bh-far: #6f4a24;
  --bh-beam-far: #241a0d;
  --bh-ring-mid: #8a6538;
  --bh-ring-far: #4a3518;
  --bh-glare: #ffe6b4;
}

.black-hole__ring-band { fill: url(#bh-ring-gold); }
.black-hole__rim { stroke: url(#bh-ring-gold); opacity: .9; }
.black-hole__orbit { animation: accretion-flow 26s linear infinite; }
@keyframes accretion-flow { to { stroke-dashoffset: -700; } }
@media (prefers-reduced-motion: reduce) { .black-hole__orbit { animation: none; } }
:global(html[data-page-hidden='true'] .black-hole__orbit) { animation-play-state: paused; }
</style>
