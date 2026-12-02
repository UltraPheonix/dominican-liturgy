// Set a Passion of the 1939 Missal (tools/hw39/<name>_parts.txt, checked against the Missal word for word) to the
// Dominican Passion tones (tools/passion/tones.js, Processionarium O.P. 1913, pp. 435-440), one gabc per paragraph
// of the parts file (gabc/op-passio-<code>-NN.gabc), so that build.py puts each above its text.
//   node tools/passion/gen_passion.js lucas [--write]
// How the text is divided (C.md, "How to resume", step 4): by voice (C = Chronista, ✠ = Christus, S = Synagoga), then
// into sentences (. ? !) and members (: ;). The cadence of each member is chosen by what follows:
//   Chronista: a member inside a sentence = mediation; the end of a sentence = final; the end of his part = the
//   cadence before Christ, before the turba, before a clamor of the crowd (a text the book sets as a clamor), or the
//   cadence of the death and of the end ("exspirávit", the last words).
//   Christus: the full incipit at the start of each sentence (Joseph, Q2); mediation inside, final or question at the end.
//   Synagoga: mediation inside, final or question at the end; the book's fixed settings wherever the text is one.
// The rubric "Hic pausatur aliquantulum, et genuflectitur." is not sung. Nothing is invented: a shape the book does not
// print stops the run (tones.js throws "UNPRINTED").
'use strict';
const fs = require('fs'), path = require('path');
const T = require('./tones.js');
const ROOT = path.resolve(__dirname, '..', '..');
const CODE = {passio: 'mt', marcus: 'mc', lucas: 'lc', joannes: 'jo'};
const TITLE = {passio: 'Matthæum', marcus: 'Marcum', lucas: 'Lucam', joannes: 'Joánnem'};

const name = process.argv[2], write = process.argv.includes('--write');
if (!CODE[name]) { console.error('usage: gen_passion.js passio|marcus|lucas|joannes [--write]'); process.exit(1); }
const paras = fs.readFileSync(path.join(ROOT, 'tools/hw39', name + '_parts.txt'), 'utf8').trim().split(/\n\n+/);

// the text as sung: capitals of the first word lowered ("IN illo" -> "In illo"), parentheses and the rubric removed
function clean(t) {
  return t.replace(/Hic pausatur[^.]*\./g, ' ').replace(/\*/g, ' ').replace(/[()]/g, '').replace(/^([A-ZÆ])([A-ZÆ]+)\b/, (m, a, b) => a + b.toLowerCase())
    .replace(/\s+:/g, ':').replace(/\s+;/g, ';').replace(/\s+\?/g, '?').replace(/\s+/g, ' ').trim();
}
// a paragraph into turns: [{v: 'C' | 'X' | 'S', text}]
function turns(p, carry) {
  const out = []; let v = carry;
  p.split(/(?:^|\s)(C|✠|S)(?=\s)/).forEach((seg, i) => {
    if (i % 2) { v = seg === '✠' ? 'X' : seg; return; }
    const t = clean(seg); if (t) out.push({v: v, text: t});
  });
  return {list: out, carry: v};
}
// a turn into sentences, each a list of members
function sentences(text) {
  return text.split(/(?<=[.?!])\s+/).filter(Boolean).map(s => s.split(/(?<=[:;])\s+/).filter(Boolean));
}

// ---- the end of the Passion in the Lamentation tone ("4° Finitur Passio cum tono Lamentationis, hoc modo", p. 440).
// The book prints it only for St Matthew's last verses; for the other Passions the same formulas are ADAPTED to the
// words (Joseph, 2 Dec. 2026: the Passion ends in the Lamentation tone), and marked "adapted", for Joseph to check:
//   each member begins f g (Al-te-ra; con-ve-né-runt; Il-li; sig-nán-tes) and recites on h;
//   a half bar (the Missal's ":" inside a sentence) ends as "Pa-ra(i flat) sce(g) vén(h)": the syllable before the last
//   accent on B flat, the accent on g, what follows on h;
//   a sentence ends as "Pi-lá(h-i flat)-tum(g) di(fe)-cén(g)-tes(f)": the pes h-B flat three syllables before the last
//   accent, g, the clivis f-e, the accent on g, then f;
//   the last sentence ends as "lá-pi-dem(h-i) cum(g) cus(fe)-tó(g)-di(g) bus(gh FED fg gf)": B natural (Joseph, Q6), the
//   syllables after the accent on g and the last with the closing melisma.
const LAMENT = {lucas: 'last', marcus: 'last', joannes: 'last'};
function lamentAdapted(text, kind) {
  const s = T.syls(text), n = s.map(() => 'h');
  let A = -1; for (let i = s.length - 1; i >= 0; i--) if (s[i].acc) { A = i; break; }
  if (A < 0) A = Math.max(0, s.length - 2);
  if (kind === 'med') { if (A - 1 >= 0) n[A - 1] = 'ixi'; n[A] = 'g'; }
  else {
    if (A - 3 >= 0) n[A - 3] = kind === 'last' ? 'hi' : 'ixhi';
    if (A - 2 >= 0) n[A - 2] = 'g';
    if (A - 1 >= 0) n[A - 1] = 'fe';
    n[A] = 'g';
    for (let i = A + 1; i < s.length; i++) n[i] = i === s.length - 1 ? (kind === 'last' ? 'ghFED fg gf' : 'f') : 'g';
    if (A === s.length - 1 && kind === 'last') n[A] = 'g ghFED fg gf';
  }
  if (s.length > 4) { n[0] = 'f'; n[1] = 'g'; }
  let g = '';
  s.forEach((x, i) => { const nw = i + 1 < s.length && s[i + 1].word !== x.word; g += x.t + '(' + n[i] + ')' + (nw ? ' ' : ''); });
  return {voice: 'L', clef: 'c4', syl: s.map((x, i) => ({t: x.t, n: n[i], word: x.word})), gabc: g.trim(), adapted: true};
}

