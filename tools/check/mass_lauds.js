// node tools/check/mass_lauds.js [FROMYEAR TOYEAR]
// The commemorations of the Mass (js/mrank.js) beside the Memoriae of Lauds (js/orank.js), day by day: "tot Orationes dicuntur, quot
// memoriae in Laudibus dictae fuerint, et eodem ordine" (Missal 1939, Rubr. X, p. 51; VIII, p. 51). Prints what stands in one and not
// in the other, and every day whose order differs. Expected: only the vigils (their Homily is left out, not their Mass: Brev. 1924, § XXXVII.2),
// and the Sunday that cannot be resumed, which the Breviary (p. 384: a day of the week before Septuagesima) and the Missal (p. 39: "prima
// vacante die" after the octave of the Epiphany) put on different days. Our Lady, the Cross and the ferias are not compared. 25 Dec 2026.
const path = require('path'), fs = require('fs'), W = path.join(__dirname, '../..'); global.window = global;
require(W + '/data/kalendar39.js');
const D = (new Function(fs.readFileSync(W + '/data/masses.js', 'utf8').replace('var DOMINICAN', 'var X') + ';return X'))();
const mk = require(W + '/js/mrank.js'), M = mk(global.KAL39, D.masses, {}), O = require(W + '/js/orank.js')(global.KAL39, mk);
const a = +(process.argv[2] || 2026), b = +(process.argv[3] || 2036), n = t => (t || '').toLowerCase().replace('infra octavam: ', '').replace('octava ', '').replace(/[^a-zà-ÿ]+/g, ' ').trim();
const A = {}, B = {}, ord = []; let days = 0;
for (let t = new Date(a, 0, 1); t <= new Date(b, 11, 31); t = new Date(t.getFullYear(), t.getMonth(), t.getDate() + 1)) {
  const d = t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0'), o = O.day(t), L = o.laudes.memoriae, C = M.day(t).commems || []; days++;
  const same = (x, y) => (x.key && x.key === y.key) || n(x.title) === n(y.title);
  C.forEach(c => { if (c.kind === 'bvm' || c.kind === 'feria' || c.anticipated || c.resumedSunday || c.key === 'Adv4') return; if (!L.some(l => same(c, l))) (A[[c.kind, c.title, c.privateOnly ? 'private' : 'every Mass'].join(' | ')] = A[[c.kind, c.title, c.privateOnly ? 'private' : 'every Mass'].join(' | ')] || []).push(d); });
  L.forEach(l => { if (/^(bvm|feria|cruce)$/.test(l.kind) || /Cruce|B\. Mari/.test(l.title)) return; if (!C.some(c => same(c, l))) (B[l.title] = B[l.title] || []).push(d); });
  const s = L.map(l => C.findIndex(c => same(c, l))).filter(i => i >= 0); if (s.some((x, i) => i && x < s[i - 1])) ord.push(d + ' Lauds: ' + L.map(l => l.title).join('; ') + ' | Mass: ' + C.map(c => c.title).join('; '));
}
const show = X => Object.keys(X).forEach(k => console.log('  ' + X[k].length + ' x ' + k + ': ' + X[k].slice(0, 4).join(' ')));
console.log(days + ' days, ' + a + '-' + b); console.log('Mass, not Lauds:'); show(A); console.log('Lauds, not Mass:'); show(B); console.log('another order: ' + ord.length); ord.forEach(x => console.log('  ' + x));
