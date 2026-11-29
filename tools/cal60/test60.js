// Compare js/mrank60.js with the printed Ordos, day by day (2018-2027): the Office of the day and its Memoriae.
// usage: node tools/cal60/test60.js [year] [--all]   (prints the days that differ and a count)
global.window = {};
const fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '..', '..');
eval(fs.readFileSync(path.join(ROOT, 'data/masses.js'), 'utf8').replace(/^var DOMINICAN/m, 'window.DOMINICAN'));
eval(fs.readFileSync(path.join(ROOT, 'data/kalendar60.js'), 'utf8'));
const R60 = require(path.join(ROOT, 'js/mrank60.js'));
const prov = process.argv.indexOf('--usa') >= 0 ? 'SFAS' : 'SFAS';   // the Ordos are those of the Province of the Holy Name
const E = R60(window.KAL60, window.DOMINICAN.masses, {province: 'US-SN'});
const STOP = new Set('susonis suso prudentianae pudentianae in et de memoria sancti sanctae ss s b bb virg virginis mariae beatae ep e c d m mm v vv p op o abb conf martyrum martyris sociorum soc sfas cl classis pro ord iii ii iv i ap apostoli apostolorum ev evangelistae vid presb doct dominica domini feria'.split(' '));
function fold(s) { return s.replace(/æ/g, 'ae').replace(/Æ/g, 'AE').replace(/œ/g, 'oe').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }
function tok(s) { return new Set((fold(s.replace(/\(.*?\)|\[|\]|\bin SFAS\b/g, ' ')).match(/[a-z]{3,}/g) || []).filter(w => !STOP.has(w)).map(w => w.slice(0, 5))); }
function same(a, b) { const A = tok(a), B = tok(b); if (!A.size || !B.size) return false; let n = 0; A.forEach(x => { if (B.has(x)) n++; }); return n >= Math.min(2, A.size, B.size); }
const years = process.argv.slice(2).filter(x => /^\d{4}$/.test(x)).map(Number);
let bad = 0, total = 0, badMem = 0;
for (const y of (years.length ? years : [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026, 2027])) {
  for (let d = new Date(y, 0, 1); d.getFullYear() === y; d.setDate(d.getDate() + 1)) {
    const r = E.day(d); if (!r.ordo) continue; total++;
    const o = r.ordo, ot = o.title.replace(/^\[|\]$/g, '');
    // the Office: the title printed, against ours (feria and Sunday titles are compared by kind)
    let off = r.office.kind === 'bvmSat' ? 'B. Mariae Virg. in Sabbato' : r.office.title;
    const oferia = /^(Feria|FERIA|Missa|Litani)/.test(ot) && !/CINERUM|IV QUATUOR|VI QUATUOR|Temporum|HEBDOMAD/i.test(ot), oursFeria = r.office.kind === 'temporal' && r.temporal.kind === 'feria' && r.temporal.cls !== 'I' && !/Quatuor/.test(off);
    let okOff = same(ot, off) || (oferia && oursFeria) || (/Sabbato/.test(ot) && r.office.kind === 'bvmSat') ||
      (/^(Dominica|DOMINICA)/.test(ot) && r.temporal.kind === 'sunday' && r.office.kind === 'temporal') ||
      (/DIES|SABBATUM|PENTECOSTES|VIGILIA|Vigilia/.test(ot) && r.office.kind !== 'feast' && r.office.kind !== 'bvmSat');
    // the Memoriae: printed vs ours (said ones only)
    const om = o.memoriae.filter(m => !/^\[?\s*Anniversarium/.test(m) && !/si non sit|si est memoria|non cele|Litani/.test(m)).map(m => m.replace(/^\[?\s*(Memoria|Mem\.)\s*/, ''));
    const um = r.commems.filter(c => !c.privateOnly && c.kind !== 'litany').map(c => c.title);
    const missing = om.filter(m => !um.some(u => same(m, u) || (/feri/i.test(m) && /Feria|Sabbatum|Dies/.test(u)) || (/Dominic/i.test(m) && /Dominica/.test(u)) || (/Vigili/i.test(m) && /Vigilia/.test(u)) || (/Litani/i.test(m))));
    const extra = um.filter(u => !om.some(m => same(m, u) || (/feri/i.test(m) && /Feria|Sabbatum|Dies/.test(u)) || (/Dominic/i.test(m) && /Dominica/.test(u)) || (/Vigili/i.test(m) && /Vigilia/.test(u))));
    if (!okOff) bad++;
    if (missing.length || extra.length) badMem++;
    if (!okOff || missing.length || extra.length || process.argv.includes('--all'))
      console.log(r.date, okOff ? '   ' : 'OFF', '| Ordo:', ot.slice(0, 60), '| ours:', off.slice(0, 50), '(' + r.office.cls + ')',
        missing.length ? '| missing: ' + missing.join('; ').slice(0, 90) : '', extra.length ? '| extra: ' + extra.join('; ').slice(0, 90) : '');
  }
}
console.log('days', total, 'office differs', bad, 'memoriae differ', badMem);
