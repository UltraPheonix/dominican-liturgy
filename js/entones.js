/* The Office sung in English (BETA, for practice): the psalms, lessons, chapters, prayers, versicles and blessings on the common tones
   of the Order, by the English stresses (js/entone.js). Joseph, 23 Dec 2026: "when the psalms and readings are in English for the
   office they still should have chant, we literally have a tool for that". The Order's books give these tones for the Latin; the
   English is our adaptation of them. What has a melody of its own (antiphons, hymns, responsories, the Te Deum, Benedicámus) has
   none in English and stays in letters.
   OPEnTones.gabc(seg, la, en, ctx): the English of a piece js/tones.js segments() found in the Latin lines; null = leave it in letters. */
(function () {
  'use strict';
  var P = window.OPPsalm;
  function plain(s) { return String(s || '').replace(/<[^>]+>/g, '').replace(/[✠✙]/g, '').replace(/\s+/g, ' ').trim(); }
  function body(l) { return plain(String(l || '').replace(/^\s*<r>[^<]*<\/r>\s*/, '')); }
  function syl(t) { return P.analyseEn(plain(t).replace(/[()]/g, '')); }
  function out(s, n) { return s.map(function (x, i) { return x.t + '(' + n[i] + ')' + (x.last ? ' ' : ''); }).join('').trim(); }
  // notes from both ends: `a` on the first syllables, `z` on the last, `mid` between
  function ends(t, a, mid, z) {
    var s = syl(t), n = s.map(function () { return mid; }), i;
    for (i = 0; i < a.length && i < s.length; i++) n[i] = a[i];
    for (i = 0; i < z.length && i < s.length; i++) n[s.length - 1 - i] = z[z.length - 1 - i];
    return out(s, n);
  }
  // a cadence on the last accent (as js/tones.js recite); a stressed last syllable takes the notes after it as one neume
  function recite(t, cad, tail) {
    var s = syl(t), L = s.length, v = 0, c, f, i;
    if (!L) return '';
    if (!cad) { f = {notes: s.map(function () { return 'h'; })}; }
    else {
      c = P.parseCadence(cad);
      if (s[L - 1].acc) { v = c.accs[c.accs.length - 1].after.length; for (i = 0; i < v; i++) s.push({t: '', word: -1, first: true, last: true, acc: false, mono: true}); }
      f = P.fit(s, c, 'h');
      if (v) { f.notes[L - 1] = f.notes.slice(L - 1).join(''); f.notes.length = L; s.length = L; }
    }
    if (tail) { var q = tail.split(' '); for (i = 0; i < q.length && i < s.length; i++) f.notes[s.length - q.length + i] = q[i]; }
    return out(s, f.notes);
  }
  var FLEX = "'h fr f", ELEV = "g f 'h hr h", AMEN = '<sp>R/</sp>. A(g)men.(h) (::)';
  function V(g) { return '<sp>V/</sp>. ' + g + ' (::)'; }
  function R(g) { return '<sp>R/</sp>. ' + g + ' (::)'; }
  function thanks(t) { return R(ends(t || 'Thanks be to God.', [], 'g', ['h'])); }
  function chapter(t) {
    var ms = (plain(t).match(/[^:;?]+[:;?]?/g) || []).map(function (x) { return x.trim(); }).filter(Boolean), g = '';
    ms.forEach(function (m, i) { var b = ms.length - 1 - i; g += recite(m, b % 2 ? ELEV : FLEX) + (b === 0 ? ' (::) ' : b % 2 ? ' (:) ' : ' (;) '); });
    return g;
  }
  // two clauses, each to a flexio: at the comma nearest the middle, else at a word that opens a phrase
  function halves(t) {
    var w = plain(t).split(' '), best = -1, bd = 1e9, half = w.length / 2;
    [/[,;:]$/, null].some(function (re) {
      for (var i = 1; i < w.length - 2; i++) {
        var ok = re ? re.test(w[i]) : /^(and|vouchsafe|may|grant|in|to|with|who|be|of|that|unto|by|our)$/i.test(w[i + 1]);
        if (ok && Math.abs(i + 1 - half) < bd && Math.abs(i + 1 - half) <= w.length / 3.2) { bd = Math.abs(i + 1 - half); best = i + 1; }
      }
      return best > 0;
    });
    if (best < 0) best = Math.ceil(half);
    return [w.slice(0, best).join(' '), w.slice(best).join(' ')];
  }
  function blessing(t) { var h = halves(t); return recite(h[0], FLEX) + ' (;) ' + recite(h[1], FLEX) + ' (::) ' + AMEN; }
  function jube(t) { return V(ends(t, ['g'], 'h', ['f', 'g', 'c'])); }
  function tuAutem(t) { var h = halves(t); return V(recite(h[0], FLEX) + ' (,) ' + ends(h[1], [], 'h', ['f', 'g', 'c'])); }
  var TU = /\s*(But (?:do )?thou,? O Lord,? have mercy (?:up)?on us\.?)\s*$/i;
  function greeting(la, v, r, sol) {
    if (/^Dóminus/.test(la)) return sol ? V(ends(v, ['g'], 'h', ['gh', 'hg'])) + ' ' + R(ends(r, ['g'], 'h', ['g', 'h', 'h']))
      : V(ends(v, [], 'h', ['f'])) + ' ' + R(ends(r, [], 'g', ['h']));
    return sol ? V(ends(v, ['g'], 'h', ['g', 'h', 'hg'])) + ' ' + R(ends(r, ['g'], 'h', ['g', 'g', 'h', 'h']))
      : V(ends(v, [], 'h', ['f'])) + ' ' + R(ends(r, [], 'h', ['f', 'g', 'g']));
  }
  function bad(x) { return !x || /in preparation/i.test(x); }
  function gabc(g, la, en, ctx) {
    var M = window.OPMassTones, L = [], E = [], i, t, g0 = '';
    for (i = g.s; i < g.e; i++) { if (g.kind === 'or' && /^<n>/.test(la[i])) continue; if (bad(en[i]) && plain(la[i])) return null; L.push(la[i]); E.push(en[i]); }
    if (!window.OPEnglish || !M || !M.orationProcEn) return null;
    if (g.kind === 'cap') {
      if (E.length !== 2) return null;
      if ((t = TU.exec(plain(E[0])))) return M.lessonProcEn(plain(E[0]).slice(0, t.index).trim(), {end: 'term'}) + ' ' + tuAutem(t[1]) + ' ' + thanks(body(E[1]));      // the short lesson of Compline
      return '(f3) ' + chapter(E[0]) + thanks(body(E[1]));
    }
    if (g.kind === 'les') {
      var ti = /^<r>([^<]*)<\/r>$/.exec(L[0].trim()), e0 = plain(E[0]), tu = null, r = '';
      if (ti) return M.lessonProcEn(e0, {end: 'term'});
      if (/^<r>℣/.test(L[0])) return '(f3) ' + tuAutem(body(E[0])) + (E[1] ? ' ' + thanks(body(E[1])) : '');
      if ((t = TU.exec(e0))) { tu = t[1]; e0 = e0.slice(0, t.index).trim(); }
      else if (/Tu autem/.test(L[0]) && !/^Tu autem/.test(plain(L[0]))) return null;      // the English has no Tu autem here
      if (e0) r = M.lessonProcEn(e0.replace(/\s*\([^)]*\)/g, ''), {end: /<sp>V|Tu\(/.test(g.gabc) ? 'term' : 'semi'});
      if (tu) r = (r || '(f3)') + ' ' + tuAutem(tu);
      if (E.length > 1 && /Deo grátias/.test(plain(L[E.length - 1]))) r += ' ' + thanks(body(E[E.length - 1]));
      return r || null;
    }
    if (g.kind === 'bl') {
      if (E.length !== 3) return null;
      return '(f3) ' + jube(body(E[0])) + ' ' + blessing(body(E[1]));
    }
    if (g.kind === 'or') {
      var k = 0, pre = '', orem = false, txt = [];
      if (/^<r>℣/.test(L[0])) { pre = greeting(body(L[0]), body(E[0]), body(E[1]), ctx.solemn) + ' '; k = 2; }
      if (/^(<c>O<\/c>)?r[ée]mus|^Orémus/i.test(plain(L[k])) ) { orem = true; k++; }
      for (; k < L.length && !/^<r>℟/.test(L[k]); k++) if (plain(E[k])) txt.push(plain(E[k]));
      if (!txt.length) return null;
      return '(f3) ' + pre + M.orationProcEn(txt.join(' '), {tone: ctx.solemn ? 'mass' : 'hours', oremus: orem}).replace(/^\(f3\) /, '');
    }
    if (g.kind === 'vs' && E.length === 1 && (t = /^(.*?mercy\.)\s*(.*?mercy\.)\s*(.*?mercy\.)$/.exec(plain(E[0])))) {      // the Kyrie of the Preces
      return '(f3) ' + ends(t[1], [], 'h', ['i']) + ' (::) ' + ends(t[2], [], 'h', ['i']) + ' (,) ' + ends(t[3], [], 'h', ['hg', 'g']) + ' (::)';
    }
    if (g.kind === 'vs') {
      if (E.length !== 2 || !/^<r>℣/.test(L[0])) return null;
      t = body(L[0]);
      if (/^(Dóminus vobíscum|Dómine,? exáudi)/.test(t)) return '(f3) ' + greeting(t, body(E[0]), body(E[1]), ctx.solemn);
      var tail = /hGFE/.test(g.gabc) ? 'g hGFE/fg/hg' : null, cad = tail ? null : FLEX;
      return '(f3) ' + V(recite(body(E[0]), cad, tail)) + ' ' + R(recite(body(E[1]), cad, tail));
    }
    if (g.kind === 'inc') {
      t = body(L[0]);
      if (/^Dómine,? lábia/.test(t)) return '(f3) ' + V(ends(body(E[0]), [], 'h', ['g', 'g', 'h'])) + ' ' + R(ends(body(E[1]), [], 'h', ['g', 'h']));
      if (/^Convérte nos/.test(t)) return '(f3) ' + V(ends(body(E[0]), [], 'h', ['g', 'h'])) + ' ' + R(ends(body(E[1]), [], 'h', ['g', 'h']));
      if (/^Ad[ij]utórium/.test(t)) return '(f3) ' + V(recite(body(E[0]), FLEX)) + ' ' + R(recite(body(E[1]), FLEX));
      // (rubrics that stand between the lines are drawn by the page over the score)
      var D = E.filter(function (x, q) { return !/^<n>/.test(L[q]) && plain(x); }), DL = L.filter(function (x) { return !/^<n>/.test(x) && plain(x); }), al = '', gl;
      g0 = '';
      while (DL.length > 1 && /^Deus ?✠? ?in ad[ij]/.test(body(DL[0]))) {
        g0 += V(ends(body(D[0]), [], 'h', ['g', 'h'])) + ' ' + R(ends(body(D[1]), [], 'h', ['g', 'h'])) + ' '; D.splice(0, 2); DL.splice(0, 2);
      }
      if (DL.length && /^(Allelúia|Laus tibi)/.test(plain(DL[DL.length - 1]))) { al = plain(D.pop()); DL.pop(); }
      if (D.length) {
        gl = D.map(body).join(' ').replace(/\s*\*\s*/g, ' ');
        var m = /^(Glory be to the Father,? and to the Son),?\s*(and to the Holy Ghost)[.,]?\s*(As it was in the beginning, is now),?\s*(and ever shall be, world without end)\.\s*(Amen)\.?$/i.exec(gl);
        if (!m) return null;
        g0 += ends(m[1] + ',', [], 'h', ['g', 'g']) + ' (,) ' + ends(m[2] + '.', [], 'g', ['h']) + ' (:) ' + ends(m[3] + ',', [], 'h', ['g']) + ' (,) ' + ends(m[4] + '.', ['g', 'g'], 'h', []) + ' A(h)men.(g) (::) ';
      }
      if (al) {
        var h = /^(.*?),?\s*((?:O )?King\b.*)$/i.exec(al);
        if (/^Al/.test(al)) g0 += 'Al(h)le(hi)lu(hg)ia.(g) (::)';
        else if (h) g0 += ends(h[1] + ',', [], 'h', ['g', 'g']) + ' (,) ' + ends(h[2], ['g', 'g'], 'h', ['g', 'g']) + ' (::)';
        else return null;
      }
      return g0 ? '(f3) ' + g0.trim() : null;
    }
    return null;
  }
  window.OPEnTones = {gabc: gabc, _: {chapter: chapter, blessing: blessing, ends: ends, recite: recite, halves: halves}};
})();
