/* The booklet builder: booklet.html with no ?b= (the "Booklets" tab of the menu).
   Joseph, 3 Dec 2026: "the booklet builder is nowhere to be found"; "the Booklets tab opens a builder page"; "Especially with the
   booklet builder, stuff needs to be included for every day which can be special like processions and such": everything
   special on the day is included by default, each with a box to leave it out (RULINGS.md, "Redesign").
   The choices: the day and its Mass (with the votive and Requiem Masses the day allows, as the Mass page's panels give them),
   the form of Mass, the booklets (Choir, Priest, People, Readings), the people's English and the paper. The preview is the
   booklet itself (booklet.html?b=…&embed=1 in a frame, laid out by js/booklet.js); printing is the browser's (Save as PDF). */
(function () {
  'use strict';
  var A, XF, st, box, frame, wait, statusEl, tabsEl, openA, printMain;
  var BOOKS = [
    ['choir', 'Choir Book', 'The chants in square notation: the propers, the Ordinary, the responses'],
    ['priest', 'Priest’s Missal', 'The Order of Mass with the propers, rubrics in red; at a sung Mass the priest’s chants'],
    ['cong', 'People’s Booklet', 'The whole Mass in Latin and English, with the postures'],
    ['read', 'Readings', 'The lessons, Epistle and Gospel set to their tones, for the ministers (sung Masses)']];
  // the Propers Sheet has one page of its own, propers.html (Joseph, 12 Dec 2026: "unify the propers sheet and the booklet
  // view … the quick propers sheet actually works"): listed here with the booklets, it opens there, at this day and Mass
  var FORMS = [['low', 'Low'], ['sung', 'Sung'], ['solemn', 'Solemn'], ['conv', 'Conventual']];
  var TRS = [['facing', 'Facing'], ['below', 'Below'], ['none', 'None']];
  var PAPERS = [['a4', 'A4'], ['letter', 'Letter']];
  // Joseph, 9 Dec 2026: the propers without the Ordinary, and the booklet printed to be folded, stapled or spiral-bound
  var ORDS = [['all', 'With the Ordinary'], ['none', 'Propers only']];
  var BINDS = [['sheets', 'Loose pages'], ['side', 'Staple or spiral'], ['side2', 'Staple or spiral, both sides'], ['fold', 'Fold in half'], ['foldbig', 'Fold, full size']];
  var BIND_NOTE = {sheets: 'one page to a sheet: staple in the corner',
    side: 'printed on one side, with a binding margin on the left for staples or a spiral',
    side2: 'printed on both sides (flip on the long edge), the binding margin on the inner edge',
    fold: 'two pages to each side of the paper: print on both sides, flip on the short edge, fold in half and staple at the fold (A4 → A5, Letter → half-Letter, pages reduced)',
    foldbig: 'the same at full size, on A3 (or Tabloid) paper folded to A4 (or Letter)'};
  // the design of the booklets (Joseph chose Disegno, 3 Dec 2026; the others stay as options) and the Canon's border
  var DESIGNS = [['disegno', 'Disegno'], ['classic', 'Classic'], ['fiesole', 'Fiesole'], ['woodcut', 'Woodcut'], ['choirbook', 'Choirbook']];
  var CANONS = [['plain', 'In the book'], ['orn', 'Ornamented']];
  // the priest's rubrics: brief, or each paragraph of the Ritus servandus in full (Joseph, 3 Dec 2026: "Add a full rubrics
  // setting for the booklets too especially for the priest so that he can have either basic or full")
  var RUBS = [['basic', 'Basic'], ['full', 'Full']];
  // the layout of the pages (Joseph, 11 Dec 2026, chose "Choir book" of four drawn): big notes and type, or the compact pages of before
  var LAYS = [['big', 'Choir book'], ['brev', 'Pocket'], ['compact', 'Compact']];   // (brev: "Pocket", not to be taken for the Breviary side)
  function lsGet(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  function lsSet(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  // Holy Week: the rite of the booklets, offered when the Holy Week page's rite is the 1959 one (localStorage hwRite, or
  // hw=1959 in the address); otherwise the 1939 rite only, as before (main session's task 4, 3 Dec 2026)
  var HWRITES = [['1939', 'Traditional · Missale O.P. 1939'], ['1959', 'Reformed 1959']];
  var HWKEY = /^Quad6[mtwhfs]?$/;
  function hwStored() { try { return localStorage.getItem('hwRite') || ''; } catch (e) { return ''; } }
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  var COL = {white: '#ffffff', red: '#b3313d', green: '#5f8f5f', violet: '#6a3d8f', rose: '#d98aa6', black: '#222', gold: '#c9a646'};
  // the builder's own choices: kept in the address (to share) and in this browser
  var P = {d: null, k: '', vot: '', ordo: 'sung', books: {choir: true, priest: true, cong: true, read: false, sheet: false}, sl: lsGet('bkSheetLang') === 'both' ? 'both' : 'en', tr: 'facing', paper: window.OPPlace && OPPlace.letter() ? 'letter' : 'a4',   /* (Letter where you are prints on it: js/ui.js OPPlace) */ ord: 'all', bind: 'sheets', x: null, view: 'choir',
    style: DESIGNS.some(function (x) { return x[0] === lsGet('bkStyle'); }) ? lsGet('bkStyle') : 'disegno', canon: lsGet('bkCanon') || '', rub: lsGet('bkRub') === 'basic' ? 'basic' : 'full', lay: {compact: 'compact', brev: 'brev'}[lsGet('bkLay')] || 'big',
    // the page's two halves (Joseph, 12 Dec 2026: "have the booklet page switch between mass and the breviary, it's confusing now")
    mode: lsGet('bkMode') === 'office' ? 'office' : 'mass'};
  if (!P.canon) P.canon = P.style === 'disegno' ? 'plain' : 'orn';
  // the Office booklet (Joseph, 11 Dec 2026: "an office booklet feature … options for psalms and readings in English … chant or
  // no chant"): the Hours chosen of the day, for the choir, the people or the officiant, with or without their notes
  var OHRS = [['Matutinum', 'Matins'], ['Laudes', 'Lauds'], ['Prima', 'Prime'], ['Tertia', 'Terce'], ['Sexta', 'Sext'], ['Nona', 'None'], ['Vespera', 'Vespers'], ['Completorium', 'Compline']];
  var O = (function () { var o = {}; try { o = JSON.parse(localStorage.getItem('bkOffice') || '{}'); } catch (e) {} return {
    hrs: Array.isArray(o.hrs) && o.hrs.length ? o.hrs : ['Laudes', 'Vespera', 'Completorium'],
    rite: o.rite || (lsGet('officeRite') === '1954' ? '1954' : '1909'), book: o.book || 'choir', ch: o.ch === '0' ? '0' : '1',
    psl: o.psl === 'en' ? 'en' : 'la', rdl: o.rdl === 'en' ? 'en' : 'la', psn: o.psn === 'all' ? 'all' : 'first'}; })();
  function oSave() { lsSet('bkOffice', JSON.stringify(O)); }

  function el(tag, a, kids) {
    var n = document.createElement(tag);
    Object.keys(a || {}).forEach(function (k) {
      var v = a[k]; if (v == null || v === false) return;
      if (k === 'text') n.textContent = v; else if (k.slice(0, 2) === 'on') n.addEventListener(k.slice(2), v); else n.setAttribute(k, v === true ? '' : v);
    });
    (kids || []).forEach(function (c) { if (c != null) n.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return n;
  }
  function iso(d) { return A.iso(d); }
  function fromIso(v) { var p = String(v).split('-').map(Number); return new Date(p[0], p[1] - 1, p[2]); }
  function title(k) { var m = A.D.masses[k]; return m ? A.clean(m.title).replace(/^\d+ [A-Za-z.]+ — /, '') : k; }
  function english(k) { var m = A.D.masses[k]; return m ? (m.name_en || A.clean(m.en || '')) : ''; }

  // ---------------------------------------------------------------- what is chosen, read and kept
  function readPrefs() {
    try { var s = JSON.parse(localStorage.getItem('bkPrefs') || '{}'); ['ordo', 'tr', 'paper', 'view', 'ord', 'bind'].forEach(function (k) { if (s[k]) P[k] = s[k]; }); if (s.books) P.books = s.books; } catch (e) {}
    var h = decodeURIComponent((window.__bkHash || '').slice(1));
    if (!h) return;
    var bits = h.split('&'), key = bits.shift();
    if (key && A.D.masses[key]) P.k = key;
    bits.forEach(function (b) {
      var kv = b.split('='), v = kv[1] || '';
      if (kv[0] === 'd' && /^\d{4}-\d\d-\d\d$/.test(v)) P.d = fromIso(v);
      if (kv[0] === 'ordo' && /^(low|sung|solemn|conv)$/.test(v)) P.ordo = v;
      if (kv[0] === 'vot') P.vot = v === '1' ? '1' : '';
      if (kv[0] === 'tr' && /^(facing|below|none)$/.test(v)) P.tr = v;
      if (kv[0] === 'paper' && /^(a4|letter)$/.test(v)) P.paper = v;
      if (kv[0] === 'ord' && /^(all|none)$/.test(v)) P.ord = v;
      if (kv[0] === 'bind' && /^(sheets|side|side2|fold|foldbig)$/.test(v)) P.bind = v;
      if (kv[0] === 'bk') { P.books = {}; v.split('.').forEach(function (x) { if (/^(choir|priest|cong|read)$/.test(x)) P.books[x] = true; }); }
      if (kv[0] === 'x') P.x = v ? v.split('.') : [];
      if (kv[0] === 'view' && /^(choir|priest|cong|read|office|sheet)$/.test(v)) P.view = v;
      if (kv[0] === 'hw' && /^(1939|1959)$/.test(v)) P.hw = v;
    });
  }
  function save() {
    try { localStorage.setItem('bkPrefs', JSON.stringify({ordo: P.ordo, tr: P.tr, paper: P.paper, books: P.books, view: P.view, ord: P.ord, bind: P.bind})); } catch (e) {}
    try { history.replaceState(null, '', location.pathname + '#' + massHash() + '&bk=' + chosen().join('.') + '&tr=' + P.tr + '&paper=' + P.paper + '&ord=' + P.ord + '&bind=' + P.bind + '&view=' + P.view + (P.x ? '&x=' + P.x.join('.') : '')); } catch (e) {}
  }
  // every booklet is offered (Joseph, 3 Dec 2026: no ticks; each has its own Print button); the Readings only at a sung Mass
  function chosen() { return BOOKS.map(function (b) { return b[0]; }).filter(function (b) { return !(b === 'read' && P.ordo === 'low'); }); }
  // the Mass in the address the booklets read (js/app.js readHash), with the calendar of this browser
  function massHash() {
    var s = A.state(), bits = [st.key, 'd=' + iso(st.date), 'ordo=' + P.ordo];
    if (st.vot === '1') bits.push('vot=1');
    if (s.hwr && s.hwr !== '1939') bits.push('hw=' + s.hwr);
    return bits.join('&');
  }

  // ---------------------------------------------------------------- the day and its Masses
  // the Masses of the day (js/app.js massesOf: the Mass of the day and those the rubrics allow beside it), then the votive
  // Masses and the Masses for the dead when the day allows them (js/mrank.js: the panels "Votive Masses today" and "Masses
  // for the dead today" of the Mass page, 1939 and 1960)
  function massChoices(d) {
    var r = A.massesOf(d), out = {day: [], vot: [], req: [], missing: r.missing || [], win: r.win, lack: r.lack};
    r.alts.forEach(function (m, i) { out.day.push({v: m.key, label: (m.label ? m.label.replace(/^Conventual Mass: /, '') + ': ' : (i ? 'Or: ' : '')) + title(m.key)}); });
    if (!r.alts.length && r.win) out.day.push({v: r.win, label: title(r.win)});
    var day = r.day || {}, v = day.votive || {}, q = day.requiem || {};
    var ok = function (x) { return !!(x && x.ok); };
    if (ok(v.privata) || ok(v.fourth) || ok(v.cantata)) {
      var sec = (A.D.sections.filter(function (x) { return x.id === 'votivae'; })[0] || {items: []});
      sec.items.filter(function (k) { return A.D.masses[k] && !/^C114|^S1102/.test(k); }).forEach(function (k) { out.vot.push({v: k, label: title(k)}); });
      ['S1002'].concat(Object.keys(A.D.masses).filter(function (k) { return A.D.masses[k].vot; })).forEach(function (k) { if (A.D.masses[k]) out.vot.push({v: 'vot:' + k, label: title(k) + ' (votive form)'}); });
    }
    var rq = [];
    if (ok(q.funeral) || ok(q.funeralPriv) || ok(q.second)) rq.push(['C114o', 'Funeral Mass; the day of death']);
    if (ok(q.third)) { rq.push(['C114t', 'The 3rd, 7th and 30th day']); rq.push(['C114a', 'Anniversary, for one']); rq.push(['C114a2', 'Anniversary, for several']); }
    if (ok(q.dailyLow) || ok(q.dailySung) || ok(q.weekly) || ok(q.daily)) rq.push(['C114s', 'Daily Mass for the dead']);
    rq.forEach(function (x) { if (A.D.masses[x[0]] && !out.day.some(function (o) { return o.v === x[0]; })) out.req.push({v: x[0], label: x[1] + ' — ' + title(x[0])}); });
    return out;
  }
  // set the app's state to the chosen Mass on the chosen day (js/app.js showMass; drawMass does nothing on this page)
  function setMass(d, k, vot) {
    st.date = new Date(d.getTime()); st.seasonDate = null;
    if (!k || !A.D.masses[k]) { var c = massChoices(d); k = c.win; vot = ''; }
    if (!k) { st.key = ''; st.parts = null; return; }
    if (st.key !== k) { st.o2 = ''; st.o3 = ''; st.kyp = {}; }
    st.key = k; st.vot = vot ? '1' : ''; st.short = '';
    st.ordo = P.ordo; st.asp = '';
    A.showMass(k);
    if (!st.date) st.date = new Date(d.getTime());
  }

  // ---------------------------------------------------------------- drawing
  var ui = {};
  function seg(list, cur, onPick, label) {
    var s = el('div', {class: 'bld-seg', role: 'radiogroup', 'aria-label': label});
    list.forEach(function (x) {
      s.appendChild(el('button', {type: 'button', role: 'radio', 'aria-checked': x[0] === cur ? 'true' : 'false', 'data-v': x[0], text: x[1], onclick: function () {
        Array.prototype.forEach.call(s.children, function (b) { b.setAttribute('aria-checked', b === this ? 'true' : 'false'); }, this);
        onPick(x[0]);
      }}));
    });
    return s;
  }
  function sec(h, kids, sub) { return el('section', {class: 'bld-sec'}, [el('h2', {}, [h, sub ? el('small', {text: sub}) : null])].concat(kids)); }
  var NARROW = !!(window.matchMedia && matchMedia('(max-width: 760px)').matches);
  function only(m, n) { n.setAttribute('data-m', m); return n; }   // shown only on the Mass (mass) or the Breviary (office) side
  function setMode(m) {
    P.mode = m; lsSet('bkMode', m); box.setAttribute('data-mode', m);
    if (ui.modeSeg) Array.prototype.forEach.call(ui.modeSeg.children, function (b) { b.setAttribute('aria-checked', b.getAttribute('data-v') === m ? 'true' : 'false'); });
  }
  function officeSec() {
    var chips = el('div', {class: 'bld-ohrs', role: 'group', 'aria-label': 'Hours'});
    OHRS.forEach(function (h) {
      chips.appendChild(el('button', {type: 'button', class: 'bld-ohr', 'aria-pressed': O.hrs.indexOf(h[0]) >= 0 ? 'true' : 'false', text: h[1], onclick: function () {
        var i = O.hrs.indexOf(h[0]); if (i >= 0) { if (O.hrs.length > 1) O.hrs.splice(i, 1); } else O.hrs.push(h[0]);
        O.hrs = OHRS.map(function (x) { return x[0]; }).filter(function (x) { return O.hrs.indexOf(x) >= 0; });
        Array.prototype.forEach.call(chips.children, function (b, k) { b.setAttribute('aria-pressed', O.hrs.indexOf(OHRS[k][0]) >= 0 ? 'true' : 'false'); });
        oChanged(); }}));
    });
    var row = function (label, s) { return el('div', {class: 'bld-orow'}, [el('span', {class: 'bld-olab', text: label}), s]); };
    var pb = el('button', {type: 'button', class: 'bld-pbtn', text: 'Print / PDF', onclick: function () { printBook('office'); }});
    var nm = el('button', {type: 'button', class: 'bld-bkname', 'data-b': 'office', title: 'Show it in the preview', onclick: function () { P.view = 'office'; refresh(true); }},
      [el('b', {text: 'Office Booklet'}), el('span', {text: 'The Hours you choose of this day, laid out to pray from'})]);
    ui.oPb = pb;
    return sec('Office Booklet', [
      el('div', {class: 'bld-bk bld-obk'}, [el('span', {class: 't'}, [nm, el('span', {class: 'bld-fit', 'data-b': 'office'})]), pb]),
      chips,
      row('For', seg([['choir', 'The choir'], ['cong', 'The people'], ['priest', 'The officiant']], O.book, function (v) { O.book = v; oChanged(); }, 'For')),
      row('Chant', seg([['1', 'With the notes'], ['0', 'Words only']], O.ch, function (v) { O.ch = v; oChanged(); }, 'Chant')),
      row('Psalms', seg([['la', 'Latin'], ['en', 'English']], O.psl, function (v) { O.psl = v; oChanged(); }, 'Psalms')),
      row('Psalm notes', seg([['first', 'First verse'], ['all', 'Every verse']], O.psn, function (v) { O.psn = v; oChanged(); }, 'Psalm notes')),
      row('Lessons', seg([['la', 'Latin'], ['en', 'English']], O.rdl, function (v) { O.rdl = v; oChanged(); }, 'Lessons')),
      row('Breviary', seg([['1909', '1909'], ['1954', '1954']], O.rite, function (v) { O.rite = v; oChanged(); }, 'Breviary'))
    ]);
  }
  function oChanged() { oSave(); refresh(true); }
  function draw() {
    box.innerHTML = '';
    var side = el('div', {class: 'bld-side'}), main = el('div', {class: 'bld-main'});
    // a phone (Joseph, 12 Dec 2026: "The booklet making view really sucks on phone"): the day, the form of Mass and the
    // booklets with their print buttons first; paper and printing; the rest folded away under "More choices"; the
    // preview only when asked for (it was a page of 5,000 pixels under the choices, laid out for nothing)
    var more = NARROW ? el('details', {class: 'bld-more'}, [el('summary', {text: 'More choices'}, [el('small', {text: 'layout, English, Ordinary, design, rubrics, Canon'})])]) : null;
    var put = function (n, extra) { (more && extra ? more : side).appendChild(n); };
    side.appendChild(el('h1', {text: 'Booklets'}));
    side.appendChild(el('p', {class: 'bld-lead', text: 'Choose the day and the booklets: they are laid out as printed pages, ready to print or to save as a PDF.'}));
    ui.modeSeg = seg([['mass', 'Mass'], ['office', 'Breviary']], P.mode, function (v) { setMode(v); refresh(true); }, 'Mass or Breviary');
    ui.modeSeg.classList.add('bld-mode');
    side.appendChild(ui.modeSeg);
    // the day
    ui.date = el('input', {type: 'date', class: 'bld-date', 'aria-label': 'Date', onchange: function (e) { if (e.target.value) pickDay(fromIso(e.target.value)); }});
    var dayRow = el('div', {class: 'bld-day'}, [
      el('button', {type: 'button', class: 'bld-step', 'aria-label': 'Previous day', text: '‹', onclick: function () { pickDay(A.addDays(st.date, -1)); }}),
      ui.date,
      el('button', {type: 'button', class: 'bld-step', 'aria-label': 'Next day', text: '›', onclick: function () { pickDay(A.addDays(st.date, 1)); }}),
      el('button', {type: 'button', class: 'bld-today', text: 'Today', onclick: function () { var t = new Date(); t.setHours(0, 0, 0, 0); pickDay(t); }})]);
    ui.dayline = el('p', {class: 'bld-dayline'});
    ui.sel = el('select', {class: 'bld-sel', 'aria-label': 'Mass', onchange: function (e) {
      var v = e.target.value; if (!v) return;
      var vot = /^vot:/.test(v); P.x = null;
      setMass(P.dWanted || P.d, vot ? v.slice(4) : v, vot); refresh();
    }});
    ui.note = el('p', {class: 'bld-note', hidden: true});
    side.appendChild(sec('The day', [dayRow, ui.dayline, only('mass', ui.sel), only('mass', ui.note)]));
    // the form of Mass
    ui.form = seg(FORMS, P.ordo, function (v) { P.ordo = v; st.ordo = v; P.x = null; refresh(); }, 'Form of Mass');
    side.appendChild(only('mass', sec('Form of Mass', [ui.form])));
    // Holy Week's rite (shown on the days of Holy Week when the 1959 rite is chosen; refresh)
    ui.hwBox = el('div');
    ui.hwSec = sec('Holy Week rite', [ui.hwBox], 'as on the Holy Week page');
    ui.hwSec.hidden = true;
    side.appendChild(only('mass', ui.hwSec));
    // the day's special rites
    ui.xbox = el('div', {class: 'bld-x'});
    side.appendChild(only('mass', sec('Also on this day', [ui.xbox], 'in the booklets unless unticked')));
    // the booklets, each with its print button
    ui.books = el('div', {class: 'bld-books'});
    BOOKS.forEach(function (b) {
      var cb = el('input', {type: 'checkbox', 'data-b': b[0], hidden: ''});   // kept for the code below; not shown
      var pb = el('button', {type: 'button', class: 'bld-pbtn', 'data-b': b[0], text: 'Print / PDF', onclick: function () { printBook(b[0]); }});
      var nm = el('button', {type: 'button', class: 'bld-bkname', 'data-b': b[0], title: 'Show it in the preview', onclick: function () { P.view = b[0]; refresh(true); }}, [el('b', {text: b[1]}), el('span', {text: b[2]})]);
      ui.books.appendChild(el('div', {class: 'bld-bk'}, [cb, el('span', {class: 't'}, [nm, el('span', {class: 'bld-fit', 'data-b': b[0]})]), pb]));
    });
    ui.books.appendChild(el('div', {class: 'bld-bk'}, [el('span', {class: 't'}, [el('span', {class: 'bld-bkname bld-bkname-x'}, [el('b', {text: 'Propers Sheet'}),
      el('span', {text: 'The day’s propers in English, or with the Latin beside: on its own page'})])]),
      el('button', {type: 'button', class: 'bld-pbtn', text: 'Open ›', onclick: function () {
        if (!st.key) return;
        location.href = 'propers.html#' + iso(st.date) + '&m=' + encodeURIComponent(st.key);
      }})]));
    // all of them at once (Joseph, 4 Dec 2026: "Print all four"): one after another, each in the browser's print window
    ui.printAll = el('button', {type: 'button', class: 'bld-pall', text: 'Print all', onclick: function () { printAll(); }});
    ui.pallNote = el('p', {class: 'bld-pnote', hidden: ''});
    side.appendChild(only('mass', sec('Booklets', [ui.books, ui.printAll, ui.pallNote])));
    side.appendChild(only('office', officeSec()));
    put(only('mass', sec('English in the People’s Booklet', [seg(TRS, P.tr, function (v) { P.tr = v; refresh(true); }, 'English')], 'facing the Latin, below it, or none')), true);
    put(sec('Layout', [seg(LAYS, P.lay, function (v) { P.lay = v; lsSet('bkLay', v); refresh(true); }, 'Layout')], 'big notes and type on A4; a pocket book on half pages; or the compact two-column pages'), true);
    side.appendChild(sec('Paper', [seg(PAPERS, P.paper, function (v) { P.paper = v; refresh(true); }, 'Paper')]));
    put(only('mass', sec('Ordinary', [seg(ORDS, P.ord, function (v) { P.ord = v; refresh(true); }, 'Ordinary')], 'the Kyrie, Gloria, Credo, Sanctus, Agnus Dei and the Order of Mass, or the day\u2019s propers alone')), true);
    ui.bindNote = el('p', {class: 'bld-note', text: BIND_NOTE[P.bind]});
    side.appendChild(sec('Printing', [(function (g) { g.classList.add('bld-seg-grid'); return g; })(seg(BINDS, P.bind, function (v) { P.bind = v; ui.bindNote.textContent = BIND_NOTE[v]; refresh(true); }, 'Printing')), ui.bindNote]));
    put(sec('Design', [(function (g) { g.classList.add('bld-seg-grid'); return g; })(seg(DESIGNS, P.style, function (v) { P.style = v; lsSet('bkStyle', v); refresh(true); }, 'Design'))], 'Disegno: prints and drawings of the masters'), true);
    put(sec('Rubrics', [seg(RUBS, P.rub, function (v) { P.rub = v; lsSet('bkRub', v); refresh(true); }, 'Rubrics')], 'for the priest: brief directions, or the Ritus servandus in full'), true);
    put(only('mass', sec('Canon', [seg(CANONS, P.canon, function (v) { P.canon = v; lsSet('bkCanon', v); refresh(true); }, 'Canon')], 'with its rubrics in the book, or in the illuminated border')), true);
    if (more) side.appendChild(more);
    if (NARROW) side.appendChild(el('button', {type: 'button', class: 'bld-pvbtn', text: 'Preview the pages', onclick: function () {
      var on = !box.classList.contains('bld-pv-on'); box.classList.toggle('bld-pv-on', on); this.textContent = on ? 'Hide the preview' : 'Preview the pages';
      if (on) { shown = ''; refresh(true); setTimeout(function () { main.scrollIntoView({behavior: 'smooth'}); }, 50); }
    }}));
    // the preview
    // the row: the tabs (role tablist: tabs only), then the page count, the full page and the print button beside them
    tabsEl = el('div', {class: 'bld-tl', role: 'tablist', 'aria-label': 'Booklet to preview', onkeydown: tabKey});
    statusEl = el('span', {class: 'bld-status', 'aria-live': 'polite'});
    printMain = el('button', {type: 'button', class: 'bld-pbtn', text: 'Print / Save as PDF', onclick: function () { printBook(P.view); }});
    openA = el('a', {class: 'bld-open', target: '_blank', rel: 'noopener', text: 'Open full page ›'});
    frame = el('iframe', {title: 'Preview of the booklet', loading: 'eager'});
    wait = el('div', {class: 'bld-wait', hidden: true}, [el('span', {text: 'Laying out the pages…'})]);
    main.appendChild(el('h2', {class: 'bld-ph', text: 'Preview'}));
    // (no second print button nor 'Open full page' by the preview: each booklet's own button prints it; Joseph, 12 Dec 2026: "too many buttons")
    main.appendChild(el('div', {class: 'bld-tabs-wrap'}, [el('div', {class: 'bld-tabs'}, [tabsEl, el('span', {class: 'bld-br'}), statusEl])]));
    main.appendChild(el('div', {class: 'bld-frame', id: 'bld-panel', role: 'tabpanel'}, [frame, wait]));
    box.appendChild(side); box.appendChild(main);
  }

  // the tabs from the keyboard: arrows (and Home, End) move to the next booklet and show it
  function tabKey(e) {
    var t = Array.prototype.slice.call(tabsEl.querySelectorAll('[role=tab]')), i = t.indexOf(document.activeElement);
    if (i < 0) return;
    var j = {ArrowRight: i + 1, ArrowDown: i + 1, ArrowLeft: i - 1, ArrowUp: i - 1, Home: 0, End: t.length - 1}[e.key];
    if (j === undefined) return;
    e.preventDefault();
    j = (j + t.length) % t.length;
    P.view = t[j].getAttribute('data-b'); t[j].focus(); refresh(true);
  }

  // the day line, the Masses, the rites, the booklets, then the preview
  // the day's files (Holy Week, the ashes, the readings) come first when the day needs them (js/app.js needFor)
  function refresh(keepX) {
    refresh0(keepX);
    var need = A.needFor ? A.needFor(st.key, P.d) : [];
    if (need.length) A.ensureData(st.key, P.d).then(function () { refresh0(true); });
  }
  function refresh0(keepX) {
    var d = P.dWanted || st.date || P.d;   // the day chosen (a Mass picked that is not said on it is printed for its own day)
    P.d = d; ui.date.value = iso(d);
    // Holy Week's rite: 1959 only where the Holy Week page has it chosen (or the address asks for it)
    var hwOn = !!(st.key && HWKEY.test(st.key)) && (hwStored() === '1959' || P.hw === '1959');
    st.hwr = hwOn ? (P.hw || hwStored() || '1939') : '1939';
    ui.hwSec.hidden = !hwOn; ui.hwBox.innerHTML = '';
    if (hwOn) ui.hwBox.appendChild(seg(HWRITES, st.hwr, function (v) { P.hw = v; P.x = null; refresh(); }, 'Holy Week rite'));
    // the Masses of the day
    var c = massChoices(d);
    ui.sel.innerHTML = '';
    var grp = function (label, list) {
      if (!list.length) return;
      var g = el('optgroup', {label: label});
      list.forEach(function (o) { g.appendChild(el('option', {value: o.v, text: o.label})); });
      ui.sel.appendChild(g);
    };
    grp('Of the day', c.day); grp('Votive Masses allowed today', c.vot); grp('Masses for the dead allowed today', c.req);
    if (!ui.sel.options.length) ui.sel.appendChild(el('option', {value: '', text: 'No Mass on this site for this day yet'}));
    var cur = st.vot === '1' ? 'vot:' + st.key : st.key;
    if (st.key && !ui.sel.querySelector('option[value="' + cur + '"]')) ui.sel.appendChild(el('option', {value: cur, text: title(st.key)}));
    ui.sel.value = cur || '';
    var col = st.key ? A.massColor(st.key, st.date) : '';
    ui.dayline.innerHTML = '';
    ui.dayline.appendChild(el('span', {}, [col ? el('span', {class: 'bld-dot', style: 'background:' + (COL[col] || '#fff')}) : null, DAYS[d.getDay()] + ', ' + d.getDate() + ' ' + MONTHS[d.getMonth()] + ' ' + d.getFullYear()]));
    if (st.key) ui.dayline.appendChild(el('b', {text: title(st.key)}));
    if (st.key && english(st.key) && english(st.key) !== title(st.key)) ui.dayline.appendChild(el('span', {text: english(st.key)}));
    // a Mass printed for another day (a Mass picked that is not said on this day)
    ui.note.hidden = true;
    if (st.key && st.date && iso(st.date) !== iso(d)) { ui.note.hidden = false; ui.note.textContent = 'This Mass is not said on the day chosen: it is printed for ' + DAYS[st.date.getDay()] + ', ' + st.date.getDate() + ' ' + MONTHS[st.date.getMonth()] + ' ' + st.date.getFullYear() + ', its next day.'; }
    if (c.lack && !st.key) { ui.note.hidden = false; ui.note.textContent = 'The Mass of this day (' + A.clean(c.lack.title || c.lack.key || '') + ') is in the Missal but not yet on this site.'; }
    // the form: no Readings booklet at a Low Mass (nothing is sung)
    // the day's special rites
    var X = st.key ? XF(A) : [];
    if (!keepX || !P.x) P.x = null;
    ui.xbox.innerHTML = '';
    if (!X.length) ui.xbox.appendChild(el('p', {class: 'bld-none', text: 'Nothing else on this day.'}));
    X.forEach(function (x) {
      var on = P.x ? P.x.indexOf(x.id) >= 0 : x.on;
      ui.xbox.appendChild(el('label', {class: 'bld-chk'}, [
        el('input', {type: 'checkbox', checked: on, 'data-x': x.id, onchange: function () {
          P.x = Array.prototype.filter.call(ui.xbox.querySelectorAll('input'), function (i) { return i.checked; }).map(function (i) { return i.getAttribute('data-x'); });
          refresh(true);
        }}),
        el('span', {class: 't'}, [el('b', {text: x.la}), el('span', {text: x.en}), x.src ? el('i', {text: x.src}) : null])]));
    });
    ui.X = X;
    // the booklets
    Array.prototype.forEach.call(ui.books.querySelectorAll('input[data-b]'), function (cb) {
      var b = cb.getAttribute('data-b'), low = b === 'read' && P.ordo === 'low';
      cb.checked = !low; cb.disabled = low;
      var pb = ui.books.querySelector('button.bld-pbtn[data-b="' + b + '"]'); pb.disabled = low || !st.key;
      cb.closest('.bld-bk').querySelector('.t .bld-bkname span').textContent = low ? 'Nothing is sung at a Low Mass: choose a sung form for the chanted readings' : BOOKS.filter(function (x) { return x[0] === b; })[0][2];
    });
    var ch = chosen();
    if (P.mode === 'office') P.view = 'office'; else if (ch.indexOf(P.view) < 0) P.view = ch[0] || '';
    if (ui.oPb) ui.oPb.disabled = !st.key;
    var hadFocus = tabsEl.contains(document.activeElement);
    tabsEl.innerHTML = '';
    (P.mode === 'office' ? ['office'] : ch).forEach(function (b) {
      var on = b === P.view;
      tabsEl.appendChild(el('button', {type: 'button', role: 'tab', id: 'bld-tab-' + b, class: 'bld-tab', 'aria-selected': on ? 'true' : 'false', 'aria-controls': 'bld-panel', tabindex: on ? '0' : '-1', 'data-b': b, text: b === 'office' ? 'Office' : BOOKS.filter(function (x) { return x[0] === b; })[0][1], onclick: function () { P.view = b; refresh(true); }}));
    });
    var panel = document.getElementById('bld-panel');
    if (P.view) panel.setAttribute('aria-labelledby', 'bld-tab-' + P.view); else panel.removeAttribute('aria-labelledby');
    if (hadFocus && P.view) document.getElementById('bld-tab-' + P.view).focus();
    printMain.disabled = !P.view || !st.key;
    save();
    load();
  }
  function xParam() { return (P.x ? P.x : ui.X.filter(function (x) { return x.on; }).map(function (x) { return x.id; })).join(','); }
  function bookUrl(b, mode) {
    // the Propers Sheet: printed folded (two of its small pages to each side of the paper), shown in the preview page by page
    if (b === 'sheet') return 'booklet.html?b=sheet' + (mode === 'embed' ? '&embed=1' : mode === 'check' ? '&embed=1&chk=1' : mode === 'print' ? '&print=1' : '') +
      '&sl=' + P.sl + '&tr=facing&paper=' + P.paper + '&bind=' + (mode === 'print' ? 'fold' : 'sheets') + '#' + massHash();
    if (b === 'office') return 'booklet.html?b=' + O.book + (mode === 'embed' ? '&embed=1' : mode === 'check' ? '&embed=1&chk=1' : mode === 'print' ? '&print=1' : '') +
      '&mass=0&office=' + O.rite + '&oh=' + O.hrs.join(',') + '|' + (O.ch === '0' ? '&och=0' : '') + (O.psl === 'en' ? '&psl=en' : '') + (O.rdl === 'en' ? '&rdl=en' : '') +
      (O.psn === 'all' ? '&psn=all' : '') + '&tr=' + P.tr + '&paper=' + P.paper + '&bind=' + P.bind + '&style=' + P.style + '&rub=' + P.rub + (P.lay !== 'big' ? '&lay=' + P.lay : '') + '#' + massHash();
    // check: the hidden frame that only counts the pages (js/booklet.js CHECK: laid out the same, without the pictures)
    return 'booklet.html?b=' + b + (mode === 'embed' ? '&embed=1' : mode === 'check' ? '&embed=1&chk=1' : mode === 'print' ? '&print=1' : '') + '&tr=' + P.tr + '&paper=' + P.paper + '&ord=' + P.ord + '&bind=' + P.bind + '&style=' + P.style + '&canon=' + P.canon + '&rub=' + P.rub + (P.lay !== 'big' ? '&lay=' + P.lay : '') + '&x=' + encodeURIComponent(xParam()) + '#' + massHash();
  }
  var shown = '', ready = false, timer = null, pvDone = true, shownAt = 0, stallT = null;
  // the preview first, then the other booklets one at a time in the hidden frame (speed-qol I, 5 Dec 2026: Joseph, "make
  // sure that when you go to the booklets page they start generating immediately and the loading wheel and checkmarks work
  // properly"). Both frames share the page's thread, so two at once only slowed each other and froze a phone the longer.
  // A preview that has not answered in 20 s (its frame slowed, or out of sight) no longer holds the others back.
  var STALL = 20000;
  function load() {
    if (!P.view || !st.key) {
      frame.removeAttribute('src'); frame.hidden = true; wait.hidden = false;
      wait.firstChild.textContent = !st.key ? 'No Mass to print for this day.' : 'Choose a booklet.';
      statusEl.textContent = ''; openA.hidden = true; shown = ''; pvDone = true;
      FIT = {}; stopChecker();
      Array.prototype.forEach.call(ui.books.querySelectorAll('.bld-fit'), function (sp) { sp.textContent = ''; sp.className = 'bld-fit'; });
      return;
    }
    var url = bookUrl(P.view, 'embed');
    openA.hidden = false; openA.href = bookUrl(P.view, '');
    ui.printAll.textContent = 'Print all ' + ({2: 'two', 3: 'three', 4: 'four'}[chosen().length] || '');
    ui.printAll.disabled = !st.key;
    if (url === shown) return;
    pvDone = false; shownAt = Date.now();
    checkReset();
    clearTimeout(timer);
    timer = setTimeout(function () {
      if (NARROW && !box.classList.contains('bld-pv-on')) { shown = ''; statusEl.textContent = ''; return; }   // (a phone: no preview until asked)
      shown = url; ready = false; frame.hidden = false; shownAt = Date.now();
      wait.hidden = false; wait.firstChild.textContent = 'Laying out the pages…';
      statusEl.textContent = 'Laying out…';
      // a preview out of sight (below the choices on a phone) is laid out in a frame of no height, shown at its height when
      // ready: Safari slows to one a second the timers of a frame that is out of sight, and a booklet's chant is drawn a
      // timer at a time, so that its pages took minutes; a frame of no size is not slowed (the box keeps its place meanwhile)
      var r = frame.parentNode.getBoundingClientRect();
      frame.classList.toggle('bld-lay0', r.top > (window.innerHeight || document.documentElement.clientHeight) || r.bottom < 0);
      frame.src = url;
      clearTimeout(stallT); stallT = setTimeout(checkNext, STALL + 100);
    }, 250);
  }
  // the address a frame was opened at, as the frame itself reads it (js/booklet.js tell: o.src), to know its messages
  function same(src, url) {
    var a = document.createElement('a'); a.href = url;
    try { return decodeURIComponent(src) === decodeURIComponent(a.href); } catch (e) { return src === a.href; }
  }
  // the preview tells its height and when it is ready (js/booklet.js tell)
  window.addEventListener('message', function (e) {
    if (e.origin !== location.origin || !e.data || !e.data.opBooklet || e.source !== frame.contentWindow) return;
    var o = e.data;
    if (o.src && !same(o.src, shown)) return;   // from the booklet the frame showed before
    if (o.h && !frame.classList.contains('bld-lay0')) frame.style.height = Math.max(420, o.h + 4) + 'px';
    if (o.ready) {
      ready = true; pvDone = true; wait.hidden = true;
      if (frame.classList.contains('bld-lay0')) { frame.style.height = Math.max(420, o.h + 4) + 'px'; frame.classList.remove('bld-lay0'); }
      statusEl.textContent = o.none ? 'Not available' : o.pages + ' pages' + (o.over && o.over.length ? ' · check p. ' + o.over.join(', ') : '');
      fitShow(o.bk || P.view, o, shown); checkNext();
    }
    if (o.error) {
      pvDone = true; frame.classList.remove('bld-lay0');
      wait.hidden = false; wait.firstChild.textContent = 'This booklet could not be laid out: ' + o.error; statusEl.textContent = '';
      fitShow(o.bk || P.view, {none: true}, shown); checkNext();
    }
  });
  // ---- each booklet's pages and whether every page fits (Joseph, 4 Dec 2026: "Booklet builder summary"): the booklet in
  // the preview tells its own; the others are laid out one after another in a hidden frame
  // the results are kept by the booklet's address: changing the booklet in the preview does not lay the others out again
  var checker = null, checkQ = [], checking = '', checkUrl = '', checkKey = '', FIT = {}, FITU = {}, checkT = null;
  // key: the address (embed) of the booklet the result is for; a result for other choices than those now made is only kept
  function fitShow(b, o, key) {
    if (key) {
      if (o && !o.checking) FITU[key] = o;
      if (!st.key || key !== bookUrl(b, 'embed')) return;
    }
    FIT[b] = o;
    var sp = ui.books.querySelector('.bld-fit[data-b="' + b + '"]'); if (!sp) return;
    if (!o) { sp.textContent = ''; sp.className = 'bld-fit'; return; }
    if (o.checking) { sp.textContent = 'checking the pages…'; sp.className = 'bld-fit wait'; return; }
    if (o.none) { sp.textContent = 'not available'; sp.className = 'bld-fit'; return; }
    if (o.late) { sp.textContent = 'open it to check its pages'; sp.className = 'bld-fit'; return; }
    var bad = o.over && o.over.length;
    sp.textContent = o.pages + ' pages' + (bad ? ' · check p. ' + o.over.join(', ') : ' · every page fits');
    sp.className = 'bld-fit ' + (bad ? 'bad' : 'ok');
  }
  function stopChecker() { if (checker) { checker.remove(); checker = null; } checking = ''; checkUrl = ''; checkKey = ''; clearTimeout(checkT); }
  function checkReset() {
    FIT = {}; checkQ = [];
    // a phone: no checking of the other booklets' pages (each laid out whole in a hidden frame: the phone slowed, and the
    // lines "checking the pages…" never ended; Joseph's recording, 12 Dec 2026)
    if (NARROW) { stopChecker(); Array.prototype.forEach.call(ui.books.querySelectorAll('.bld-fit'), function (sp) { sp.textContent = ''; sp.className = 'bld-fit'; }); return; }
    chosen().forEach(function (b) { var known = st.key && FITU[bookUrl(b, 'embed')]; fitShow(b, known || {checking: true}); });
    // a booklet being checked whose address is still wanted goes on, unless it is now the one shown: the preview lays it
    // out itself (no work done twice); else it stops
    if (checking && (checking === P.view || chosen().indexOf(checking) < 0 || !FIT[checking] || !FIT[checking].checking || checkUrl !== bookUrl(checking, 'check'))) stopChecker();
    setTimeout(checkNext, 400);
    Array.prototype.forEach.call(ui.books.querySelectorAll('.bld-fit'), function (sp) { if (chosen().indexOf(sp.getAttribute('data-b')) < 0) { sp.textContent = ''; sp.className = 'bld-fit'; } });
  }
  function checkNext() {
    if (checking || !st.key || NARROW) return;
    var stalled = !pvDone && Date.now() - shownAt >= STALL;
    if (!pvDone && !stalled) return;   // the preview first
    var todo = chosen().filter(function (x) { return !FIT[x] || FIT[x].checking; });
    // the booklet shown is checked here only when its preview does not answer
    var b = todo.filter(function (x) { return x !== P.view; })[0] || (stalled && todo.indexOf(P.view) >= 0 ? P.view : '');
    if (!b) { stopChecker(); return; }   // all known: the hidden frame and its pages are let go
    checking = b; checkUrl = bookUrl(b, 'check'); checkKey = bookUrl(b, 'embed');
    // the hidden frame has no height (booklet.css .bld-chk0): Safari does not slow the timers of a frame of no size, as it
    // does those of a frame out of sight (each line of chant is drawn on a timer: minutes for a booklet)
    if (!checker) { checker = el('iframe', {title: 'Laying out the other booklets', 'aria-hidden': 'true', tabindex: '-1', class: 'bld-checker bld-chk0'}); document.body.appendChild(checker); }
    checker.src = checkUrl;
    // a booklet that does not answer in four minutes is not waited for
    clearTimeout(checkT); checkT = setTimeout(function () { if (checking === b) { fitShow(b, {late: true}); checking = ''; checkUrl = ''; checkKey = ''; checkNext(); } }, 240000);
  }
  window.addEventListener('message', function (e) {
    if (!checker || e.origin !== location.origin || !e.data || !e.data.opBooklet || e.source !== checker.contentWindow) return;
    var o = e.data;
    if (!checking || (o.src && !same(o.src, checkUrl))) return;   // from a booklet the frame has left
    if (o.ready || o.error) { clearTimeout(checkT); fitShow(checking, o.error ? {none: true} : o, checkKey); checking = ''; checkUrl = ''; checkKey = ''; setTimeout(checkNext, 50); }
  });
  // all the booklets printed one after another (a computer); a phone prints each with its own button
  function printAll() {
    var list = chosen(); if (!list.length || !st.key) return;
    var coarse = window.matchMedia && matchMedia('(pointer: coarse)').matches;
    ui.pallNote.hidden = false;
    if (coarse) { ui.pallNote.textContent = 'On a phone or tablet, print each booklet with its own button: the browser prints one at a time.'; return; }
    var i = 0, pf = null;
    var next = function () {
      if (pf) { pf.remove(); pf = null; }
      if (i >= list.length) { ui.pallNote.textContent = 'All ' + list.length + ' booklets sent to the printer.'; ui.printAll.disabled = false; return; }
      var b = list[i++];
      ui.pallNote.textContent = 'Preparing ' + BOOKS.filter(function (x) { return x[0] === b; })[0][1] + ' (' + i + ' of ' + list.length + ')…';
      pf = el('iframe', {title: 'Printing', 'aria-hidden': 'true', tabindex: '-1', class: 'bld-checker'});
      document.body.appendChild(pf);
      pf.addEventListener('load', function () {
        try { pf.contentWindow.addEventListener('afterprint', function () { setTimeout(next, 300); }); } catch (e) { setTimeout(next, 1000); }
      });
      pf.src = bookUrl(b, 'print');
    };
    ui.printAll.disabled = true;
    next();
  }
  // print: the preview itself when it is this booklet and ready (a computer); else the booklet in a new tab, which prints
  // itself when its pages are laid out (phones print a frame badly)
  function printBook(b) {
    if (!b || !st.key) return;
    var coarse = window.matchMedia && matchMedia('(pointer: coarse)').matches;
    if (!coarse && b === P.view && ready && frame.contentWindow) { try { frame.contentWindow.focus(); frame.contentWindow.print(); return; } catch (e) {} }
    // a phone: in the same window (the app on the home screen opens a new window badly or not at all: Joseph's recording,
    // 12 Dec 2026); the booklet's page has the way back
    if (coarse) { location.href = bookUrl(b, 'print'); return; }
    window.open(bookUrl(b, 'print'), '_blank');
  }
  // a new day: its Mass; where the Mass of the day goes with its procession (1960, R. 313: "With the procession: the Mass of
  // the Rogations"), that Mass, the procession being in the booklets by default (not on a Sunday, whose own Mass is kept)
  function pickDay(d) {
    d.setHours(0, 0, 0, 0);
    P.d = d; P.dWanted = d; P.x = null; P.vot = '';
    var pm = massChoices(d).day.filter(function (o) { return /^With the procession/.test(o.label); })[0];
    setMass(d, pm && d.getDay() !== 0 ? pm.v : '', '');
    refresh();
  }

  function start(api, o) {
    A = api; XF = o.extras; st = A.state();
    box = document.getElementById('bld'); if (!box) return;
    box.hidden = false;
    document.title = 'Booklets — Dominican Rite';
    readPrefs();
    if (P.view === 'office') P.mode = 'office';
    draw();
    setMode(P.mode);
    var d = P.d || st.date || new Date(); d.setHours(0, 0, 0, 0);
    P.d = d; P.dWanted = d;
    if (P.k) { setMass(d, P.k, P.vot); refresh(true); } else pickDay(d);
  }
  window.OPBuilder = {start: start, refresh: function (k) { if (A) refresh0(k); }};
})();
