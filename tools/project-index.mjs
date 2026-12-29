// Writes project-index.html from project-index.json. Edit the JSON, then run: node tools/project-index.mjs
// Order: within every section, the projects with the most work behind them come first. That is effort.placed when set by hand, otherwise effort.hours (tools/effort.py).
// showcaseTier: flagship and spotlight (the ten most worked on, with a picture), selected (its subject), antigravity, hackathon, game (their own sections).
// In a subject, the first six that open in a browser are cards; the rest, and code-only ones, sit in the fold under them.
// atlases lists the pages hosted on this site itself, in groups; they are searchable but not counted as projects.
// Every project keeps its own #project-<key> link.
import { readFileSync, writeFileSync } from 'node:fs'
const root = new URL('../', import.meta.url), at = f => new URL(f, root)
const data = JSON.parse(readFileSync(at('project-index.json'), 'utf8')), P = data.projects, N = P.length
const byKey = Object.fromEntries(P.map(p => [p.key, p])), SITE = 'https://thealexkchen.github.io/'
const esc = s => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')
const ext = (u, t, c = '') => `<a${c} href="${esc(u)}" target="_blank" rel="noopener noreferrer">${t}</a>`
const work = p => p.effort?.placed ?? p.effort?.hours ?? 0, byWork = (a, b) => work(b) - work(a)
const tier = t => P.filter(p => p.showcaseTier === t).sort(byWork)
// Shown only where the public history covers the whole build.
const day = d => new Date(d + 'T12:00:00Z').toLocaleDateString('en-US', { month: 'short', day: 'numeric', timeZone: 'UTC' })
const built = p => { const e = p.effort; return e && e.placed === undefined && e.commits >= 15 && e.days >= 2 ? `<p class="built">${e.commits} commits on ${e.days} days, ${day(e.first)} to ${day(e.last)}</p>` : '' }
const TITLE = 'Scientific Project Index — Alex K. Chen | Research Atlases & Interactive Simulations'
const DESC = `Explore ${N} public projects by Alex K. Chen: a living protist aquarium, gut microbiome ecology, molecular damage, six dopamine tools, cell atlases, aging models, climate and stars.`

