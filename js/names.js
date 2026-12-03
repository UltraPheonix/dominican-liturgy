// The Pope's and the local bishop's names where the liturgy prints "N." for them (Joseph, 2 Dec. 2026: "put the local
// bishop's name in ... everything, even the Office"): the Canon ("una cum famulo tuo Papa nostro N. et Antistite nostro N."),
// the Exsultet and the Good Friday prayers, the Office's "Orémus pro Pontífice nostro N.", the prayer for the Pope or the
// Bishop. The bishop is the one the yearly Ordo names for the diocese chosen in Options (data/bishops.js, from the Ordo's
// "Die installationis ..."); with no diocese chosen his name stays N. In chant the Pope's name is sung too (Joseph, RULINGS.md
// 3 Dec 2026 09:05: "the chant sings the Pope's name too (as the text already does), not N."): gabc() below, applied by
// js/app.js renderInto (Mass, Holy Week, booklets) and by processions.html (tools/proc/build_proc.py RENDER). The bishop's
// name in chant is sung too (Joseph, RULINGS.md 3 Dec 2026 14:12, answer 6: "sing the Bishop's name too (like the Pope's)"):
// the Exsultet's "Antístite nostro N.", when a diocese is chosen in Settings (else N. stays).
(function () {
  'use strict';
  // the Pope: Leo XIV, elected 8 May 2025. A new Pope is changed here only: the cases, and their syllables for the chant
  // (hyphens between syllables, a space between words, the accent written: e.g. 'Io-án-ne Pau-lo')
  var POPE = {since: new Date(2025, 4, 8), abl: 'Leóne', acc: 'Leónem', dat: 'Leóni', en: 'Leo',
    syl: {abl: 'Le-ó-ne', acc: 'Le-ó-nem', dat: 'Le-ó-ni'}};
  // English forms of the Christian names the Ordo gives in Latin
  var EN = {Andreas: 'Andrew', Alexandrus: 'Alexander', Georgius: 'George', Alexander: 'Alexander', Salvator: 'Salvatore', Iosephus: 'Joseph', Josephus: 'Joseph',
    Paulus: 'Paul', Franciscus: 'Francis', Ansgarius: 'Oscar', Stephanus: 'Stephen', Carolus: 'Charles', Henricus: 'Henry', Michaël: 'Michael',
    Michael: 'Michael', Jacobus: 'James', Iacobus: 'James', Edwardus: 'Edward', Gullielmus: 'William', Gulielmus: 'William', Robertus: 'Robert',
    Christopherus: 'Christopher', Ronaldus: 'Ronald', Barrius: 'Barry', Blaisius: 'Blase', Samuel: 'Samuel', Bernardus: 'Bernard',
    Ioannes: 'John', Radulphus: 'Ralph', Timothæus: 'Timothy', Donaldus: 'Donald', Thomas: 'Thomas', Gustavus: 'Gustavo', Daniel: 'Daniel',
    Lodovicus: 'Luis', Sheltonus: 'Shelton', Shelton: 'Shelton', Michëel: 'Michael', Mitchellus: 'Mitchell'};
  // the Latin cases of a Christian name from its genitive
  function decline(g) {
    if (/ii$/.test(g)) { var s = g.slice(0, -2); return {nom: s + 'ius', abl: s + 'io', acc: s + 'ium'}; }
    if (/æ$/.test(g)) { s = g.slice(0, -1); return {nom: s + 'as', abl: s + 'a', acc: s + 'am'}; }     // Andreæ, Thomæ
    if (/is$/.test(g)) { s = g.slice(0, -2); var nom = /Leon$/.test(s) ? 'Leo' : /(el|ël|tor|ton)$/.test(s) ? s : s + 'es'; return {nom: nom, abl: s + 'e', acc: s + 'em'}; }
    if (/i$/.test(g)) { s = g.slice(0, -1); return {nom: s + 'us', abl: s + 'o', acc: s + 'um'}; }
    return {nom: g, abl: g, acc: g};          // David, Bruce, Earl: as written
  }
  // the syllables of a Latin name, for the chant (hyphens between them), in the books' way of dividing: a single consonant
  // goes with the vowel after it, of two the first stays, of three the last two go on (An-sga-ri-o), a mute with l or r,
  // ch, ph, th, gn, and s with a consonant go together (as the chant books divide no-stro, An-tí-sti-te, Chri-sto-phe-ro); æ, œ, au are one vowel, ë is a vowel of its own; i or j before a vowel at the start of the
  // name, or between vowels, is a consonant. Names that the Ordo gives undeclined (English) are written as they are sung.
  var SYL_AS_IS = {Earl: 'Earl', Bruce: 'Bruce', David: 'Da-vid'};
  function syllables(w) {
    if (SYL_AS_IS[w]) return SYL_AS_IS[w];
    var V = /[aeiouyæœëáéíóúýǽ]/i, ch = w.split(''), units = [], i = 0;
    while (i < ch.length) {   // vowels (diphthongs as one) and consonants
      var c = ch[i], n = ch[i + 1] || '', lc = c.toLowerCase();
      var cons = !V.test(c) || ((lc === 'i' || lc === 'j') && V.test(n) && (i === 0 || V.test(ch[i - 1] || ''))) ||
        (lc === 'u' && /[qg]/i.test(ch[i - 1] || '') && V.test(n) && lc !== n);
      if (!cons && /^(au|ae|oe)$/i.test(c + n)) { units.push({v: true, s: c + n}); i += 2; continue; }
      units.push({v: !cons, s: c}); i++;
    }
    var out = [], cur = '', pend = '';
    units.forEach(function (u) {
      if (!u.v) { pend += u.s; return; }
      if (!cur && !out.length) { cur = pend + u.s; pend = ''; return; }
      var p = pend.toLowerCase(), keep = '', go = pend;
      if (p.length === 2 && !/^([bcdgpt][lr]|ch|ph|th|gn|qu|s[bcdgmnpqt])$/.test(p)) { keep = pend.slice(0, 1); go = pend.slice(1); }
      else if (p.length >= 3) { keep = pend.slice(0, p.length - 2); go = pend.slice(-2); }
      out.push(cur + keep); cur = go + u.s; pend = '';
    });
    out.push(cur + pend);
    return out.join('-');
  }
  function bishop() {
    var d = '', on = false;
    try { d = localStorage.getItem('diocese') || ''; on = /^US-/.test(localStorage.getItem('province') || ''); } catch (e) {}
    var b = on && d && window.BISHOPS && window.BISHOPS[d];
    if (!b) return null;
    var parts = b.gen.split(/\s+/), first = parts[0], k = decline(first);
    // the Christian name only, as in the Canon ("Antístite nostro Ansgário"; Joseph, 2 Dec.: "just the first name")
    var en = EN[k.nom] || k.nom;
    return {abl: k.abl, acc: k.acc, en: en.replace(/\s+/g, ' ').trim(), arch: b.arch, syl: {abl: syllables(k.abl)}};
  }
  function pope(d) { return (!d || d >= POPE.since) ? POPE : null; }
  // replace in one string; d = the date of the liturgy, if known
  function fill(s, d) {
    if (!s || s.indexOf('N.') < 0) return s;
    var p = pope(d), b = bishop();
    if (p) s = s.replace(/(Papa|Pontífice|Pontifice) nostro (<[^>]+>)?N\.(<\/[^>]+>)?/g, function (m, w, a, z) { return w + ' nostro ' + (a || '') + p.abl + (z || ''); })
                .replace(/(Pope|Pontiff),? (<[^>]+>)?N\.(<\/[^>]+>)?/g, function (m, w, a, z) { return w + ' ' + (a || '') + p.en + (z || ''); })
                .replace(/\bN\.( our Pope)/g, p.en + '$1')
                // the prayer for the Pope, "Deus ómnium fidélium pastor et rector" (Missale O.P. 1939, Orationes ad diversa 6,
                // data/addiv.js; Processionarium O.P. 1913, p. 134): "fámulum tuum N. quem pastórem", "Your servant N., whom"
                .replace(/(fámulum|famulum) tuum (<[^>]+>)?N\.(<\/[^>]+>)?(,?\s+quem\s+[Pp]ast)/g, function (m, w, a, z, q) { return w + ' tuum ' + (a || '') + p.acc + (z || '') + q; })
                .replace(/(Your|Thy) servant (<[^>]+>)?N\.(<\/[^>]+>)?(,?\s+whom (You|Thou) ha(ve|st) willed)/g, function (m, w, a, z, q) { return w + ' servant ' + (a || '') + p.en + (z || '') + q; });
    // the dative, "Pontífici nostro N." (the Litany's prayer, 25 Apr., Rogations)
    if (p) s = s.replace(/(Pontífici|Pontifici) nostro (<[^>]+>)?N\.(<\/[^>]+>)?/g, function (m, w, a, z) { return w + ' nostro ' + (a || '') + p.dat + (z || ''); });
    if (b) s = s.replace(/(Antístite|Antistite) nostro (<[^>]+>)?N\.(<\/[^>]+>)?/g, function (m, w, a, z) { return w + ' nostro ' + (a || '') + b.abl + (z || ''); })
                .replace(/([Bb]ishop),? (<[^>]+>)?N\.(<\/[^>]+>)?/g, function (m, w, a, z) { return w + ' ' + (a || '') + b.en + (z || ''); })
                .replace(/\bN\.( our Bishop)/g, b.en + '$1');
    return s;
  }
  // ------------------------------------------------------------------------------------------------ the chant
  // The Pope's name sung where the chant sings N. for him, each formula with the notes its book gives N.:
  //  - Good Friday, the solemn prayer for the Pope (gabc/op-hw-quad6f-06; Missale O.P. 1939, p. 172, "Papa nostro N."; the
  //    flex sign after N. in the Triduum O.P. 1927, p. 191): the flexio of the tone of the orations (Processionarium O.P.
  //    1913, pp. 404-406: "FLEXIO ... the syllables after the last accent to MI", js/mtones.js flexO): the name on the
  //    reciting note to its last accent, the syllables after it a step lower: Le(h)ó(h)ne;(g)
  //  - the Exsultet (gabc/op-exsultet-5; Officium Hebdomadæ Sanctæ O.P. 1927, p. 267: "Papa nostro N." under three notes on
  //    the reciting note): each syllable on the reciting note: Le(h)ó(h)ne(h)
  //  - the processions' prayer for the Pope (tools/proc/gabc/ex_papa; Processionarium O.P. 1913, p. 134: "fámulum tuum N.
  //    quem", N. on the reciting note): the accusative, each syllable on it: Le(h)ó(h)nem(h)
  //  - the Bishop in the Exsultet (gabc() below; Joseph 3 Dec 14:12, answer 6)
  // Only these contexts are touched; any other N. (a Saint, the King) stays as printed.
  function gsyl(w) { return w.split(' ').map(function (x) { return x.split('-'); }); }
  function accIn(word) { for (var i = word.length - 1; i >= 0; i--) if (/[áéíóúýǽ]/.test(word[i])) return i; return word.length >= 2 ? word.length - 2 : 0; }
  function sung(w, note, low, punct) {
    var W = gsyl(w), last = W.length - 1, a = accIn(W[last]);
    return W.map(function (word, wi) {
      return word.map(function (sy, si) {
        var n = low && wi === last && si > a ? low : note;
        return sy + (wi === last && si === word.length - 1 ? punct || '' : '') + '(' + n + ')';
      }).join('');
    }).join(' ');
  }
  var below = function (n) { return String.fromCharCode(n.charCodeAt(0) - 1); };
  function gabc(g, d) {
    var p = pope(d === undefined && window.OPNamesDate ? window.OPNamesDate() : d);
    if (!g || g.indexOf('N.') < 0) return g;
    // the Bishop, the Exsultet (gabc/op-exsultet-5; Officium Hebdomadæ Sanctæ O.P. 1927, p. 267: "et Antístite nostro N."
    // under three notes on the reciting note, as the Pope's): each syllable of his name on the reciting note
    var b = bishop();
    if (b && b.syl) g = g.replace(/(An\(([a-m])\)tí\(\2\)sti\(\2\)te\(\2\) no\(\2\)stro\(\2\) )<i>N\.<\/i>\(\2\2\2\)/g, function (m, pre, n) { return pre + sung(b.syl.abl, n); });
    if (!p || !p.syl) return g;
    return g
      .replace(/(Pa\(([a-m])\)pa\(\2\) nos\(\2\)tro\(\2\) )N\.;\(\2\)/g, function (m, pre, n) { return pre + sung(p.syl.abl, n, below(n), ';'); })
      .replace(/(Pa\(([a-m])\)pa\(\2\) no\(\2\)stro\(\2\) )<i>N\.<\/i>\(\2\2\2\)/g, function (m, pre, n) { return pre + sung(p.syl.abl, n); })
      .replace(/(fá\(([a-m])\)mu\(\2\)lum\(\2\) tu\(\2\)um\(\2\) )N\.\(\2\)( quem\()/g, function (m, pre, n, q) { return pre + sung(p.syl.acc, n) + q; });
  }
  // the same in the page as drawn: text nodes, outside chant (SVG), where "N." follows "Papa nostro", "Antístite nostro" ...
  var CTX = /(Papa|Pontífice|Pontifice|Pontífici|Pontifici|Antístite|Antistite) nostro\s*$|(Pope|Pontiff|[Bb]ishop),?\s*$/;
  function walk(root) {
    if (!root || !document.createTreeWalker) return;
    var tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), n, prev = null, d = window.OPNamesDate ? window.OPNamesDate() : null;
    var p = pope(d), b = bishop();
    if (!p && !b) return;
    while ((n = tw.nextNode())) {
      if (n.parentNode && n.parentNode.closest && n.parentNode.closest('svg')) { prev = null; continue; }
      var t = n.nodeValue;
      if (t.indexOf('N.') >= 0) {
        var f = fill(t, d);
        if (f !== t) n.nodeValue = f;
        else if (/^\s*N\.\s*$/.test(t) && prev && CTX.test(prev.nodeValue)) {   // "Orémus pro Pontífice nostro <h>N.</h>"
          var m = CTX.exec(prev.nodeValue), w = m[1] || m[2];
          var x = /Antíst|Antist|ishop/.test(w) ? b : p;
          if (x) n.nodeValue = t.replace('N.', /Pope|Pontiff|ishop/.test(w) ? x.en : /ici$/.test(w) && x.dat ? x.dat : x.abl);
        }
      }
      prev = n;
    }
  }
  var pending = false;
  function schedule() {
    if (pending) return; pending = true;
    (window.requestAnimationFrame || setTimeout)(function () { pending = false; walk(document.body); });
  }
  if (typeof MutationObserver !== 'undefined') {
    var start = function () { schedule(); new MutationObserver(schedule).observe(document.body, {childList: true, subtree: true, characterData: false}); };
    if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
  }
  // merged into js/cal.js's OPNames (la, en: the names of the days), which the Office page uses; replacing it broke the Office
  window.OPNames = Object.assign(window.OPNames || {}, {fill: fill, gabc: gabc, bishop: bishop, pope: pope, decline: decline, syllables: syllables, refresh: schedule});
})();
