/* English syllables and stress for the English adaptation of the Dominican reading tone (BETA, for practice).
   The rite sings the readings in Latin; no Dominican book before 1962 gives a tone for English. This file only says
   where the English stresses fall, so that the Dominican tone of the Epistle and the Gospel (js/mtones.js,
   OPMassTones.readingProcEn) can place its cadences on them exactly as it places them on the Latin accents.
   Data: data/en_stress.js (window.EN_STRESS, built by tools/enchant/build_stress.py from the CMU Pronouncing
   Dictionary, with hand overrides for Douay archaisms and names). A word not listed is split into vowel groups.
   OPEnglish.syls(text) returns the same syllable records as the Latin syls() of js/mtones.js:
     {t, w (word index), a (accented), mono, heb:false, h3:false, first, last, wa (accent index), wn, wi, sec}. */
(function () {
  'use strict';
  var root = typeof self !== 'undefined' ? self : globalThis;
  // words with no stress of their own: they lean on the next word, as the Latin prepositions and pronouns do
  // (Harrison p. 74; the tone's own list of "quæ ex se accentum non habent", Proc. p. 416)
  var UNSTR = /^(a|an|the|of|to|in|on|at|by|for|from|with|and|or|nor|but|if|as|than|that|so|be|been|is|am|are|was|were|art|wast|i|he|she|it|we|they|him|her|his|its|me|my|us|our|thee|thy|ye|you|your|them|their|shall|shalt|will|wilt|would|should|may|might|can|could|must|hath|have|has|had|doth|dost|do|does|did|o|unto|into|upon|which|who|whom|whose)$/;
  function key(w) { return String(w).toLowerCase().replace(/[^a-z']/g, '').replace(/^'+|'+$/g, ''); }
  // a word not in the data: vowel groups, a silent final e dropped; the stress on the first syllable of two, else
  // the antepenult (the commonest English pattern); it is listed in tools/check/out/en_fallback.txt when it is in a reading
  var ONSET = /^(bl|br|cl|cr|dr|fl|fr|gl|gr|pl|pr|sc|sk|sl|sm|sn|sp|st|tr|tw|th|ch|sh|ph|wh|qu|wr|kn|str|spr|scr|thr|shr|squ|spl)$/;
  function guess(k) {
    var m = k.match(/[^aeiouy]*[aeiouy]+[^aeiouy]*/g) || [k];
    if (m.length > 1 && /^[^aeiouy]*e$/.test(m[m.length - 1]) && !/le$/.test(k)) { var z = m.pop(); m[m.length - 1] += z; }
    // a single consonant between two vowel groups opens the next syllable (pa-per, not pap-er); of two or more, the longest
    // that can begin an English syllable goes on (vil-lage, op-po-site, Beth-phage, not vill-age, opp-o-site, Bethph-age:
    // Joseph, 5 Dec 2026, "the booklets look really messy")
    for (var i = 0; i < m.length - 1; i++) {
      var c = /[^aeiouy]+$/.exec(m[i]);
      if (!c || !/^[aeiouy]/.test(m[i + 1])) continue;
      var cc = c[0], mv = cc.length === 1 ? 1 : 0;
      if (!mv) { for (var L = Math.min(3, cc.length - 1); L >= 2; L--) if (ONSET.test(cc.slice(-L))) { mv = L; break; } if (!mv) mv = /(ck|ng|x)$/.test(cc) ? 0 : 1; }
      if (mv) { m[i] = m[i].slice(0, -mv); m[i + 1] = cc.slice(-mv) + m[i + 1]; }
    }
    var n = m.length;
    return {parts: m, a: n <= 2 ? 0 : n - 3, sec: -1};
  }
  function look(k) {
    var E = root.EN_STRESS || {}, v = E[k];
    if (!v) {
      // the stem with an English ending: believeth, cometh, sayest
      var s = /^(.*?)(eth|est)$/.exec(k);
      if (s && s[1].length > 1 && (E[s[1]] || E[s[1] + 'e'])) {
        var b = look(E[s[1]] ? s[1] : s[1] + 'e'), ps = b.parts.slice();
        if (!E[s[1]]) ps[ps.length - 1] = ps[ps.length - 1].slice(0, -1);   // believe + eth = believ-eth
        return {parts: ps.concat([s[2]]), a: b.a, sec: b.sec};
      }
      return /[aeiouy].*[^e]*[aeiouy]/.test(k) ? guess(k) : {parts: [k], a: 0, sec: -1};
    }
    if (v === 1) return {parts: [k], a: 0, sec: -1};
    var x = v.split('|');
    return {parts: x[0].split('-'), a: +x[1], sec: x[2] !== undefined ? +x[2] : -1};
  }
  // split the written word (capitals, punctuation, apostrophes) at the syllables of its key
  function split(w, parts) {
    var out = [], i = 0, cur = '', pi = 0, left = parts[0].length;
    for (; i < w.length; i++) {
      var ch = w.charAt(i), isL = /[A-Za-z']/.test(ch) && (ch !== "'" || /[A-Za-z]/.test(w.charAt(i + 1)) && /[A-Za-z]/.test(w.charAt(i - 1)));
      if (isL && left === 0 && pi < parts.length - 1) { out.push(cur); cur = ''; pi++; left = parts[pi].length; }
      cur += ch;
      if (isL) left--;
    }
    out.push(cur);
    while (out.length < parts.length) out.push('');
    // empty pieces (punctuation only) join the one before
    return out.filter(function (p) { return p !== ''; });
  }
  function syls(text) {
    var words = String(text).trim().split(/\s+/).filter(function (w) { return /[A-Za-z]/.test(w); }), out = [];
    words.forEach(function (w, wi) {
      var k = key(w), L = look(k), parts = L.parts.length > 1 ? split(w, L.parts) : [w];
      // a hyphened word (seventy-two, Bar-jona, long-lived): each half by itself, the stress on the last half's
      var hy = /^[^-]*[A-Za-z][^-]*(-[^-]*[A-Za-z][^-]*)+$/.test(w);
      if (hy) {
        var halves = w.split('-'), ps = [], accH = 0, secH = -1;
        halves.forEach(function (h, hi) {
          var kh = key(h), Lh = look(kh), ph = Lh.parts.length > 1 ? split(h, Lh.parts) : [h];
          if (hi < halves.length - 1) ph[ph.length - 1] += '-';
          if (hi === halves.length - 1) accH = ps.length + Math.min(Lh.a, ph.length - 1);
          else if (ph.length) secH = ps.length + Math.min(Lh.a, ph.length - 1);
          ps = ps.concat(ph);
        });
        parts = ps; L = {parts: ps, a: accH, sec: accH - secH >= 2 ? secH : -1};
      }
      var n = parts.length, acc = n === 1 ? (UNSTR.test(k) ? -1 : 0) : Math.min(L.a, n - 1), sec = n > 1 ? L.sec : -1;
      parts.forEach(function (p, i) {
        out.push({t: p, w: wi, a: i === acc, mono: n === 1, heb: false, h3: false, first: i === 0, last: i === n - 1,
          wa: acc, wn: n, wi: i, sec: sec});
      });
    });
    return out;
  }
  root.OPEnglish = {syls: syls, look: look, key: key};
})();
