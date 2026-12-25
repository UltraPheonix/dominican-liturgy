/* The chant library (library.html): every chant on the site, organized as GregoBase is: by usage (Introit, Gradual,
   antiphon, hymn…), mode and source, with an index by letter and a filter; each chant on its own view with its score,
   its source (and its GregoBase number), the Masses and pages where it is sung, and its GABC.
   Data: data/library.js (tools/library/build_library.py). Scores: js/chant.js (OPChant.render, exsurge). */
(function () {
  'use strict';
  var d = document, L = (window.LIBRARY || {chants: []}).chants, ENSRC = (window.LIBRARY || {}).ensrc || {};
  var main = d.getElementById('lib');
  if (!main) return;
  function el(tag, attrs, kids) {
    var e = d.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { if (attrs[k] == null) return; if (k === 'text') e.textContent = attrs[k]; else if (k === 'html') e.innerHTML = attrs[k]; else e.setAttribute(k, attrs[k]); });
    (kids || []).forEach(function (c) { if (c != null) e.appendChild(typeof c === 'string' ? d.createTextNode(c) : c); });
    return e;
  }
  // lower case, without accents; æ and œ (and oe, as in "coeli") read as ae, j as i; anything not a letter or a figure is a space
  function norm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/æ/g, 'ae').replace(/œ/g, 'ae').replace(/oe/g, 'ae').replace(/j/g, 'i').replace(/[^a-z0-9]+/g, ' ').trim(); }
  var ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'];
  function modeOf(m) { var n = parseInt(m, 10); return n >= 1 && n <= 8 ? ROMAN[n] : m === 'p' ? 'Peregrinus' : (m || ''); }
  // GregoBase's usages, in the order of the Mass and then the Office
  var ORDER = ['Introitus', 'Graduale (Responsorium)', 'Alleluia', 'Tractus', 'Sequentia', 'Offertorium', 'Communio',
    'Kyrie', 'Gloria', 'Credo', 'Sanctus', 'Agnus Dei', 'Ite missa est', 'Benedicamus Domino', 'Kyriale', 'Ordinarium', 'Toni Communes',
    'Praefatio', 'Pater noster', 'Pax Domini', 'Antiphona', 'Antiphona (versus)', 'Responsorium', 'Responsorium breve', 'Hymnus', 'Canticum',
    'Versus', 'Litaniae', 'Improperia', 'Praeconium paschale', 'Passio', 'Lamentatio'];
  var EN = {'Introitus': 'Introit', 'Graduale (Responsorium)': 'Gradual', 'Alleluia': 'Alleluia', 'Tractus': 'Tract', 'Sequentia': 'Sequence',
    'Offertorium': 'Offertory', 'Communio': 'Communion', 'Antiphona': 'Antiphon', 'Responsorium': 'Responsory', 'Responsorium breve': 'Short responsory',
    'Hymnus': 'Hymn', 'Praefatio': 'Preface', 'Litaniae': 'Litany', 'Improperia': 'Reproaches', 'Praeconium paschale': 'Exsultet',
    'Passio': 'Passion', 'Lamentatio': 'Lamentation', 'Versus': 'Verses', 'Toni Communes': 'Common tones', 'Ordinarium': 'Ordinary', 'Kyriale': 'Kyriale', 'Canticum': 'Canticle'};
  // the books, gathered as a reader would look for them (the full source stays on each chant's page)
  function bookOf(src) {
    var t = String(src || '');
    if (/^Graduale O\.P\./.test(t)) return 'Graduale O.P.';
    if (/^GregoBase/.test(t)) return 'GregoBase (Dominican)';
    if (/Triduo|Hebdomadae Sanctae/.test(t)) return 'Holy Week books';
    if (/Processionarium|Passion tones/.test(t)) return 'Processionarium O.P.';
    if (/Antiphonarium/.test(t)) return 'Antiphonarium O.P.';
    if (/Missale|Preface tone/.test(t)) return 'Missale O.P.';
    if (/^Roman Graduale/.test(t)) return 'Roman Graduale';
    if (/^Dominican books/.test(t)) return 'Dominican books';
    return 'Other';
  }
  // the usages in four groups, as the books are used (the order of GregoBase within each)
  var GROUPS = [['mass', 'Mass propers', ['Introitus', 'Graduale (Responsorium)', 'Alleluia', 'Tractus', 'Sequentia', 'Offertorium', 'Communio']],
    ['ord', 'Ordinary', ['Kyrie', 'Gloria', 'Credo', 'Sanctus', 'Agnus Dei', 'Ite missa est', 'Benedicamus Domino', 'Kyriale', 'Ordinarium']],
    ['hy', 'Hymns', ['Hymnus']],
    ['off', 'Office', ['Antiphona', 'Antiphona (versus)', 'Responsorium', 'Responsorium breve', 'Canticum', 'Versus', 'Lamentatio']],
    ['rites', 'Priest & rites', ['Praefatio', 'Pater noster', 'Pax Domini', 'Toni Communes', 'Litaniae', 'Improperia', 'Praeconium paschale', 'Passio']]];
  // the chants of St Thomas Aquinas, O.P. (the Office and Mass of Corpus Christi), named as his wherever they appear
  var AQUINAS = /^(pange lingua(?!.*(praelium|proelium|lauream))|tantum ergo|lauda sion|verbum supernum prodiens|sacris solemniis|adoro te)/;
  var C = L.map(function (x, i) {
    var c = {i: i, id: x[0], inc: String(x[1] || '(untitled)').replace(/\\[a-z]+\s*/g, ''), type: x[2], mode: x[3], src: x[4], book: bookOf(x[4]), gb: x[5], file: x[6], uses: x[7] || [], en: x[8] || '', note: x[9] || '', more: x[10] || null, key: norm(x[1])};
    if (AQUINAS.test(c.key) && (c.type === 'Hymnus' || c.type === 'Sequentia')) c.author = 'St Thomas Aquinas, O.P.';
    return c;
  });
  // the first words of the English, as a title for the chant in English (the alleluias before the verse left out)
  function enHead(t) {
    t = String(t || '').replace(/^\s*((alleluia|allelúia)[,.!;:]?\s*)+/i, '').replace(/^℣\.?\s*/, '');
    var w = t.split(/([a-z\u00e0-\u00ff])[.;:!?](?=\s|$)|\s℣|\s℟|\s\*/i), m = (w[0] || '') + (w[1] || '');
    w = m.replace(/[,\s]+$/, '').split(/\s+/).filter(Boolean);
    return w.length > 9 ? w.slice(0, 8).join(' ').replace(/[,;:]$/, '') + '…' : w.join(' ').replace(/[,;:]$/, '');
  }
  C.forEach(function (c) { c.eh = c.en ? enHead(c.en) : ''; c.ekey = c.eh ? norm(c.eh) : c.key; });
  C.sort(function (a, b) { return a.key < b.key ? -1 : a.key > b.key ? 1 : 0; });
  var CEN = C.slice().sort(function (a, b) { return a.ekey < b.ekey ? -1 : a.ekey > b.ekey ? 1 : 0; });

  // ---------------------------------------------------------------- the language of the library: its own switch, Latin,
  // Latin and English, or English (Joseph, 5 Dec 2026: "I want an independent library English Latin English Latin switch").
  // Until it is used, the library follows the site's Language (Settings): English there is English here.
  var LKEY = 'libLang';
  // the library's own language (js/pagelang.js): it starts from Settings > Language, and a pick here is kept for the library
  function readLang() { return window.OPPageLang ? OPPageLang.get(LKEY) : 'both'; }
  function enFirst() { return LANG === 'both' && !!window.OPPageLang && OPPageLang.first(LKEY); }   // English on top
  var LANG = readLang(), TOP = enFirst();
  function titleOf(c) { return LANG === 'en' && c.eh ? c.eh : c.inc; }
  function keyOf(c) { return LANG === 'en' ? c.ekey : c.key; }
  function laKind(t) { return String(t || '').replace(/ \(.*\)$/, ''); }
  function kindOf(c) { return (LANG === 'la' ? laKind(c.type) : nice(c.type)) + (c.author ? ' · ' + c.author : ''); }
  function dayOf(u) { return LANG !== 'la' && u[2] ? u[2] : u[1]; }
  function langSeg() {
    var w = OPPageLang.seg(LKEY, 'Language of the library', setLang);
    w.classList.add('lbx-lang');
    return w;
  }
  function setLang(v) {
    var top0 = TOP; if (v === LANG && enFirst() === top0) return;
    LANG = v; TOP = enFirst();
    memo = null;
    if (ONE) paintLang(); else keepPlace(drawList);
  }
  var byId = {}; C.forEach(function (c) { byId[c.id] = c; });
  Object.keys(C.reduce(function (o, c) { o[c.type] = 1; return o; }, {})).forEach(function (t) { if (t && !GROUPS.some(function (g) { return g[2].indexOf(t) >= 0; })) GROUPS[GROUPS.length - 1][2].push(t); });
  // the time of the year a chant is sung in, from the days that use it (Joseph, 4 Dec 2026: "Chant library filters")
  var SEASONS = [['adv', 'Advent', /^Adv|^Dec/], ['nat', 'Christmas', /^(Nat|Epi|Jan)/], ['lent', 'Lent', /^(Quad|[567]a|Cin|Ash)/], ['easter', 'Easter', /^(Pasc|Asc|Litan)/],
    ['pent', 'After Pentecost', /^(Pent|EmbSatSept|EmbWedSept|EmbFriSept|CorpusChristi|SCJ|ChristusRex|PurCordis)/], ['saints', 'Saints', /^S\d/], ['commons', 'Commons', /^C\d/]];
  C.forEach(function (c) {
    c.seasons = {};
    c.uses.forEach(function (u) { if (u[0] === '_page') return; SEASONS.forEach(function (z) { if (z[2].test(u[0])) c.seasons[z[0]] = 1; }); });
  });
  // the chants opened lately (this browser)
  function recent() { try { return JSON.parse(localStorage.getItem('libRecent') || '[]').filter(function (id) { return byId[id]; }); } catch (e) { return []; } }
  function addRecent(id) { try { var r = recent().filter(function (x) { return x !== id; }); r.unshift(id); localStorage.setItem('libRecent', JSON.stringify(r.slice(0, 8))); } catch (e) {} }
  function groupOf(t) { for (var i = 0; i < GROUPS.length; i++) if (GROUPS[i][2].indexOf(t) >= 0) return GROUPS[i][0]; return ''; }
  function nice(t) { return EN[t] || t; }

  // ---------------------------------------------------------------- state in the address: #g=…&type=…&mode=…&src=…&z=…&q=… or #c=ID
  function readH() {
    var o = {}; location.hash.slice(1).split('&').forEach(function (kv) { var p = kv.split('='); if (!p[0]) return; try { o[p[0]] = decodeURIComponent(p[1] || ''); } catch (e) { o[p[0]] = p[1] || ''; } });
    if (o.type && !o.g) o.g = groupOf(o.type);
    return o;
  }
  function writeH(o) {
    var h = '#' + Object.keys(o).filter(function (k) { return o[k]; }).map(function (k) { return k + '=' + encodeURIComponent(o[k]); }).join('&');
    history.replaceState(null, '', h === '#' ? location.pathname + location.search : h);
  }
  var S = readH(), LAST = [];

  // ---------------------------------------------------------------- the search
  // Each chant's words, gathered once: its incipit, its English, its kind (Latin and English), its author, its book, the
  // seasons it is sung in and the days that sing it, in Latin and (once data/search.js is in) in English. A word of the
  // query is found when some word of the chant begins with it ("lev" finds "levavi"); every word of the query must be found.
  // The hits are ranked: the incipit itself first, then a day's name, then the rest; a typo is forgiven only when nothing
  // matches exactly. (Joseph, 5 Dec 2026: "the search function there is buggy")
  var ROMNUM = {i: 1, ii: 2, iii: 3, iv: 4, v: 5, vi: 6, vii: 7, viii: 8, ix: 9, x: 10, xi: 11, xii: 12, xiii: 13, xiv: 14, xv: 15, xvi: 16, xvii: 17, xviii: 18, xix: 19, xx: 20, xxi: 21, xxii: 22, xxiii: 23, xxiv: 24};
  function toks(s) { return norm(s).split(' ').filter(Boolean); }
  function dayToks(s) {   // a day's name: its Roman numbers and its 1st, 2nd… are numbers too ("advent 1")
    var t = toks(s), out = t.slice();
    t.forEach(function (w) { if (ROMNUM[w]) out.push(String(ROMNUM[w])); var m = /^(\d+)(st|nd|rd|th)$/.exec(w); if (m) out.push(m[1]); });
    return out;
  }
  var SMALL = ['of', 'the', 'in', 'on', 'for', 'and', 'at', 'to'];   // in a query of several words, these are left out
  var DAY_EN = {};   // Mass key -> its English names (data/search.js, the site's own search index)
  function index(c) {
    c.ti = toks(c.inc);
    c.tday = [];
    c.dayNames = c.uses.filter(function (u) { return u[0] !== '_page'; }).map(function (u) { var n = [u[1], u[2] || ''].concat(DAY_EN[u[0]] || []); return {u: u, n: n, t: dayToks(n.join(' '))}; });
    c.dayNames.forEach(function (x) { c.tday = c.tday.concat(x.t); });
    var page = c.uses.filter(function (u) { return u[0] === '_page'; })[0];
    if (page) c.tday = c.tday.concat(toks(PAGE[page[1]] || ''));
    c.tz = toks(SEASONS.filter(function (z) { return c.seasons[z[0]]; }).map(function (z) { return z[1]; }).join(' '));
    c.tk = toks([c.type, EN[c.type], c.author].join(' '));
    c.trest = toks([c.en, c.mode && modeOf(c.mode) ? 'mode ' + modeOf(c.mode) + ' ' + c.mode : ''].join(' '));
    c.te = toks(c.eh);
    c.all = c.ti.concat(c.tday, c.tk, c.tz, c.trest);
    c.ni = c.ti.join(' '); c.ne = c.te.join(' ');
  }
  // the words of every chant, gathered when they are first needed (not while the page is being drawn)
  var indexed = false;
  function ensureIndex() { if (!indexed) { C.forEach(index); indexed = true; } }
  var PAGE = {'office.html': 'The Office', 'holyweek.html': 'Holy Week', 'index.html': 'The Mass', 'processions.html': 'The processions', 'rites.html': 'The rites', 'rites.html#burial': 'The burial', 'rites.html#benediction': 'Benediction'};
  function has(words, w) { var s = words._s || (words._s = ' ' + words.join(' ')); return s.indexOf(' ' + w) >= 0; }   // the words, joined once
  function hasNear(words, w) {   // one letter wrong, missing or extra, at the start of a word
    if (w.length < 4) return has(words, w);
    for (var i = 0; i < words.length; i++) { var x = words[i]; if (x.length >= w.length - 1 && (lev1(w, x.slice(0, w.length)) || lev1(w, x.slice(0, w.length - 1)) || lev1(w, x.slice(0, w.length + 1)))) return true; }
    return false;
  }
  function lev1(a, b) {   // at most one edit apart
    if (a === b) return true;
    var la = a.length, lb = b.length; if (Math.abs(la - lb) > 1) return false;
    var i = 0, j = 0, e = 0;
    while (i < la && j < lb) { if (a[i] === b[j]) { i++; j++; continue; } if (++e > 1) return false; if (la > lb) i++; else if (lb > la) j++; else { i++; j++; } }
    return e + (la - i) + (lb - j) <= 1;
  }
  function phraseIn(words, q) { var s = ' ' + words.join(' '); return s.indexOf(' ' + q) >= 0; }
  // the score of a chant for the query (0: not found), and the day of it that matched (c.hitDay), to show on its row.
  // Each word counts by the best place it is found: the incipit, a day's name, the kind of chant or its author, the time of
  // the year, the rest (the English, the mode); a whole word counts a little more than its beginning.
  function score(c, q, words, fuzzy) {
    var f = fuzzy ? hasNear : has;
    c.hitDay = null;
    var total = 0;
    for (var i = 0; i < words.length; i++) {
      var w = words[i], best = 0;
      if (f(c.ti, w) || (LANG === 'en' && f(c.te, w))) best = 10; else if (f(c.tday, w)) best = 8; else if (f(c.tk, w)) best = 7; else if (f(c.tz, w)) best = 3; else if (f(c.trest, w)) best = 2;
      if (!best) return 0;
      if (c.all.indexOf(w) >= 0) best += 1;
      total += best;
    }
    var head = LANG === 'en' && c.ne.lastIndexOf(q, 0) === 0;
    if (c.ni.lastIndexOf(q, 0) === 0 || head) total += 200;
    else if (phraseIn(c.ti, q) || (LANG === 'en' && phraseIn(c.te, q))) total += 100;
    // the day whose name holds the most of the words (all of them, if one does)
    var dw = words.filter(function (w) { return !f(c.ti, w) && !(LANG === 'en' && f(c.te, w)) && !f(c.tk, w); });
    if (dw.length) {
      var top = 0;
      var ph = dw.join(' '), phr = false;
      c.dayNames.forEach(function (dn) {
        var n = dw.filter(function (w) { return f(dn.t, w); }).length, p = n === dw.length && dw.length > 1 && phraseIn(dn.t, ph);
        if (n > top || (n === top && p && !phr)) { top = n; c.hitDay = dn.u; if (p) phr = true; }
      });
      if (top === dw.length) total += phr ? 25 : 15;
    }
    return total;
  }
  function filtered(skip) {
    var sk = function (k) { return skip && (skip === k || (typeof skip !== 'string' && skip.indexOf(k) >= 0)); };
    return (LANG === 'en' ? CEN : C).filter(function (c) {
      if (!sk('g') && S.g && groupOf(c.type) !== S.g) return false;
      if (!sk('type') && S.type && c.type !== S.type) return false;
      if (!sk('mode') && S.mode && modeOf(c.mode) !== S.mode) return false;
      if (!sk('src') && S.src && c.book !== S.src) return false;
      if (!sk('z') && S.z && !c.seasons[S.z]) return false;
      if (S.l && keyOf(c).charAt(0) !== S.l.toLowerCase()) return false;
      return true;
    });
  }
  // the chants that answer the query, best first ({hits, near}: near when only a typo-forgiving search found any). Every
  // chant is scored once for a query (memo), and the kinds, the filters and the list all read those scores: typing
  // draws the page once, not once for each count (Joseph, 5 Dec 2026: "super glitchy").
  var memo = null, dayV = 0;
  function scores(q, words, fz) {
    var k = q + '|' + LANG + '|' + dayV;
    if (!memo || memo.k !== k) memo = {k: k};
    var key = fz ? 'n' : 'x';
    if (!memo[key]) { var m = memo[key] = {}, n = 0; C.forEach(function (c) { var v = score(c, q, words, fz); if (v) { m[c.id] = [v, c.hitDay]; n++; } }); memo[key + 'n'] = n; }
    return memo[key];
  }
  function hitDayOf(c) { var q = memo && (memo.x || {})[c.id] || memo && (memo.n || {})[c.id]; return q ? q[1] : null; }
  function search(list) {
    var q = norm(S.q || '').trim(), words = q.split(' ').filter(Boolean), near = false;
    if (words.length > 1) { var big = words.filter(function (w) { return SMALL.indexOf(w) < 0; }); if (big.length) words = big; }
    if (!words.length) return {hits: list, near: false};
    var mm = /^mode ([1-8])$/.exec(q);
    if (mm) return {hits: list.filter(function (c) { return modeOf(c.mode) === ROMAN[+mm[1]]; }), near: false};
    if (q.length === 1) return {hits: list.filter(function (c) { return keyOf(c).charAt(0) === q; }), near: false};   // one letter: the chants that begin with it
    ensureIndex();
    var pick = function (m) { var out = []; list.forEach(function (c) { if (m[c.id]) out.push([m[c.id][0], c]); }); return out; };
    // the typo-forgiving search only when the words are found nowhere in the library (not merely not under one filter)
    var X = scores(q, words, false), r = pick(X);
    if (!memo.xn) { r = pick(scores(q, words, true)); near = r.length > 0; }
    r.sort(function (a, b) { var ka = keyOf(a[1]), kb = keyOf(b[1]); return b[0] - a[0] || (ka < kb ? -1 : ka > kb ? 1 : 0); });
    return {hits: r.map(function (x) { return x[1]; }), near: near};
  }
  // more English names of the days (Candlemas, Ash Wednesday…) come from the site's search index, read once the page is
  // drawn and quiet; the list is drawn again only if they change what a search finds
  function loadDays() {
    var done = function () {
      (window.SEARCH || []).forEach(function (r) { var m = /index\.html#([^&]+)$/.exec(r[3] || ''); if (r[0] === 'Mass' && m) (DAY_EN[m[1]] = DAY_EN[m[1]] || []).push(r[2]); });
      if (indexed) C.forEach(index); else ensureIndex();
      dayV++;
      if (S.q && built && !ONE) { var before = LAST.join(','); var now = search(filtered()).hits.map(function (c) { return c.id; }).join(','); if (now !== before) keepPlace(drawList); }
    };
    if (window.SEARCH) return done();
    var s = d.createElement('script'); s.src = 'data/search.js'; s.onload = done; d.head.appendChild(s);
  }

  function seg(cls, items, cur, onPick) {   // a row of tabs: [value, label, count, title]
    var w = el('div', {class: 'lbx-seg ' + cls, role: 'group'});
    items.forEach(function (it) {
      var b = el('button', {type: 'button', class: 'lbx-tab' + (cur === it[0] ? ' on' : ''), 'aria-pressed': cur === it[0] ? 'true' : 'false', title: it[3] || null}, [it[1], it[2] != null ? el('span', {class: 'n', text: it[2].toLocaleString()}) : null]);
      b.addEventListener('click', function () { onPick(it[0]); });
      w.appendChild(b);
    });
    return w;
  }

  // ---------------------------------------------------------------- the list
  // Two views (Joseph, 5 Dec 2026: "It still looks really cluttered to me; you can be a bit more free with the design").
  // The library's own page: the title, the search, and the kinds of chant as six cards to open; the times of the year; the
  // chants opened lately. A list: the kind, the season or the search as its title, how many chants, the search, one row of
  // filters (each opens its choices under it), and the chants. The search box is one and the same in both, so that typing
  // from the library's page goes on into the list without the keyboard closing.
  var shown = 150, built = false, R = {}, panelOpen = null;
  var SHORT = {mass: 'Propers', ord: 'Ordinary', hy: 'Hymns', off: 'Office', rites: 'Rites'};
  var GDESC = {mass: 'Introits, Graduals, Alleluias, Offertories and Communions', ord: 'Kyries, Glorias, Credos, Sanctus and Agnus Dei',
    hy: 'The hymns of the Office and the Mass', off: 'Antiphons, responsories and canticles', rites: 'Prefaces, the Pater noster, litanies and Holy Week'};
  function isHome() { return !(S.q || S.g || S.type || S.mode || S.src || S.l || S.z || S.a); }
  function set(k, v) { S[k] = v; if (k === 'g') { S.type = ''; if (v) delete S.a; } shown = 150; writeH(S); drawList(); }
  function go(o) { var q = S.q; S = o; if (q && !('q' in o)) S.q = q; panelOpen = null; shown = 150; R.f0 = true; writeH(S); drawList(); window.scrollTo(0, 0); }
  function build() {
    built = true;
    main.innerHTML = '';
    main.className = 'lib-page lbx';
    document.title = 'Dominican Rite — Chant library';
    // the way back to the library's page (in a list), and the library's language
    R.back = el('a', {href: '#', class: 'lbx-back lbx-home-a', text: '‹ Chants'});
    R.back.addEventListener('click', function (e) { e.preventDefault(); R.q.value = ''; R.x.hidden = true; go({q: ''}); });
    main.appendChild(R.top = el('div', {class: 'lbx-crow lbx-top'}, [el('nav', {class: 'lbx-crumbs', 'aria-label': 'Back'}, [R.back]), langSeg()]));
    main.appendChild(el('header', {class: 'lbx-head'}, [R.h1 = el('h1', {text: 'Chant library'}), R.sub = el('p', {class: 'lbx-lede', 'aria-live': 'polite'})]));
    var q = R.q = el('input', {type: 'search', class: 'lbx-q', placeholder: 'Search chants, days, saints', value: S.q || '', 'aria-label': 'Search the chants', autocomplete: 'off', autocorrect: 'off', autocapitalize: 'off', spellcheck: 'false', enterkeyhint: 'search'});
    var x = R.x = el('button', {type: 'button', class: 'lbx-x', 'aria-label': 'Clear the search', hidden: S.q ? null : ''}, [el('span', {'aria-hidden': 'true', html: '<svg viewBox="0 0 24 24" width="16" height="16"><path d="M6 6l12 12M18 6 6 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'})]);
    var t0 = null;
    q.addEventListener('input', function () {
      x.hidden = !q.value;
      clearTimeout(t0); t0 = setTimeout(function () { S.q = q.value.trim(); shown = 150; writeH(S); drawList(); }, 120);
    });
    q.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') { e.preventDefault(); clearTimeout(t0); S.q = q.value.trim(); writeH(S); drawList(); if (matchMedia('(pointer: coarse)').matches) q.blur(); }
      if (e.key === 'Escape' && q.value) { e.preventDefault(); q.value = ''; x.hidden = true; S.q = ''; writeH(S); drawList(); }
    });
    x.addEventListener('click', function () { q.value = ''; x.hidden = true; S.q = ''; shown = 150; writeH(S); drawList(); q.focus(); });
    main.appendChild(el('div', {class: 'lbx-bar'}, [el('div', {class: 'lbx-qwrap'}, [el('span', {class: 'lbx-qicon', 'aria-hidden': 'true', html: '<svg viewBox="0 0 24 24" width="18" height="18"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'}), q, x])]));
    // the library's page: the kinds of chant as cards (All chants first, so that the Hymns are the fourth, as the tour has them)
    R.home = el('div', {class: 'lbx-homev'});
    R.groups = el('div', {class: 'lbx-groups lbx-cards', role: 'group', 'aria-label': 'Kind of chant'});
    [['all', 'All chants', 'Every chant, from A to Z']].concat(GROUPS.map(function (g) { return [g[0], g[1], GDESC[g[0]]]; })).forEach(function (g) {
      var n = g[0] === 'all' ? C.length : C.filter(function (c) { return groupOf(c.type) === g[0]; }).length;
      var b = el('button', {type: 'button', class: 'lbx-g lbx-card' + (g[0] === 'all' ? ' lbx-card-all' : '')}, [
        el('span', {class: 'lg', text: g[1]}), el('span', {class: 'lbx-cd', text: g[2]}), el('span', {class: 'n', text: n.toLocaleString() + ' chants'})]);
      b.addEventListener('click', function () { if (g[0] === 'all') go({a: '1'}); else go({g: g[0]}); });
      R.groups.appendChild(b);
    });
    R.home.appendChild(R.groups);
    var yr = el('div', {class: 'lbx-year'}, [el('h2', {class: 'lbx-h2', text: 'Through the year'})]), yl = el('div', {class: 'lbx-yl'});
    SEASONS.forEach(function (z) {
      var b = el('button', {type: 'button', class: 'lbx-yb', text: z[1]});
      b.addEventListener('click', function () { go({z: z[0]}); });
      yl.appendChild(b);
    });
    yr.appendChild(yl);
    R.home.appendChild(yr);
    R.home.appendChild(R.recent = el('div', {class: 'lbx-recentv'}));
    // the language of the library, at the foot of its page (in a list and on a chant, at the top beside the way back)
    R.home.appendChild(el('div', {class: 'lbx-langv'}, [el('h2', {class: 'lbx-h2', text: 'Language of the chants'}), langSeg()]));
    main.appendChild(R.home);
    // a list: one row of filters, the choices of the one opened, the chants
    R.listv = el('div', {class: 'lbx-listv'});
    R.listv.appendChild(R.fbar = el('div', {class: 'lbx-fbar', role: 'group', 'aria-label': 'Filters'}));
    R.listv.appendChild(R.panel = el('div', {class: 'lbx-panel', id: 'lbxPanel', hidden: ''}));
    R.listv.appendChild(R.list = el('div', {class: 'lbx-list'}));
    R.listv.appendChild(R.more = el('div'));
    main.appendChild(R.listv);
  }
  function chantRow(c, ranked) {
    var days = c.uses.filter(function (u) { return u[0] !== '_page'; }), pg = c.uses.filter(function (u) { return u[0] === '_page'; })[0];
    var use = (ranked && hitDayOf(c)) || days[0];
    var where = use ? dayOf(use) + (days.length > 1 ? ' and ' + (days.length - 1) + ' more' : '') : pg ? PAGE[pg[1]] || '' : '';
    var m = c.mode && modeOf(c.mode);
    return el('a', {class: 'lbx-item', href: '#c=' + encodeURIComponent(c.id), 'data-id': c.id}, [
      el('span', {class: 'lbx-inc', text: titleOf(c)}),
      LANG === 'both' && c.eh ? el('span', {class: 'lbx-gloss', text: c.eh}) : null,
      el('span', {class: 'lbx-meta'}, [el('span', {class: 'lbx-kind', text: kindOf(c)}), where ? el('span', {class: 'lbx-where', text: where}) : null]),
      m ? el('span', {class: 'lbx-mode', title: 'Mode ' + m, 'aria-label': 'mode ' + m, text: m}) : el('span', {class: 'lbx-mode lbx-mode-0'})]);
  }
  // ONE: the chant shown on its own (null on the list). PLACE: where the list was when a chant was opened from it (the
  // chant's row and how far down the screen it was), so that coming back shows the list as it was left.
  var ONE = null, PLACE = null;
  function draw() {
    S = readH();
    if (S.c && byId[S.c]) { built = false; ONE = byId[S.c]; return drawChant(ONE); }
    var back = !!ONE; ONE = null;
    if (!built || !R.q || !main.contains(R.q)) build();
    if (R.q.value.trim() !== (S.q || '')) { R.q.value = S.q || ''; R.x.hidden = !S.q; }
    drawList();
    if (back && PLACE) restorePlace(PLACE);
  }
  // the row at the top of the screen and its place, kept while the list is drawn again (another language, more English
  // names), so that what is being read does not move
  function placeNow(id) {
    var rows = main.querySelectorAll('.lbx-item'), r = null;
    if (id) r = main.querySelector('.lbx-item[data-id="' + (window.CSS && CSS.escape ? CSS.escape(id) : id) + '"]');
    for (var i = 0; !r && i < rows.length; i++) if (rows[i].getBoundingClientRect().bottom > 60) r = rows[i];
    return {id: r ? r.getAttribute('data-id') : null, top: r ? r.getBoundingClientRect().top : 0, y: window.scrollY};
  }
  function restorePlace(pl) {
    var r = pl.id && main.querySelector('.lbx-item[data-id="' + (window.CSS && CSS.escape ? CSS.escape(pl.id) : pl.id) + '"]');
    if (r) window.scrollTo(0, Math.max(0, window.scrollY + r.getBoundingClientRect().top - pl.top));
    else window.scrollTo(0, pl.y || 0);
  }
  function keepPlace(fn) { var pl = window.scrollY > 40 ? placeNow() : null; fn(); if (pl) restorePlace(pl); }
  function drawList() {
    document.title = 'Dominican Rite — Chant library';
    var home = isHome();
    R.home.hidden = !home; R.listv.hidden = home; R.top.hidden = home;
    main.classList.toggle('lbx-is-home', home);
    var G = S.g ? GROUPS.filter(function (g) { return g[0] === S.g; })[0] : null, Z = S.z ? SEASONS.filter(function (z) { return z[0] === S.z; })[0] : null;
    R.q.placeholder = G ? 'Search the ' + (S.g === 'mass' ? 'propers' : S.g === 'ord' ? 'Ordinary' : S.g === 'rites' ? 'chants of the rites' : G[1].toLowerCase()) : 'Search chants, days, saints';
    if (home) {
      LAST = [];
      R.h1.textContent = 'Chant library';
      R.sub.textContent = C.length.toLocaleString() + ' chants, each with its score and its days.';
      R.panel.hidden = true; panelOpen = null;
      // the chants opened lately
      R.recent.innerHTML = '';
      var rec = recent().slice(0, 5);
      if (rec.length) {
        R.recent.appendChild(el('h2', {class: 'lbx-h2', text: 'Opened lately'}));
        var rl = el('div', {class: 'lbx-list'});
        rec.forEach(function (id) { rl.appendChild(chantRow(byId[id])); });
        R.recent.appendChild(rl);
      }
      return;
    }
    // the title: the kind, the time of the year, or the whole library
    R.h1.textContent = G ? G[1] : Z && !S.q ? Z[1] : S.a && !S.q ? 'All chants' : 'Chant library';
    // the row of filters: each a button that opens its choices under it; one in use is tinted and says what it is
    var fbtn = function (k, label, val) {
      var on = panelOpen === k;
      var b = el('button', {type: 'button', class: 'lbx-fb' + (val ? ' set' : '') + (on ? ' open' : ''), 'aria-expanded': on ? 'true' : 'false', 'aria-controls': 'lbxPanel'}, [el('span', {class: 'lbx-fbl', text: val || label}), el('span', {class: 'lbx-chev', 'aria-hidden': 'true'})]);
      if (val) b.setAttribute('aria-label', label + ': ' + val);
      b.addEventListener('click', function () { panelOpen = on ? null : k; drawList(); });
      return b;
    };
    // the row keeps its place as it is drawn again, shows a choice just opened, and goes back to its start for a new list
    var fx = R.f0 ? 0 : R.fbar.scrollLeft; R.f0 = false;
    R.fbar.innerHTML = '';
    R.fbar.appendChild(fbtn('kind', 'Kind', S.type ? nice(S.type) : null));
    R.fbar.appendChild(fbtn('z', 'Time of year', Z ? Z[1] : null));
    R.fbar.appendChild(fbtn('mode', 'Mode', S.mode ? 'Mode ' + S.mode : null));
    R.fbar.appendChild(fbtn('src', 'Book', S.src || null));
    if (S.l) { var lb = el('button', {type: 'button', class: 'lbx-fb set', 'aria-label': 'Remove the letter ' + S.l.toUpperCase()}, ['Letter ' + S.l.toUpperCase() + ' ×']); lb.addEventListener('click', function () { set('l', ''); }); R.fbar.appendChild(lb); }
    if (S.type || S.z || S.mode || S.src || S.l) {
      var rs = el('button', {type: 'button', class: 'lbx-clear', text: 'Reset'});
      rs.addEventListener('click', function () { S.type = S.z = S.mode = S.src = S.l = ''; if (!S.g && !S.q) S.a = '1'; panelOpen = null; shown = 150; R.f0 = true; writeH(S); drawList(); });
      R.fbar.appendChild(rs);
    }
    R.fbar.scrollLeft = fx;
    var ob = R.fbar.querySelector('.lbx-fb.open');
    if (ob) { var fr = R.fbar.getBoundingClientRect(), br = ob.getBoundingClientRect(); if (br.right > fr.right - 24) R.fbar.scrollLeft += br.right - fr.right + 32; else if (br.left < fr.left) R.fbar.scrollLeft -= fr.left - br.left + 8; }
    // the choices of the filter opened
    R.panel.innerHTML = '';
    R.panel.hidden = !panelOpen;
    var pick = function (k, v) { panelOpen = null; S[k] = v; if (isHome()) S.a = '1'; shown = 150; writeH(S); drawList(); };
    if (panelOpen === 'kind') {
      // the kinds, and the usages of the kind chosen
      var forG = search(filtered(['g', 'type'])).hits, gc = {}; forG.forEach(function (c) { var g = groupOf(c.type); gc[g] = (gc[g] || 0) + 1; });
      R.panel.appendChild(seg('lbx-opts', [['', 'Every kind', forG.length]].concat(GROUPS.map(function (g) { return [g[0], g[1], gc[g[0]] || 0]; })), S.g || '', function (v) {
        if (!v) { S.g = S.type = ''; S.a = '1'; panelOpen = null; shown = 150; writeH(S); drawList(); return; }
        if (v !== S.g) set('g', v); else { panelOpen = null; drawList(); }
      }));
      if (G && G[2].length > 1) {
        var forT = search(filtered('type')).hits, tc = {}; forT.forEach(function (c) { tc[c.type] = (tc[c.type] || 0) + 1; });
        R.panel.appendChild(el('p', {class: 'lbx-fl', text: G[1]}));
        R.panel.appendChild(seg('lbx-opts', [['', 'All', forT.length]].concat(G[2].filter(function (t) { return tc[t] || S.type === t; }).map(function (t) { return [t, nice(t), tc[t] || 0, t]; })), S.type || '', function (v) { pick('type', v); }));
      }
    } else if (panelOpen === 'z') {
      var forZ = search(filtered('z')).hits, zc = {}; forZ.forEach(function (c) { Object.keys(c.seasons).forEach(function (z) { zc[z] = (zc[z] || 0) + 1; }); });
      var zs = seg('lbx-opts', [['', 'Any time', null]].concat(SEASONS.map(function (z) { return [z[0], z[1], zc[z[0]] || 0]; })), S.z || '', function (v) { pick('z', v); });
      Array.prototype.forEach.call(zs.children, function (b, i) { if (i && !zc[SEASONS[i - 1][0]] && S.z !== SEASONS[i - 1][0]) b.disabled = true; });
      R.panel.appendChild(zs);
    } else if (panelOpen === 'mode') {
      var forM = search(filtered('mode')).hits, mc = {}; forM.forEach(function (c) { var m = modeOf(c.mode); mc[m] = (mc[m] || 0) + 1; });
      var modes = seg('lbx-opts lbx-modes', [['', 'Any', null]].concat(ROMAN.slice(1).map(function (m) { return [m, m, null, (mc[m] || 0) + ' chants in mode ' + m]; })), S.mode || '', function (v) { pick('mode', v); });
      Array.prototype.forEach.call(modes.children, function (b, i) { if (i && !mc[ROMAN[i]] && S.mode !== ROMAN[i]) b.disabled = true; });
      R.panel.appendChild(modes);
    } else if (panelOpen === 'src') {
      var forB = search(filtered('src')).hits, bc = {}; forB.forEach(function (c) { bc[c.book] = (bc[c.book] || 0) + 1; });
      if (S.src && !bc[S.src]) bc[S.src] = 0;
      R.panel.appendChild(seg('lbx-opts lbx-books', [['', 'Every book', null]].concat(Object.keys(bc).sort(function (a, b) { return bc[b] - bc[a]; }).map(function (b) { return [b, b, bc[b]]; })), S.src || '', function (v) { pick('src', v); }));
    }
    // the chants
    var res = search(filtered()), hits = res.hits;
    LAST = hits.map(function (c) { return c.id; });
    var what = hits.length.toLocaleString() + ' chant' + (hits.length === 1 ? '' : 's');
    R.sub.textContent = res.near ? 'No exact match: ' + what + ' with a similar spelling' : what;
    var list = R.list; list.innerHTML = '';
    if (!hits.length) list.appendChild(el('div', {class: 'lbx-none'}, [el('p', {text: 'No chant matches' + (S.q ? ' “' + S.q + '”' : '') + '.'}), el('p', {class: 'lbx-none-s', text: S.type || S.mode || S.src || S.z || S.l ? 'Try fewer words, or reset the filters.' : 'Try fewer words, the first words of the chant, or the name of the day.'})]));
    var ranked = !!(S.q && S.q.trim().length > 1), letter = '', letters = !ranked && hits.length > 40;
    var lim = ranked && shown === 150 ? 60 : shown;   // a search shows its best 60 at first: less to draw as each letter is typed
    hits.slice(0, lim).forEach(function (c) {
      var L0 = (keyOf(c).charAt(0) || '').toUpperCase();
      if (letters && L0 !== letter && /[A-Z]/.test(L0)) { letter = L0; list.appendChild(el('h2', {class: 'lbx-letter', text: L0})); }
      list.appendChild(chantRow(c, ranked));
    });
    R.more.innerHTML = '';
    if (hits.length > lim) {
      var more = el('button', {type: 'button', class: 'lbx-more', text: 'Show ' + Math.min(400, hits.length - lim).toLocaleString() + ' more'});
      more.addEventListener('click', function () { shown = lim + 400; drawList(); });
      R.more.appendChild(more);
    }
  }

  // ---------------------------------------------------------------- one chant
  var lastBody = '';
  function chantOpts(c, w) { return {dropCap: true, label: nice(c.type).split(' ')[0], mode: c.mode, keepTP: true, width: w, mel: !/^(Toni Communes|Praefatio|Versus|Passio|Litaniae|Pater noster|Pax Domini|Praeconium)/.test(c.type)}; }
  // Print / PDF: the score drawn again at the width of the printed page (about 670 px), so that it is neither stretched
  // from a phone's narrow lines nor shrunk; drawn again for the screen afterwards
  function printScore(c, score) {
    if (!window.OPChant || !lastBody) { window.print(); return; }
    score.innerHTML = '';
    OPChant.render(score, lastBody, chantOpts(c, 560)).then(function () {
      setTimeout(function () {
        window.print();
        score.innerHTML = ''; OPChant.render(score, lastBody, chantOpts(c));
      }, 60);
    });
  }
  // the parts of the chant's page that change with the language (V): the title, the Latin under an English title, the
  // kind, and the English above the score (English) or under it (Latin + English); the score itself is not drawn again
  var V = {};
  function paintLang() {
    var c = ONE; if (!c || !V.title) return;
    var enT = LANG === 'en' && !!c.eh;
    V.title.textContent = enT ? c.eh : c.inc;
    V.latin.hidden = !enT; V.latin.textContent = c.inc;
    var la = laKind(c.type);
    // the kind is a link to the list of its chants (it was beside All chants at the top, where a phone had no room for it)
    V.typeA.textContent = LANG === 'la' ? la : LANG === 'en' ? nice(c.type) : la;
    V.kindRest.textContent = (LANG === 'both' && EN[c.type] && EN[c.type] !== la ? ' · ' + EN[c.type] : '') + (c.mode && modeOf(c.mode) ? ' · mode ' + modeOf(c.mode) : '');
    V.enTop.hidden = !(c.en && (LANG === 'en' || TOP)); V.enBot.hidden = !(c.en && LANG === 'both' && !TOP);
    V.noEn.hidden = !(LANG === 'en' && !c.en);
    document.title = (enT ? c.eh : c.inc) + ' — Chant library';
    Array.prototype.forEach.call(main.querySelectorAll('.lbx-pn a[data-id]'), function (a) { var x = byId[a.getAttribute('data-id')]; if (x) a.lastChild.textContent = titleOf(x); });
  }
  function enText(c, cls) {
    var box = el('div', {class: 'lbx-en ' + cls, lang: 'en'});
    String(c.en).split(/\s*(?=℣\.)/).forEach(function (t) { if (t) box.appendChild(el('p', {text: t})); });
    // where the English is from, when it is not the site's own (as the Mass pages mark theirs: js/app.js enSrc)
    var src = ENSRC[c.id];
    if (src === 'ai') box.appendChild(el('span', {class: 'tr-src tr-ai', text: 'AI translation, not yet checked by a human translator'}));
    else if (src === 'of') box.appendChild(el('span', {class: 'tr-src', text: 'English as it stands in the Office on this site; unofficial'}));
    else if (src === 'dm') box.appendChild(el('span', {class: 'tr-src', text: 'English of the Saint Dominic Missal (1959)'}));
    else if (src === 'do') box.appendChild(el('span', {class: 'tr-src', text: 'English from Divinum Officium'}));
    return box;
  }
  function drawChant(c) {
    addRecent(c.id);
    main.innerHTML = '';
    main.className = 'lib-page lbx lbx-one lbx-wait';
    var back = el('a', {href: '#', class: 'lbx-back', text: '‹ Chants'});
    back.addEventListener('click', function (e) { e.preventDefault(); toList(); });
    var typeA = V.typeA = el('a', {href: '#type=' + encodeURIComponent(c.type), class: 'lbx-kinda', title: 'All the chants of this kind', text: nice(c.type)});
    typeA.addEventListener('click', function (e) { e.preventDefault(); PLACE = null; history.pushState(null, '', '#type=' + encodeURIComponent(c.type)); draw(); window.scrollTo(0, 0); });
    main.appendChild(el('div', {class: 'lbx-crow'}, [el('nav', {class: 'lbx-crumbs', 'aria-label': 'Back'}, [back]), langSeg()]));
    main.appendChild(V.title = el('h1', {class: 'lbx-title'}));
    main.appendChild(V.latin = el('p', {class: 'lbx-latin', lang: 'la', hidden: ''}));
    // (in English, the English comes first; the line of the kind and the mode stays right above the score, where the
    // Play button sits)
    if (c.en) main.appendChild(V.enTop = enText(c, 'lbx-en-top')); else V.enTop = el('div');
    main.appendChild(V.noEn = el('p', {class: 'lbx-noen', hidden: '', text: 'There is no English for this chant on the site yet: its Latin is shown.'}));
    main.appendChild(el('p', {class: 'lbx-sub'}, [V.kind = el('span', null, [typeA, V.kindRest = el('span')])]));
    var score = el('div', {class: 'chant lbx-score'}, [el('p', {class: 'loading', text: 'Loading the score…'})]);
    main.appendChild(score);
    // what is below the score is shown once the score is drawn, so that it does not jump down the page while it is
    var shown1 = function () { main.classList.remove('lbx-wait'); };
    setTimeout(shown1, 4000);
    // a hymn whose later stanzas could not be set in notes: their words, below the notes
    if (c.more && c.more.length) {
      var mo = el('div', {class: 'lbx-more-st'}), stz = el('p');
      c.more.forEach(function (l) { if (!l) { if (stz.childNodes.length) mo.appendChild(stz); stz = el('p'); return; } if (stz.childNodes.length) stz.appendChild(el('br')); stz.appendChild(d.createTextNode(l)); });
      if (stz.childNodes.length) mo.appendChild(stz);
      main.appendChild(mo);
    }
    if (c.en) main.appendChild(V.enBot = enText(c, 'lbx-en-bot')); else V.enBot = el('div');
    // the facts
    var meta = el('dl', {class: 'lbx-facts'});
    var row = function (k, v) { if (v) meta.appendChild(el('div', null, [el('dt', {text: k}), el('dd', null, [v])])); };
    if (c.author) row('Author', c.author);
    row('Source', String(c.src || '').replace(/\b(pp?|t)\. /g, '$1.\u00a0'));
    if (c.note) row('Note', c.note);
    if (c.gb) row('GregoBase', el('a', {href: 'https://gregobase.selapa.net/chant.php?id=' + c.gb, target: '_blank', rel: 'noopener', text: 'No. ' + c.gb + ' ›'}));
    var uses = c.uses.filter(function (u) { return u[0] !== '_page'; }), pg = c.uses.filter(function (u) { return u[0] === '_page'; })[0];
    if (uses.length || pg) {
      var ul = el('div', {class: 'lbx-uses'});
      uses.forEach(function (u) { ul.appendChild(el('a', {href: 'index.html#' + u[0], text: u[1]})); });
      if (pg) ul.appendChild(el('a', {href: pg[1], text: {'office.html': 'The Office', 'holyweek.html': 'Holy Week', 'index.html': 'The Mass', 'processions.html': 'The processions', 'rites.html': 'The rites', 'rites.html#burial': 'The burial', 'rites.html#benediction': 'Benediction'}[pg[1]] || pg[1]}));
      row('Sung at', ul);
    }
    main.appendChild(meta);
    // the GABC
    var src = el('pre', {class: 'lbx-gabc'});
    var gw = el('div', {class: 'lbx-gw', id: 'lbxGabc', hidden: ''});
    var tg = el('button', {type: 'button', class: 'lbx-btn lbx-gt', 'aria-expanded': 'false', 'aria-controls': 'lbxGabc'}, ['GABC', el('span', {class: 'lbx-chev', 'aria-hidden': 'true'})]);
    tg.addEventListener('click', function () { gw.hidden = !gw.hidden; tg.setAttribute('aria-expanded', gw.hidden ? 'false' : 'true'); });
    var cp = el('button', {type: 'button', class: 'lbx-btn', text: 'Copy GABC'});
    cp.addEventListener('click', function () { try { navigator.clipboard.writeText(src.textContent).then(function () { cp.textContent = 'Copied'; setTimeout(function () { cp.textContent = 'Copy GABC'; }, 1500); }); } catch (e) {} });
    var dl = el('a', {href: c.file, download: (c.id + '.gabc').replace(/[^\w.-]/g, '_'), class: 'lbx-btn', text: 'Download .gabc'});
    var pr = el('button', {type: 'button', class: 'lbx-btn lbx-print', text: 'Print / PDF'});
    pr.addEventListener('click', function () { printScore(c, score); });
    main.appendChild(el('div', {class: 'lbx-tools'}, [pr, tg]));
    // the foot of the printed page: where the chant comes from
    main.appendChild(el('p', {class: 'lbx-pfoot', text: [c.author, c.src, c.gb ? 'GregoBase ' + c.gb : '', 'dominicanrite.com'].filter(Boolean).join(' · ')}));
    gw.appendChild(el('div', {class: 'lbx-gtools'}, [cp, dl]));
    gw.appendChild(src);
    main.appendChild(gw);
    // the chant before and after it in the list it was opened from
    var ids = LAST.length ? LAST : C.map(function (x) { return x.id; }), at = ids.indexOf(c.id);
    if (at >= 0 && ids.length > 1) {
      var nav = el('nav', {class: 'lbx-pn'});
      var go = function (id, lab, cls) { var x = byId[id]; if (!x) return el('span'); var a = el('a', {href: '#c=' + encodeURIComponent(id), class: cls, 'data-id': id}, [el('small', {text: lab}), d.createTextNode(titleOf(x))]); return a; };
      nav.appendChild(at > 0 ? go(ids[at - 1], '‹ Previous', 'prev') : el('span'));
      nav.appendChild(at < ids.length - 1 ? go(ids[at + 1], 'Next ›', 'next') : el('span'));
      main.appendChild(nav);
    }
    fetch(c.file).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); }).then(function (g) { return window.OPScores ? OPScores.then(function () { return g; }) : g; }).then(function (g) {
      src.textContent = g;
      score.innerHTML = '';
      var body = g.indexOf('%%') >= 0 ? g.split('%%').slice(1).join('%%') : g;
      // an Introit is shown as it is sung: with the whole Glória Patri and the antiphon repeated (js/introit.js); for the
      // Masses of Passiontide and for the dead, without it, as the Mass page gives it
      if (c.type === 'Introitus' && window.OPIntroit) {
        var keys = c.uses.filter(function (u) { return u[0] !== '_page'; }).map(function (u) { return u[0]; });
        var k0 = keys.filter(function (k) { return !(/^Quad[56]/.test(k) && k !== 'Quad5f') && !/^(?:C114|S1102)/.test(k); })[0] || keys[0] || '';
        body = OPIntroit.full(body.trim(), {mode: c.mode}, k0);
      }
      if (window.Jandel && Jandel.on()) body = Jandel.mark(body, String(c.file).replace(/^.*\/|\.gabc$/g, ''));      // the long and short notes of 1862, where the chant is read from that book
      lastBody = body.trim();
      if (!window.OPChant) return shown1();
      var pr = OPChant.render(score, lastBody, chantOpts(c));
      if (pr && pr.then) pr.then(shown1, shown1); else shown1();
    }).catch(function () { score.innerHTML = ''; score.appendChild(el('p', {class: 'error', text: 'The score could not be loaded.'})); shown1(); });
    paintLang();
    window.scrollTo(0, 0);
  }
  // back to the list: the way it was left, as the browser's own Back would, when the chant was opened from it here
  function toList() {
    var n = history.state && history.state.lib;
    if (n) { history.go(-n); return; }
    delete S.c; writeH(S); draw(); window.scrollTo(0, 0);
  }
  // a chant opened from this page (a row, a recent one, the previous or the next): a step in the browser's history, and
  // the place in the list kept for the way back
  main.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#c="]');
    if (!a || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    var n = ONE ? ((history.state && history.state.lib) || 0) + 1 : 1;
    if (!ONE) PLACE = placeNow(a.getAttribute('data-id'));
    history.pushState({lib: n}, '', a.getAttribute('href'));
    draw();
  });
  // the place in the list, kept when the page is left (another page, a reload) and found again when it comes back
  history.scrollRestoration = 'manual';
  window.addEventListener('pagehide', function () {
    try { sessionStorage.setItem('libPlace', JSON.stringify({h: location.hash, one: !!ONE, p: ONE ? PLACE : placeNow(), y: window.scrollY, back: PLACE})); } catch (e) {}
  });
  function firstPlace() {
    try {
      var o = JSON.parse(sessionStorage.getItem('libPlace') || 'null'); sessionStorage.removeItem('libPlace');
      if (!o || o.h !== location.hash) return;
      if (o.one) { PLACE = o.back || null; window.scrollTo(0, o.y || 0); } else if (o.p) restorePlace(o.p);
    } catch (e) {}
  }

  window.addEventListener('hashchange', draw);
  draw();
  firstPlace();
  // the words of every chant, and then the English names of the days, once the page is drawn and the browser is idle
  var idle = window.requestIdleCallback || function (f) { return setTimeout(f, 400); };
  idle(function () { ensureIndex(); idle(loadDays); });
})();
