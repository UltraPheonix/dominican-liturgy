// Dominican Passion tones: Processionarium O.P. (Cormier) 1913, pp. 435-440, "VII. Modus cantandi Passiones".
// Every rule and note here is read from the book; the readings are written out in tools/passion/TONES.md
// (page by page) and every printed example there is reproduced by tools/passion/test_tones.js.
// Joseph's answers of 27 Nov 2026 (tools/handoff/RULINGS.md, "Passion tones, C.md questions") are applied:
//   Q1 Chronista final on a dactyl: Dó(g) mi(f) num(ed).
//   Q2 Christus: the full incipit (Scitis, p. 437) at every sentence; the alternatives Opus / Jam / Mittens are
//      kept only so that the tests can reproduce the page (opts.incipit = 'opus' | 'jam' | 'mittens').
//   Q3 Chronista B flat in every final and in the cadence before Christ; natural in the mediation.
//   Q4 no mediation when the member has fewer than 6 syllables ("nisi in brevioribus", p. 435); applied to the
//      Chronista and to the turba, whose mediation is "ut ipsa vox textus" (p. 439).
//   Q5 the short stroke inside melismas = divisio minima (written "," inside the note group).
// Where the book prints no example for a shape of text (a dactyl or a final monosyllable in a cadence that is
// printed only with a spondee, a missing penultimate accent, etc.) the engine does NOT invent: it throws an
// Error whose message starts with "UNPRINTED:", naming the page, so the case can be put to Joseph.
//
// Use (node):
//   const T = require('./tones.js');
//   T.chronista(text, cad)        cad: 'recto' | 'med' | 'final' | 'christ' (before Christ) | 'turba' (before the
//                                 turba) | 'clamor' (before a clamor of the crowd) | 'end' (clamor or death of
//                                 Christ, end of the Passion)
//   T.christus(text, cad, opts)   cad: 'recto' | 'med' | 'final' | 'interr'; opts.incipit: true (default; first
//                                 member of a sentence) | false (a member after a mediation)
//   T.turba(text, cad)            cad: 'recto' | 'med' | 'final' | 'interr' | 'flexio' (comma inside a sentence)
//   T.fixed(text, voice, opts)    the "Sententiae variae" (pp. 438-440) and the turba's clamors: a fixed setting
//                                 used whenever that text occurs; null if the text has none. opts.vel: the
//                                 second ("Vel") form of Eli / Deus meus (p. 438).
//   T.lamentation(part)           'altera' | 'illi': the Lamentation-tone ending printed on p. 440
//   T.sing(text, voice, cad, opts) fixed setting if there is one, otherwise the voice's cadence
//   T.score(members, header)      a whole gabc file from member results, with clef changes and bars
// Each member result is {voice, clef, syl: [{t, n, word}], gabc}: n = the gabc notes of the syllable.
'use strict';
global.window = global.window || {};
const P = require('/home/claude/dominican-liturgy/js/psalm.js');

const SRC = 'Processionarium O.P. 1913';
function unprinted(msg) { const e = new Error('UNPRINTED: ' + msg); e.unprinted = true; return e; }

// ------------------------------------------------------------------ syllables and accents
// The word accents of js/psalm.js (acute accent; unmarked two-syllable words on the first; longer unmarked
// words on the antepenult), WITHOUT its psalm-tone rule that moves the accent back from a final monosyllable:
// the Passion tones treat a final monosyllable in their own way (p. 439 "haec", "nos"), or not at all.
// A "|" token in the text is a printed stroke (divisio minima) after the previous syllable (Scitis | quia, p. 437).
const ACUTE = /[áéíóúýǽÁÉÍÓÚÝǼ]/;
function syls(text) {
  const out = [];
  text.trim().split(/\s+/).forEach(w => {
    if (w === '|') { if (out.length) out[out.length - 1].minima = true; return; }
    if (!/[A-Za-zÀ-ÿǼǽ]/.test(w)) return;
    const parts = P.syllabify(w), n = parts.length;
    let acc = -1;
    parts.forEach((p, i) => { if (ACUTE.test(p)) acc = i; });
    if (acc < 0 && n === 2) acc = 0;
    else if (acc < 0 && n >= 3) acc = n - 3;
    const wi = out.length ? out[out.length - 1].word + 1 : 0;
    parts.forEach((p, i) => out.push({t: p, word: wi, acc: i === acc, mono: n === 1, n: null}));
  });
  return out;
}
// last accent: the accent of the last polysyllable, or the final monosyllable itself (flag mono)
function lastAcc(s) {
  const L = s.length;
  if (s[L - 1].mono) return {A: L - 1, mono: true};
  for (let i = L - 1; i >= 0; i--) if (s[i].acc) return {A: i, mono: false};
  return {A: -1, mono: false};
}
function penAcc(s, A) { for (let i = A - 1; i >= 0; i--) if (s[i].acc) return i; return -1; }

