// The Pope's and the local bishop's names where the liturgy prints "N." for them (Joseph, 2 Dec. 2026: "put the local
// bishop's name in ... everything, even the Office"): the Canon ("una cum famulo tuo Papa nostro N. et Antistite nostro N."),
// the Exsultet and the Good Friday prayers, the Office's "Orémus pro Pontífice nostro N.", the prayer for the Pope or the
// Bishop. The bishop is the one the yearly Ordo names for the diocese chosen in Options (data/bishops.js, from the Ordo's
// "Die installationis ..."); with no diocese chosen his name stays N. Chant (the sung Exsultet) is not changed.
(function () {
  'use strict';
  // the Pope: Leo XIV, elected 8 May 2025
  var POPE = {since: new Date(2025, 4, 8), abl: 'Leóne', acc: 'Leónem', dat: 'Leóni', en: 'Leo'};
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
  function bishop() {
    var d = '', on = false;
    try { d = localStorage.getItem('diocese') || ''; on = /^US-/.test(localStorage.getItem('province') || ''); } catch (e) {}
    var b = on && d && window.BISHOPS && window.BISHOPS[d];
    if (!b) return null;
    var parts = b.gen.split(/\s+/), first = parts[0], k = decline(first);
    // the Christian name only, as in the Canon ("Antístite nostro Ansgário"; Joseph, 2 Dec.: "just the first name")
    var en = EN[k.nom] || k.nom;
    return {abl: k.abl, acc: k.acc, en: en.replace(/\s+/g, ' ').trim(), arch: b.arch};
  }
  function pope(d) { return (!d || d >= POPE.since) ? POPE : null; }
  // replace in one string; d = the date of the liturgy, if known
  function fill(s, d) {
    if (!s || s.indexOf('N.') < 0) return s;
    var p = pope(d), b = bishop();
    if (p) s = s.replace(/(Papa|Pontífice|Pontifice) nostro (<[^>]+>)?N\.(<\/[^>]+>)?/g, function (m, w, a, z) { return w + ' nostro ' + (a || '') + p.abl + (z || ''); })
                .replace(/(Pope|Pontiff),? (<[^>]+>)?N\.(<\/[^>]+>)?/g, function (m, w, a, z) { return w + ' ' + (a || '') + p.en + (z || ''); })
                .replace(/\bN\.( our Pope)/g, p.en + '$1');
    // the dative, "Pontífici nostro N." (the Litany's prayer, 25 Apr., Rogations)
    if (p) s = s.replace(/(Pontífici|Pontifici) nostro (<[^>]+>)?N\.(<\/[^>]+>)?/g, function (m, w, a, z) { return w + ' nostro ' + (a || '') + p.dat + (z || ''); });
    if (b) s = s.replace(/(Antístite|Antistite) nostro (<[^>]+>)?N\.(<\/[^>]+>)?/g, function (m, w, a, z) { return w + ' nostro ' + (a || '') + b.abl + (z || ''); })
                .replace(/([Bb]ishop),? (<[^>]+>)?N\.(<\/[^>]+>)?/g, function (m, w, a, z) { return w + ' ' + (a || '') + b.en + (z || ''); })
                .replace(/\bN\.( our Bishop)/g, b.en + '$1');
    return s;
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
  window.OPNames = Object.assign(window.OPNames || {}, {fill: fill, bishop: bishop, pope: pope, decline: decline, refresh: schedule});
})();
