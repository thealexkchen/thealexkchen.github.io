// Makes the small page behind every note's own address (notes/<name>.html) and lists those addresses in sitemap.xml.
// Run it after adding, renaming or removing a note, or changing a note's title, first lines or question:
//   node tools/note-pages.mjs
// It needs nothing but Node. It never changes a note.
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), at = (...p) => path.join(ROOT, ...p), read = (...p) => fs.readFileSync(at(...p), 'utf8'), SITE = 'https://thealexkchen.github.io/'
const page = read('index.html'), list = read('content', 'notes', 'list.md'), library = read('content', 'library.md'), machine = read('content', 'machine-room.md')

// the site's own Markdown reader, so a preview starts with the same words as the card you get by resting the mouse on a link
const cut = (a, b) => { const i = page.indexOf(a), j = page.indexOf(b, i); if (i < 0 || j < 0) throw Error('index.html changed: cannot find ' + (i < 0 ? a : b)); return page.slice(i, j).trim().replace(/[,;]$/, '') + ';\n' }
const { bareMd, noteParts, gist } = new Function(cut('let mdStart=', 'shortUrl=t=>') + cut('let bareMd=', '/* Resting the mouse on a link') + 'return{bareMd,noteParts,gist}')()

// who wrote a note: its line in Machine room or Library, else the end of its line in list.md. No word there means no label
const WHO = { 'by hand': '', 'part ai': 'Part AI', 'link dump': 'Link dump', 'ai-made': 'AI-made' }
const who = (hex, line) => {
  const ai = machine.split(/^## AI-made pages\s*$/m)[1]?.split(/^## /m)[0] || ''
  if (ai.includes(hex)) return 'AI-made'
  for (const l of [...library.split('\n').filter((x) => x.includes(hex)), line]) for (const w of (/\(([^()]*)\)\s*$/.exec(l)?.[1] || '').toLowerCase().split(/[;,]/)) if (w.trim() in WHO) return WHO[w.trim()]
  return ''
}
const [notes, asked = ''] = list.split(/^## Questions above the notes\s*$/m)
const asks = new Map([...asked.matchAll(/^[-*+]\s+`?([\w-]+)\.md`?\s*:\s*(\S.*)$/gm)].map((m) => [m[1], m[2].trim()]))
const all = [...notes.matchAll(/^- \[.*\]\((\S+)\): ([\w-]+)\.md.*$/gm)].map((m) => ({ slug: m[2], who: who(m[1].match(/[0-9a-f]{32}/)[0], m[0]) }))

const esc = (s) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
const short = (s, n) => (s.length > n ? s.slice(0, n).replace(/[\s·,;:(–—-]+\S*$/, '').replace(/(?<![.!?…])$/, '…') : s)
const make = ({ slug, who }) => {
  const d = noteParts(read('content', 'notes', slug + '.md'), { t: slug }), title = bareMd(d.ti), q = asks.get(slug), text = gist(d.b)
  const head = q ? `${title}: ${q}` : title, about = [who && who + (q ? ' answer to a question from my archive.' : ' note.'), short(text, 200)].filter(Boolean).join(' ')
  const size = (n) => (n > 130 ? 'xs' : n > 70 ? 's' : ''), h1 = title.length > 64 ? 'xs' : title.length > 26 || /\S{14}/.test(title) ? 's' : ''
  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<title>${esc(title)} | Alex K. Chen</title>
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="description" content="${esc(about)}" />
<link rel="canonical" href="${SITE}notes/${slug}" />
<meta property="og:type" content="article" />
<meta property="og:site_name" content="Alex K. Chen" />
<meta property="og:title" content="${esc(head)}" />
<meta property="og:description" content="${esc(about)}" />
<meta property="og:url" content="${SITE}notes/${slug}" />
<meta property="og:image" content="${SITE}preview.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="The name Alex K. Chen over stars, with an aurora rising from two brain wave traces along a planet's horizon" />
<meta name="twitter:card" content="summary" />
<link rel="icon" href="../favicon.svg" type="image/svg+xml" />
<link rel="alternate" type="text/markdown" href="../content/notes/${slug}.md" title="This note as plain text" />
<link rel="preload" href="../" as="fetch" crossorigin />
<link rel="stylesheet" href="note.css" />
<script src="open.js"></script>
<noscript><style>.first a { display:inline-block; }</style></noscript>
</head>
<body>
<section class="first"><div>${q ? `<h1 class="t">${esc(title)}</h1><p class="${size(q.length)}">${esc(q)}</p>` : `<h1 class="${h1}">${esc(title)}</h1>`}<a href="${SITE}content/notes/${slug}.md">Read this note as plain text</a></div></section>
</body>
</html>
`
}

fs.mkdirSync(at('notes'), { recursive: true })
let changed = 0, gone = 0
for (const e of all) { const f = at('notes', e.slug + '.html'), s = make(e); if (!fs.existsSync(f) || fs.readFileSync(f, 'utf8') !== s) { fs.writeFileSync(f, s); changed++ } }
const keep = new Set(all.map((e) => e.slug + '.html'))
for (const f of fs.readdirSync(at('notes'))) if (f.endsWith('.html') && !keep.has(f)) { fs.unlinkSync(at('notes', f)); gone++ }

// sitemap: one line per note, in the order of list.md, where the notes stood before
const line = (l) => /<loc>[^<]*\/(content\/)?notes\//.test(l), old = read('sitemap.xml').split('\n'), first = old.findIndex(line), rest = old.filter((l) => !line(l))
rest.splice(first < 0 ? rest.indexOf('</urlset>') : first, 0, ...all.map((e) => `  <url><loc>${SITE}notes/${e.slug}</loc></url>`))
fs.writeFileSync(at('sitemap.xml'), rest.join('\n'))

const archive = bareMd(read('content', 'notes', 'full-question-archive.md'))
for (const [slug, q] of asks) { if (!keep.has(slug + '.html')) console.warn(`${slug}: has a question but is not in list.md`); if (!archive.includes(bareMd(q))) console.warn(`${slug}: this question is not word for word in the question archive: ${q}`) }
console.log(`${all.length} notes, ${asks.size} with a question. ${changed} pages written, ${gone} removed.`)