const all = [];                     // every turn of the whole Passion, in order, with its paragraph
let carry = 'C';
paras.forEach((p, k) => { const r = turns(p, carry); carry = r.carry; r.list.forEach(t => all.push(Object.assign(t, {para: k}))); });
const isClamor = t => !!T.fixed(t, 'S');
const last = paras.length - 1;

const out = paras.map(() => []), errors = [];
const lamPara = LAMENT[name] === 'last' ? last : -1;
let prevVoice = null;
all.forEach((turn, ti) => {
  const next = all[ti + 1], ss = sentences(turn.text);
  if (turn.para === lamPara) {        // the end, in the Lamentation tone (adapted)
    ss.forEach((ms, si) => ms.forEach((m, mi) => {
      const lastM = mi === ms.length - 1, end = lastM && si === ss.length - 1 && !next;
      out[turn.para].push({r: lamentAdapted(m, end ? 'last' : lastM ? 'final' : 'med'), bar: end ? '::' : lastM ? ':' : ';', sign: false});
    }));
    return;
  }
  const turnEnds = !next || next.v !== turn.v || next.para !== turn.para;   // the voice changes, or the paragraph ends
  const midSentence = !/[.?!]$/.test(turn.text);                             // a paragraph that breaks inside a sentence
  ss.forEach((ms, si) => {
    const lastSentence = si === ss.length - 1;
    // a whole sentence the book sets as one piece (Crucifíge, Eli, Consummátum est …)
    const whole = ms.join(' ');
    const fx = T.fixed(whole, turn.v);
    if (fx) { out[turn.para].push({r: fx, bar: lastSentence && turnEnds ? '::' : ':', sign: false}); return; }
    ms.forEach((m, mi) => {
      const lastMember = mi === ms.length - 1, q = /\?$/.test(m);
      let cad, opts = {};
      if (turn.v === 'C') {
        if (!lastMember) cad = 'med';
        else if (/exspirávit|emísit spíritum|trádidit spíritum/.test(m)) cad = 'end';
        else if (lastSentence && midSentence) cad = 'med';
        else if (lastSentence && (!next && turn.para === last)) cad = 'end';
        else if (lastSentence && next && next.v === 'X') cad = 'christ';
        else if (lastSentence && next && next.v === 'S') cad = isClamor(sentences(next.text)[0].join(' ')) ? 'clamor' : 'turba';
        else cad = 'final';
      } else {
        cad = !lastMember || (lastSentence && midSentence) ? 'med' : q ? 'interr' : 'final';
        if (turn.v === 'X') opts.incipit = mi === 0 && !(si === 0 && turn.cont);
      }
      try {
        const r = T.sing(m, turn.v, cad, opts);
        out[turn.para].push({r: r, bar: !lastMember ? ';' : lastSentence && turnEnds ? '::' : ':', sign: false});
      } catch (e) { errors.push('para ' + (turn.para + 1) + ' ' + turn.v + ' ' + cad + ': "' + m + '": ' + e.message); }
    });
  });
  if (next) next.cont = midSentence && next.v === turn.v;
});
// the voice letter at each change of voice (and at the head of each paragraph)
out.forEach(list => { let v = null; list.forEach(m => { if (m.r.voice !== v) { m.sign = true; v = m.r.voice; } }); });

if (errors.length) { console.log(errors.length + ' parts not set:'); errors.forEach(e => console.log('  ' + e)); }
let n = 0;
out.forEach((list, k) => {
  if (!list.length) return;
  const id = 'op-passio-' + CODE[name] + '-' + String(k + 1).padStart(2, '0');
  const adapted = list.some(m => m.r.adapted);
  const g = T.score(list, {name: 'Passio secundum ' + TITLE[name] + ', ' + (k + 1),
    commentary: adapted ? 'the end of the Passion in the Lamentation tone of the Processionarium O.P. 1913, p. 440, adapted to these words (tools/passion/gen_passion.js)'
      : 'set to the Dominican Passion tones, Processionarium O.P. 1913, pp. 435-440 (tools/passion/gen_passion.js)'});
  if (write) fs.writeFileSync(path.join(ROOT, 'gabc', id + '.gabc'), g);
  n++;
});
console.log(name + ': ' + paras.length + ' paragraphs, ' + n + ' set' + (write ? ' and written' : '') + ', ' + errors.length + ' parts not set');
