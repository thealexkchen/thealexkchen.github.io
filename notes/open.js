/* Every note has a small page of its own in this folder, so that a shared link shows the note's title and the search engines can find it.
The page holds no note text. This file puts the whole site in its place, and the site then opens the note named in the address. */
(async () => {
  const d = document, root = location.pathname.replace(/(notes\/)?[^/]*$/, '')
  try {
    const r = await fetch(root); if (!r.ok) throw Error(r.status)
    let h = await r.text(); if (!h.includes('id="app"')) throw Error('not the site')
    /* not before this small page has finished: replaced any earlier, the site's own code would never start */
    if (d.readyState !== 'complete') await new Promise((f) => addEventListener('load', f))
    await new Promise((f) => setTimeout(f))
    const first = d.querySelector('.first')
    if (first) {
      for (const [k, tag] of [['title', '<title>[^]*?</title>'], ['link[rel=canonical]', '<link rel="canonical"[^>]*>'], ['meta[name=description]', '<meta name="description"[^>]*>'],
        ...['type', 'title', 'description', 'url'].map((k) => [`meta[property="og:${k}"]`, `<meta property="og:${k}"[^>]*>`])]) { const mine = d.querySelector(k); if (mine) h = h.replace(new RegExp(tag), () => mine.outerHTML) }
      h = h.replace(/<section class="boot">[^]*?<\/section>/, () => '<link rel="stylesheet" href="notes/note.css" />' + first.outerHTML)
    }
    d.open(); d.write(h); d.close()
    /* if a browser won't start it this way, go in by the front door instead */
    setTimeout(() => { if (!document.querySelector('.app')) location.replace(root + '#read/' + location.pathname.slice(root.length).replace(/^notes\/|\.html$/g, '')) }, 1e4)
  } catch (e) { console.warn('note page:', e); d.documentElement.style.visibility = ''; d.documentElement.classList.add('plain') }
})()
