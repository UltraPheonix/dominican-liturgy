// Set a Passion of the 1939 Missal (tools/hw39/<name>_parts.txt, checked against the Missal word for word) to the
// Dominican Passion tones (tools/passion/tones.js, Processionarium O.P. 1913, pp. 435-440), one gabc per paragraph
// of the parts file (gabc/op-passio-<code>-NN.gabc), so that build.py puts each above its text.
//   node tools/passion/gen_passion.js lucas|marcus|joannes|passio [--write] [--spans]
// The rules are written out, with their pages, in tools/passion/TONES.md ("How the generator applies the tones").
//   1. The whole Passion is one stream: a sentence that a paragraph of the Missal cuts in two is sung through (no
//      cadence and no bar at the paragraph's end); the member is cut between the two gabc files at the word.
//   2. Voices: C = Chronista, ✠ = Christus, S = all other speakers (Synagoga). Sentences end at . ? ! ; members at : ;
//      (the Missal's pointing).
//   3. A member of 16 syllables or more is divided at the comma nearest its middle, each part 6 syllables or more
//      (p. 435 "Fit mediatio in mediis sententiis (nisi in brevioribus)"; the printed mediations at a comma, pp. 437,
//      439, 440; the threshold after Fr Smith's practice, see TONES.md); a part of 32 or more is divided again. A
//      question of the crowd takes the flexio at a comma instead (p. 439), each part 6 syllables or more.
//   4. Cadences by what follows: Chronista: inside a sentence the mediation; at a sentence end the final; at his turn's
//      end the cadence before Christ / before the turba / before a clamor (the next words begin Crucifige or Tolle,
//      p. 436) / the end cadence (the death, a loud cry of Christ "voce magna", and the last words before the
//      Lamentation-tone ending: "vel finitur Passio", p. 436-437, printed "Contra sepúlcrum" = Mt 27:61).
//      Christus: the full incipit at each sentence (Q2), mediation inside, final or question at the end.
//      Synagoga: mediation inside, final or question at the end; the book's fixed settings wherever the text is one.
//   5. The ending from the Missal's large initial (Mt "ALTERA", Mk "ET cum jam sero", Lk "ET ecce", Jn "POST hæc") is in
//      the Lamentation tone: Matthew's as printed (p. 440, T.lamentation) with Mt 27:63-65 in the normal tones (Q7);
//      the others ADAPTED (T.lamTone), marked so.
// The rubric "Hic pausatur aliquantulum, et genuflectitur." and the red asterisk are not sung. Nothing is invented: a
// shape the book does not print stops the run (tones.js throws "UNPRINTED").
'use strict';
const fs = require('fs'), path = require('path');
const T = require('./tones.js');
const ROOT = path.resolve(__dirname, '..', '..');
const CODE = {passio: 'mt', marcus: 'mc', lucas: 'lc', joannes: 'jo', passio59: 'mt59', marcus59: 'mc59', lucas59: 'lc59'};   // ...59: the shorter Passions of the restored Holy Week (tools/hw39/mk59.py)
const TITLE = {passio: 'Matthæum', marcus: 'Marcum', lucas: 'Lucam', joannes: 'Joánnem', passio59: 'Matthæum', marcus59: 'Marcum', lucas59: 'Lucam'};
const SPLIT = 16, RESPLIT = 32, MINPART = 6;

const name = process.argv[2], write = process.argv.includes('--write'), showSpans = process.argv.includes('--spans');
if (!CODE[name]) { console.error('usage: gen_passion.js passio|marcus|lucas|joannes [--write] [--spans]'); process.exit(1); }
const paras = fs.readFileSync(path.join(ROOT, 'tools/hw39', name + '_parts.txt'), 'utf8').trim().split(/\n\n+/);

