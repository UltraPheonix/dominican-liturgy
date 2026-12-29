/* Shared by the Mass and Office pages: how the English is shown.
   'tap'  : Latin only; tap a passage to show (or hide) its English   (default)
   'both' : Latin on top, its English under it (beside it on wide screens)
   'first': English on top, its Latin under it (Joseph, 22 Dec 2026: "Add an option to the entire website to have the english on top and the latin on the
            bottom. It should be latin only, latin on top, english on top, english"); the pages see it as 'both' turned round: body.en-both.en-first
   'en'   : English only where there is a translation */
try { if (localStorage.getItem('superTrad') === '1') document.documentElement.classList.add('trad'); } catch (e) {}   // "Super trad mode" (the end of the About page): v for u in the Latin
// ---- what the site remembers on this device, in one list (28 Dec 2026, Joseph: "One Coherent Settings Schema"): each choice, what it may be, and what stands
// when nothing was chosen. The pages ask here, so a word that is not in the list never reaches them, and a change is told to the page at once.
window.OPPref = (function () {
  var S = {
    enMode: [['tap', 'both', 'first', 'en'], 'tap'], readEn: [['0', '1'], '0'], officeReadEn: [['0', '1'], '0'], rubLang: [['', 'la'], ''],
    calendar: [['1939', '1960'], '1960'], role: [['', 'priest', 'choir', 'pews', 'friar'], ''], practiceOn: [['', '1'], ''], tools: [['', '1'], ''],
    textSize: [['', 'l', 'xl'], ''], anim: [['', 'off'], ''], chantRhythm: [['', '1862'], ''], chantLook: [['', 'old'], ''], chantSize: [['', 'l', 'xl'], ''], playBtns: [['0', '1'], '1']};
  function raw(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function get(k) { var v = raw(k), x = S[k]; return x ? (v !== null && x[0].indexOf(v) >= 0 ? v : x[1]) : v || ''; }
  function set(k, v) {
    try { if (v === '' || v == null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) {}
    document.dispatchEvent(new CustomEvent('oppref', {detail: {key: k, value: get(k)}}));
  }
  // what older visits left: practice mode was kept under the name that also holds the customs of a province (js/app.js, practice), so the one wiped out the other
  if (raw('practice') === '1') { set('practice', ''); set('practiceOn', '1'); }
  // a page brought back by Back is drawn again when the calendar, the language or the size was changed on another page in the meantime
  var DRAWN = ['enMode', 'calendar', 'textSize', 'chantRhythm', 'chantLook', 'chantSize', 'readEn'], sign = function () { return DRAWN.map(get).join('|'); }, was = sign();
  document.addEventListener('oppref', function () { was = sign(); });
  window.addEventListener('pageshow', function (e) { if (e.persisted && sign() !== was) location.reload(); });
  // the calendar in force, in the line of the day: a touch opens it in Settings (Today, the Mass, the Ordo)
  function calChip(cls) {
    var b = document.createElement('button'); b.type = 'button'; b.className = 'cal-b hide-print' + (cls ? ' ' + cls : '');
    b.set = function (v) { var t = (v === '1939' ? '1939' : '1960') + ' calendar'; if (b.textContent !== t) { b.textContent = t; b.setAttribute('aria-label', t + '. Change the calendar'); } }; b.set(get('calendar'));
    b.addEventListener('click', function (e) { e.stopPropagation(); if (window.OPSettings) OPSettings.open('calendar'); });
    return b;
  }
  // how much larger the notes are drawn than the printed size (Settings, Size of the notes); in practice mode at least a quarter larger. A staff is laid out for a
  // narrower column and shown over the whole of it, so it breaks its lines earlier and never goes past the edge
  function notes() { var k = {l: 1.25, xl: 1.5}[get('chantSize')] || 1; return document.body && document.body.classList.contains('practice') ? Math.max(k, 1.25) : k; }
  return {get: get, set: set, notes: notes, kept: function (k) { return raw(k) !== null; }, calChip: calChip};
})();
(function () {
  var KEY = 'enMode';
  // the propers page (index.html?p) opens in Latin and English; a choice made there lasts the visit and leaves the site's setting alone
  var PROP = /[?&]p\b/.test(location.search) && /(^|\/)(index\.html)?$/.test(location.pathname);
  // The prayers, the processions and the meditations keep a language of their own, as the chants, the rubrics and the rites do (js/pagelang.js): a choice there is
  // for that page, and the site's own (Settings, the Mass, the Office, Holy Week) is left alone. They open in both languages until the site's was chosen.
  var OWN = (/(prayers|processions|meditation)\.html$/.exec(location.pathname) || [])[1]; OWN = OWN && 'lang-' + OWN;
  function site() { return window.OPPref.get(KEY); }
  function own() { var m = null; try { m = /^(tap|both|first|en)@(tap|both|first|en)$/.exec(localStorage.getItem(OWN) || ''); } catch (e) {} return m && m[2] === site() ? m[1] : OPPref.kept(KEY) ? site() : 'both'; }
  function get() {
    if (OWN) return own();
    try {
      if (PROP) { var pv = sessionStorage.getItem('enModeP'); if (/^(tap|both|first|en)$/.test(pv || '')) return pv; var sv = localStorage.getItem(KEY); return sv === 'en' || sv === 'first' ? sv : 'both'; }
      var v = localStorage.getItem(KEY);
      if (v === 'both' || v === 'first' || v === 'en') return v;
    } catch (e) {}
    return 'tap';
  }
  function apply(m) {
    var b = document.body; if (!b) return;
    b.classList.remove('en-tap', 'en-both', 'en-only');
    b.classList.add(m === 'both' || m === 'first' ? 'en-both' : m === 'en' ? 'en-only' : 'en-tap');
    b.classList.toggle('en-first', m === 'first');
    // (the pages of prayers showed both languages to everyone; Latin alone there only for a reader who chose it)
    var set = ''; try { set = localStorage.getItem(KEY) || ''; } catch (e) {} b.classList.toggle('en-set', !!set || PROP || !!OWN);
    turn(m === 'first');
  }
  // English on top: a translation that stands under a chant (or under a proper read aloud) goes over it. Two texts side by side in one box are turned by the
  // style sheet alone (shell.css, "English on top"). Each moved line leaves a mark where it stood, and goes back to it when the choice changes.
  var UNDER = '.part > .tone-en, .asp-after > .tone-en, .part > .m-tr, .o-lines > .o-tr, .o-col > .o-tr, section > .em-en', watch = null, due = 0;
  function over(e) {
    if (e._was) return; var p = e.previousElementSibling, top = null;
    while (p) { if (p.matches('.chant, .said, .em-la')) top = p; else if (top || p.matches('h1, h2, h3, h4, .part-head, .tone-en, .m-tr, .o-tr, .r-cols, .o-lp')) break; p = p.previousElementSibling; }
    if (!top) return; e._was = document.createComment('en'); e.parentNode.insertBefore(e._was, e); e.classList.add('en-over'); e.parentNode.insertBefore(e, top);
  }
  function turnAll() { due = 0; Array.prototype.forEach.call(document.querySelectorAll(UNDER), over); }
  function turn(on) {
    if (on) {
      turnAll(); if (watch || !window.MutationObserver) return;
      watch = new MutationObserver(function () { if (!due) due = requestAnimationFrame(turnAll); }); watch.observe(document.body, {childList: true, subtree: true}); return;
    }
    if (watch) { watch.disconnect(); watch = null; }
    Array.prototype.forEach.call(document.querySelectorAll('.en-over'), function (e) { if (e._was && e._was.parentNode) e._was.parentNode.replaceChild(e, e._was); e._was = null; e.classList.remove('en-over'); });
  }
  window.OPLang = {
    get: get,
    set: function (m) {
      try { if (PROP) sessionStorage.setItem('enModeP', m); else if (OWN) localStorage.setItem(OWN, m + '@' + site()); else OPPref.set(KEY, m); } catch (e) {}
      apply(m);
      document.dispatchEvent(new CustomEvent('oplang', {detail: m}));
    },
    apply: function () { apply(get()); },
    // the four choices, named alike everywhere
    names: [['tap', 'Latin only'], ['both', 'Latin on top'], ['first', 'English on top'], ['en', 'English only']],
    hints: {tap: 'tap a line for its English', both: 'the English under it or beside it', first: 'the Latin under it or beside it', en: 'where there is a translation'},
    site: site,
    row: row, pill: pill
  };
  // the choice as a row of buttons, the site's own kind (.seg): opts [[value, name]]
  function row(opts, cur, label, onPick) {
    var d = document, w = d.createElement('div'), bs; w.className = 'seg pl-lang'; w.setAttribute('role', 'radiogroup'); w.setAttribute('aria-label', label);
    w.set = function (v) { cur = v; bs.forEach(function (b) { var on = b.getAttribute('data-v') === v; b.classList.toggle('on', on); b.setAttribute('aria-checked', on ? 'true' : 'false'); }); };
    bs = opts.map(function (o) { var b = d.createElement('button'); b.type = 'button'; b.setAttribute('role', 'radio'); b.setAttribute('data-v', o[0]); b.textContent = o[1]; b.addEventListener('click', function () { if (o[0] === cur) return; w.set(o[0]); onPick(o[0]); }); w.appendChild(b); return b; });
    w.set(cur); return w;
  }
  // the same choice as one pill with the present choice on it; it opens the four (25 Dec 2026: the row of four took a line of every cover)
  function pill(opts, cur, label, onPick) {
    var d = document, w = d.createElement('div'), b = d.createElement('button'), l = d.createElement('div'); w.className = 'who-m pl-pill hide-print';
    b.type = 'button'; b.className = 'who-pill'; b.setAttribute('aria-haspopup', 'true'); b.setAttribute('aria-expanded', 'false');
    b.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg><b></b><svg class="pl-v" width="10" height="7" viewBox="0 0 10 7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m1 1 4 4 4-4"/></svg>';
    l.className = 'who-list'; l.setAttribute('role', 'menu'); l.setAttribute('aria-label', label); l.hidden = true;
    function close() { l.hidden = true; b.setAttribute('aria-expanded', 'false'); }
    var os = opts.map(function (o) { var x = d.createElement('button'), t = d.createElement('b'); x.type = 'button'; x.setAttribute('role', 'menuitemradio'); x.setAttribute('data-v', o[0]); t.textContent = o[1]; x.appendChild(t);
      if (o[2]) { var h = d.createElement('small'); h.textContent = o[2]; x.appendChild(h); }
      x.addEventListener('click', function () { close(); b.focus(); if (o[0] === cur) return; w.set(o[0]); onPick(o[0]); }); l.appendChild(x); return x; });
    w.set = function (v) { cur = v; opts.forEach(function (o) { if (o[0] === v) { b.querySelector('b').textContent = o[1]; b.setAttribute('aria-label', label + ': ' + o[1]); } }); os.forEach(function (x) { x.setAttribute('aria-checked', String(x.getAttribute('data-v') === v)); }); };
    b.addEventListener('click', function () { var o = l.hidden; l.hidden = !o; b.setAttribute('aria-expanded', String(o)); l.style.left = l.style.right = ''; if (o && l.getBoundingClientRect().right > innerWidth - 12) { l.style.left = 'auto'; l.style.right = '0'; } });
    d.addEventListener('click', function (e) { if (!w.contains(e.target)) close(); });
    w.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !l.hidden) { close(); b.focus(); }
      if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return; e.preventDefault(); if (l.hidden) b.click();
      var i = os.indexOf(d.activeElement), n = os.length; os[i < 0 ? 0 : (i + (e.key === 'ArrowDown' ? 1 : n - 1)) % n].focus();
    });
    w.appendChild(b); w.appendChild(l); w.set(cur); return w;
  }
  // the EN switch at the top of the column: off = Latin, tap for English; on = Latin and English
  function wire() {
    apply(get());
    // the Prayers and the Processions had no choice of the language: the site's own, beside the title
    var h1 = document.querySelector('body.pr main h1');
    if (h1 && document.querySelector('.pr-pair') && !document.querySelector('.pr-hrow')) {
      var hr = document.createElement('div'), now = get();
      hr.className = 'pr-hrow'; h1.parentNode.insertBefore(hr, h1); hr.appendChild(h1);
      hr.appendChild(pill(window.OPLang.names.map(function (x) { return OPPref.kept(KEY) && x[0] === site() ? x.concat('as the whole site') : x; }), now, 'Language', function (v) { window.OPLang.set(v); }));
    }
    Array.prototype.forEach.call(document.querySelectorAll('.en-toggle'), function (t) {
      var mark = function () { var on = get() !== 'tap'; t.classList.toggle('on', on); t.setAttribute('aria-pressed', on); t.title = on ? 'Hide the English (tap a passage to show it)' : 'Show the English with the Latin'; };
      mark();
      t.addEventListener('click', function () { window.OPLang.set(get() === 'tap' ? 'both' : 'tap'); mark(); });
    });
  }
  if (document.readyState !== 'loading') wire(); else document.addEventListener('DOMContentLoaded', wire);

  // English on tap: the smallest passage that has a translation opens or closes
  var PAIR = '.o-lp, .o-pair, .r-cols, .m-pair, .o-sec, .o-resp, .en-set .pr-pair';
  document.addEventListener('click', function (e) {
    var rub = e.target.closest('.hw-r, .pr-rub');   // a rubric stands in English; a tap shows the Latin of the book under it
    if (rub) { if (!e.target.closest('a, button') && !String(window.getSelection())) rub.classList.toggle('show-la'); return; }
    if (!document.body.classList.contains('en-tap')) return;
    if (e.target.closest('a, button, summary, select, input, label, textarea, .no-tap')) return;
    var s = window.getSelection && String(window.getSelection());
    if (s) return;
    // a sung line of the Mass with its English under it (the choir's and the priest's dialogues and prayers): a tap on the chant or on
    // its English opens or closes it, as for every other line in Latin only (Joseph, 5 Dec 2026: "Go back to the English tap when it's
    // in Latin only mode"); a tap on a note while the player is open belongs to the player (js/play.js)
    var ten = e.target.closest('#mass .tone-en'), ch = !ten && e.target.closest('#mass .chant');
    if (ch && !(document.body.classList.contains('pl-open') && e.target.closest('.pn'))) {
      for (var nx = ch.nextElementSibling; nx && !nx.classList.contains('chant'); nx = nx.nextElementSibling) if (nx.classList.contains('tone-en')) { ten = nx; break; }
    }
    if (ten && ten.parentElement && ten.parentElement.matches('.part, .asp-after')) { ten.classList.toggle('show-en'); return; }
    var p = e.target.closest(PAIR);
    while (p && !p.querySelector('.o-en, .o-tr, .en-text, .m-tr, .pr-en')) p = p.parentElement && p.parentElement.closest(PAIR);
    if (!p) return;
    p.classList.toggle('show-en');
    // a sung exchange opens as one: the priest's line and the people's answer (js/app.js respLine) show their English together
    var on = p.classList.contains('show-en'), resp = p.classList.contains('o-resp');
    var mate = resp ? p.previousElementSibling : p.nextElementSibling;
    if (mate && (resp ? mate.classList.contains('o-line') : mate.classList.contains('o-resp'))) mate.classList.toggle('show-en', on);
  });

  // Report an error: the window is made here once for every page; it opens from the footer (tools/shell/build_shell.py), and from a small button of its own
  // only on a page without that footer (Emergency Rites)
  var MAIL = 'jcampion@friars.providence.edu';
  // what a mistake cannot be looked for without: the page as it stands, the calendar, the book of the Office or the form of the Mass, the language (28 Dec 2026).
  // Shown before it is sent, and nothing else of the device or its reader
  function context(t) {
    var P = window.OPPref, f = location.pathname.split('/').pop() || 'index.html', q = location.hash + location.search, C = [['Page', t], ['Address', location.href]];
    C.push(['Calendar', P.get('calendar') === '1939' ? '1939' : '1960']);
    if (f === 'office.html') {
      var m = /[?&#]rite=(\w+)/.exec(q), sel = document.getElementById('rite'), v = (sel && sel.value) || (m && m[1]) || localStorage.getItem('officeRite') || '1954';
      C.push(['Office', {'1909': 'Breviary of 1909', '1954': 'Breviary of 1954', '1962': 'Breviary of 1962', bmv: 'Little Office of Our Lady, 1924', bmv09: 'Little Office of Our Lady, 1909', dead: 'Office of the Dead, 1924', dead09: 'Office of the Dead, 1909'}[v] || v]);
    }
    var fm = /[?&#]ordo=(\w+)/.exec(q), F = {low: 'Low Mass', sung: 'Sung Mass', solemn: 'Solemn Mass', conv: 'Conventual Mass'};
    if (f === 'index.html' && fm && F[fm[1]]) C.push(['Form', F[fm[1]]]);
    var l = window.OPPageLang ? OPPageLang.get() : OPLang.get(); C.push(['Language', (OPLang.names.filter(function (x) { return x[0] === (l === 'la' ? 'tap' : l); })[0] || ['', l])[1]]);
    return C;
  }
  function report() {
    if (document.getElementById('reportBtn')) return;
    var b = document.createElement('button');
    b.type = 'button'; b.id = 'reportBtn'; b.className = 'report-btn hide-print'; b.textContent = 'Report an error';
    // hidden while the page is being scrolled, back when the reader stops (it covered the chant on phones)
    var rbT = null;
    window.addEventListener('scroll', function () {
      b.classList.add('rb-away'); clearTimeout(rbT);
      rbT = setTimeout(function () { b.classList.remove('rb-away'); }, 1500);
    }, {passive: true});
    var d = document.createElement('dialog');
    d.className = 'report-dlg'; d.setAttribute('aria-labelledby', 'reportTitle');
    d.innerHTML = '<h2 id="reportTitle" tabindex="-1" autofocus>Report an error</h2>' +
      '<p>If you find a mistake in the text, the chant, the rubrics or the calendar, or something that does not work, please write to</p>' +
      '<p class="report-mail"><a id="reportMail"></a></p>' +
      '<h3 class="report-h" id="reportWith">This goes with your email</h3><dl class="report-ctx" id="reportCtx" aria-labelledby="reportWith"></dl>' +
      '<div class="report-row"><a class="report-go" id="reportGo">Write an email</a><button type="button" id="reportCopy">Copy address</button><button type="button" id="reportClose">Close</button></div>';
    b.hidden = !!document.querySelector('.site-foot [data-do="report"]');
    document.body.appendChild(b); document.body.appendChild(d);
    var mail = d.querySelector('#reportMail'); mail.textContent = MAIL; mail.href = 'mailto:' + MAIL;
    b.addEventListener('click', function () {
      var h = document.querySelector('h1'), t = h ? h.children.length > 1 ? Array.prototype.map.call(h.children, function (x) { return x.textContent.trim(); }).filter(Boolean).join(' · ') : h.textContent : document.title;
      var C = context(t.trim()), dl = d.querySelector('#reportCtx'); dl.innerHTML = '';
      C.forEach(function (x) { var dt = document.createElement('dt'), dd = document.createElement('dd'); dt.textContent = x[0]; dd.textContent = x[1]; dl.appendChild(dt); dl.appendChild(dd); });
      d.querySelector('#reportGo').href = 'mailto:' + MAIL + '?subject=' + encodeURIComponent('Error on dominicanrite.com: ' + t.trim()) +
        '&body=' + encodeURIComponent('What is wrong:\n\n\n\n---\n' + C.map(function (x) { return x[0] + ': ' + x[1]; }).join('\n') + '\n');
      if (d.showModal) d.showModal(); else d.setAttribute('open', '');
    });
    d.querySelector('#reportClose').addEventListener('click', function () { d.close ? d.close() : d.removeAttribute('open'); });
    d.addEventListener('click', function (e) { if (e.target === d && d.close) d.close(); });
    d.querySelector('#reportCopy').addEventListener('click', function (e) {
      var c = e.target;
      if (navigator.clipboard) navigator.clipboard.writeText(MAIL).then(function () { c.textContent = 'Copied'; setTimeout(function () { c.textContent = 'Copy address'; }, 1500); });
    });
  }
  if (document.readyState !== 'loading') report(); else document.addEventListener('DOMContentLoaded', report);

  // Feedback, apart from "Report an error" (Joseph, 3 Dec 2026, 23:32: "Feedback is not an error, they should be different"): a small card at the bottom right,
  // easy to close; "Send feedback" opens the reader's email. Not in a booklet's preview or print, nor when printing
  // ---- what is new (Joseph, 4 Dec 2026: "a new feature pop up on people first open which explains all the new features"):
  // once for each release, on the first page opened; the feedback card waits for the next visit
  // the list is data/whatsnew.json, renewed every week with what was done that week (Joseph, 4 Dec 2026: "Every week this
  // should be updated with a summary of everything that was worked on that week"); its id says when it is new
  var newShown = false;
  function whatsNew() {
    if (/[?&](embed|print|autoprint)=1/.test(location.search) || window.self !== window.top) return;
    try { var seen = localStorage.getItem('seenNew') || ''; } catch (e) { return; }
    // the list is fetched each time (sw.js never keeps it), and shown when its id is one not seen
    fetch('data/whatsnew.json', {cache: 'no-store'}).then(function (r) { return r.ok ? r.json() : null; }).then(function (W) {
      if (!W || !W.id || W.id === seen || !W.items || !W.items.length || newShown) return;
      if (document.querySelector('.tour, .wel') || tState()) return;   // a tour or the welcome began meanwhile: the list waits for another visit
      newShown = true; showNew(W);
    }).catch(function () {});
  }
  // shown again at a tap (the foot of the page, Settings): the same list, the same date kept (localStorage seenNew)
  window.OPNew = {show: function () {
    if (document.querySelector('.new-dlg')) return;
    fetch('data/whatsnew.json', {cache: 'no-store'}).then(function (r) { return r.ok ? r.json() : null; }).then(function (W) { if (W && W.items && W.items.length) showNew(W, true); else throw 0; })
      .catch(function () { location.href = 'about.html'; });
  }};
  function showNew(W, now) {
    var NEW_ID = W.id, NEW = W.items.map(function (x) { return [x.t, x.d, x.u]; }), FEW = 5;   // (the first five; the rest at a tap)
    var dl = document.createElement('dialog'); dl.className = 'new-dlg hide-print'; dl.setAttribute('aria-labelledby', 'newTitle');
    dl.innerHTML = '<p class="new-k"></p><h2 id="newTitle" tabindex="-1" autofocus></h2><ul class="new-list" tabindex="0" aria-label="What is new"></ul>' +
      '<div class="new-row"><button type="button" class="new-tour">Take the tour</button><button type="button" class="new-ok">Got it</button></div>';
    dl.querySelector('.new-k').textContent = W.week || 'New on dominicanrite.com'; dl.querySelector('h2').textContent = W.title || 'What’s new';
    var ul = dl.querySelector('.new-list');
    NEW.forEach(function (x, i) { var li = document.createElement('li'); if (i >= FEW) li.hidden = true; var b = document.createElement('b'); if (x[2]) { var a = document.createElement('a'); a.href = x[2]; a.textContent = x[0]; a.addEventListener('click', function () { try { localStorage.setItem('seenNew', NEW_ID); } catch (e) {} }); b.appendChild(a); } else b.textContent = x[0]; var sp = document.createElement('span'); sp.textContent = x[1]; li.appendChild(b); li.appendChild(sp); ul.appendChild(li); });
    if (NEW.length > FEW) { var mo = document.createElement('li'), mb = document.createElement('button'); mo.className = 'new-all'; mb.type = 'button'; mb.textContent = 'Everything new this week (' + NEW.length + ')'; mb.addEventListener('click', function () { ul.querySelectorAll('li[hidden]').forEach(function (e) { e.hidden = false; }); mo.remove(); var f = ul.children[FEW]; if (f) { f.tabIndex = -1; f.focus({preventScroll: true}); } }); mo.appendChild(mb); ul.appendChild(mo); }
    var done = function () { try { localStorage.setItem('seenNew', NEW_ID); sessionStorage.setItem('fbAsked', '1'); } catch (e) {} if (dl.close) dl.close(); dl.remove(); };
    dl.querySelector('.new-ok').addEventListener('click', done);
    dl.querySelector('.new-tour').addEventListener('click', function () { done(); setTimeout(OPTour.start, 250); });
    dl.addEventListener('cancel', function (e) { e.preventDefault(); done(); });
    dl.addEventListener('click', function (e) { if (e.target === dl) done(); });
    document.body.appendChild(dl);
    setTimeout(function () { if (document.querySelector('.tour, .wel') || tState()) { dl.remove(); return; }   // a tour began meanwhile
      if (dl.showModal) dl.showModal(); else dl.setAttribute('open', ''); }, now ? 0 : 700);
  }
  // ---- the tour (Joseph, 4 Dec 2026: "a website tour animation on first open with a button somewhere to play again"): a soft
  // light moves from one part of the page to the next, each with a line on what it is for; Settings and Today play it again
  // ---- the tour (Joseph, 4 Dec 2026: "a website tour animation on first open with a button somewhere to play again"; "should
  // explain as much as the user needs to know"; "how to do things"; "take you everywhere and be animated really nicely"): it
  // goes through the site page by page (Today, the Mass, the Office, Booklets, the library), a soft light moving to each thing
  // with a line on how to use it; between pages a curtain falls and rises on the next. Settings and Today play it again.
  function isoToday() { var t = new Date(); return t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0'); }
  // (5 Dec 2026, Joseph: "make it less boring, just pressing next all the time and make it more descriptive"; "more
  // informative just animated better and more natural"): each step says what the part is for and how to use it; some ask
  // you to try it (tap: the light lets that one thing through, and the tour goes on by itself once you have), and the
  // search steps show a search being typed in the card itself. A step is [what it shows, title, text, {tap, at, hint, ok,
  // demo: [query, result], when}].
  // (Joseph, 5 Dec 2026: "Maybe even customize the tour to the person a bit"): a step may say a word more for the reader's own
  // part, as chosen in the welcome or the Mass's "I am" (localStorage 'role'): {r: {priest, choir, pews, friar}}
  function myRole() { try { return localStorage.getItem('role') || ''; } catch (e) { return ''; } }
  function enTap() { try { var m = localStorage.getItem('enMode') || 'tap'; return m === 'tap'; } catch (e) { return true; } }
  // shorter (Joe, 17 Dec 2026: "make it shorter but still informative, and easily skippable"): one or two stops a page, about
  // ten in all; Skip tour is on every card, and Escape leaves it too
  var TPAGES = [
    {id: 'today', name: 'Today', url: function () { return 'today.html'; }, test: /today\.html$/, steps: [
      [null, 'A quick tour', 'A few short stops: Today, the Mass, the Office, Booklets and the library. Next moves on; Skip tour leaves at any time.', {r: {priest: 'Made for you as a priest: the whole Mass with its rubrics, Practice to prepare, and the priest’s missal to print.', choir: 'Made for you in the choir: the sung propers in order with their chant, and the choir book to print.', pews: 'Made for you in the pews: the Ordinary and the responses to sing, in their notes, and the rest to read in Latin and English.', friar: 'Made for you as a friar: the Mass with the friars’ rubrics, and every Hour of the Office.'}}],
      ['.ph-now', 'Pray now', 'The Hour for this time of day comes first; then the day’s Mass, the morning or the evening prayers, and the day’s papers: the propers, the Ordo, the booklets.'],
      ['.srch-btn', 'Ask anything', 'Type as you would say it: “next Sunday”, “Vespers tonight”, a feast, a chant or a saint. A tap takes you there.', {demo: ['Vespers tonight', 'Vespers, today · the Office']}]]},
    {id: 'mass', name: 'The Mass', url: function () { return 'index.html#&d=' + isoToday(); }, test: /(index\.html|\/)$/, steps: [
      ['#mhead h1', 'The Mass of the day', 'Every proper, prayer, reading and rubric, in Latin and English, with its chant. ‹ and › change the day; tap the date for any day.'],
      ['.who, .tm-chip', 'Your part', 'Choose Priest, Choir, In the pews or Friar, and the page shows what that person needs. Low, Sung or Solemn, the language and the rest are here too.', {r: {priest: 'You chose Priest: the whole Mass with its rubrics.', choir: 'You chose Choir: the sung propers, in order.', pews: 'You chose In the pews: the Ordinary and the responses to sing, and the rest to read.', friar: 'You chose Friar: the Mass with the friars’ rubrics.'}}]]},
    {id: 'office', name: 'The Office', url: function () { return 'office.html'; }, test: /office\.html$/, steps: [
      ['.hours, .ty-menu', 'Pray the Office', 'Every Hour from Matins to Compline, with its chant and the psalm tones. It opens at the Hour for this time of day.']]},
    {id: 'book', name: 'Booklets', url: function () { return 'booklet.html'; }, test: /booklet\.html$/, steps: [
      ['.bv-books, .ph-bkg', 'Booklets to print', 'Pick a day, then the choir book, the priest’s missal, the people’s booklet or the chanted readings. You see the pages before you print.']]},
    {id: 'lib', name: 'The library', url: function () { return 'shelves.html'; }, test: /shelves\.html$/, steps: [
      ['.lh-l', 'Everything to look up', 'The chants, the booklets, the psalm tones, the rubrics, the Cæremoniale, the Processionarium, the priest’s prayers, a meditation for each day and Holy Week.'],
      ['.srch-btn', 'Search from any page', 'The magnifying glass at the top searches the whole site, in English or Latin.'],
      [null, 'That’s the tour', 'Take it again any time from Settings. May it serve your prayer.']]}];
  function tState() { try { return JSON.parse(sessionStorage.getItem('tour') || 'null'); } catch (e) { return null; } }
  function tSave(o) { try { if (o) sessionStorage.setItem('tour', JSON.stringify(o)); else sessionStorage.removeItem('tour'); } catch (e) {} }
  function pageIdx() { var p = location.pathname; for (var i = 0; i < TPAGES.length; i++) if (TPAGES[i].test.test(p)) return i; return -1; }
  var OPTour = window.OPTour = {
    // from the beginning, on Today
    start: function () {
      tSave({p: 0, s: 0});
      if (pageIdx() !== 0) { curtain('Today', function () { location.href = TPAGES[0].url(); }); return; }
      OPTour.run(0, 0, false);
    },
    run: function (pi, si, fromCurtain) {
      if (document.querySelector('.tour')) return;
      // never inside a page shown within another (the booklet's preview) or printed: it shares the tour's place in the site
      if (window.self !== window.top || /[?&](embed|print|autoprint)=1/.test(location.search)) return;
      // a list opened just before (what is new, report an error) would cover the tour: it waits for another visit
      Array.prototype.forEach.call(document.querySelectorAll('dialog[open]'), function (d) { try { d.close(); } catch (e) {} if (d.classList.contains('new-dlg')) d.remove(); });
      var P = TPAGES[pi];
      var vis = function (sel) { if (!sel) return null; var els = document.querySelectorAll(sel); for (var i = 0; i < els.length; i++) { var r = els[i].getBoundingClientRect(); if (r.width > 4 && r.height > 4 && getComputedStyle(els[i]).visibility !== 'hidden') return els[i]; } return null; };
      var steps = P.steps.filter(function (t) { return (!t[0] || vis(t[0]) || (t[3] && t[3].late)) && !(t[3] && t[3].when && !t[3].when()); });
      // a page whose parts aren't on this screen still gets its stop, as a card in the middle, never a step back
      if (!steps.length) steps = P.steps.filter(function (t) { return !(t[3] && t[3].when && !t[3].when()); }).slice(0, 1).map(function (t) { return [null, t[1], t[2], t[3]]; });
      var total = TPAGES.length;
      var hero = '<svg class="tour-hero" viewBox="0 0 240 64" aria-hidden="true">' + [14, 24, 34, 44].map(function (y, k) { return '<line x1="8" x2="232" y1="' + y + '" y2="' + y + '" style="animation-delay:' + (k * 90) + 'ms"/>'; }).join('') +
        '<path class="tc" d="M14 18h6v4h-3v14h3v4h-6z" style="animation-delay:380ms"/>' +
        [[48, 34], [72, 29], [92, 24], [112, 29], [140, 19], [160, 24], [184, 29], [208, 34]].map(function (n, k) { return '<rect x="' + n[0] + '" y="' + (n[1] - 4) + '" width="10" height="8" rx="1.5" style="animation-delay:' + (520 + k * 140) + 'ms"/>'; }).join('') + '</svg>';
      var root = document.createElement('div'); root.className = 'tour hide-print' + (fromCurtain ? ' from-curtain' : ''); root.setAttribute('role', 'dialog'); root.setAttribute('aria-label', 'Tour of the site');
      root.innerHTML = '<div class="tour-spot"></div><span class="tour-tap" aria-hidden="true"></span><div class="tour-card" aria-live="polite"><div class="tour-in">' + hero + '<p class="tour-n"></p><h2></h2><p class="tour-t"></p><p class="tour-you"></p>' +
        '<div class="tour-demo" aria-hidden="true"><div class="tour-demo-box"><svg width="15" height="15" viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg><span class="tour-demo-q"></span><i class="tour-caret"></i></div><div class="tour-demo-res"><span class="tour-demo-a">→</span><span class="tour-demo-r"></span></div></div>' +
        '<p class="tour-try"><span class="tour-try-i" aria-hidden="true"></span><span class="tour-try-t"></span></p>' +
        '<div class="tour-pages"></div><div class="tour-dots"></div><div class="tour-row"><button type="button" class="tour-skip">Skip tour</button><span></span><button type="button" class="tour-back">Back</button><button type="button" class="tour-next">Next</button></div></div></div>';
      document.body.appendChild(root);
      // where in the site: the pages of the tour, this one marked
      var pg = root.querySelector('.tour-pages');
      TPAGES.forEach(function (x, k) { var sp = document.createElement('span'); sp.textContent = x.name; if (k === pi) sp.className = 'on'; else if (k < pi) sp.className = 'done'; pg.appendChild(sp); });
      var spot = root.querySelector('.tour-spot'), card = root.querySelector('.tour-card'), inner = root.querySelector('.tour-in'), tap = root.querySelector('.tour-tap'), i = Math.min(si, steps.length - 1);
      var nextB = root.querySelector('.tour-next'), tryP = root.querySelector('.tour-try'), demo = root.querySelector('.tour-demo');
      steps.forEach(function () { root.querySelector('.tour-dots').appendChild(document.createElement('i')); });
      var reduce = function () { return document.documentElement.classList.contains('no-anim') || !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches); };
      // (5 Dec 2026, "animated better and more natural"): the light and the card move on springs, not on fixed curves. A spring
      // keeps its speed when it is sent somewhere new halfway (the page scrolled under it, a quick Next), eases in and out by
      // itself, and settles with the least overshoot; the card's spring is a little softer, so it follows the light. Its
      // height moves too, so a longer text grows the card instead of jumping it.
      var Spring = function (el, k, c, rest) { this.el = el; this.k = k; this.c = c; this.x = {}; this.v = {}; this.t = {}; this.raf = 0; this.rest = rest; };
      Spring.prototype.to = function (t, o) {
        var me = this, far = false; o = o || {};
        Object.keys(t).forEach(function (q) { me.t[q] = t[q]; if (me.x[q] == null || o.jump || reduce()) { me.x[q] = t[q]; me.v[q] = 0; } else if (Math.abs(me.x[q] - t[q]) > 0.5) far = true; });
        me.kk = o.k || me.k; me.cc = o.c || me.c; me.paint();
        if (far) { me.went = true; if (!me.raf) { me.last = performance.now(); me.raf = requestAnimationFrame(function f(now) { me.step(now, f); }); } }
      };
      Spring.prototype.step = function (now, f) {
        var me = this, dt = Math.min(0.05, Math.max(0, (now - me.last) / 1000)), n = Math.max(1, Math.ceil(dt * 240)), h = dt / n, live = false; me.last = now;
        Object.keys(me.t).forEach(function (q) {
          var x = me.x[q], v = me.v[q] || 0, t = me.t[q];
          for (var j = 0; j < n; j++) { v += (-me.kk * (x - t) - me.cc * v) * h; x += v * h; }
          if (Math.abs(x - t) < 0.3 && Math.abs(v) < 4) { x = t; v = 0; } else live = true;
          me.x[q] = x; me.v[q] = v;
        });
        me.paint();
        if (live) me.raf = requestAnimationFrame(f); else { me.raf = 0; if (me.went) { me.went = false; if (me.rest) me.rest(); } }
      };
      Spring.prototype.paint = function () { var me = this; Object.keys(me.x).forEach(function (q) { me.el.style[q] = (q === 'width' || q === 'height' ? Math.max(0, me.x[q]) : me.x[q]) + 'px'; }); };
      Spring.prototype.stop = function () { cancelAnimationFrame(this.raf); this.raf = 0; };
      var landT = 0;
      var sSpot = new Spring(spot, 170, 24, function () { if (!shown) return; spot.classList.remove('moving'); void spot.offsetWidth; spot.classList.add('land'); });
      var sCard = new Spring(card, 140, 22);
      // (4 Dec 2026, reliability, Joseph: "make the tour reliable"): the light waits until the page has stopped scrolling,
      // follows the thing it shows when the page moves under it (a scroll, a part drawn late, a turned phone), keeps clear
      // of the bars at the top and foot of the page, and leaves room for the card under a tall part
      var shown = true, cur = null, busy = false, seq = 0, last = '', cardH = 0, tryOn = null;
      var follow = setInterval(function () {
        if (!shown || busy || !cur) return;
        if (!cur.isConnected) { cur = vis(steps[i][0]); if (!cur) return; }
        var r = cur.getBoundingClientRect();
        if (Math.round(r.left) + ',' + Math.round(r.top) + ',' + Math.round(r.width) + ',' + Math.round(r.height) !== last) draw(true);
      }, 100);
      // a step to try: the light lets that one thing through (the page under it can still be scrolled), and nothing else
      var guard = function (e) {
        if (!tryOn || !shown) return;
        var t = e.target;
        if (card.contains(t)) return;
        var hit = t && t.closest && t.closest(tryOn.tap);
        if (hit) { var my = seq; setTimeout(function () { if (my === seq) did(); }, 450); return; }
        e.preventDefault(); e.stopPropagation();
      };
      document.addEventListener('click', guard, true);
      var close = function (done) { if (done) { try { localStorage.setItem('tourDone', '1'); } catch (e) {} tSave(null); }
        shown = false; seq++; clearInterval(follow); clearTimeout(landT); document.removeEventListener('click', guard, true);
        var sr = spot.getBoundingClientRect(); spot.classList.remove('land'); root.classList.remove('try');
        sSpot.to({left: sr.left + sr.width / 2, top: sr.top + sr.height / 2, width: 0, height: 0}, {k: 260, c: 32});   // drawn in to its middle
        root.classList.add('out'); setTimeout(function () { sSpot.stop(); sCard.stop(); root.remove(); }, 450); document.removeEventListener('keydown', key); window.removeEventListener('resize', onResize); };
      // what covers the page at its top (the header, the bar of parts) or its foot (the tab bar): fixed or sticky, not holding t
      var cover = function (t, atFoot) {
        var vw = window.innerWidth, vh = window.innerHeight, y = atFoot ? vh - 2 : 2, edge = atFoot ? vh : 0;
        for (var n = 0; n < 4; n++) {
          var hit = edge;
          // three points across, at the edge and a little further in (a bar may stick a few pixels below the one above it)
          [[0.2, 0], [0.5, 0], [0.8, 0], [0.2, 6], [0.5, 6], [0.8, 6]].forEach(function (q) {
            var els = document.elementsFromPoint(vw * q[0], atFoot ? y - q[1] : y + q[1]);
            for (var k = 0; k < els.length; k++) {
              for (var a = els[k]; a && a !== document.body && a !== document.documentElement; a = a.parentElement) {
                if (root.contains(a)) break;
                var pos = getComputedStyle(a).position;
                if (pos === 'fixed' || pos === 'sticky') {
                  if (!a.contains(t)) { var b = a.getBoundingClientRect(); if (atFoot ? b.top < hit && b.top > vh * 0.6 : b.bottom > hit && b.bottom < vh * 0.4) hit = atFoot ? b.top : b.bottom; }
                  break;
                }
              }
            }
          });
          if (atFoot ? hit >= edge : hit <= edge) break;
          edge = hit; y = atFoot ? hit - 2 : hit + 2;
        }
        return atFoot ? vh - edge : edge;
      };
      // until the page stops moving (a smooth scroll, a part still being drawn), then once more
      var settle = function (t, then) {
        var k0 = '', still = 0, n = 0, my = seq;
        (function tick() {
          if (my !== seq || !shown) return;
          var r = t.getBoundingClientRect(), k = Math.round(r.top) + ',' + Math.round(r.left) + ',' + Math.round(r.height);
          still = k === k0 ? still + 1 : 0; k0 = k;
          if (still >= 5 || ++n > 150) then(); else requestAnimationFrame(tick);
        })();
      };
      // the card's own height for its new words (measured with its height let go, then put back, so that it can move)
      var measure = function (w) {
        var hNow = card.style.height; card.style.height = 'auto'; card.style.width = w + 'px';
        var hh = card.offsetHeight; card.style.height = hNow; return hh || 220;
      };
      // the finger on a step to try: a soft press over the thing to tap
      var tapAt = function () {
        if (!tryOn || !shown) { tap.classList.remove('on'); return; }
        var a = vis(tryOn.at) || vis(tryOn.tap); if (!a) { tap.classList.remove('on'); return; }
        var r = a.getBoundingClientRect(), vw = window.innerWidth;
        // off the side of a row that scrolls across (the Hours on a phone): the row brought round to it first
        if (r.left < 4 || r.right > vw - 4) {
          var sx = a.parentElement; while (sx && sx !== document.body && !(sx.scrollWidth > sx.clientWidth + 4)) sx = sx.parentElement;
          if (sx && sx !== document.body && !tryOn.rolled) { tryOn.rolled = true; var sr0 = sx.getBoundingClientRect();
            try { sx.scrollBy({left: r.left + r.width / 2 - (sr0.left + sr0.width / 2), behavior: reduce() ? 'auto' : 'smooth'}); } catch (e) { sx.scrollLeft += r.left - sr0.left; }
            var my = seq; setTimeout(function () { if (my === seq) tapAt(); }, 450); return; }
        }
        tap.style.left = (r.left + r.width / 2) + 'px'; tap.style.top = (r.top + r.height / 2) + 'px'; tap.classList.add('on');
      };
      var draw = function (track) {
        var t = cur; if (!t) return;
        var r2 = t.getBoundingClientRect(), vw = window.innerWidth, vh = window.innerHeight, pad = 8;
        last = Math.round(r2.left) + ',' + Math.round(r2.top) + ',' + Math.round(r2.width) + ',' + Math.round(r2.height);
        var h = Math.min(r2.height, vh * 0.42);   // a great block (the Office, the preview): its top only
        var cw = Math.min(360, vw - 24);
        if (!track || !cardH) cardH = measure(cw);
        var ch = cardH;
        var below = r2.top + h + pad + 14 + ch < vh - 8, above = r2.top - pad - 14 - ch > 8;
        var right = r2.right + 20 + cw < vw, left0 = r2.left - 20 - cw > 0;
        // a tall part with no room beside it: the light shows less of it, and the card goes under
        if (!below && !above && !right && !left0) { var h2 = vh - 8 - ch - 14 - pad - r2.top; if (h2 >= 40) { h = h2; below = true; } }
        var top = below ? r2.top + h + pad + 14 : above ? r2.top - pad - 14 - ch : vh - ch - 16;
        var left = Math.min(Math.max(12, r2.left + r2.width / 2 - cw / 2), vw - cw - 12);
        // beside it, where there is no room above or below (a tall column): to the right, or the left
        if (!below && !above) { if (right) { left = r2.right + 20; top = Math.min(Math.max(12, r2.top), vh - ch - 12); } else if (left0) { left = r2.left - 20 - cw; top = Math.min(Math.max(12, r2.top), vh - ch - 12); } }
        top = Math.min(Math.max(12, top), vh - ch - 12);
        card.style.width = cw + 'px';
        // following the page as it moves: a stiff spring, so the light stays on it; a new step: the softer, gliding one
        var o = track ? {k: 900, c: 60} : null;
        sSpot.to({left: r2.left - pad, top: r2.top - pad, width: r2.width + 2 * pad, height: h + 2 * pad}, o);
        sCard.to({left: left, top: top, height: ch}, o);
        if (!track) moved();
        tapAt();
      };
      // the light while it glides, and once it has landed (a ring that settles, then breathes: style.css)
      var moved = function () { spot.classList.remove('land'); spot.classList.add('moving'); };
      // a search typed in the card, letter by letter, and what it finds
      var typeDemo = function (dm) {
        var q = demo.querySelector('.tour-demo-q'), res = demo.querySelector('.tour-demo-r'), my = seq, k = 0;
        demo.classList.remove('found'); q.textContent = ''; res.textContent = dm[1];
        if (reduce()) { q.textContent = dm[0]; demo.classList.add('found'); return; }
        setTimeout(function tick() {
          if (my !== seq || !shown) return;
          q.textContent = dm[0].slice(0, ++k);
          if (k < dm[0].length) setTimeout(tick, 55 + Math.random() * 70); else setTimeout(function () { if (my === seq) demo.classList.add('found'); }, 350);
        }, 750);
      };
      // a step tried: a word of thanks, then on by itself
      var did = function () {
        if (!tryOn) return;
        var my = seq;
        tryP.querySelector('.tour-try-t').textContent = tryOn.ok || 'That’s it.';
        tryP.classList.add('did'); tap.classList.remove('on'); nextB.textContent = 'Next'; nextB.classList.remove('quiet');
        tryOn = null; root.classList.remove('try');
        setTimeout(function () { if (my === seq && shown) go(i + 1); }, 1700);
      };
      var place = function () {
        var st = steps[i], vw = window.innerWidth, vh = window.innerHeight, opt = st[3] || {};
        seq++; busy = false;
        tSave({p: pi, s: i});
        card.querySelector('.tour-n').textContent = P.name + ' · ' + (i + 1) + ' of ' + steps.length;
        card.querySelector('h2').textContent = st[1]; card.querySelector('.tour-t').textContent = st[2];
        var you = card.querySelector('.tour-you'), yt = opt.r && opt.r[myRole()]; you.textContent = yt || ''; you.hidden = !yt;
        Array.prototype.forEach.call(root.querySelectorAll('.tour-dots i'), function (d0, k) { d0.classList.toggle('on', k === i); d0.classList.toggle('past', k < i); });
        root.querySelector('.tour-back').hidden = i === 0 && pi === 0;
        var last1 = i === steps.length - 1;
        root.querySelector('.tour-skip').hidden = last1 && pi === total - 1;
        nextB.textContent = last1 ? (pi < total - 1 ? 'Next: ' + TPAGES[pi + 1].name + ' ›' : 'Finish') : (i === 0 && pi === 0 ? 'Start the tour' : 'Next');
        nextB.classList.remove('quiet');
        // a search shown in the card; a thing to try on the page
        demo.hidden = !opt.demo; if (opt.demo) typeDemo(opt.demo);
        tryOn = opt.tap && vis(opt.tap) ? opt : null;
        tryP.hidden = !tryOn; tryP.classList.remove('did'); root.classList.toggle('try', !!tryOn);
        if (tryOn) { tryP.querySelector('.tour-try-t').textContent = opt.hint; if (!last1) { nextB.textContent = 'Skip'; nextB.classList.add('quiet'); } }
        tap.classList.remove('on');
        inner.classList.remove('in'); void inner.offsetWidth; inner.classList.add('in');
        cur = vis(st[0]);
        if (!cur) {
          // nothing to show: the light draws in to the middle, the card comes to the middle
          card.classList.add('mid');
          var mw = Math.min(380, vw - 24), mh = cardH = measure(mw);
          card.style.width = mw + 'px';
          sSpot.to({left: vw / 2, top: vh / 2, width: 0, height: 0});
          sCard.to({left: (vw - mw) / 2, top: Math.max(12, (vh - mh) / 2), height: mh});
          return;
        }
        card.classList.remove('mid');
        var t = cur, r = t.getBoundingClientRect(), topC = cover(t, false), footC = cover(t, true), room = vh - topC - footC;
        var tall = r.height > room * 0.5;
        if (r.top < topC + 4 || r.top > topC + room * 0.55 || (!tall && r.bottom > vh - footC - 4)) {
          busy = true; moved();
          // to just under the bars at the top (a tall part), or the middle of what is left between the bars
          var want = tall ? topC + 14 : topC + Math.max(14, (room - r.height) / 2);
          // (a long way, as to the foot of the library: at once, not a long glide past everything)
          var sc = t.parentElement; while (sc && sc !== document.body && !(sc.scrollHeight > sc.clientHeight + 4 && /(auto|scroll)/.test(getComputedStyle(sc).overflowY))) sc = sc.parentElement;
          try { (sc && sc !== document.body ? sc : window).scrollBy({top: r.top - want, behavior: reduce() || Math.abs(r.top - want) > vh * 1.5 ? 'auto' : 'smooth'}); } catch (e) { window.scrollBy(0, r.top - want); }
          settle(t, function () {
            // a page that grew while it scrolled (more of a list drawn): once more, at once
            var r3 = t.getBoundingClientRect();
            if (r3.bottom < topC || r3.top > vh - footC) { window.scrollBy(0, r3.top - want); r3 = t.getBoundingClientRect(); }
            // a bar that sticks only once scrolled to (the bar of parts on the Mass): its top clear of it too
            var topC2 = cover(t, false);
            if (r3.top < topC2 + 4 && r3.bottom > topC2 + 40) window.scrollBy(0, r3.top - topC2 - 14);
            requestAnimationFrame(function () { busy = false; draw(false); });
          });
        } else {
          var topC3 = cover(t, false);
          if (r.top < topC3 + 4 && r.bottom > topC3 + 40) { window.scrollBy(0, r.top - topC3 - 14); busy = true; requestAnimationFrame(function () { busy = false; draw(false); }); }
          else draw(false);
        }
      };
      var onResize = function () { if (!shown) return; if (cur) draw(false); else place(); };
      var nextPage = function () {
        if (pi >= total - 1) { close(true); return; }
        tSave({p: pi + 1, s: 0}); seq++; tryOn = null; tap.classList.remove('on');
        root.classList.add('leave');
        curtain(TPAGES[pi + 1].name, function () { location.href = TPAGES[pi + 1].url(); });
      };
      var prevPage = function () { if (pi === 0) return; tSave({p: pi - 1, s: 99}); curtain(TPAGES[pi - 1].name, function () { location.href = TPAGES[pi - 1].url(); }); };
      var go = function (n) { if (!shown) return; if (n >= steps.length) { nextPage(); return; } if (n < 0) { prevPage(); return; } i = n; place(); };
      var key = function (e) { if (e.target && /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return; if (e.key === 'Escape') close(true); else if (e.key === 'ArrowRight' || e.key === 'Enter') { e.preventDefault(); go(i + 1); } else if (e.key === 'ArrowLeft') go(i - 1); };
      nextB.addEventListener('click', function () { go(i + 1); });
      root.querySelector('.tour-back').addEventListener('click', function () { go(i - 1); });
      root.querySelector('.tour-skip').addEventListener('click', function () { close(true); });
      document.addEventListener('keydown', key); window.addEventListener('resize', onResize);
      sSpot.to({left: window.innerWidth / 2, top: window.innerHeight / 2, width: 0, height: 0}, {jump: true});
      card.classList.add('first'); setTimeout(function () { card.classList.remove('first'); }, 700);
      requestAnimationFrame(function () { root.classList.add('on'); go(i); setTimeout(function () { nextB.focus(); }, 60); });
    },
    // a button that plays it again (Settings, Today)
    button: function (cls) { var b = document.createElement('button'); b.type = 'button'; b.className = cls || 'tour-again'; b.textContent = 'Take the tour'; b.addEventListener('click', function () {
      var sh = document.getElementById('sheet'); if (sh && !sh.hidden) { var x = document.getElementById('sheetX'); if (x) x.click(); }
      setTimeout(OPTour.start, 250); }); return b; }
  };
  // ---- the welcome (Joseph, 5 Dec 2026: "On first open as well, the user should get some default options to set defaults.
  // Make it look inviting and functional"; "The welcome screen should have a Who am I option"): on the first visit, before
  // the tour, a few choices that set the site up for the reader: who they are, how it reads, the calendar. Each is kept under
  // the name the pages already read (role, enMode, textSize, calendar), so it is the same choice as the Mass's "I am" and
  // the site's Settings, where it can be changed again (Settings, Help: "Starting choices" opens this once more).
  // where you are (Joseph, 11 Dec 2026): the country and time zone chosen on first opening (by the phone's location or from
  // a list), kept on the phone. It gives the paper of the booklets (Letter in the Americas that use it, else A4), and later the
  // feasts proper to the country; the Hour that is due goes by the phone's own clock (27 Dec 2026). js/places.js has the countries and their time zones.
  var OPPlace = window.OPPlace = {
    get: function () { try { return JSON.parse(localStorage.getItem('place') || 'null'); } catch (e) { return null; } },
    set: function (o) { try { localStorage.setItem('place', JSON.stringify(o)); } catch (e) {} },
    deviceTz: function () { try { return Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) { return ''; } },
    letter: function () { var p = this.get(); return !!(p && p.letter); },
    // the date and time now: the phone's own clock, which follows the traveller by itself (27 Dec 2026, Joseph: "The evening and morning prayer
    // changer isn't working"). Until then it was the clock of the country saved here: with Italy saved, in Lisbon, the evening prayers came at
    // eleven; with the United States saved, at five in the afternoon. The country is for the paper of the booklets and the feasts of the place
    now: function () { return new Date(); },
    data: function (cb) {   // js/places.js, read once
      if (window.OPPlaceData) return cb(window.OPPlaceData);
      var sc = document.createElement('script'); sc.src = 'js/places.js'; sc.onload = function () { cb(window.OPPlaceData); }; sc.onerror = function () { cb(null); }; document.head.appendChild(sc);
    },
    // the phone's location asked for (on a tap only): the country is the one of the time zone the phone is now in
    locate: function (cb) {
      var self = this;
      if (!navigator.geolocation) return cb(null, 'This browser can’t give your location: choose your country below.');
      navigator.geolocation.getCurrentPosition(function (pos) {
        self.data(function (D) {
          var cc = D && D.tz[self.deviceTz()];
          if (!cc) return cb(null, 'Your location was found, but not your country: choose it below.');
          var o = self.from(D, cc, self.deviceTz(), 'gps', pos); self.set(o); cb(o);
        });
      }, function () { cb(null, 'Your location wasn’t shared: choose your country below.'); }, {timeout: 12000, maximumAge: 3600e3});
    },
    fill: function (pick, D) {   // the list of countries, the one of now (or of the phone's time zone) chosen
      var cur = this.get(), guess = cur ? cur.cc : D.tz[this.deviceTz()] || '';
      var top = ['US', 'GB', 'IE', 'IT', 'CA', 'AU', 'PH', 'FR', 'ES', 'DE', 'PL', 'NG'];
      var opt = function (cc, sel) { return '<option value="' + cc + '"' + (sel && cc === guess ? ' selected' : '') + '>' + D.names[cc].replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</option>'; };
      var all = Object.keys(D.names).sort(function (x, y) { return D.names[x].localeCompare(D.names[y]); });
      pick.innerHTML = '<option value="">Choose a country…</option><optgroup label="Often chosen">' + top.filter(function (c) { return D.names[c]; }).map(function (c) { return opt(c, true); }).join('') + '</optgroup>' +
        '<optgroup label="All other countries">' + all.filter(function (c) { return top.indexOf(c) < 0; }).map(function (c) { return opt(c, true); }).join('') + '</optgroup>';   // (each country once: 28 Dec 2026)
      pick.value = guess;
    },
    from: function (D, cc, tz, how, pos) {   // the record kept for a country
      var dev = this.deviceTz(), z = tz || (D.tz[dev] === cc ? dev : D.first[cc] || dev);
      var o = {cc: cc, name: D.names[cc] || cc, tz: z, letter: D.letter.indexOf(cc) >= 0, by: how, t: Date.now()};
      if (pos) { o.lat = Math.round(pos.coords.latitude * 100) / 100; o.lon = Math.round(pos.coords.longitude * 100) / 100; }
      return o;
    }
  };
  var OPWelcome = window.OPWelcome = {
    open: function (first) {
      if (document.querySelector('.wel') || window.self !== window.top) return;
      Array.prototype.forEach.call(document.querySelectorAll('dialog[open]'), function (d) { try { d.close(); } catch (e) {} if (d.classList.contains('new-dlg')) d.remove(); });
      var fb = document.getElementById('fbCard'); if (fb) fb.remove();
      var get = function (k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } };
      var put = function (k, v) { try { if (v) localStorage.setItem(k, v); else localStorage.removeItem(k); } catch (e) {} };
      var was = {cal: get('calendar'), en: get('enMode')};
      var html = document.documentElement;
      var ico = function (p) { return '<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">' + p + '</svg>'; };
      // the four of the Mass's "I am" (js/pages.js), in its words
      var ROLES = [['priest', 'Priest', 'The whole Mass with its rubrics', ico('<path d="M6.5 3.5h11c0 5.5-2.5 8.5-5.5 8.5s-5.5-3-5.5-8.5z"/><path d="M12 12v7M8 20.5h8"/>')],
        ['choir', 'Choir', 'The sung propers, in order', ico('<path d="M9 18V6l10-2v12"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="16.5" cy="16" r="2.5"/>')],
        ['pews', 'In the pews', 'Sing the Ordinary and responses; read the rest', ico('<path d="M5 9.5h14M6 9.5v10M18 9.5v10M5 14.5h14M7 9.5V5.5h10v4"/>')],
        ['friar', 'Friar', 'The Mass with the friars’ rubrics', ico('<path d="M3.5 5.5h6a2.5 2.5 0 0 1 2.5 2.5v12a2 2 0 0 0-2-2H3.5zM20.5 5.5h-6A2.5 2.5 0 0 0 12 8v12a2 2 0 0 1 2-2h6.5z"/>')]];
      var hero = '<svg class="tour-hero" viewBox="0 0 240 64" aria-hidden="true">' + [14, 24, 34, 44].map(function (y, k) { return '<line x1="8" x2="232" y1="' + y + '" y2="' + y + '" style="animation-delay:' + (200 + k * 90) + 'ms"/>'; }).join('') +
        '<path class="tc" d="M14 18h6v4h-3v14h3v4h-6z" style="animation-delay:580ms"/>' +
        [[48, 34], [72, 29], [92, 24], [112, 29], [140, 19], [160, 24], [184, 29], [208, 34]].map(function (n, k) { return '<rect x="' + n[0] + '" y="' + (n[1] - 4) + '" width="10" height="8" rx="1.5" style="animation-delay:' + (720 + k * 120) + 'ms"/>'; }).join('') + '</svg>';
      var seg = function (cls, opts) { return '<div class="wel-seg ' + cls + '" role="radiogroup">' + opts.map(function (o) { return '<button type="button" role="radio" data-v="' + o[0] + '">' + o[1] + '</button>'; }).join('') + '</div>'; };
      var root = document.createElement('div'); root.className = 'wel hide-print'; root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true'); root.setAttribute('aria-labelledby', 'welT');
      root.innerHTML = '<div class="wel-card"><div class="wel-top"><button type="button" class="wel-back" aria-label="Back"><svg width="10" height="16" viewBox="0 0 10 16" aria-hidden="true"><path d="M8 2 2 8l6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></button>' +
        '<div class="wel-dots"><i></i><i></i><i></i><i></i><i></i></div><button type="button" class="wel-skip">Skip</button></div><div class="wel-view"><div class="wel-track">' +
        // 1: welcome, and who you are
        '<section class="wel-p">' + hero + '<p class="wel-k">Welcome to</p><h2 id="welT" class="wel-h">Dominican Rite</h2>' +
          '<p class="wel-t">The Mass, the Divine Office and the chant of the Order of Preachers, for every day of the year. Four quick choices, and the site opens the way you need it.</p>' +
          '<h3 class="wel-q">I am</h3><div class="wel-roles" role="radiogroup" aria-label="I am">' + ROLES.map(function (r) { return '<button type="button" role="radio" data-v="' + r[0] + '">' + r[3] + '<b>' + r[1] + '</b><small>' + r[2] + '</small></button>'; }).join('') + '</div>' +
          '<button type="button" class="wel-link wel-unsure">Not sure yet: choose later</button></section>' +
        // 2: how it reads
        '<section class="wel-p"><p class="wel-k">Step 2 of 4</p><h2 class="wel-h">How should it read?</h2>' +
          '<h3 class="wel-q">Language</h3>' + seg('wel-lang', OPLang.names) +
          '<h3 class="wel-q">Text size</h3>' + seg('wel-size', [['', 'Normal'], ['l', 'Large'], ['xl', 'Larger']]) +
          '<div class="wel-sample" aria-live="polite"><p class="wel-la" lang="la">Dóminus vobíscum. <span class="r">℟.</span> Et cum spíritu tuo.</p><p class="wel-en">The Lord be with you. <span class="r">℟.</span> And with thy spirit.</p><p class="wel-hint">Tap the Latin to see the English</p></div>' +
          '<button type="button" class="wel-go">Continue</button></section>' +
        // 3: the calendar
        '<section class="wel-p"><p class="wel-k">Step 3 of 4</p><h2 class="wel-h">Which calendar?</h2>' +
          '<p class="wel-t">Today’s feast, the Mass and the Office all follow it.</p><div class="wel-cal" role="radiogroup" aria-label="Calendar">' +
          '<button type="button" role="radio" data-v="1960"><b>1960</b><small>The reformed calendar of 1960</small></button>' +
          '<button type="button" role="radio" data-v="1939"><b>1939</b><small>The Dominican calendar of 1939</small></button></div>' +
          '<button type="button" class="wel-go">Continue</button></section>' +
        // 4: where you are
        '<section class="wel-p"><p class="wel-k">Step 4 of 4</p><h2 class="wel-h">Where are you?</h2>' +
          '<p class="wel-t">For your booklets’ paper and your country’s own feasts. It stays on this device.</p>' +
          '<button type="button" class="wel-loc">' + ico('<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>') + '<b>Use my location</b></button>' +
          '<p class="wel-locmsg" aria-live="polite"></p>' +
          '<h3 class="wel-q">Or choose your country</h3><select class="wel-pick" aria-label="Country"><option value="">Loading the countries…</option></select>' +
          '<button type="button" class="wel-go">Continue</button><button type="button" class="wel-link wel-noplace">Skip this step</button></section>' +
        // 5: all set
        '<section class="wel-p wel-end"><div class="wel-seal" aria-hidden="true"><svg viewBox="0 0 52 52"><circle cx="26" cy="26" r="24"/><path d="M15 27l7 7 15-16"/></svg></div>' +
          '<h2 class="wel-h">You’re all set</h2><div class="wel-sum"></div>' +
          '<p class="wel-t">You can change any of these in Settings, on every page.</p>' +
          '<button type="button" class="wel-go wel-explore">Start exploring</button><button type="button" class="wel-link wel-tour">Take the two-minute tour</button></section>' +
        '</div></div></div>';
      document.body.appendChild(root);
      var card = root.querySelector('.wel-card'), view = root.querySelector('.wel-view'), track = root.querySelector('.wel-track'), panels = root.querySelectorAll('.wel-p'), p = 0, busy = false;
      var mark = function (g, v) { Array.prototype.forEach.call(g.querySelectorAll('[data-v]'), function (b) { var on = b.getAttribute('data-v') === v; b.classList.toggle('on', on); b.setAttribute('aria-checked', String(on)); }); };
      var langG = root.querySelector('.wel-lang'), sizeG = root.querySelector('.wel-size'), roleG = root.querySelector('.wel-roles'), calG = root.querySelector('.wel-cal'), sample = root.querySelector('.wel-sample');
      var showLang = function (v) { sample.setAttribute('data-l', v); sample.classList.remove('shown'); };
      mark(roleG, get('role')); mark(langG, OPPref.get('enMode')); mark(sizeG, get('textSize')); mark(calG, get('calendar') === '1939' ? '1939' : '1960');
      showLang(get('enMode') || 'tap'); sample.setAttribute('data-s', get('textSize'));
      // the panel, and the card's height to it (both glide: style.css)
      var show = function (n, instant) {
        p = Math.max(0, Math.min(panels.length - 1, n));
        Array.prototype.forEach.call(panels, function (x, k) { x.classList.toggle('on', k === p); x.setAttribute('aria-hidden', String(k !== p)); x.inert = k !== p; });
        if (p === 4) summary();
        track.style.transform = 'translateX(' + (-100 * p) + '%)';
        fit();
        Array.prototype.forEach.call(root.querySelectorAll('.wel-dots i'), function (d0, k) { d0.classList.toggle('on', k === p); d0.classList.toggle('past', k < p); });
        root.querySelector('.wel-back').classList.toggle('on', p > 0 && p < 4);
        root.querySelector('.wel-skip').classList.toggle('on', p < 3);
        if (!instant) setTimeout(function () { card.focus({preventScroll: true}); }, 420);
      };
      // the card as tall as the panel shown, now and whenever that panel grows (larger text, the English shown)
      var fit = function () { view.style.height = panels[p].offsetHeight + 'px'; };
      if (window.ResizeObserver) { var ro = new ResizeObserver(function () { if (root.isConnected) fit(); }); Array.prototype.forEach.call(panels, function (x) { ro.observe(x); }); }
      var summary = function () {
        var r = get('role'), rn = (ROLES.filter(function (x) { return x[0] === r; })[0] || [])[1];
        var en = OPLang.names.filter(function (x) { return x[0] === (get('enMode') || 'tap'); }).map(function (x) { return x[1]; })[0];
        var ts = {'': 'Normal text', l: 'Large text', xl: 'Larger text'}[get('textSize')] || 'Normal text';
        var cal = (get('calendar') === '1939' ? '1939' : '1960') + ' calendar';
        var box = root.querySelector('.wel-sum'); box.innerHTML = '';
        var pl = OPPlace.get();
        [rn ? 'I am: ' + rn : 'Part: choose later', en, ts, cal].concat(pl ? [pl.name] : []).forEach(function (t, k) { var s = document.createElement('span'); s.textContent = t; s.style.animationDelay = (250 + k * 70) + 'ms'; box.appendChild(s); });
      };
      var next = function (wait) { if (busy) return; busy = true; setTimeout(function () { busy = false; show(p + 1); }, wait || 0); };
      roleG.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; var v = b.getAttribute('data-v'); put('role', v); mark(roleG, v);
        // in the pews, the English beside the Latin (as the Mass's "I am" does), unless a language was chosen before
        if (v === 'pews' && !get('enMode')) { mark(langG, 'both'); showLang('both'); }
        next(380); });
      root.querySelector('.wel-unsure').addEventListener('click', function () { put('role', ''); mark(roleG, ''); next(0); });
      langG.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; var v = b.getAttribute('data-v'); put('enMode', v); mark(langG, v); showLang(v); if (window.OPLang && OPLang.set) try { OPLang.set(v); } catch (x) {} });
      sizeG.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; var v = b.getAttribute('data-v'); put('textSize', v); mark(sizeG, v); sample.setAttribute('data-s', v);
        html.classList.remove('ts-l', 'ts-xl'); if (v) html.classList.add('ts-' + v); view.style.height = panels[p].offsetHeight + 'px'; });
      sample.addEventListener('click', function () { if (sample.getAttribute('data-l') === 'tap') { sample.classList.toggle('shown'); view.style.height = panels[p].offsetHeight + 'px'; } });
      calG.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; var v = b.getAttribute('data-v'); put('calendar', v); mark(calG, v); next(380); });
      // the language as it stands is the choice made, when Continue is pressed without a tap
      Array.prototype.forEach.call(root.querySelectorAll('.wel-p:not(.wel-end) .wel-go'), function (b) { b.addEventListener('click', function () {
        if (p === 1 && !get('enMode')) put('enMode', langG.querySelector('.on') ? langG.querySelector('.on').getAttribute('data-v') : 'tap');
        if (p === 2 && !get('calendar')) put('calendar', '1960');
        if (p === 3 && !OPPlace.get() && PD && pick.value) OPPlace.set(OPPlace.from(PD, pick.value, '', 'pick'));
        next(0); }); });
      root.querySelector('.wel-back').addEventListener('click', function () { show(p - 1); });
      // where you are: the list filled (the country of the phone's time zone chosen in it to begin with), the location asked
      // for on a tap only, and the choice kept at once
      var pick = root.querySelector('.wel-pick'), lmsg = root.querySelector('.wel-locmsg'), PD = null;
      OPPlace.data(function (D) {
        PD = D; if (!D) { pick.innerHTML = '<option value="">The list could not be loaded</option>'; return; }
        OPPlace.fill(pick, D); var cur = OPPlace.get();
        if (cur) lmsg.textContent = 'Now: ' + cur.name + (cur.by === 'gps' ? ', from your location' : '');
      });
      pick.addEventListener('change', function () { if (!PD || !pick.value) return; var o = OPPlace.from(PD, pick.value, '', 'pick'); OPPlace.set(o); lmsg.textContent = 'Now: ' + o.name; });
      root.querySelector('.wel-loc').addEventListener('click', function () {
        lmsg.textContent = 'Finding you…';
        OPPlace.locate(function (o, msg) { if (!o) { lmsg.textContent = msg; return; } pick.value = o.cc; lmsg.textContent = 'Now: ' + o.name + ', from your location'; next(700); });
      });
      var finish = function (tour) {
        put('welDone', '1'); put('placeAsked', '1'); if (!tour) put('tourDone', '1');
        try { sessionStorage.setItem('fbAsked', '1'); } catch (e) {}
        document.removeEventListener('keydown', key);
        root.classList.add('out');
        var redraw = get('calendar') !== was.cal || get('enMode') !== was.en;
        setTimeout(function () {
          root.remove();
          // what changes how the page is drawn: the page drawn again (the tour, if chosen, goes on from it: tState)
          if (redraw) { if (tour) tSave({p: 0, s: 0}); if (tour && pageIdx() !== 0) location.href = TPAGES[0].url(); else location.reload(); return; }
          if (tour) OPTour.start();
        }, 420);
      };
      root.querySelector('.wel-tour').addEventListener('click', function () { finish(true); });
      root.querySelector('.wel-explore').addEventListener('click', function () { finish(false); });
      // Skip goes to the end from any step (it stopped at the place, and did nothing there); the place alone can be passed over too, and nothing is kept of it
      root.querySelector('.wel-skip').addEventListener('click', function () { show(4); });
      root.querySelector('.wel-noplace').addEventListener('click', function () { show(4); });
      var key = function (e) { if (e.key === 'Escape') { e.preventDefault(); if (p < 4) show(4); else finish(false); } };
      document.addEventListener('keydown', key);
      window.addEventListener('resize', function () { if (root.isConnected) view.style.height = panels[p].offsetHeight + 'px'; });
      show(0, true);
      // the card takes the focus (for the keys and a screen reader), not a choice, which would look chosen
      card.setAttribute('tabindex', '-1');
      requestAnimationFrame(function () { root.classList.add('on'); setTimeout(function () { card.focus({preventScroll: true}); }, 500); });
    }
  };
  // between two pages: a curtain falls, names the next page, and rises on it (the next page lifts it: .from-curtain)
  // ---- between pages: a curtain falls, names the page one is going to, and rises on it (Joseph, 4 Dec 2026: "I love that
  // animation between pages, add it for when you go between pages normally, clean it up a bit, and also do it for search").
  // The new page is covered from its first paint (the line in each page's head: html.pt-in) and uncovered once it is drawn.
  var CROSS = '<svg viewBox="0 0 40 40" aria-hidden="true"><rect x="17" y="2" width="6" height="36" rx="1"/><rect x="2" y="17" width="36" height="6" rx="1"/></svg>';
  function curtainEl(name, on) {
    var c = document.createElement('div'); c.className = 'pt-curtain hide-print' + (on ? ' on' : '');
    c.innerHTML = '<div class="pt-in">' + CROSS + '<span class="pt-name"></span><i class="pt-bar"></i></div>';
    c.querySelector('.pt-name').textContent = name || '';
    return c;
  }
  // speed (5 Dec 2026, the same curtain with less waiting): the fall starts in the frame of the click (its style is read
  // at once, so the transition has a start, instead of waiting two frames for it), and the next page is asked for the moment
  // the curtain is down (the end of its fade) rather than after a fixed wait; the tour keeps its slower pace
  function curtain(name, then, fast) {
    if (document.documentElement.classList.contains('no-anim')) { then(); return document.createElement('div'); }
    var old = document.querySelector('.pt-curtain'); if (old) old.remove();
    var c = curtainEl(name, false); document.body.appendChild(c);
    try { sessionStorage.setItem('pt', name || ' '); } catch (e) {}
    if (!fast) { requestAnimationFrame(function () { requestAnimationFrame(function () { c.classList.add('on'); }); }); setTimeout(then, 520); return c; }
    var gone = false, go = function () { if (!gone) { gone = true; then(); } };
    getComputedStyle(c).opacity; c.classList.add('on');
    c.addEventListener('transitionend', function (e) { if (e.target === c && e.propertyName === 'opacity') go(); });
    setTimeout(go, 300);   // a fade that never ends (a hidden tab, reduced motion): the old wait
    return c;
  }
  function lift(c, delay) {
    var go = function () { c.classList.add('lift'); setTimeout(function () { c.remove(); }, 520); };
    if (delay) setTimeout(go, delay); else go();
  }
  window.OPCurtain = {go: function (name, href) { curtain(name, function () { location.href = href; }, true); }};
  var PT_NAMES = {'today.html': 'Today', 'index.html': 'The Mass', '': 'Today', 'office.html': 'The Office', 'holyweek.html': 'Holy Week', 'booklet.html': 'Booklets',
    'shelves.html': 'The Library', 'library.html': 'The chants', 'psalms.html': 'Psalm tones', 'rubrics.html': 'Rubrics', 'caeremoniale.html': 'Cæremoniale', 'processions.html': 'Processions', 'prayers.html': 'Prayers', 'meditation.html': 'The day’s meditation', 'rites.html': 'Rites and Blessings', 'emergency.html': 'Emergency Rites', 'about.html': 'About', 'settings.html': 'Settings', 'ordo.html': 'Daily Ordo'};
  function fileOf(u) { return (u.pathname.split('/').pop() || ''); }
  var VT = 'CSSViewTransitionRule' in window && !(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  // the page of the site a link goes to (none for another site, a file, or a link opened elsewhere)
  function ptLink(t) {
    var a = t && t.closest && t.closest('a[href]'); if (!a || a.target === '_blank' || a.hasAttribute('download')) return null;
    var u; try { u = new URL(a.getAttribute('href'), location.href); } catch (er) { return null; }
    if (u.origin !== location.origin || !/(\.html|\/)$/.test(u.pathname)) return null;
    return {a: a, u: u};
  }
  // speed (5 Dec 2026): the next page is asked for as the finger touches a link (or the mouse rests on it), so that the
  // service worker, which the phone puts to sleep after a while, is awake and the page at hand when the curtain is down
  var rawFetch = window.fetch, warmed = {};
  // the painting that is touched grows into the painting of the next page (Joseph, 25 Dec 2026: "even more beautiful with animations"); without one, the
  // painting of this page turns into that of the next. The other half (pagereveal) stands in each page: tools/theme/covers.py.
  var PICS = '.ph-wd, .pc, .o-next, .rt-tile, .rt-cvf, .lbx-card, .ph-odp, .td-wd, .ph-book, .td-pic', touched = null;
  window.addEventListener('pageswap', function (e) {
    var v = e.viewTransition, t = v && (touched || (window.OPCov && OPCov())), r = t && t.getBoundingClientRect(); if (!t || r.bottom < 0 || r.top > innerHeight) return;
    t.style.viewTransitionName = 'cover'; v.finished.finally(function () { t.style.viewTransitionName = ''; touched = null; });
  });
  function warm(e) {
    if (!rawFetch || (e.type === 'pointerover' && e.pointerType !== 'mouse')) return;
    var l = ptLink(e.target); if (!l || l.u.pathname === location.pathname || /[?&](embed|print)=1/.test(l.u.search)) return;
    var k = l.u.origin + l.u.pathname + l.u.search; if (warmed[k] && Date.now() - warmed[k] < 15000) return;
    warmed[k] = Date.now();
    try { rawFetch.call(window, k, {credentials: 'same-origin'}).catch(function () {}); } catch (er) {}
  }
  document.addEventListener('pointerdown', warm, true);
  document.addEventListener('pointerover', warm, true);
  // a link to another page of the site, or a search result: the curtain, then the page
  document.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var l = ptLink(e.target); if (!l) return;
    var a = l.a, u = l.u;
    if (/emergency\.html$/.test(u.pathname)) return;   // at once: no curtain, no glide
    if (/[?&](embed|print)=1/.test(u.search) || document.documentElement.classList.contains('no-anim') || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
    var same = u.pathname === location.pathname, fromSearch = !!a.closest('.srch');
    if (same && (!fromSearch || u.hash === location.hash)) return;   // on this page: no curtain, but for a search result
    // the glide (Joseph, 11 Dec 2026: "Gentle glide"): where the browser carries a page change itself (a cross-document view
    // transition: Chrome and Edge 126+, Safari 18.2+), the link is simply followed; the top bar and the tab bar stay still,
    // the page glides over (style.css), and the next page is shown when it is built (its head holds its first paint, from
    // the mark left here). A thin line runs under the top bar if the next page is slow in coming. Elsewhere, the curtain.
    if (!same && VT) {
      touched = a.matches(PICS) ? a : a.closest(PICS);
      try { sessionStorage.setItem('vt', '1'); } catch (er) {}
      setTimeout(function () { document.documentElement.classList.add('nav-wait'); }, 300);
      return;
    }
    var name = a.getAttribute('data-pt') || (fromSearch && a.querySelector('b') ? a.querySelector('b').textContent : '') || PT_NAMES[fileOf(u)] || a.textContent.trim().slice(0, 40);
    name = name.replace(/^\d+ [A-Za-z]+\.? — /, '').replace(/\s+/g, ' ').trim();
    if (name.length > 46) name = name.slice(0, 44).replace(/\s+\S*$/, '') + '…';
    e.preventDefault();
    var c = curtain(name, function () {
      // the Mass page reads its address only when it opens: there, the page is opened anew
      if (same && /^(index\.html)?$/.test(fileOf(u))) { location.href = u.href; location.reload(); return; }
      if (same) { try { sessionStorage.removeItem('pt'); } catch (er) {} location.href = u.href; window.scrollTo(0, 0); lift(c, 380); }
      else location.href = u.href;
    }, true);
  }, false);
  // this page, come to through the curtain: uncover it once what is on the screen is drawn
  // speed (5 Dec 2026): no longer at the load of the whole page (which waits for everything below the screen too, and then
  // a further eighth of a second), but as soon as the first screen is in its final state: the page read, its fonts in, the
  // chants and pictures on the screen drawn, what the page fetched (the Hours of the Office, a chant of the library) come in,
  // read and drawn, and nothing else changed on the screen since the frame before. So the page rises sooner, and never half
  // drawn: the Office used to rise before its Hour was there (the Hour then filled the screen as the curtain lifted), and the
  // Mass before the chant at the foot of the screen.
  (function () {
    var name = null; try { name = sessionStorage.getItem('pt'); sessionStorage.removeItem('pt'); } catch (e) {}
    if (!name) { document.documentElement.classList.remove('pt-in'); return; }
    var c = curtainEl(name.trim(), true);
    var add = function () { document.body.appendChild(c); document.documentElement.classList.remove('pt-in'); };
    if (document.body) add(); else document.addEventListener('DOMContentLoaded', add);
    var st = tState(), tourHere = st && pageIdx() === st.p, done = false;
    var raw = window.fetch, R = window.Response && Response.prototype, rawBody = {}, busy = 0, mo = null, moved = [], changed = true;
    var read = document.readyState === 'complete';
    var up = function () {
      if (done) return; done = true;
      if (mo) mo.disconnect();
      if (raw && window.fetch === counted) window.fetch = raw;
      Object.keys(rawBody).forEach(function (k) { R[k] = rawBody[k]; });
      lift(c, tourHere ? 500 : 0); if (tourHere) setTimeout(function () { var s2 = tState(); if (s2) OPTour.run(s2.p, s2.s || 0, true); }, 650);
    };
    // what the page fetches while it is covered, and the reading of it, is waited for (but not the list of what is new,
    // which goes to the network each time): the page draws what came in the moment it is read, before the next frame
    var hold = function (p) { busy++; var end = function () { busy--; changed = true; }; p.then(end, end); return p; };
    var counted = function (u, o) { var p = raw.apply(window, arguments); return done || (o && o.cache === 'no-store') ? p : hold(p); };
    if (raw) {
      window.fetch = counted;
      if (R) ['json', 'text'].forEach(function (k) {
        var f = R[k]; if (typeof f !== 'function') return;
        rawBody[k] = f; R[k] = function () { var p = f.apply(this, arguments); return done ? p : hold(p); };
      });
    }
    // a script or style sheet the page adds (the readings of the Mass come so) is waited for, and a moment after it, as the
    // page draws itself again a little after such a file comes
    var file = function (n) {
      if (!(n.tagName === 'SCRIPT' && n.src && n.async) && !(n.tagName === 'LINK' && /stylesheet/.test(n.rel))) return;   // (one added by a script: those in the page are read before it is)
      hold(new Promise(function (ok) { var go = function () { setTimeout(ok, 50); }; n.addEventListener('load', go); n.addEventListener('error', go); }));
    };
    // a change on the screen holds it one frame more (a chant of the Mass waiting to be drawn has its own mark, .chant-wait,
    // and the chants drawn below the screen while the first one is read do not hold it)
    if (window.MutationObserver) {
      mo = new MutationObserver(function (rs) {
        for (var i = 0; i < rs.length; i++) {
          for (var j = 0; j < rs[i].addedNodes.length; j++) if (rs[i].addedNodes[j].nodeType === 1) file(rs[i].addedNodes[j]);
          var t = rs[i].target; if (t.nodeType !== 1) t = t.parentNode;
          if (!t || c.contains(t) || (t.closest && t.closest('[data-ln]'))) continue;
          if (moved.length > 80) changed = true; else moved.push(t);
        }
      });
      mo.observe(document.documentElement, {childList: true, subtree: true, attributes: true, characterData: true});
    }
    if (!read) document.addEventListener('DOMContentLoaded', function () { read = true; changed = true; });
    // the three faces of the text that every page uses are read now, while the page is still being made, and not only
    // when its text is first laid out (the Office's Hour waited for them after it came)
    if (document.fonts && document.fonts.load) ['16px "Cormorant Garamond"', 'italic 16px "Cormorant Garamond"', '600 16px "Cormorant Garamond"'].forEach(function (f) { document.fonts.load(f).catch(function () {}); });
    var seen = function (x) { var r = x.getBoundingClientRect(); return r.height > 0 && r.bottom > 0 && r.top < window.innerHeight; };
    // (a chant on the screen still being drawn, when all else is there, is waited for a quarter of a second at most: its box
    // already has its staves and its height, so it is drawn in place as the curtain rises, as it was before, on a slow phone)
    // (and something on the screen that changes in every frame, a moving thing drawn by a script, holds it eight frames at most)
    var rest = 0, moving = 0;
    var drawn = function () {
      var i, w = moved, fresh = changed; moved = []; changed = false;
      for (i = 0; !fresh && i < w.length; i++) if (w[i].isConnected !== false && seen(w[i])) fresh = true;
      if (!read || busy > 0 || (document.fonts && document.fonts.status === 'loading')) { rest = 0; moving = 0; return false; }
      moving = fresh ? moving + 1 : 0;
      if (moving && moving < 8) { rest = 0; return false; }
      for (i = 0; i < document.images.length; i++) if (!document.images[i].complete && seen(document.images[i])) { rest = 0; return false; }
      w = document.querySelectorAll('.chant-wait');
      for (i = 0; i < w.length; i++) if (seen(w[i])) { if (!rest) rest = performance.now(); return performance.now() - rest > 250; }
      return true;
    };
    var check = function () { if (done) return; if (drawn()) up(); else requestAnimationFrame(check); };
    requestAnimationFrame(check);
    setTimeout(up, 3500);   // never kept covered
  })();
  // more room while reading (Joseph, 11 Dec 2026): on a phone or tablet the top bar slides away while the page is scrolled
  // down and comes back as soon as it is scrolled up, or near the top; never while a sheet, the search or the tour is open
  (function () {
    if (!window.matchMedia) return;
    var mq = matchMedia('(max-width: 999px)'), h = document.documentElement, last = window.scrollY, acc = 0, tick = false;
    function busy() { return document.querySelector('.srch:not([hidden]), .us-panel:not([hidden]), .sheet.open, .tour, .pt-curtain, .date-pop:not([hidden])'); }
    function upd() {
      tick = false;
      var y = window.scrollY, dy = y - last; last = y;
      if (!mq.matches || y < 90 || busy()) { h.classList.remove('hdr-off'); acc = 0; return; }
      acc = (acc > 0) === (dy > 0) ? acc + dy : dy;
      if (acc > 24) h.classList.add('hdr-off'); else if (acc < -12) h.classList.remove('hdr-off');
    }
    window.addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(upd); } }, {passive: true});
  })();
  // your place (Joseph, 11 Dec 2026): in an Hour of the Office, the Mass or Holy Week, how far down the page you were is kept
  // for half a day, and a page opened again goes back there once it is drawn (unless you have already moved). The last such
  // place you left part-way through is offered on Today ("Continue", js/today.js).
  (function () {
    if (!/(office|index|holyweek)\.html$|\/$/.test(location.pathname) || /[?&](embed|print|autoprint|b)=/.test(location.search)) return;
    if (document.body && document.body.classList.contains('pg-today')) return;
    var day = new Date(), dk = day.getFullYear() + '-' + (day.getMonth() + 1) + '-' + day.getDate();
    function key() { return 'place:' + location.pathname.split('/').pop() + (location.hash || '#' + dk); }
    var saveT = 0, restored = false, t0 = Date.now();
    function save() {
      var y = window.scrollY, H = document.documentElement.scrollHeight - window.innerHeight;
      if (!restored && Date.now() - t0 < 4000) return;   // (not while the page is still coming and being put back)
      try {
        localStorage.setItem(key(), JSON.stringify({y: Math.round(y), t: Date.now()}));
        var pct = H > 0 ? y / H : 0, label = (document.title || '').split(' — ')[0];
        if (pct > .04 && pct < .92 && label) localStorage.setItem('lastPlace', JSON.stringify({href: location.pathname.split('/').pop() + location.hash, label: label, pct: Math.round(pct * 100), t: Date.now()}));
        else if (pct >= .92) { var lp = JSON.parse(localStorage.getItem('lastPlace') || 'null'); if (lp && lp.href === location.pathname.split('/').pop() + location.hash) localStorage.removeItem('lastPlace'); }
      } catch (e) {}
    }
    window.addEventListener('scroll', function () { clearTimeout(saveT); saveT = setTimeout(save, 400); }, {passive: true});
    var p = null; try { p = JSON.parse(localStorage.getItem(key()) || 'null'); } catch (e) {}
    if (!p || p.y < 200 || Date.now() - p.t > 12 * 3600e3) { restored = true; return; }
    var tries = 0;
    (function wait() {
      if (window.scrollY > 60) { restored = true; return; }   // the reader has moved: leave them there
      var ready = !document.querySelector('.o-skel, #mass > p.loading, .o-loading') && document.documentElement.scrollHeight >= p.y + window.innerHeight * .6;
      if (ready) { window.scrollTo(0, p.y); restored = true; return; }
      if (++tries < 50) setTimeout(wait, 100); else restored = true;
    })();
  })();
  // back to a page from the browser's cache: no curtain left down
  window.addEventListener('pageshow', function (e) { if (e.persisted) Array.prototype.forEach.call(document.querySelectorAll('.pt-curtain'), function (x) { x.remove(); }); });
  window.addEventListener('pageshow', function () { document.documentElement.classList.remove('nav-wait'); try { sessionStorage.removeItem('vt'); } catch (e) {} });
  // a tour under way, on a page opened without the curtain (a reload)
  (function () {
    var st = tState(); if (!st || pageIdx() !== st.p || document.querySelector('.pt-curtain')) return;
    window.addEventListener('load', function () { if (!document.querySelector('.tour') && !document.querySelector('.pt-curtain')) setTimeout(function () { OPTour.run(st.p, st.s || 0, false); }, 600); });
  })();
  function feedback() {
    if (/emergency\.html$/.test(location.pathname)) return;   // nothing ever stands over the words for an emergency (Joseph, 21 Dec 2026)
    if (tState()) return;   // a tour under way
    if (/(office|index|holyweek)\.html$/.test(location.pathname)) return;   // nothing opens over a prayer (Joseph, 28 Dec 2026): what is new, the place and the feedback wait for another page
    // the first visit of all: the welcome, then the tour (the list of what is new is then not needed until the next one)
    var first = false; try { first = !localStorage.getItem('tourDone') && !localStorage.getItem('seenNew') && !localStorage.getItem('welDone'); } catch (e) {}
    // (on Today, where the site opens: a link to a Mass opened from outside is not taken away; not under automation)
    if (first && !navigator.webdriver && pageIdx() === 0 && !/[?&](embed|print|autoprint)=1/.test(location.search) && window.self === window.top) {
      try { sessionStorage.setItem('fbAsked', '1'); } catch (e) {}
      fetch('data/whatsnew.json', {cache: 'no-store'}).then(function (r) { return r.json(); }).then(function (W) { try { localStorage.setItem('seenNew', W.id); } catch (e) {} }).catch(function () {});
      setTimeout(function () { OPWelcome.open(true); }, 900);   // the welcome first: its last choice is the tour
      return;
    }
    whatsNew();   // the list of what is new, when there is a new one: the feedback card then waits for another visit
    // "Where are you?" once for those who opened the site before the welcome asked it (Joseph, 11 Dec 2026): a small card, on
    // a visit with nothing else showing; asked once only, answered or not (Settings, "Starting choices", has it again)
    var placeDue = false; try { placeDue = !localStorage.getItem('place') && !localStorage.getItem('placeAsked'); } catch (e) {}
    if (placeDue && !/[?&](embed|print|autoprint)=1/.test(location.search) && window.self === window.top) {
      setTimeout(function () { if (!newShown && !document.querySelector('.tour, .wel, #fbCard, .new-dlg') && !tState()) placeCard(); }, 2500);
      return;   // (no feedback card on the same visit)
    }
    // on every visit (Joseph, 3 Dec 2026, 23:40), once: closed, it stays closed until the site is next opened
    try { if (sessionStorage.getItem('fbAsked')) return; } catch (e) { return; }
    // ... but only on about one visit in four (Joseph, 11 Dec 2026: "only comes up maybe 25% of the time"): the roll is made
    // once a visit, and a visit that rolled against it is left alone to its end
    // ... and, closed or answered, not again for sixty days (24 Dec 2026, from the visitors' figures: closing this card was among the
    // most frequent taps on Today); Settings, Help has it always
    try { if (Date.now() - (+localStorage.getItem('fbLast') || 0) < 60 * 864e5) return; } catch (e) { return; }
    try { if (!sessionStorage.getItem('fbRoll')) sessionStorage.setItem('fbRoll', Math.random() < .25 ? 'ask' : 'no'); if (sessionStorage.getItem('fbRoll') !== 'ask') return; } catch (e) { return; }
    if (/[?&](embed|print|autoprint)=1/.test(location.search) || window.self !== window.top) return;
    setTimeout(function () {
      if (document.getElementById('fbCard') || newShown || document.querySelector('.tour, .wel') || tState()) return;
      try { localStorage.setItem('fbLast', String(Date.now())); } catch (e) {}
      var done = function () { try { sessionStorage.setItem('fbAsked', '1'); } catch (e) {} c.classList.add('fb-away'); setTimeout(function () { c.remove(); }, 260); };
      var c = document.createElement('aside');
      c.id = 'fbCard'; c.className = 'fb-card hide-print'; c.setAttribute('role', 'dialog'); c.setAttribute('aria-labelledby', 'fbTitle');
      c.innerHTML = '<button type="button" class="fb-x" aria-label="Close">×</button>' +
        '<h2 id="fbTitle">Your feedback</h2>' +
        '<p>How are you finding dominicanrite.com? Tell me what you like, what you would change, and what you would like added.</p>' +
        '<div class="fb-row"><a class="fb-yes">Send feedback</a><button type="button" class="fb-no">Not now</button></div>';
      var yes = c.querySelector('.fb-yes');
      yes.href = 'mailto:' + MAIL + '?subject=' + encodeURIComponent('Feedback on dominicanrite.com') + '&body=' + encodeURIComponent('What I like, what I would change, what I would like added:\n\n');
      yes.addEventListener('click', function () { setTimeout(done, 100); });
      c.querySelector('.fb-x').addEventListener('click', done);
      c.querySelector('.fb-no').addEventListener('click', done);
      document.addEventListener('keydown', function esc(e) { if (e.key === 'Escape' && document.getElementById('fbCard')) { done(); document.removeEventListener('keydown', esc); } });
      document.body.appendChild(c);
      requestAnimationFrame(function () { c.classList.add('fb-in'); });
    }, 4000);
  }
  function placeCard() {
    try { localStorage.setItem('placeAsked', '1'); } catch (e) {}
    var c = document.createElement('aside');
    c.id = 'plcCard'; c.className = 'fb-card plc-card hide-print'; c.setAttribute('role', 'dialog'); c.setAttribute('aria-labelledby', 'plcTitle');
    c.innerHTML = '<button type="button" class="fb-x" aria-label="Close">×</button><h2 id="plcTitle">Where are you?</h2>' +
      '<p>For your booklets’ paper and your country’s own feasts. It stays on this device.</p>' +
      '<button type="button" class="wel-loc"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/></svg><b>Use my location</b></button>' +
      '<p class="wel-locmsg" aria-live="polite"></p><select class="wel-pick" aria-label="Or choose your country"><option value="">Loading the countries…</option></select>' +
      '<div class="fb-row"><button type="button" class="fb-yes plc-ok">Done</button><button type="button" class="fb-no">Not now</button></div>';
    var pick = c.querySelector('.wel-pick'), msg = c.querySelector('.wel-locmsg'), PD = null;
    var done = function () { c.classList.add('fb-away'); setTimeout(function () { c.remove(); }, 260); };
    OPPlace.data(function (D) { PD = D; if (D) OPPlace.fill(pick, D); });
    c.querySelector('.wel-loc').addEventListener('click', function () { msg.textContent = 'Finding you…';
      OPPlace.locate(function (o, m) { if (!o) { msg.textContent = m; return; } pick.value = o.cc; msg.textContent = 'Now: ' + o.name + ', from your location'; setTimeout(done, 1400); }); });
    c.querySelector('.plc-ok').addEventListener('click', function () { if (PD && pick.value && !(OPPlace.get() && OPPlace.get().cc === pick.value)) OPPlace.set(OPPlace.from(PD, pick.value, '', 'pick')); done(); });
    c.querySelector('.fb-x').addEventListener('click', done); c.querySelector('.fb-no').addEventListener('click', done);
    document.body.appendChild(c);
    requestAnimationFrame(function () { c.classList.add('fb-in'); });
  }
  if (document.readyState !== 'loading') feedback(); else document.addEventListener('DOMContentLoaded', feedback);

  // ---- the keyboard, for every window and every row of choices at once (28 Dec 2026, Joseph: "Full focus trap, Escape to close, proper ARIA, keyboard navigation"):
  // Tab stays inside the window that is open; in a row of choices the arrows go from one to the next, and Tab passes the row in one step
  (function () {
    var tab = 0, seen = function (e) { var r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1 && getComputedStyle(e).visibility !== 'hidden'; };
    function room() { var w = Array.prototype.filter.call(document.querySelectorAll('[role="dialog"][aria-modal="true"]'), function (e) { return !e.hidden && seen(e) && e.tagName !== 'DIALOG'; }); return w[w.length - 1]; }
    function stops(w) { return Array.prototype.filter.call(w.querySelectorAll('a[href], button, input, select, textarea, summary, [tabindex]'), function (e) { return !e.disabled && e.tabIndex >= 0 && seen(e); }); }
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Tab') {
        tab = Date.now(); var w = room(); if (!w) return; var L = stops(w); if (!L.length) return;
        var a = document.activeElement, i = L.indexOf(a), out = !w.contains(a);
        if (out || (e.shiftKey ? i <= 0 && a !== L[1] : i === L.length - 1)) { e.preventDefault(); L[e.shiftKey ? L.length - 1 : 0].focus(); }
        return;
      }
      var r = e.target.closest && e.target.closest('[role="radio"]'), g = r && r.closest('[role="radiogroup"]'), k = {ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1}[e.key];
      if (!g || !k || e.ctrlKey || e.metaKey || e.altKey) return;
      var R = Array.prototype.filter.call(g.querySelectorAll('[role="radio"]'), function (x) { return !x.disabled && seen(x); }), n = R[(R.indexOf(r) + k + R.length) % R.length]; if (!n || n === r) return;
      e.preventDefault(); n.tabIndex = 0; n.focus(); n.click(); one(g);
    });
    function one(g) { var R = g.querySelectorAll('[role="radio"]'), on = g.querySelector('[role="radio"][aria-checked="true"]'); if (on) Array.prototype.forEach.call(R, function (x) { x.tabIndex = x === on ? 0 : -1; }); return on; }
    document.addEventListener('focusin', function (e) {
      var r = e.target.closest && e.target.closest('[role="radio"]'), g = r && r.closest('[role="radiogroup"]'); if (!g || Date.now() - tab > 80 || (e.relatedTarget && g.contains(e.relatedTarget))) return;
      var on = one(g); if (on && on !== r) on.focus();
    });
  })();

  // the Options sheet (gear in the top bar)
  function sheetWire() {
    var g = document.getElementById('gear'), sh = document.getElementById('sheet'), bk = document.getElementById('sheetBack'), x = document.getElementById('sheetX');
    if (!g || !sh) return;
    var ed = document.getElementById('chkEdit'), es = ed && !OPPref.get('tools') && ed.closest('.sh-sec'); if (es) es.hidden = true;   // (Settings, Contributor tools)
    if (!sh.querySelector('.side-foot')) {
      var f = document.createElement('p'); f.className = 'side-foot';
      f.innerHTML = 'For private devotion and reference, not an authoritative liturgical text. A private project, not affiliated with the Order of Preachers. <a href="about.html">About</a>';
      sh.appendChild(f);
    }
    // speed-qol G: the sheet slides in from the right and its backdrop fades, and both go out the same way before the sheet is
    // hidden. Transform and opacity only, so the compositor runs it without laying the page out again; a press while it is
    // still moving turns it back from where it is. Off with "animations off" (html.no-anim) and the device's reduced motion.
    var shOpen = !sh.hidden, shAnim = null;
    function shMove(open, done) {
      var still = document.documentElement.classList.contains('no-anim') || !sh.animate || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
      if (shAnim && shAnim[0].playState === 'running') shAnim.forEach(function (a) { a.reverse(); });
      else if (still) { shAnim = null; done(); return; }
      else {
        var o = {duration: open ? 280 : 230, easing: open ? 'cubic-bezier(.2,.8,.2,1)' : 'cubic-bezier(.4,0,.7,.2)', fill: 'both'};
        shAnim = [sh.animate([{transform: open ? 'translateX(100%)' : 'none'}, {transform: open ? 'none' : 'translateX(100%)'}], o)];
        if (bk) shAnim.push(bk.animate([{opacity: open ? 0 : 1}, {opacity: open ? 1 : 0}], o));
      }
      var mine = shAnim;
      mine[0].onfinish = function () { if (shAnim !== mine) return; done(); mine.forEach(function (a) { a.cancel(); }); shAnim = null; };
    }
    function set(open) {
      if (open === shOpen) return;
      shOpen = open; g.setAttribute('aria-expanded', open);
      document.body.classList.toggle('sheet-open', open);
      if (open) { sh.hidden = false; if (bk) bk.hidden = false; sh.setAttribute('tabindex', '-1'); try { sh.focus({preventScroll: true}); } catch (e) { sh.focus(); } shMove(true, function () {}); }
      else { g.focus(); shMove(false, function () { sh.hidden = true; if (bk) bk.hidden = true; }); }
    }
    g.addEventListener('click', function () { set(!shOpen); });
    if (x) x.addEventListener('click', function () { set(false); });
    if (bk) bk.addEventListener('click', function () { set(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && shOpen) set(false); });
    // choosing a day closes the sheet, so the Mass or Hour is seen at once
    sh.addEventListener('change', function (e) { if (e.target.id === 'date' || e.target.id === 'selMass') setTimeout(function () { set(false); }, 120); });
    sh.addEventListener('click', function (e) { if (e.target.closest('.cal-day, .alt')) setTimeout(function () { set(false); }, 120); });
  }
  if (document.readyState !== 'loading') sheetWire(); else document.addEventListener('DOMContentLoaded', sheetWire);

  // Night: as the device is (Joseph, 4 Dec 2026: "dark mode should be toggled by the device that the user is in and whether it
  // is on dark mode"): the page follows the device's own setting, and changes with it while open. (A booklet stays on paper.)
  var darkQ = window.matchMedia ? matchMedia('(prefers-color-scheme: dark)') : null;
  function theme() { return darkQ && darkQ.matches && !/[?&]b=/.test(location.search) ? 'dark' : 'light'; }
  function applyTheme(t) { if (t === 'dark') document.documentElement.setAttribute('data-theme', 'dark'); else document.documentElement.removeAttribute('data-theme'); }
  // the phone browser's own bar follows the site's bars: cream by day, the night card colour by night
  function themeColor() {
    var m = document.querySelector('meta[name="theme-color"]');
    if (m) m.setAttribute('content', document.documentElement.getAttribute('data-theme') === 'dark' ? '#18140f' : '#F1EADD');
  }
  if (!/booklet\.html$/.test(location.pathname) || !/[?&]b=/.test(location.search)) applyTheme(theme());
  themeColor();
  try { new MutationObserver(themeColor).observe(document.documentElement, {attributes: true, attributeFilter: ['data-theme']}); } catch (e) {}
  if (darkQ) { var onDark = function () { applyTheme(theme()); }; if (darkQ.addEventListener) darkQ.addEventListener('change', onDark); else if (darkQ.addListener) darkQ.addListener(onDark); }
  try { localStorage.removeItem('theme'); } catch (e) {}

  // Tap the date at the head of the page: a month calendar opens under it (sets the Options date field, so each page handles it)
  function datePopWire() {
    var lab = document.getElementById('dayDate') || document.getElementById('dayMeta') || document.getElementById('odPick');   // (odPick: the Daily Ordo)
    var input = document.getElementById('date') || document.getElementById('odDate');
    if (!lab || !input || !window.OPCal || !lab.closest('.daybar, .od-bar')) return;
    lab.setAttribute('role', 'button'); lab.setAttribute('tabindex', '0'); lab.classList.add('day-pick');
    lab.title = 'Choose a day';
    var pop = document.createElement('div'); pop.className = 'date-pop'; pop.hidden = true; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', 'Choose a day');
    var calBox = document.createElement('div'); pop.appendChild(calBox);
    var todayB = document.createElement('button'); todayB.type = 'button'; todayB.className = 'date-today'; todayB.textContent = 'Today'; pop.appendChild(todayB);
    lab.closest('.daybar, .od-bar').appendChild(pop);
    var cal = null;
    function cur() { var v = input.value; if (/^\d{4}-\d\d-\d\d$/.test(v)) { var p = v.split('-').map(Number); return new Date(p[0], p[1] - 1, p[2]); } return new Date(); }
    function pick(d) {
      input.value = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
      input.dispatchEvent(new Event('change', {bubbles: true}));
      close();
    }
    function dot(d) {
      var P = window.ProprOP; if (!P || !P.massesOf) return '';
      try { var w = P.massesOf(d).win, c = w ? P.massColor(w, d) : ''; return c === 'black' ? '#7a7a7a' : ({white: '#ffffff', red: '#b3313d', green: '#5f8f5f', violet: '#6a3d8f', rose: '#d98aa6'}[c] || ''); } catch (e) { return ''; }
    }
    function open() {
      if (!cal) cal = window.OPCal(calBox, {date: cur(), onPick: pick, dot: dot}); else cal.set(cur());
      pop.hidden = false; lab.setAttribute('aria-expanded', 'true');
      var f = pop.querySelector('.cal-day.sel') || pop.querySelector('.cal-day'); if (f) f.focus();
    }
    function close() { pop.hidden = true; lab.setAttribute('aria-expanded', 'false'); }
    lab.addEventListener('click', function () { pop.hidden ? open() : close(); });
    lab.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pop.hidden ? open() : close(); } });
    todayB.addEventListener('click', function () { pick(new Date()); });
    // (a tap on ‹ or › redraws the month, so the button tapped is no longer in the page when the tap reaches here: it is not
    //  a tap outside, and the calendar stays open; before this the month could not be changed, Joseph, 11 Dec 2026)
    document.addEventListener('click', function (e) { if (!pop.hidden && e.target.isConnected && !pop.contains(e.target) && e.target !== lab && !lab.contains(e.target)) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !pop.hidden) { close(); lab.focus(); } });
  }
  if (document.readyState !== 'loading') datePopWire(); else document.addEventListener('DOMContentLoaded', datePopWire);
})();

