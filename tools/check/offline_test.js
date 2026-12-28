/* "Use it offline" as a person uses it: node tools/check/offline_test.js 2w|all [quick]
   Opens the site from this folder, chooses the setting, waits until all is kept, then the server is stopped and every page and a number of
   days are opened with no connection: nothing may be missing. */
const {chromium} = require('playwright'), {spawn} = require('child_process'), path = require('path'), R = path.resolve(__dirname, '..', '..');
const level = process.argv[2] || '2w', port = 8797, base = 'http://127.0.0.1:' + port + '/';
(async () => {
  const srv = spawn('python3', ['-m', 'http.server', String(port), '--bind', '127.0.0.1'], {cwd: R, stdio: 'ignore'}); await new Promise(r => setTimeout(r, 900));
  const b = await chromium.launch(), c = await b.newContext({viewport: {width: 390, height: 844}, isMobile: true, hasTouch: true});
  await c.addInitScript(() => { if (location.protocol === 'about:') return; for (const [k, v] of [['seenNew', '2026-12-21'], ['tourDone', '1'], ['welDone', '1'], ['placeAsked', '1'], ['rtTip', '1'], ['officeChant', '1']]) localStorage.setItem(k, v); sessionStorage.setItem('fbAsked', '1'); });
  const p = await c.newPage(); let bad = [], errs = [];
  p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto(base + 'settings.html'); await p.waitForFunction(() => navigator.serviceWorker.controller, null, {timeout: 60000});
  await p.waitForSelector('.off-seg button'); await p.waitForTimeout(800);
  const t = Date.now(); await p.click('.off-seg button[data-l="' + level + '"]');
  if (process.env.SHOT) { await p.waitForTimeout(900); await (await p.$('.off-card')).screenshot({path: process.env.SHOT + '1.png'}); }
  await p.waitForFunction(() => localStorage.getItem('offlineV'), null, {timeout: 400000});
  console.log('kept', level, 'in', Math.round((Date.now() - t) / 1000), 's:', await p.evaluate(async () => { const e = await navigator.storage.estimate(), c = await caches.open('propria-files'); return (await c.keys()).length + ' files, ' + Math.round(e.usage / 1e6) + ' MB on the device; ' + document.querySelector('.app-note').textContent; }));
  if (process.env.SHOT) await (await p.$('.off-card')).screenshot({path: process.env.SHOT + '2.png'});
  srv.kill('SIGKILL'); await new Promise(r => setTimeout(r, 600));
  p.on('requestfailed', r => { if (r.url().startsWith(base)) bad.push(r.url().slice(base.length)); });      // (what is new is asked of the network alone)
  p.on('response', r => { if (r.status() >= 400) bad.push(r.status() + ' ' + r.url().slice(base.length)); });
  const day = n => { const x = new Date(); x.setDate(x.getDate() + n); return x.toISOString().slice(0, 10); }, U = ['', 'today.html', 'index.html', 'office.html', 'rites.html', 'rites.html#anointing', 'rites.html#blessings', 'processions.html', 'prayers.html', 'meditation.html', 'holyweek.html', 'shelves.html', 'library.html', 'psalms.html', 'rubrics.html', 'caeremoniale.html', 'breviary-rubrics.html', 'ordo.html', 'propers.html', 'about.html', 'emergency.html', 'settings.html', 'status.html'];
  const N = level === 'all' ? [2, 9, 40, 100, 170, 260, 330] : [1, 3, 6, 10, 14];
  for (const n of N) { U.push('index.html#d=' + day(n)); for (const h of ['Matutinum', 'Vespera']) U.push('office.html?r=1954#' + h + '&d=' + day(n), 'office.html?r=1909#' + h + '&d=' + day(n)); }
  if (level === 'all') U.push('booklet.html', 'holyweek-set.html');
  let n = 0;
  for (const u of U) {
    bad = []; errs = []; const m = /\?r=(\d+)/.exec(u); if (m) await p.evaluate(r => localStorage.setItem('officeRite', r), m[1]).catch(() => {});
    await p.goto('about:blank'); await p.goto(base + u.replace(/\?r=\d+/, ''), {waitUntil: 'load', timeout: 60000}).catch(e => errs.push(e.message.slice(0, 100))); await p.waitForTimeout(/office|index/.test(u) ? 2600 : 1500);
    const s = await p.evaluate(() => ({t: document.title, n: document.body.innerText.length, m: (document.body.innerText.match(/could not be loaded|could not load|not available/i) || [''])[0], sv: document.querySelectorAll('svg.Exsurge, svg.exsurge, .chant svg, .o-chant svg').length}));
    const B = [...new Set(bad)].filter(x => x !== 'data/whatsnew.json'); if (B.length || errs.length || s.m || s.n < 200) { n++; console.log('MISSING', u, s.n, s.m, B.slice(0, 6).join(' '), errs.slice(0, 2).join(' | ')); }
  }
  console.log(U.length, 'pages without a connection,', n, 'with something missing'); await b.close(); process.exit(n ? 1 : 0);
})();
