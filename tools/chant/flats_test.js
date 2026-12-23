// flats_test.js [BASE] [--all]: js/flats.js on every score of data/chant/op and gabc (tools/chant/FLATS.md).
// 1. no pitch may change; 2. every B of every drawn line, read by the Order's rule (a drawn flat holds to the end of the drawn line
// or to a drawn natural), must be the B that is played, at three widths. Needs a server of the repo at BASE.
const fs = require('fs'), path = require('path'), {chromium} = require('playwright');
const BASE = process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : 'http://127.0.0.1:8791', R = path.join(__dirname, '../..');
const only = (process.argv.find(a => a.startsWith('--only=')) || '').slice(7).split(',').filter(Boolean);
(async () => {
  const L = []; for (const d of ['data/chant/op', 'gabc']) for (const f of fs.readdirSync(path.join(R, d))) if (f.endsWith('.gabc') && (!only.length || only.includes(f.slice(0, -5)))) { const s = fs.readFileSync(path.join(R, d, f), 'utf8'); if (/\([^()]*[a-m][xy]/.test(s)) L.push([d + '/' + f, s]); }
  const b = await chromium.launch(), p = await b.newPage(); await p.goto(BASE + '/about.html'); await p.setContent('<div id=x></div>');
  await p.addScriptTag({content: fs.readFileSync(path.join(R, 'js/exsurge.min.js'), 'utf8')}); await p.addScriptTag({content: fs.readFileSync(path.join(R, 'js/flats.js'), 'utf8')});
  const res = {n: 0, soft: 0, left: [], pitch: [], read: [], err: []};
  for (let i = 0; i < L.length; i += 40) {
    const r = await p.evaluate(async (L) => {
      const X = window.exsurge, F = X.Gabc.opFlats, out = {n: 0, soft: 0, left: [], pitch: [], read: [], err: []};
      const body = s => { const i = s.lastIndexOf('%%'); return i < 0 ? s : s.slice(i + 2); };
      const ctx = () => { const c = new X.ChantContext(X.TextMeasuringStrategy && X.TextMeasuringStrategy.Canvas); try { c.setFont("'Times New Roman'", 16); } catch (e) {} return c; };
      const notes = m => { const o = []; m.forEach(x => (x.notations || []).forEach(n => (n.notes || []).forEach(k => o.push(k.pitch ? k.pitch.toInt() : null)))); return o; };
      for (const [f, s] of L) {
        out.n++; const src = body(s), sf = F.soft(src);
        try {
          const c0 = ctx(), c1 = ctx(), a = notes(F.plain.call(X.Gabc, c0, src)), M = X.Gabc.createMappingsFromSource(c1, src), z = notes(M);
          if (JSON.stringify(a) !== JSON.stringify(z)) out.pitch.push([f, a.length, z.length, a.findIndex((q, i) => q !== z[i])]);
          if (sf === src) { out.left.push(f); continue; }
          out.soft++;
          for (const w of [330, 520, 720]) {
            const c = ctx(), sc = new X.ChantScore(c, X.Gabc.createMappingsFromSource(c, src), true); c.width = w; sc.performLayout(c); sc.layoutChantLines(c, w);
            sc.lines.forEach((ln, li) => {
              const key = c => { const o = {}; if (c && c.defaultAccidental) o[c.defaultAccidental.staffPosition] = 'x'; return o; }; let st = key(ln.startingClef); const S = ln.notationsStartIndex;
              for (let i = S; i < S + ln.numNotationsOnLine; i++) {
                const n = sc.notations[i]; if (!n) continue;
                if (n.isClef) { st = key(n); continue; }
                if (n.isAccidental) { if (!n.hidden) st[n.staffPosition] = n.accidentalType === X.AccidentalType.Flat ? 'x' : 'y'; continue; }
                (n.notes || []).forEach(k => { const t = k.pitch && k.pitch.step, S2 = X.Step; if (t !== S2.Ti && t !== S2.Te) return; const want = t === S2.Te ? 'x' : 'y'; if ((st[k.staffPosition] || 'y') !== want) out.read.push([f, w, li, i, want]); });
              }
            });
          }
        } catch (e) { out.err.push([f, String(e).slice(0, 120)]); }
      }
      return out;
    }, L.slice(i, i + 40));
    for (const k in res) if (Array.isArray(res[k])) res[k].push(...r[k]); else res[k] += r[k];
  }
  console.log('scores with signs', res.n, '| drawn by the line', res.soft, '| left as they are (some B open, or no flat)', res.left.length);
  console.log('pitch changed', res.pitch.length, JSON.stringify(res.pitch.slice(0, 6))); console.log('wrongly read', res.read.length, 'in', new Set(res.read.map(x => x[0])).size, JSON.stringify(res.read.slice(0, 6))); console.log('errors', res.err.length, JSON.stringify(res.err.slice(0, 4)));
  if (process.argv.includes('--all')) console.log(res.left.join('\n'));
  await b.close(); process.exit(res.pitch.length || res.read.length || res.err.length ? 1 : 0);
})();
