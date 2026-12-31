// Numbers on dendritic-spine-nanoscopy.html that could slip back. Runs the page's own explorer.js against its own data. Needs only Node.
// Run: node --test tools/spine-nanoscopy.test.mjs
import test from 'node:test'
import assert from 'node:assert/strict'
import fs from 'node:fs'
import os from 'node:os'
import path from 'node:path'
import vm from 'node:vm'
import { execFileSync, spawnSync } from 'node:child_process'
const ROOT = new URL('../', import.meta.url).pathname, read = f => fs.readFileSync(path.join(ROOT, f), 'utf8'), json = f => JSON.parse(read(f))
const html = read('dendritic-spine-nanoscopy.html'), text = s => String(s).replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').trim()

// A page just real enough for explorer.js: every id used by the script must exist in the HTML.
const els = {}, defaults = { psdFloor: '20', familyN: '110', metric: '6', sort: 'name', field: '0', scale: 'log', zoom: '1', threshold: '0', axis: '2', slice: '50', joint: '50', neck: '1', subclass: 'Mushroom spine', treatment: '1', invProjection: 'sum', invScale: 'sqrt', fitorder: 'diff', sizeTarget: '0' }
for (const [k, v] of Object.entries(defaults)) if (['psdFloor', 'neck', 'slice', 'zoom'].includes(k)) assert.match(html, new RegExp(`id="${k}"[^>]*value="${v}"`), k)
const ctx2d = new Proxy({}, { get: () => () => {}, set: () => true })
const el = id => els[id] ??= (assert.ok(html.includes(`id="${id}"`) || ['inv3d', 'jumpSize'].includes(id), 'no element #' + id), { id, value: defaults[id] ?? '', innerHTML: '', textContent: '', width: 400, height: 400, style: {}, dataset: {}, addEventListener() {}, setPointerCapture() {}, insertAdjacentHTML(_, h) { this.innerHTML += h }, querySelectorAll: () => [], getContext: () => ctx2d, scrollIntoView() {} })
const errors = []
const page = vm.createContext({ document: { getElementById: el, body: { dataset: {} } }, console: { error: e => errors.push(e) }, atob, location: {}, fetch: async p => ({ ok: true, json: async () => json(p.replace(/\?.*/, '')) }) })
vm.runInContext(read('spine-helm2021/explorer.js'), page)
await new Promise(r => { const t = setInterval(() => { if (page.document.body.dataset.ready) { clearInterval(t); r() } }, 20) })
const run = code => vm.runInContext(code, page), row = name => run(`data.inventory.findIndex(r=>r[0]===${JSON.stringify(name)})`)
const card = name => { run(`chosen(${row(name)})`); return text(els.proteinDetail.innerHTML) }

test('the page loads its own data without an error', () => { assert.deepEqual(errors, []); assert.equal(page.document.body.dataset.ready, 'true') })

test('placement separates STED zones from literature: 55, 16 and 33 of 104 mapped proteins', () => {
  assert.deepEqual({ ...run('placementSplit()') }, { zones: 55, literature: 16, mixed: 33, unmapped: 4 })
  assert.match(els.placementSplit.textContent, /104 mapped proteins, 55 .* 16 .* 33 /)
  assert.match(card('PSD95'), /Model placement: 100% by measured STED zones \(cytosol\)\./)
  assert.match(card('Rab7'), /50% by measured STED zones \(cytosol\), 50% by literature \(Rab7 late\)/)
  assert.match(card('Calreticulin'), /Model placement: 100% by literature \(ER\)/)
  assert.doesNotMatch(read('spine-helm2021/spine-data.json') + read('spine-helm2021/enrich_source_data.py'), /not measured STED zone abundance/)
  for (const m of json('spine-helm2021/spine-data.json').inventoryMeta) assert.ok(Math.abs(m.allocation.placedBySTEDZonesPercent + m.allocation.placedByLiteraturePercent - 100) < 1e-6, m.name)
})

test('the median molarity ratio is 0.96, from unrounded values, and equals the copies ratio times the volume ratio', () => {
  assert.match(text(els.inventoryContrast.innerHTML), /^Spine-wide copy ratio vs concentration 96 of 104 .* median M\/S ratio 0\.71\. The median paired molarity ratio is 0\.96\. /)
  const { inventoryMeta, geometrySource: { volumes: v } } = json('spine-helm2021/spine-data.json'), k = v.Stubby.referenceVolumeUm3 / v.Mushroom.referenceVolumeUm3, u = inventoryMeta.filter(m => m.unrounded)
  assert.equal(u.length, 104)
  const mid = u.map(m => m.unrounded.molarityUM[0] / m.unrounded.molarityUM[1]).sort((a, b) => a - b); assert.ok(Math.abs((mid[51] + mid[52]) / 2 - 0.958) < 0.001)
  for (const { name, unrounded: { copies: c, molarityUM: m } } of u) assert.ok(Math.abs(m[0] / m[1] / (c[0] / c[1] * k) - 1) < 1e-9, name)
})

test('the unrounded values round to the published ones', () => {
  const { inventory, inventoryMeta } = json('spine-helm2021/spine-data.json')
  inventory.forEach((r, i) => { const u = inventoryMeta[i].unrounded; if (!u) return assert.match(String(r[6]), /not detected/, r[0]); [[6, u.copies[0]], [7, u.copies[1]], [10, u.molarityUM[0]], [11, u.molarityUM[1]]].forEach(([k, x]) => assert.ok(Math.abs(parseFloat(r[k]) - x) <= 0.0501, `${r[0]} column ${k}: ${r[k]} against ${x}`)) })
})

