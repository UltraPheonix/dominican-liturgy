// Writes tools/proc/gabc/*.gabc for the texts of proc_book1.py (TONES) for which the Processionarium O.P. (1913) prints no
// notes: versicles, prayers and the Gospels of the All Souls stations, set to the book's own tones. The rules are those of
// gen_tones.js (versicles pp. 395-396, prayers pp. 407-408) and, for the Gospels, js/mtones.js gospelProc (pp. 424-426).
// The inflexions fall where the book marks them: † the flexa, a colon the metrum. Run: node tools/proc/gen_book1.js
const fs = require('fs'), path = require('path');
global.window = global;
const ROOT = path.resolve(__dirname, '..', '..');
const P = require(ROOT + '/js/psalm.js'); global.OPPsalm = global.OPPsalm || P;
require(ROOT + '/js/mtones.js');
const TONES = JSON.parse(require('child_process').execFileSync('python3', ['-c',
  'import sys, json; sys.path.insert(0, sys.argv[1]); import proc_data, proc_book1 as b; print(json.dumps(b.TONES))', __dirname], {env: Object.assign({}, process.env, {PROC_NOCHECK: '1'})}).toString());
// words the book prints without their accent (openings in capitals, æ): the accent is given here for the tone only
const ACC = {Exaudi: 'Exáudi', Gratiam: 'Grátiam', Veneranda: 'Veneránda', quæsumus: 'quǽsumus', sæcula: 'sǽcula', animabus: 'animábus', Animabus: 'Animábus'};
function syl(text) {
  const w = text.replace(/\s*†/g, '').trim().split(/\s+/), a = w.map(x => x.replace(/[A-Za-zÀ-ÿæœǽ]+/, m => ACC[m] || m));
  const s = P.analyse(a.join(' ')); let k = 0; const all = w.join('');
  if (s.map(x => x.t).join('').length !== all.length) { console.error('SYLLABLES', text); process.exit(1); }
  s.forEach(x => { x.t = all.substr(k, x.t.length); k += x.t.length; });
  return s;
}
const lastAcc = s => { let a = -1; s.forEach((x, i) => { if (x.acc) a = i; }); return a < 0 ? Math.max(0, s.length - 2) : a; };
const render = (s, n) => s.map((x, i) => x.t + '(' + n[i] + ')' + (x.last ? ' ' : '')).join('').trim();
const recto = t => { const s = syl(t); return render(s, s.map(() => 'h')); };
const flex = t => { const s = syl(t), A = lastAcc(s); return render(s, s.map((x, i) => i > A ? 'f' : 'h')); };
function metrum(t) {
  const s = syl(t), A = lastAcc(s); let k = 2;
  if (A >= 4 && !s[A - 3].acc && s[A - 4].acc && s[A - 4].word === s[A - 3].word && s[A - 3].word === s[A - 2].word) k = 3;
  return render(s, s.map((x, i) => i >= A ? 'h' : (i === A - 1 ? 'f' : (i >= A - k ? 'g' : 'h'))));
}
const DV = 'Dó(h)mi(h)nus(h) vo(h)bís(h)cum.(f) (::)', ECST = 'Et(g) cum(g) spí(g)ri(g)tu(g) tu(g)o.(h) (::)', AMEN = '<sp>R/</sp>. A(g)men.(h) (::)';
function vr(t) {
  t = t.trim();
  if (t === 'Dóminus vobíscum.') return DV;
  if (t === 'Et cum spíritu tuo.') return ECST;
  const m = /^(.*),\s*(allelúia\.?)$/.exec(t);
  return m ? recto(m[1] + ',') + ' (,) ' + flex(m[2]) + ' (::)' : flex(t) + ' (::)';
}
const versicles = t => t.split(/(?=[℣℟]\.)/).filter(x => x.trim()).map(x => '<sp>' + (x[0] === '℣' ? 'V' : 'R') + '/</sp>. ' + vr(x.slice(2))).join(' ');
function prayer(t) {
  const had = /^Orémus/.test(t), amen = / ℟\. Amen\.$/.test(t); t = t.replace(/ ℟\. Amen\.$/, '').replace(/^Orémus\. (Oratio\. )?/, '');
  const parts = t.match(/[^†:]+[†:]?/g).map(x => x.trim()).filter(x => x);
  return (had ? 'O(h)ré(h)mus.(f) (::) ' : '') + parts.map((x, i) => /†$/.test(x) ? flex(x) + ' (:)' : /:$/.test(x) ? metrum(x) + (i === parts.length - 1 && !amen ? ' (::)' : ' (:)') : flex(x) + ' (::)').join(' ') + (amen ? ' ' + AMEN : '');
}
const VT = 'Versicle: Art. II § IV 3° (pp. 395-396, "Subscripto modo dicantur Versiculi ... in Processionibus"): tenor h, the syllables after the last accent fall to f, before a closing alleluia the short stroke printed in the example Dícite in natiónibus, allelúia (p. 396). F clef on the 3rd line as printed.';
const OT = 'Prayer: Art. III § III (pp. 407-408, "Modus cantandi Orationes ad Horas, et quotiescumque aliquae aliae Orationes quae non sunt de corpore Officii et Missae cantandae fuerint"): Orémus h h f, tenor h, at the flexa (†) the syllables after the last accent fall to f, at the metrum (colon) the two syllables before the last accent (three if the third ends a dactyl, p. 405) on g, the last of them on f, the accent and the rest on h, R. Amen g h (p. 401). The inflexions fall where this page marks them.';
const ET = 'Gospel: Art. III § VI (pp. 424-426), by js/mtones.js gospelProc, as the Gospels on the Mass page.';
const EVN = {'Joánnem': 'Joannes', 'Matthæum': 'Matthæus', 'Lucam': 'Lucas', 'Marcum': 'Marcus'};
// the end of a Gospel (p. 418, 6°, and p. 426 "Fines Evangeliorum"): two parts, parted by a short pause: the first with RE between its last two accents and RE-FA on the last,
// the second with MI before its last accent. In these eight Gospels the pause is the only semicolon, in the last sentence.
const FIN = global.OPMassTones._proc.finalE;
function gospelEnd(g, text) {
  const i = text.lastIndexOf(';');
  if (i < 0 || text.split(';').length !== 2) { console.error('GOSPEL END', text.slice(-60)); process.exit(1); }
  if (text.slice(i + 1).trim().split(/\s+/).length <= 4) return g;   // (js/mtones.js does this by itself since 23 Dec 2026)
  const w = text.slice(i + 1).trim().split(/\s+/), p1 = FIN(text.slice(0, i).match(/[^.:?!]*$/)[0].trim() + '; pax').split(' (,) ')[0];
  const pre = w.slice(0, -3).map(x => render(syl(x), syl(x).map(() => 'h'))).join(' '), p2 = (pre ? pre + ' ' : '') + FIN('Pax pax; ' + w.slice(-3).join(' ')).split(' (,) ')[1];
  const a = g.lastIndexOf(' (;) '), b = Math.max(g.lastIndexOf(' (;) ', a - 1), g.lastIndexOf(' (:) ', a - 1));
  return g.slice(0, b + 5) + p1 + ' (,) ' + p2 + ' (::)';
}
let n = 0;
for (const [k, [name, part, pages, text]] of Object.entries(TONES)) {
  let g, com;
  if (/^EV /.test(text)) {
    const m = /^EV (\S+) \| ([\s\S]*)$/.exec(text);
    if (!EVN[m[1]]) { console.error('EVANGELIST', m[1]); process.exit(1); }
    g = gospelEnd(global.OPMassTones.gospelProc(m[2], {book: EVN[m[1]], dv: true}), m[2]).replace(/^\(f3\) /, '<sp>V/</sp>. ').replace('Io(h)án', 'Jo(h)án'); com = ET;
  } else if (/^Orémus|^Deus, cujus/.test(text)) { g = prayer(text); com = OT; }
  else {
    const [a, b] = text.split(' || '), [v, tp] = a.split(' TP ');
    g = versicles(v) + (tp ? ' <i>T. P.</i>(::) ' + versicles(tp) : '') + (b ? ' ' + versicles(b) : ''); g = g.replace(/ \(::\) <i>T\. P\./, ' <i>T. P.'); com = VT;
  }
  fs.writeFileSync(path.join(__dirname, 'gabc', k + '.gabc'), `name:${name.replace(/;/g, ',')};\noffice-part:${part};\nmode:;\nbook:Processionarium O.P. (Cormier), 1913, ${pages.replace(/;/g, ',')};\ncommentary:${com.replace(/;/g, ',')};\ntranscriber:the tone of the Processionarium O.P. 1913 applied to this text for this site (the book prints no melody with this text);\n%%\n(f3) ${g.replace(/ǽ/g, 'æ')}\n`);
  n++;
}
console.log(n, 'files');