function render(s) {
  let g = '';
  s.forEach((x, i) => {
    const nextWord = i + 1 < s.length && s[i + 1].word !== x.word;
    g += x.t + '(' + x.n + ')' + (x.minima ? ' (,)' : '') + (nextWord ? ' ' : '');
  });
  return g.trim();
}
function result(voice, clef, s) {
  return {voice, clef, syl: s.map(x => ({t: x.t, n: x.n, word: x.word})), gabc: render(s)};
}
function tenor(s, n) { s.forEach(x => { x.n = n; }); return s; }

// ------------------------------------------------------------------ 1. Chronista (p. 435-437), c3, tenor h
const CHR = {clef: 'c3', tenor: 'h'};
function chronista(text, cad) {
  const s = tenor(syls(text), 'h'), L = s.length;
  if (cad === 'recto') return result('C', CHR.clef, s);
  const {A, mono} = lastAcc(s), post = L - 1 - A;
  const where = 'Chronista ' + cad + ' "' + text + '"';
  if (cad === 'med') {
    // p. 435 "Fit mediatio in mediis sententiis (nisi in brevioribus) elevando accentum ultimum et reliquas
    // syllabas, si adsint, flexis prius duabus syllabis ante ipsum": Je(g) su(f) Chrí(h) sti(h). Q4: < 6 syllables
    // no mediation. Q3: natural.
    if (L < 6) return result('C', CHR.clef, s);
    if (mono) throw unprinted(where + ': mediation on a final monosyllable (p. 435 prints only polysyllables)');
    if (A < 2) throw unprinted(where + ': fewer than two syllables before the last accent (p. 435)');
    s[A - 2].n = 'g'; s[A - 1].n = 'f';
    return result('C', CHR.clef, s);
  }
  if (cad === 'final') {
    // p. 436 "Finales Versuum fiunt, quando non sequitur vox turbae aut Christi, flectendo duabus syllabis ante
    // accentum ultimum": Se(h) cún(h) dum(e) [flat] Mat(f) thǽ(gf) um(ed). Q1 dactyl: Dó(g) mi(f) num(ed).
    // Q3: the flat (printed before "Mat") in every final.
    if (mono || post === 0) throw unprinted(where + ': final on a monosyllable / oxytone (p. 436 prints only spondees; Q1 covers the dactyl)');
    if (post > 2) throw unprinted(where + ': more than two syllables after the last accent');
    if (A < 2) throw unprinted(where + ': fewer than two syllables before the last accent (p. 436)');
    s[A - 2].n = 'e'; s[A - 1].n = 'gxf';
    if (post === 1) { s[A].n = 'gf'; s[A + 1].n = 'ed'; }
    else { s[A].n = 'g'; s[A + 1].n = 'f'; s[A + 2].n = 'ed'; }
    return result('C', CHR.clef, s);
  }
  if (cad === 'christ') {
    // p. 436 "Quando sequitur vox Christi, fit terminatio incipiendo ad penultimum accentum":
    // Di(h) xit(h) Je(h) sus(h) [flat] dis(h) cí(gi) pu(h) lis(h) sú(gFE gFE) is(ef). Q3: the flat always.
    if (mono || post === 0) throw unprinted(where + ': before Christ on a monosyllable / oxytone (p. 436 prints a spondee)');
    if (post !== 1) throw unprinted(where + ': before Christ on a dactyl (p. 436 prints only a spondee)');
    const Pn = penAcc(s, A);
    if (Pn < 0) throw unprinted(where + ': no penultimate accent (p. 436; only "Hoc est" is printed, p. 438)');
    s[Pn].n = 'gi';
    s[A].n = 'gFE gFE'; s[A + 1].n = 'ef';
    if (Pn > 0) s[Pn - 1].n = 'gx' + s[Pn - 1].n; else s[Pn].n = 'gx' + s[Pn].n;
    return result('C', CHR.clef, s);
  }
  if (cad === 'turba') {
    // p. 436 "Quando sequitur vox turbae, terminatio fit elevando syllabam quae praecedit ultimum accentum et
    // reliquas post accentum, flectendo ad quintam": Di(h) cé(h) bant(i) áu(h) tem(d); Di(i) cén(h) tes(d).
    if (mono || post === 0) throw unprinted(where + ': before the turba on a monosyllable / oxytone (p. 436)');
    if (A < 1) throw unprinted(where + ': no syllable before the last accent (p. 436)');
    s[A - 1].n = 'i';
    for (let i = A + 1; i < L; i++) s[i].n = 'd';
    return result('C', CHR.clef, s);
  }
  if (cad === 'clamor') {
    // p. 436 "Quando sequuntur verba turbae clamantis: Crucifige, Crucifigatur, Tolle, sic dicitur":
    // At(h) il(h) li(h) ma(h) gis(h) cla(h) má(h) bant(i) di(j) cén(i) tes(h).
    if (mono || post === 0) throw unprinted(where + ': before a clamor on a monosyllable / oxytone (p. 436 prints "dicéntes")');
    if (post !== 1) throw unprinted(where + ': before a clamor on a dactyl (p. 436 prints only "dicéntes")');
    if (A < 2) throw unprinted(where + ': fewer than two syllables before the last accent (p. 436)');
    s[A - 2].n = 'i'; s[A - 1].n = 'j'; s[A].n = 'i';
    return result('C', CHR.clef, s);
  }
  if (cad === 'end') {
    // p. 436-437 "Quando exprimitur clamor vel mors Christi, vel finitur Passio, sic terminatur":
    // Vo(h) ce(h) má(hi jk , kJIH) gna(gh) dí(ih) cens(h). Trá(hi jk , kJIH) di(g) dit(h) spí(i) ri(h) tum(h).
    // Cón(hi jk , kJIH) tra(g) se(h) púl(ih) crum(h). No flat printed in these three (see the open question).
    if (mono || post === 0) throw unprinted(where + ': clamor/death/end on a monosyllable / oxytone (pp. 436-437)');
    const Pn = penAcc(s, A), between = A - Pn - 1;
    if (Pn < 0) throw unprinted(where + ': no penultimate accent (pp. 436-437)');
    if (between < 1 || between > 2) throw unprinted(where + ': ' + between + ' syllables between the last two accents (pp. 436-437 print only 1 and 2)');
    if (post > 2) throw unprinted(where + ': more than two syllables after the last accent');
    s[Pn].n = 'hi jk , kJIH';
    if (between === 1) s[Pn + 1].n = 'gh'; else { s[Pn + 1].n = 'g'; s[Pn + 2].n = 'h'; }
    if (post === 1) s[A].n = 'ih'; else s[A].n = 'i';
    return result('C', CHR.clef, s);
  }
  throw new Error('unknown Chronista cadence ' + cad);
}

