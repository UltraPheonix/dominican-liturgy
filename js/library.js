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
  function modeOf(m) { var n = parseInt(m, 10); return n >= 1 && n <= 8 ? ROMAN[n] : (m || ''); }
  // GregoBase's usages, in the order of the Mass and then the Office
  var ORDER = ['Introitus', 'Graduale (Responsorium)', 'Alleluia', 'Tractus', 'Sequentia', 'Offertorium', 'Communio',
    'Kyrie', 'Gloria', 'Credo', 'Sanctus', 'Agnus Dei', 'Ite missa est', 'Benedicamus Domino', 'Kyriale', 'Ordinarium', 'Toni Communes',
    'Praefatio', 'Pater noster', 'Pax Domini', 'Antiphona', 'Antiphona (versus)', 'Responsorium', 'Responsorium breve', 'Hymnus', 'Canticum',
    'Versus', 'Litaniae', 'Improperia', 'Praeconium paschale', 'Passio'];
  var EN = {'Introitus': 'Introit', 'Graduale (Responsorium)': 'Gradual', 'Alleluia': 'Alleluia', 'Tractus': 'Tract', 'Sequentia': 'Sequence',
    'Offertorium': 'Offertory', 'Communio': 'Communion', 'Antiphona': 'Antiphon', 'Responsorium': 'Responsory', 'Responsorium breve': 'Short responsory',
    'Hymnus': 'Hymn', 'Praefatio': 'Preface', 'Litaniae': 'Litany', 'Improperia': 'Reproaches', 'Praeconium paschale': 'Exsultet',
    'Passio': 'Passion', 'Versus': 'Verses', 'Toni Communes': 'Common tones', 'Ordinarium': 'Ordinary', 'Kyriale': 'Kyriale', 'Canticum': 'Canticle'};
  function srcOf(x) { return String(x[4]).replace(/,? p+\. .*$/, ''); }
  var C = L.map(function (x, i) { return {i: i, id: x[0], inc: x[1] || '(untitled)', type: x[2], mode: x[3], src: x[4], gb: x[5], file: x[6], uses: x[7] || [], en: x[8] || '', key: norm(x[1])}; });
  C.sort(function (a, b) { return a.key < b.key ? -1 : a.key > b.key ? 1 : 0; });
  var byId = {}; C.forEach(function (c) { byId[c.id] = c; });
  var count = function (f) { var o = {}; C.forEach(function (c) { var k = f(c); if (k) o[k] = (o[k] || 0) + 1; }); return o; };
  var TYPES = count(function (c) { return c.type; }), MODES = count(function (c) { return modeOf(c.mode); }), SRCS = count(srcOf);

  // ---------------------------------------------------------------- state in the address: #type=…&mode=…&src=…&q=…&l=… or #c=ID
  function readH() {
    var o = {}; location.hash.slice(1).split('&').forEach(function (kv) { var p = kv.split('='); if (p[0]) o[p[0]] = decodeURIComponent(p[1] || ''); });
    return o;
  }
  function writeH(o, push) {
    var h = '#' + Object.keys(o).filter(function (k) { return o[k]; }).map(function (k) { return k + '=' + encodeURIComponent(o[k]); }).join('&');
    if (push) location.hash = h; else history.replaceState(null, '', h === '#' ? location.pathname : h);
  }
  var S = readH();

  // ---------------------------------------------------------------- the list
  function chip(label, n, on, f) {
    var b = el('button', {type: 'button', class: 'lb-chip' + (on ? ' on' : ''), 'aria-pressed': on ? 'true' : 'false'}, [label, n != null ? el('span', {class: 'lb-n', text: String(n)}) : null]);
    b.addEventListener('click', f);
    return b;
  }
  function setS(k, v) { S[k] = S[k] === v ? '' : v; delete S.c; writeH(S); draw(); }
  var shown = 120;
  function draw() {
    S = readH();
    if (S.c && byId[S.c]) return drawChant(byId[S.c]);
    main.innerHTML = '';
    main.appendChild(el('h1', {text: 'Chant library'}));
    main.appendChild(el('p', {class: 'lb-intro', text: 'Every chant on this site, ' + C.length.toLocaleString() + ' in all: the propers and the Kyriale of the Graduale, the antiphons, responsories and hymns of the Office, and the chants of Holy Week and the processions. Organized as GregoBase is: choose a usage, a mode or a book, or type a few words.'}));
    var q = el('input', {type: 'search', class: 'lb-q', placeholder: 'Filter by words: “puer natus”, “salve”, “mode 7”…', value: S.q || '', 'aria-label': 'Filter the chants'});
    var t0 = null;
    q.addEventListener('input', function () { clearTimeout(t0); t0 = setTimeout(function () { S.q = q.value.trim(); delete S.c; writeH(S); shown = 120; drawList(); }, 150); });
    var grid = el('div', {class: 'lb-grid'});
    var side = el('aside', {class: 'lb-side'});
    var listBox = el('section', {class: 'lb-list', 'aria-live': 'polite'});
    side.appendChild(el('h2', {class: 'lb-h', text: 'Usage'}));
    var tw = el('div', {class: 'lb-chips lb-types'});
    ORDER.concat(Object.keys(TYPES).filter(function (t) { return ORDER.indexOf(t) < 0; })).forEach(function (t) {
      if (!TYPES[t]) return;
      tw.appendChild(chip(EN[t] && EN[t] !== t ? t + ' · ' + EN[t] : t, TYPES[t], S.type === t, function () { setS('type', t); }));
    });
    side.appendChild(tw);
    side.appendChild(el('h2', {class: 'lb-h', text: 'Mode'}));
    var mw = el('div', {class: 'lb-chips lb-modes'});
    ROMAN.slice(1).forEach(function (m) { if (MODES[m]) mw.appendChild(chip(m, null, S.mode === m, function () { setS('mode', m); })); });
    side.appendChild(mw);
    side.appendChild(el('h2', {class: 'lb-h', text: 'Book'}));
    var sw = el('div', {class: 'lb-chips lb-srcs'});
    Object.keys(SRCS).sort(function (a, b) { return SRCS[b] - SRCS[a]; }).slice(0, 12).forEach(function (s) { sw.appendChild(chip(s, SRCS[s], S.src === s, function () { setS('src', s); })); });
    side.appendChild(sw);
    var letters = el('nav', {class: 'lb-abc', 'aria-label': 'By letter'});
    'ABCDEFGHIKLMNOPQRSTUVXYZ'.split('').forEach(function (a) {
      letters.appendChild(chip(a, null, S.l === a, function () { setS('l', a); }));
    });
    grid.appendChild(side);
    var col = el('div', {class: 'lb-col'}, [q, letters, listBox]);
    grid.appendChild(col);
    main.appendChild(grid);
    function drawList() {
      var words = norm(S.q || '').split(/\s+/).filter(Boolean), mm = /^mode ([1-8])$/.exec(norm(S.q || '').trim());
      var hits = C.filter(function (c) {
        if (S.type && c.type !== S.type) return false;
        if (S.mode && modeOf(c.mode) !== S.mode) return false;
        if (S.src && srcOf([0, 0, 0, 0, c.src]) !== S.src) return false;
        if (S.l && c.key.charAt(0) !== S.l.toLowerCase()) return false;
        if (mm) return modeOf(c.mode) === ROMAN[+mm[1]];
        var hay = c.key + ' ' + norm(c.en) + ' ' + norm(c.type) + ' ' + norm(EN[c.type] || '');
        return words.every(function (w) { return hay.indexOf(w) >= 0; });
      });
      listBox.innerHTML = '';
      var filt = [S.type, S.mode ? 'mode ' + S.mode : '', S.src, S.l ? 'letter ' + S.l : '', S.q ? '“' + S.q + '”' : ''].filter(Boolean);
      listBox.appendChild(el('p', {class: 'lb-count'}, [hits.length.toLocaleString() + ' chant' + (hits.length === 1 ? '' : 's') + (filt.length ? ': ' + filt.join(' · ') : ''),
        filt.length ? (function () { var b = el('button', {type: 'button', class: 'linkbtn', text: 'Clear'}); b.addEventListener('click', function () { S = {}; writeH(S); q.value = ''; draw(); }); return b; })() : null]));
      var tbl = el('table', {class: 'lb-table'});
      tbl.appendChild(el('thead', null, [el('tr', null, [el('th', {text: 'Incipit'}), el('th', {text: 'Usage'}), el('th', {text: 'Mode'}), el('th', {class: 'lb-c-src', text: 'Book'})])]));
      var tb = el('tbody');
      hits.slice(0, shown).forEach(function (c) {
        var a = el('a', {href: '#c=' + encodeURIComponent(c.id), text: c.inc});
        tb.appendChild(el('tr', null, [el('td', {class: 'lb-c-inc'}, [a, c.uses[0] && c.uses[0][0] !== '_page' ? el('span', {class: 'lb-use1', text: c.uses[0][1]}) : null]),
          el('td', {text: c.type}), el('td', {class: 'lb-c-mode', text: modeOf(c.mode)}), el('td', {class: 'lb-c-src', text: srcOf([0, 0, 0, 0, c.src])})]));
      });
      tbl.appendChild(tb); listBox.appendChild(tbl);
      if (hits.length > shown) {
        var more = el('button', {type: 'button', class: 'lb-more', text: 'Show more (' + (hits.length - shown).toLocaleString() + ' more)'});
        more.addEventListener('click', function () { shown += 300; drawList(); });
        listBox.appendChild(more);
      }
    }
    drawList();
  }

  // ---------------------------------------------------------------- one chant
  function drawChant(c) {
    main.innerHTML = '';
    var back = el('a', {href: '#' + (S.type ? 'type=' + encodeURIComponent(S.type) : ''), class: 'lb-back', text: '‹ Chant library'});
    back.addEventListener('click', function (e) { e.preventDefault(); delete S.c; writeH(S); draw(); window.scrollTo(0, 0); });
    main.appendChild(el('nav', {class: 'lb-crumbs'}, [back, c.type ? ' · ' : '', c.type ? (function () { var a = el('a', {href: '#type=' + encodeURIComponent(c.type), text: c.type}); a.addEventListener('click', function (e) { e.preventDefault(); S = {type: c.type}; writeH(S); draw(); }); return a; })() : null]));
    main.appendChild(el('h1', {class: 'lb-title', text: c.inc}));
    var meta = el('dl', {class: 'lb-meta'});
    var row = function (k, v) { if (v) { meta.appendChild(el('dt', {text: k})); meta.appendChild(el('dd', null, [v])); } };
    row('Usage', c.type + (EN[c.type] && EN[c.type] !== c.type ? ' (' + EN[c.type] + ')' : ''));
    row('Mode', modeOf(c.mode));
    row('Source', c.src);
    if (c.gb) row('GregoBase', el('a', {href: 'https://gregobase.selapa.net/chant.php?id=' + c.gb, target: '_blank', rel: 'noopener', text: 'No. ' + c.gb + ' ›'}));
    main.appendChild(meta);
    var score = el('div', {class: 'chant lb-score'}, [el('p', {class: 'loading', text: 'Loading…'})]);
    main.appendChild(score);
    if (c.en) main.appendChild(el('p', {class: 'lb-en', text: c.en + (c.en.length >= 140 ? '…' : '')}));
    // where it is sung
    var uses = c.uses.filter(function (u) { return u[0] !== '_page'; });
    var pg = c.uses.filter(function (u) { return u[0] === '_page'; })[0];
    if (uses.length || pg) {
      main.appendChild(el('h2', {class: 'lb-h', text: 'Sung at'}));
      var ul = el('ul', {class: 'lb-uses'});
      uses.forEach(function (u) { ul.appendChild(el('li', null, [el('a', {href: 'index.html#' + u[0], text: u[1]})])); });
      if (pg) ul.appendChild(el('li', null, [el('a', {href: pg[1], text: {'office.html': 'The Office', 'holyweek.html': 'Holy Week', 'index.html': 'The Mass', 'processions.html': 'The processions'}[pg[1]] || pg[1]})]));
      main.appendChild(ul);
    }
    // the GABC
    var src = el('pre', {class: 'lb-gabc', hidden: ''});
    var tg = el('button', {type: 'button', class: 'linkbtn', text: 'Show the GABC'});
    tg.addEventListener('click', function () { src.hidden = !src.hidden; tg.textContent = src.hidden ? 'Show the GABC' : 'Hide the GABC'; });
    var dl = el('a', {href: c.file, download: (c.id + '.gabc').replace(/[^\w.-]/g, '_'), class: 'linkbtn', text: 'Download .gabc'});
    main.appendChild(el('p', {class: 'lb-tools'}, [tg, ' · ', dl]));
    main.appendChild(src);
    fetch(c.file).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); }).then(function (g) {
      src.textContent = g;
      score.innerHTML = '';
      var body = g.indexOf('%%') >= 0 ? g.split('%%').slice(1).join('%%') : g;
      if (window.OPChant) OPChant.render(score, body.trim(), {dropCap: true, label: (EN[c.type] || c.type).split(' ')[0], mode: c.mode, keepTP: true});
    }).catch(function () { score.innerHTML = ''; score.appendChild(el('p', {class: 'error', text: 'The score could not be loaded.'})); });
    window.scrollTo(0, 0);
  }

  window.addEventListener('hashchange', draw);
  draw();
})();