const attrs = p => `id="project-${p.key}" data-key="${p.key}" data-family="${p.family}" data-status="${esc(p.status)}" data-kind="${esc(p.kind)}" data-search="${esc([p.title, p.description, p.kind, p.evidence, p.formerly, ...(p.extraLinks || []).map(e => e.label)].join(' '))}"`
const links = p => [...(p.extraLinks || []).map(e => ext(e.url, esc(e.label))), p.code && p.code !== p.url ? ext(p.code, 'Code') : ''].filter(Boolean).join('')
const more = p => `<details class="more"><summary>Evidence</summary><p>${p.description && p.description !== p.summary ? esc(p.description) + ' ' : ''}<b>${esc(p.kind)}.</b> ${esc(p.evidence)}${p.formerly ? ` Formerly ${esc(p.formerly)}.` : ''}${p.lastPush ? ` Code updated ${p.lastPush}.` : ''}</p></details>`
const foot = p => `<div class="statusline"><span>${esc(p.kind)}</span><span>${esc(p.status === 'Page reachable' ? 'Browser' : p.status === 'Repository only' ? 'Code only' : 'External / not checked')}</span></div><div class="links">${links(p)}${more(p)}</div>`
const picture = (p, size, eager) => `<article class="card pic ${size}" ${attrs(p)}><a class="cover" href="${esc(p.url)}" target="_blank" rel="noopener noreferrer" tabindex="-1" aria-hidden="true"><img src="${esc(p.cover)}" alt="${esc(p.coverAlt)}" width="960" height="640" loading="${eager ? 'eager' : 'lazy'}"></a><div class="body"><h3>${ext(p.url, esc(p.title))}</h3><p>${esc(p.summary)}</p>${built(p)}${foot(p)}</div></article>`
const plain = p => `<article class="card plain" ${attrs(p)}><h3>${ext(p.url, esc(p.title))}</h3><p>${esc(p.summary)}</p>${built(p)}${foot(p)}</article>`
const row = p => `<li class="card row" ${attrs(p)}><h4>${ext(p.url, esc(p.title))}</h4><p>${esc(p.summary)}</p>${foot(p)}</li>`
// Antigravity apps open at the original; a separate reviewed edition keeps its own link.
const originals = Object.fromEntries((data.antigravityCollection || []).map(a => [a.key, a]))
const antigravity = p => { const a = originals[p.key] || {}, extra = (p.extraLinks || []).filter(e => e.url !== a.original); return picture({ ...p, url: a.original || p.url, extraLinks: a.reviewedPublicEdition ? [{ label: 'Reviewed edition', url: a.reviewedPublicEdition }, ...extra] : extra }, 'antigravity') }
const opens = p => p.status !== 'Repository only', CARDS = 6
// "shelf": true in the data keeps a project in its subject's fold, after the others there.
const subject = f => { const all = tier('selected').filter(p => p.family === f.id).sort((a, b) => !!a.shelf - !!b.shelf), cards = all.filter(p => opens(p) && !p.shelf).slice(0, CARDS); return { cards, rest: all.filter(p => !cards.includes(p)) } }
const fold = (label, list) => list.length ? `<details class="shelf"><summary>${label}</summary><ul>${list.map(row).join('')}</ul></details>` : ''
const family = f => { const { cards, rest } = subject(f); return `<section class="group family" id="${f.id}"><h2>${esc(f.name)}</h2><p class="intro">${esc(f.description)}</p><div class="grid">${cards.map(plain).join('')}</div>${fold(`Smaller studies, notes and source code`, rest)}</section>` }
const atlasPage = b => p => `<li class="card row" id="page-${p.key}" data-family="${b.family}" data-status="Page reachable" data-kind="${esc(p.kind || 'Site notebook')}" data-search="${esc([p.title, p.summary,p.kind].join(' '))}"><h4><a href="${esc(p.url)}">${esc(p.title)}</a></h4><p>${esc(p.summary)}</p><span class="page-kind">${esc(p.kind || 'Site notebook')}</span></li>`
const atlasGroup = b => `<section class="bundle" id="group-${b.id}"><h3>${esc(b.title)}</h3><p>${esc(b.id === "inside-mitochondria" ? "Interactive views of mitochondrial structure and dynamics. The literature-oriented atlas is in the separate reviews section." : b.intro)}</p><ul>${b.pages.map(atlasPage(b)).join('')}</ul></section>`
const atlases = (data.atlases || []), pages = atlases.flatMap(b => b.pages).length, kinds = [...new Set([...P.map(p=>p.kind),...atlases.flatMap(b=>b.pages).map(p=>p.kind||'Site notebook')])].sort()
const shown = [...tier('flagship'), ...tier('spotlight'), ...data.families.flatMap(f => { const { cards, rest } = subject(f); return [...cards, ...rest] }), ...tier('antigravity'), ...tier('hackathon'), ...tier('game')]
if (shown.length !== N || new Set(shown).size !== N) throw new Error(`the page would show ${shown.length} of ${N} projects`)
const ld = { '@context': 'https://schema.org', '@type': 'CollectionPage', '@id': SITE + 'project-index.html#page', url: SITE + 'project-index.html', name: TITLE, description: DESC, isPartOf: { '@type': 'WebSite', '@id': SITE + '#website', url: SITE, name: 'Alex K. Chen' }, mainEntity: { '@type': 'ItemList', name: 'Public scientific projects and code', numberOfItems: N, itemListElement: shown.map((p, i) => ({ '@type': 'ListItem', position: i + 1, item: { '@type': 'CreativeWork', name: p.title, url: p.url, description: p.description || p.summary } })) }, inLanguage: 'en' }