// ------------------------------------------------------------------ 2. Christus (p. 437), c3 with B flat, tenor e
const XP = {clef: 'cb3', tenor: 'e', incipit: 'de fh giHGFE',
            alt: {opus: 'gFE', jam: 'hg iHGFE', mittens: 'hFD gFE'}};  // p. 437 "possunt" (not used: Q2)
function christus(text, cad, opts) {
  opts = opts || {};
  const inc = opts.incipit === undefined ? true : opts.incipit;
  const s = tenor(syls(text), 'e'), L = s.length;
  const where = 'Christus ' + cad + ' "' + text + '"';
  let incN = null;
  if (inc) incN = typeof inc === 'string' ? XP.alt[inc] : XP.incipit;
  if (inc && !incN) throw new Error('unknown incipit ' + inc);
  if (inc && L < 2) throw unprinted(where + ': a one-syllable sentence (p. 437)');
  const {A, mono} = lastAcc(s), post = L - 1 - A;
  // positions the cadence will set; the incipit (on the first syllable) may not collide with them
  const set = {};
  if (cad === 'med') {
    // p. 437 "Sic mediatur, flectendo duabus syllabis ante accentum ultimum": Pas(d) cha(e) fí(fg) et(f).
    if (mono || post === 0) throw unprinted(where + ': mediation on a monosyllable / oxytone (p. 437 prints spondees)');
    if (post !== 1) throw unprinted(where + ': mediation on a dactyl (p. 437 prints only "fí-et", "bó-num")');
    if (A < 2) throw unprinted(where + ': fewer than two syllables before the last accent (p. 437)');
    set[A - 2] = 'd'; set[A - 1] = 'e'; set[A] = 'fg'; set[A + 1] = 'f';
  } else if (cad === 'final') {
    // p. 437 "Sic finitur, incipiendo duabus syllabis regulariter ante ultimum accentum":
    // Tra(e) dé(e) tur(e) ut(e) cru(e) ci(f) fi(g) gá(fEDC e) tur(d). Two syllables after the accent: both d, as the
    // book's own "Sí(de fg fEDC e) ti(d) o(d)" (p. 438).
    if (mono || post === 0) throw unprinted(where + ': final on a monosyllable / oxytone (p. 437; only the fixed "Ego sum", p. 438)');
    if (post > 2) throw unprinted(where + ': more than two syllables after the last accent');
    if (A < 2) throw unprinted(where + ': fewer than two syllables before the last accent (p. 437)');
    set[A - 2] = 'f'; set[A - 1] = 'g'; set[A] = 'fEDC e';
    for (let i = A + 1; i < L; i++) set[i] = 'd';
  } else if (cad === 'interr') {
    // p. 437 "Interrogationes incipiunt ut aliae sententiae, et finiuntur flectendo syllabam ante accentum
    // ultimum": mu(b) lí(d) e(d) ri(ef)? / mon(b), dór(d) mis(ef)? / Quem(de fh giHGFE b) quǽ(d) ri(d) tis(ef)?
    if (mono || post === 0) throw unprinted(where + ': question ending in a monosyllable / oxytone (p. 437)');
    if (post > 2) throw unprinted(where + ': more than two syllables after the last accent');
    if (A < 1) throw unprinted(where + ': no syllable before the last accent (p. 437)');
    set[A - 1] = 'b'; set[A] = 'd';
    for (let i = A + 1; i < L - 1; i++) set[i] = 'd';
    set[L - 1] = 'ef';
  } else if (cad !== 'recto') throw new Error('unknown Christus cadence ' + cad);
  Object.keys(set).forEach(i => { s[i].n = set[i]; });
  if (inc) {
    if (set[0] === undefined) s[0].n = incN;
    else if (cad === 'interr' && set[0] === 'b') s[0].n = incN + ' b';   // Quem(de fh giHGFE b), p. 438
    else throw unprinted(where + ': the incipit falls on a syllable of the cadence (pp. 437-438 print only the fixed "Tu dixísti", "Sítio")');
  }
  return result('X', XP.clef, s);
}

