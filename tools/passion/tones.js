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
// the Passion tones treat a final monosyllable by Joseph's ruling Q9 (see lastAcc).
// A "|" token in the text is a printed stroke (divisio minima) after the previous syllable (Scitis | quia, p. 437).
const ACUTE = /[áéíóúýǽÁÉÍÓÚÝǼ]/;
// monosyllabic prepositions and conjunctions: they carry no stress before a final monosyllable (Q9)
const PARTICLES = new Set(['a', 'ab', 'abs', 'ad', 'cum', 'de', 'e', 'ex', 'in', 'ob', 'per', 'prae', 'pro', 'sub',
  'et', 'ac', 'aut', 'nec', 'sed', 'si', 'ut', 'vel', 'nam']);
const bare = t => t.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/æ/g, 'ae').replace(/[^a-z]/g, '');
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
    // sec: the secondary accent two syllables before the tonic (Rome 1965, art. I § IV a, as js/psalm.js)
    parts.forEach((p, i) => out.push({t: p, word: wi, acc: i === acc, sec: acc >= 2 && i === acc - 2, mono: n === 1,
      particle: n === 1 && PARTICLES.has(bare(w)), n: null}));
  });
  return out;
}
// The last accent (Joseph, 2 Dec 2026, Q9: "follow Fr Smith's Mark"). Fr Smith (Mark, pp. 8, 13, 15, 20) sings a final
// monosyllable as the last, unaccented syllable when the word before it carries the stress ("deny him three
// times": three gf, times ed; "You say so"; "questioned him"; "for one hour?"; the book's own "Hoc est", "Non sum",
// "Ego sum"), and as the accent itself, with the cadence's last notes sung on it, when the word before is
// unstressed ("and wept": wept gFED; "he said:": said gFE gFE ef; "and said: S": said hd; "his last": last ih; the
// book's "Quid ad nos?"). In Latin: a final monosyllable after a polysyllable or after a monosyllable that is not a
// preposition or conjunction is the last syllable (the accent is that word's); after a preposition or conjunction
// it is the accent, compressed (comp: true).
function lastAcc(s) {
  const L = s.length;
  if (!s[L - 1].mono) { for (let i = L - 1; i >= 0; i--) if (s[i].acc) return {A: i, comp: false}; return {A: -1, comp: false}; }
  if (L < 2 || s[L - 2].particle) return {A: L - 1, comp: true};
  if (s[L - 2].mono) return {A: L - 2, comp: false};
  for (let i = L - 2; i >= 0; i--) if (s[i].acc) return {A: i, comp: false};
  return {A: L - 1, comp: true};
}
// The penultimate accent: the nearest accent before A, a secondary accent of A's own word included; if there is
// none, the syllable just before A (Joseph Q11 "follow Fr Smith": "Then he said to them": he gi, p. 8; the book's
// own "Tu víderis", "Barábbam", p. 439, put the raised note on the syllable before the accent).
function penAcc(s, A) {
  for (let i = A - 1; i >= 0; i--) if (s[i].acc || (s[i].sec && s[i].word === s[A].word)) return i;
  return A >= 1 ? A - 1 : -1;
}
// The same, but a monosyllable that is not a preposition or conjunction also counts as an accent (Proc. p. 410-411,
// Lessons tone: "cor méum", "non áli-us" treat cor / non as accented, in / ad not; Fr Smith Lk 23:49 "these events"
// / Q9 "Hoc est", "Non sum"). Used only where the nearest polysyllabic accent is farther than the printed formula
// allows (the end cadence prints 1 or 2 syllables between its two accents, pp. 436-437: "a Galilǽa, hæc vidéntes").
function penAccMono(s, A) {
  for (let i = A - 1; i >= 0; i--) if (s[i].acc || (s[i].sec && s[i].word === s[A].word) || (s[i].mono && !s[i].particle)) return i;
  return A >= 1 ? A - 1 : -1;
}
// set the notes from the accent to the end: one syllable after it (spondee) -> acc1, last; more (dactyl and longer,
// Joseph Q1/Q10: the extra syllables on the lower note) -> acc2, mid..., last; none (a compressed final
// monosyllable, Q9) -> comp
function tail(s, A, f) {
  const L = s.length, post = L - 1 - A;
  if (post === 0) { s[A].n = f.comp; return; }
  if (post === 1) { s[A].n = f.acc1; s[L - 1].n = f.last; return; }
  s[A].n = f.acc2 || f.acc1;
  for (let i = A + 1; i < L - 1; i++) s[i].n = f.mid;
  s[L - 1].n = f.last;
}

