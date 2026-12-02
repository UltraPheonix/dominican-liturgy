// The solemn Preface tone of the Missale O.P. (1939), Appendix, applied to words that the book does not notate
// (Joseph, 2 Dec 2026: the font-blessing Preface "adapted", every choice documented for him to check).
// The formulas are read from the printed solemn Prefaces of the Appendix (de Cruce pp. 7-8, read note by note on the
// scan; Communis, Paschalis, de Trinitate: the proofed transcriptions gabc/op-m39-praef-*-solemn.gabc), f3 clef, tenor h:
//  MEDIANT member (ends with a half bar): the syllable before the last accent gf, the accent fg, the syllables after it g;
//    the syllable two before the accent g if it is unaccented, h if it carries a (primary or secondary) accent or is a
//    monosyllable: æ(h)tér(h)ne(gf) Dé(fg)us(g); con(h)sti(g)tu(gf)í(fg)sti(g); o(h)ri(g)e(gf)bá(fg)tur(g);
//    Do(h)mi(h)na(h)ti(gf)ó(fg)nes(g); vin(h)ce(gf)ré(fg)tur(g); de(h)pre(gf)cá(fg)mur(g); et(h) Ar(gf)chán(fg)ge(g)lis(g).
//    The rest of the member on the tenor h.
//  FINAL member (ends a period, full bar): the three syllables before the last accent fe, ef, g; the accent fg; the
//    syllables after it f: Dó(fe)mi(ef)num(g) nó(fg)strum(f); tre(g)munt(fe) Po(ef)te(g)stá(fg)tes(f);
//    ti(g)ó(fe)ne(ef) con(g)cé(fg)le(f)brant(f). The rest of the member on g, with gh on the accent of the word just
//    before the word that holds the fe: per(g) Chrí(gh)stum(g) Dó(fe)...; só(gh)ci(g)a(g) ex(g)sul(g)ta(g)ti(g)ó(fe)...;
//    si(gh)ne(g) fí(fe)ne(ef); et(f) in(g) ma(g)je(g)stá(gh)te(g) a(g)do(g)ré(fe)tur(ef).
//  INTONATION (a member that opens a sentence or a new clause): in a mediant member the syllables before its first
//    accent (a monosyllable counting as one) on f, that accent on h (Qui(f) sa(f)lú(h)tem; et(f) qui(h); ut(f) ún(h)de;
//    Per(f) quem(h)); if the first syllable is the accent of a longer word, it on f and the next on h (Ip(f)se(h); hym(f)num(h)); in a final member only its first
//    syllable on f, then g (sed(f) in(g) u(g)ní(gh)us; et(f) in(g) ma(g)je(g)stá(gh)te; qui(f) non(g) ces(g)sant).
// Where the members fall (which commas take a mediant, which members end a period) is the editor's choice in the
// printed Prefaces; for new words it is chosen here by the sense and listed member by member in the note.
'use strict';
const path = require('path');
globalThis.window = globalThis.window || globalThis;
const P = require(path.resolve(__dirname, '..', '..', 'js', 'psalm.js'));
const ACUTE = /[áéíóúýǽÁÉÍÓÚÝǼ]/;
function syls(text) {
  const out = [];
  text.trim().split(/\s+/).forEach(w => {
    if (!/[A-Za-zÀ-ÿǼǽ]/.test(w)) return;
    const parts = P.syllabify(w), n = parts.length;
    let acc = -1;
    parts.forEach((p, i) => { if (ACUTE.test(p)) acc = i; });
    if (acc < 0 && n === 2) acc = 0; else if (acc < 0 && n >= 3) acc = n - 3;
    const wi = out.length ? out[out.length - 1].word + 1 : 0;
    // secondary accents: from the start of the word on alternate syllables, not next to the tonic
    parts.forEach((p, i) => out.push({t: p, word: wi, mono: n === 1, acc: i === acc, sec: acc >= 2 && i % 2 === 0 && i <= acc - 2, n: 'h'}));
  });
  return out;
}
function lastAcc(s) {
  const L = s.length;
  if (s[L - 1].mono && L >= 2) {   // a final monosyllable: the accent of the word before (Rome 1965, § IV c, as js/psalm.js)
    if (s[L - 2].mono) return L - 2;
  }
  for (let i = L - 1; i >= 0; i--) if (s[i].acc) return i;
  return Math.max(0, L - 2);
}
function firstAcc(s) { for (let i = 0; i < s.length; i++) if (s[i].acc || s[i].mono && i > 0 && s[i].word !== s[0].word && false) return i; return 0; }
function render(s) {
  let g = '';
  s.forEach((x, i) => { g += x.t + '(' + x.n + ')' + (i + 1 < s.length && s[i + 1].word !== x.word ? ' ' : ''); });
  return g.trim();
}
// one member: type 'med' | 'final' | 'recto'; int: intonation
function member(text, type, int) {
  const s = syls(text), L = s.length, A = lastAcc(s), why = [];
  if (type === 'recto') { s.forEach(x => { x.n = 'h'; }); }
  if (type === 'med') {
    s.forEach(x => { x.n = 'h'; });
    if (A < 1) throw new Error('mediant without a syllable before the accent: ' + text);
    s[A].n = 'fg'; s[A - 1].n = 'gf';
    for (let i = A + 1; i < L; i++) s[i].n = 'g';
    if (A >= 2) { const x = s[A - 2]; x.n = (x.acc || x.sec || x.mono) ? 'h' : 'g'; why.push('A-2 "' + x.t + '" ' + x.n); }
  }
  if (type === 'final') {
    s.forEach(x => { x.n = 'g'; });
    s[A].n = 'fg';
    for (let i = A + 1; i < L; i++) s[i].n = 'f';
    if (A >= 1) s[A - 1].n = 'g';
    if (A >= 2) s[A - 2].n = 'ef';
    if (A >= 3) {
      s[A - 3].n = 'fe';
      const w3 = s[A - 3].word, prevW = w3 - 1;
      const k = s.findIndex(x => x.word === prevW && x.acc && !x.mono);
      if (k >= 0 && k < A - 3) { s[k].n = 'gh'; why.push('gh on "' + s[k].t + '"'); }
    } else why.push('short: ' + (A < 2 ? 'no fe/ef' : 'no fe'));
  }
  if (int) {
    if (type === 'final') { if (s[0].n === 'g') s[0].n = 'f'; }
    else {
      // the first syllable on f; if it is the accent of a word of several syllables, the next on h (Ip(f)se(h),
      // hym(f)num(h)); otherwise f up to the next accent, a monosyllable counting as one (Qui(f) sa(f)lú(h)tem;
      // et(f) qui(h); Per(f) quem(h); cum(f)que(f) óm(h)ni). Printed exceptions: sed(f) in(f) hac(h); Ché(f)ru(f)bim(h).
      if (s[0].acc && !s[0].mono) { if (s[0].n === 'h') s[0].n = 'f'; }
      else {
        let fa = s.findIndex((x, i) => i >= 1 && (x.acc || x.sec || x.mono));
        if (fa < 0) fa = L;
        for (let i = 0; i < fa; i++) if (s[i].n === 'h') s[i].n = 'f';
      }
    }
  }
  return {gabc: render(s), why: why.join('; '), syl: s};
}
module.exports = {member, syls};