// ------------------------------------------------------------------ 3. Turba / Synagoga (p. 439), c2, tenor i
const TB = {clef: 'c2', tenor: 'i'};
function turba(text, cad) {
  const s = tenor(syls(text), 'i'), L = s.length;
  const where = 'Turba ' + cad + ' "' + text + '"';
  if (/^\W*(crucifig|tolle)/i.test(text.normalize('NFD').replace(/[\u0300-\u036f]/g, '')))   // a speech opening with a clamor word of p. 436
    throw unprinted(where + ': a clamor of the crowd (p. 436: Crucifige, Crucifigatur, Tolle) with no printed setting for this text (pp. 439-440)');
  if (cad === 'recto') return result('S', TB.clef, s);
  const {A, mono} = lastAcc(s), post = L - 1 - A;
  if (cad === 'med') {
    // p. 439 "mediatur ut ipsa vox textus": Non(i) in(i) di(h) e(g) fés(i) to(i). Q4 (< 6 syllables) as the Chronista.
    if (L < 6) return result('S', TB.clef, s);
    if (mono) throw unprinted(where + ': mediation on a final monosyllable (p. 439)');
    if (A < 2) throw unprinted(where + ': fewer than two syllables before the last accent (p. 439)');
    s[A - 2].n = 'h'; s[A - 1].n = 'g';
    return result('S', TB.clef, s);
  }
  if (cad === 'final') {
    // p. 439 "finitur autem sententia elevando ad penultimum accentum, et iterum ad ultimum":
    // fí(j) e(h) ret(h) in(h) pó(i) pu(h) lo(gf). The book's compressions (p. 439 Tu ví(hi) de(h) ris(gf),
    // Ba(j) ráb(hih) bam(gf)): a role without a syllable of its own puts its note on the accent: no syllable
    // between the accents -> the accent takes h i; no middle syllable after it -> the accent takes i h.
    if (mono || post === 0) throw unprinted(where + ': final on a monosyllable / oxytone (p. 439: only the fixed "Non sum")');
    if (post > 2) throw unprinted(where + ': more than two syllables after the last accent');
    const Pn = penAcc(s, A);
    if (Pn < 0) throw unprinted(where + ': no penultimate accent (p. 439: only the fixed "Barábbam")');
    s[Pn].n = 'j';
    for (let i = Pn + 1; i < A; i++) s[i].n = 'h';
    s[A].n = (A - Pn - 1 === 0 ? 'h' : '') + 'i' + (post === 1 ? 'h' : '');
    if (post === 2) s[A + 1].n = 'h';
    s[L - 1].n = 'gf';
    return result('S', TB.clef, s);
  }
  if (cad === 'interr') {
    // p. 439 "Interrogationes fiunt flectendo duas syllabas ante ultimum accentum": Num(i) quid(i) e(i) go(h)
    // sum(f), Dó(g) mi(g) ne(ji)? / e(h) um(f) trá(g) dam(ji)? / a final monosyllable is the accent:
    // per(i) dí(i) ti(h) o(f) haec(gji)? Quid(h) ad(f) nos(gji)?
    if (post > 2) throw unprinted(where + ': more than two syllables after the last accent');
    if (A < 2) throw unprinted(where + ': fewer than two syllables before the last accent (p. 439)');
    s[A - 2].n = 'h'; s[A - 1].n = 'f';
    if (post === 0) s[A].n = 'gji';
    else { s[A].n = 'g'; if (post === 2) s[A + 1].n = 'g'; s[L - 1].n = 'ji'; }
    return result('S', TB.clef, s);
  }
  if (cad === 'flexio') {
    // p. 439 "et si in medio sententiae fuerit virgula, ad ipsam fit flexio": ... mi(i) hi(i) dá(i) re(g),
    if (mono || post === 0) throw unprinted(where + ': flexio on a monosyllable / oxytone (p. 439)');
    for (let i = A + 1; i < L; i++) s[i].n = 'g';
    return result('S', TB.clef, s);
  }
  throw new Error('unknown turba cadence ' + cad);
}

