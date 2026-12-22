// The picture of each day, worked out once by the site's own calendar (js/app.js ProprOP.dayInfo) and written into js/shell.js (TH_DAYS), so that every page
// shows the same picture on the same day (Joseph, 22 Dec 2026: "The photo which is on the today page and mass page doesn't line up": a page without the
// calendar, or one drawn before the calendar was ready, chose another).
//   cd /tmp/wt-push2; python3 -m http.server 8791 & ; node tools/theme/day_pictures.js http://127.0.0.1:8791 2026-11-01 2028-12-31
// Run it again when RULES in js/shell.js or the calendar changes, and for new years. One letter a day: A = the first rule, B = the second ...
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const [site, from, to] = process.argv.slice(2), F = path.join(__dirname, '../../js/shell.js'); let s = fs.readFileSync(F, 'utf8');
  const i = s.indexOf('    var RULES = ['), j = s.indexOf("'The Mass of the day.']];", i), rules = s.slice(i, j + "'The Mass of the day.']];".length).trim();
  const b = await chromium.launch(), out = {};
  for (const cal of ['1960', '1939']) {
    const p = await b.newPage(); await p.addInitScript(c => { try { localStorage.setItem('calendar', c); localStorage.setItem('whatsnew', '2026-12-21'); } catch (e) {} }, cal === '1939' ? '1939' : '1960');
    await p.goto(site + '/index.html'); await p.waitForFunction(() => window.ProprOP && ProprOP.dayInfo && (ProprOP.dayInfo(new Date(2026, 11, 25)) || {}).en, null, {timeout: 60000}); await p.waitForTimeout(3000);
    out[cal] = await p.evaluate(([rules, from, to]) => {
      const RULES = new Function(rules + ' return RULES;')(); let r = '', d = new Date(+from.slice(0, 4), +from.slice(5, 7) - 1, +from.slice(8)), e = new Date(+to.slice(0, 4), +to.slice(5, 7) - 1, +to.slice(8));
      for (; d <= e; d = new Date(d.getFullYear(), d.getMonth(), d.getDate() + 1)) { const x = ProprOP.dayInfo(d) || {}; let k = 0; for (; k < RULES.length - 1; k++) { try { if (RULES[k][0](d, x)) break; } catch (q) {} } r += String.fromCharCode(65 + k); }
      return r; }, [rules, from, to]);
    await p.close();
  }
  await b.close();
  const line = "    var TH_DAYS = {from: '" + from + "', c1960: '" + out['1960'] + "', c1939: '" + out['1939'] + "'};   // (tools/theme/day_pictures.js)";
  if (/^ {4}var TH_DAYS = .*$/m.test(s)) s = s.replace(/^ {4}var TH_DAYS = .*$/m, () => line); else throw new Error('no TH_DAYS line in js/shell.js');
  fs.writeFileSync(F, s); console.log(out['1960'].length, 'days; 1960 and 1939 differ on', [...out['1960']].filter((c, k) => c !== out['1939'][k]).length);
  console.log('Dec 2026', out['1960'].slice(30, 61), out['1939'].slice(30, 61));
})();