test('the address table starts at 20 PSD copies on both sides, and every row stays reachable', () => {
  const names = () => [...els.contrastRows.innerHTML.matchAll(/<tr><td>([^<]*)/g)].map(m => m[1])
  assert.equal(names().length, 50); assert.deepEqual(names().slice(0, 3), ['GluN1', 'Dynamin1/2/3', 'CaMKII'])
  for (const m of els.contrastRows.innerHTML.matchAll(/<td>([\d,]+) v ([\d,]+)<\/td>/g)) for (const n of [m[1], m[2]]) assert.ok(Number(n.replace(/,/g, '')) >= 20)
  assert.ok(!names().includes('Synaptotagmin4'))
  els.psdFloor.value = '0'; run('inventoryContrast()'); assert.equal(names().length, 104); assert.equal(names()[0], 'Synaptotagmin4')
  els.psdFloor.value = '20'; run('inventoryContrast()')
})

test('stubby PSD errors no longer repeat their own value', () => {
  const n = run('data.inventory.length'); let fixed = 0, none = 0
  for (let i = 0; i < n; i++) { if (!run(`repeatedError(${i})`)) continue; const s = text(run(`cell(${i},15)`)); assert.match(s, /†$/); if (/no usable error/.test(s)) none++; else { fixed++; const [v, e] = s.split('±').map(parseFloat); assert.notEqual(v, e, s) } }
  assert.deepEqual([fixed, none], [70, 3])
  assert.equal(text(run(`cell(${row('PSD95')},15)`)), '48.4 ± 7.1 †')
  assert.match(card('PSD95'), /published error \(48\.4\) only repeats the value.*7\.07 percentage points/)
})

test('IGF1R carries its warning, percentages are short, and no sentence ends twice', () => {
  assert.match(card('IGF1R'), /Do not use this row’s whole-cell numbers: Negative whole-cell copy/)
  for (const n of ['PSD95', 'IGF1R', 'Rab7', 'Actin', 'Rab11']) { assert.doesNotMatch(card(n), /[^.]\.\.(?!\.)/, n); assert.doesNotMatch(card(n), /Homer1 \(%\) \d+\.\d{3,}/, n) }
})

test('the equal-count test corrects the published R² first: 86 v 67, and 72 v 59', () => {
  const { rows } = json('spine-helm2021/coupling-audit.json'), count = (k, N = 110) => [0, 1].map(j => rows.filter(r => r[k][j] < .05 / N).length)
  assert.deepEqual([count('p'), count('p_equal')], [[86, 67], [72, 59]])
  assert.deepEqual([count('p_published'), count('p_equal_published')], [[87, 70], [74, 63]])
  assert.deepEqual([count('p', 330), count('p_equal', 330)], [[80, 54], [63, 50]])
  for (const r of rows) [0, 1].forEach(j => assert.ok(Math.abs(r.r2_corrected[j] - Math.max(0, 1 - (1 - r.r2[j]) * r.n[j] / (r.n[j] - 1))) < 1e-12, r.name))
  // The fingerprint of the slip: published R² times n never drops below 1.
  const n = new Map(rows.map(r => [r.id, r.n])), low = Math.min(...json('spine-helm2021/spine-data.json').fits.flatMap(f => f.r2.map((r, j) => r * n.get(f.id)[j])))
  assert.ok(low > 1 && low < 1.01, String(low))
  const said = els.couplingResult.textContent
  assert.match(said, /Observed counts: 86 vs 67 .* 72 vs 59 .* 87 vs 70 observed and 74 vs 63/); assert.doesNotMatch(said, /different exact counts/)
})
test('coupling.py still writes the file the page reads (needs Python with SciPy)', t => {
  if (spawnSync('python3', ['-c', 'import scipy.stats']).status !== 0) return t.skip('no SciPy here')
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'spine-'))
  try {
    for (const f of ['coupling.py', 'spine-data.json']) fs.copyFileSync(path.join(ROOT, 'spine-helm2021', f), path.join(dir, f))
    execFileSync('python3', ['coupling.py'], { cwd: dir })
    const a = JSON.parse(fs.readFileSync(path.join(dir, 'coupling-audit.json'))), b = json('spine-helm2021/coupling-audit.json')
    assert.equal(a.test, b.test); a.rows.forEach((r, i) => { assert.equal(r.id, b.rows[i].id); for (const k of ['p', 'p_equal']) r[k].forEach((p, j) => assert.ok(Math.abs(p - b.rows[i][k][j]) <= 1e-9 * Math.max(p, 1e-300) + 1e-300, r.id)) })
  } finally { fs.rmSync(dir, { recursive: true, force: true }) }
})

test('every section keeps its address, the menu reaches the three it missed, and corrections sit just before Sources', () => {
  const ids = [...html.matchAll(/<section id="([^"]+)"/g)].map(m => m[1]), nav = [...html.match(/<div class="nav">[\s\S]*?<\/div>/)[0].matchAll(/href="#([^"]+)"/g)].map(m => m[1])
  for (const id of ['voxel', 'inventory', 'redistribution', 'coupling', 'coupling-sensitivity', 'size', 'subclasses', 'plasticity', 'calcium', 'interpretation', 'audit', 'sources']) { assert.equal(ids.filter(x => x === id).length, 1, id); assert.ok(nav.includes(id), 'menu: ' + id) }
  assert.deepEqual(ids.slice(-2), ['audit', 'sources'])
  assert.match(html, /these voxels are the ER the authors built/); assert.doesNotMatch(html, /× 7, The/)
  assert.ok(html.includes('href="https://github.com/InquilineKea/spine-neck-tortuosity"'))
})