// ------------------------------------------------------------------ fixed settings (pp. 438-440)
// notes per syllable; bars: {syllable index: gabc bar after it}. The key is the text without accents,
// punctuation, h, or case, so that the Missal's spelling (sabactháni) finds the book's (sabactáni).
function key(t) { return t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/æ/g, 'ae').replace(/h/g, '').replace(/[^a-z]/g, ''); }
const FIXED = [
  // p. 438 Sententiae variae, Christus, c3 with B flat
  {voice: 'X', clef: 'cb3', text: 'Ego sum.', n: ['de', 'fg fEDC e', 'd'], page: 438},
  {voice: 'X', clef: 'cb3', text: 'Tu dixísti.', n: ['de fg', 'g', 'fEDC e', 'd'], page: 438},
  {voice: 'X', clef: 'cb3', text: 'Sítio.', n: ['de fg fEDC e', 'd', 'd'], page: 438},
  {voice: 'X', clef: 'cb3', text: 'Eli, Eli, lamma sabactáni?', n: ['i jk , kJIHGF h', 'i', 'i jk , kJIHGF h', 'i', 'e', 'f', 'g', 'h', 'gf', 'hi'], bars: {1: ':', 3: ':'}, page: 438},
  {voice: 'X', clef: 'cb3', text: 'Deus meus, Deus meus, ut quid dereliquísti me?', n: ['i', 'i', 'i jk , kJIHGF h', 'i', 'i', 'i', 'i jk , gxkJIHGF h', 'i', 'e', 'f', 'g', 'h', 'g', 'f', 'e', 'hi'], bars: {3: ':', 7: ':'}, page: 438},
  // p. 438 "Vel:", new clef c2 with the flat on e
  {voice: 'X', clef: 'cb2', vel: true, text: 'Eli, Eli, lamma sabactáni?', n: ['g gFD fg', 'g', 'jki iHGFE f', 'g', 'c', 'd', 'e', 'f', 'ed', 'fg'], bars: {1: ':', 3: ':'}, page: 438},
  {voice: 'X', clef: 'cb2', vel: true, text: 'Deus meus, Deus meus, ut quid dereliquísti me?', n: ['g', 'g gFD', 'fg', 'g', 'g', 'g', 'jki iHGFE', 'g', 'c', 'd', 'e', 'f', 'e', 'd', 'c', 'fg'], bars: {3: ':', 7: ':'}, page: 438},
  {voice: 'X', clef: 'cb2', text: 'Consummátum est.', n: ['g gFD', 'fg', 'g , jki iHGF', 'hi', 'g'], page: 438},
  // p. 439, c2
  {voice: 'X', clef: 'cb2', text: 'Pater, in manus tuas comméndo spíritum meum.', n: ['g gFD fg', 'g', 'g', 'h', 'i', 'j', 'j', 'j', 'k', 'j', 'g', 'g', 'f', 'hi', 'g'], bars: {1: ':', 6: ':'}, page: 439},
  // p. 438 Chronista before Christ, short form (flat at the clef: written before the first note)
  {voice: 'C', clef: 'c3', text: 'Hoc est:', n: ['gxhg iHGFE , gFE', 'ef'], page: 438},
  // p. 439 turba, c2
  {voice: 'S', clef: 'c2', text: 'Tu víderis.', n: ['j', 'hi', 'h', 'gf'], page: 439},
  {voice: 'S', clef: 'c2', text: 'Non sum.', n: ['jh ih', 'gf'], page: 439},
  {voice: 'S', clef: 'c2', text: 'Barábbam.', n: ['j', 'hih', 'gf'], page: 439},
  // pp. 439-440 the clamors: Tol(i) le(i), tol(i) le(i), | cru(i) ci(i) fí(flat l) ge(kJIH) e(j) um(i). Crucifigátur.
  {voice: 'S', clef: 'c2', text: 'Tolle, tolle, crucifíge eum.', n: ['i', 'i', 'i', 'i', 'i', 'i', 'lxl', 'kJIH', 'j', 'i'], bars: {3: ':'}, page: '439-440'},
  {voice: 'S', clef: 'c2', text: 'Crucifíge eum.', n: ['i', 'i', 'lxl', 'kJIH', 'j', 'i'], page: 440,
   note: 'the part of "Tolle, tolle, crucifige eum" printed after its bar (p. 440)'},
  {voice: 'S', clef: 'c2', text: 'Crucifigátur.', n: ['i', 'lxl', 'kJIH', 'j', 'i'], page: 440},
];
function fromFixed(f, text) {
  const s = syls(text);
  if (s.length !== f.n.length) throw new Error('fixed setting "' + f.text + '" has ' + f.n.length + ' syllables, the text "' + text + '" ' + s.length);
  s.forEach((x, i) => { x.n = f.n[i]; });
  const r = result(f.voice, f.clef, s);
  if (f.bars) {   // bars inside the fixed setting: rebuild the gabc with them
    let g = '';
    s.forEach((x, i) => {
      const nextWord = i + 1 < s.length && s[i + 1].word !== x.word;
      g += x.t + '(' + x.n + ')' + (f.bars[i] ? ' (' + f.bars[i] + ')' : '') + (nextWord ? ' ' : '');
    });
    r.gabc = g.trim();
  }
  r.fixed = 'p. ' + f.page;
  return r;
}
function fixed(text, voice, opts) {
  opts = opts || {};
  const k = key(text);
  const f = FIXED.find(x => key(x.text) === k && (!voice || x.voice === voice) && !!x.vel === !!opts.vel);
  return f ? fromFixed(f, text) : null;
}

