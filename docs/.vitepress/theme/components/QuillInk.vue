<template>
  <svg width="0" height="0" style="position:absolute;pointer-events:none;" aria-hidden="true">
    <defs>
      <!-- Tier 1: Heavy Quill Ink for Display Headings, Wordmark & Score Engraving -->
      <filter id="quill-ink-heavy" x="-12%" y="-16%" width="124%" height="132%" color-interpolation-filters="sRGB">
        <feTurbulence type="fractalNoise" baseFrequency="0.068" numOctaves="3" seed="17" result="fiberNoise" />
        <feTurbulence type="fractalNoise" baseFrequency="0.024" numOctaves="2" seed="43" result="blotchNoise" />
        <feDisplacementMap in="SourceGraphic" in2="fiberNoise" scale="3.10" xChannelSelector="R" yChannelSelector="G" result="warped" />
        <feGaussianBlur in="warped" stdDeviation="0.52" result="spread" />
        <feColorMatrix in="spread" type="matrix"
          values="1 0 0 0 0
                  0 1 0 0 0
                  0 0 1 0 0
                  0 0 0 13 -4.6" result="crispFeathered" />
        <feMorphology in="crispFeathered" operator="erode" radius="0.8" result="innerCore" />
        <feComposite in="crispFeathered" in2="innerCore" operator="out" result="outerRim" />
        <feColorMatrix in="blotchNoise" type="matrix"
          values="0 0 0 0 0
                  0 0 0 0 0
                  0 0 0 0 0
                  0.68 0.32 0 0 0.36" result="shadeMask" />
        <feComposite in="innerCore" in2="shadeMask" operator="in" result="shadedCore" />
        <feMerge>
          <feMergeNode in="shadedCore" />
          <feMergeNode in="outerRim" />
        </feMerge>
      </filter>

      <!-- Tier 2: Medium Quill Ink for Section Titles, Entries & Hand-Ruled Lines -->
      <filter id="quill-ink-medium" x="-8%" y="-12%" width="116%" height="124%" color-interpolation-filters="sRGB">
        <feTurbulence type="fractalNoise" baseFrequency="0.08" numOctaves="3" seed="29" result="fiberNoise" />
        <feTurbulence type="fractalNoise" baseFrequency="0.032" numOctaves="2" seed="61" result="blotchNoise" />
        <feDisplacementMap in="SourceGraphic" in2="fiberNoise" scale="1.95" xChannelSelector="R" yChannelSelector="G" result="warped" />
        <feGaussianBlur in="warped" stdDeviation="0.4" result="spread" />
        <feColorMatrix in="spread" type="matrix"
          values="1 0 0 0 0
                  0 1 0 0 0
                  0 0 1 0 0
                  0 0 0 14 -5.0" result="crispFeathered" />
        <feMorphology in="crispFeathered" operator="erode" radius="0.55" result="innerCore" />
        <feComposite in="crispFeathered" in2="innerCore" operator="out" result="outerRim" />
        <feColorMatrix in="blotchNoise" type="matrix"
          values="0 0 0 0 0
                  0 0 0 0 0
                  0 0 0 0 0
                  0.58 0.26 0 0 0.45" result="shadeMask" />
        <feComposite in="innerCore" in2="shadeMask" operator="in" result="shadedCore" />
        <feMerge>
          <feMergeNode in="shadedCore" />
          <feMergeNode in="outerRim" />
        </feMerge>
      </filter>

      <!-- Tier 3: Body Prose & Equation Ink (Legible Subscripts + Paper-Tooth Breakup) -->
      <filter id="quill-ink-body" x="-4%" y="-6%" width="108%" height="112%" color-interpolation-filters="sRGB">
        <feTurbulence type="fractalNoise" baseFrequency="0.11" numOctaves="2" seed="53" result="toothNoise" />
        <feTurbulence type="fractalNoise" baseFrequency="0.042" numOctaves="2" seed="89" result="inkPool" />
        <feDisplacementMap in="SourceGraphic" in2="toothNoise" scale="1.05" xChannelSelector="R" yChannelSelector="G" result="warped" />
        <feColorMatrix in="inkPool" type="matrix"
          values="0 0 0 0 0
                  0 0 0 0 0
                  0 0 0 0 0
                  0.45 0.22 0 0 0.58" result="toothAlpha" />
        <feComposite in="warped" in2="toothAlpha" operator="in" />
      </filter>
    </defs>
  </svg>
</template>
