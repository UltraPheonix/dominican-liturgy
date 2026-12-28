/* The site's shell (Joseph, 3 Dec 2026, design "A+E 1"): one menu on every page (a side rail on a computer, a tab bar
   on a phone), a search box over the whole site, and on the Mass page the settings split into "Settings" (my place, I am,
   show) and "This Mass" (the day, the form of Mass, the Kyriale, the rubrics' options). Moves the page's own controls; it
   adds no logic of its own to the Mass, so app.js keeps working on the same elements. */
(function () {
  'use strict';
  var d = document, path = (location.pathname.split('/').pop() || 'index.html');
  // a picture's whole address: the browser reads a bare one from the folder of the style sheet that uses it (min/), not from the page's
  var PD = new URL('art/pd/', d.baseURI).href;
  function el(tag, attrs, kids) {
    var e = d.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { if (k === 'text') e.textContent = attrs[k]; else e.setAttribute(k, attrs[k]); });
    (kids || []).forEach(function (c) { if (c) e.appendChild(typeof c === 'string' ? d.createTextNode(c) : c); });
    return e;
  }
  var LIB = ['shelves.html', 'booklet.html', 'breviary-rubrics.html', 'status.html', 'rubrics.html', 'caeremoniale.html', 'prayers.html', 'meditation.html', 'processions.html', 'about.html', 'library.html', 'psalms.html'];
  var TABS = [['index.html', 'Mass', './'], ['office.html', 'Office', 'office.html'], ['holyweek.html', 'Holy Week', 'holyweek.html'],
    ['library.html', 'Library', 'shelves.html']];
  function current(file) { return file === path || (path === '' && file === 'index.html') || (file === 'library.html' && LIB.indexOf(path) >= 0); }

  // ---- the menu
  // the menu itself is drawn by js/ui.js (its NAV list)
  if (d.querySelector('.top .nav')) d.body.classList.add('shell');
  function wayBack() { var up = el('a', {href: 'shelves.html', class: 'ln-up'}); up.innerHTML = '<svg width="8" height="13" viewBox="0 0 9 15" aria-hidden="true"><path d="M7.5 1.5 1.5 7.5 7.5 13.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>Library'; return up; }
  // the sections that have no row of the Library's books have the way back too, on a phone: the Booklets (at the head of the page, with its name under it), the Daily Ordo and the
  // Holy Week set (on their paintings) (28 Dec 2026, Joseph: "Finish those three")
  if (/^(booklet|ordo|holyweek-set)\.html$/.test(path) && window === window.top) {
    var bar = d.querySelector('.top .top-in'), wb = wayBack(); wb.classList.add('ln-bar', 'hide-print'); if (bar) bar.insertBefore(wb, bar.firstChild);
    if (path === 'booklet.html') { var bh = el('h1', {class: 'bk-h1 hide-print', text: 'Booklets'}), hb = function () { var b = d.getElementById('bld'); if (!b) return false; b.parentNode.insertBefore(bh, b); return true; };
      if (!hb()) { var oh = new MutationObserver(function () { if (hb()) oh.disconnect(); }); oh.observe(d.body, {childList: true, subtree: true}); } }
  }
  // the Library's own pages, under the menu
  if (LIB.indexOf(path) >= 0 && path !== 'shelves.html') {   // (the front page of the Library is the list of its books: it has no row of them)
    var inner = d.querySelector('.content .inner') || d.querySelector('main') || d.body;
    var sub = el('nav', {class: 'lib-nav hide-print', 'aria-label': 'Library'});
    // (24 Dec 2026, Joseph: "It feels very bloated": the row ran to eleven names, four of them on a phone's screen. The three books of
    // rubrics are one name, with their own small row under it; About and Status, which are not books, are a pair of their own,
    // opened from the foot of a page and from Settings, Help.)
    var RUBS = [['rubrics.html', 'Of the Missal', 'Missal'], ['breviary-rubrics.html', 'Of the Breviary', 'Breviary'], ['caeremoniale.html', 'Cæremoniale 1869', 'Cæremoniale']];
    var OURS = [['about.html', 'About &amp; sources', 'About'], ['status.html', 'Project status', 'Status']];
    var isOf = function (L) { return L.some(function (t) { return t[0] === path; }); };
    var names = function (nav, L, on) {
      L.forEach(function (t) {
        var a = el('a', {href: t[0]}); a.innerHTML = t[2] ? '<span class="lf">' + t[1] + '</span><span class="ls">' + t[2] + '</span>' : t[1];
        if (t[0] === on) a.setAttribute('aria-current', 'page');
        nav.appendChild(a);
      });
    };
    // on a phone one way back, as the Rites and the Processions have it: the front page of the Library holds all its books (28 Dec 2026)
    if (!isOf(OURS)) { sub.appendChild(wayBack()); sub.classList.add('ln-one'); }
    names(sub, isOf(OURS) ? OURS : [['library.html', 'Chants'], ['booklet.html', 'Booklets'], ['psalms.html', 'Psalm tones', 'Tones'], ['rubrics.html', 'Rubrics'],
      ['processions.html', 'Processions'], ['prayers.html', 'Prayers of the priest', 'Prayers'], ['meditation.html', 'Meditations'], ['holyweek.html', 'Holy Week']], isOf(RUBS) ? 'rubrics.html' : path);
    if (isOf(RUBS)) { var sub2 = el('nav', {class: 'lib-sub hide-print', 'aria-label': 'The books of rubrics'}); names(sub2, RUBS, path); inner.insertBefore(sub2, inner.firstChild); }
    inner.insertBefore(sub, inner.firstChild);
    if (path === 'booklet.html' && window === window.top) {   // (not in the preview, which is this page again in a frame) the Booklets, a tab of the Library since 22 Dec 2026: the row stands over the maker of the booklets, which js/booklet.js puts in after the page is read
      var over = function () { var b = d.getElementById('bld'); if (!b) return false; sub.classList.add('bk-nav'); b.parentNode.insertBefore(sub, b); return true; };
      if (!over()) { var ob = new MutationObserver(function () { if (over()) ob.disconnect(); }); ob.observe(d.body, {childList: true, subtree: true}); }
    }
    var cur = sub.querySelector('[aria-current]'), seen = function () { if (cur && cur.offsetLeft + cur.offsetWidth > sub.scrollLeft + sub.clientWidth) sub.scrollLeft = cur.offsetLeft - 20; };   // the page's own tab in sight
    seen(); window.addEventListener('load', seen);   // again once the page's own styles have settled (Status, 17 Dec 2026)
    // a fade at the side of the row that has more (a phone)
    var edges = function () { sub.classList.toggle('fl', sub.scrollLeft > 4); sub.classList.toggle('fr', sub.scrollLeft + sub.clientWidth < sub.scrollWidth - 4); };
    sub.addEventListener('scroll', edges, {passive: true}); window.addEventListener('resize', edges); edges();
  }

  // ---- search
  var tools = d.querySelector('.top .top-tools');
  var sbtn = el('button', {type: 'button', class: 'srch-btn', 'aria-label': 'Search', title: 'Search (Ctrl K)'});
  sbtn.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><span class="srch-l">Search</span><kbd>⌘K</kbd>';
  if (tools) tools.insertBefore(sbtn, tools.firstChild);
  // Emergency absolution: a button in the sidebar of every page; on a phone, which has no sidebar, the red cross beside Search (Joseph, 21 Dec 2026)
  if (tools && path !== 'emergency.html') {
    var emx = el('a', {class: 'em-cross', href: 'emergency.html', 'aria-label': 'Emergency absolution', title: 'Emergency absolution'});
    emx.innerHTML = '<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#B3261E"/><path fill="#fff" d="M10.300 5.500h3.400v4.800h4.800v3.400h-4.800v4.800h-3.400v-4.800H5.500v-3.400h4.800z"/></svg><span>Emergency</span>';
    tools.insertBefore(emx, tools.firstChild);
  }
  var dlg = el('div', {class: 'srch hide-print', role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Search', hidden: ''});
  var inp = el('input', {type: 'text', enterkeyhint: 'search', placeholder: window.innerWidth < 500 ? 'Ask: “Vespers tonight”…' : 'Ask: “booklets for Sunday”, “Vespers tonight”…', 'aria-label': 'Search the site', autocomplete: 'off', spellcheck: 'false'});
  var res = el('div', {class: 'srch-res', role: 'listbox'});
  var box = el('div', {class: 'srch-box'}, [el('div', {class: 'srch-in'}, [inp, el('button', {type: 'button', class: 'srch-x', 'aria-label': 'Close search', text: '×'})]), res]);
  dlg.appendChild(box);
  d.body.appendChild(dlg);
  var TYPE_EN = {Introitus: 'Introit', 'Graduale (Responsorium)': 'Gradual', Alleluia: 'Alleluia', Tractus: 'Tract', Sequentia: 'Sequence', Offertorium: 'Offertory', Communio: 'Communion',
    Hymnus: 'Hymn', Antiphona: 'Antiphon', Responsorium: 'Responsory', 'Responsorium breve': 'Short responsory', Praefatio: 'Preface', Versus: 'Versicle'};
  var loaded = null;
  function loadIndex() {
    if (loaded) return loaded;
    loaded = new Promise(function (ok) {
      // the index of the pages, then the chant library's (data/library_ix.js): every chant, as 'Chant' rows
      var add = function (src) { return new Promise(function (res) { var s = el('script', {src: src}); s.onload = res; s.onerror = res; d.head.appendChild(s); }); };
      (window.SEARCH ? Promise.resolve() : add('data/search.js')).then(function () { return window.LIBRARY_IX ? null : add('data/library_ix.js'); }).then(function () {
        var rows = (window.SEARCH || []).slice();
        // (the book's name without "Dominican version", which every chant would otherwise match: "dominic")
        (window.LIBRARY_IX || []).forEach(function (c) { rows.push(['Chant', String(c[1] || '').replace(/\\[a-z]+/g, '').replace(/\s+/g, ' '), [TYPE_EN[c[2]] || c[2], c[3] && /^[1-8]$/.test(c[3]) ? 'mode ' + c[3] : '', String(c[4] || '').replace(/,?\s*Dominican version|, transcribed here/, '')].filter(Boolean).join(' · '), 'library.html#c=' + encodeURIComponent(c[0])]); });
        // the psalm-tone tool (psalms.html): the page, every psalm, the Gospel canticles
        rows.push(['Page', 'Psalm tones', 'any psalm or canticle in any Dominican tone; how the psalms are sung', 'psalms.html']);
        // the Hours of the Office, today
        [['Matutinum', 'Matins'], ['Laudes', 'Lauds'], ['Prima', 'Prime'], ['Tertia', 'Terce'], ['Sexta', 'Sext'], ['Nona', 'None'], ['Vespera', 'Vespers'], ['Completorium', 'Compline']].forEach(function (h) {
          rows.push(['Hour', h[1], h[0] + ' · the Office of today', 'office.html#' + h[0]]);
        });
        rows.push(['Page', 'Little Office of Our Lady', 'Officium parvum B. Mariæ V., every Hour by the season, with its notes', 'office.html#&o=bmv']);
        rows.push(['Page', 'Office of the Dead', 'Officium Defunctorum: Vespers, Matins and Lauds for any day; for a man, a woman, a priest, a bishop, an anniversary', 'office.html#Vespera&o=dead']);
        rows.push(['Page', 'Emergency absolution', 'in danger of death: absolution, baptism, anointing, the blessing of the dying, sorrow for sin', 'emergency.html']);
        rows.push(['Page', 'Library', 'every chant, the psalm tones, the rubrics, the Cæremoniale', 'library.html'], ['Page', 'Booklets', 'print the choir, priest, people and readings booklets', 'booklet.html'],
          ['Page', 'Daily Ordo', 'the day in short: the Mass, Gloria, Credo, Preface, commemorations; a week to print', 'ordo.html'], ['Page', 'Holy Week', 'the rites of Holy Week, 1939 and 1959', 'holyweek.html'], ['Page', 'Other Sacraments + Rites', 'the Dominican rites of Penance and of the Anointing of the sick', 'rites.html'], ['Page', 'Absolution in Confession', 'the Dominican forms: common, shorter, in danger of death, for a Jubilee', 'rites.html#confession'], ['Page', 'General Absolution', 'for friars and sisters: great feasts, Chapters, elections, the plenary indulgence', 'rites.html#general'], ['Page', 'Blessing of the dying', 'the Apostolic Blessing at the hour of death', 'rites.html#dying'], ['Page', 'The Anointing of a Sick Friar', 'Extreme Unction, last rites, the apostolic blessing at the hour of death; for a friar or a sister', 'rites.html#anointing'], ['Page', 'Holy Week set', 'the whole week in one printed booklet: choir, priest, people, readings', 'holyweek-set.html'], ['Page', 'Rubrics', 'the rubrics of the Missal', 'rubrics.html'], ['Page', 'Cæremoniale', 'the Cæremoniale of the Order, 1869', 'caeremoniale.html'], ['Page', 'Today', 'the day, the Hour now, the week', 'today.html'], ['Page', 'Settings', 'language, text size, animations, calendar, the app and offline, booklets', 'settings.html']);
        for (var pn = 1; pn <= 150; pn++) rows.push(['Psalm tone', 'Psalm ' + pn, 'in any of the psalm tones', 'psalms.html#ps=' + pn]);
        [['232', 'Magnificat'], ['231', 'Benedictus'], ['233', 'Nunc dimittis']].forEach(function (c) { rows.push(['Psalm tone', c[1], 'the canticle in any of the psalm tones', 'psalms.html#ps=' + c[0]]); });
        ok(rows);
      });
    });
    return loaded;
  }
  function norm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/æ/g, 'ae').replace(/œ/g, 'oe').replace(/j/g, 'i'); }
  var MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];
  function dateHit(q) {   // "3 dec", "dec 3", "2027-02-02"
    var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(q.trim()), dt = null;
    if (m) dt = m[0];
    else {
      var a = /^(\d{1,2})\s+([a-z]{3})[a-z]*\.?(?:\s+(\d{4}))?$/.exec(q.trim()) || null, b = /^([a-z]{3})[a-z]*\.?\s+(\d{1,2})(?:,?\s+(\d{4}))?$/.exec(q.trim());
      var day, mon, yr;
      if (a) { day = +a[1]; mon = MONTHS.indexOf(a[2]); yr = a[3]; } else if (b) { day = +b[2]; mon = MONTHS.indexOf(b[1]); yr = b[3]; }
      if (mon >= 0 && day) { var y = yr ? +yr : new Date().getFullYear(); dt = y + '-' + String(mon + 1).padStart(2, '0') + '-' + String(day).padStart(2, '0'); }
    }
    return dt ? ['Day', 'The Mass of ' + dt, 'Go to that day', 'index.html#&d=' + dt] : null;
  }
  // ---- a better search (Joseph, 4 Dec 2026: "improve search more with more features"): the English and Latin names of the
  // feasts and seasons for each other; a word misspelt by one letter; the words found marked; the kinds to filter by, with
  // their counts; the searches and the pages opened lately; the Hours of the Office as places to go
  var SYN = {christmas: 'nativitas natali', nativity: 'nativitas', easter: 'pascha paschae resurrectionis', lent: 'quadragesima quadragesimae', advent: 'adventus adventu',
    pentecost: 'pentecostes', epiphany: 'epiphania', ascension: 'ascensio', 'ash': 'cinerum cineres', ember: 'quatuor temporum', 'palm': 'palmis palmarum',
    'holy thursday': 'cena domini coena', 'maundy': 'cena domini coena', 'good friday': 'parasceve', 'holy saturday': 'sabbato sancto', mary: 'maria mariae bmv', 'our lady': 'mariae bmv',
    dominic: 'dominici dominicus', thomas: 'thomae', 'all saints': 'omnium sanctorum', 'all souls': 'defunctorum', requiem: 'defunctorum requiem', dead: 'defunctorum',
    'corpus christi': 'corporis christi', trinity: 'trinitatis', sunday: 'dominica', vespers: 'vesperae vespera', compline: 'completorium', lauds: 'laudes', matins: 'matutinum'};
  var KINDS = [['', 'All'], ['Mass', 'Masses'], ['Chant', 'Chants'], ['Rubric', 'Rubrics'], ['Cæremoniale', 'Cæremoniale'], ['Hour', 'Office'], ['Rite', 'Rites'], ['Blessing', 'Blessings'], ['Psalm tone', 'Psalms'], ['Page', 'Pages']];
  var kindNow = '';
  function lev1(a, b2) {
    if (a === b2) return true;
    var la = a.length, lb = b2.length; if (Math.abs(la - lb) > 1) return false;
    var i = 0, j = 0, e = 0;
    while (i < la && j < lb) { if (a[i] === b2[j]) { i++; j++; continue; } if (++e > 1) return false; if (la > lb) i++; else if (lb > la) j++; else { i++; j++; } }
    return e + (la - i) + (lb - j) <= 1;
  }
  function fuzzyIn(w, words) { for (var i = 0; i < words.length; i++) { var x = words[i]; if (x.length >= 4 && (lev1(w, x) || (x.length > w.length && lev1(w, x.slice(0, w.length))))) return true; } return false; }
  function lsJ(k) { try { return JSON.parse(localStorage.getItem(k) || '[]'); } catch (e) { return []; } }
  function lsPush(k, v, eq, n) { try { var a = lsJ(k).filter(function (x) { return !eq(x, v); }); a.unshift(v); localStorage.setItem(k, JSON.stringify(a.slice(0, n))); } catch (e) {} }
  function search(q) {
    return loadIndex().then(function (ix) {
      var n = norm(q).trim(); if (!n) return [];
      // the other names of what was asked (Christmas: Nativitas), added as alternatives
      var syn = []; Object.keys(SYN).forEach(function (k) { if ((' ' + n + ' ').indexOf(' ' + k + ' ') >= 0) syn.push(SYN[k].split(' ')); });
      // little words left out when there are others (mass for christmas; st thomas: "S. Thomæ"); "st" and "saint" ask for a saint
      var STOP = /^(the|of|for|a|an|on|in|at|to|mass|feast|day|st|s|saint|sts|saints|my|me|please|show)$/;
      var all0 = n.split(/\s+/), saint = all0.some(function (w) { return /^(st|s|saint|sts|saints)$/.test(w); });
      var toks = all0.filter(function (w) { return !STOP.test(w); }); if (!toks.length) toks = all0;
      var out = [], fz = [], loose = [];
      var KW = {Answer: 0, Do: 0, Day: 0, Mass: 0, Hour: 0, Page: 1, Kyriale: 1, Chant: 2, Procession: 2, Prayers: 2, 'Psalm tone': 3, Rubric: 4, 'Cæremoniale': 5};
      // a word asked must begin a word of the row (Joseph, 4 Dec 2026: "more precise"); found only inside a word, the row
      // is kept apart and shown only when there are few others
      var starts = function (all, w) { return all.indexOf(w) === 0 || all.indexOf(' ' + w) >= 0 || /^\d/.test(w) && all.indexOf(w) >= 0; };
      ix.forEach(function (r) {
        var t = norm(r[1]), s2 = norm(r[2]), k = norm(r[0]), all = (t + ' ' + s2 + ' ' + k).replace(/[^a-z0-9]+/g, ' ');
        var exact = toks.every(function (w) { return starts(all, w); });
        if (!exact && toks.every(function (w) { return all.indexOf(w) >= 0; })) { loose.push(r); return; }
        var bySyn = !exact && syn.length && syn.some(function (alts) { return alts.some(function (a2) { return all.indexOf(a2) >= 0; }); }) &&
          toks.every(function (w) { return all.indexOf(w) >= 0 || Object.keys(SYN).some(function (kk) { return kk.split(' ').indexOf(w) >= 0; }); });
        if (exact || bySyn) {
          var score = (t.indexOf(n) === 0 ? 0 : t.indexOf(n) >= 0 ? 1 : toks.every(function (w) { return t.indexOf(w) >= 0; }) ? 2 : 3) * 10 + Math.min(9, t.length / 20 | 0) + (bySyn ? 5 : 0);
          // a whole word of the title first (dominic: St Dominic before Dominica, Dominican)
          var tw = ' ' + t.replace(/[^a-z0-9]+/g, ' ') + ' ', sw = ' ' + s2.replace(/[^a-z0-9]+/g, ' ') + ' ';
          var synW = [].concat.apply([], syn);
          if (toks.every(function (w) { return tw.indexOf(' ' + w + ' ') >= 0 || tw.indexOf(' ' + w + 'i ') >= 0 || tw.indexOf(' ' + w + 'us ') >= 0; })) score -= 25;
          else if (synW.some(function (a2) { return tw.indexOf(' ' + a2) >= 0; })) score -= bySyn ? 8 : 18;   // by its other name (Christmas: Nativitas)
          else if (toks.every(function (w) { return sw.indexOf(' ' + w + ' ') >= 0; })) score -= 12;
          if (saint && /(^| )(s|b|ss|st|saint)( |$)|^\d+ [a-z]+ s /.test(tw + ' ' + sw)) score -= 15;   // a saint asked for: the saints' days first
          score += (KW[r[0]] != null ? KW[r[0]] : 3) * 3;   // a Mass or an Hour before a rubric about it
          var up = (r[1].match(/[A-ZÆŒ]/g) || []).length, lo = (r[1].match(/[a-zæœ]/g) || []).length;
          if (up > 6 && up > lo && !bySyn) score -= 8;   // a feast the calendar prints in capitals (a greater feast) before the lesser
          out.push([score, r]);
        } else if (toks.some(function (w) { return w.length >= 5; })) fz.push([r, all]);
      });
      if (out.length < 5) loose.forEach(function (r) { out.push([50, r]); });
      // nothing found as written: a word misspelt by one letter (Rorrate, Asumption); said so at the top
      fixedQ = '';
      if (out.length < 3) fz.forEach(function (x) {
        var ws = x[1].split(/[^a-z0-9]+/);
        var ok = toks.every(function (w) { return x[1].indexOf(w) >= 0 || (w.length >= 5 && fuzzyIn(w, ws)); });
        if (ok) { out.push([60, x[0]]); if (!fixedQ) fixedQ = toks.map(function (w) { if (x[1].indexOf(w) >= 0) return w; for (var i = 0; i < ws.length; i++) if (ws[i].length >= 4 && lev1(w, ws[i])) return ws[i]; return w; }).join(' '); }
      });
      out.sort(function (a, b2) { return a[0] - b2[0]; });
      var hits = out.map(function (x) { return x[1]; }), dh = dateHit(n);
      var asks = [];
      try { if (window.OPAsk) asks = window.OPAsk.parse(q, new Date(), ix); } catch (e) { if (window.console) console.warn('ask', e); }
      if (dh && !asks.length) hits.unshift(dh);
      return asks.concat(hits);
    });
  }
  var seq = 0, sel = 0, lastHits = [], fixedQ = '';
  var kindBar = el('div', {class: 'srch-kinds', role: 'tablist', 'aria-label': 'Kind'});
  box.insertBefore(kindBar, res);
  function hl(text, q) {   // the words found, marked
    var span = el('span'), t = String(text || ''), words = norm(q).split(/\s+/).filter(function (w) { return w.length > 1; });
    if (!words.length) { span.textContent = t; return span; }
    var nt = norm(t), marks = [];
    words.forEach(function (w) { var i = nt.indexOf(w); while (i >= 0) { marks.push([i, i + w.length]); i = nt.indexOf(w, i + w.length); } });
    if (!marks.length || nt.length !== t.length) { span.textContent = t; return span; }
    marks.sort(function (a, b2) { return a[0] - b2[0]; });
    var pos = 0;
    marks.forEach(function (m) { if (m[0] < pos) return; span.appendChild(d.createTextNode(t.slice(pos, m[0]))); span.appendChild(el('mark', {text: t.slice(m[0], m[1])})); pos = m[1]; });
    span.appendChild(d.createTextNode(t.slice(pos)));
    return span;
  }
  function drawKinds(hits) {
    kindBar.innerHTML = '';
    var c = {}; hits.forEach(function (r) { var k = r[0] === 'Do' || r[0] === 'Answer' ? '' : r[0]; c[k] = (c[k] || 0) + 1; });
    var shownK = KINDS.filter(function (k) { return !k[0] || c[k[0]]; });
    kindBar.hidden = !hits.length || shownK.length < 3;
    shownK.forEach(function (k) {
      var b2 = el('button', {type: 'button', role: 'tab', class: 'srch-kind' + (kindNow === k[0] ? ' on' : ''), 'aria-selected': String(kindNow === k[0])}, [k[1], k[0] ? el('small', {text: ' ' + c[k[0]]}) : null]);
      b2.addEventListener('click', function () { kindNow = k[0]; render(lastHits); inp.focus(); });
      kindBar.appendChild(b2);
    });
  }
  function render(hits) {
    lastHits = hits;
    res.innerHTML = ''; sel = 0;
    drawKinds(hits);
    if (!hits.length) {
      kindBar.hidden = true;
      if (inp.value.trim()) { res.appendChild(el('p', {class: 'srch-none', text: 'Nothing found. Try fewer words, or the Latin or English name.'})); return; }
      // the searches and pages lately, then examples to tap
      var rq = lsJ('srchRecent'), rp = lsJ('srchPages');
      if (rp.length) {
        res.appendChild(el('div', {class: 'srch-k', text: 'Opened lately'}));
        rp.slice(0, 5).forEach(function (r) { var a = el('a', {href: r[3], class: 'srch-r', role: 'option'}, [el('b', {text: r[1]}), r[2] ? el('span', {text: r[2]}) : null]); a.addEventListener('click', close); res.appendChild(a); });
      }
      var ex = el('div', {class: 'srch-ex'}, [el('p', {class: 'srch-none', text: rq.length ? 'Searched lately:' : 'Ask for a day, a booklet, an Hour, a chant or a rubric. For example:'})]);
      (rq.length ? rq.slice(0, 6) : ['booklets for Sunday', 'Vespers tonight', 'when is Ash Wednesday', 'is there a Credo on Sunday', 'choir booklet Christmas midnight', 'what should I pray now', 'kyrie iv', 'prostration']).forEach(function (x) {
        var b2 = el('button', {type: 'button', class: 'srch-pill', text: x});
        b2.addEventListener('click', function () { inp.value = x; inp.dispatchEvent(new Event('input')); inp.focus(); });
        ex.appendChild(b2);
      });
      if (rq.length) { var clr = el('button', {type: 'button', class: 'srch-clear', text: 'Clear'}); clr.addEventListener('click', function () { try { localStorage.removeItem('srchRecent'); localStorage.removeItem('srchPages'); } catch (e) {} render([]); }); ex.appendChild(clr); }
      res.appendChild(ex); return;
    }
    if (fixedQ && fixedQ !== norm(inp.value).trim()) res.appendChild(el('p', {class: 'srch-fix'}, ['Nothing for “' + inp.value.trim() + '”: showing ', el('b', {text: fixedQ}), '.']));
    var list = kindNow ? hits.filter(function (r) { return r[0] === kindNow; }) : hits;
    // each kind together, the kinds in the order of their best result
    var ko = []; list.forEach(function (r) { if (ko.indexOf(r[0]) < 0) ko.push(r[0]); });
    list = [].concat.apply([], ko.map(function (k) { return list.filter(function (r) { return r[0] === k; }); }));
    // all kinds: the first few of each, and "all N" to see the rest
    var per = {}, last = '', q = inp.value, shownN = 0;
    list.forEach(function (r, i) {
      var kind = r[0] === 'Do' ? 'Go to' : r[0];
      per[kind] = (per[kind] || 0) + 1;
      if (!kindNow && per[kind] > (r[0] === 'Do' || r[0] === 'Answer' ? 6 : 5)) {
        if (per[kind] === (r[0] === 'Do' || r[0] === 'Answer' ? 7 : 6)) {
          var tot = list.filter(function (x) { return x[0] === r[0]; }).length;
          var more = el('button', {type: 'button', class: 'srch-more', text: 'All ' + tot + ' ' + ((KINDS.filter(function (k) { return k[0] === r[0]; })[0] || [0, kind])[1]).toLowerCase() + ' ›'});
          more.addEventListener('click', function () { kindNow = r[0]; render(lastHits); inp.focus(); });
          res.appendChild(more);
        }
        return;
      }
      if (shownN >= 120) return;
      if (kind !== last) { res.appendChild(el('div', {class: 'srch-k', text: kind})); last = kind; }
      var best = shownN === 0 && r[0] !== 'Answer' && r[0] !== 'Do' && !kindNow;
      var a = el('a', {href: r[3], class: 'srch-r' + (r[0] === 'Answer' ? ' srch-ans' : r[0] === 'Do' ? ' srch-do' : '') + (best ? ' srch-best' : ''), role: 'option', id: 'srch-' + i}, [el('b', null, [hl(r[1], q)]), r[2] ? el('span', null, [hl(r[2], q)]) : null]);
      var remember = function () { lsPush('srchRecent', inp.value.trim(), function (x, v) { return x === v; }, 8); lsPush('srchPages', r, function (x, v) { return x[3] === v[3]; }, 8); close(); };
      a.addEventListener('click', remember);
      // what one does next with it, at a tap (a Mass: its booklets; an Hour: tomorrow's; a chant: the days it is sung)
      var acts = [], mk = /^index\.html#([^&]+)/.exec(r[3]);
      if (r[0] === 'Mass' && mk) acts.push(['Booklets', 'booklet.html#' + mk[1]], ['Choir book', 'booklet.html?b=choir#' + mk[1]]);
      if (r[0] === 'Hour') { var tm = new Date(Date.now() + 864e5); acts.push(['Tomorrow', r[3] + '&d=' + tm.getFullYear() + '-' + String(tm.getMonth() + 1).padStart(2, '0') + '-' + String(tm.getDate()).padStart(2, '0')]); }
      if (r[0] === 'Psalm tone') acts.push(['How to sing it', 'psalms.html#how']);
      var row = acts.length ? el('div', {class: 'srch-row'}, [a, el('span', {class: 'srch-acts'}, acts.map(function (x) { var l = el('a', {href: x[1], text: x[0]}); l.addEventListener('click', remember); return l; }))]) : a;
      res.appendChild(row); shownN++;
    });
    mark();
  }
  function mark() { var rs = res.querySelectorAll('.srch-r'); rs.forEach(function (a, i) { a.classList.toggle('on', i === sel); }); if (rs[sel]) rs[sel].scrollIntoView({block: 'nearest'}); }
  inp.addEventListener('input', function () { var my = ++seq; if (!inp.value.trim()) kindNow = ''; search(inp.value).then(function (h) { if (my === seq) render(h); }); });
  inp.addEventListener('keydown', function (e) {
    var rs = res.querySelectorAll('.srch-r');
    if (e.key === 'ArrowDown') { sel = Math.min(rs.length - 1, sel + 1); mark(); e.preventDefault(); }
    else if (e.key === 'ArrowUp') { sel = Math.max(0, sel - 1); mark(); e.preventDefault(); }
    else if (e.key === 'Enter' && rs[sel]) { e.preventDefault(); rs[sel].click(); }   // the link's own click: the curtain, then the page (js/ui.js)
    else if (e.key === 'Tab' && !kindBar.hidden && kindBar.children.length) {   // Tab: the next kind
      e.preventDefault();
      var ks = Array.prototype.map.call(kindBar.children, function (b2, i) { return i; }), cur = Array.prototype.findIndex.call(kindBar.children, function (b2) { return b2.classList.contains('on'); });
      kindBar.children[(cur + (e.shiftKey ? ks.length - 1 : 1)) % ks.length].click();
    }
    else if (e.key === 'Escape') close();
  });
  function open(q) { dlg.hidden = false; d.body.classList.add('srch-open'); render([]); loadIndex(); inp.focus();
    if (typeof q === 'string') { inp.value = q; inp.dispatchEvent(new Event('input')); }   // opened with text (the Today page's box)
    setTimeout(function () { inp.focus(); if (typeof q !== 'string') inp.select(); }, 30); }
  function close() { dlg.hidden = true; d.body.classList.remove('srch-open'); }
  sbtn.addEventListener('click', function () { open(); });
  window.OPSearch = {open: open, close: close};   // js/today.js
  box.querySelector('.srch-x').addEventListener('click', close);
  dlg.addEventListener('click', function (e) { if (e.target === dlg) close(); });
  // a quick swipe up on the search card puts it away (11 Dec 2026), as it came down from the top
  (function () { var y0 = 0, x0 = 0, t0 = 0;
    box.addEventListener('touchstart', function (e) { if (e.touches.length === 1) { y0 = e.touches[0].clientY; x0 = e.touches[0].clientX; t0 = Date.now(); } }, {passive: true});
    box.addEventListener('touchend', function (e) {
      var t = e.changedTouches[0], dy = t.clientY - y0, dx = t.clientX - x0;
      if (dy < -70 && Math.abs(dy) > Math.abs(dx) * 2 && Date.now() - t0 < 450) { var r = box.querySelector('.srch-res, .srch-list'); if (!r || r.scrollTop <= 0) { box.classList.add('srch-away'); setTimeout(function () { box.classList.remove('srch-away'); close(); }, 180); } }
    }, {passive: true}); })();
  d.addEventListener('keydown', function (e) {
    if ((e.metaKey || e.ctrlKey) && (e.key === 'k' || e.key === 'K')) { e.preventDefault(); dlg.hidden ? open() : close(); }
    else if (e.key === '/' && dlg.hidden && !/INPUT|TEXTAREA|SELECT/.test((d.activeElement || {}).tagName || '')) { e.preventDefault(); open(); }
  });
  // a link from the search to a place in this same page: the hash change is enough on the Mass page (app.js reads it)
  window.addEventListener('hashchange', function () { if (!dlg.hidden) close(); });

  // the part chosen ("I am"), on the page's root, so a phone can set the priest's and the pews' Mass a size larger (shell.css)
  var root = d.documentElement;
  function roleMark() { var r = load('role'); if (r) root.setAttribute('data-role', r); else root.removeAttribute('data-role'); }
  roleMark(); window.addEventListener('storage', roleMark);

  // the Office: the screen kept awake while the page is open, if the browser allows it (16 Dec 2026)
  if (path === 'office.html' && 'wakeLock' in navigator) (function () {
    var lock = null;
    function keep() {
      if (d.visibilityState === 'visible') { if (!lock) navigator.wakeLock.request('screen').then(function (w) { lock = w; w.addEventListener('release', function () { lock = null; }); }).catch(function () {}); }
      else if (lock) { lock.release().catch(function () {}); lock = null; }
    }
    d.addEventListener('visibilitychange', keep); keep();
  })();

  // ---- the phone as an app (Joe, 16 Dec 2026: "it still looks like a website, make it look like an app"): the top bar names the
  // page in large type, as an app does, in place of the site's name (shell.css shows it below 768 px only); on Today, the date over it
  (function () {
    var inn = d.querySelector('.top .top-in'), cur = d.querySelector('.top .nav a[aria-current="page"]'); if (!inn) return;
    var NAMES = {'today.html': 'Today', 'index.html': 'Mass', '': 'Mass', 'office.html': 'Office', 'booklet.html': 'Booklets', 'holyweek.html': 'Holy Week',
      'holyweek-set.html': 'Holy Week set', 'ordo.html': 'Daily Ordo', 'propers.html': 'Propers', 'rites.html': 'Rites', 'emergency.html': 'Emergency', 'about.html': 'About', 'settings.html': 'Settings', 'status.html': 'Status'};
    var name = NAMES[path] || (/^(shelves|library|rubrics|psalms|breviary-rubrics|caeremoniale|prayers|meditation|processions)\.html$/.test(path) ? 'Library' : '') ||
      (cur ? cur.textContent.trim() : 'Dominican Rite');
    var t = el('div', {class: 'ph-ttl', 'aria-hidden': 'true'});
    if (path === 'today.html') {
      var n = new Date(), WD = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
        MO = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
      t.appendChild(el('span', {class: 'ph-ttl-k', text: WD[n.getDay()] + ' ' + n.getDate() + ' ' + MO[n.getMonth()]}));
    }
    var tt = el('span', {class: 'ph-ttl-t', text: name}); t.appendChild(tt);
    if (path === 'rites.html') { var nm = function () { tt.textContent = /^#blessings/.test(location.hash) ? 'Blessings' : 'Rites'; }; nm(); window.addEventListener('hashchange', nm); }   // (the Blessings have a tab of their own)
    var br = inn.querySelector('.brand'); inn.insertBefore(t, br ? br.nextSibling : inn.firstChild);
    d.body.classList.add('ph-app', 'ph-' + ((path || 'index.html').replace(/\.html$/, '') || 'index'));   /* ph-index, ph-office ...: each page's own phone styles */
  })();

  // ---- the Mass on a phone: the feast as a card in the day's colour, its rank over the title (the line the date bar holds on a computer)
  if (path === 'index.html' || path === '') (function () {
    var pills = d.getElementById('pills'), mh = d.getElementById('mhead'); if (!pills || !mh) return;
    function sync() {
      var dot = pills.querySelector('.dot'), c = dot ? getComputedStyle(dot).backgroundColor : '';
      if (/^rgba?\(2[3-5]\d, 2[3-5]\d, 2[3-5]\d/.test(c)) c = '#b8933a';   /* white vestments: gold, so the card's edge shows */
      if (c && !/rgba\(0, 0, 0, 0\)/.test(c)) mh.style.setProperty('--lit', c);
      var h = mh.querySelector('.mass-head'); if (!h) return;
      var k = h.querySelector('.ph-kick'); if (!k) { k = el('p', {class: 'ph-kick hide-print'}); h.insertBefore(k, h.firstChild); }
      var t = pills.textContent.trim().replace(/\s*·\s*per annum$/i, ''); if (k.textContent !== t) k.textContent = t;
    }
    sync();
    new MutationObserver(sync).observe(pills, {childList: true, subtree: true, characterData: true, attributes: true});
    new MutationObserver(sync).observe(mh, {childList: true});
  })();

  // ---- the Office on a phone: the Hours are one row you swipe, so the Hour shown is brought into the row's view whenever it changes
  if (path === 'office.html') (function () {
    var row = d.getElementById('hours'); if (!row) return;
    function show() { var on = row.querySelector('.sbtn.on'); if (on && row.scrollWidth > row.clientWidth + 4) row.scrollTo({left: Math.max(0, on.offsetLeft - row.clientWidth / 2 + on.offsetWidth / 2), behavior: 'smooth'}); }
    requestAnimationFrame(show);
    new MutationObserver(show).observe(row, {subtree: true, attributes: true, attributeFilter: ['class']});
  })();

  // ---- the reader (Joe, 16 Dec 2026: "I'm asking you to redesign"): on a phone the Mass and Holy Week read like a book. The row of
  // parts at the top gives way to one floating button at the foot of the screen that names the part being read and shows how far
  // through it is; a tap opens the contents as a sheet, a tap on a part goes there (by the row's own link, so nothing else
  // changes). Its gear opens Settings, so Settings is at hand while the bars are away (shell.css hides the tab bar while reading).
  (function () {
    var jump = d.getElementById('jump');
    if (!jump || !window.matchMedia) return;
    var mq = matchMedia('(max-width: 767px)');
    var cap = el('div', {class: 'ph-cap hide-print', role: 'group', 'aria-label': 'Contents'});
    var btn = el('button', {type: 'button', class: 'ph-cap-b', 'aria-haspopup': 'dialog', 'aria-label': 'Contents'}, [
      el('span', {class: 'ph-cap-i', 'aria-hidden': 'true'}), el('span', {class: 'ph-cap-n', text: ''}), el('span', {class: 'ph-cap-c', 'aria-hidden': 'true', text: '⌃'})]);
    var gear = el('button', {type: 'button', class: 'ph-cap-g', 'aria-label': 'Settings'});
    gear.innerHTML = '<svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true"><path fill="currentColor" d="M19.4 13a7.6 7.6 0 0 0 0-2l2.1-1.6-2-3.4-2.5 1a7.4 7.4 0 0 0-1.7-1L15 3.3h-4l-.4 2.7a7.4 7.4 0 0 0-1.7 1l-2.5-1-2 3.4L6.5 11a7.6 7.6 0 0 0 0 2l-2.1 1.6 2 3.4 2.5-1a7.4 7.4 0 0 0 1.7 1l.4 2.7h4l.4-2.7a7.4 7.4 0 0 0 1.7-1l2.5 1 2-3.4zM13 15.5a3.5 3.5 0 1 1 0-7 3.5 3.5 0 0 1 0 7z" transform="translate(-1 0)"/></svg>';
    var bar = el('span', {class: 'ph-cap-p', 'aria-hidden': 'true'});
    cap.appendChild(btn); cap.appendChild(gear); cap.appendChild(bar);
    d.body.appendChild(cap);
    gear.addEventListener('click', function () { var b = d.querySelector('.top .us-btn'); if (b) b.click(); });
    // the contents, as a sheet
    var scrim = el('div', {class: 'ph-toc-scrim', hidden: ''});
    var sh = el('div', {class: 'ph-toc', role: 'dialog', 'aria-modal': 'true', 'aria-label': jump.getAttribute('aria-label') || 'Contents', hidden: ''});
    d.body.appendChild(scrim); d.body.appendChild(sh);
    function close() { sh.classList.remove('open'); scrim.classList.remove('open'); setTimeout(function () { sh.hidden = true; scrim.hidden = true; }, 260); btn.focus(); }
    function open() {
      sh.textContent = '';
      var head = el('div', {class: 'ph-toc-h'}, [el('span', {text: (d.querySelector('#mhead h1, .mass-head h1') || {}).textContent || 'Contents'})]);
      var x = el('button', {type: 'button', class: 'ph-toc-x', 'aria-label': 'Close', text: '×'}); x.addEventListener('click', close); head.appendChild(x);
      sh.appendChild(head);
      var ol = el('ol', {class: 'ph-toc-l'});
      Array.prototype.forEach.call(jump.querySelectorAll('a'), function (a, i) {
        var li = el('li', {}, [el('button', {type: 'button', class: 'ph-toc-a' + (a.classList.contains('on') ? ' on' : '')}, [el('span', {class: 'ph-toc-no', text: String(i + 1)}), el('span', {text: a.textContent})])]);
        li.firstChild.addEventListener('click', function () { close(); setTimeout(function () { a.click(); }, 30); });
        ol.appendChild(li);
      });
      sh.appendChild(ol);
      sh.hidden = false; scrim.hidden = false;
      requestAnimationFrame(function () { sh.classList.add('open'); scrim.classList.add('open'); var on = sh.querySelector('.on'); (on || x).focus(); if (on) on.scrollIntoView({block: 'center'}); });
    }
    btn.addEventListener('click', open);
    scrim.addEventListener('click', close);
    sh.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
    function name() {
      var on = jump.querySelector('a.on') || jump.querySelector('a');
      btn.querySelector('.ph-cap-n').textContent = on ? on.textContent : '';
      cap.classList.toggle('none', !jump.querySelector('a'));
    }
    name();
    new MutationObserver(name).observe(jump, {subtree: true, childList: true, attributes: true, attributeFilter: ['class']});
    var tick = 0, last = 0;
    window.addEventListener('scroll', function () {
      if (tick) return; tick = requestAnimationFrame(function () {
        tick = 0; var h = d.documentElement, m = h.scrollHeight - innerHeight;
        bar.style.setProperty('--p', (m > 0 ? Math.min(1, Math.max(0, h.scrollTop / m)) : 0).toFixed(3));
        // nothing stands over the prayer while one reads on; a little back and it is there (as on the Office)
        var y = h.scrollTop; if (y <= 240) cap.classList.remove('up'); else if (y < last - 5) cap.classList.add('up'); else if (y > last + 5) cap.classList.remove('up');
        if (Math.abs(y - last) > 5) last = y;
      });
    }, {passive: true});
  })();

  // ---- the Mass on a phone opens on a picture of the season, as Today does, with the feast over it (public-domain works,
  // art/pd/CREDITS.md; chosen from the feast's own names)
  if (path === 'index.html' || path === '') (function () {
    var mh = d.getElementById('mhead'); if (!mh) return;
    function art() {
      if (!window.OPDayPicture || !mh.textContent.trim()) return;   // (it stands further down in this file; and not before the feast is there: a picture chosen from nothing was downloaded and thrown away)
      var w = mh.textContent, f = '', v = (d.getElementById('date') || {}).value || '', t = /^\d{4}-\d\d-\d\d$/.test(v) ? new Date(+v.slice(0, 4), v.slice(5, 7) - 1, +v.slice(8)) : null, own = null;
      // the Mass of the day has the day's own picture, the same as Today and every other page (Joseph, 22 Dec 2026); a votive Mass or another day's, one from its name
      try { own = t && window.ProprOP && ProprOP.dayInfo ? (ProprOP.dayInfo(t) || {}).la : null; } catch (e) {}
      if (t && (!own || w.indexOf(own) >= 0)) f = OPDayPicture(t);
      else f = OPMassPicture(decodeURIComponent(location.hash.slice(1)).split('&')[0]);
      var u = 'url("' + PD + 'w/' + (f || 'aic14691') + '.webp")';
      if (mh.style.getPropertyValue('--art') !== u) { mh.style.setProperty('--art', u); OPPictureIn(mh, f || 'aic14691', function (p) { mh.style.setProperty('--art-pos', p); }); }
    }
    setTimeout(art, 0);
    new MutationObserver(art).observe(mh, {subtree: true, childList: true, characterData: true});
  })();

  // ---- the Office on a phone, redesigned (Joe, 16 Dec 2026): each Hour opens on its own sky, from the night of Matins through dawn,
  // noon and dusk to the night of Compline, with the Hour's name large, the day's office under it and the eight Hours as a row of
  // glass buttons (each the Hours row's own button). Below, the floating contents button names the part being read; its sheet holds
  // the eight Hours and the parts of this Hour. The day card, the Hours row and the Hour's title give way to it (shell.css).
  if (path === 'office.html') (function () {
    var row = d.getElementById('hours'), off = d.getElementById('office') || d.querySelector('.inner');
    var dayT = d.querySelector('.day-t'), daybar = d.querySelector('.daybar');
    if (!row || !dayT) return;
    var LA = {Matutinum: 'Ad Matutinum', Laudes: 'Ad Laudes', Prima: 'Ad Primam', Tertia: 'Ad Tertiam', Sexta: 'Ad Sextam', Nona: 'Ad Nonam', Vespera: 'Ad Vesperas', Completorium: 'Ad Completorium'};
    var hero = el('section', {class: 'ph-ohero hide-print', 'aria-label': 'The Hour'});
    var sky = el('div', {class: 'ph-osky', 'aria-hidden': 'true'});
    var kick = el('p', {class: 'ph-ok'}), nm = el('h1', {class: 'ph-on'}), la = el('p', {class: 'ph-ola', lang: 'la'});
    var dname = el('p', {class: 'ph-oday'}), chips = el('div', {class: 'ph-ochips', role: 'group', 'aria-label': 'Hours'});
    hero.appendChild(sky); hero.appendChild(kick); hero.appendChild(nm); hero.appendChild(la); hero.appendChild(dname); hero.appendChild(chips);
    var pre = d.querySelector('.ph-ohero.ph-0'); if (pre) { hero.setAttribute('data-h', pre.getAttribute('data-h')); nm.textContent = pre.querySelector('.ph-on').textContent; la.textContent = pre.querySelector('.ph-ola').textContent; hero.classList.add('ph-1'); pre.remove(); }   // (the head of the first moment: office.html)
    dayT.parentNode.insertBefore(hero, dayT);
    function sync() {
      var on = row.querySelector('.sbtn.on'); if (!on) return;   // (until js/office.js has chosen the Hour: the head opened on Matins, with the moon of the night, and then turned to the Hour of the day)
      var h = on.getAttribute('data-h'); hero.classList.remove('ph-1');
      var hs = {Graduales: 'Matutinum', Defunctorum: 'Completorium'}[h] || h;   // the Gradual Psalms are said before Matins, the Office of the Dead of an anniversary after Compline: the sky of that Hour
      hero.setAttribute('data-h', hs);
      nm.textContent = on ? on.textContent : '';
      la.textContent = LA[h] || '';
      var t = d.getElementById('dayTitle'), r = d.getElementById('dayRank');
      dname.textContent = ''; if (t) dname.appendChild(el('span', {class: 'ph-odt', text: t.textContent}));
      if (r && r.textContent) dname.appendChild(el('span', {class: 'ph-odr', text: r.textContent}));
      if (window.OPSky) OPSky(hero, hs, (d.getElementById('date') || {}).value);
      var dd = d.querySelector('.daybar .day-d'); kick.textContent = dd ? dd.textContent.replace(/\s*·\s*Today$/, '') : '';
      chips.textContent = '';
      Array.prototype.forEach.call(row.querySelectorAll('.sbtn'), function (b) {
        var c = el('button', {type: 'button', class: 'ph-oc' + (b === on ? ' on' : ''), text: b.textContent});
        if (b === on) c.setAttribute('aria-pressed', 'true');
        c.addEventListener('click', function () { b.click(); window.scrollTo({top: 0}); });
        chips.appendChild(c);
      });
      requestAnimationFrame(function () { var c = chips.querySelector('.on'); if (c) chips.scrollLeft = Math.max(0, c.offsetLeft - chips.clientWidth / 2 + c.offsetWidth / 2); });
      spy();
    }
    var mo = new MutationObserver(function () { clearTimeout(mo.t); mo.t = setTimeout(sync, 40); });
    mo.observe(row, {subtree: true, attributes: true, attributeFilter: ['class']});
    mo.observe(dayT, {subtree: true, childList: true, characterData: true});
    if (daybar) mo.observe(daybar, {subtree: true, childList: true, characterData: true});
    // the contents button
    var cap = el('div', {class: 'ph-cap hide-print', role: 'group', 'aria-label': 'Contents'});
    var btn = el('button', {type: 'button', class: 'ph-cap-b', 'aria-haspopup': 'dialog', 'aria-label': 'Contents'}, [
      el('span', {class: 'ph-cap-i', 'aria-hidden': 'true'}), el('span', {class: 'ph-cap-n'}), el('span', {class: 'ph-cap-c', 'aria-hidden': 'true', text: '⌃'})]);
    var gear = el('button', {type: 'button', class: 'ph-cap-g', 'aria-label': 'Settings'});
    gear.innerHTML = '<svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true"><path fill="currentColor" d="M19.4 13a7.6 7.6 0 0 0 0-2l2.1-1.6-2-3.4-2.5 1a7.4 7.4 0 0 0-1.7-1L15 3.3h-4l-.4 2.7a7.4 7.4 0 0 0-1.7 1l-2.5-1-2 3.4L6.5 11a7.6 7.6 0 0 0 0 2l-2.1 1.6 2 3.4 2.5-1a7.4 7.4 0 0 0 1.7 1l.4 2.7h4l.4-2.7a7.4 7.4 0 0 0 1.7-1l2.5 1 2-3.4zM13 15.5a3.5 3.5 0 1 1 0-7 3.5 3.5 0 0 1 0 7z" transform="translate(-1 0)"/></svg>';
    var bar = el('span', {class: 'ph-cap-p', 'aria-hidden': 'true'});
    cap.appendChild(btn); cap.appendChild(gear); cap.appendChild(bar); d.body.appendChild(cap);
    // the Office's own settings (the "Office 1954" chip: breviary, language, chant, English readings); the whole site's if none
    // (Joe, 17 Dec 2026: "Change the gear")
    gear.setAttribute('aria-label', 'Office settings');
    gear.addEventListener('click', function () { var b = d.querySelector('.pg-chip[aria-controls="sheet"]') || d.querySelector('.top .us-btn'); if (b) b.click(); });
    function heads() { return Array.prototype.filter.call(d.querySelectorAll('h3.o-h'), function (h) { return h.offsetParent; }); }
    function hname(h) { var en = h.querySelector('.o-h-en'), la = h.querySelector('.o-h-la'); return (la ? la.textContent : h.firstChild && h.firstChild.nodeType === 3 ? h.firstChild.textContent : h.textContent).trim() || (en ? en.textContent : ''); }
    var cur = null;
    function spy() {
      var hs = heads(), c = null;   // (nothing named before the first heading: in the Office of the Dead it said “Magnificat” over the first psalm)
      for (var i = 0; i < hs.length; i++) { if (hs[i].getBoundingClientRect().top < 160) c = hs[i]; else break; }
      cur = c;
      btn.querySelector('.ph-cap-n').textContent = (nm.textContent ? nm.textContent + (c ? ' · ' : '') : '') + (c ? hname(c) : '');
    }
    var scrim = el('div', {class: 'ph-toc-scrim', hidden: ''}), sh = el('div', {class: 'ph-toc', role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Contents', hidden: ''});
    d.body.appendChild(scrim); d.body.appendChild(sh);
    function close() { sh.classList.remove('open'); scrim.classList.remove('open'); setTimeout(function () { sh.hidden = true; scrim.hidden = true; }, 260); btn.focus(); }
    function open() {
      sh.textContent = '';
      var head = el('div', {class: 'ph-toc-h'}, [el('span', {text: nm.textContent || 'Contents'})]);
      var x = el('button', {type: 'button', class: 'ph-toc-x', 'aria-label': 'Close', text: '×'}); x.addEventListener('click', close); head.appendChild(x);
      sh.appendChild(head);
      var hg = el('div', {class: 'ph-toc-hrs', role: 'group', 'aria-label': 'Hours'});
      Array.prototype.forEach.call(row.querySelectorAll('.sbtn'), function (b) {
        var c = el('button', {type: 'button', class: 'ph-toc-hr' + (b.classList.contains('on') ? ' on' : ''), text: b.textContent});
        c.addEventListener('click', function () { close(); b.click(); window.scrollTo({top: 0}); });
        hg.appendChild(c);
      });
      sh.appendChild(hg);
      sh.appendChild(el('p', {class: 'ph-toc-sub', text: 'In this Hour'}));
      var ol = el('ol', {class: 'ph-toc-l'});
      heads().forEach(function (h, i) {
        var b = el('button', {type: 'button', class: 'ph-toc-a' + (h === cur ? ' on' : '')}, [el('span', {class: 'ph-toc-no', text: String(i + 1)}), el('span', {text: hname(h)})]);
        b.addEventListener('click', function () { close(); setTimeout(function () { window.scrollTo({top: h.getBoundingClientRect().top + window.scrollY - 70, behavior: 'smooth'}); }, 30); });
        ol.appendChild(el('li', {}, [b]));
      });
      sh.appendChild(ol);
      sh.hidden = false; scrim.hidden = false;
      requestAnimationFrame(function () { sh.classList.add('open'); scrim.classList.add('open'); x.focus(); });
    }
    btn.addEventListener('click', open); scrim.addEventListener('click', close);
    sh.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
    var tick = 0;
    window.addEventListener('scroll', function () {
      if (tick) return; tick = requestAnimationFrame(function () {
        tick = 0; var h = d.documentElement, m = h.scrollHeight - innerHeight;
        bar.style.setProperty('--p', (m > 0 ? Math.min(1, Math.max(0, h.scrollTop / m)) : 0).toFixed(3));
        cap.classList.toggle('up', h.scrollTop > 240); spy();
      });
    }, {passive: true});
    sync();
  })();

  // ---- Holy Week on a phone opens, as the Mass does, on a picture: the one that belongs to the day (public-domain works,
  // art/pd/CREDITS.md; js/art.js)
  if (path === 'holyweek.html') (function () {
    var lab = d.querySelector('.hw-dn'), box = d.querySelector('.content > .inner'); if (!box) return;
    function art() {
      var head = d.querySelector('.mass-head'); if (!head) return;
      if (!window.OPMassPicture) return;   // (it stands further down in this file)
      var f = OPMassPicture(decodeURIComponent(location.hash.slice(1)).split('&')[0]) || OPMassPicture('Quad6');
      var u = 'url("' + PD + 'w/' + f + '.webp")';
      if (head.style.getPropertyValue('--art') !== u) { head.style.setProperty('--art', u); OPPictureIn(head, f, function (p) { head.style.setProperty('--art-pos', p); }); }
    }
    setTimeout(art, 0);
    new MutationObserver(art).observe(box, {subtree: true, childList: true, characterData: true});
  })();

  // ---- Today as a phone's home screen (Joe, 16 Dec 2026: "redesign the entire phone experience. Make it awesome", "look at other
  // good app designs like ibreviary"): the day takes its liturgical colour; under the Hour now, every Hour of the day in a row
  // (the one now marked), and a row of the site's books to open, with a picture of each. shell.css shows them on a phone only.
  if (path === 'today.html') (function () {
    var main = d.getElementById('today'); if (!main) return;
    var HN = [['Matutinum', 'Matins', 'until 5'], ['Laudes', 'Lauds', '5 – 8'], ['Prima', 'Prime', '8 – 9'], ['Tertia', 'Terce', '9 – 11'],
      ['Sexta', 'Sext', '11 – 2'], ['Nona', 'None', '2 – 4'], ['Vespera', 'Vespers', '4 – 8'], ['Completorium', 'Compline', 'from 8 pm']];
    function hourNow(n) { var h = n.getHours(); return h < 5 ? 0 : h < 8 ? 1 : h < 9 ? 2 : h < 11 ? 3 : h < 14 ? 4 : h < 16 ? 5 : h < 20 ? 6 : 7; }
    function iso(t) { return t.getFullYear() + '-' + ('0' + (t.getMonth() + 1)).slice(-2) + '-' + ('0' + t.getDate()).slice(-2); }
    var hrs = el('section', {class: 'ph-hours hide-print', 'aria-label': 'The Hours of the day'}, [el('h2', {class: 'ph-h', text: 'The Hours'})]);
    var row = el('div', {class: 'ph-hrow'});
    hrs.appendChild(row);
    var shown = '';
    function drawHours() {
      var n = new Date(), k = iso(n) + '|' + hourNow(n);
      if (k === shown) return; shown = k;
      row.textContent = '';
      HN.forEach(function (h, i) {
        var a = el('a', {class: 'ph-hr' + (i === hourNow(n) ? ' on' : ''), href: 'office.html#' + h[0] + '&d=' + iso(n)}, [
          el('span', {class: 'ph-hn', text: h[1]}), el('span', {class: 'ph-ht', text: h[2]})]);
        if (i === hourNow(n)) a.setAttribute('aria-current', 'time');
        row.appendChild(a);
      });
      requestAnimationFrame(function () { var on = row.querySelector('.on'); if (on) row.scrollLeft = Math.max(0, on.offsetLeft - row.offsetLeft - 18); });
    }
    d.addEventListener('visibilitychange', function () { if (d.visibilityState === 'visible') drawHours(); });
    setInterval(drawHours, 60000);
    // the books of the site, as covers (public-domain works, art/pd/CREDITS.md; small copies in art/pd/thumb)
    // (in the order in which the visitors open them; the booklets stand with the day's papers above)
    var BOOKS = [['library.html', 'Chant library', 'aic45517'], ['rubrics.html', 'Rubrics', 'aic81782'], ['psalms.html', 'Psalm tones', 'aic71543'],
      ['prayers.html', 'Prayers of the Priest', 'aic14691'], ['processions.html', 'Processions', 'aic16231'], ['holyweek.html', 'Holy Week', 'aic105719']];
    var ex = el('section', {class: 'ph-books hide-print', 'aria-label': 'Books'}, [el('h2', {class: 'ph-h', text: 'Open a book'})]);
    var brow = el('div', {class: 'ph-brow'});
    BOOKS.forEach(function (b) {
      var img = el('img', {src: 'art/pd/thumb/' + b[2] + '.webp', alt: '', loading: 'lazy', decoding: 'async'});
      brow.appendChild(el('a', {class: 'ph-book', href: b[0]}, [img, el('span', {class: 'ph-bt', text: b[1]})]));
    });
    ex.appendChild(brow);
    var sup = main.querySelector('.td-support');
    main.insertBefore(hrs, sup); main.insertBefore(ex, sup);
    drawHours();
    // the day's own picture behind the day's card, as on every page (public-domain works, art/pd/CREDITS.md)
    var title = d.getElementById('tdTitle'), en = d.getElementById('tdEn');
    function art() {
      if (!day) return;
      if (!window.OPDayPicture) return;   // (it stands further down in this file)
      var f = OPDayPicture(window.OPPlace ? OPPlace.now() : new Date());
      day.style.setProperty('--art', 'url("' + PD + 'w/' + f + '.webp")'); OPPictureIn(day, f, function (p) { day.style.setProperty('--art-pos', p); });
    }
    if (title && window.MutationObserver) new MutationObserver(art).observe(title, {childList: true, characterData: true, subtree: true});
    // the foot stands in today.html itself, once; its Report an error presses the site's own button
    var rep = d.getElementById('tdRep'); if (rep) rep.addEventListener('click', function () { var b = d.getElementById('reportBtn'); if (b) b.click(); });
    // the colour of the day, for the day's card (from the dot that js/today.js draws on the rank line)
    var day = d.getElementById('tdDay'), rank = d.getElementById('tdRank');
    function lit() {
      var dot = rank && rank.querySelector('.td-dot'); if (!day) return;
      var c = dot && dot.style.background;
      if (!c || dot.style.visibility === 'hidden') { day.style.removeProperty('--lit'); return; }
      day.style.setProperty('--lit', dot.classList.contains('white') ? '#b8933a' : c);   // (white: the gold of the vestments, so it shows)
    }
    lit(); setTimeout(art, 0);
    if (rank && window.MutationObserver) new MutationObserver(lit).observe(rank, {childList: true});

    // ---- the day as one timeline (Joe, 16 Dec 2026: "I'm asking you to redesign"): on a phone, Today is the day itself. Under the
    // picture of the day, the Hour to pray now, large, with its button; then the whole day in order, every Hour and the Mass,
    // the past ones quiet and the one now marked; then the week, a day to a card. It takes the place of the Now and Next cards,
    // the four tiles and the row of Hours (shell.css hides those on a phone; larger screens keep them).
    var P = window.ProprOP;
    var LA = ['Ad Matutinum', 'Ad Laudes', 'Ad Primam', 'Ad Tertiam', 'Ad Sextam', 'Ad Nonam', 'Ad Vesperas', 'Ad Completorium'];
    var HEX = {white: '#ffffff', red: '#b3313d', green: '#5f8f5f', violet: '#6a3d8f', rose: '#d98aa6', black: '#3a3a3a'};
    var WD = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
    var memo = {};
    function info(t) { var k = iso(t); if (!memo[k]) { try { memo[k] = P.dayInfo(t); } catch (e) { memo[k] = {}; } } return memo[k]; }
    function plus(t, n) { return new Date(t.getFullYear(), t.getMonth(), t.getDate() + n); }
    function massHref(t, x) { return /^Quad6[mtwhfs]?$/.test(x.key || '') ? 'holyweek.html#' + x.key : 'index.html#' + (x.key || 'day') + '&d=' + iso(t); }
    function dotEl(c) { var s = el('span', {class: 'ph-dot' + (c === 'white' ? ' white' : ''), 'aria-hidden': 'true'}); if (HEX[c]) s.style.background = HEX[c]; else s.style.visibility = 'hidden'; return s; }
    function shortName(t, x) {
      var n = x.en || x.la || '';
      if (t.getDay() !== 0 && /Sunday|Dominica/.test(n) && /feria/i.test(x.rank || '')) return 'Feria';
      if (/^Dec25/.test(x.key || '')) return 'Christmas';
      return n;
    }
    var dayEl = el('section', {class: 'ph-day hide-print', 'aria-label': 'The day'});
    // the antiphon at the Magnificat, as the Office of the day prints it (data/office, Latin and English as on the Office page):
    // from 17 December the O antiphons, so the evening's great antiphon is on the page before Vespers comes
    var vesMemo = {};
    function vesAnt(t, tomorrow) {
      var k = iso(t), y = k.slice(0, 4), md = k.slice(5);
      var put = function (v) {
        var old = dayEl.querySelector('.ph-ves'); if (old) old.remove();
        if (!v) return;
        var la = v[0].replace(/\s*\*\s*/g, ' '), en = v[1].replace(/\s*\*\s*/g, ' ');
        var O = /^O\s/.test(la), first = la.charAt(0), rest = la.slice(1);
        var card = el('a', {class: 'ph-ves' + (O ? ' o' : ''), href: 'office.html#Vespera&d=' + k}, [
          el('p', {class: 'ph-ves-k', text: (tomorrow ? 'Tomorrow at Vespers' : 'At Vespers tonight') + ' · Magnificat'}),
          el('p', {class: 'ph-ves-la', lang: 'la'}, [el('span', {class: 'ph-ves-i', text: first}), rest]),
          en ? el('p', {class: 'ph-ves-en', text: en}) : null]);
        var tl = dayEl.querySelector('.ph-tl'); if (tl) tl.parentNode.insertBefore(card, tl.nextSibling); else dayEl.appendChild(card);
      };
      if (k in vesMemo) { put(vesMemo[k]); return; }
      // (a text many days share stands in common.json: js/office.js blockText)
      Promise.all(['data/office/' + y + '/' + md + '.json', 'data/office/common.json'].map(function (u) { return fetch(u).then(function (r) { return r.ok ? r.json() : null; }); })).then(function (a) {
        var j = a[0], co = a[1] || {}, v = null;
        ((j && j.h && j.h.Vespera) || []).some(function (pr) {
          var L = (j.b[pr[0]] || co[pr[0]] || ''), E = (j.b[pr[1]] || co[pr[1]] || '');
          if (!/^<h>Canticum: Magnificat/.test(L)) return false;
          var ml = /<r>Ant\.<\/r>\s*([^\n<]+)/.exec(L), me = /<r>Ant\.<\/r>\s*([^\n<]+)/.exec(E);
          if (ml) v = [ml[1].trim(), me ? me[1].trim() : ''];
          return true;
        });
        vesMemo[k] = v; put(v);
      }, function () { vesMemo[k] = null; });
    }
    var weekEl = el('section', {class: 'ph-week hide-print', 'aria-label': 'This week'});
    // every button of Today is one kind of picture card (Joseph, 25 Dec 2026, 22:37: "looks terrible now with the different types of buttons, please make all the buttons the picture buttons on every device"):
    // the Hour now under its sky, the Mass, the morning or the evening prayers (from midnight the morning, from midday the evening: 22:13), then the day's three papers. They stand under the day's name,
    // on a larger screen beside the list of the day
    var SKY = PD.replace('art/pd/', 'art/sky/'), SP = {Matutinum: 30, Laudes: 58, Prima: 40, Tertia: 26, Sexta: 14, Nona: 26, Vespera: 60, Completorium: 40};
    function pc(size, href, pic, pos, name, sub, la) { return el('a', {class: 'pc pc-' + size + ' hide-print', href: href, style: '--pic:url("' + pic + '");--pos:' + pos}, [el('b', {text: name}), sub ? el('small', la ? {text: sub, lang: 'la'} : {text: sub}) : null]); }
    function moonOn(card, h, t) {
      var md = function () { if (window.OPSky && OPSky.mini && !card.querySelector('.sk-mini')) OPSky.mini(card, h, t); };
      if (!/^(Matutinum|Completorium)$/.test(h)) return; if (window.OPSky) { md(); return; }
      var ms = d.querySelector('script[src="min/sky.js"]') || d.head.appendChild(el('script', {src: 'min/sky.js'})); ms.addEventListener('load', md);
    }
    function buttons(o) {
      var g = el('div', {class: 'pc-g'}), h = HN[o.hn][0], am = o.n.getHours() < 12, big = window.innerWidth > 767 ? '' : '-s';
      var p = pc(1, 'office.html#' + h + '&d=' + iso(o.t), SKY + h + big + '.webp', '50% ' + SP[h] + '%', 'Pray ' + HN[o.hn][1], LA[o.hn] + ' · ' + HN[o.hn][2]); g.appendChild(p); moonOn(p, h, o.t);
      if (o.mass) g.appendChild(pc(2, o.mass.href, PD + 'w/cma105928.webp', big ? '50% 63%' : '50% 52%', o.mass.name, big && o.x && o.mass.la === (o.x.la || o.x.en) ? '' : o.mass.la, true));
      var q = pc(2, 'rites.html#' + (am ? 'mane' : 'vespere'), PD + 'w/' + (am ? 'cma122338' : 'nga460') + '.webp', am ? (big ? '50% 42%' : '50% 28%') : '60% 24%', am ? 'Morning prayers' : 'Evening prayers', big ? (am ? 'The Angelus' : 'Examination') : (am ? 'On waking, the Angelus' : 'Examination, Te lucis')); g.appendChild(q);   // (their own pictures, those of the Rites: the Annunciation, our Lord at prayer by night; the skies are the Office's. 26 Dec, 05:14)
      g.appendChild(medit());
      if (o.x && !o.x.lack) g.appendChild(pc(3, window.innerWidth > 767 ? 'booklet.html#&d=' + iso(o.t) + '&view=sheet' : 'index.html?p#' + (o.x.key || 'day') + '&d=' + iso(o.t) + '&ordo=low', PD + 'w/met466631.webp', '50% 72%', 'Propers'));
      g.appendChild(pc(3, 'ordo.html#' + iso(o.t), PD + 'w/aic80906.webp', '50% 34%', 'Daily Ordo'));
      g.appendChild(pc(3, 'booklet.html#' + (o.x && o.x.key || '') + '&d=' + iso(o.t), PD + 'thumb/aic45507.webp', '50% 22%', 'Booklets'));
      try {   // where you left off, in the last half day (js/ui.js keeps it)
        var lp = JSON.parse(localStorage.getItem('lastPlace') || 'null'), m;
        if (lp && Date.now() - lp.t < 12 * 3600e3 && lp.href) { m = /office\.html.*#(\w+)/.exec(lp.href); g.appendChild(pc('c', lp.href, m && SP[m[1]] ? SKY + m[1] + big + '.webp' : PD + 'w/' + (window.OPDayPicture ? OPDayPicture(o.t) : 'aic45507') + '.webp', '50% 40%', 'Continue', lp.label)); }
      } catch (e) {}
      return g;
    }
    // the day's meditation: its own title on Saint Thomas at his desk (Joseph, 28 Dec 2026: "I should wake up to it in English and in Latin"; "design a meditations
    // button for the homepage"). The day is the one meditation.html opens at, by the same rule and the same clock (js/meditation.js OPMeditation)
    var medMemo = {};
    function medit() {
      var b = el('b', {text: 'Meditation of the day'}), a = el('a', {class: 'pc pc-m hide-print', href: 'meditation.html', style: '--pic:url("' + PD + 'w/met435617lib.webp")'}, [
        el('span', {class: 'pc-mk', text: 'Meditation of the day'}), b]);
      a.classList.add('pc-m0');   // (until the title is there, the button's own name stands in its place)
      var put = function (t) { b.textContent = t; a.classList.remove('pc-m0'); a.classList.toggle('pc-ml', t.length > 52); };
      var ask = function () {
        var c = new Date(), k = OPMeditation.keyFor(new Date(c.getFullYear(), c.getMonth(), c.getDate(), 12)); if (medMemo[k]) { put(medMemo[k]); return; }
        fetch('data/medulla/' + OPMeditation.file(k) + '.json').then(function (r) { return r.ok ? r.json() : null; }).then(function (M) { if (M && M.en) put(medMemo[k] = M.en.replace(/'/g, '’')); }, function () {});
      };
      if (window.OPMeditation) ask(); else { var s = d.querySelector('script[src="min/meditation.js"]') || d.head.appendChild(el('script', {src: 'min/meditation.js'})); s.addEventListener('load', ask); }
      return a;
    }
    var drawnDay = '';
    function drawDay() {
      if (!P || !P.dayInfo) return;
      var n = window.OPPlace ? OPPlace.now() : new Date(), t = new Date(n.getFullYear(), n.getMonth(), n.getDate()), hn = hourNow(n);
      var k = iso(t) + '|' + n.getHours() + '|' + !!(P.cal60 && P.cal60());
      if (k === drawnDay) return; drawnDay = k;
      var mk = P.massNow ? P.massNow(t, n.getHours()) : '', x = mk ? P.dayInfo(t, mk) : info(t), ma = {Tertia: 3, Sexta: 4, Nona: 5}[P.massAfter ? P.massAfter(t) : 'Tertia'], mpast = n.getHours() >= [13, 14, 16][ma - 3];   // (Christmas: the Mass of the hour)
      dayEl.textContent = ''; weekEl.textContent = '';
      var href = function (i, tt) { return 'office.html#' + HN[i][0] + '&d=' + iso(tt || t); };
      // the way to the day's Mass (Christmas Eve, from Compline on: the Mass at midnight)
      var xe = t.getMonth() === 11 && t.getDate() === 24 && n.getHours() >= 20 && P.massNow ? P.massNow(plus(t, 1), 0) : '', xm = xe ? P.dayInfo(plus(t, 1), xe) : x;
      var o = {n: n, t: t, hn: hn, x: x, mass: x.key || x.la || x.en ? {href: massHref(xe ? plus(t, 1) : t, xm), name: xe ? 'Midnight Mass' : 'The Mass', la: xm.la || xm.en || ''} : null};
      dayEl.appendChild(el('div', {class: 'ph-now'}, [buttons(o)]));
      // the whole day: the Hours in order, and the Mass after the Hour the Missal names (js/app.js massAfter)
      dayEl.appendChild(el('div', {class: 'ph-dhead'}, [el('h2', {class: 'ph-h', text: 'The day'})]));
      var ol = el('ol', {class: 'ph-tl'});
      function item(cls, when, name, sub, link, extra) {
        var a = el('a', {class: 'ph-tn', href: link}, [el('span', {class: 'ph-tw', text: when}), el('span', {class: 'ph-tnm'}, [name, sub ? el('small', {text: sub}) : null]), extra || null]);
        var li = el('li', {class: 'ph-ti ' + cls}, [el('span', {class: 'ph-node', 'aria-hidden': 'true'}), a]);
        if (/\bnow\b/.test(cls)) a.setAttribute('aria-current', 'time');
        ol.appendChild(li);
      }
      HN.forEach(function (h, i) {
        item(i < hn ? 'past' : i === hn ? 'now' : 'later', h[2], h[1], LA[i], href(i));
        // Christmas: "Matutinæ persolvuntur ante mediam noctem, ita ut prima Missa in nocte statim post mediam noctem incipiatur";
        // "Missa autem auroræ in die Nativitatis ante Primam dicatur" (Cæremoniale O.P. 1869, nn. 598, 601)
        if (mk && (i === 0 || i === 1 || i === 3)) {
          var cx = P.dayInfo(t, 'Dec25_' + (i === 3 ? 3 : i + 1));
          item('mass' + (n.getHours() >= [5, 8, 0, 13][i] ? ' past' : ''), 'Mass', cx.en, cx.la, massHref(t, cx), dotEl(cx.color)); return;
        }
        if (i === 7 && t.getMonth() === 11 && t.getDate() === 24 && P.massNow) {
          var nx = plus(t, 1), nk = P.massNow(nx, 0), n1 = nk && P.dayInfo(nx, nk);
          if (n1) {
            item('later', 'before 12', 'Matins of Christmas', 'Ad Matutinum', 'office.html#Matutinum&d=' + iso(nx));
            item('mass', 'Mass', n1.en, n1.la, massHref(nx, n1), dotEl(n1.color));
          }
        }
        if (i === ma) { var mn = shortName(t, x) || x.la || 'The Mass'; item('mass' + (mpast ? ' past' : ''), 'Mass', mn, x.la && x.la !== mn ? x.la : (x.rank || ''), massHref(t, x), dotEl(x.color)); }
      });
      dayEl.appendChild(ol);
      vesAnt(hn >= 7 ? plus(t, 1) : t, hn >= 7);
      // the week: seven days from today, each to its Mass
      weekEl.appendChild(el('h2', {class: 'ph-h', text: 'This week'}));
      var wr = el('div', {class: 'ph-wrow'});
      for (var w = 0; w < 7; w++) {
        var dt = plus(t, w), xx = info(dt);
        var a = el('a', {class: 'ph-wd' + (w ? '' : ' on'), href: massHref(dt, xx), title: [xx.la, xx.en].filter(Boolean).join(' — ')}, [
          el('span', {class: 'ph-wdn', text: w ? WD[dt.getDay()] : 'Today'}), el('span', {class: 'ph-wdd', text: String(dt.getDate())}), dotEl(xx.color),
          el('span', {class: 'ph-wdt', text: shortName(dt, xx) || '—'})]);
        if (!w) a.setAttribute('aria-current', 'date');
        wr.appendChild(a);
      }
      weekEl.appendChild(wr);
    }
    if (day) { day.parentNode.insertBefore(dayEl, day.nextSibling); }
    main.insertBefore(weekEl, hrs);
    drawDay();
    // the day's darker light runs from the top of the day to the foot of the page as one layer (Joe, 17 Dec 2026: "There's still a
    // small line on iPhone"): it used to stop where the day section ended, and the week and the books sat on the lighter painting
    var dkHost = dayEl.closest('main') || main;
    function dk() {
      if (!dkHost || !dayEl.isConnected) return;
      var r = dkHost.getBoundingClientRect(), q = dayEl.getBoundingClientRect();
      dkHost.style.setProperty('--ph-dk', Math.round(q.top - r.top) + 'px');
      dkHost.style.setProperty('--ph-dk-l', Math.round(q.left - r.left) + 'px');
      dkHost.style.setProperty('--ph-dk-w', Math.round(q.width) + 'px');
      dkHost.classList.add('ph-dkh');
    }
    dk(); window.addEventListener('resize', dk); window.addEventListener('load', dk);
    if (window.ResizeObserver) { var dkRo = new ResizeObserver(dk); dkRo.observe(dkHost); }
    // (also when the page comes back by the browser's Back, or the app is opened again: js/today.js did so already, and for up to a minute the day above was
    // the new one and the buttons still the old, 27 Dec 2026)
    d.addEventListener('visibilitychange', function () { if (d.visibilityState === 'visible') drawDay(); });
    window.addEventListener('pageshow', drawDay); window.addEventListener('focus', drawDay);
    setInterval(drawDay, 30000);
  })();

  // ---- Booklets on a phone (Joe, 17 Dec 2026: "redesign, not reskin"): the day as a calendar leaf, the Mass as a
  // row, the six books as a grid of cards that press the builder's own tabs, the options as one wide row
  if (path === 'booklet.html') (function () {
    var IC = {
      choir: '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
      priest: '<path d="M7 3h10c0 5-2 8-5 8s-5-3-5-8z"/><path d="M12 11v7"/><path d="M8 21h8"/><path d="M9 18h6"/>',
      cong: '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M15 14.5c3 .2 6 2.2 6 5.5"/>',
      read: '<path d="M2 5c3-1 6-1 10 1 4-2 7-2 10-1v14c-3-1-6-1-10 1-4-2-7-2-10-1z"/><path d="M12 6v14"/>',
      sheet: '<path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6"/><path d="M9 13h8M9 17h6"/>',
      office: '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>'};
    var SUB = {choir: 'Chant for the singers', priest: 'The celebrant’s missal', cong: 'Latin and English for the people',
      read: 'Epistle and Gospel, chanted', sheet: 'The propers on one page', office: 'The Office of the day'};
    var LONG = {choir: 'Choir Book', priest: 'Priest’s Missal', cong: 'People’s Booklet', read: 'Readings', sheet: 'Propers Sheet', office: 'Office Booklet'};
    function build() {
      var head = d.querySelector('#bld.bv .bv-head'), books = head && head.querySelector('.bv-books');
      if (!head || !books || head.querySelector('.ph-bkg')) return !!(head && head.querySelector('.ph-bkg'));
      // the day and its Mass, one card: a tap on it opens the list of the Masses (25 Dec 2026: the date stood twice and the title
      // twice, in three boxes one under the other)
      var line = head.querySelector('.bv-dayline'), card = el('div', {class: 'ph-bkday'});
      if (line) { line.parentNode.insertBefore(card, line); card.appendChild(line); }
      var sel = head.querySelector('.bv-sel');
      if (sel) { var row = el('label', {class: 'ph-bkmass'}, [el('span', {class: 'ph-bkmass-k', text: 'Mass'})]); card.appendChild(row); row.appendChild(sel); }
      // the books
      var grid = el('div', {class: 'ph-bkg', role: 'group', 'aria-label': 'Booklet'});
      [].forEach.call(books.querySelectorAll('.bld-tab'), function (t) {
        var b = t.getAttribute('data-b');
        var c = el('button', {type: 'button', class: 'ph-bkc', 'data-b': b}, [
          el('span', {class: 'ph-bkc-i'}), el('span', {class: 'ph-bkc-n', text: LONG[b] || t.textContent}), el('span', {class: 'ph-bkc-s', text: SUB[b] || ''})]);
        c.firstChild.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (IC[b] || '') + '</svg>';
        c.addEventListener('click', function () { t.click(); });
        grid.appendChild(c);
      });
      var rowEl = head.querySelector('.bv-row');
      rowEl.parentNode.insertBefore(el('h2', {class: 'ph-bkh', text: 'Which booklet'}), rowEl);
      rowEl.parentNode.insertBefore(grid, rowEl);
      function sync() {
        [].forEach.call(books.querySelectorAll('.bld-tab'), function (t) {
          var c = grid.querySelector('[data-b="' + t.getAttribute('data-b') + '"]'); if (!c) return;
          c.classList.toggle('on', t.getAttribute('aria-selected') === 'true'); c.setAttribute('aria-pressed', t.getAttribute('aria-selected') === 'true' ? 'true' : 'false');
          c.disabled = t.disabled;
        });
        // the colour of the day
        var dot = line && line.querySelector('.bld-dot'), lc = (dot && dot.style.background) || '#9c1b26';
        if (card.style.getPropertyValue('--lc') !== lc) card.style.setProperty('--lc', lc);
      }
      sync();
      // watch only the builder's own tabs and date line, never the cards this writes
      var mo = new MutationObserver(sync);
      mo.observe(books, {subtree: true, attributes: true, attributeFilter: ['aria-selected', 'disabled']});
      if (line) mo.observe(line, {subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ['style']});
      var main = d.querySelector('#bld.bv .bv-main');
      if (main && !main.querySelector('.ph-bkh')) main.insertBefore(el('h2', {class: 'ph-bkh ph-bkpv', text: 'Preview'}), main.firstChild);
      return true;
    }
    build(); new MutationObserver(build).observe(d.body, {childList: true, subtree: true});
  })();

  // ---- the chant library on a phone: the season's chants first, as a picture, then the kinds, then the year as cards
  if (path === 'library.html') (function () {
    function easter(y) {   // the Gregorian computus
      var a = y % 19, b = Math.floor(y / 100), c = y % 100, dd = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3),
        h = (19 * a + b - dd - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 114);
      return new Date(y, Math.floor((h + l - 7 * m + 114) / 31) - 1, ((h + l - 7 * m + 114) % 31) + 1);
    }
    function season(t) {
      var y = t.getFullYear(), day = 864e5, E = easter(y), xmas = new Date(y, 11, 25);
      var adv = new Date(xmas - ((xmas.getDay() || 7) + 21) * day);   // the fourth Sunday before Christmas
      if (t >= adv && t < xmas) return 'Advent';
      if (t >= xmas || t < new Date(+E - 46 * day)) return 'Christmas';
      if (t < E) return 'Lent';
      if (t < new Date(+E + 56 * day)) return 'Easter';
      return 'After Pentecost';
    }
    var ART = {Advent: 'aic45447', Christmas: 'aic184371', Lent: 'aic11056', Easter: 'aic3852', 'After Pentecost': 'aic71543'};
    function build() {
      var home = d.querySelector('main.lbx .lbx-homev'), cards = home && home.querySelector('.lbx-cards');
      if (!cards || home.querySelector('.ph-lseas')) return;
      var name = season(new Date()), yb = [].filter.call(home.querySelectorAll('.lbx-yb'), function (b) { return b.textContent.trim() === name; })[0];
      if (!yb) return;
      var hero = el('button', {type: 'button', class: 'ph-lseas', style: '--tile:url(' + PD + 'thumb/' + ART[name] + '.webp)'}, [
        el('span', {class: 'ph-lseas-k', text: 'In season'}), el('span', {class: 'ph-lseas-t', text: 'Chants for ' + (name === 'After Pentecost' ? 'the time after Pentecost' : name)}),
        el('span', {class: 'ph-lseas-go', text: 'Open'})]);
      hero.addEventListener('click', function () { yb.click(); });
      home.insertBefore(hero, cards);
      home.insertBefore(el('h2', {class: 'lbx-h2 ph-lbrowse', text: 'Browse'}), cards);
    }
    build(); new MutationObserver(build).observe(d.body, {childList: true, subtree: true});
  })();

  // ---- Settings on a phone, as a phone's own Settings: the app card first, then grouped rows, each with its icon
  if (path === 'settings.html') (function () {
    var I = {
      'Language': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
      'Readings in English': '<path d="M2 5c3-1 6-1 10 1 4-2 7-2 10-1v14c-3-1-6-1-10 1-4-2-7-2-10-1z"/><path d="M12 6v14"/>',
      'Rubrics in the booklets': '<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/>',
      'Calendar': '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>',
      'Text size': '<path d="M4 18 9 6l5 12M5.8 14h6.4"/><path d="M15 18l3-7 3 7M15.8 16h4.4"/>',
      'Night': '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
      'Animations': '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 16l.7 2 2 .7-2 .7-.7 2-.7-2-2-.7 2-.7z"/>',
      'Rhythm': '<path d="M4 8h5v5H4zM9 10v9"/><path d="M14 8h5v5h-5z"/>',
      'Look': '<path d="M3 6h18M3 11h18M3 16h18M3 21h18"/><path d="M8 8.5h4v5H8z" fill="currentColor"/>',
      'Play buttons': '<circle cx="12" cy="12" r="9"/><path d="M10 8.5v7l6-3.5z"/>',
      'Take the tour': '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
      'Starting choices': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>',
      'What’s new': '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
      'About this site': '<path d="M4 4.5A1.5 1.5 0 0 1 5.5 3H12v18H5.5A1.5 1.5 0 0 1 4 19.5zM20 4.5A1.5 1.5 0 0 0 18.5 3H12v18h6.5a1.5 1.5 0 0 0 1.5-1.5z"/>',
      'Project status': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
      'Send feedback': '<path d="M4 5h16v11H9l-5 4z"/>',
      'Report an error': '<path d="M5 21V4h12l-2 4 2 4H5"/>',
      'Clear history': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
      'Reset all settings': '<path d="M4 12a8 8 0 1 0 2.4-5.7L4 8.6"/><path d="M4 4v4.6h4.6"/>'};
    function build() {
      var body = d.getElementById('setBody'); if (!body || body.getAttribute('data-ph')) return;
      if (!body.querySelector('.set-n')) return;
      body.setAttribute('data-ph', '1');
      [].forEach.call(body.querySelectorAll('.set-n'), function (n) {
        var k = n.textContent.trim(), ic = I[k], l = n.closest('.set-l'); if (!ic || !l) return;
        var sp = el('span', {class: 'ph-si', 'aria-hidden': 'true'});
        sp.innerHTML = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">' + ic + '</svg>';
        l.insertBefore(sp, l.firstChild);
      });
      // the app card leads, with the app's own icon
      var card = body.querySelector('.off-room'), grp = card && card.closest('.set-grp');
      if (grp && window.matchMedia && matchMedia('(max-width: 767px)').matches) {
        body.insertBefore(grp, body.firstChild); grp.classList.add('ph-appgrp');
        var h = card.querySelector('h2');
        if (h) h.parentNode.insertBefore(el('img', {class: 'ph-appicon', src: 'icon-192.png', alt: '', width: '64', height: '64'}), h);
      }
    }
    build(); new MutationObserver(build).observe(d.body, {childList: true, subtree: true});
  })();

  // ---- the Daily Ordo on a phone: each day a card, its date as a badge in the day's colour, the Mass's notes as chips
  if (path === 'ordo.html') (function () {
    var list = d.getElementById('odList'); if (!list) return;
    var now = new Date(), WD = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
    function deco() {
      [].forEach.call(list.querySelectorAll('article.od-d'), function (a) {
        if (a.querySelector('.ph-odd')) return;
        var dt = a.querySelector('.od-dt'), m = dt && /^(\w+)\s+(\d+)\s+(\w+)/.exec(dt.textContent.trim()); if (!m) return;
        var dot = a.querySelector('.od-dot'), col = (dot && dot.style.background) || '#9c1b26';
        var badge = el('div', {class: 'ph-odd', 'aria-hidden': 'true', style: '--lc:' + col}, [
          el('span', {class: 'ph-odd-w', text: m[1].slice(0, 3)}), el('span', {class: 'ph-odd-n', text: m[2]}), el('span', {class: 'ph-odd-m', text: m[3].slice(0, 3)})]);
        a.insertBefore(badge, a.firstChild);
        var ds = /^(\d{4})-(\d\d)-(\d\d)$/.exec(a.getAttribute('data-d') || ''), f = ds && window.OPDayPicture && OPDayPicture(new Date(+ds[1], ds[2] - 1, +ds[3]));
        if (f) { badge.classList.add('ph-odp'); badge.style.setProperty('--art', 'url(' + PD + 'thumb/' + f + '.webp)'); if (window.OPPictureIn) OPPictureIn(badge, f, function (p) { badge.style.setProperty('--pos', p); }); }
        var body = el('div', {class: 'ph-odb'}); while (badge.nextSibling) body.appendChild(badge.nextSibling); a.appendChild(body);
        if (+m[2] === now.getDate() && m[1].slice(0, 3) === WD[now.getDay()]) a.classList.add('ph-today');
        // the notes of each line, one chip each, beside the line as written (shown in its place on a phone only)
        [].forEach.call(a.querySelectorAll('.od-l .od-v'), function (v) {
          var parts = v.textContent.split(' · '); if (parts.length < 2) return;
          var ch = el('span', {class: 'ph-chips', 'aria-hidden': 'true'});
          parts.forEach(function (t) { ch.appendChild(el('span', {class: 'ph-chip' + (/^no /.test(t) ? ' off' : ''), text: t})); });
          v.parentNode.appendChild(ch); v.classList.add('ph-has-chips');
        });
      });
    }
    function cover() {
      var h = d.querySelector('.od-head'), a = list.querySelector('article.od-d[data-d]'), m = a && a.getAttribute('data-d').split('-'); if (!h || !m || !window.OPDayPicture || !window.OPCover) return;
      OPCover(h, OPDayPicture(new Date(+m[0], m[1] - 1, +m[2]))); var p = h.querySelector('.cov-pic'); if (p._go) p._go();
    }
    var all = function () { deco(); cover(); }; setTimeout(all); new MutationObserver(all).observe(list, {childList: true});
  })();

  // ---- every page opens under a painting (Joseph, 25 Dec 2026: "Also again make the whole website stunning", "The whole thing"): one cover for all,
  // on the phone from edge to edge under the site's bar, as the Mass and the Office have it; the page's name and its ways to go stand on it.
  // OPCover(head, picture, place in a wide room, place in a narrow room) lays the painting behind a head and says to the page that it has one.
  window.OPCover = function (head, f, wide, narrow) {
    var pic = head.querySelector(':scope > .cov-pic'), im;
    if (!pic) { pic = el('div', {class: 'cov-pic hide-print', 'aria-hidden': 'true'}, [el('img', {alt: '', decoding: 'async'})]); head.insertBefore(pic, head.firstChild); head.classList.add('cov'); }
    im = pic.firstChild; if (im.getAttribute('data-f') !== f) { im.setAttribute('data-f', f); im.src = PD + 'w/' + f + '.webp'; }
    pic._p = [wide, narrow, f];
    head.classList.remove('cov-wait'); var A = window.OPArt && OPArt.P && OPArt.P[f]; if (!pic.style.getPropertyValue('--c') && A) pic.style.setProperty('--c', 'color-mix(in srgb, ' + A[2] + ' 60%, #1d130d)');
    if (pic._ro) return;
    var inner = d.querySelector('.content .inner') || d.querySelector('.content');
    var go = function () {
      // (a page that draws itself anew throws its first head away: the row of books goes over to the next one)
      if (!head.isConnected) { if (pic._ro.disconnect) pic._ro.disconnect(); return; }
      var nav = d.querySelector('.lib-nav') || OPCover.nav, sub = d.querySelector('.lib-sub') || OPCover.sub; OPCover.nav = nav; OPCover.sub = sub;
      if (head.classList.contains('cov-0') && (head.querySelector('.pl-pill') || !/rubrics|caerem|prayers|meditation|library|shelves/.test(path))) head.classList.remove('cov-0');
      var on = head.classList.contains('cov') && head.offsetHeight > 0, r = pic.getBoundingClientRect(), p = pic._p;
      d.body.classList.toggle('ph-cv', on);
      var h1 = head.querySelector('h1'), su = head.querySelector('.cov-s'); if (h1 && su && h1.parentNode !== su.parentNode) h1.parentNode.insertBefore(su, h1.nextSibling);   // (the second name stays with the first)
      if (on && r.width) im.style.objectPosition = (r.width / r.height > 1.9 ? p[0] : p[1]) || (window.OPPicturePlace ? OPPicturePlace(p[2], pic) : '');
      // the other books of the Library lie on the cover, and go back to their place when the page has none (an article, a search)
      if (nav && on && nav.parentNode !== head) { head.insertBefore(nav, pic.nextSibling); if (sub) head.insertBefore(sub, nav.nextSibling); var cur = nav.querySelector('[aria-current="page"]'); if (cur) nav.scrollLeft = cur.offsetLeft - (nav.clientWidth - cur.offsetWidth) / 2; }
      else if (nav && !on && nav.parentNode === head) { inner.insertBefore(nav, inner.firstChild); if (sub) inner.insertBefore(sub, nav.nextSibling); }
    };
    go(); pic._go = go; if (window.ResizeObserver) { pic._ro = new ResizeObserver(go); pic._ro.observe(head); } else pic._ro = 1;
  };
  (function () {
    var c = (d.body.getAttribute('data-cov') || '').split('|'); if (!c[0] || path === 'library.html' || path === 'rites.html') return;   // (the list: tools/theme/covers.py)
    function build() {
      var there = d.querySelector('.ph-bcov h1'), was = d.querySelector('.ph-bcov.cov');
      if (there && was && !was._on) { was._on = 1; d.body.classList.add('ph-libbook'); OPCover(was, c[0], c[1], c[2]); return true; }
      if (there) { there = there.closest('.cov'); there = there && there.querySelector('.cov-pic'); if (there && there._go && (d.querySelector('.inner > .lib-nav') || d.querySelector('.cov-0 .pl-pill') || d.querySelector('.cov > .cov-s') && !d.querySelector('.cov > h1'))) there._go(); return true; }   // (the row of books may come after the cover)
      var old = d.querySelector('.ph-bcov'); if (old) old.remove();
      var h = [].filter.call(d.querySelectorAll('.content h1, main h1'), function (x) { return !x.closest('.top'); })[0]; if (!h) return false;
      var cov = el('div', {class: 'ph-bcov'}); cov._on = 1; h.parentNode.insertBefore(cov, h); cov.appendChild(h);
      if (c[3]) cov.appendChild(el('p', {class: 'cov-s hide-print', text: c[3]}));
      d.body.classList.add('ph-libbook'); OPCover(cov, c[0], c[1], c[2]);
      return true;
    }
    build(); new MutationObserver(build).observe(d.body, {childList: true, subtree: true});
  })();
  // the chants open on a leaf of an antiphonary
  if (path === 'library.html') (function () {
    var main, seen = 0;
    function build() {
      main = d.querySelector('main.lbx'); var h = main && main.querySelector('.lbx-head'), st = d.querySelector('.ph-bcov.cov');
      if (!h) { if (st && !st._on && !st.classList.contains('cov-wait')) { st._on = 1; var q = (d.body.getAttribute('data-cov') || '').split('|'); OPCover(st, q[0], q[1], q[2]); st.classList.add('cov-0'); } return; }
      var home = main.classList.contains('lbx-is-home'), had = h.classList.contains('cov');
      if (home && !h.querySelector('.cov-pic')) { var c = (d.body.getAttribute('data-cov') || '').split('|'); OPCover(h, c[0], c[1], c[2]); }
      if (home !== had || !seen) { seen = 1; h.classList.toggle('cov', home); var p = h.querySelector('.cov-pic'); if (p && p._go) p._go(); }
    }
    build(); new MutationObserver(build).observe(d.body, {childList: true, subtree: true, attributes: true, attributeFilter: ['class']});
  })();

  // ---- Today themed by the day's own picture (Joe, 17 Dec 2026: "theme the entire today page with artwork for each day ... make
  // sure the art goes with the thing"). On a phone, the picture is chosen from what the day is: its feast, the Gospel of its Mass,
  // or (where the site has no painting of that) its season; the whole page then takes its colours from the picture. Each picture
  // is a public-domain work already on the site (art/pd/CREDITS.md); PAL holds each one's main colour, worked out from the image.
  // (Joseph, 17 Dec 2026: "build the entire website around that theme, every window, settings bar, everything", the computer too):
  // every page takes the day's picture and colours (body.th-day); Today on a phone also opens on the picture (body.ph-themed).
  // A booklet set for print (?b=) stays on paper.
  if (!/[?&]b=/.test(location.search)) (function () {
    var TODAY = path === 'today.html' && window.matchMedia && matchMedia('(max-width: 767px)').matches;
    // Today on a laptop shows the week as painted cards too (Joe, 17 Dec 2026: "as amazing as the phone")
    var DESK = path === 'today.html' && window.matchMedia && matchMedia('(min-width: 768px)').matches;
    // (Joseph, 17 Dec 2026: "Just push the phone version"): the day's painting and colours go live on a phone only;
    // a computer or tablet keeps the site's own look until he says otherwise
    var PH = window.matchMedia ? matchMedia('(max-width: 767px)') : null, meta0 = d.querySelector('meta[name="theme-color"]');
    meta0 = meta0 ? meta0.getAttribute('content') : null;
    function phone() { return !!(PH && PH.matches); }
    function off() {
      body.classList.remove('th-day'); d.documentElement.classList.remove('th-day'); done = ''; curH = 0;
      Array.prototype.forEach.call(d.querySelectorAll('.th-rail, .th-set'), function (f) { f.parentNode.removeChild(f); });
      var m = d.querySelector('meta[name="theme-color"]'); if (m && meta0 !== null) m.setAttribute('content', meta0);
    }
    // the pictures, their names and colours, which day and which Mass has which, and why: js/art.js (tools/theme/art.py)
    var ART = window.OPArt || {P: {}, R: [], K: {}, from: ''}, LAST = [['', 'aic14691', 'The Mass of the day.'], {key: ''}];
    function who(f) { return ART.P[f] || ['', '', '#968f76']; }
    function ruleOf(k) { var r = ART.R[k]; return r ? ['', r[0], r[1]] : null; }
    function hsl(hex) {
      var r = parseInt(hex.slice(1, 3), 16) / 255, g = parseInt(hex.slice(3, 5), 16) / 255, b = parseInt(hex.slice(5, 7), 16) / 255;
      var mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, h = 0, s = 0, dd = mx - mn;
      if (dd) { s = dd / (1 - Math.abs(2 * l - 1)); h = mx === r ? ((g - b) / dd) % 6 : mx === g ? (b - r) / dd + 2 : (r - g) / dd + 4; h = (h * 60 + 360) % 360; }
      return [h, s];
    }
    var body = d.body, done = '';
    function pick(t) {
      var c = ''; try { c = localStorage.getItem('calendar') || ''; } catch (e) {}
      var f = (ART.from || '2026-11-01').split('-'), n = Math.round((Date.UTC(t.getFullYear(), t.getMonth(), t.getDate()) - Date.UTC(+f[0], f[1] - 1, +f[2])) / 864e5);
      var k = n < 0 ? NaN : parseInt((ART[c === '1939' ? 'c1939' : 'c1960'] || '').substr(2 * n, 2), 36), r = ruleOf(k);
      // a day outside the years of js/art.js: the picture of its Mass, where the page has the calendar
      if (!r) { try { k = ART.K[(ProprOP.dayInfo(t) || {}).key]; r = ruleOf(k); } catch (e) {} }
      return r ? [r, {key: 't' + k}] : LAST;
    }
    window.OPMassPicture = function (key) { var r = ruleOf(ART.K[key]); return r ? r[1] : ''; };
    // where to hold a picture in the room it fills, so that the faces stand in it (a wide room shows a third of a tall picture, or less):
    // the face comes two fifths down the room, above the words. Without a room, the place written with the picture
    window.OPPicturePlace = function (f, room) {
      var p = who(f)[3] || '50% 25%', F = ART.F && ART.F[f], r = room && room.getBoundingClientRect(), b = F && r && r.width ? (r.height / r.width) / (F[1] / 100) : 1;
      return b < .97 ? p.split(' ')[0] + ' ' + Math.round(100 * Math.max(0, Math.min(1, (F[0] / 100 - (r.height < 200 ? .3 : .4) * b) / (1 - b)))) + '%' : p;
    };
    // the same, held as the room changes: put(place) is called now and at every change of size
    window.OPPictureIn = function (room, f, put) {
      if (room._artRO) room._artRO.disconnect();
      var go = function () { put(OPPicturePlace(f, room)); }; go();
      if (window.ResizeObserver) { room._artRO = new ResizeObserver(go); room._artRO.observe(room); }
    };
    window.OPDayPicture = function (t) { return pick(new Date(t.getFullYear(), t.getMonth(), t.getDate()))[0][1]; };
    // each day of the week on its own picture
    function week() {
      Array.prototype.forEach.call(d.querySelectorAll('.ph-wd:not([data-th])'), function (a) {
        var m = /[&?#]d=(\d{4})-(\d\d)-(\d\d)/.exec(a.getAttribute('href') || ''), t = m ? new Date(+m[1], m[2] - 1, +m[3]) : null;
        a.setAttribute('data-th', '');
        if (!t) return;
        var f = pick(t)[0][1], hs = hsl(who(f)[2]);
        a.style.setProperty('--wd-art', 'url("' + PD + 'thumb/' + f + '.webp")');
        a.style.setProperty('--wd-pos', OPPicturePlace(f));
        a.style.setProperty('--wd-h', String(Math.round(hs[0])));
      });
    }
    function theme() {
      var n = window.OPPlace ? OPPlace.now() : new Date(), t = new Date(n.getFullYear(), n.getMonth(), n.getDate());
      var pr = pick(t), r = pr[0], x = pr[1];
      if (TODAY || DESK) week();
      if (done === r[1] + x.key && (!TODAY || d.querySelector('.ph-thcap'))) return;
      var hs = hsl(who(r[1])[2]), h = Math.round(hs[0]), s = hs[1];
      var sat = Math.min(.55, Math.max(.32, s * 2.6));
      var root = d.documentElement.style;
      root.setProperty('--th-art', 'url("' + PD + (phone() && !TODAY ? 'thumb/' : 'w/') + r[1] + '.webp")');
      root.setProperty('--th-pos', OPPicturePlace(r[1]));
      var ra = ART.F && ART.F[r[1]] ? ART.F[r[1]][1] / 100 : 1.35; root.setProperty('--th-r', String(ra));   // (its height by its width: how much of the first screen it takes on a phone, shell.css)
      root.setProperty('--th-thumb', 'url("' + PD + 'thumb/' + r[1] + '.webp")');
      root.setProperty('--th-h', String(h));
      root.setProperty('--th-s', Math.round(sat * 100) + '%');
      body.classList.add('th-day');
      d.documentElement.classList.add('th-day');
      bar(h);
      // the day's picture, named, wherever a page has room for it (the menu, Settings, the side of a computer's page)
      Array.prototype.forEach.call(d.querySelectorAll('.th-name'), function (n) { var w = who(r[1]); n.textContent = w[0] + (w[1] ? ' · ' + w[1] : ''); });
      figs(r);
      try { localStorage.setItem('thDay', JSON.stringify({d: [n.getFullYear(), n.getMonth() + 1, n.getDate()].join('-'), h: String(h), s: Math.round(sat * 100) + '%', a: r[1], p: OPPicturePlace(r[1]), r: ra})); } catch (e) {}   // (for the first moment of the next page: tools/theme/covers.py)
      if (!TODAY) { done = r[1] + x.key; return; }
      body.classList.add('ph-themed');
      var cap = d.querySelector('.ph-thcap');
      if (!cap) {
        cap = el('figure', {class: 'ph-thcap hide-print'}, [el('span', {class: 'ph-thpic', 'aria-hidden': 'true'}),
          el('figcaption', {}, [el('b'), el('span', {class: 'ph-thby'}), el('span', {class: 'ph-thwhy'})])]);
        var wk = d.querySelector('.ph-week'); if (wk && wk.parentNode) wk.parentNode.insertBefore(cap, wk); else return;
      }
      done = r[1] + x.key;
      var w = who(r[1]);
      cap.querySelector('b').textContent = w[0]; cap.querySelector('.ph-thby').textContent = w[1]; cap.querySelector('.ph-thwhy').textContent = r[2];
    }
    // the day's picture, named: at the foot of the computer's rail, and at the head of Settings with why it is the day's
    function figs(r) {
      var w = who(r[1]);
      var tools = d.querySelector('body.shell .top-tools'), f = d.querySelector('.th-rail');
      if (tools && !f) {
        f = el('figure', {class: 'th-rail hide-print'}, [el('span', {class: 'th-railpic', 'aria-hidden': 'true'}),
          el('figcaption', {}, [el('b'), el('span', {class: 'th-by'})])]);   // (the picture says itself what it is)
        tools.insertBefore(f, tools.firstChild);
      }
      if (f) { f.querySelector('b').textContent = w[0]; f.querySelector('.th-by').textContent = w[1]; f.title = r[2]; }
      var page = path === 'settings.html' && d.getElementById('settings'), g = d.querySelector('.th-set');
      if (page && !g) {
        g = el('figure', {class: 'th-set hide-print'}, [el('span', {class: 'th-setpic', 'aria-hidden': 'true'}),
          el('figcaption', {}, [el('span', {class: 'th-k', text: 'Today’s picture'}), el('b'), el('span', {class: 'th-by'}), el('span', {class: 'th-why'})])]);
        var lede = page.querySelector('.set-lede');
        if (lede) lede.parentNode.insertBefore(g, lede.nextSibling); else page.insertBefore(g, page.firstChild);
      }
      if (g) { g.querySelector('b').textContent = w[0]; g.querySelector('.th-by').textContent = w[1]; g.querySelector('.th-why').textContent = r[2]; }
    }
    // the browser's own bar takes the colour of the site's top bar: the painted night on Today's phone page, else the day's tint
    var curH = 0;
    function bar(h) {
      curH = h;
      var m = d.querySelector('meta[name="theme-color"]'), dark = d.documentElement.getAttribute('data-theme') === 'dark';
      if (m) m.setAttribute('content', TODAY || dark ? 'hsl(' + h + ' 22% 9%)' : 'hsl(' + h + ' 28% 90%)');
    }
    theme();
    try { new MutationObserver(function () { if (curH) setTimeout(function () { bar(curH); }, 0); }).observe(d.documentElement, {attributes: true, attributeFilter: ['data-theme']}); } catch (e) {}
    if (TODAY) new MutationObserver(function () { if (!d.querySelector('.ph-thcap')) theme(); else week(); }).observe(d.querySelector('.content') || body, {childList: true, subtree: true});
    else if (!window.ProprOP) d.addEventListener('DOMContentLoaded', function () { done = ''; theme(); });
    if (DESK) try { new MutationObserver(function () { if (d.querySelector('.ph-wd:not([data-th])')) week(); }).observe(d.querySelector('.content') || body, {childList: true, subtree: true}); } catch (e) {}
    setInterval(theme, 60000);
    if (PH) { var onPh = function () { done = ''; theme(); }; if (PH.addEventListener) PH.addEventListener('change', onPh); else if (PH.addListener) PH.addListener(onPh); }
  })();

  // ---- the Mass page: ONE Settings panel (Joseph, 3 Dec 2026, 10:40: "one panel"; "I am" and "This Mass is" separate:
  // "I am" decides what you see, the form is which Mass is being celebrated; neither changes the other)
  var sheet = d.getElementById('sheet'), mass = d.getElementById('mass');
  if (!sheet || !mass || path === 'holyweek.html' || path === 'booklet.html') return;
  var VALS = [];
  function row(label, value, kids, hint) {
    var v = el('span', {class: 'rv'});
    var dt = el('details', {class: 'row'}, [el('summary', {}, [el('span', {class: 'rl', text: label}), v]),
      el('div', {class: 'rb'}, (hint ? [el('p', {class: 'sh-hint', text: hint})] : []).concat(kids.filter(Boolean)))]);
    VALS.push(function () { try { v.textContent = value() || ''; } catch (e) {} });
    dt.addEventListener('toggle', function () { if (dt.open) dt.parentNode.querySelectorAll('details.row[open]').forEach(function (o) { if (o !== dt) o.open = false; }); });
    return dt;
  }
  function group(title, kids, hint) { return el('section', {class: 'grp'}, [el('h3', {text: title})].concat(kids.filter(Boolean)).concat(hint ? [hint] : [])); }
  function selText(id) { var x = d.getElementById(id); if (!x || x.closest('[hidden]') || !x.options || x.selectedIndex < 0) return ''; var t = x.options[x.selectedIndex].text; return /^(None|Automatic|From the date)/.test(t) ? '' : t; }
  function click(seg, v) { if (!seg) return; var b = seg.querySelector('[data-v="' + v + '"]'); if (b && b.getAttribute('aria-checked') !== 'true') { b.click(); return true; } return false; }
  function store(k, v) { try { localStorage.setItem(k, v); } catch (e) {} if (k === 'role') roleMark(); }
  function load(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  var segCal = d.getElementById('segCal'), calHint = d.getElementById('calHint'), oldCalSec = segCal && segCal.closest('.sh-sec');
  var segLang = d.getElementById('segLang'), segRub = d.getElementById('segRub'), segForm = d.getElementById('segForm'), rubopts = d.getElementById('rubopts');
  var chkFr = d.getElementById('chkFr');
  // I am
  var ROLES = [['priest', 'Priest', 'The whole Mass with its rubrics'], ['choir', 'Choir', 'The sung propers, in order'],
    ['pews', 'In the pews', 'Sing the Ordinary and responses; read the rest'], ['friar', 'Friar', 'The Mass with the friars’ rubrics']];
  var roleSeg = el('div', {class: 'sh-roles', role: 'radiogroup', 'aria-label': 'I am'});
  ROLES.forEach(function (r) { roleSeg.appendChild(el('button', {type: 'button', role: 'radio', 'data-v': r[0], title: r[2], text: r[0] === 'pews' ? 'Pews' : r[1]})); });
  // This Mass is (the site's own buttons; the page's form control stays hidden behind them)
  var FORMS = [['low', 'Low'], ['sung', 'Sung'], ['solemn', 'Solemn'], ['conv', 'Conventual']];
  var formSeg = el('div', {class: 'seg', role: 'radiogroup', 'aria-label': 'This Mass is'});
  FORMS.forEach(function (f) { formSeg.appendChild(el('button', {type: 'button', role: 'radio', 'data-v': f[0], text: f[1]})); });
  var formHint = el('p', {class: 'sh-hint'});
  var chkStudyIn = el('input', {type: 'checkbox', id: 'chkStudy'}), themeIn = el('input', {type: 'checkbox', id: 'chkDark'});
  // Readings in English (beta), one setting for the whole site (Joseph, 3 Dec 2026): js/app.js ProprOP.setReadEn
  function readEnSw() {
    var i = el('input', {type: 'checkbox', id: 'chkReadEn'});
    try { i.checked = localStorage.getItem('readEn') === '1'; } catch (e) {}
    i.addEventListener('change', function () { if (window.ProprOP && ProprOP.setReadEn) ProprOP.setReadEn(i.checked); else { try { localStorage.setItem('readEn', i.checked ? '1' : '0'); } catch (e) {} } });
    return sw('Readings in English (beta)', 'Sing the lessons, Epistles, Gospels and the Passion in English, on the Dominican tones (for practice); also in the booklets', i);
  }
  function sw(label, sub, input) { return el('label', {class: 'row row-sw'}, [el('span', {class: 'rl', text: label}), el('small', {text: sub}), input]); }
  var calBox = d.getElementById('cal'), dateRow = d.getElementById('date') && d.getElementById('date').closest('.sh-row'), dateRes = d.getElementById('dateResults');
  var votF = d.getElementById('votField'), massF = d.getElementById('selMass') && d.getElementById('selMass').closest('.field'), alts = d.getElementById('dayAlts');
  var chantF = ['selSeason', 'selOrd', 'selCredo', 'selAsp'].map(function (id) { var x = d.getElementById(id); return x && x.closest('.field'); });
  var kyp = d.getElementById('kypField');
  var pm = d.querySelector('#massbar .pmenu'); if (pm) pm.classList.add('pm-sheet');
  // the page's own checkbox in a switch row, as Holy Week has it (its listeners stay on it); its old label is left hidden
  var edit = d.getElementById('chkEdit'), editOld = edit && edit.closest('label');
  if (edit) { edit = sw('Edit the chants', 'The GABC of each chant, to correct it', edit); if (editOld) editOld.hidden = true; }
  var foot = sheet.querySelector('.side-foot');
  var rubRow = segRub && segRub.closest('.ro'); if (rubRow) rubRow.remove();
  var frRow = chkFr && chkFr.closest('label'); if (frRow) frRow.hidden = true;   // set by "I am: Friar"
  var body = el('div', {class: 'tm-body'});
  // Settings as one sentence (Joseph, 3 Dec 2026, 13:43: "One sentence"; "too many choices at once"):
  //   I am [in the pews] at a [Sung Mass], reading [Latin + English], by the [1939] calendar.
  // Each word is a native picker; it works the same controls as before (kept, hidden, below).
  function pick(label, opts, onPick) {
    var s = el('select', {class: 'sent-sel', 'aria-label': label});
    opts.forEach(function (o) { s.appendChild(el('option', {value: o[0], text: o[1]})); });
    s.addEventListener('change', function () { onPick(s.value); fit(s); });
    return s;
  }
  // each picker as wide as the word it shows (a <select> is otherwise as wide as its longest option)
  var meas = null;
  function fit(sel) {
    if (!meas) { meas = el('span', {class: 'sent-meas', 'aria-hidden': 'true'}); d.body.appendChild(meas); }
    var o = sel.options[sel.selectedIndex]; meas.textContent = o ? o.text : '';
    var w = meas.getBoundingClientRect().width; if (w) sel.style.width = Math.ceil(w + 6) + 'px';
  }
  function pushBtn(seg, v) { var b = seg && seg.querySelector('[data-v="' + v + '"]'); if (b) b.click(); }
  var selRole = pick('I am', [['', 'choose\u2026'], ['priest', 'the priest'], ['choir', 'in the choir'], ['pews', 'in the pews'], ['friar', 'a friar in choir']], function (v) { if (v) pushBtn(roleSeg, v); });
  var selForm = pick('This Mass is', [['low', 'Low Mass'], ['sung', 'Sung Mass'], ['solemn', 'Solemn Mass'], ['conv', 'Conventual Mass']], function (v) { pushBtn(formSeg, v); });
  var selLang = pick('Language', [['tap', 'Latin only'], ['both', 'Latin, English under it'], ['first', 'English, Latin under it'], ['en', 'English only']], function (v) { pushBtn(segLang, v); });
  var selCal = pick('Calendar', [['', '1939'], ['1960', '1960']], function (v) { pushBtn(segCal, v); });
  var sentence = el('p', {class: 'sentence'}, ['I am ', selRole, ' at a ', selForm, ', reading ', selLang, ', by the ', selCal, ' calendar.']);
  // in the pews: the Ordinary shown or not (Joseph, 11 Dec 2026: "a show ordinary option in the pews mode … just shows
  // propers"); off, the Order of Mass and the sung Ordinary are left out and the page has the Proper alone
  var chkOrd = el('input', {type: 'checkbox', 'aria-label': 'Show the Ordinary'});
  chkOrd.checked = load('pewsOrd') !== 'off';
  chkOrd.addEventListener('change', function () { store('pewsOrd', chkOrd.checked ? '' : 'off'); redraw(); });
  // a choice between two plain words, bound to a checkbox (Joe, 17 Dec 2026: "do not have random abstractions")
  function pairRow(label, input, off, on) {
    var seg = el('div', {class: 'seg seg-two seg-pair', role: 'radiogroup', 'aria-label': label});
    [[0, off], [1, on]].forEach(function (x) { seg.appendChild(el('button', {type: 'button', role: 'radio', 'data-v': String(x[0]), text: x[1]})); });
    function sync() { seg.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-checked', (b.getAttribute('data-v') === '1') === input.checked ? 'true' : 'false'); }); }
    seg.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; var want = b.getAttribute('data-v') === '1';
      if (input.checked !== want) { input.checked = want; input.dispatchEvent(new Event('change', {bubbles: true})); } sync(); });
    input.addEventListener('change', sync); [0, 300, 1200].forEach(function (t) { setTimeout(sync, t); });
    input.hidden = true; var r = el('div', {class: 'row row-flat row-pair'}, [el('div', {class: 'rl', text: label}), seg, input]); r._sync = sync;
    return r;
  }
  var ordRow = pairRow('Ordinary of the Mass', chkOrd, 'Hidden', 'Shown');
  ordRow.hidden = load('role') !== 'pews';
  // Practice in the panel too: on a phone the row of buttons under the title is gone, so the panel holds all three
  // (Joseph, 16 Dec 2026: the phone "should not have options, it should look basic")
  var chkPrac = el('input', {type: 'checkbox', id: 'chkPractice'});
  chkPrac.addEventListener('change', function () { practice(chkPrac.checked); });
  var pracRow = pairRow('Practice (large type, screen kept on)', chkPrac, 'Off', 'On');
  pracRow.classList.add('sh-prac');
  // on a phone the sentence becomes a settings list, one row to a choice, each row opening the same native picker
  // (Joe, 17 Dec 2026: the Mass settings window "looks sloppy, please clean it up, make it look very professional")
  var phSent = null;
  if (false) {
    var ROLE = {'': 'Choose', priest: 'Priest', choir: 'Choir', pews: 'In the pews', friar: 'Friar in choir'};
    phSent = el('div', {class: 'ph-sent'});
    [['I am', selRole], ['Mass', selForm], ['Reading', selLang], ['Calendar', selCal]].forEach(function (r) {
      var val = el('span', {class: 'ph-sv'}), row = el('label', {class: 'ph-srow'}, [el('span', {class: 'ph-sl', text: r[0]}), val, r[1]]);
      r[1]._phShow = function () { var o = r[1].options[r[1].selectedIndex];
        val.textContent = r[1] === selRole ? ROLE[r[1].value || ''] || (o ? o.text : '') : (o ? o.text : '');
        row.classList.toggle('unset', r[1] === selRole && !r[1].value); };
      r[1].addEventListener('change', r[1]._phShow); r[1]._phShow();
      phSent.appendChild(row);
    });
  }
  // Settings as plain rows (Joe, 17 Dec 2026: the options menus "really don't make sense ... simplify the options menus
  // while still retaining all of the functionality"): who you are, the Mass, the language and the calendar as buttons that
  // show every choice at once, in place of the sentence of pickers (the pickers stay, unseen, and follow the buttons)
  function flatRow(label, kids) { return el('div', {class: 'row row-flat'}, [el('div', {class: 'rl', text: label})].concat(kids.filter(Boolean))); }
  [segLang, segCal, calHint].forEach(function (x) { if (x) { x.hidden = false; x.removeAttribute('hidden'); } });
  if (segCal) segCal.classList.add('seg-two');
  if (calHint) calHint.hidden = true;
  body.appendChild(el('section', {class: 'grp grp-plain grp-one'}, [el('div', {class: 'gp-card'}, [
    flatRow('I am', [roleSeg]), flatRow('Mass', [formSeg]), segLang ? flatRow('Language', [segLang]) : null,
    segCal ? flatRow('Calendar', [segCal]) : null, ordRow, pracRow].filter(Boolean))]));
  function syncSentence() {
    selRole.value = getRole() || '';
    var f = shownForm(); if (f) selForm.value = f;
    var lb = segLang && segLang.querySelector('[aria-checked="true"]'); if (lb) selLang.value = lb.getAttribute('data-v') || 'tap';
    var cb = segCal && segCal.querySelector('[aria-checked="true"]'); if (cb) selCal.value = cb.getAttribute('data-v') || '';
    if (!sheet.hidden) [selRole, selForm, selLang, selCal].forEach(fit);
    [selRole, selForm, selLang, selCal].forEach(function (x) { if (x._phShow) x._phShow(); });
  }
  body.appendChild(group('More', [
    row('Day and Mass', function () { var h = d.querySelector('#mhead h1'); return h ? h.textContent : ''; }, [calBox, dateRow, dateRes, votF, massF, alts], 'Another day, or another Mass the rubrics allow today.'),
    row('Chants', function () { var rl = d.querySelector('#mhead .rubric-line'), m = rl && /Missa [IVX]+/.exec(rl.textContent); return [m ? m[0] : '', selText('selCredo'), load('readEn') === '1' ? 'Readings in English' : ''].filter(Boolean).join(' · '); }, chantF.concat([kyp, readEnSw()])),   // Readings in English under Chants (Joseph, 3 Dec 2026)
    row('Who is present', function () { return [selText('selComm'), selText('selPrel'), selText('selSac')].filter(Boolean).join(' · ') || 'As usual'; }, [rubopts],
      'Communion, a prelate, the Blessed Sacrament, the servers: they change the rubrics shown.'),
    row('Province, diocese, house', function () { return [selText('selProv'), selText('selDioc'), selText('selConv')].filter(Boolean).join(' · ') || 'The whole Order'; },
      ['provField', 'diocField', 'convField'].map(function (id) { return d.getElementById(id); }), 'For the local feasts, patrons, the dedication and title, and the bishop’s name.'),
    row('Print and booklets', function () { return ''; }, [pm, el('a', {href: 'booklet.html', class: 'sh-link', text: 'Make booklets for this Mass ›'})]),
    // (the theme follows the device; the app, the tour, the text size and the rest are the site's own Settings, bottom left)
    row('Display', function () { return [load('rubrics') === 'full' ? 'Full rubrics' : 'Basic rubrics', chkStudyIn.checked ? 'Study' : ''].filter(Boolean).join(' · '); },
      [el('div', {class: 'rl-sub', text: 'Rubrics'}), segRub, el('p', {class: 'sh-hint', text: 'Basic: brief directions in the text. Full: each opens to the whole rubric.'}),
       sw('Study mode', 'Every rubric of the Mass open in full', chkStudyIn), edit])]));
  var keep = el('div', {hidden: ''});
  [segForm, d.getElementById('selOrdo')].forEach(function (x) { if (x) keep.appendChild(x.closest('.field') && x.id === 'selOrdo' ? x.closest('.field') : x); });
  body.appendChild(keep);
  if (oldCalSec) oldCalSec.remove();
  Array.prototype.slice.call(sheet.querySelectorAll('.sh-sec')).forEach(function (x) { x.remove(); });
  var headEl = sheet.querySelector('.sheet-head'), head = headEl && headEl.querySelector('span');
  if (head) head.textContent = 'Settings';
  headEl.parentNode.insertBefore(body, headEl.nextSibling);
  if (foot) sheet.appendChild(foot);
  function refreshVals() { VALS.forEach(function (f) { f(); }); }
  ['change', 'click'].forEach(function (ev) { sheet.addEventListener(ev, function () { setTimeout(refreshVals, 60); setTimeout(syncSentence, 120); }); });
  // one gear, one chip: both open this panel (the old gear is wired by ui.js to #sheet)
  var gear = d.getElementById('gear');
  if (gear) {
    gear.hidden = true; gear.style.display = 'none';
    var g2 = el('button', {type: 'button', class: 'gear', id: 'gearSet', title: 'Settings', 'aria-controls': 'sheet'});
    g2.innerHTML = gear.innerHTML; g2.querySelectorAll('span').forEach(function (sp) { sp.textContent = 'Settings'; });
    gear.parentNode.insertBefore(g2, gear);
    g2.addEventListener('click', function () { sync(); gear.click(); setTimeout(syncSentence, 30); });
  }
  var chip = el('button', {type: 'button', class: 'tm-chip hide-print', 'aria-controls': 'sheet'}, [el('span', {class: 'tm-l', text: 'Settings'}), ' ▾']);
  var daybar = d.querySelector('.daybar'); if (daybar) daybar.appendChild(chip);
  chip.addEventListener('click', function () { sync(); if (gear) gear.click(); setTimeout(syncSentence, 30); });
  // ---- I am / This Mass is
  function getRole() { return load('role'); }
  function curForm() { var b = segForm && segForm.querySelector('[aria-checked="true"]'); return b ? b.getAttribute('data-v') || '' : ''; }
  function mform() { var f = load('mform'); return /^(low|sung|solemn|conv)$/.test(f) ? f : ''; }
  function defForm(r) { return mform() || (r === 'priest' ? 'low' : r === 'friar' ? 'conv' : 'sung'); }
  function shownForm() { return getRole() === 'choir' ? defForm('choir') : curForm(); }
  var HINT = {priest: 'Every prayer and rubric of this Mass.', choir: 'What the choir sings, in order.',
    pews: 'Notes for what you sing (the Ordinary, the responses); the rest as text, with the English.',
    friar: 'The whole Mass, with the friars\u2019 rubrics (Caeremoniale O.P. 1869).'};
  function sync() {
    var r = getRole(), f = shownForm();
    roleSeg.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-checked', b.getAttribute('data-v') === r ? 'true' : 'false'); });
    formSeg.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-checked', b.getAttribute('data-v') === f ? 'true' : 'false'); });
    formHint.textContent = HINT[r] || 'Choose who you are to see your part of the Mass.';
    ordRow.hidden = r !== 'pews'; chkOrd.checked = load('pewsOrd') !== 'off'; if (ordRow._sync) ordRow._sync();
    syncSentence();
    chipLabel(); refreshVals();
  }
  function redraw() { if (window.ProprOP && ProprOP.redraw) ProprOP.redraw(); }
  function apply(r, fresh) {
    var f = defForm(r), changed = false;
    if (r === 'choir') changed = click(segForm, '');
    else if (r) changed = click(segForm, f);
    if (chkFr && chkFr.checked !== (r === 'friar')) { chkFr.click(); changed = true; }
    if (fresh && r === 'pews' && segLang) click(segLang, 'both');
    if (!changed) redraw();   // "In the pews" changes the drawing without changing the form
    setTimeout(sync, 50);
  }
  roleSeg.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    var r = b.getAttribute('data-v'); store('role', r); apply(r, true);
  });
  formSeg.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    var f = b.getAttribute('data-v'); store('mform', f);
    if (getRole() !== 'choir') click(segForm, f);
    setTimeout(sync, 50);
  });
  // Study (under Display): every rubric of this Mass open, in full
  var chkStudy = chkStudyIn;
  function studyOn() { return d.body.classList.contains('study'); }
  function openAll() {
    if (!studyOn()) return;
    mass.querySelectorAll('details.rx').forEach(function (x) { if (!x.open && !x.dataset.dup) x.open = true; });
    setTimeout(function () {
      var seen = {};
      mass.querySelectorAll('details.rx').forEach(function (x) {
        var f = x.querySelector('.rx-full'), t = f ? f.textContent.trim() : '';
        if (!t || /^Opening/.test(t)) return;
        if (seen[t]) { x.open = false; x.dataset.dup = '1'; } else seen[t] = 1;
      });
    }, 900);
  }
  chkStudy.addEventListener('change', function () {
    var on = chkStudy.checked;
    d.body.classList.toggle('study', on); store('study', on ? '1' : '0');
    if (getRole() === 'priest' || getRole() === 'pews') redraw();   // the priest's and the pews' own view (only what he needs) or, in Study, everything (js/app.js priestView)
    if (on) { if (segRub) click(segRub, 'full'); if (!curForm()) click(segForm, defForm(getRole() === 'choir' ? 'priest' : getRole())); setTimeout(openAll, 400); }
    else mass.querySelectorAll('details.rx[open]').forEach(function (x) { x.open = false; });
  });
  if (load('study') === '1') { chkStudy.checked = true; d.body.classList.add('study'); }

  // ---- who I am, on the page itself (Joseph, 4 Dec 2026: "Role chips", "Language switch", practice mode): one tap to be
  // the priest, the choir, in the pews, a friar, or to study the whole; the language; the large type of practice mode
  var who = el('div', {class: 'who hide-print', role: 'toolbar', 'aria-label': 'Who you are and how the Mass is shown'});
  var WHO = [['priest', 'Priest', 'every prayer and rubric'], ['choir', 'Choir', 'what the choir sings'], ['pews', 'In the pews', 'sing the Ordinary, read the rest'], ['friar', 'Friar', 'with the friars’ rubrics'], ['study', 'Study', 'everything, every rubric open']];
  var LANGS = [['tap', 'Latin only', 'tap a line for its English'], ['both', 'Latin on top', 'the English under it or beside it'], ['first', 'English on top', 'the Latin under it or beside it'], ['en', 'English only', 'where there is a translation']];
  // a pill that opens a short list (the manner of the Settings chip beside the date)
  function menuPill(label, items, onPick) {
    var wrap = el('div', {class: 'who-m'});
    var btn = el('button', {type: 'button', class: 'who-pill', 'aria-haspopup': 'true', 'aria-expanded': 'false'}, [el('span', {class: 'who-k', text: label}), el('b'), ' ▾']);
    var list = el('div', {class: 'who-list', role: 'menu', hidden: ''});
    items.forEach(function (it) {
      var o = el('button', {type: 'button', role: 'menuitemradio', 'data-v': it[0]}, [el('b', {text: it[1]}), el('small', {text: it[2]})]);
      o.addEventListener('click', function () { close(); onPick(it[0]); });
      list.appendChild(o);
    });
    function close() { list.hidden = true; btn.setAttribute('aria-expanded', 'false'); }
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = list.hidden;
      d.querySelectorAll('.who-list').forEach(function (x) { x.hidden = true; });
      d.querySelectorAll('.who-pill').forEach(function (x) { x.setAttribute('aria-expanded', 'false'); });
      list.hidden = !open; btn.setAttribute('aria-expanded', String(open));
    });
    d.addEventListener('click', function (e) { if (!wrap.contains(e.target)) close(); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
    wrap.appendChild(btn); wrap.appendChild(list);
    wrap.set = function (v) {
      var it = items.filter(function (x) { return x[0] === v; })[0];
      btn.querySelector('b').textContent = it ? it[1] : label === 'I am' ? 'Choose your part' : 'Choose';
      btn.classList.toggle('who-none', !it);   // (then the label alone, not "I am choose": 16 Dec 2026)
      list.querySelectorAll('button').forEach(function (o) { o.setAttribute('aria-checked', String(o.getAttribute('data-v') === v)); });
    };
    return wrap;
  }
  var whoRoles = menuPill('I am', WHO, function (v) {
    if (v === 'study') { if (!chkStudy.checked) { chkStudy.checked = true; chkStudy.dispatchEvent(new Event('change')); } }
    else {
      if (chkStudy.checked) { chkStudy.checked = false; chkStudy.dispatchEvent(new Event('change')); }
      pushBtn(roleSeg, v);
    }
    setTimeout(whoSync, 80);
  });
  var whoLang = menuPill('Reading', LANGS, function (v) { pushBtn(segLang, v); setTimeout(whoSync, 80); });
  var altarB = el('button', {type: 'button', class: 'who-pill who-altar', 'aria-pressed': 'false', title: 'Practice mode: large type, the screen kept on'}, [el('i', {'aria-hidden': 'true'}), 'Practice']);
  who.appendChild(whoRoles); who.appendChild(whoLang); who.appendChild(altarB);
  var mheadEl = d.getElementById('mhead'); if (mheadEl && mheadEl.parentNode) mheadEl.parentNode.insertBefore(who, mheadEl.nextSibling);
  function whoSync() {
    whoRoles.set(studyOn() ? 'study' : getRole());
    var lb = segLang && segLang.querySelector('[aria-checked="true"]'), lv = lb ? lb.getAttribute('data-v') : (window.OPLang ? OPLang.get() : 'tap');
    whoLang.set(lv || 'tap');
    var al = d.body.classList.contains('practice'); altarB.setAttribute('aria-pressed', al); altarB.classList.toggle('on', al);
    chkPrac.checked = al; if (pracRow._sync) pracRow._sync();
  }
  // practice mode (Joseph, 4 Dec 2026: "call it practice mode"): the type larger, the contrast higher, and the screen kept
  // awake while the page is open
  var wake = null;
  function wakeOn(on) {
    if (!('wakeLock' in navigator)) return;
    if (on && !wake) navigator.wakeLock.request('screen').then(function (w) { wake = w; w.addEventListener('release', function () { wake = null; }); }).catch(function () {});
    if (!on && wake) { wake.release().catch(function () {}); wake = null; }
  }
  // (Joseph, 4 Dec 2026: "The practice button should take away all UI elements besides the mass at hand"): only the Mass
  // shows, with one small button to leave
  var exitP = el('button', {type: 'button', class: 'practice-exit hide-print', title: 'Leave practice mode'}, [el('i', {'aria-hidden': 'true'}), 'Exit practice']);
  exitP.addEventListener('click', function () { practice(false); });
  d.body.appendChild(exitP);
  function practice(on) {
    d.body.classList.toggle('practice', on); store('practice', on ? '1' : ''); wakeOn(on); whoSync();
    // the font is larger: the chants are drawn again to the new width of the column
    if (window.ProprOP && ProprOP.redraw) { var y = window.scrollY; setTimeout(function () { ProprOP.redraw(); window.scrollTo(0, y); }, 30); }
  }
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && d.body.classList.contains('practice') && !d.querySelector('dialog[open]') && (d.getElementById('sheet') || {}).hidden !== false) practice(false); });
  altarB.addEventListener('click', function () { practice(!d.body.classList.contains('practice')); });
  d.addEventListener('visibilitychange', function () { if (d.visibilityState === 'visible' && d.body.classList.contains('practice')) wakeOn(true); });
  if (load('practice') === '1') practice(true);
  if (segLang) new MutationObserver(function () { setTimeout(whoSync, 0); }).observe(segLang, {attributes: true, subtree: true, attributeFilter: ['aria-checked']});
  sheet.addEventListener('change', function () { setTimeout(whoSync, 150); });
  setTimeout(whoSync, 300);
  // the chip says who and which Mass: "In the pews · Sung", "Choir · Missa II"
  // the propers page (index.html?p, opened by Today's Propers button on a phone; Joe, 17 Dec 2026): the chip says so, and
  // one link under the title opens the whole Mass of the same day
  var PROPP = /[?&]p\b/.test(location.search);
  if (PROPP) d.body.classList.add('ph-propers');
  function propLink() {
    if (!PROPP || d.getElementById('phWhole')) return;
    var mh = d.getElementById('mhead'); if (!mh) return;
    var a = d.createElement('a'); a.id = 'phWhole'; a.className = 'ph-whole hide-print'; a.textContent = 'The whole Mass'; a.href = 'index.html';
    a.addEventListener('click', function () { a.href = 'index.html#' + location.hash.slice(1).split('&').filter(function (b) { return !/^ordo=/.test(b); }).join('&'); });
    var row = d.createElement('div'); row.className = 'ph-prow hide-print';
    var seg = d.createElement('div'); seg.className = 'ph-pseg'; seg.setAttribute('role', 'radiogroup'); seg.setAttribute('aria-label', 'Read or chant');
    var cur = function () { try { return sessionStorage.getItem('propMode') === 'chant' ? 'chant' : 'read'; } catch (e) { return 'read'; } };
    [['read', 'Read'], ['chant', 'Chant']].forEach(function (x) {
      var b = d.createElement('button'); b.type = 'button'; b.setAttribute('role', 'radio'); b.setAttribute('data-v', x[0]); b.textContent = x[1];
      b.setAttribute('aria-checked', String(cur() === x[0]));
      b.addEventListener('click', function () {
        if (cur() === x[0]) return;
        try { sessionStorage.setItem('propMode', x[0]); } catch (e) {}
        [].forEach.call(seg.children, function (c) { c.setAttribute('aria-checked', String(c.getAttribute('data-v') === x[0])); });
        if (window.ProprOP && ProprOP.redraw) ProprOP.redraw();
      });
      seg.appendChild(b);
    });
    row.appendChild(seg); row.appendChild(a); mh.appendChild(row);
  }
  function chipLabel() {
    if (PROPP) { propLink(); chip.querySelector('.tm-l').textContent = 'Propers'; return; }
    var r = getRole(), rn = (ROLES.filter(function (x) { return x[0] === r; })[0] || [])[1];
    var f = curForm(), fn = (FORMS.filter(function (x) { return x[0] === f; })[0] || [])[1];
    var rl = d.querySelector('#mhead .rubric-line'), ky = rl ? (/Missa [IVX]+/.exec(rl.textContent) || [''])[0] : '';
    if (r === 'pews') rn = 'Pews';
    // who I am is on the page now (the pills under the title): the chip says the Mass (Joseph, 4 Dec 2026)
    var bits = r === 'choir' || (!r && !f) ? [ky || 'Settings'] : [(fn === 'Conventual' ? 'Conventual' : fn) + ' Mass'];
    chip.querySelector('.tm-l').textContent = bits.filter(Boolean).join(' · ') || 'Settings';
  }
  function chips() { initRole(); openAll(); chipLabel(); refreshVals(); }
  var pend = 0;
  new MutationObserver(function () { if (pend) return; pend = requestAnimationFrame(function () { pend = 0; chips(); }); }).observe(mass, {childList: true, subtree: false});
  if (segForm) new MutationObserver(function () { setTimeout(sync, 0); }).observe(segForm, {attributes: true, subtree: true, attributeFilter: ['aria-checked']});
  // the date, shorter on a phone: "Thu 3 Dec · Today" (the year is in the full label)
  var dd = d.getElementById('dayDate');
  function shortDate() { if (!dd || !window.matchMedia('(max-width: 600px)').matches) return; var t = dd.textContent, sh = t.replace(/\s\d{4}/, ''); if (t !== sh) dd.textContent = sh; }
  if (dd) new MutationObserver(shortDate).observe(dd, {childList: true, characterData: true, subtree: true});
  shortDate();
  // on opening the page: show the Mass the way the reader last chose (I am + This Mass is), unless the address names a form
  var inited = false;
  function initRole() {
    if (inited || !mass.children.length) return; inited = true;
    var r0 = getRole(), named = /[#&]ordo=/.test(location.hash);
    if (r0 && r0 !== 'choir' && !named && !curForm()) click(segForm, defForm(r0));
    if (r0 === 'friar' && chkFr && !chkFr.checked) chkFr.click();
    sync();
  }
  // the first visit: ask "I am" before anything else (Joseph, 3 Dec 2026, 10:50), in the page, under the title
  // (no longer asked: Joseph, 12 Dec 2026, decluttering; the part is chosen in Settings, I am)
  if (false && !getRole() && !load('roleAsked') && !/[#&]ordo=/.test(location.hash)) {
    var ask = el('section', {class: 'role-ask hide-print', 'aria-label': 'Who are you at this Mass?'}, [el('h2', {text: 'Who are you at this Mass?'}),
      el('p', {class: 'sh-hint', text: 'The page shows your part. You can change this any time in Settings.'})]);
    var grid = el('div', {class: 'sh-roles'});
    ROLES.forEach(function (r) { grid.appendChild(el('button', {type: 'button', 'data-v': r[0]}, [el('b', {text: r[1]}), el('small', {text: r[2]})])); });
    var skip = el('button', {type: 'button', class: 'role-skip', text: 'Not now'});
    ask.appendChild(grid); ask.appendChild(skip);
    mass.parentNode.insertBefore(ask, mass);
    grid.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      var r = b.getAttribute('data-v'); store('role', r); store('roleAsked', '1'); ask.remove(); apply(r, true);
    });
    skip.addEventListener('click', function () { store('roleAsked', '1'); ask.remove(); });
  }
  chips(); sync();
})();

// the light of the season over the painting (js/light.js), brought in when the page is drawn and still
(function () {
  if (/office\.html|emergency\.html/.test(location.pathname)) return;
  function go() { setTimeout(function () { var s = document.createElement('script'); s.src = 'js/light.js'; document.body.appendChild(s); }, 900); }
  if (document.readyState === 'complete') go(); else window.addEventListener('load', go);
})();