// ------------------------------------------------------------------ 4. the Lamentation-tone ending (p. 440), c4
// Printed for St Matthew only: "4° Finitur Passio cum tono Lamentationis, hoc modo: Altera autem die ...
// dicéntes:... Illi autem ... cum custódibus." The text is the Missal's (passio_parts.txt), the notes the book's.
const LAM = {
  altera: {text: 'Altera autem die, quæ est post Parascéven, convenérunt príncipes sacerdótum, et Pharisǽi ad Pilátum, dicéntes:',
    n: ['f', 'g', 'h', 'h', 'h', 'h', 'h', 'h', 'h', 'h', 'h', 'ixi', 'g', 'h',
        'f', 'g', 'h', 'h', 'h', 'h', 'h', 'h', 'h', 'h', 'h',
        'h', 'h', 'h', 'h', 'h',
        'h', 'h', 'ixhi', 'g', 'fe', 'g', 'f'],
    bars: {13: ';', 24: ';'}, end: ':'},
  illi: {text: 'Illi autem abeúntes, muniérunt sepúlcrum, signántes lápidem, cum custódibus.',
    n: ['f', 'g', 'h', 'h', 'h', 'h', 'h', 'h', 'h', 'ixh', 'i', 'h', 'h', 'g', 'h',
        'f', 'g', 'h', 'h', 'h', 'hi', 'g', 'fe', 'g', 'g', 'ghFED fg gf'],
    bars: {14: ':'}, end: '::'}
};
function lamentation(part) {
  const f = LAM[part];
  if (!f) throw new Error('lamentation part: altera | illi');
  const s = syls(f.text);
  if (s.length !== f.n.length) throw new Error('lamentation ' + part + ': ' + s.length + ' syllables, ' + f.n.length + ' notes');
  s.forEach((x, i) => { x.n = f.n[i]; });
  let g = '';
  s.forEach((x, i) => {
    const nextWord = i + 1 < s.length && s[i + 1].word !== x.word;
    g += x.t + '(' + x.n + ')' + (f.bars[i] ? ' (' + f.bars[i] + ')' : '') + (nextWord ? ' ' : '');
  });
  return {voice: 'L', clef: 'c4', syl: s.map(x => ({t: x.t, n: x.n, word: x.word})), gabc: g.trim(), bar: f.end, fixed: 'p. 440'};
}

