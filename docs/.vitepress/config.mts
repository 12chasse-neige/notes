import { defineConfig } from 'vitepress'
import { enableMath } from './markdown/math.mjs'
import * as fs from 'fs'
import * as path from 'path'
import { fileURLToPath } from 'url'

// --------------------------------------------------------------------------
// 0. Environment & Path Setup
// --------------------------------------------------------------------------
const __filename = fileURLToPath(import.meta.url)
const __dirname = path.dirname(__filename)
const DOCS_ROOT = path.resolve(__dirname, '..')

// Debug Log: Check where the script is running
console.log(`[Config] Docs Root: ${DOCS_ROOT}`)

// --------------------------------------------------------------------------
// 1. Natural Sort Logic
// --------------------------------------------------------------------------
function smartSort(textA: string, textB: string): number {
  const chunksA = textA.split(/(\d+)/).filter(Boolean)
  const chunksB = textB.split(/(\d+)/).filter(Boolean)
  const len = Math.min(chunksA.length, chunksB.length)

  for (let i = 0; i < len; i++) {
    const chunkA = chunksA[i]
    const chunkB = chunksB[i]
    const numA = parseInt(chunkA, 10)
    const numB = parseInt(chunkB, 10)

    if (!isNaN(numA) && !isNaN(numB)) {
      if (numA !== numB) return numA - numB
    } else {
      if (chunkA !== chunkB) return chunkA.localeCompare(chunkB)
    }
  }
  return chunksA.length - chunksB.length
}

// --------------------------------------------------------------------------
// 2. Recursive Sidebar Generator
// --------------------------------------------------------------------------
function getRecursiveSidebarItems(dirPath: string, urlPrefix: string) {
  let items: any[] = []

  if (!fs.existsSync(dirPath)) return []

  const entries = fs.readdirSync(dirPath, { withFileTypes: true })

  // A. Process Files
  entries
    .filter(e => e.isFile() && e.name.endsWith('.md') && e.name !== 'index.md' && !e.name.startsWith('.'))
    .forEach(e => {
      items.push({
        text: e.name.replace('.md', ''),
        // Fix: Use encodeURI to handle spaces in filenames correctly for links
        link: path.join(urlPrefix, e.name).replace(/\\/g, '/')
      })
    })

  // B. Process Sub-directories
  entries
    .filter(e => e.isDirectory() && !e.name.startsWith('.') && !e.name.endsWith('.assets'))
    .forEach(e => {
      const subDirPath = path.join(dirPath, e.name)
      const subUrlPrefix = path.join(urlPrefix, e.name).replace(/\\/g, '/') + '/'

      const subItems = getRecursiveSidebarItems(subDirPath, subUrlPrefix)

      if (subItems.length > 0) {
        items.push({
          text: e.name,
          items: subItems,
          collapsed: true
        })
      }
    })

  // Sort combined results
  items.sort((a, b) => smartSort(a.text, b.text))
  return items
}

function generateScopedSidebar() {
  const sidebar: Record<string, any[]> = {}

  // [!code focus] AUTO-DISCOVERY: Scan DOCS_ROOT for any top-level folders
  // This fixes case-sensitivity issues on Linux/GitHub Actions
  const topLevelSections = fs.readdirSync(DOCS_ROOT, { withFileTypes: true })
    .filter(dirent => dirent.isDirectory() && !dirent.name.startsWith('.') && !['.vitepress', 'public'].includes(dirent.name))
    .map(dirent => dirent.name)

  console.log(`[Config] Found Top-level Sections: ${topLevelSections.join(', ')}`)

  topLevelSections.forEach(section => {
    const sectionAbsolutePath = path.join(DOCS_ROOT, section)

    // Get Subjects (e.g. 'Analytical Mechanics')
    const subjects = fs.readdirSync(sectionAbsolutePath).filter(f => {
      return !f.startsWith('.') && !f.endsWith('.assets') && fs.statSync(path.join(sectionAbsolutePath, f)).isDirectory()
    })
    subjects.sort(smartSort)

    const sectionMasterSidebar: any[] = []

    subjects.forEach(subjectName => {
      const subjectPath = path.join(sectionAbsolutePath, subjectName)
      const subjectRouteKey = `/${section}/${subjectName}/`

      const subjectItems = getRecursiveSidebarItems(subjectPath, subjectRouteKey)

      if (subjectItems.length > 0) {
        // 1. Sidebar for inside the Subject
        sidebar[subjectRouteKey] = [
          {
            text: subjectName,
            items: subjectItems,
            collapsed: false
          }
        ]

        // 2. Entry for the Section Master List
        sectionMasterSidebar.push({
          text: subjectName,
          items: subjectItems,
          collapsed: true
        })
      }
    })

    // 3. Register Section Master List
    if (sectionMasterSidebar.length > 0) {
      sidebar[`/${section}/`] = sectionMasterSidebar
    }
  })

  return sidebar
}

