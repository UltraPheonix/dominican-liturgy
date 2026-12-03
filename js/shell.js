/* The site's shell (Joseph, 3 Dec 2026, design "A+E 1"): one menu on every page (a side rail on a computer, a tab bar
   on a phone), a search box over the whole site, and on the Mass page the settings split into "Settings" (my place, I am,
   show) and "This Mass" (the day, the form of Mass, the Kyriale, the rubrics' options). Moves the page's own controls; it
   adds no logic of its own to the Mass, so app.js keeps working on the same elements. */
(function () {
  'use strict';
  var d = document, path = (location.pathname.split('/').pop() || 'index.html');
  function el(tag, attrs, kids) {
    var e = d.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { if (k === 'text') e.textContent = attrs[k]; else e.setAttribute(k, attrs[k]); });
    (kids || []).forEach(function (c) { if (c) e.appendChild(typeof c === 'string' ? d.createTextNode(c) : c); });
    return e;
  }
  var LIB = ['rubrics.html', 'prayers.html', 'processions.html', 'about.html', 'library.html', 'psalms.html'];
  var TABS = [['index.html', 'Mass', './'], ['office.html', 'Office', 'office.html'], ['holyweek.html', 'Holy Week', 'holyweek.html'],
    ['booklet.html', 'Booklets', 'booklet.html'], ['library.html', 'Library', 'library.html']];
  function current(file) { return file === path || (path === '' && file === 'index.html') || (file === 'library.html' && LIB.indexOf(path) >= 0); }

  // ---- the menu
  // the menu itself is drawn by js/ui.js (its NAV list)
  if (d.querySelector('.top .nav')) d.body.classList.add('shell');
  // the Library's own pages, under the menu
  if (LIB.indexOf(path) >= 0) {
    var inner = d.querySelector('.content .inner') || d.querySelector('main') || d.body;
    var sub = el('nav', {class: 'lib-nav hide-print', 'aria-label': 'Library'});
    [['library.html', 'Chants'], ['psalms.html', 'Psalm tones'], ['rubrics.html', 'Rubrics of the Missal'], ['rubrics.html#caer', 'Cæremoniale 1869'], ['processions.html', 'Processionarium'],
     ['prayers.html', 'Prayers of the priest'], ['holyweek.html', 'Holy Week'], ['about.html', 'About &amp; sources']].forEach(function (t) {
      var a = el('a', {href: t[0]}); a.innerHTML = t[1];
      if (t[0] === path) a.setAttribute('aria-current', 'page');
      sub.appendChild(a);
    });
    inner.insertBefore(sub, inner.firstChild);
  }

  // ---- search
  var tools = d.querySelector('.top .top-tools');
  var sbtn = el('button', {type: 'button', class: 'srch-btn', 'aria-label': 'Search', title: 'Search (Ctrl K)'});
  sbtn.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><span class="srch-l">Search</span><kbd>⌘K</kbd>';
  if (tools) tools.insertBefore(sbtn, tools.firstChild);
  var dlg = el('div', {class: 'srch hide-print', role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Search', hidden: ''});
  var inp = el('input', {type: 'text', enterkeyhint: 'search', placeholder: 'Ask: “booklets for Sunday”, “Vespers tonight”…', 'aria-label': 'Search the site', autocomplete: 'off', spellcheck: 'false'});
  var res = el('div', {class: 'srch-res', role: 'listbox'});
  var box = el('div', {class: 'srch-box'}, [el('div', {class: 'srch-in'}, [inp, el('button', {type: 'button', class: 'srch-x', 'aria-label': 'Close search', text: '×'})]), res]);
  dlg.appendChild(box);
  d.body.appendChild(dlg);
  var loaded = null;
  function loadIndex() {
    if (loaded) return loaded;
    loaded = new Promise(function (ok) {
      // the index of the pages, then the chant library's (data/library_ix.js): every chant, as 'Chant' rows
      var add = function (src) { return new Promise(function (res) { var s = el('script', {src: src}); s.onload = res; s.onerror = res; d.head.appendChild(s); }); };
      (window.SEARCH ? Promise.resolve() : add('data/search.js')).then(function () { return window.LIBRARY_IX ? null : add('data/library_ix.js'); }).then(function () {
        var rows = (window.SEARCH || []).slice();
        (window.LIBRARY_IX || []).forEach(function (c) { rows.push(['Chant', c[1], [c[2], c[3] && /^[1-8]$/.test(c[3]) ? 'mode ' + c[3] : '', c[4]].filter(Boolean).join(' · '), 'library.html#c=' + encodeURIComponent(c[0])]); });
        // the psalm-tone tool (psalms.html): the page, every psalm, the Gospel canticles
        rows.push(['Page', 'Psalm tones', 'any psalm or canticle in any Dominican tone; how the psalms are sung', 'psalms.html']);
        for (var pn = 1; pn <= 150; pn++) rows.push(['Psalm tone', 'Psalm ' + pn, 'set to a Dominican psalm tone', 'psalms.html#ps=' + pn]);
        [['232', 'Magnificat'], ['231', 'Benedictus'], ['233', 'Nunc dimittis']].forEach(function (c) { rows.push(['Psalm tone', c[1], 'the canticle set to a Dominican psalm tone', 'psalms.html#ps=' + c[0]]); });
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
  function search(q) {
    return loadIndex().then(function (ix) {
      var n = norm(q).trim(); if (!n) return [];
      var toks = n.split(/\s+/), out = [];
      ix.forEach(function (r) {
        var t = norm(r[1]), s = norm(r[2]), k = norm(r[0]), all = t + ' ' + s + ' ' + k;
        if (!toks.every(function (w) { return all.indexOf(w) >= 0; })) return;
        var score = (t.indexOf(n) === 0 ? 0 : t.indexOf(n) >= 0 ? 1 : toks.every(function (w) { return t.indexOf(w) >= 0; }) ? 2 : 3) * 10 + Math.min(9, t.length / 20 | 0);
        out.push([score, r]);
      });
      out.sort(function (a, b) { return a[0] - b[0]; });
      var hits = out.slice(0, 40).map(function (x) { return x[1]; }), dh = dateHit(n);
      // a request or a question (js/ask.js): the answer and the right page first
      var asks = [];
      try { if (window.OPAsk) asks = window.OPAsk.parse(q, new Date(), ix); } catch (e) { if (window.console) console.warn('ask', e); }
      if (dh && !asks.length) hits.unshift(dh);
      return asks.concat(hits);
    });
  }
  var seq = 0, sel = 0;
  function render(hits) {
    res.innerHTML = ''; sel = 0;
    if (!hits.length) {
      if (inp.value.trim()) { res.appendChild(el('p', {class: 'srch-none', text: 'Nothing found.'})); return; }
      // examples to tap: what the box understands
      var ex = el('div', {class: 'srch-ex'}, [el('p', {class: 'srch-none', text: 'Ask for a day, a booklet, an Hour, a chant or a rubric. For example:'})]);
      ['booklets for Sunday', 'Vespers tonight', 'when is Ash Wednesday', 'is there a Credo on Sunday', 'choir booklet Christmas midnight', 'what should I pray now', 'kyrie iv', 'prostration'].forEach(function (x) {
        var b = el('button', {type: 'button', class: 'srch-pill', text: x});
        b.addEventListener('click', function () { inp.value = x; inp.dispatchEvent(new Event('input')); inp.focus(); });
        ex.appendChild(b);
      });
      res.appendChild(ex); return;
    }
    var last = '';
    hits.forEach(function (r, i) {
      var kind = r[0] === 'Do' ? 'Go to' : r[0];
      if (kind !== last) { res.appendChild(el('div', {class: 'srch-k', text: kind})); last = kind; }
      var a = el('a', {href: r[3], class: 'srch-r' + (r[0] === 'Answer' ? ' srch-ans' : r[0] === 'Do' ? ' srch-do' : ''), role: 'option', id: 'srch-' + i}, [el('b', {text: r[1]}), r[2] ? el('span', {text: r[2]}) : null]);
      a.addEventListener('click', close);
      res.appendChild(a);
    });
    mark();
  }
  function mark() { var rs = res.querySelectorAll('.srch-r'); rs.forEach(function (a, i) { a.classList.toggle('on', i === sel); }); if (rs[sel]) rs[sel].scrollIntoView({block: 'nearest'}); }
  inp.addEventListener('input', function () { var my = ++seq; search(inp.value).then(function (h) { if (my === seq) render(h); }); });
  inp.addEventListener('keydown', function (e) {
    var rs = res.querySelectorAll('.srch-r');
    if (e.key === 'ArrowDown') { sel = Math.min(rs.length - 1, sel + 1); mark(); e.preventDefault(); }
    else if (e.key === 'ArrowUp') { sel = Math.max(0, sel - 1); mark(); e.preventDefault(); }
    else if (e.key === 'Enter' && rs[sel]) { rs[sel].click(); location.href = rs[sel].getAttribute('href'); }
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
  d.addEventListener('keydown', function (e) {
    if ((e.metaKey || e.ctrlKey) && (e.key === 'k' || e.key === 'K')) { e.preventDefault(); dlg.hidden ? open() : close(); }
    else if (e.key === '/' && dlg.hidden && !/INPUT|TEXTAREA|SELECT/.test((d.activeElement || {}).tagName || '')) { e.preventDefault(); open(); }
  });
  // a link from the search to a place in this same page: the hash change is enough on the Mass page (app.js reads it)
  window.addEventListener('hashchange', function () { if (!dlg.hidden) close(); });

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
  function store(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function load(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  var segCal = d.getElementById('segCal'), calHint = d.getElementById('calHint'), oldCalSec = segCal && segCal.closest('.sh-sec');
  var segLang = d.getElementById('segLang'), segRub = d.getElementById('segRub'), segForm = d.getElementById('segForm'), rubopts = d.getElementById('rubopts');
  var chkFr = d.getElementById('chkFr');
  // I am
  var ROLES = [['priest', 'Priest', 'The whole Mass with its rubrics'], ['choir', 'Choir', 'The sung propers, in order'],
    ['pews', 'In the pews', 'Sing the Ordinary and responses; read the rest'], ['friar', 'Friar', 'The Mass with the friars’ rubrics']];
  var roleSeg = el('div', {class: 'sh-roles', role: 'radiogroup', 'aria-label': 'I am'});
  ROLES.forEach(function (r) { roleSeg.appendChild(el('button', {type: 'button', role: 'radio', 'data-v': r[0]}, [el('b', {text: r[1]}), el('small', {text: r[2]})])); });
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
  var edit = d.getElementById('chkEdit'); edit = edit && edit.closest('label');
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
  var selLang = pick('Language', [['tap', 'Latin'], ['both', 'Latin and English'], ['en', 'English']], function (v) { pushBtn(segLang, v); });
  var selCal = pick('Calendar', [['', '1939'], ['1960', '1960']], function (v) { pushBtn(segCal, v); });
  var sentence = el('p', {class: 'sentence'}, ['I am ', selRole, ' at a ', selForm, ', reading ', selLang, ', by the ', selCal, ' calendar.']);
  body.appendChild(el('section', {class: 'grp grp-sent'}, [sentence, formHint]));
  var hiddenCtl = el('div', {hidden: ''}, [roleSeg, formSeg, segLang, segCal, calHint].filter(Boolean));
  body.appendChild(hiddenCtl);
  function syncSentence() {
    selRole.value = getRole() || '';
    var f = shownForm(); if (f) selForm.value = f;
    var lb = segLang && segLang.querySelector('[aria-checked="true"]'); if (lb) selLang.value = lb.getAttribute('data-v') || 'tap';
    var cb = segCal && segCal.querySelector('[aria-checked="true"]'); if (cb) selCal.value = cb.getAttribute('data-v') || '';
    if (!sheet.hidden) [selRole, selForm, selLang, selCal].forEach(fit);
  }
  body.appendChild(group('More', [
    row('Day and Mass', function () { var h = d.querySelector('#mhead h1'); return h ? h.textContent : ''; }, [calBox, dateRow, dateRes, votF, massF, alts], 'Another day, or another Mass the rubrics allow today.'),
    row('Chants', function () { var rl = d.querySelector('#mhead .rubric-line'), m = rl && /Missa [IVX]+/.exec(rl.textContent); return [m ? m[0] : '', selText('selCredo'), load('readEn') === '1' ? 'Readings in English' : ''].filter(Boolean).join(' · '); }, chantF.concat([kyp, readEnSw()])),   // Readings in English under Chants (Joseph, 3 Dec 2026)
    row('Who is present', function () { return [selText('selComm'), selText('selPrel'), selText('selSac')].filter(Boolean).join(' · ') || 'As usual'; }, [rubopts],
      'Communion, a prelate, the Blessed Sacrament, the servers: they change the rubrics shown.'),
    row('Province, diocese, house', function () { return [selText('selProv'), selText('selDioc'), selText('selConv')].filter(Boolean).join(' · ') || 'The whole Order'; },
      ['provField', 'diocField', 'convField'].map(function (id) { return d.getElementById(id); }), 'For the local feasts, patrons, the dedication and title, and the bishop’s name.'),
    row('Print and booklets', function () { return ''; }, [pm, el('a', {href: 'booklet.html', class: 'sh-link', text: 'Make booklets for this Mass ›'})]),
    row('Display', function () { return [load('rubrics') === 'full' ? 'Full rubrics' : 'Basic rubrics', chkStudyIn.checked ? 'Study' : '', themeIn.checked ? 'Night' : ''].filter(Boolean).join(' · '); },
      [el('div', {class: 'rl-sub', text: 'Rubrics'}), segRub, el('p', {class: 'sh-hint', text: 'Basic: brief directions in the text. Full: each opens to the whole rubric.'}),
       sw('Study mode', 'Every rubric of the Mass open in full', chkStudyIn), sw('Night', 'Light text on dark', themeIn), edit])]));
  var keep = el('div', {hidden: ''});
  [segForm, d.getElementById('selOrdo')].forEach(function (x) { if (x) keep.appendChild(x.closest('.field') && x.id === 'selOrdo' ? x.closest('.field') : x); });
  body.appendChild(keep);
  if (oldCalSec) oldCalSec.remove();
  Array.prototype.slice.call(sheet.querySelectorAll('.sh-sec')).forEach(function (x) { x.remove(); });
  var headEl = sheet.querySelector('.sheet-head'), head = headEl && headEl.querySelector('span');
  if (head) head.textContent = 'Settings';
  headEl.parentNode.insertBefore(body, headEl.nextSibling);
  if (foot) sheet.appendChild(foot);
  themeIn.checked = d.documentElement.getAttribute('data-theme') === 'dark';
  themeIn.addEventListener('change', function () { var t = d.getElementById('themeBtn'); if (t) t.click(); else { d.documentElement.setAttribute('data-theme', themeIn.checked ? 'dark' : ''); store('theme', themeIn.checked ? 'dark' : ''); } });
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
    if (getRole() === 'priest') redraw();   // the priest's own view (only what he needs) or, in Study, everything (js/app.js priestView)
    if (on) { if (segRub) click(segRub, 'full'); if (!curForm()) click(segForm, defForm(getRole() === 'choir' ? 'priest' : getRole())); setTimeout(openAll, 400); }
    else mass.querySelectorAll('details.rx[open]').forEach(function (x) { x.open = false; });
  });
  if (load('study') === '1') { chkStudy.checked = true; d.body.classList.add('study'); }
  // the chip says who and which Mass: "In the pews · Sung", "Choir · Missa II"
  function chipLabel() {
    var r = getRole(), rn = (ROLES.filter(function (x) { return x[0] === r; })[0] || [])[1];
    var f = curForm(), fn = (FORMS.filter(function (x) { return x[0] === f; })[0] || [])[1];
    var rl = d.querySelector('#mhead .rubric-line'), ky = rl ? (/Missa [IVX]+/.exec(rl.textContent) || [''])[0] : '';
    if (r === 'pews') rn = 'Pews';
    var bits = r === 'choir' || (!r && !f) ? [rn || 'Choir', ky] : [rn, fn === 'Conventual' ? 'Conv.' : fn];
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
  if (!getRole() && !load('roleAsked') && !/[#&]ordo=/.test(location.hash)) {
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