// ------------------------------------------------------------------ dispatch and score
function sing(text, voice, cad, opts) {
  opts = opts || {};
  const f = fixed(text, voice, opts);
  if (f) return f;
  if (voice === 'C') return chronista(text, cad);
  if (voice === 'X') return christus(text, cad, opts);
  if (voice === 'S') return turba(text, cad);
  throw new Error('voice C | X | S');
}
const SIGN = {C: '<sp>C</sp>', X: '<sp>+</sp>', S: '<sp>S</sp>', L: ''};
// members: [{r: member result, bar: ',' | ';' | ':' | '::' (default ':'), sign: true to print the voice letter}]
function score(members, header) {
  header = header || {};
  let g = '', clef = null;
  members.forEach(m => {
    const r = m.r || m;
    if (r.clef !== clef) { g += (g ? ' ' : '') + '(' + r.clef + ')'; clef = r.clef; }
    const sign = m.sign && SIGN[r.voice] ? SIGN[r.voice] + ' ' : '';
    g += ' ' + sign + r.gabc + ' (' + (m.bar || r.bar || ':') + ')';
  });
  const head = Object.assign({name: 'Passio', book: SRC + ', pp. 435-440',
    commentary: 'set to the Dominican Passion tones, Processionarium O.P. 1913, pp. 435-440'}, header);
  return Object.keys(head).map(k => k + ':' + String(head[k]).replace(/;/g, ',') + ';').join('\n') + '\n%%\n' + g.trim() + '\n';
}

module.exports = {chronista, christus, turba, fixed, lamentation, sing, score, syls, FIXED, LAM, key};