const css = `@font-face{font-family:Newsreader;src:url(fonts/newsreader.woff2) format("woff2");font-weight:200 800;font-display:swap}
:root{color-scheme:light;--ink:#12263a;--muted:#496071;--paper:#faf9f6;--card:#fff;--accent:#135e68;--edge:#d4ddde;--night:#0a1428;--serif:Newsreader,Georgia,serif;font:16px/1.5 system-ui,sans-serif;color:var(--ink);background:var(--paper);scroll-padding-top:18px}
*{box-sizing:border-box;min-width:0}
body,p,h1,h2,h3,h4,ul{margin:0}
a{color:var(--accent);text-underline-offset:.22em;text-decoration-thickness:1px}
a:hover{color:#953a0b}
:focus-visible{outline:3px solid #c15a22;outline-offset:3px}
[hidden]{display:none!important}
.frame{width:min(90%,1240px);margin-inline:auto}
.mast{background:radial-gradient(ellipse at 80% 125%,#11485b,transparent 56%),linear-gradient(110deg,#080e23,#11223f);color:#fffaf1;overflow:hidden}
.site-nav,.signature,.tools,#layout,#layout button,.links,.statusline{display:flex;align-items:center}
.site-nav{gap:clamp(20px,2.6vw,44px);height:69px;border-bottom:1px solid #ffffff29;position:relative;z-index:2}
.site-nav a{color:#edf6fd;font-size:.91rem;text-decoration:none}
.site-nav a:hover{color:#ffbc86}
.site-nav .signature{gap:11px;margin-right:auto;font:500 23px/1 var(--serif);letter-spacing:-.03em;color:#fff}
.intro-area{padding:clamp(38px,4vw,66px) 0 clamp(38px,3.5vw,55px);position:relative;isolation:isolate}
.intro-area:before{content:"";position:absolute;z-index:-1;pointer-events:none;width:min(46vw,520px);height:100%;right:-36px;top:0;background:url("img/catalytic-contours.svg") center right/contain no-repeat;opacity:.92;mask-image:linear-gradient(90deg,transparent,#000 25%)}
h1,h2,h3,h4{font-family:var(--serif);font-weight:450;line-height:1.1;letter-spacing:-.035em;overflow-wrap:anywhere}
h1{font-size:clamp(3.12rem,5.9vw,5.45rem);font-weight:350;letter-spacing:-.046em}
.lede{color:#d8e8ef;max-width:min(70%,44em);line-height:1.5}
.filters{display:grid;grid-template-columns:2fr 1.16fr 1fr 1.11fr auto;gap:.65rem;margin-top:1.7rem;align-items:end}
label span,.section-jumps strong{display:block;font-weight:650;font-size:.72rem;letter-spacing:.085em;text-transform:uppercase;color:var(--muted);margin-bottom:7px}
input,select,button{font:inherit;font-size:.94rem;min-height:46px;border-radius:9px;border:1px solid #becbce;background:#fff;color:var(--ink);padding:6px 12px}
select,input{width:100%;text-overflow:ellipsis}
input::placeholder{color:#53697a}
.query{position:relative}
.query svg{position:absolute;width:19px;height:19px;left:14px;bottom:14px;pointer-events:none}
.query input{padding-left:43px}
button,select,summary{cursor:pointer}
button{font-weight:600;color:var(--accent)}
button:hover:not(:disabled),select:hover{border-color:#226273}
button:disabled{color:#596b74;background:transparent;cursor:default}
.tools{justify-content:space-between;border-bottom:1px solid var(--edge);padding:14px 0 17px;margin-bottom:32px;min-height:74px}
#result{font-size:.9rem;color:var(--muted);font-variant-numeric:tabular-nums}
#layout{border-radius:40px;background:#e7eeef;padding:3px}
#layout button{border:0;background:transparent;border-radius:30px;min-height:36px;gap:7px;font-size:.84rem}
#layout button[aria-pressed=true]{color:#fff;background:#133850}
#layout svg{width:15px;height:15px}
#no-results{text-align:center;padding:3rem 0}
#no-results p{margin:.6rem auto 1.3rem}
#listing{display:grid;grid-template-columns:208px 1fr;gap:clamp(26px,4vw,65px)}
aside{position:sticky;top:20px;align-self:start;max-height:calc(100vh - 40px);overflow:auto}
.section-jumps strong{margin:8px 0 14px}
.section-jumps a,.trails{display:block;padding:10px 0 10px 13px;text-decoration:none;font-size:.87rem;line-height:1.4;position:relative;color:var(--muted)}
.section-jumps a{border-left:2px solid var(--edge)}
.section-jumps a[aria-current]{background:#f8ece0;border-color:#be5721;color:#763111;font-weight:650}
.section-jumps a:hover,.trails:hover{color:#083e56;text-decoration:underline}
.section-jumps a:focus-visible,.trails:focus-visible{outline-offset:-3px}
.trails{margin-top:14px;color:var(--accent);font-weight:600}
#jump-picker{display:none}
.group{margin-bottom:clamp(38px,4.8vw,68px)}
h2{font-size:clamp(2rem,3.15vw,2.9rem)}
.intro{color:var(--muted);margin:4px 0 20px;text-wrap:pretty}
.flagships,.spotlights,.fours,.grid,.shelf ul{display:grid;gap:20px;grid-template-columns:repeat(2,minmax(0,1fr))}
.spotlights,.shelf{margin-top:20px}
.pic,.plain,.bundle{background:var(--card);border:1px solid var(--edge);border-radius:13px}
.pic,.plain,.body{display:flex;flex-direction:column}
.pic{overflow:hidden}
.cover{display:block;aspect-ratio:1.85;background:#102434;overflow:hidden}
.cover img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .3s}
.cover:hover img{transform:scale(1.04)}
.body{flex:1}
.body,.plain,.bundle{padding:clamp(18px,1.7vw,25px)}
h3{font-size:clamp(1.6rem,2vw,1.94rem);letter-spacing:-.03em}
h4{font-size:1.38rem}
.card h3 a,.card h4 a{text-decoration:none;color:var(--ink)}
.card h3 a:hover,.card h4 a:hover{text-decoration:underline;color:var(--accent)}
.card p,.bundle>p{margin:.55rem 0 .9rem;font-size:.95rem;color:#354e5f;overflow-wrap:anywhere}
.card .built{font-size:.8rem;color:var(--muted);margin:0 0 1rem}
.statusline{margin-top:auto;gap:5px 12px;flex-wrap:wrap}
.statusline span,.page-kind{font-size:.76rem;font-weight:600;color:#385c68}
.statusline span+span:before{content:"·";margin-right:10px}
.links{flex-wrap:wrap;gap:3px 14px;border-top:1px solid var(--edge);padding-top:9px;margin-top:11px;align-items:baseline}
.links a,.more summary{padding:5px 0;font-size:.85rem;font-weight:550}
.links a{overflow-wrap:anywhere}
.more summary{color:#6e4128}
.more[open]{flex-basis:100%;order:9}
.card .more p{font-size:.88rem;margin:.35rem 0}
.shelf>summary,.antigravity-fold>summary{font-weight:600;min-height:44px;padding:10px 0;color:var(--accent)}
.antigravity-fold>summary{font-size:1.25rem}
.shelf ul,.bundle ul{list-style:none;padding:0}
.row{border-top:1px solid var(--edge);padding:19px 0}
.bundle .row:last-child{padding-bottom:0}
.bundle .row p{margin:.4rem 0}
.bundles{columns:2;column-gap:20px}
.bundles .bundle{break-inside:avoid;margin-bottom:20px}
.bundles:has(.bundle:not([hidden]):only-child){columns:1}
.card:target,.bundle:target{outline:3px solid #d8814c;outline-offset:3px}
.compact :is(.flagships,.spotlights,.fours,.grid,.shelf ul){display:block;margin:0}
.compact .bundles{columns:1}
.compact .cover{display:none}
.compact :is(.pic,.plain,.row){border:none;border-top:1px solid var(--edge);border-radius:0;padding:18px 0;display:block;background:none}
.compact .body{display:block;padding:0}
.compact .card h3{font-size:1.49rem}
.compact .card p{margin:.4rem 0}
.compact .card .built{display:none}
.compact .statusline{margin-top:9px}
.compact .links{padding:0;margin:3px 0 0;border:none}
.compact .more .built{display:block}
.foot{margin:1.5rem 0 4rem;border-top:1px solid var(--edge);padding-top:1.3rem;color:var(--muted);font-size:.88rem}
.foot p{max-width:86ch;margin:.4rem 0 1rem;line-height:1.8}
#to-filters{position:fixed;right:18px;bottom:max(18px,env(safe-area-inset-bottom));z-index:2;padding:10px 17px;border-radius:30px;text-decoration:none;color:white;background:#0b253f;box-shadow:0 3px 15px #071d3b28;font-weight:550;font-size:.86rem}
@media(max-width:1030px){
  #listing{grid-template-columns:1fr;gap:24px}
  aside{position:static;display:flex;align-items:center;gap:20px;flex-wrap:wrap;max-height:none}
  .ready .section-jumps{display:none}
  .ready #jump-picker{display:block;width:max-content;max-width:100%}
  .trails{margin:0;padding:0}
  .tools{margin-bottom:18px}
  .intro-area:before{right:-75px}
}
@media(max-width:760px){
  .signature img{width:28px;height:28px}
  .site-nav{gap:17px;height:61px}
  .site-nav a{font-size:.84rem}
  .site-nav a:nth-child(3){display:none}
  .site-nav .signature{font-size:20px;gap:7px}
  .intro-area:before{display:none}
  .intro-area{padding:30px 0}
  h1{font-size:clamp(2.2rem,9vw,3.6rem);line-height:1.08;text-wrap:balance}
  .lede{max-width:none;font-size:.94rem;margin-top:9px}
  .filters{grid-template-columns:1fr 1fr;gap:10px;margin-top:20px}
  .query{grid-column:1/-1}
  .filters button{align-self:end}
  select,input{font-size:1rem}
  .tools{padding:12px 0;margin-bottom:15px}
  #layout button{padding:8px 11px;min-height:39px}
  .tools #result{font-size:.8rem}
  .bundles{columns:1}
  .shelf ul{grid-template-columns:1fr}
  .section-jumps a,.links a,.more summary{padding-block:10px}
  .trails{font-size:.8rem}
}
@media(max-width:620px){
  .flagships,.spotlights,.grid,.fours{grid-template-columns:1fr}
  .site-nav a:nth-child(2){display:none}
  aside{gap:12px}
  .ready #jump-picker{width:100%}
  .trails{padding:4px}
  #listing{gap:26px}
  .intro{font-size:.92rem;margin-bottom:14px}
  .foot{padding-bottom:35px}
}
@media(max-width:385px){#layout svg{display:none}.site-nav .signature{font-size:18px}.site-nav{gap:8px}.site-nav a{font-size:.76rem}}
@media(prefers-reduced-motion:reduce){.cover img{transition:none}}
@media print{.filters,.tools,aside,#to-filters,.site-nav{display:none}#listing{display:block}.mast{background:none}.mast,.lede{color:#111}.card{break-inside:avoid}}
`