// Generate immediately
console.log('--- Generating Sidebar ---')
const mySidebar = generateScopedSidebar()
console.log(`--- Sidebar Generated with ${Object.keys(mySidebar).length} keys ---`)

// --------------------------------------------------------------------------
// 3. Next/Prev Helper
// --------------------------------------------------------------------------
function findFirstLink(items: any[]): { text: string, link: string } | null {
  if (!items || !Array.isArray(items)) return null
  for (const item of items) {
    if (item.link) return { text: item.text, link: item.link }
    if (item.items) {
      const found = findFirstLink(item.items)
      if (found) return found
    }
  }
  return null
}

function addClass(token: any, className: string) {
  const index = token.attrIndex('class')
  if (index < 0) {
    token.attrPush(['class', className])
  } else if (!token.attrs[index][1].split(/\s+/).includes(className)) {
    token.attrs[index][1] += ` ${className}`
  }
}

function findContainingListItem(tokens: any[], inlineIndex: number): number {
  const inlineLevel = tokens[inlineIndex].level

  for (let i = inlineIndex - 1; i >= 0; i--) {
    const token = tokens[i]
    if (token.type === 'list_item_open' && token.level === inlineLevel - 2) {
      return i
    }
  }

  return -1
}

function findContainingList(tokens: any[], listItemIndex: number): number {
  const listItemLevel = tokens[listItemIndex].level

  for (let i = listItemIndex - 1; i >= 0; i--) {
    const token = tokens[i]
    if (
      (token.type === 'bullet_list_open' || token.type === 'ordered_list_open') &&
      token.level === listItemLevel - 1
    ) {
      return i
    }
  }

  return -1
}

function enableTaskLists(md: any) {
  const marker = /^\[( |x|X)\][ \t]+/

  md.core.ruler.after('inline', 'task_lists', (state: any) => {
    state.tokens.forEach((token: any, index: number) => {
      if (token.type !== 'inline' || !token.children?.length) return

      const firstChild = token.children[0]
      if (!firstChild?.content) return

      const match = firstChild.content.match(marker)
      if (!match) return

      const listItemIndex = findContainingListItem(state.tokens, index)
      if (listItemIndex < 0) return

      const checkbox = new state.Token('html_inline', '', 0)
      checkbox.content = `<input class="task-list-item-checkbox" type="checkbox" disabled${match[1].toLowerCase() === 'x' ? ' checked' : ''}>`

      firstChild.content = firstChild.content.slice(match[0].length)
      token.content = token.content.replace(marker, '')
      token.children.unshift(checkbox)

      addClass(state.tokens[listItemIndex], 'task-list-item')

      const listIndex = findContainingList(state.tokens, listItemIndex)
      if (listIndex >= 0) {
        addClass(state.tokens[listIndex], 'contains-task-list')
      }
    })
  })
}

function stripFrontmatter(src: string) {
  const frontmatterMatch = src.match(/^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/)
  if (!frontmatterMatch) {
    return { body: src, frontmatter: '' }
  }

  return {
    body: src.slice(frontmatterMatch[0].length),
    frontmatter: frontmatterMatch[1]
  }
}