// ---- the text as one stream of words; "¶" marks a paragraph break, "§" the start of the Lamentation-tone ending
function cleanWords(t) {
  // the Missal's parentheses are sung with a pause before and after (Joseph, 2 Dec evening): "|" = a divisio minima after
  // the syllable before it (tones.js syls); "^" (build.py's large-initial mark) and the red asterisk are not sung
  return t.replace(/Hic pausatur[^.]*\./g, ' ').replace(/\*/g, ' ').replace(/\(/g, ' | ').replace(/\)/g, ' | ').replace(/\^/g, '')
    .replace(/\s+([:;?.!,])/g, '$1').split(/\s+/).filter(Boolean);
}
let words = [];
// the gabc files: one per paragraph (NN); the Missal's rubric "Hic pausatur aliquantulum, et genuflectitur." cuts its
// paragraph in two (NN and NN-b), so that the page can print the rubric in red at its place, between the two chants
const vids = [];
const RUBRIC = /\{?Hic pausatur aliquantulum, et genuflectitur\.\}?/;
paras.forEach((p, k) => {
  const nn = 'op-passio-' + CODE[name] + '-' + String(k + 1).padStart(2, '0');
  p.split(RUBRIC).forEach((piece, j) => {
    if (k || j) words.push('¶');
    vids.push(j ? nn + '-b' : nn);
    cleanWords(piece).forEach(w => {
      // the large initial of the Lamentation-tone ending (an all-capital first word after the first paragraph)
      if (k && /^[A-ZÆ]{2,}$/.test(w) && !words.includes('§')) words.push('§');
      words.push(/^[A-ZÆ]{2,}$/.test(w) ? w[0] + w.slice(1).toLowerCase() : w);
    });
  });
});
if (/^[A-ZÆ]/.test(words[0])) words[0] = words[0][0] + words[0].slice(1).toLowerCase();
// Matthew's ending (p. 440): the printed Lamentation "Altera … dicéntes:" and "Illi autem … custódibus.", between them
// Mt 27:63-65 in the normal tones (Joseph, Q7): the chief priests and Pilate (S), the Chronista "Ait illis Pilátus:"
if (name === 'passio') {
  const at = (w, from) => words.indexOf(w, from || 0);
  const d = at('dicéntes:', at('§')), ait = at('Ait', d), hab = at('Habétis', ait), illi = at('Illi', hab);
  if (d < 0 || ait < 0 || hab < 0 || illi < 0) throw new Error('Matthew ending not found');
  words.splice(illi, 0, '§');
  words.splice(hab, 0, 'S'); words.splice(ait, 0, 'C'); words.splice(d + 1, 0, 'S');
}

// ---- turns: [{v, words}] ; 'L' = the Lamentation-tone ending
// a voice letter switches the voice (and leaves the Lamentation); "§" begins the Lamentation; a paragraph mark goes
// with the next word, so that it is counted where the next paragraph's first word is placed
const turns = [];
let v = 'C', inLam = false, pend = [];
words.forEach(w => {
  if (w === 'C' || w === 'S' || w === '✠') { v = w === '✠' ? 'X' : w; inLam = false; return; }
  if (w === '§') { inLam = true; return; }
  if (w === '¶') { pend.push(w); return; }
  const voice = inLam ? 'L' : v;
  if (!turns.length || turns[turns.length - 1].v !== voice) turns.push({v: voice, words: []});
  turns[turns.length - 1].words.push(...pend, w); pend = [];
});
const turnList = turns;

const nsyl = ws => T.syls(ws.filter(w => w !== '¶').join(' ')).length;
// sentences (. ? !) and members (: ;) of a word list
function sentences(ws) {
  const out = []; let cur = [], mem = [];
  ws.forEach(w => {
    mem.push(w);
    if (/[:;]$/.test(w)) { cur.push(mem); mem = []; }
    else if (/[.?!]$/.test(w)) { cur.push(mem); out.push(cur); cur = []; mem = []; }
  });
  if (mem.length) cur.push(mem);
  if (cur.length) out.push(cur);
  return out.map(s => s.filter(m => m.some(w => w !== '¶'))).filter(s => s.length);
}
// rule 3: divide a long member at the comma nearest its middle
function divide(m, min, resplit) {
  const n = nsyl(m);
  if (n < min) return [m];
  let best = -1, bestD = 1e9;
  m.forEach((w, i) => {
    if (!/,$/.test(w) || i === m.length - 1) return;
    const a = nsyl(m.slice(0, i + 1)), b = n - a;
    if (a < MINPART || b < MINPART) return;
    // "juxta sensum verborum" (p. 409): a comma inside a list ("sine sácculo, et pera, et calceaméntis,") is passed
    // over for one that ends the list: a comma followed by et / aut / vel / nec / ac counts 4 syllables farther from
    // the middle (p. 440 takes "Parascéven," before "sacerdótum, et"; p. 437's only comma "fiet, et" is still taken)
    const d = Math.abs(a - n / 2) + (/^(et|aut|vel|nec|ac|atque)$/i.test(m[i + 1] || '') ? 4 : 0);
    if (d < bestD) { bestD = d; best = i; }
  });
  if (best < 0) return [m];
  const A = m.slice(0, best + 1), B = m.slice(best + 1);
  return [].concat(divide(A, resplit, resplit), divide(B, resplit, resplit));
}