const js = String.raw`(() => {
  const $ = s => document.querySelector(s), all = s => [...document.querySelectorAll(s)];
  const form = $('#filters'), search = $('#search'), family = $('#family'), availability = $('#availability'), kind = $('#kind');
  const controls = {q:search, family, availability, kind};
  const cards = all('.card'), boxes = all('.bundle,.flagships,.spotlights,.fours,.grid,.group');
  const shelves = all('.shelf,.antigravity-fold'), jumps = all('.section-jumps a'), list = $('#listing');
  const status = $('#result'), views = all('[data-view]'), picker = $('#jump-picker');
  const norm = s => String(s || '').toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'').replace(/[^\p{L}\p{N}]+/gu,' ').trim();
  const text = new Map(cards.map(c => [c,norm([c.dataset.search, c.dataset.key, c.textContent,
    c.closest('.bundle')?.querySelector('h3').textContent].join(' '))]));
  const target = a => document.getElementById(a.hash.slice(1));
  const options = jumps.map(a => {
    const o = new Option(a.textContent,a.hash);
    picker.add(o);
    return o;
  });
  const mode = () => list.classList.contains('compact') ? 'list' : 'gallery';
  function view(value){
    list.classList.toggle('compact',value==='list');
    for(const b of views) b.setAttribute('aria-pressed',String(b.dataset.view===mode()));
  }
  function read(){
    const params = new URLSearchParams(location.search);
    for(const [key,el] of Object.entries(controls)){
      const v=params.get(key)||'';
      el.value=el===search||[...el.options].some(o=>o.value===v)?v:'';
    }
    view(params.get('view'));
  }
  function save(keepHash){
    const url = new URL(location.href);
    for(const [key,el] of Object.entries(controls)){
      const v=el.value.trim();
      if(v) url.searchParams.set(key,v); else url.searchParams.delete(key);
    }
    if(mode()==='list') url.searchParams.set('view','list'); else url.searchParams.delete('view');
    if(!keepHash)url.hash='';
    try{ history.replaceState(history.state,'',url) }catch{}
  }
  let previous = null;
  const beforeFilter = new Map();
  function apply(sync=true){
    const terms=norm(search.value).split(' ').filter(Boolean);
    const on=!!(terms.length||family.value||availability.value||kind.value);
    let n=0;
    for(const c of cards){
      const ok=terms.every(t=>text.get(c).includes(t)) &&
        (!family.value||c.dataset.family===family.value) &&
        (!availability.value||c.dataset.status===availability.value) &&
        (!kind.value||c.dataset.kind===kind.value);
      c.hidden=!ok;
      if(ok)n++;
    }
    const empty=b=>!b.querySelector('.card:not([hidden])');
    for(const b of boxes)b.hidden=empty(b);
    for(const d of shelves){
      d.hidden=empty(d);
      if(on && !previous)beforeFilter.set(d,d.open);
      if(on && !d.hidden)d.open=true;
      if(!on && previous)d.open=beforeFilter.get(d);
    }
    previous=on;
    list.hidden=n===0;
    jumps.forEach((a,i)=>{
      const dest=target(a), hidden=!dest||!!dest.closest('[hidden]');
      a.hidden=hidden;
      options[i].hidden=options[i].disabled=hidden;
    });
    form.classList.toggle('quiet',!on);
    $('#clear').disabled=!on && !search.value;
    $('#no-results').hidden=n>0;
    $('#layout').hidden=n===0;
    status.textContent=on?n+' of '+cards.length+' entries match':cards.length+' entries';
    if(sync)save(false);
    highlight();
  }
  function reveal(){
    const moved={"project-ev-atlas":"evs","project-genes-encoding-brain-proteins":"cognition","page-mnp-atlas":"microplastics","page-mnp-microscopy-gallery":"microplastics","page-mnp-quality":"microplastics","page-mnp-physiological-function":"microplastics","page-mnp-validation-lab":"microplastics","page-chemical-bias-atlas":"chemistry","page-exotic-chemistry":"chemistry","page-spiroligomers":"chemistry","page-mitochondrial-atlas":"mitochondria","page-mitochondrial-complexity":"mitochondria","page-mitochondrial-molecular-map":"mitochondria","page-dendrite-spine-atlas":"cognition","page-collective-physics":"discovery","page-open-endedness":"discovery","group-microplastics-evidence":"microplastics","group-chemistry-and-surroundings":"chemistry","group-molecular-architecture":"chemistry"};const destination=moved[location.hash.slice(1)];if(destination){location.replace("research-reviews.html#"+destination);return}
    let el;
    try{ el=document.getElementById(decodeURIComponent(location.hash.slice(1))) }catch{}
    if(!el)return;
    if(el.closest('[hidden]') && list.contains(el)){
      for(const c of Object.values(controls)) c.value='';
      apply(false);save(true);
    }
    const fold=el.closest('details')||el.querySelector(':scope > details.shelf,:scope > details.antigravity-fold');
    if(fold)fold.open=true;
    if(el.matches('.card')) {
      const evidence=el.querySelector('details.more');
      if(evidence)evidence.open=true;
    }
    el.scrollIntoView({block:'start'});
  }
  let frame=0;
  function highlight(){
    frame=0;
    $('#to-filters').hidden=form.getBoundingClientRect().bottom>0||list.hidden;
    let active, top=-Infinity;
    for(const a of jumps){
      if(a.hidden)continue;
      const dest=target(a), box=dest.getBoundingClientRect();
      if(!active)active=a;
      if(box.top<Math.min(180,innerHeight*.26) && box.top>top && (!dest.matches('.bundle')||box.bottom>100)){
        active=a;top=box.top;
      }
    }
    for(const a of jumps){
      if(a===active)a.setAttribute('aria-current','location'); else a.removeAttribute('aria-current');
    }
  }
  form.addEventListener('input',()=>apply());
  form.addEventListener('submit',e=>{e.preventDefault();apply()});
  form.addEventListener('reset',()=>setTimeout(()=>{apply();search.focus()},0));
  picker.addEventListener('change',()=>{
    const hash=picker.value;
    picker.value='';
    if(hash===location.hash)reveal();else if(hash)location.hash=hash;
  });
  views.forEach(b=>b.addEventListener('click',()=>{view(b.dataset.view);save(false);highlight()}));
  document.addEventListener('keydown',e=>{
    if(e.key!=='/'||e.metaKey||e.altKey||e.ctrlKey||e.target.closest('input,textarea,select,[contenteditable]'))return;
    e.preventDefault();search.focus();search.select();
  });
  addEventListener('hashchange',reveal);
  addEventListener('popstate',()=>{read();apply(false);reveal()});
  addEventListener('scroll',()=>{if(!frame)frame=requestAnimationFrame(highlight)},{passive:true});
  addEventListener('resize',highlight);
  read();apply(false);reveal();
  document.documentElement.classList.add('ready');
})();
`

