// Every day's Mass in both calendars, and every Mass of the site, for tools/theme/art.py:  node tools/theme/days.js http://127.0.0.1:8791 2026-11-01 2030-12-31 OUT.json
const {chromium} = require('playwright'), fs = require('fs');
(async () => {
  const [site, from, to, out] = process.argv.slice(2), b = await chromium.launch(), R = {};
  for (const cal of ['1960', '1939']) {
    const c = await b.newContext({serviceWorkers: 'block'}); await c.addInitScript(c => { try { localStorage.setItem('calendar', c === '1939' ? '1939' : '1960'); localStorage.setItem('seenNew', '2026-12-21'); localStorage.setItem('tourDone', '1'); } catch (e) {} }, cal);
    const p = await c.newPage(); await p.goto(site + '/index.html?m'); await p.waitForFunction(() => window.ProprOP && ProprOP.dayInfo && (ProprOP.dayInfo(new Date(2026, 11, 25)) || {}).en, null, {timeout: 60000}); await p.waitForTimeout(1500);
    R[cal] = await p.evaluate(([from, to]) => { const o = [], f = from.split('-').map(Number), e = to.split('-').map(Number), E = new Date(e[0], e[1] - 1, e[2]);
      for (let d = new Date(f[0], f[1] - 1, f[2]); d <= E; d = new Date(d.getFullYear(), d.getMonth(), d.getDate() + 1)) { const x = ProprOP.dayInfo(d) || {}; o.push([x.key || '', x.la || '', x.en || '']); } return o; }, [from, to]);
    if (cal === '1960') R.masses = await p.evaluate(() => Object.keys(ProprOP.D.masses).map(k => [k, ProprOP.D.masses[k].title || '', ProprOP.D.masses[k].name_en || ProprOP.D.masses[k].en || '']));
    await c.close();
  }
  await b.close(); R.from = from; fs.writeFileSync(out, JSON.stringify(R)); console.log(R['1960'].length, R['1939'].length, R.masses.length);
})();