const out = vids.map(() => []), errors = [], spans = [];
let para = 0;
const lamPrinted = name === 'passio';
turnList.forEach((turn, ti) => {
  const next = turnList[ti + 1];
  const ss = sentences(turn.words);
  const lamNext = next && next.v === 'L';
  ss.forEach((ms0, si) => {
    const lastSentence = si === ss.length - 1;
    // a whole sentence the book sets as one piece (Crucifíge, Eli, Consummátum est …)
    const whole = ms0.flat().filter(w => w !== '¶').join(' ');
    const fx = turn.v !== 'L' && T.fixed(whole, turn.v);
    let items;
    // the book's "Vel" form, where it prints one (Eli / Deus meus, p. 438; Eloi by Q12): written as a second gabc of the
    // paragraph (op-passio-<code>-NN-vel.gabc), so that the page can switch between the two printed forms
    if (fx) items = [{r: fx, alt: T.fixed(whole, turn.v, {vel: true}), ws: ms0.flat(), bar: lastSentence && (!next || next.v !== turn.v) ? '::' : ':'}];
    else if (turn.v === 'L' && lamPrinted) {   // Matthew: the two printed pieces of p. 440, as they are
      items = ms0.map(m => {
        const text = m.filter(w => w !== '¶').join(' '), r = T.lamentation(/^Altera/.test(text) ? 'altera' : 'illi');
        return {r, ws: m, bar: r.bar};
      });
    } else {
      // the members, long ones divided (rule 3); question of the crowd: flexio at a comma
      const q = /\?$/.test(whole);
      const parts = [];
      ms0.forEach((m, mi) => {
        const isLastM = mi === ms0.length - 1;
        if (turn.v === 'S' && q && isLastM) {
          const d = divide(m, 2 * MINPART, 1e9);   // any comma "in medio sententiae", both parts 6+ syllables
          d.forEach((p, pi) => parts.push({ws: p, kind: pi < d.length - 1 ? 'flexio' : 'end', missal: pi === d.length - 1}));
        } else {
          const d = divide(m, SPLIT, RESPLIT);
          d.forEach((p, pi) => parts.push({ws: p, kind: pi < d.length - 1 ? 'comma' : 'end', missal: pi === d.length - 1}));
        }
      });
      items = parts.map((p, pi) => {
        const lastMember = pi === parts.length - 1;
        const text = p.ws.filter(w => w !== '¶').join(' ').replace(/^(\|\s*)+|(\s*\|)+$/g, '');
        let cad, opts = {};
        if (turn.v === 'L') {
          const end = lastMember && lastSentence && !next;
          cad = end ? 'last' : (p.kind === 'comma' ? 'med' : 'full');
          opts.intone = true;
        } else if (turn.v === 'C') {
          if (!lastMember) cad = 'med';
          else if (/exspirávit|emísit spíritum|trádidit spíritum/.test(text)) cad = 'end';
          else if (lastSentence && lamNext) cad = 'end';
          else if (lastSentence && !next) cad = 'end';
          else if (lastSentence && next.v === 'X') cad = /voce magna/.test(whole) ? 'end' : 'christ';
          else if (lastSentence && next.v === 'S') cad = /^\W*(crucifig|tolle)/i.test(next.words.join(' ').normalize('NFD').replace(/[̀-ͯ]/g, '')) ? 'clamor' : 'turba';
          else cad = 'final';
        } else {
          cad = p.kind === 'flexio' ? 'flexio' : !lastMember ? 'med' : /\?$/.test(text) ? 'interr' : 'final';
          if (turn.v === 'X') opts.incipit = pi === 0;
        }
        const bar = !lastMember ? ';' : lastSentence && (!next || next.v !== turn.v) ? '::' : ':';
        let r;
        try {
          r = turn.v === 'L' ? T.lamTone(text, cad, opts) : T.sing(text, turn.v, cad, opts);
        } catch (e) { errors.push('para ' + (para + 1) + ' ' + turn.v + ' ' + cad + ': "' + text + '": ' + e.message); return {r: null, ws: p.ws}; }
        return {r, ws: p.ws, bar: turn.v === 'L' ? (!lastMember ? (p.kind === 'comma' ? ';' : ':') : (!next ? '::' : ':')) : bar};
      });
    }
    // rule 1: place each item in its paragraph(s); a paragraph break inside an item cuts it at the word
    items.forEach(it => {
      let lead = 0;
      while (it.ws[lead] === '¶') { para++; lead++; }
      const ws = it.ws.slice(lead);
      if (!it.r) return;                       // not set (reported above); its paragraph marks are still counted
      spans.push([para, nsyl(ws), it.r.voice, ws.join(' ')]);
      const nb = ws.filter(w => w === '¶').length;
      if (!nb) { out[para].push(it); return; }
      if (it.r.fixed && !it.r.adapted) {       // a fixed setting is not cut: it stays where it begins
        out[para].push(it); para += nb; return;
      }
      let wi = 0, cur = 0;
      const syl = it.r.syl;
      ws.forEach(w => {
        if (w === '¶') {
          const part = syl.filter(x => x.word >= wi && x.word < wi + cur);
          if (part.length) out[para].push({r: piece(it.r, part), bar: 'none'});
          wi += cur; cur = 0; para++; return;
        }
        if (/[A-Za-zÀ-ÿ]/.test(w)) cur++;
      });
      out[para].push({r: piece(it.r, syl.filter(x => x.word >= wi)), bar: it.bar});
    });
  });
});
function piece(r, part) {
  let g = '';
  part.forEach((x, i) => { const nw = i + 1 < part.length && part[i + 1].word !== x.word; g += x.t + '(' + x.n + ')' + (x.minima && i + 1 < part.length ? ' (,)' : '') + (nw ? ' ' : ''); });
  return Object.assign({}, r, {syl: part, gabc: g.trim()});
}
// the voice letter at each change of voice (and at the head of each paragraph)
out.forEach(list => { let v = null; list.forEach(m => { if (m.r.voice !== v) { m.sign = true; v = m.r.voice; } }); });

