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
  function norm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/æ/g, 'ae').replace(/œ/g, 'oe').replace(/j/g, 'i'); }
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
    var c = {i: i, id: x[0], inc: x[1] || '(untitled)', type: x[2], mode: x[3], src: x[4], book: bookOf(x[4]), gb: x[5], file: x[6], uses: x[7] || [], en: x[8] || '', note: x[9] || '', more: x[10] || null, key: norm(x[1])};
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

  // ---------------------------------------------------------------- state in the address: #g=…&type=…&mode=…&src=…&q=… or #c=ID
  function readH() {
    var o = {}; location.hash.slice(1).split('&').forEach(function (kv) { var p = kv.split('='); if (p[0]) o[p[0]] = decodeURIComponent(p[1] || ''); });
    if (o.type && !o.g) o.g = groupOf(o.type);
    return o;
  }
  function writeH(o) {
    var h = '#' + Object.keys(o).filter(function (k) { return o[k]; }).map(function (k) { return k + '=' + encodeURIComponent(o[k]); }).join('&');
    history.replaceState(null, '', h === '#' ? location.pathname : h);
  }
  var S = readH(), LAST = [];
  function filtered(skip) {
    var sk = function (k) { return skip && (skip === k || skip.indexOf && skip.indexOf(k) >= 0 && typeof skip !== 'string'); };
    var words = norm(S.q || '').split(/\s+/).filter(Boolean), mm = /^mode ([1-8])$/.exec(norm(S.q || '').trim());
    return C.filter(function (c) {
      if (!sk('g') && S.g && groupOf(c.type) !== S.g) return false;
      if (!sk('type') && S.type && c.type !== S.type) return false;
      if (!sk('mode') && S.mode && modeOf(c.mode) !== S.mode) return false;
      if (!sk('src') && S.src && c.book !== S.src) return false;
      if (!sk('z') && S.z && !c.seasons[S.z]) return false;
      if (S.l && c.key.charAt(0) !== S.l.toLowerCase()) return false;
      if (mm) return modeOf(c.mode) === ROMAN[+mm[1]];
      if (!words.length) return true;
      var hay = c.key + ' ' + norm(c.en) + ' ' + norm(c.author || '') + ' ' + norm(c.type) + ' ' + norm(EN[c.type] || '') + ' ' + c.uses.map(function (u) { return norm(u[1]); }).join(' ');
      // every word found, or (a word of five letters or more) found with one letter wrong, missing or extra
      return words.every(function (w) { return hay.indexOf(w) >= 0 || (w.length >= 5 && near(w, hay)); });
    });
  }
  function near(w, hay) {
    var ws = hay.split(/[^a-z0-9]+/);
    for (var i = 0; i < ws.length; i++) { var x = ws[i]; if (Math.abs(x.length - w.length) <= 1 && x.length >= 4 && lev1(w, x)) return true; if (x.length > w.length && lev1(w, x.slice(0, w.length))) return true; }
    return false;
  }
  function lev1(a, b) {   // at most one edit apart
    if (a === b) return true;
    var la = a.length, lb = b.length; if (Math.abs(la - lb) > 1) return false;
    var i = 0, j = 0, e = 0;
    while (i < la && j < lb) { if (a[i] === b[j]) { i++; j++; continue; } if (++e > 1) return false; if (la > lb) i++; else if (lb > la) j++; else { i++; j++; } }
    return e + (la - i) + (lb - j) <= 1;
  }
  function seg(cls, items, cur, onPick) {   // a row of tabs: [value, label, count]
    var w = el('div', {class: 'lbx-seg ' + cls, role: 'group'});
    items.forEach(function (it) {
      var b = el('button', {type: 'button', class: 'lbx-tab' + (cur === it[0] ? ' on' : ''), 'aria-pressed': cur === it[0] ? 'true' : 'false', title: it[3] || null}, [it[1], it[2] != null ? el('span', {class: 'n', text: it[2].toLocaleString()}) : null]);
      b.addEventListener('click', function () { onPick(it[0]); });
      w.appendChild(b);
    });
    return w;
  }

  // ---------------------------------------------------------------- the list
  var shown = 150, qEl = null;
  function draw() {
    S = readH();
    if (S.c && byId[S.c]) return drawChant(byId[S.c]);
    document.title = 'Dominican Rite — Chant library';
    var keepFocus = qEl && d.activeElement === qEl, caret = keepFocus ? qEl.selectionStart : 0;
    main.innerHTML = '';
    main.className = 'lib-page lbx';
    main.appendChild(el('header', {class: 'lbx-head'}, [el('h1', {text: 'Chant library'}),
      el('p', {class: 'lbx-lede', text: C.length.toLocaleString() + ' chants sung on this site, each with its score, its book and the days it is sung.'})]));
    // the search
    qEl = el('input', {type: 'search', class: 'lbx-q', placeholder: 'Search incipits, translations, days…', value: S.q || '', 'aria-label': 'Search the chants', autocomplete: 'off', spellcheck: 'false'});
    var t0 = null;
    qEl.addEventListener('input', function () { clearTimeout(t0); t0 = setTimeout(function () { S.q = qEl.value.trim(); shown = 150; writeH(S); draw(); }, 160); });
    main.appendChild(el('div', {class: 'lbx-qwrap'}, [el('span', {class: 'lbx-qicon', 'aria-hidden': 'true', html: '<svg viewBox="0 0 24 24" width="18" height="18"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'}), qEl]));
    // the groups, then the usages of the group chosen
    var forG = filtered(['g', 'type']), gc = {}; forG.forEach(function (c) { var g = groupOf(c.type); gc[g] = (gc[g] || 0) + 1; });
    var SHORT = {mass: 'Propers', ord: 'Ordinary', hy: 'Hymns', off: 'Office', rites: 'Rites'};
    var lab = function (a, b) { return el('span', null, [el('span', {class: 'lg', text: a}), el('span', {class: 'sh', text: b})]); };
    main.appendChild(seg('lbx-groups', [['', lab('All', 'All'), forG.length]].concat(GROUPS.map(function (g) { return [g[0], lab(g[1], SHORT[g[0]]), gc[g[0]] || 0]; })), S.g || '', function (v) { S.g = v; S.type = ''; shown = 150; writeH(S); draw(); }));
    if (S.g && S.g !== 'hy') {   // the hymns are one kind: no row of kinds
      var G = GROUPS.filter(function (g) { return g[0] === S.g; })[0], forT = filtered('type'), tc = {}; forT.forEach(function (c) { tc[c.type] = (tc[c.type] || 0) + 1; });
      main.appendChild(seg('lbx-types', [['', 'All ' + G[1].toLowerCase(), null]].concat(G[2].filter(function (t) { return tc[t]; }).map(function (t) { return [t, nice(t), tc[t], t]; })), S.type || '', function (v) { S.type = v; shown = 150; writeH(S); draw(); }));
    }
    // the time of the year
    var forZ = filtered('z'), zc = {}; forZ.forEach(function (c) { Object.keys(c.seasons).forEach(function (z) { zc[z] = (zc[z] || 0) + 1; }); });
    var zs = seg('lbx-seasons', [['', 'Any time', null]].concat(SEASONS.map(function (z) { return [z[0], z[1], zc[z[0]] || 0]; })), S.z || '', function (v) { S.z = v; shown = 150; writeH(S); draw(); });
    Array.prototype.forEach.call(zs.children, function (b, i) { if (i && !zc[SEASONS[i - 1][0]]) b.disabled = true; });
    main.appendChild(zs);
    // mode and book
    var forM = filtered('mode'), mc = {}; forM.forEach(function (c) { var m = modeOf(c.mode); mc[m] = (mc[m] || 0) + 1; });
    var modes = seg('lbx-modes', [['', 'Any', null]].concat(ROMAN.slice(1).map(function (m) { return [m, m, null, (mc[m] || 0) + ' chants in mode ' + m]; })), S.mode || '', function (v) { S.mode = v; shown = 150; writeH(S); draw(); });
    Array.prototype.forEach.call(modes.children, function (b, i) { if (i && !mc[ROMAN[i]]) b.disabled = true; });
    var forB = filtered('src'), bc = {}; forB.forEach(function (c) { bc[c.book] = (bc[c.book] || 0) + 1; });
    var bsel = el('select', {class: 'lbx-sel', 'aria-label': 'Book'}, [el('option', {value: '', text: 'All books'})].concat(Object.keys(bc).sort(function (a, b) { return bc[b] - bc[a]; }).map(function (b) { var o = el('option', {value: b, text: b + ' (' + bc[b] + ')'}); if (S.src === b) o.selected = true; return o; })));
    bsel.addEventListener('change', function () { S.src = bsel.value; shown = 150; writeH(S); draw(); });
    main.appendChild(el('div', {class: 'lbx-filters'}, [el('div', {class: 'lbx-f'}, [el('span', {class: 'lbx-fl', text: 'Mode'}), modes]), el('div', {class: 'lbx-f'}, [el('span', {class: 'lbx-fl', text: 'Book'}), bsel])]));
    // the chants
    var hits = filtered(), any = S.q || S.g || S.type || S.mode || S.src || S.l || S.z;
    LAST = hits.map(function (c) { return c.id; });
    var clear = any ? el('button', {type: 'button', class: 'lbx-clear', text: 'Clear all'}) : null;
    if (clear) clear.addEventListener('click', function () { S = {}; shown = 150; writeH(S); draw(); });
    var rec = recent();
    if (!any && rec.length) {
      var rr = el('div', {class: 'lbx-recent'}, [el('span', {class: 'lbx-fl', text: 'Recently opened'})]);
      rec.forEach(function (id) { var c = byId[id]; rr.appendChild(el('a', {class: 'lbx-rc', href: '#c=' + encodeURIComponent(id), title: nice(c.type)}, [c.inc])); });
      main.appendChild(rr);
    }
    main.appendChild(el('p', {class: 'lbx-count'}, [el('span', {text: hits.length.toLocaleString() + ' chant' + (hits.length === 1 ? '' : 's')}), clear]));
    var list = el('div', {class: 'lbx-list'}), letter = '';
    if (!hits.length) list.appendChild(el('p', {class: 'lbx-none', text: 'No chant matches. Try fewer words, or clear the filters.'}));
    hits.slice(0, shown).forEach(function (c) {
      var L0 = (c.key.charAt(0) || '').toUpperCase();
      if (L0 !== letter && /[A-Z]/.test(L0)) { letter = L0; list.appendChild(el('h2', {class: 'lbx-letter', text: L0})); }
      var use = c.uses.filter(function (u) { return u[0] !== '_page'; })[0];
      var meta = [nice(c.type), c.mode && modeOf(c.mode) ? 'mode ' + modeOf(c.mode) : '', c.author || c.book].filter(Boolean).join(' · ');
      list.appendChild(el('a', {class: 'lbx-item', href: '#c=' + encodeURIComponent(c.id)}, [
        el('span', {class: 'lbx-inc', text: c.inc}), el('span', {class: 'lbx-meta', text: meta}),
        use ? el('span', {class: 'lbx-use', text: use[1] + (c.uses.length > 1 ? ' +' + (c.uses.length - 1) : '')}) : null]));
    });
    main.appendChild(list);
    if (hits.length > shown) {
      var more = el('button', {type: 'button', class: 'lbx-more', text: 'Show ' + Math.min(400, hits.length - shown).toLocaleString() + ' more'});
      more.addEventListener('click', function () { shown += 400; draw(); });
      main.appendChild(more);
    }
    if (keepFocus) { qEl.focus(); try { qEl.setSelectionRange(caret, caret); } catch (e) {} }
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
})();