function render(s) {
  let g = '';
  s.forEach((x, i) => {
    const nextWord = i + 1 < s.length && s[i + 1].word !== x.word;
    g += x.t + '(' + x.n + ')' + (x.minima ? ' (,)' : '') + (nextWord ? ' ' : '');
  });
  return g.trim();
}
function result(voice, clef, s) {
  return {voice, clef, syl: s.map(x => Object.assign({t: x.t, n: x.n, word: x.word}, x.minima ? {minima: true} : {})), gabc: render(s)};
}
function tenor(s, n) { s.forEach(x => { x.n = n; }); return s; }

// ------------------------------------------------------------------ 1. Chronista (p. 435-437), c3, tenor h
const CHR = {clef: 'c3', tenor: 'h'};
function chronista(text, cad) {
  const s = tenor(syls(text), 'h'), L = s.length;
  if (cad === 'recto') return result('C', CHR.clef, s);
  const {A, comp} = lastAcc(s);
  const where = 'Chronista ' + cad + ' "' + text + '"';
  if (A < 0) throw unprinted(where + ': no accent');
  if (cad === 'med') {
    // p. 435 "Fit mediatio in mediis sententiis (nisi in brevioribus) elevando accentum ultimum et reliquas
    // syllabas, si adsint, flexis prius duabus syllabis ante ipsum": Je(g) su(f) Chrí(h) sti(h). Q4: < 6 syllables
    // no mediation. Q3: natural.
    if (L < 6) return result('C', CHR.clef, s);
    if (A < 2) throw unprinted(where + ': fewer than two syllables before the last accent (p. 435)');
    s[A - 2].n = 'g'; s[A - 1].n = 'f';
    return result('C', CHR.clef, s);
  }
  if (cad === 'final') {
    // p. 436 "Finales Versuum fiunt ... flectendo duabus syllabis ante accentum ultimum": Se(h) cún(h) dum(e) [flat]
    // Mat(f) thǽ(gf) um(ed). Q1 dactyl: Dó(g) mi(f) num(ed) (more syllables: more f). Q3: the flat (printed before
    // "Mat") in every final. Q9 compressed monosyllable: Smith p. 15 "and wept": wept gFED.
    if (A < 2) throw unprinted(where + ': fewer than two syllables before the last accent (p. 436)');
    s[A - 2].n = 'e'; s[A - 1].n = 'gxf';
    tail(s, A, {acc1: 'gf', acc2: 'g', mid: 'f', last: 'ed', comp: 'gFED'});
    return result('C', CHR.clef, s);
  }
  if (cad === 'christ') {
    // p. 436 "Quando sequitur vox Christi, fit terminatio incipiendo ad penultimum accentum":
    // Di(h) xit(h) Je(h) sus(h) [flat] dis(h) cí(gi) pu(h) lis(h) sú(gFE gFE) is(ef). Q3: the flat always.
    // Q10 (and Smith p. 8 "said to them": said gFE gFE, to e, them ef): the extra syllables on e.
    // Q9 compressed (Smith p. 8 "he said:": said gFE gFE ef). Q11 no penultimate accent: the syllable before
    // the accent (Smith p. 8 "Then he said to them": he gi). "Hoc est" is the fixed setting of p. 438.
    const Pn = penAcc(s, A);
    if (Pn < 0 && A === 0 && L === 2) {
      // the accent on the first of two syllables, nothing before it: the book's own compression of this cadence,
      // "Hoc(hg iHGFE , gFE) est(ef)" (p. 438, flat at the clef), the h kept at the head of the first descent
      s[0].n = 'gxhg iHGFE , gFE'; s[1].n = 'ef';
      return result('C', CHR.clef, s);
    }
    if (Pn < 0) throw unprinted(where + ': no syllable before the last accent (p. 436)');
    // no syllable between the two accents: the h of the printed "cí(gi) pu(h) lis(h)" stays, on the syllable of the
    // penultimate accent (Fr Smith, every such case: Lk "He said(gih) to(gFE gFE) them(ef)", "he prayed,(gxgih)
    // say(gvFEgvFE)ing(ef)"; the book's own "Hoc est" compression keeps it too: hg iHGFE)
    s[Pn].n = Pn === A - 1 ? 'gih' : 'gi';
    tail(s, A, {acc1: 'gFE gFE', mid: 'e', last: 'ef', comp: 'gFE gFE ef'});
    if (Pn > 0) s[Pn - 1].n = 'gx' + s[Pn - 1].n; else s[Pn].n = 'gx' + s[Pn].n;
    return result('C', CHR.clef, s);
  }
  if (cad === 'turba') {
    // p. 436 "Quando sequitur vox turbae, terminatio fit elevando syllabam quae praecedit ultimum accentum et
    // reliquas post accentum, flectendo ad quintam": Di(h) cé(h) bant(i) áu(h) tem(d); Di(i) cén(h) tes(d).
    // Q9 compressed: Smith p. 13 "garments and said: S": and i, said hd.
    if (A < 1) throw unprinted(where + ': no syllable before the last accent (p. 436)');
    s[A - 1].n = 'i';
    tail(s, A, {acc1: 'h', mid: 'd', last: 'd', comp: 'hd'});
    return result('C', CHR.clef, s);
  }
  if (cad === 'clamor') {
    // p. 436 "Quando sequuntur verba turbae clamantis ... sic dicitur": At(h) ... cla(h) má(h) bant(i) di(j) cén(i)
    // tes(h). Q10: the extra syllables on h; Q9 compressed: ih.
    if (A < 2) throw unprinted(where + ': fewer than two syllables before the last accent (p. 436)');
    s[A - 2].n = 'i'; s[A - 1].n = 'j';
    tail(s, A, {acc1: 'i', mid: 'h', last: 'h', comp: 'ih'});
    return result('C', CHR.clef, s);
  }
  if (cad === 'end') {
    // p. 436-437 "Quando exprimitur clamor vel mors Christi, vel finitur Passio, sic terminatur":
    // Vo(h) ce(h) má(hi jk , kJIH) gna(gh) dí(ih) cens(h). Trá(hi jk , kJIH) di(g) dit(h) spí(i) ri(h) tum(h).
    // Cón(hi jk , kJIH) tra(g) se(h) púl(ih) crum(h). Q8 (Joseph, 2 Dec): the B flat here too (before the first g).
    // Q11: the penultimate accent may be the secondary accent of the last word ("ex-spi-rá-vit", as Smith p. 21
    // "breathed his last": breathed hi jk kJIH, his gh, last ih). Q9 compressed: last ih (Smith p. 21).
    let Pn = penAcc(s, A), between = A - Pn - 1;
    if (between > 2) { Pn = penAccMono(s, A); between = A - Pn - 1; }
    if (Pn < 0) throw unprinted(where + ': no syllable before the last accent (pp. 436-437)');
    if (between < 1 || between > 2) throw unprinted(where + ': ' + between + ' syllables between the last two accents (pp. 436-437 print only 1 and 2)');
    s[Pn].n = 'hi jk , kJIH';
    if (between === 1) s[Pn + 1].n = 'gxgh'; else { s[Pn + 1].n = 'gxg'; s[Pn + 2].n = 'h'; }
    tail(s, A, {acc1: 'ih', acc2: 'i', mid: 'h', last: 'h', comp: 'ih'});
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
  if (cad === 'recto') { if (inc) s[0].n = incN; return result('X', XP.clef, s); }
  const {A} = lastAcc(s);
  if (A < 0) throw unprinted(where + ': no accent');
  const t = s.map(() => null);                 // the cadence's notes; the incipit may not collide with them
  const put = (i, n) => { t[i] = n; };
  const tl = f => { const L1 = L - 1, post = L1 - A; if (post === 0) put(A, f.comp); else if (post === 1) { put(A, f.acc1); put(L1, f.last); } else { put(A, f.acc2 || f.acc1); for (let i = A + 1; i < L1; i++) put(i, f.mid); put(L1, f.last); } };
  if (cad === 'med' && inc && typeof inc !== 'string' && A - 2 <= 0) {
    // a short member at the head of a sentence, where the incipit would fall on the mediation: Fr Smith sings such
    // members as sentences of their own with the final cadence (GradualeOP passion_according_to_mark_op.gabc l. 100,
    // Mk 14:41 "It is enough. The hour has come."; passion_according_to_luke_op.gabc l. 66, Lk 22:38 "It is enough!")
    return christus(text, 'final', opts);
  }
  if (cad === 'med') {
    // p. 437 "Sic mediatur, flectendo duabus syllabis ante accentum ultimum": Pas(d) cha(e) fí(fg) et(f).
    // Q10: the extra syllables on f; Q9 compressed: fgf.
    if (A < 2) throw unprinted(where + ': fewer than two syllables before the last accent (p. 437)');
    put(A - 2, 'd'); put(A - 1, 'e'); tl({acc1: 'fg', mid: 'f', last: 'f', comp: 'fgf'});
  } else if (cad === 'final') {
    // p. 437 "Sic finitur, incipiendo duabus syllabis regulariter ante ultimum accentum":
    // Tra(e) dé(e) tur(e) ut(e) cru(e) ci(f) fi(g) gá(fEDC e) tur(d). More syllables after the accent: d, as the
    // book's "Sí(de fg fEDC e) ti(d) o(d)" (p. 438). Q9 compressed: Smith p. 8 "keep watch": watch fEDC ed.
    // Q11 one syllable before the accent: Smith p. 15 "You say so": You de, say fEDC e, so d (= Latin "Tu dicis").
    // Two before, with the incipit: the book's "Tu(de fg) di(g) xí(fEDC e) sti(d)" (p. 438).
    // accent on the first syllable, with the incipit: the book's "Sí(de fg fEDC e) ti(d) o(d)" (p. 438), as Fr Smith sings
    // "It is enough" with the full incipit and the final (Lk 22:38, passion_according_to_luke_op.gabc l. 66)
    if (A === 0 && inc && typeof inc !== 'string' && L >= 2) { tl({acc1: 'de fg fEDC e', mid: 'd', last: 'd', comp: 'de fg fEDC e'}); s.forEach((x, i) => { if (t[i] != null) x.n = t[i]; }); return result('X', XP.clef, s); }
    if (A === 1 && inc && typeof inc !== 'string') { tl({acc1: 'fEDC e', mid: 'd', last: 'd', comp: 'fEDC ed'}); s.forEach((x, i) => { if (t[i] != null) x.n = t[i]; }); s[0].n = 'de'; return result('X', XP.clef, s); }
    if (A === 2 && inc && typeof inc !== 'string') { tl({acc1: 'fEDC e', mid: 'd', last: 'd', comp: 'fEDC ed'}); s.forEach((x, i) => { if (t[i] != null) x.n = t[i]; }); s[0].n = 'de fg'; s[1].n = 'g'; return result('X', XP.clef, s); }
    if (A < 2) throw unprinted(where + ': fewer than two syllables before the last accent (p. 437)');
    put(A - 2, 'f'); put(A - 1, 'g'); tl({acc1: 'fEDC e', mid: 'd', last: 'd', comp: 'fEDC ed'});
  } else if (cad === 'interr') {
    // p. 437 "Interrogationes incipiunt ut aliae sententiae, et finiuntur flectendo syllabam ante accentum
    // ultimum": mu(b) lí(d) e(d) ri(ef)? / mon(b), dór(d) mis(ef)? / Quem(de fh giHGFE b) quǽ(d) ri(d) tis(ef)?
    // Q9 compressed: def.
    if (A < 1) throw unprinted(where + ': no syllable before the last accent (p. 437)');
    put(A - 1, 'b'); tl({acc1: 'd', mid: 'd', last: 'ef', comp: 'def'});
  } else throw new Error('unknown Christus cadence ' + cad);
  s.forEach((x, i) => { if (t[i] != null) x.n = t[i]; });
  if (inc) {
    if (t[0] == null) s[0].n = incN;
    else if (cad === 'interr' && t[0] === 'b') s[0].n = incN + ' b';   // Quem(de fh giHGFE b), p. 438
    else throw unprinted(where + ': the incipit falls on a syllable of the cadence (pp. 437-438 print only the fixed "Tu dixísti", "Sítio")');
  }
  return result('X', XP.clef, s);
}

// ------------------------------------------------------------------ 3. Turba / Synagoga (p. 439), c2, tenor i
const TB = {clef: 'c2', tenor: 'i'};
function turba(text, cad) {
  const s = tenor(syls(text), 'i'), L = s.length;
  const where = 'Turba ' + cad + ' "' + text + '"';
  if (/^\W*(crucifig|tolle)/i.test(text.normalize('NFD').replace(/[̀-ͯ]/g, '')))   // a speech opening with a clamor word of p. 436
    throw unprinted(where + ': a clamor of the crowd (p. 436: Crucifige, Crucifigatur, Tolle) with no printed setting for this text (pp. 439-440)');
  // Joseph, 2 Dec 2026 (Q13): the cries for Barabbas other than the printed "Barábbam." stay refused until the book
  // or Fr Smith gives a model ("Non hunc, sed Barábbam", Jn 18:40; "Tolle hunc, et dimítte nobis Barábbam", Lk 23:18)
  if (cad === 'recto') return result('S', TB.clef, s);
  let {A} = lastAcc(s);
  if (A < 0) throw unprinted(where + ': no accent');
  if (cad === 'med') {
    // p. 439 "mediatur ut ipsa vox textus": Non(i) in(i) di(h) e(g) fés(i) to(i). Q4 (< 6 syllables) as the Chronista.
    if (L < 6) return result('S', TB.clef, s);
    if (A < 2) throw unprinted(where + ': fewer than two syllables before the last accent (p. 439)');
    s[A - 2].n = 'h'; s[A - 1].n = 'g';
    return result('S', TB.clef, s);
  }
  if (cad === 'final') {
    // p. 439 "finitur autem sententia elevando ad penultimum accentum, et iterum ad ultimum":
    // fí(j) e(h) ret(h) in(h) pó(i) pu(h) lo(gf). The book's compressions (p. 439 Tu ví(hi) de(h) ris(gf),
    // Ba(j) ráb(hih) bam(gf)): a role without a syllable of its own puts its note on the accent. Q11: no
    // penultimate accent: the syllable before the accent (as "Tu", "Ba"). Q9 compressed: the accent takes gf too.
    const Pn = penAcc(s, A);
    if (Pn < 0 && A === 0 && L >= 2) {
      // accent on the first syllable, nothing before it: the whole formula on it, as the book's "Non(jh ih) sum(gf)"
      // (p. 439) and Fr Smith's "No, nothing" (Lk 22:35, passion_according_to_luke_op.gabc l. 49: jh iHG f in c2)
      tail(s, A, {acc1: 'jh ih', mid: 'h', last: 'gf', comp: 'jh ih gf'});
      return result('S', TB.clef, s);
    }
    if (Pn < 0) throw unprinted(where + ': no syllable before the last accent (p. 439)');
    s[Pn].n = 'j';
    for (let i = Pn + 1; i < A; i++) s[i].n = 'h';
    const a = (A - Pn - 1 === 0 ? 'h' : '') + 'i';
    tail(s, A, {acc1: a + 'h', acc2: a, mid: 'h', last: 'gf', comp: a + 'gf'});
    return result('S', TB.clef, s);
  }
  if (cad === 'interr') {
    // p. 439 "Interrogationes fiunt flectendo duas syllabas ante ultimum accentum": Num(i) quid(i) e(i) go(h)
    // sum(f), Dó(g) mi(g) ne(ji)? / e(h) um(f) trá(g) dam(ji)? A final monosyllable after a polysyllable or a
    // particle is the accent, as the book prints: per(i) dí(i) ti(h) o(f) haec(gji)? Quid(h) ad(f) nos(gji)?; after
    // another monosyllable it is the last syllable (Q9, Smith p. 13 "What do you think?": you g, think ji).
    if (s[L - 1].mono && !(L >= 2 && s[L - 2].mono && !s[L - 2].particle)) A = L - 1;
    if (A < 2) throw unprinted(where + ': fewer than two syllables before the last accent (p. 439)');
    s[A - 2].n = 'h'; s[A - 1].n = 'f';
    tail(s, A, {acc1: 'g', mid: 'g', last: 'ji', comp: 'gji'});
    return result('S', TB.clef, s);
  }
  if (cad === 'flexio') {
    // p. 439 "et si in medio sententiae fuerit virgula, ad ipsam fit flexio": ... mi(i) hi(i) dá(i) re(g),
    tail(s, A, {acc1: 'i', mid: 'g', last: 'g', comp: 'ig'});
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
  // Mk 15:34 "Eloi, Eloi": the printed Eli settings, the extra syllable on the reciting note (Joseph, 2 Dec 2026, Q12;
  // Fr Smith's Mark p. 20 sings "E-loi" on the c3 Eli figure)
  {voice: 'X', clef: 'cb3', text: 'Eloi, Eloi, lamma sabactháni?', n: ['i jk , kJIHGF h', 'i', 'i', 'i jk , kJIHGF h', 'i', 'i', 'e', 'f', 'g', 'h', 'gf', 'hi'], bars: {2: ':', 5: ':'}, page: '438 (applied, Q12)'},
  {voice: 'X', clef: 'cb2', vel: true, text: 'Eloi, Eloi, lamma sabactháni?', n: ['g gFD fg', 'g', 'g', 'jki iHGFE f', 'g', 'g', 'c', 'd', 'e', 'f', 'ed', 'fg'], bars: {2: ':', 5: ':'}, page: '438 (applied, Q12)'},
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
   note: 'the part of "Tolle, tolle, crucifige eum" printed after its bar (p. 440); Fr Innocent Smith\'s Mark (Mk 15:13-14, "Crucify him") sings this cry with the same notes, i l kJIH j i (see TONES.md)'},
  // Lk 23:21, Jn 19:6: the printed "Tolle, tolle, crucifige eum" (pp. 439-440) with "Crucifíge," in the place of
  // "Tolle, tolle,": the first cry on the tenor i before the bar, then the printed "crucifige eum" (applied at the
  // coordinator's direction after Joseph's pointer to Fr Smith, 2 Dec 2026; see TONES.md, to be confirmed by Joseph)
  {voice: 'S', clef: 'c2', text: 'Crucifíge, crucifíge eum.', n: ['i', 'i', 'i', 'i', 'i', 'i', 'lxl', 'kJIH', 'j', 'i'], bars: {3: ':'}, page: '439-440 (applied)'},
  // Joseph (2 Dec, Q13 follow-up): the two Barabbas cries after Fr Smith's English (GradualeOP):
  // Jn 18:40, passion_according_to_john_op.gabc l. 138 "Not this one but Barabbas!" = (c3 k l j k j i h = c2) i j h i h g f:
  // the turba final with its raised note on the stressed "this" -> "hunc" (j), the rest as the book's formula
  {voice: 'S', clef: 'c2', text: 'Non hunc, sed Barábbam.', n: ['i', 'j', 'h', 'h', 'ih', 'gf'], page: '439 (applied after Smith, Jn 18:40)'},
  // Lk 23:18, passion_according_to_luke_op.gabc l. 203 "Away with this man! (:) Release Barabbas to us.": two members
  // with a bar, the second a turba final (Re i, lease j, Bar h, ab i, bas h, to g, us f in c2). The first member is
  // sung as the book's own "Tol(i) le(i), tol(i) le(i), |" (p. 439); the second by the turba final rule
  {voice: 'S', clef: 'c2', text: 'Tolle hunc, et dimítte nobis Barábbam.', n: ['i', 'i', 'i', 'i', 'i', 'i', 'i', 'j', 'h', 'h', 'ih', 'gf'], bars: {2: ':'}, page: '439 (applied after Smith, Lk 23:18)'},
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

// ADAPTED (for St Mark, St Luke, St John, whose endings the book does not print; Joseph to check): the formulas of
// p. 440's two printed sentences, which the book calls "tonus Lamentationis", laid on other words. Every shape below is
// one that p. 440 prints; the Lamentations of the Dominican Triduum book (Ecclesiasticum Officium O.P. Triduo ante
// Pascha, 1927, pp. 7-13, transcribed in gabc/op-ten-h-l01..l03) only confirm which printed shape is the rule. See
// TONES.md "The Lamentation tone, adapted".
//   kind 'med'  (half bar ;): the B flat on the penultimate accent, h on the syllables between, g on the last accent,
//               h on all after: p. 440 "mu-ni-é(i flat)-runt(h) se(h)-púl(g)-crum(h)" (and every half-bar cadence of the
//               Triduum: "plo-rá(i)-vit in noc(g)-te(h)", "con-so-lé(i)-tur e(g)-am(h)", "ser(i)-vi-tú(g)-tis(h)").
//               A member ending on an accented syllable (as the book accents "Parascevén") takes the three notes on its
//               last three syllables: p. 440 "Pa-ra(i flat)-sce(g)-vén(h)" (the Triduum refrain sings "Je-rú(i)-sa(g)-lem(h)"
//               the same way).
//   kind 'full' (full bar :): the pes h-B flat, g, the clivis f-e on the three syllables before the last accent, g on
//               the accent, f on all after: p. 440 "Pi-lá(h-i flat)-tum(g) di(fe)-cén(g)-tes(f)" (Triduum: "est(hi) sub(g)
//               tri(fe)-bú(g)-to(f)", "in(hi)-vé(g)-nit(fe) ré(g)-qui(f)-em(f)").
//   kind 'last' (double bar): as 'full', the pes h-B NATURAL (Joseph Q6, as printed "lá-pi-dem(hi)"), g on the syllables
//               after the accent, the last with the closing melisma: p. 440 "dem(hi) cum(g) cus(fe)-tó(g)-di(g)-bus(ghFED fg gf)".
//   opts.intone: the first two syllables f g ("Al-te-ra", "con-ve-né-runt", "Il-li", "sig-nán-tes", p. 440), at the head of
//               a sentence and after a cadence; not where the cadence would reach them.
function lamTone(text, kind, opts) {
  opts = opts || {};
  const s = tenor(syls(text), 'h'), L = s.length;
  const where = 'Lamentation ' + kind + ' "' + text + '"';
  let first = L;                                   // the first syllable the cadence uses
  if (kind !== 'recto') {
    let {A, comp} = lastAcc(s);
    if (A < 0) throw unprinted(where + ': no accent');
    if (kind === 'med') {
      if (comp || A === L - 1) {                   // ends on an accented syllable: "Pa-ra(i)-sce(g)-vén(h)"
        if (L < 3) throw unprinted(where + ': fewer than three syllables (p. 440)');
        s[L - 3].n = 'ixi'; s[L - 2].n = 'g'; s[L - 1].n = 'h'; first = L - 3;
      } else {
        let Pn = penAcc(s, A);
        if (Pn < 0) throw unprinted(where + ': no syllable before the last accent (p. 440)');
        s[Pn].n = 'ixi'; s[A].n = 'g'; first = Pn;  // between and after: h (the tenor)
      }
    } else if (kind === 'full' || kind === 'last') {
      if (comp) throw unprinted(where + ': ends on an accented monosyllable (p. 440 prints only "dicéntes", "custódibus")');
      if (A < 3) throw unprinted(where + ': fewer than three syllables before the last accent (p. 440)');
      s[A - 3].n = kind === 'last' ? 'hi' : 'ixhi'; s[A - 2].n = 'g'; s[A - 1].n = 'fe'; s[A].n = 'g'; first = A - 3;
      for (let i = A + 1; i < L; i++) s[i].n = kind === 'last' ? 'g' : 'f';
      if (kind === 'last') { if (A === L - 1) throw unprinted(where + ': no syllable after the last accent (p. 440)'); s[L - 1].n = 'ghFED fg gf'; }
    } else throw new Error('unknown Lamentation cadence ' + kind);
  }
  if (opts.intone && first >= 2) { s[0].n = 'f'; s[1].n = 'g'; }
  const r = result('L', 'c4', s);
  r.adapted = true;
  return r;
}

// both printed forms of a text, where the book gives a "Vel" (p. 438): [first, vel]; the page can switch (Q12)
function forms(text, voice) {
  const a = fixed(text, voice), b = fixed(text, voice, {vel: true});
  return a ? (b ? [a, b] : [a]) : null;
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
// the voice letters as the Missal prints them (M39 p. 141: red C, S, ✠ before the words, no period), quiet: C and S in red
// small capitals, the cross as the character itself (<sp>+</sp> drew a dagger); the page draws the cross smaller with
// fonts/hw-cross.ttf (style.css, .hw-pp-chant)
const SIGN = {C: '<sc>c.</sc>', X: '✠', S: '<sc>s.</sc>', L: ''};   // periods after C and S: Joseph, 2 Dec 2026
// members: [{r: member result, bar: ',' | ';' | ':' | '::' (default ':'), sign: true to print the voice letter}]
function score(members, header) {
  header = header || {};
  let g = '', clef = null;
  members.forEach(m => {
    const r = m.r || m;
    if (r.clef !== clef) { g += (g ? ' ' : '') + '(' + r.clef + ')'; clef = r.clef; }
    const sign = m.sign && SIGN[r.voice] ? SIGN[r.voice] + ' ' : '';
    // bar 'none': a member that the paragraph cuts in two (sung through, no bar at the paragraph's end)
    g += ' ' + sign + r.gabc + (m.bar === 'none' ? '' : ' (' + (m.bar || r.bar || ':') + ')');
  });
  const head = Object.assign({name: 'Passio', book: SRC + ', pp. 435-440',
    commentary: 'set to the Dominican Passion tones, Processionarium O.P. 1913, pp. 435-440'}, header);
  return Object.keys(head).map(k => k + ':' + String(head[k]).replace(/;/g, ',') + ';').join('\n') + '\n%%\n' + g.trim() + '\n';
}

module.exports = {chronista, christus, turba, fixed, forms, lamentation, lamTone, sing, score, syls, render, FIXED, LAM, key};
