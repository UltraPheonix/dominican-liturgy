// English reading chant (beta): load the tone code in node, run every reading, and compare the Latin with a reference
// copy of js/mtones.js.  usage: node tools/check/en_chant_run.js [OLD_MTONES] [--show KEY]
const fs = require('fs'), vm = require('vm');
function load(files) {
  const ctx = {console}; ctx.self = ctx; ctx.window = ctx; ctx.globalThis = ctx; vm.createContext(ctx);
  for (const f of files) vm.runInContext(fs.readFileSync(f, 'utf8'), ctx, {filename: f});
  return ctx;
}
const base = ['js/psalm.js'], data = ['data/en_stress.js', 'js/entone.js', 'data/readings33.js'];
const NEW = load(base.concat(['js/mtones.js'], data));
const R = vm.runInContext('READINGS33', NEW);
const rub = t => (t || '').replace(/⟦([^⟧]*)⟧\s*/g, '');
const args = process.argv.slice(2);
let latinSame = 0, latinDiff = 0, enOk = 0, enFail = [], n = 0;
if (args[0] && !args[0].startsWith('--')) {
  const OLD = load(base.concat([args[0]], data));
  for (const k in R) for (const r of R[k]) {
    if (!/^(Epistle|Gospel|Lesson)$/.test(r.type) || !r.la) continue;
    const g = r.type === 'Gospel';
    const a = OLD.OPMassTones.readingProc(rub(r.la), g), b = NEW.OPMassTones.readingProc(rub(r.la), g);
    a === b ? latinSame++ : (latinDiff++, latinDiff < 4 && console.log('LATIN DIFF', k));
  }
  console.log('Latin unchanged:', latinSame, 'changed:', latinDiff);
}
for (const k in R) for (const r of R[k]) {
  if (!/^(Epistle|Gospel|Lesson)$/.test(r.type) || !r.en) continue;
  n++;
  try {
    const g = NEW.OPMassTones.readingProcEn(rub(r.en), r.type === 'Gospel');
    if (!/\(::\)\s*$/.test(g) || /\(\)/.test(g) || /undefined/.test(g)) throw new Error('bad gabc');
    enOk++;
  } catch (e) { enFail.push(k + ' ' + r.type + ': ' + e.message); }
}
console.log('English readings:', n, 'ok:', enOk, 'failed:', enFail.length); enFail.slice(0, 10).forEach(x => console.log('  ' + x));
const si = args.indexOf('--show');
if (si >= 0) { const k = args[si + 1]; for (const r of R[k]) { if (!r.en) continue; console.log('\n==', k, r.type, r.ref);
  if (r.type !== 'Gospel' && r.title_en) console.log(NEW.OPMassTones.epistleTitleProcEn(r.title_en));
  console.log(NEW.OPMassTones.readingProcEn(rub(r.en), r.type === 'Gospel')); } }
