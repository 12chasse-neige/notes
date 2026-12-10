import { readdir, readFile } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'
import path from 'node:path'
import { createMarkdownRenderer, resolveConfig } from 'vitepress'

const output = fileURLToPath(new URL('../docs/.vitepress/dist/', import.meta.url))
async function* pages(directory) {
  for (const entry of await readdir(directory, { withFileTypes: true })) {
    const file = path.join(directory, entry.name)
    if (entry.isDirectory()) yield* pages(file)
    else if (entry.name.endsWith('.html')) yield file
  }
}

const rawTexCommandPattern = /\\(?:frac|sqrt|sum|int|alpha|beta|gamma|delta|epsilon|theta|lambda|mu|nu|rho|sigma|tau|phi|omega|partial|nabla|cdot|times|approx|sim|propto|le|ge|neq|pm|infty|mathrm|text|mathbf|vec|hat|bar|tilde|left|right|begin|end|odot|ell|hbar|mathcal|operatorname|rm|dd|dv|pdv|ket|bra)\b/

function findUnrenderedMath(html) {
  const main = html.match(/<main\b[\s\S]*?<\/main>/)?.[0] ?? html
  const cleaned = main
    .replace(/<mjx-container\b[\s\S]*?<\/mjx-container>/g, ' ')
    .replace(/<pre\b[\s\S]*?<\/pre>/g, ' ')
    .replace(/<code\b[\s\S]*?<\/code>/g, ' ')
    .replace(/<script\b[\s\S]*?<\/script>/g, ' ')
    .replace(/<style\b[\s\S]*?<\/style>/g, ' ')
    .replace(/<\/?(?:p|div|li|td|th|h[1-6]|blockquote|tr|br|hr)\b[^>]*>/gi, '\n')
    .replace(/<[^>]+>/g, '')

  const hits = []
  for (const line of cleaned.split('\n').map(l => l.trim()).filter(Boolean)) {
    if (
      /\$\$/.test(line) ||
      /\$[^$\n]+\$/.test(line) ||
      /\\[\(\[\)\]]/.test(line) ||
      rawTexCommandPattern.test(line)
    ) {
      hits.push(line.slice(0, 120))
    }
  }
  return hits
}

function findShiftedCjkMath(html) {
  const hits = []
  for (const match of html.matchAll(/<mjx-assistive-mml[^>]*>([\s\S]*?)<\/mjx-assistive-mml>/g)) {
    const text = match[1].replace(/<[^>]+>/g, '').trim()
    if (
      /^[是和与或的在了]$/.test(text) ||
      /[”’][，。；：、]/.test(text) ||
      /[\u4e00-\u9fff]{3,}[，。：；、]/.test(text)
    ) {
      hits.push(text.slice(0, 80))
    }
  }
  return hits
}

let pageCount = 0
let equationCount = 0
let failedPages = 0
try {
  const config = await resolveConfig(fileURLToPath(new URL('../docs/', import.meta.url)))
  const md = await createMarkdownRenderer(config.srcDir, config.markdown, config.site.base)
  let sourceErrors = 0
  for (const relativePath of config.pages) {
    const source = await readFile(path.join(config.srcDir, relativePath), 'utf8')
    for (const token of md.parse(source, {})) {
      const rawMath = token.children?.some(child =>
        child.type === 'text' && /\$\$[\s\S]*\\[a-zA-Z]+/.test(child.content)
      )
      if (rawMath) {
        sourceErrors++
        console.error(relativePath + ':' + (token.map[0] + 1) + ': Formula remains literal text; move display delimiters onto separate lines.')
      }
    }
  }

  for await (const file of pages(output)) {
    const html = await readFile(file, 'utf8')
    pageCount++
    equationCount += (html.match(/<mjx-container\b/g) ?? []).length
    const errors = new Set([
      ...Array.from(html.matchAll(/data-mjx-error="([^"]+)"/g), match => match[1]),
      ...Array.from(html.matchAll(/<mtext\b[^>]*mathcolor="red"[^>]*>([^<]+)<\/mtext>/g), match => 'Undefined command: ' + match[1]),
      ...(html.includes('data-mml-node="merror"') ? ['MathJax merror node'] : [])
    ])
    const unrendered = findUnrenderedMath(html)
    const shifted = findShiftedCjkMath(html)
    if (errors.size || unrendered.length || shifted.length) {
      failedPages++
      const reasons = [
        ...errors,
        ...unrendered.slice(0, 3).map(hit => 'Unrendered formula: ' + hit),
        ...shifted.slice(0, 3).map(hit => 'Shifted CJK math: ' + hit)
      ]
      console.error(path.relative(output, file) + ': ' + reasons.join('; '))
    }
  }
  if (!pageCount || !equationCount) throw new Error('No rendered equations found. Run npm run docs:build first.')
  console.log(`Checked ${equationCount} equations across ${pageCount} pages; ${failedPages} pages with math errors; ${sourceErrors} unparsed source formulas.`)
  process.exitCode = failedPages || sourceErrors ? 1 : 0
} catch (error) {
  console.error(error.message)
  process.exitCode = 1
}
