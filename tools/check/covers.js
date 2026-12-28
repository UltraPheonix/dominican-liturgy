// covers.js [port]: the covers of Mass, Office and Holy Week (25 Dec 2026): on many days and widths nothing on a cover lies on anything else,
// nothing is cut, the page does not run off sideways, and no script fails. Prints the faults and the number of views looked at.
const {chromium} = require('playwright'); const P = process.argv[2] || 8791;
const D = ['2026-12-25', '2026-12-26', '2026-12-29', '2027-01-06', '2027-01-07', '2027-02-02', '2027-02-10', '2027-02-14', '2027-03-19', '2027-03-28', '2027-04-29', '2027-05-06', '2027-05-16', '2027-05-27', '2027-06-04', '2027-06-24', '2027-06-29', '2027-07-22', '2027-08-04', '2027-08-15', '2027-09-14', '2027-10-07', '2027-10-31', '2027-11-01', '2027-11-02', '2027-11-08', '2027-12-08', '2027-12-17'];
const V = [];
D.forEach(d => { V.push(['index.html#&d=' + d]); V.push(['office.html#Laudes&d=' + d]); });
['Quad6', 'Quad6h', 'Quad6f', 'Quad6s', 'Pasc0'].forEach(k => V.push(['holyweek.html#' + k]));
['emergency.html', 'rubrics.html', 'breviary-rubrics.html', 'caeremoniale.html', 'prayers.html', 'meditation.html', 'psalms.html', 'processions.html', 'shelves.html', 'library.html', 'ordo.html', 'settings.html', 'about.html', 'status.html', 'holyweek-set.html', 'rites.html', 'today.html'].forEach(u => V.push([u]));
(async () => {
  const b = await chromium.launch(); let n = 0, bad = 0;
  for (const [W, H] of [[360, 740], [390, 844], [768, 1024], [1000, 700], [1300, 850], [1680, 1000]]) {
    const c = await b.newContext({viewport: {width: W, height: H}, serviceWorkers: 'block', isMobile: W < 768, hasTouch: W < 1000});
    await c.addInitScript(() => { try { localStorage.setItem('seenNew', '2026-12-21'); for (const k of ['placeAsked', 'rtTip', 'tourDone', 'welDone', 'swipeTip']) localStorage.setItem(k, '1'); sessionStorage.setItem('fbAsked', '1'); } catch (e) {} });
    let k = 0; const run = async () => {
      const p = await c.newPage(); let er = []; p.on('pageerror', e => er.push(e.message));
      while (k < V.length) {
        const u = V[k++][0]; er = [];
        await p.goto('about:blank'); await p.goto('http://127.0.0.1:' + P + '/' + u); await p.waitForTimeout(1500);
        const r = await p.evaluate(() => {
          const out = [], W = innerWidth, vis = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && +s.opacity > 0; };
          if (document.documentElement.scrollWidth > W + 1) out.push('page wider than the screen: ' + document.documentElement.scrollWidth);
          const own = e => { const x = document.createRange(); x.selectNodeContents(e); return x.getBoundingClientRect(); };
          const L = ['.daybar .day-step', '.daybar .day-d', '.daybar .hw-dlab', '.daybar .day-meta', '.daybar .tm-chip', '#mhead h1', '#mhead .en', '#mhead .ph-kick', '#mhead .rubric-line', '#mhead .mtab', '#mhead .o-hint', '#mhead + .who .who-pill', '.hws-promo', '#jump', '.ph-ohero .ph-on', '.ph-ohero .ph-ola', '.ph-ohero .ph-odt', '.ph-ohero .ph-odr', '.ph-ohero .ph-oc', '#hours', '.ph-bcov h1', '.ph-bcov-k', '.ph-bcov .who-pill', '.em-hd h2', '.em-who'];
          const E = []; L.forEach(q => document.querySelectorAll(q).forEach(e => { if (vis(e)) { const r = /h1|\.en|kick|rubric|ph-on|ph-ola|od[tr]/.test(q) ? own(e) : e.getBoundingClientRect(); E.push([q, r, (e.textContent || '').trim().slice(0, 30)]); } }));
          for (let i = 0; i < E.length; i++) for (let j = i + 1; j < E.length; j++) {
            const a = E[i][1], b = E[j][1], w = Math.min(a.right, b.right) - Math.max(a.left, b.left), h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
            if (w > 2 && h > 3) out.push(E[i][0] + ' [' + E[i][2] + '] on ' + E[j][0] + ' [' + E[j][2] + '] ' + Math.round(w) + 'x' + Math.round(h));
          }
          const cov = document.querySelector('body.ph-index #mhead, body.ph-holyweek #mhead > .mass-head, body.ph-office .ph-ohero, .ph-bcov');
          if (cov && vis(cov)) { const R = cov.getBoundingClientRect(); cov.querySelectorAll('h1, .en, p, .who-pill').forEach(e => { if (!vis(e)) return; const r = own(e); if (r.width && (r.top < R.top - 1 || r.bottom > R.bottom + 1 || r.right > R.right + 1)) out.push('outside the cover: ' + (e.textContent || '').trim().slice(0, 40)); }); }
          return out;
        });
        n++; if (u[0] === 'i' || u[0] === 'o') { const s = await p.evaluate(() => (document.querySelector('.daybar .day-d') || {}).textContent || ''); const D8 = /(\d{4})-(\d\d)-(\d\d)/.exec(u); if (D8 && !new RegExp('\\b' + +D8[3] + ' ').test(s)) r.push('another day is shown: ' + s); }
        er.forEach(e => r.push('script: ' + e)); if (r.length) { bad++; console.log(W, u, r.slice(0, 4).join(' | ')); }
      }
      await p.close();
    };
    await Promise.all([run(), run(), run()]); await c.close();
  }
  console.log('views', n, 'with faults', bad); await b.close();
})();