/* One header and one language switch on every page (Mass, Office, Holy Week, Rubrics, Prayers, About) */
(function () {
  // The menu, the Library's row and the foot stand in the pages themselves, written there from one list by tools/shell/build_shell.py (28 Dec 2026,
  // Joseph: "one shared navigation component/partial used identically on every page"). Here they only learn to work.
  // the computer's side menu folds to a strip of icons (Joseph, 3 Dec 2026); remembered on the device
  var RKEY = 'railCollapsed';
  function railClosed() { try { var v = localStorage.getItem(RKEY); return v === '1' || (v === null && /office\.html$/.test(location.pathname)); } catch (e) { return false; } }   // (the Office starts with it folded: Joseph, 28 Dec 2026)
  document.documentElement.classList.toggle('rail-closed', railClosed());
  function wire() {
    var top = document.querySelector('.top'), rb = document.getElementById('railBtn');
    if (rb) {
      var railMark = function () { var c = document.documentElement.classList.contains('rail-closed'); rb.setAttribute('aria-expanded', c ? 'false' : 'true'); rb.title = c ? 'Show the menu' : 'Fold the menu'; rb.setAttribute('aria-label', rb.title); };
      railMark();
      rb.addEventListener('click', function () {
        var main = document.getElementById('mass'), w0 = main ? main.clientWidth : 0;
        var c = !document.documentElement.classList.contains('rail-closed');
        // speed-qol G: the page takes its new place in one step, laid out once, and glides there by a transform while the rail
        // folds beside it; animating the page's padding laid the whole Mass, chant and all, out again on every frame
        var still = document.documentElement.classList.contains('no-anim') || !document.body.animate || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
        var flow = still ? [] : Array.prototype.filter.call(document.body.children, function (k) {
          var cs = getComputedStyle(k); return cs.position === 'static' && cs.display !== 'none' && cs.transform === 'none' && !/^(SCRIPT|STYLE|LINK|TEMPLATE)$/.test(k.tagName);
        }).map(function (k) { return [k, k.getBoundingClientRect().left]; });
        document.documentElement.classList.toggle('rail-closed', c);
        try { localStorage.setItem(RKEY, c ? '1' : '0'); } catch (e) {}
        railMark();
        flow.forEach(function (f) { var dx = f[1] - f[0].getBoundingClientRect().left; if (Math.abs(dx) > 1) f[0].animate([{transform: 'translateX(' + dx + 'px)'}, {transform: 'none'}], {duration: 240, easing: 'cubic-bezier(.2,.8,.2,1)'}); });
        // the Mass's chants are laid out to the width of the column: drawn again when the column has changed
        setTimeout(function () { if (main && main.children.length && Math.abs(main.clientWidth - w0) > 30 && window.ProprOP && ProprOP.redraw) ProprOP.redraw(); }, 260);
      });
    }
    // the rites and the blessings are one page: the half that is shown is lit in its row, and the row is there on the two front pages only
    var two = document.querySelector('.rt-tabs');
    if (two) {
      var half = function () { var h = location.hash, bl = /^#blessings$/.test(h), on = bl || !h || h === '#rites'; two.hidden = !on;
        [0, 1].forEach(function (i) { if ((i === 1) === bl) two.children[i].setAttribute('aria-current', 'page'); else two.children[i].removeAttribute('aria-current'); }); };
      half(); window.addEventListener('hashchange', half);
    }
    // past the menu, for the keyboard: to the text itself, and the address stays as it is (the Office and the Mass read theirs)
    var skip = document.querySelector('.skip');
    if (skip) skip.addEventListener('click', function (e) {
      e.preventDefault(); var m = document.getElementById(skip.getAttribute('href').slice(1)); if (!m) return;
      if (!m.hasAttribute('tabindex')) m.setAttribute('tabindex', '-1'); m.focus({preventScroll: true}); m.scrollIntoView({block: 'start'});
    });
    // the language switch, under the title of the page
    var old = document.querySelector('.pg-own .en-toggle');
    var seg = document.querySelector('.seg[data-lang]');
    if (old && !seg) {
      seg = document.createElement('div'); seg.className = 'seg'; seg.setAttribute('data-lang', ''); seg.setAttribute('role', 'radiogroup'); seg.setAttribute('aria-label', 'Language');
      seg.innerHTML = OPLang.names.map(function (x) { return '<button type="button" role="radio" data-v="' + x[0] + '">' + x[1] + '</button>'; }).join('');
      var bar = document.createElement('div'); bar.className = 'pagebar hide-print'; bar.appendChild(seg);
      var slot = document.getElementById('hwbar') || document.getElementById('hours');
      if (slot && slot.id === 'hwbar') slot.insertBefore(seg, slot.firstChild);
      else if (slot) slot.parentNode.insertBefore(bar, slot);
      else { var db = document.querySelector('.daybar'); if (db) db.parentNode.insertBefore(bar, db.nextSibling); }
    }
    if (old) old.remove();
    if (!seg || !window.OPLang) return;
    var mark = function () { var v = window.OPLang.get(); Array.prototype.forEach.call(seg.children, function (b) { var on = b.getAttribute('data-v') === v; b.classList.toggle('on', on); b.setAttribute('aria-checked', on); }); };
    mark();
    if (!seg.hasAttribute('data-wired')) {
      seg.setAttribute('data-wired', '');
      seg.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; window.OPLang.set(b.getAttribute('data-v')); });
    }
    document.addEventListener('oplang', mark);
  }
  if (document.readyState !== 'loading') wire(); else document.addEventListener('DOMContentLoaded', wire);

  // the Emergency Rites: Back goes where one came from, and the head says whether the page is kept for use without a connection (it is kept with the site
  // itself, sw.js SHELL, on the first visit to any page; looked at in the phone's own store, never supposed)
  (function () {
    var e = document.getElementById('emOff'), b = document.querySelector('.em-back'); if (!e || !b) return;
    b.addEventListener('click', function (x) { var r = ''; try { r = new URL(document.referrer).origin; } catch (y) {} if (r === location.origin && history.length > 1) { x.preventDefault(); history.back(); } });
    var say = function (ok, t) { e.textContent = t; e.classList.toggle('ok', ok); }, n = 0;
    var look = function () {
      if (!('caches' in window)) return say(false, 'Needs a connection');
      caches.match(new URL('emergency.html', location.href).href, {ignoreSearch: true}).then(function (r) { if (r) return say(true, 'Offline ready'); say(false, 'Not saved yet'); if (n++ < 20) setTimeout(look, 3000); }, function () { say(false, 'Needs a connection'); });
    };
    look();
  })();
  // the foot of every page (tools/shell/build_shell.py): its two buttons
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.site-foot [data-do]'); if (!b) return;
    if (b.getAttribute('data-do') === 'new') { if (window.OPNew) OPNew.show(); } else { var r = document.getElementById('reportBtn'); if (r) r.click(); }
  });

  // A page that its scripts build (Today, the Mass, Holy Week, the Ordo) is shown when it is built, not while it is being built
  // (24 Dec 2026, from the visitors' figures: the page jumped under the reader on half the visits from a computer). The head
  // of the page puts html.wait on; the menu stands meanwhile, and after twelve seconds the page is shown as it is.
  (function () {
    var h = document.documentElement, n = 0, k = 0;
    if (!h.classList.contains('wait')) return;
    function look() {
      var m = document.getElementById('mass');
      if (m && !(m.firstElementChild && !m.querySelector(':scope > .loading')) && n++ < 150) { setTimeout(look, 30); return; }
      // (on a first visit the chants' files come a moment after the page: until the first three have their room, for half a second at most)
      if (m && k++ < 16 && Array.prototype.slice.call(m.querySelectorAll('.chant'), 0, 3).some(function (c) { return !c.style.minHeight && !c.querySelector('svg'); })) { setTimeout(look, 30); return; }
      requestAnimationFrame(function () { setTimeout(function () { h.classList.remove('wait'); }, 0); });
    }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', look); else look();
  })();

  // Cloudflare Web Analytics: anonymous page counts, no cookies (see About). Added here so that every page that loads ui.js
  // is counted without editing each page; not on a local copy.
  (function () {
    if (!/^(www\.)?dominicanrite\.com$/.test(location.hostname) || document.querySelector('script[data-cf-beacon]')) return;
    var s = document.createElement('script'); s.defer = true; s.src = 'https://static.cloudflareinsights.com/beacon.min.js';
    s.setAttribute('data-cf-beacon', '{"token": "526dd2ddf79f492ab8d98e1598f6d9ed"}');
    document.head.appendChild(s);
  })();

  // ---- offline: a small mark while there is no connection (Joseph, 3 Dec 2026: "Save for offline")
  function offMark() {
    var m = document.getElementById('offMark');
    if (navigator.onLine) { if (m) m.remove(); return; }
    if (m) return;
    m = document.createElement('div'); m.id = 'offMark'; m.className = 'off-mark hide-print'; m.setAttribute('role', 'status');
    var kept = OPOffline.saved(); m.textContent = kept === 'all' ? 'Offline · the whole site is saved' : kept ? 'Offline · the next two weeks are saved' : 'Offline · pages you have opened still work';
    document.body.appendChild(m);
  }
  window.addEventListener('online', offMark); window.addEventListener('offline', offMark);

  // ---- the site as an app (Joseph, 3 Dec 2026, 23:58: "add a download entire website button so people can bookmark it on a
  // phone and kinda treat like an app"): add it to the home screen (the browser's own install, or the steps on an iPhone),
  // and keep files for use without a connection
  var deferred = null;
  window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); deferred = e; });
  function lsGet(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  function lsSet(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  // what is kept, and the card in Settings: js/offline.js, loaded only where it is wanted
  var OPOffline = window.OPOffline = {
    standalone: function () { return (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true; },
    ios: function () { return /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1); },
    level: function () { var v = lsGet('offlineAll'); return v === '2w' ? '2w' : v ? 'all' : ''; },      // (a date: kept by the button of 3 Dec 2026)
    saved: function () { return OPOffline.level() && lsGet('offlineV') ? OPOffline.level() : ''; },
    install: function () {
      if (deferred) { var p = deferred; deferred = null; p.prompt(); return p.userChoice.then(function (c) { return c && c.outcome === 'accepted' ? 'installed' : 'dismissed'; }); }
      return Promise.resolve(OPOffline.ios() ? 'ios' : 'other');
    },
    load: function () {
      return OPOffline.ready || (OPOffline.ready = new Promise(function (ok, no) { var s = document.createElement('script'); s.src = 'js/offline.js'; s.onload = ok; s.onerror = function () { OPOffline.ready = null; no(); }; document.head.appendChild(s); }));
    }
  };
  // something is kept: when the site has a new version, or the day has changed, what is new is fetched quietly, a moment after the page stands
  window.addEventListener('load', function () {
    if (!OPOffline.level() || !('caches' in window) || !navigator.onLine || (navigator.connection && navigator.connection.saveData) || window !== window.top) return;
    setTimeout(function () {
      caches.keys().then(function (ks) {
        var v = ks.filter(function (k) { return /^propria-v\d+$/.test(k); }).sort(function (a, b) { return b.slice(9) - a.slice(9); })[0], t = new Date(), day = t.getFullYear() + '-' + ('0' + (t.getMonth() + 1)).slice(-2) + '-' + ('0' + t.getDate()).slice(-2);
        if (v && v === lsGet('offlineV') && (OPOffline.level() === 'all' || lsGet('offlineDay') === day)) return;
        var seen = ''; try { seen = sessionStorage.getItem('offSeen'); sessionStorage.setItem('offSeen', v + day); } catch (e) {}
        if (seen === v + day && lsGet('offlineV')) return;
        OPOffline.load().then(function () { OPOffline.run(); }).catch(function () {});
      }).catch(function () {});
    }, 4000);
  });
  if (document.readyState !== 'loading') offMark(); else document.addEventListener('DOMContentLoaded', offMark);

  // a new version of the site has been installed (sw.js): offer to reload, once (speed: pages come from the cache, 3 Dec 2026)
  (function () {
    if (!('serviceWorker' in navigator) || location.protocol === 'file:') return;
    var had = !!navigator.serviceWorker.controller, shown = false;
    window.addEventListener('load', function () { navigator.serviceWorker.register('sw.js').catch(function () {}); });
    navigator.serviceWorker.addEventListener('controllerchange', function () {
      if (!had || shown) return; shown = true;
      // a bar at the top, tap anywhere on it (Joseph, 3 Dec 2026: "Update banner"): a page left open, or the app on the home
      // screen, looks again for a new version whenever it comes back to the screen and every half hour
      var t = document.createElement('button'); t.type = 'button'; t.className = 'sw-toast hide-print'; t.setAttribute('role', 'status');
      t.innerHTML = '<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path d="M20 12a8 8 0 1 1-2.5-5.8M20 3v4.5h-4.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><b>New version</b><span>Reload</span>';
      t.addEventListener('click', function () { location.reload(); });
      document.body.appendChild(t);
      setTimeout(function () { t.classList.add('on'); }, 30);
    });
    var check = function () { navigator.serviceWorker.getRegistration().then(function (r) { if (r) r.update().catch(function () {}); }); };
    document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') check(); });
    setInterval(check, 30 * 60 * 1000);
  })();
})();

/* the bars pinned under the top bar (the Hours on the Office page, the parts on the Mass page) sit exactly at its foot:
   measure it, on every page and whenever it can change size (Joseph, 11 Dec 2026: a gap showed between them on the iPhone) */
(function () {
  function setTop() {
    var t = document.querySelector('.top'); if (!t) return;
    var h = t.getBoundingClientRect().height; if (h > innerHeight / 2) h = 0;   // on a computer .top is the column at the side: nothing is pinned over the page, and a link to a place stopped a whole screen above it
    document.documentElement.style.setProperty('--toph', h + 'px');
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', setTop); else setTop();
  window.addEventListener('load', setTop); window.addEventListener('resize', setTop); window.addEventListener('orientationchange', setTop);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(setTop);
})();
