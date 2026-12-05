/* The chant library (library.html): every chant on the site, organized as GregoBase is: by usage (Introit, Gradual,
   antiphon, hymn…), mode and source, with an index by letter and a filter; each chant on its own view with its score,
   its source (and its GregoBase number), the Masses and pages where it is sung, and its GABC.
   Data: data/library.js (tools/library/build_library.py). Scores: js/chant.js (OPChant.render, exsurge). */
(function () {
  'use strict';
  var d = document, L = (window.LIBRARY || {chants: []}).chants;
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
    'Versus', 'Litaniae', 'Improperia', 'Praeconium paschale', 'Passio'];
  var EN = {'Introitus': 'Introit', 'Graduale (Responsorium)': 'Gradual', 'Alleluia': 'Alleluia', 'Tractus': 'Tract', 'Sequentia': 'Sequence',
    'Offertorium': 'Offertory', 'Communio': 'Communion', 'Antiphona': 'Antiphon', 'Responsorium': 'Responsory', 'Responsorium breve': 'Short responsory',
    'Hymnus': 'Hymn', 'Praefatio': 'Preface', 'Litaniae': 'Litany', 'Improperia': 'Reproaches', 'Praeconium paschale': 'Exsultet',
    'Passio': 'Passion', 'Versus': 'Verses', 'Toni Communes': 'Common tones', 'Ordinarium': 'Ordinary', 'Kyriale': 'Kyriale', 'Canticum': 'Canticle'};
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
    ['off', 'Office', ['Antiphona', 'Antiphona (versus)', 'Responsorium', 'Responsorium breve', 'Canticum', 'Versus']],
    ['rites', 'Priest & rites', ['Praefatio', 'Pater noster', 'Pax Domini', 'Toni Communes', 'Litaniae', 'Improperia', 'Praeconium paschale', 'Passio']]];
  // the chants of St Thomas Aquinas, O.P. (the Office and Mass of Corpus Christi), named as his wherever they appear
  var AQUINAS = /^(pange lingua(?!.*(praelium|proelium|lauream))|tantum ergo|lauda sion|verbum supernum prodiens|sacris solemniis|adoro te)/;
  var C = L.map(function (x, i) {
    var c = {i: i, id: x[0], inc: String(x[1] || '(untitled)').replace(/\\[a-z]+\s*/g, ''), type: x[2], mode: x[3], src: x[4], book: bookOf(x[4]), gb: x[5], file: x[6], uses: x[7] || [], en: x[8] || '', note: x[9] || '', more: x[10] || null, key: norm(x[1])};
    if (AQUINAS.test(c.key) && (c.type === 'Hymnus' || c.type === 'Sequentia')) c.author = 'St Thomas Aquinas, O.P.';
    return c;
  });
  C.sort(function (a, b) { return a.key < b.key ? -1 : a.key > b.key ? 1 : 0; });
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
    c.dayNames = c.uses.filter(function (u) { return u[0] !== '_page'; }).map(function (u) { var n = [u[1]].concat(DAY_EN[u[0]] || []); return {u: u, n: n, t: dayToks(n.join(' '))}; });
    c.dayNames.forEach(function (x) { c.tday = c.tday.concat(x.t); });
    var page = c.uses.filter(function (u) { return u[0] === '_page'; })[0];
    if (page) c.tday = c.tday.concat(toks(PAGE[page[1]] || ''));
    c.tz = toks(SEASONS.filter(function (z) { return c.seasons[z[0]]; }).map(function (z) { return z[1]; }).join(' '));
    c.tk = toks([c.type, EN[c.type], c.author].join(' '));
    c.trest = toks([c.en, c.mode && modeOf(c.mode) ? 'mode ' + modeOf(c.mode) + ' ' + c.mode : ''].join(' '));
    c.all = c.ti.concat(c.tday, c.tk, c.tz, c.trest);
    c.ni = c.ti.join(' ');
  }
  var PAGE = {'office.html': 'The Office', 'holyweek.html': 'Holy Week', 'index.html': 'The Mass', 'processions.html': 'The processions'};
  function has(words, w) { for (var i = 0; i < words.length; i++) if (words[i].lastIndexOf(w, 0) === 0) return true; return false; }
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
      if (f(c.ti, w)) best = 10; else if (f(c.tday, w)) best = 8; else if (f(c.tk, w)) best = 7; else if (f(c.tz, w)) best = 3; else if (f(c.trest, w)) best = 2;
      if (!best) return 0;
      if (c.all.indexOf(w) >= 0) best += 1;
      total += best;
    }
    if (c.ni.lastIndexOf(q, 0) === 0) total += 200;
    else if (phraseIn(c.ti, q)) total += 100;
    // the day whose name holds the most of the words (all of them, if one does)
    var dw = words.filter(function (w) { return !f(c.ti, w) && !f(c.tk, w); });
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
    return C.filter(function (c) {
      if (!sk('g') && S.g && groupOf(c.type) !== S.g) return false;
      if (!sk('type') && S.type && c.type !== S.type) return false;
      if (!sk('mode') && S.mode && modeOf(c.mode) !== S.mode) return false;
      if (!sk('src') && S.src && c.book !== S.src) return false;
      if (!sk('z') && S.z && !c.seasons[S.z]) return false;
      if (S.l && c.key.charAt(0) !== S.l.toLowerCase()) return false;
      return true;
    });
  }
  // the chants that answer the query, best first ({hits, near}: near when only a typo-forgiving search found any)
  function search(list) {
    var q = norm(S.q || '').trim(), words = q.split(' ').filter(Boolean), near = false;
    if (words.length > 1) { var big = words.filter(function (w) { return SMALL.indexOf(w) < 0; }); if (big.length) words = big; }
    if (!words.length) return {hits: list, near: false};
    var mm = /^mode ([1-8])$/.exec(q);
    if (mm) return {hits: list.filter(function (c) { return modeOf(c.mode) === ROMAN[+mm[1]]; }), near: false};
    if (q.length === 1) return {hits: list.filter(function (c) { return c.key.charAt(0) === q; }), near: false};   // one letter: the chants that begin with it
    var run = function (fz) { var out = []; list.forEach(function (c) { var s = score(c, q, words, fz); if (s) out.push([s, c]); }); return out; };
    var r = run(false);
    if (!r.length) { r = run(true); near = r.length > 0; }
    r.sort(function (a, b) { return b[0] - a[0] || (a[1].key < b[1].key ? -1 : a[1].key > b[1].key ? 1 : 0); });
    return {hits: r.map(function (x) { return x[1]; }), near: near};
  }
  C.forEach(index);
  // the English names of the days come from the site's search index, read after the page is drawn
  function loadDays() {
    var done = function () {
      (window.SEARCH || []).forEach(function (r) { var m = /index\.html#([^&]+)$/.exec(r[3] || ''); if (r[0] === 'Mass' && m) (DAY_EN[m[1]] = DAY_EN[m[1]] || []).push(r[2]); });
      C.forEach(index);
      if (S.q && built) drawList();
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
  // The page is built once: the title, the search, the kinds of chant and a Filters button (the time of the year, the mode,
  // the book) that opens a panel; the filters in use show as chips that take them off. Typing changes only the list below,
  // so the search box (and a phone's keyboard) stays as it is. (Joseph, 5 Dec 2026: "It looks a little cluttered and hard
  // to understand now")
  var shown = 150, built = false, R = {}, panelOpen = false;
  var SHORT = {mass: 'Propers', ord: 'Ordinary', hy: 'Hymns', off: 'Office', rites: 'Rites'};
  function set(k, v) { S[k] = v; if (k === 'g') S.type = ''; shown = 150; writeH(S); drawList(); }
  function build() {
    built = true;
    main.innerHTML = '';
    main.className = 'lib-page lbx';
    document.title = 'Dominican Rite — Chant library';
    main.appendChild(el('header', {class: 'lbx-head'}, [el('h1', {text: 'Chant library'}),
      el('p', {class: 'lbx-lede', text: C.length.toLocaleString() + ' chants sung on this site, each with its score, its book and the days it is sung.'})]));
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
    var fb = R.fb = el('button', {type: 'button', class: 'lbx-fbtn', 'aria-expanded': 'false', 'aria-controls': 'lbxPanel'}, [
      el('span', {'aria-hidden': 'true', html: '<svg viewBox="0 0 24 24" width="17" height="17"><path d="M4 7h10M18 7h2M4 17h4M12 17h8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="16" cy="7" r="2.2" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="10" cy="17" r="2.2" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'}),
      el('span', {class: 'lbx-fbtn-t', text: 'Filters'}), R.fn = el('span', {class: 'lbx-fbadge', hidden: ''})]);
    fb.addEventListener('click', function () { panelOpen = !panelOpen; drawList(); });
    main.appendChild(el('div', {class: 'lbx-bar'}, [el('div', {class: 'lbx-qwrap'}, [el('span', {class: 'lbx-qicon', 'aria-hidden': 'true', html: '<svg viewBox="0 0 24 24" width="18" height="18"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'}), q, x])]));
    main.appendChild(R.groups = el('div', {class: 'lbx-groups', role: 'group', 'aria-label': 'Kind of chant'}));
    main.appendChild(R.types = el('div', {class: 'lbx-types-w'}));
    // how many chants, Clear all, and the Filters button; under it the panel and the filters in use
    R.clr = el('button', {type: 'button', class: 'lbx-clear', text: 'Clear all', hidden: ''});
    R.clr.addEventListener('click', function () { S = {}; panelOpen = false; R.q.value = ''; R.x.hidden = true; shown = 150; writeH(S); drawList(); });
    main.appendChild(R.count = el('div', {class: 'lbx-count'}, [R.cn = el('span', {class: 'lbx-cn', 'aria-live': 'polite'}), el('span', {class: 'lbx-cr'}, [R.clr, fb])]));
    main.appendChild(R.panel = el('div', {class: 'lbx-panel', id: 'lbxPanel', hidden: ''}));
    main.appendChild(R.chips = el('div', {class: 'lbx-chips'}));
    main.appendChild(R.list = el('div', {class: 'lbx-list'}));
    main.appendChild(R.more = el('div'));
  }
  function chip(label, onX) {
    var b = el('button', {type: 'button', class: 'lbx-chip', 'aria-label': 'Remove ' + label}, [label, el('span', {class: 'lbx-chip-x', 'aria-hidden': 'true', text: '×'})]);
    b.addEventListener('click', onX);
    return b;
  }
  function draw() {
    S = readH();
    if (S.c && byId[S.c]) { built = false; return drawChant(byId[S.c]); }
    if (!built || !R.q || !main.contains(R.q)) build();
    if (R.q.value.trim() !== (S.q || '')) { R.q.value = S.q || ''; R.x.hidden = !S.q; }
    drawList();
  }
  function drawList() {
    document.title = 'Dominican Rite — Chant library';
    // the kinds: All, then the five groups (with how many each holds for the search and filters in use)
    var forG = search(filtered(['g', 'type'])).hits, gc = {}; forG.forEach(function (c) { var g = groupOf(c.type); gc[g] = (gc[g] || 0) + 1; });
    R.groups.innerHTML = '';
    [['', 'All', 'All', forG.length]].concat(GROUPS.map(function (g) { return [g[0], g[1], SHORT[g[0]], gc[g[0]] || 0]; })).forEach(function (g) {
      var on = (S.g || '') === g[0];
      var b = el('button', {type: 'button', class: 'lbx-g' + (on ? ' on' : ''), 'aria-pressed': on ? 'true' : 'false'}, [el('span', {class: 'lg', text: g[1]}), el('span', {class: 'sh', text: g[2]}), el('span', {class: 'n', text: g[3].toLocaleString()})]);
      if (!on && !g[3] && g[0]) b.disabled = true;
      b.addEventListener('click', function () { set('g', on && g[0] ? '' : g[0]); });
      R.groups.appendChild(b);
    });
    // the kinds of the group chosen (the hymns are one kind)
    R.types.innerHTML = '';
    if (S.g && S.g !== 'hy') {
      var G = GROUPS.filter(function (g) { return g[0] === S.g; })[0], forT = search(filtered('type')).hits, tc = {}; forT.forEach(function (c) { tc[c.type] = (tc[c.type] || 0) + 1; });
      R.types.appendChild(seg('lbx-types', [['', 'All', null]].concat(G[2].filter(function (t) { return tc[t] || S.type === t; }).map(function (t) { return [t, nice(t), tc[t] || 0, t]; })), S.type || '', function (v) { set('type', v); }));
    }
    // the panel of filters
    var nf = (S.z ? 1 : 0) + (S.mode ? 1 : 0) + (S.src ? 1 : 0);
    R.fn.hidden = !nf; R.fn.textContent = nf || '';
    R.fb.classList.toggle('on', panelOpen || !!nf);
    R.fb.setAttribute('aria-expanded', panelOpen ? 'true' : 'false');
    R.panel.hidden = !panelOpen;
    R.panel.innerHTML = '';
    if (panelOpen) {
      var forZ = search(filtered('z')).hits, zc = {}; forZ.forEach(function (c) { Object.keys(c.seasons).forEach(function (z) { zc[z] = (zc[z] || 0) + 1; }); });
      var zs = seg('lbx-seasons', [['', 'Any time', null]].concat(SEASONS.map(function (z) { return [z[0], z[1], zc[z[0]] || 0]; })), S.z || '', function (v) { set('z', v); });
      Array.prototype.forEach.call(zs.children, function (b, i) { if (i && !zc[SEASONS[i - 1][0]] && S.z !== SEASONS[i - 1][0]) b.disabled = true; });
      var forM = search(filtered('mode')).hits, mc = {}; forM.forEach(function (c) { var m = modeOf(c.mode); mc[m] = (mc[m] || 0) + 1; });
      var modes = seg('lbx-modes', [['', 'Any', null]].concat(ROMAN.slice(1).map(function (m) { return [m, m, null, (mc[m] || 0) + ' chants in mode ' + m]; })), S.mode || '', function (v) { set('mode', v); });
      Array.prototype.forEach.call(modes.children, function (b, i) { if (i && !mc[ROMAN[i]] && S.mode !== ROMAN[i]) b.disabled = true; });
      var forB = search(filtered('src')).hits, bc = {}; forB.forEach(function (c) { bc[c.book] = (bc[c.book] || 0) + 1; });
      if (S.src && !bc[S.src]) bc[S.src] = 0;
      var bsel = el('select', {class: 'lbx-sel', 'aria-label': 'Book'}, [el('option', {value: '', text: 'All books'})].concat(Object.keys(bc).sort(function (a, b) { return bc[b] - bc[a]; }).map(function (b) { var o = el('option', {value: b, text: b + ' (' + bc[b] + ')'}); if (S.src === b) o.selected = true; return o; })));
      bsel.addEventListener('change', function () { set('src', bsel.value); });
      var row = function (lab, ctl) { return el('div', {class: 'lbx-prow'}, [el('span', {class: 'lbx-fl', text: lab}), ctl]); };
      var done = el('button', {type: 'button', class: 'lbx-pdone', text: 'Done'});
      done.addEventListener('click', function () { panelOpen = false; drawList(); R.fb.focus(); });
      var foot = [done];
      if (nf) { var rs = el('button', {type: 'button', class: 'lbx-preset', text: 'Reset filters'}); rs.addEventListener('click', function () { S.z = S.mode = S.src = ''; shown = 150; writeH(S); drawList(); }); foot.unshift(rs); }
      R.panel.appendChild(row('Sung in', zs));
      R.panel.appendChild(row('Mode', modes));
      R.panel.appendChild(row('Book', bsel));
      R.panel.appendChild(el('div', {class: 'lbx-pfoot2'}, foot));
    }
    // the filters in use, each a chip that takes it off
    R.chips.innerHTML = '';
    if (S.z) R.chips.appendChild(chip((SEASONS.filter(function (z) { return z[0] === S.z; })[0] || [0, S.z])[1], function () { set('z', ''); }));
    if (S.mode) R.chips.appendChild(chip('Mode ' + S.mode, function () { set('mode', ''); }));
    if (S.src) R.chips.appendChild(chip(S.src, function () { set('src', ''); }));
    if (S.l) R.chips.appendChild(chip('Letter ' + S.l.toUpperCase(), function () { set('l', ''); }));
    R.chips.hidden = !R.chips.childNodes.length;
    // the chants
    var res = search(filtered()), hits = res.hits, any = S.q || S.g || S.type || S.mode || S.src || S.l || S.z;
    LAST = hits.map(function (c) { return c.id; });
    var what = hits.length.toLocaleString() + ' chant' + (hits.length === 1 ? '' : 's');
    R.cn.textContent = res.near ? 'No exact match: ' + what + ' with a similar spelling' : what;
    R.clr.hidden = !any;
    var list = R.list; list.innerHTML = '';
    var rec = recent();
    if (!any && rec.length) {
      var rr = el('div', {class: 'lbx-recent'}, [el('span', {class: 'lbx-fl', text: 'Recently opened'})]);
      rec.forEach(function (id) { var c = byId[id]; rr.appendChild(el('a', {class: 'lbx-rc', href: '#c=' + encodeURIComponent(id), title: nice(c.type)}, [c.inc])); });
      list.appendChild(rr);
    }
    if (!hits.length) list.appendChild(el('div', {class: 'lbx-none'}, [el('p', {text: 'No chant matches' + (S.q ? ' “' + S.q + '”' : '') + '.'}), el('p', {class: 'lbx-none-s', text: any && (S.g || S.type || S.mode || S.src || S.z || S.l) ? 'Try fewer words, or take off a filter.' : 'Try fewer words, the first words of the chant, or the name of the day.'})]));
    var ranked = !!(S.q && S.q.trim().length > 1), letter = '', letters = !ranked && hits.length > 40;
    hits.slice(0, shown).forEach(function (c) {
      var L0 = (c.key.charAt(0) || '').toUpperCase();
      if (letters && L0 !== letter && /[A-Z]/.test(L0)) { letter = L0; list.appendChild(el('h2', {class: 'lbx-letter', text: L0})); }
      var days = c.uses.filter(function (u) { return u[0] !== '_page'; }), pg = c.uses.filter(function (u) { return u[0] === '_page'; })[0];
      var use = (ranked && c.hitDay) || days[0];
      var where = use ? use[1] + (days.length > 1 ? ' and ' + (days.length - 1) + ' more' : '') : pg ? PAGE[pg[1]] || '' : '';
      var kind = nice(c.type) + (c.author ? ' · ' + c.author : '');
      var m = c.mode && modeOf(c.mode);
      list.appendChild(el('a', {class: 'lbx-item', href: '#c=' + encodeURIComponent(c.id)}, [
        el('span', {class: 'lbx-inc', text: c.inc}),
        el('span', {class: 'lbx-meta'}, [el('span', {class: 'lbx-kind', text: kind}), where ? el('span', {class: 'lbx-where', text: where}) : null]),
        m ? el('span', {class: 'lbx-mode', title: 'Mode ' + m, 'aria-label': 'mode ' + m, text: m}) : el('span', {class: 'lbx-mode lbx-mode-0'})]));
    });
    R.more.innerHTML = '';
    if (hits.length > shown) {
      var more = el('button', {type: 'button', class: 'lbx-more', text: 'Show ' + Math.min(400, hits.length - shown).toLocaleString() + ' more'});
      more.addEventListener('click', function () { shown += 400; drawList(); });
      R.more.appendChild(more);
    }
  }

  // ---------------------------------------------------------------- one chant
  var lastBody = '';
  function chantOpts(c, w) { return {dropCap: true, label: nice(c.type).split(' ')[0], mode: c.mode, keepTP: true, width: w}; }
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
  function drawChant(c) {
    addRecent(c.id);
    main.innerHTML = '';
    main.className = 'lib-page lbx lbx-one';
    document.title = c.inc + ' — Chant library';
    var back = el('a', {href: '#', class: 'lbx-back', text: '‹ All chants'});
    back.addEventListener('click', function (e) { e.preventDefault(); delete S.c; writeH(S); draw(); window.scrollTo(0, 0); });
    var typeA = el('a', {href: '#type=' + encodeURIComponent(c.type), text: nice(c.type)});
    typeA.addEventListener('click', function (e) { e.preventDefault(); S = {type: c.type}; writeH(S); draw(); window.scrollTo(0, 0); });
    main.appendChild(el('nav', {class: 'lbx-crumbs'}, [back, ' / ', typeA]));
    main.appendChild(el('h1', {class: 'lbx-title', text: c.inc}));
    main.appendChild(el('p', {class: 'lbx-sub'}, [c.type + (EN[c.type] && EN[c.type] !== c.type ? ' · ' + EN[c.type] : ''), c.mode && modeOf(c.mode) ? ' · mode ' + modeOf(c.mode) : '']));
    var score = el('div', {class: 'chant lbx-score'}, [el('p', {class: 'loading', text: 'Loading the score…'})]);
    main.appendChild(score);
    // a hymn whose later stanzas could not be set in notes: their words, below the notes
    if (c.more && c.more.length) {
      var mo = el('div', {class: 'lbx-more-st'}), stz = el('p');
      c.more.forEach(function (l) { if (!l) { if (stz.childNodes.length) mo.appendChild(stz); stz = el('p'); return; } if (stz.childNodes.length) stz.appendChild(el('br')); stz.appendChild(d.createTextNode(l)); });
      if (stz.childNodes.length) mo.appendChild(stz);
      main.appendChild(mo);
    }
    if (c.en) main.appendChild(el('p', {class: 'lbx-en', text: c.en + (c.en.length >= 140 ? '…' : '')}));
    // the facts
    var meta = el('dl', {class: 'lbx-facts'});
    var row = function (k, v) { if (v) meta.appendChild(el('div', null, [el('dt', {text: k}), el('dd', null, [v])])); };
    if (c.author) row('Author', c.author);
    row('Source', c.src);
    if (c.note) row('Note', c.note);
    if (c.gb) row('GregoBase', el('a', {href: 'https://gregobase.selapa.net/chant.php?id=' + c.gb, target: '_blank', rel: 'noopener', text: 'No. ' + c.gb + ' ›'}));
    var uses = c.uses.filter(function (u) { return u[0] !== '_page'; }), pg = c.uses.filter(function (u) { return u[0] === '_page'; })[0];
    if (uses.length || pg) {
      var ul = el('div', {class: 'lbx-uses'});
      uses.forEach(function (u) { ul.appendChild(el('a', {href: 'index.html#' + u[0], text: u[1]})); });
      if (pg) ul.appendChild(el('a', {href: pg[1], text: {'office.html': 'The Office', 'holyweek.html': 'Holy Week', 'index.html': 'The Mass', 'processions.html': 'The processions'}[pg[1]] || pg[1]}));
      row('Sung at', ul);
    }
    main.appendChild(meta);
    // the GABC
    var src = el('pre', {class: 'lbx-gabc', hidden: ''});
    var tg = el('button', {type: 'button', class: 'lbx-btn', text: 'Show GABC'});
    tg.addEventListener('click', function () { src.hidden = !src.hidden; tg.textContent = src.hidden ? 'Show GABC' : 'Hide GABC'; });
    var cp = el('button', {type: 'button', class: 'lbx-btn', text: 'Copy GABC'});
    cp.addEventListener('click', function () { try { navigator.clipboard.writeText(src.textContent).then(function () { cp.textContent = 'Copied'; setTimeout(function () { cp.textContent = 'Copy GABC'; }, 1500); }); } catch (e) {} });
    var dl = el('a', {href: c.file, download: (c.id + '.gabc').replace(/[^\w.-]/g, '_'), class: 'lbx-btn', text: 'Download .gabc'});
    var pr = el('button', {type: 'button', class: 'lbx-btn lbx-print', text: 'Print / PDF'});
    pr.addEventListener('click', function () { printScore(c, score); });
    main.appendChild(el('div', {class: 'lbx-tools'}, [pr, tg, cp, dl]));
    // the foot of the printed page: where the chant comes from
    main.appendChild(el('p', {class: 'lbx-pfoot', text: [c.author, c.src, c.gb ? 'GregoBase ' + c.gb : '', 'dominicanrite.com'].filter(Boolean).join(' · ')}));
    main.appendChild(src);
    // the chant before and after it in the list it was opened from
    var ids = LAST.length ? LAST : C.map(function (x) { return x.id; }), at = ids.indexOf(c.id);
    if (at >= 0 && ids.length > 1) {
      var nav = el('nav', {class: 'lbx-pn'});
      var go = function (id, lab, cls) { var x = byId[id]; if (!x) return el('span'); var a = el('a', {href: '#c=' + encodeURIComponent(id), class: cls}, [el('small', {text: lab}), x.inc]); return a; };
      nav.appendChild(at > 0 ? go(ids[at - 1], '‹ Previous', 'prev') : el('span'));
      nav.appendChild(at < ids.length - 1 ? go(ids[at + 1], 'Next ›', 'next') : el('span'));
      main.appendChild(nav);
    }
    fetch(c.file).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); }).then(function (g) {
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
      lastBody = body.trim();
      if (window.OPChant) OPChant.render(score, lastBody, chantOpts(c));
    }).catch(function () { score.innerHTML = ''; score.appendChild(el('p', {class: 'error', text: 'The score could not be loaded.'})); });
    window.scrollTo(0, 0);
  }

  window.addEventListener('hashchange', draw);
  draw();
  loadDays();
})();