function shouldIndexForSearch(frontmatter: string) {
  return !/^search:\s*false\s*$/m.test(frontmatter)
}

function stripMarkdownForSearch(src: string) {
  return src
    .replace(/<script\b[\s\S]*?<\/script>/gi, ' ')
    .replace(/<style\b[\s\S]*?<\/style>/gi, ' ')
    .replace(/<!--[\s\S]*?-->/g, ' ')
    .replace(/^```[\s\S]*?^```\s*$/gm, ' ')
    .replace(/^~~~[\s\S]*?^~~~\s*$/gm, ' ')
    .replace(/\$\$[\s\S]*?\$\$/g, ' ')
    .replace(/\\\[[\s\S]*?\\\]/g, ' ')
    .replace(/\\\([\s\S]*?\\\)/g, ' ')
    .replace(/\$[^$\n]+\$/g, ' ')
    .replace(/!\[([^\]]*)\]\([^)]+\)/g, '$1')
    .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
    .replace(/<[^>]*>/g, ' ')
}

function normalizeSearchText(src: string) {
  return stripMarkdownForSearch(src)
    .replace(/^#{1,6}\s+/gm, '')
    .replace(/[`*_~>#|[\]{}]/g, ' ')
    .replace(/&(?:[a-z]+|#\d+|#x[\da-f]+);/gi, ' ')
    .replace(/\s+/g, ' ')
    .trim()
}

// MiniSearch's default tokenizer keeps an entire Chinese sentence as one
// token, so searches such as "级数" or "微积分" find nothing. Index CJK text as
// deterministic bigrams (the same on every browser), while keeping Latin words
// intact. The function is serialized into the client, so it must stay
// self-contained.
function tokenizeSearch(text: string) {
  const cjk = /[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]+/
  const chunks = text.match(/[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]+|[A-Za-z0-9_]+/g) ?? []
  const tokens: string[] = []

  for (const chunk of chunks) {
    if (cjk.test(chunk)) {
      if (chunk.length === 1) {
        tokens.push(chunk)
      } else {
        for (let i = 0; i < chunk.length - 1; i++) tokens.push(chunk.slice(i, i + 2))
      }
    } else {
      tokens.push(chunk)
    }
  }

  return tokens
}

function cleanHeadingTitle(src: string) {
  return src
    .replace(/\s+\{#[^}]+\}\s*$/, '')
    .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
    .replace(/<[^>]*>/g, '')
    .replace(/[`*_~]/g, '')
    .replace(/\s+/g, ' ')
    .trim()
}

function stripMathFromSearchTitle(src: string, replacement = ' ', tidyPunctuation = true) {
  const stripped = src
    .replace(/\$\$[\s\S]*?\$\$/g, replacement)
    .replace(/\$[^$\n]+\$/g, replacement)
    .replace(/\\\[[\s\S]*?\\\]/g, replacement)
    .replace(/\\\([\s\S]*?\\\)/g, replacement)
    .replace(/\s+/g, ' ')
  return (tidyPunctuation ? stripped.replace(/\s+([，。；：、！？])/g, '$1') : stripped).trim()
}

function createSearchAnchor(title: string, seenAnchors: Map<string, number>) {
  const anchor = title
    .normalize('NFKD')
    .replace(/[\u0300-\u036F]/g, '')
    .replace(/[\u0000-\u001f]/g, '')
    .replace(/[\s~`!@#$%^&*()\-_+=[\]{}|\\;:"'“”‘’<>,.?/]+/g, '-')
    .replace(/-{2,}/g, '-')
    .replace(/^-+|-+$/g, '')
    .replace(/^(\d)/, '_$1')
    .toLowerCase() || 'section'

  const seen = seenAnchors.get(anchor) || 0
  seenAnchors.set(anchor, seen + 1)
  return seen === 0 ? anchor : `${anchor}-${seen}`
}

function splitMarkdownForSearch(file: string, src: string) {
  if (!src.trim()) return []

  const fallbackTitle = path.basename(file, '.md')
  const sections: { anchor?: string, titles: string[], text: string }[] = []
  const seenAnchors = new Map<string, number>()
  const titles: string[] = []
  let currentAnchor: string | undefined
  let currentTitles = [fallbackTitle]
  let buffer: string[] = []

  const pushSection = () => {
    const text = normalizeSearchText(buffer.join('\n')).slice(0, 12000)
    if (text) {
      sections.push({
        anchor: currentAnchor,
        titles: currentTitles,
        text
      })
    }
    buffer = []
  }

  for (const line of src.split(/\r?\n/)) {
    const heading = line.match(/^(#{1,6})\s+(.+?)\s*#*\s*$/)
    if (!heading) {
      buffer.push(line)
      continue
    }

    pushSection()

    const level = heading[1].length - 1
    const rawTitle = cleanHeadingTitle(heading[2])
    if (!rawTitle) continue

    // VitePress drops inline math when it generates heading anchors. Mirror
    // that for the anchor, but show an ellipsis in the human-readable title.
    const anchorTitle = stripMathFromSearchTitle(rawTitle, ' ', false) || rawTitle
    const title = stripMathFromSearchTitle(rawTitle, ' … ') || rawTitle
    titles[level] = title
    titles.length = level + 1
    currentTitles = titles.filter(Boolean)
    currentAnchor = createSearchAnchor(anchorTitle, seenAnchors)
    buffer.push(title)
  }

  pushSection()
  return sections
}

export default defineConfig({
  base: '/notes/', // IMPORTANT: Matches your repo name
  appearance: true,
  title: 'Chasse_neige',
  description: 'A personal notebook of physics, mathematics, and code.',
  srcExclude: ['**/*.assets/**'],
  buildConcurrency: 8,
  // Notebooks are plain attachments, not pages: VitePress otherwise treats an
  // `.ipynb` target as a route and reports it as a dead link.
  ignoreDeadLinks: [/\.ipynb$/],

  vite: {
    build: {
      chunkSizeWarningLimit: 4096
    }
  },

  head: [
    ['link', { rel: 'icon', href: '/notes/favicon.ico' }],
    ['meta', { name: 'color-scheme', content: 'light dark' }],
    ['meta', { name: 'darkreader-lock' }],
    ['meta', { name: 'theme-color', media: '(prefers-color-scheme: light)', content: '#e5d3b3' }],
    ['meta', { name: 'theme-color', media: '(prefers-color-scheme: dark)', content: '#19130d' }],
    [
      'script',
      { id: 'sync-theme-state' },
      `(()=>{try{const e=localStorage.getItem("vitepress-theme-appearance")||"auto",a=window.matchMedia("(prefers-color-scheme: dark)").matches,d=!e||e==="auto"?a:e==="dark";document.documentElement.dataset.theme=d?"dark":"light";let m=document.querySelector('meta[name="theme-color"][data-dynamic]');if(!m){document.querySelectorAll('meta[name="theme-color"]').forEach(n=>n.remove());m=document.createElement("meta");m.name="theme-color";m.dataset.dynamic="true";document.head.appendChild(m)}m.content=d?"#19130d":"#e5d3b3"}catch{}})();`
    ],
    [
      'link',
      {
        rel: 'preload',
        href: '/notes/fonts/im-fell-dw-pica.woff2',
        as: 'font',
        type: 'font/woff2',
        crossorigin: ''
      }
    ],
    [
      'link',
      {
        rel: 'preload',
        href: '/notes/fonts/im-fell-english.woff2',
        as: 'font',
        type: 'font/woff2',
        crossorigin: ''
      }
    ]
  ],

  transformPageData(pageData) {
    if (pageData.frontmatter.layout === 'page') return

    if (pageData.relativePath !== 'index.md' && pageData.relativePath.endsWith('index.md')) {
      const parts = pageData.relativePath.split('/')
      if (parts.length >= 2) {
        const section = parts[0]
        const subject = parts[1]

        let sidebarKey = `/${section}/${subject}/`

        // Fallback check
        if (!mySidebar[sidebarKey]) {
          sidebarKey = `/${section}/`
        }

        const group = mySidebar[sidebarKey]
        if (group) {
          const firstNote = findFirstLink(group)
          if (firstNote) {
            pageData.frontmatter.next = {
              text: firstNote.text,
              link: firstNote.link
            }
            pageData.frontmatter.prev = false
          }
        }
      }
    }
  },

  themeConfig: {
    nav: [
      { text: 'Home', link: '/' },
      { text: 'Physics', link: '/physics/', activeMatch: '^/physics/' },
      { text: 'Mathematics', link: '/maths/', activeMatch: '^/maths/' },
      { text: 'Coding', link: '/coding/', activeMatch: '^/coding/' },
    ],
    sidebar: mySidebar,
    outline: { level: [2, 6], label: 'On this page' },
    socialLinks: [{ icon: 'github', link: 'https://github.com/12chasse-neige' }],
    search: {
      provider: 'local',
      options: {
        _render(src) {
          const { body, frontmatter } = stripFrontmatter(src)
          return shouldIndexForSearch(frontmatter) ? body : ''
        },
        miniSearch: {
          options: {
            tokenize: tokenizeSearch
          },
          _splitIntoSections: splitMarkdownForSearch
        }
      }
    },
    footer: {
      message: 'Notes in B♭ minor · Set in IM Fell English &amp; IM Fell DW Pica',
      copyright: '© 2026 Chasse_neige · Built with VitePress'
    }
  },

  markdown: {
    theme: {
      light: 'vitesse-light',
      dark: 'vitesse-dark'
    },
    languageAlias: {
      mathematica: 'wolfram'
    },
    math: {
      tex: {
        processEscapes: true,
        processEnvironments: true,
        macros: {
          ket: ['{\\left| #1 \\right\\rangle}', 1],
          bra: ['{\\left\\langle #1 \\right|}', 1],
          braket: ['{\\left\\langle #1 \\middle| #2 \\right\\rangle}', 2],
          ketbra: ['{\\left| #1 \\right\\rangle \\left\\langle #2 \\right|}', 2],
          mel: ['{\\left\\langle #1 \\right| #2 \\left| #3 \\right\\rangle}', 3],
          expval: ['{\\left\\langle #1 \\right\\rangle}', 1],
          Res: ['{\\mathrm{Res}}'],
          oiint: '{\\mathop{\\unicode{x222F}}\\nolimits}',
          // Angstrom sign: LaTeX's \AA is a text-mode command that MathJax doesn't define.
          AA: 'Å',
          abs: ['{\\left| #1 \\right|}', 1],
          dv: ['{\\frac{\\mathrm{d}^{#1} {#2}}{\\mathrm{d} {{#3}}^{#1}}}', 3, ''],
          pdv: ['{\\frac{\\partial^{#1} {#2}}{\\partial {{#3}}^{#1}}}', 3, ''],
          mqty: ['{\\begin{matrix} #1 \\end{matrix}}', 1],
          pqty: ['{\\begin{pmatrix} #1 \\end{pmatrix}}', 1],
          bqty: ['{\\begin{bmatrix} #1 \\end{bmatrix}}', 1],
          comm: ['{\\left[ #1, #2 \\right]}', 2],
          dd: ['{\\mathrm{d}^{#1} {#2}}', 2, ''],
          exist: '{\\exists}',
          tr: '{\\text{tr}}',
          Tr: '{\\operatorname{Tr}}',
          arccot: '{\\text{arccot}}',
          sech: '{\\operatorname{sech}}',
          cross: '{\\unicode{x2717}}',
          dag: '{\\dagger}',
          real: '{\\Re}',
          imag: '{\\Im}',
          order: ['{\\mathcal{O}\\left(#1\\right)}', 1],
          sub: ['{\\subset{1}}', 1],
        }
      }
    },
    breaks: false,
    config: (md) => {
      enableTaskLists(md)
      enableMath(md)
    }
  }
})