const html = `<!doctype html>
<!-- Written by tools/project-index.mjs from project-index.json. Change the JSON and run it again; edits made here are lost. -->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(TITLE)}</title><meta name="description" content="${esc(DESC)}"><link rel="icon" href="favicon.svg">
<style>
${css}
</style>
<meta property="og:type" content="website">
<meta property="og:title" content="${esc(TITLE)}">
<meta property="og:description" content="${esc(DESC)}">
<meta property="og:url" content="${SITE}project-index.html">
<meta property="og:image" content="${SITE}img/project-index-preview.jpg">
<meta property="og:image:alt" content="Glowing protists drifting in ProtistAquarium">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="${esc(TITLE)}">
<meta name="twitter:description" content="${esc(DESC)}">
<meta name="twitter:image" content="${SITE}img/project-index-preview.jpg">
<link rel="canonical" href="${SITE}project-index.html">
<script type="application/ld+json">${JSON.stringify(ld).replace(/</g, '\\u003c')}</script>
</head>
<body>
<header class="mast">
  <div class="frame">
    <nav aria-label="Site" class="site-nav">
      <a class="signature" href="./"><img src="favicon.svg" alt="" width="34" height="34">Alex K. Chen</a>
      <a href="./#library">Library</a><a href="research-reviews.html">Research reviews &amp; writing</a>
      <a href="guided-experiments.html">Guided experiments</a>
      <a href="research-navigator.html">Research navigator ↗</a>
    </nav>
    <div class="intro-area">
      <h1>Scientific project index</h1>
      <p><a href="research-reviews.html">Research reviews and source-linked writing are now in a separate index.</a></p><p class="lede">${N} projects and ${pages} illustrated pages, from microscopic life to planetary climates.</p>
    </div>
  </div>
</header>
<main class="frame">
<form class="filters quiet" id="filters" role="search" autocomplete="off">
  <label class="query"><span>Find a project</span><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/></svg><input id="search" type="search" placeholder="Search projects and pages"></label>
  <label><span>Subject</span><select id="family"><option value="">All subjects</option>${data.families.map(f => `<option value="${f.id}">${esc(f.name)}</option>`).join('')}</select></label>
  <label><span>Where it opens</span><select id="availability"><option value="">Anywhere</option><option value="Page reachable">In the browser</option><option value="Repository only">Code only</option><option value="External / not checked">On another site</option></select></label>
  <label><span>Resource type</span><select id="kind"><option value="">All types</option>${kinds.map(k=>`<option value="${esc(k)}">${esc(k)}</option>`).join('')}</select></label>
  <button id="clear" type="reset">Clear</button>
</form>
<div class="tools">
  <span id="result" role="status" aria-live="polite"></span>
  <div role="group" id="layout" aria-label="Display entries">
    <button type="button" data-view="gallery" aria-pressed="true" aria-controls="listing"><svg aria-hidden="true" viewBox="0 0 16 16" fill="currentColor"><path d="M1 1h6v6H1zM9 1h6v6H9zM1 9h6v6H1zM9 9h6v6H9z"/></svg>Gallery</button>
    <button type="button" data-view="list" aria-pressed="false" aria-controls="listing"><svg aria-hidden="true" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2"><path d="M1 3h14M1 8h14M1 13h14"/></svg>List</button>
  </div>
</div>
<div id="no-results" hidden><h2>No matching entries</h2><p>Try a broader term or remove a filter.</p><button form="filters" type="reset">Show everything</button></div>
<noscript><p>Search needs JavaScript. Every project is listed below.</p></noscript>
<div id="listing">
  <aside>
    <nav class="section-jumps" aria-label="Browse sections">
      <strong>In this index</strong>
      <a href="#featured">Featured projects</a>
      <a href="#molecular">Molecules &amp; chemistry</a>
      <a href="#neural">Brain &amp; cells</a>
      <a href="#systems">Math &amp; systems</a>
      <a href="#atlases">Atlases &amp; notebooks</a>

      <a href="#antigravity">Antigravity experiments</a>
      <a href="#hackathons">Hackathons</a>
      <a href="#more">Games</a>
    </nav>
    <select id="jump-picker" aria-label="Jump to section"><option value="">Jump to section</option></select>
    <a href="research-workflows.html" class="trails">Research workflows →</a>
  </aside>
  <div class="sections">
<section class="group" id="featured"><h2>Featured projects</h2><p class="intro">Open a project to try it, or expand Evidence to see what supports it.</p><div class="flagships">
${tier('flagship').map((p, i) => picture(p, 'flagship', i < 2)).join('\n')}
</div><div class="spotlights">
${tier('spotlight').map(p => picture(p, 'spotlight')).join('\n')}
</div></section>
${data.families.map(family).join('\n')}
<section class="group" id="atlases"><h2>Interactive atlases and notebooks</h2><p class="intro">Model and visualization pages by topic; literature reviews are listed under Interests and Overview.</p><div class="bundles">${atlases.map(atlasGroup).join('\n')}</div></section>
<section class="group" id="antigravity"><details class="antigravity-fold"><summary><strong>Antigravity experiments</strong> · ${tier('antigravity').length} exploratory builds</summary><p class="intro">Aging, rejuvenation, noise and evolving patterns.</p><div class="fours">${tier('antigravity').map(antigravity).join('\n')}</div></details></section>
<section class="group" id="hackathons"><h2>Hackathon builds</h2><p class="intro">Prototypes made in a weekend, for brains and bodies.</p><div class="grid">${tier('hackathon').map(plain).join('')}</div></section>
<section class="group" id="more"><h2>Games and flights</h2><p class="intro">Playful experiments, still rough in places.</p>${fold(`Browse games and flights`, tier('game'))}</section>
</div></div>
<a id="to-filters" href="#filters" hidden>↑ Filters</a>
<footer class="foot"><p>Featured projects reflect build history and editorial choices. Inclusion does not establish scientific validity. Check each project’s evidence before interpreting model results. No personal genome data appears here.</p><p><a href="guided-experiments.html">Research Fieldbook</a> · <a href="research-connections.html">See how the projects connect</a> · <a href="research-connections.html#research-notebooks">Notebooks</a> · <a href="research-evidence.html">Compare the evidence</a> · <a href="visualizations.html">Visualizations by other people</a> · <a href="project-index.json">This list as data</a> · <a href="./#machine">Machine room</a></p><details><summary>Exploratory AI-generated archive (not vetted)</summary><p><a href="scientific-reasoning-atlas.html">Scientific Reasoning Atlas</a> · entirely AI-generated; not reviewed by Alex K. Chen.</p></details></footer>
</main>
<script>
${js}
</script></body></html>
`
writeFileSync(at('project-index.html'), html)
console.log(`${N} projects: ${['flagship', 'spotlight', 'selected', 'antigravity', 'hackathon', 'game'].map(t => tier(t).length + ' ' + t).join(', ')}`)