if (errors.length) { console.log(errors.length + ' parts not set:'); errors.forEach(e => console.log('  ' + e)); }
if (showSpans) spans.filter(s => s[1] >= 20).sort((a, b) => b[1] - a[1]).forEach(s => console.log('  ' + s[1] + ' ' + s[2] + ' para ' + (s[0] + 1) + ': ' + s[3]));
let n = 0;
out.forEach((list, k) => {
  if (!list.length) return;
  const id = vids[k];
  const adapted = list.some(m => m.r.adapted);
  const g = T.score(list, {name: 'Passio secundum ' + TITLE[name] + ', ' + id.replace(/^op-passio-[a-z]+(59)?-/, ''), 'initial-style': '0',
    commentary: adapted ? 'set to the Dominican Passion tones, Processionarium O.P. 1913, pp. 435-440; the ending in the Lamentation tone of p. 440 ADAPTED to these words (tools/passion/gen_passion.js)'
      : 'set to the Dominican Passion tones, Processionarium O.P. 1913, pp. 435-440 (tools/passion/gen_passion.js)'});
  if (write) fs.writeFileSync(path.join(process.env.PASSION_OUT || path.join(ROOT, 'gabc'), id + '.gabc'), g);
  if (list.some(m => m.alt)) {
    const gv = T.score(list.map(m => m.alt ? Object.assign({}, m, {r: m.alt}) : m), {name: 'Passio secundum ' + TITLE[name] + ', ' + id.replace(/^op-passio-[a-z]+(59)?-/, '') + ' (Vel)', 'initial-style': '0',
      commentary: 'the same paragraph with the second printed form ("Vel", Processionarium O.P. 1913, p. 438) of Eli / Deus meus (Joseph, Q12)'});
    if (write) fs.writeFileSync(path.join(process.env.PASSION_OUT || path.join(ROOT, 'gabc'), id + '-vel.gabc'), gv);
    console.log('  Vel form: ' + id + '-vel');
  }
  n++;
});
// the title, sung by the Chronista (Proc. pp. 435-436 print it: "Pas-si-o Dó-mi-ni nos-tri Je(g)-su(f) Chrí(h)-sti(h)" with
// the mediation, "Se-cún-dum(e) Mat(gxf)-thǽ(gf)-um(ed)" with the final), for the Passions that have a title: the Missal
// (p. 141) has the deacon pronounce "Pássio Dómini" absolutely, without Dóminus vobíscum or Glória tibi; on Good Friday
// the Passion "dicitur sine ullo prorsus titulo" (p. 141, p. 168), so St John has none
const EVANG = {passio: 'Matthǽum', marcus: 'Marcum', lucas: 'Lucam'};
if (EVANG[name]) {
  const id = 'op-passio-' + CODE[name] + '-00';
  const g = T.score([{r: T.chronista('Pássio Dómini nostri Jesu Christi', 'med'), bar: ';'},
    {r: T.chronista('secúndum ' + EVANG[name] + '.', 'final'), bar: '::'}],
    {name: 'Passio secundum ' + TITLE[name] + ', titulus', 'initial-style': '1',
     commentary: 'the title in the Chronista tone, as printed in the Processionarium O.P. 1913, pp. 435-436 (tools/passion/gen_passion.js)'});
  if (write) fs.writeFileSync(path.join(process.env.PASSION_OUT || path.join(ROOT, 'gabc'), id + '.gabc'), g);
}
const empty = out.map((l, k) => l.length ? null : k + 1).filter(Boolean);
console.log(name + ': ' + paras.length + ' paragraphs, ' + n + ' set' + (write ? ' and written' : '') + ', ' + errors.length + ' parts not set' + (empty.length ? ', EMPTY paragraphs: ' + empty.join(' ') : ''));
