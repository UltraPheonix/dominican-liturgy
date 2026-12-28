// node tools/check/pages_cover.js [port]: the pages that open under a painting (js/shell.js OPCover; js/rites.js cover): on nine sizes of screen, light and dark,
// the painting is there and loaded, what stands on it stands inside it and not on one another, nothing pushes the page sideways, and the cover
// begins at the top on a phone. A fault planted on purpose must be found (the last line).
const {chromium} = require('playwright');
const PORT = process.argv[2] || 8791, U = ['rites.html', 'rites.html#blessings', 'shelves.html', 'library.html', 'rubrics.html', 'breviary-rubrics.html', 'caeremoniale.html', 'psalms.html', 'prayers.html', 'meditation.html', 'processions.html', 'about.html', 'status.html', 'ordo.html'];
const S = [[320, 640], [360, 740], [390, 844], [430, 932], [600, 960], [768, 1024], [1024, 768], [1300, 850], [1720, 1000]];
const look = () => {
  const bad = [], c = document.querySelector('.cov, .rt-cov'); if (!c) return ['no cover'];
  const r = e => e.getBoundingClientRect(), C = r(c), im = c.querySelector('img'), W = innerWidth;
  if (!im || !im.complete || !im.naturalWidth) bad.push('picture not loaded');
  if (document.documentElement.scrollWidth > W + 1) bad.push('page wider than the screen: ' + document.documentElement.scrollWidth);
  if (W < 768 && Math.abs(C.top + scrollY) > 1) bad.push('cover begins at ' + Math.round(C.top + scrollY));
  if (W < 768 && (C.left > 1 || C.right < W - 1)) bad.push('cover not from edge to edge');
  const L = [...c.querySelectorAll('h1, .lib-nav, .lib-sub, .cov-s, .lbx-lede, .od-sub, .pl-pill .who-pill, .rt-actb')].concat([...document.querySelectorAll('.lbx-is-home .lbx-q')]).filter(e => r(e).height > 0);
  L.forEach(e => { const q = r(e); if (q.top < C.top - 1 || q.bottom > C.bottom + 1 || q.left < C.left - 1 || (q.right > C.right + 1 && !/lib-nav/.test(e.className))) bad.push('outside the cover: ' + (e.className || e.tagName)); });
  L.forEach((e, i) => L.forEach((f, j) => { if (j <= i || e.contains(f) || f.contains(e)) return; const a = r(e), b = r(f); if (Math.min(a.right, b.right) - Math.max(a.left, b.left) > 2 && Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 2) bad.push((e.className || e.tagName) + ' over ' + (f.className || f.tagName)); }));
  const n = c.querySelector('.lib-nav'), cur = n && n.querySelector('[aria-current="page"]'); if (cur) { const q = r(cur); if (q.left < -1 || q.right > W + 1) bad.push('the open book is out of sight in the row'); }
  if (document.querySelector('.inner > .lib-nav')) bad.push('row of books not on the cover');
  return bad;
};
(async () => {
  const b = await chromium.launch(); let n = 0, f = 0, planted = 0;
  for (const [w, h] of S) for (const th of w === 390 || w === 1300 ? ['light', 'dark'] : ['light']) {
    const c = await b.newContext({viewport: {width: w, height: h}, isMobile: w < 768, hasTouch: w < 768, colorScheme: th});
    await c.addInitScript(() => { try { localStorage.setItem('seenNew', '2026-12-21'); for (const k of ['placeAsked', 'rtTip', 'tourDone', 'welDone', 'swipeTip']) localStorage.setItem(k, '1'); sessionStorage.setItem('fbAsked', '1'); } catch (e) {} });
    for (const u of U) {
      const p = await c.newPage(), er = []; p.on('pageerror', e => er.push(e.message)); await p.goto('http://127.0.0.1:' + PORT + '/' + u); await p.waitForTimeout(1500);
      const bad = (await p.evaluate(look)).concat(er); n++; if (bad.length) { f++; console.log(w, th, u, [...new Set(bad)].join(' | ')); }
      if (w === 390 && u === 'about.html') { await p.evaluate(() => { document.querySelector('.cov h1').style.transform = 'translateY(80px)'; }); if ((await p.evaluate(look)).length) planted++; }
      await p.close();
    }
    await c.close();
  }
  console.log('views', n, 'with faults', f, '; planted faults found', planted, 'of 2'); await b.close();
})();
