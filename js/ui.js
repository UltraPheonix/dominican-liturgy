/* Shared by the Mass and Office pages: how the English is shown.
   'tap'  : Latin only; tap a passage to show (or hide) its English   (default)
   'both' : English with the Latin (beside it on wide screens)
   'en'   : English only where there is a translation */
(function () {
  var KEY = 'enMode';
  function get() {
    try {
      var v = localStorage.getItem(KEY);
      if (v === 'both' || v === 'en') return v;   // three settings (Joseph, 3 Dec 2026): all Latin / English under each line / all English
    } catch (e) {}
    return 'tap';
  }
  function apply(m) {
    var b = document.body; if (!b) return;
    b.classList.remove('en-tap', 'en-both', 'en-only');
    b.classList.add(m === 'both' ? 'en-both' : m === 'en' ? 'en-only' : 'en-tap');
  }
  window.OPLang = {
    get: get,
    set: function (m) {
      try { localStorage.setItem(KEY, m); } catch (e) {}
      apply(m);
      document.dispatchEvent(new CustomEvent('oplang', {detail: m}));
    },
    apply: function () { apply(get()); }
  };
  // the EN switch at the top of the column: off = Latin, tap for English; on = Latin and English
  function wire() {
    apply(get());
    Array.prototype.forEach.call(document.querySelectorAll('.en-toggle'), function (t) {
      var mark = function () { var on = get() !== 'tap'; t.classList.toggle('on', on); t.setAttribute('aria-pressed', on); t.title = on ? 'Hide the English (tap a passage to show it)' : 'Show the English with the Latin'; };
      mark();
      t.addEventListener('click', function () { window.OPLang.set(get() === 'tap' ? 'both' : 'tap'); mark(); });
    });
  }
  if (document.readyState !== 'loading') wire(); else document.addEventListener('DOMContentLoaded', wire);

  // English on tap: the smallest passage that has a translation opens or closes
  var PAIR = '.o-lp, .o-pair, .r-cols, .m-pair, .o-sec';
  document.addEventListener('click', function (e) {
    if (!document.body.classList.contains('en-tap')) return;
    if (e.target.closest('a, button, summary, select, input, label, textarea, .no-tap')) return;
    var s = window.getSelection && String(window.getSelection());
    if (s) return;
    var p = e.target.closest(PAIR);
    while (p && !p.querySelector('.o-en, .o-tr, .en-text, .m-tr')) p = p.parentElement && p.parentElement.closest(PAIR);
    if (!p) return;
    p.classList.toggle('show-en');
  });

  // Report an error: a small button always at the foot of the screen
  var MAIL = 'jcampion@friars.providence.edu';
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
    d.innerHTML = '<h2 id="reportTitle">Report an error</h2>' +
      '<p>If you find a mistake in the text, the chant, the rubrics or the calendar, or something that does not work, please write to</p>' +
      '<p class="report-mail"><a id="reportMail"></a></p>' +
      '<p class="report-small">Please say which page and day, and what is wrong. A link to this page is added to the email for you.</p>' +
      '<div class="report-row"><a class="report-go" id="reportGo">Write an email</a><button type="button" id="reportCopy">Copy address</button><button type="button" id="reportClose">Close</button></div>';
    document.body.appendChild(b); document.body.appendChild(d);
    var mail = d.querySelector('#reportMail'); mail.textContent = MAIL; mail.href = 'mailto:' + MAIL;
    b.addEventListener('click', function () {
      var t = (document.querySelector('h1') || {}).textContent || document.title;
      d.querySelector('#reportGo').href = 'mailto:' + MAIL + '?subject=' + encodeURIComponent('Error on dominicanrite.com: ' + t.trim()) +
        '&body=' + encodeURIComponent('Page: ' + location.href + '\n\nWhat is wrong:\n\n');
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
  function feedback() {
    // on every visit (Joseph, 3 Dec 2026, 23:40), once: closed, it stays closed until the site is next opened
    try { if (sessionStorage.getItem('fbAsked')) return; } catch (e) { return; }
    if (/[?&](embed|print|autoprint)=1/.test(location.search) || window.self !== window.top) return;
    setTimeout(function () {
      if (document.getElementById('fbCard')) return;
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
  if (document.readyState !== 'loading') feedback(); else document.addEventListener('DOMContentLoaded', feedback);

  // the Options sheet (gear in the top bar)
  function sheetWire() {
    var g = document.getElementById('gear'), sh = document.getElementById('sheet'), bk = document.getElementById('sheetBack'), x = document.getElementById('sheetX');
    if (!g || !sh) return;
    if (!sh.querySelector('.side-foot')) {
      var f = document.createElement('p'); f.className = 'side-foot';
      f.innerHTML = 'For private devotion and reference, not an authoritative liturgical text. A private project, not affiliated with the Order of Preachers. <a href="about.html">About</a>';
      sh.appendChild(f);
    }
    function set(open) {
      sh.hidden = !open; if (bk) bk.hidden = !open; g.setAttribute('aria-expanded', open);
      document.body.classList.toggle('sheet-open', open);
      if (open) { sh.setAttribute('tabindex', '-1'); sh.focus(); }
      else g.focus();
    }
    g.addEventListener('click', function () { set(sh.hidden); });
    if (x) x.addEventListener('click', function () { set(false); });
    if (bk) bk.addEventListener('click', function () { set(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !sh.hidden) set(false); });
    // choosing a day closes the sheet, so the Mass or Hour is seen at once
    sh.addEventListener('change', function (e) { if (e.target.id === 'date' || e.target.id === 'selMass') setTimeout(function () { set(false); }, 120); });
    sh.addEventListener('click', function (e) { if (e.target.closest('.cal-day, .alt')) setTimeout(function () { set(false); }, 120); });
  }
  if (document.readyState !== 'loading') sheetWire(); else document.addEventListener('DOMContentLoaded', sheetWire);

  // Night mode: a moon button in the top bar; remembered per browser. The cappa bar is already dark.
  var TKEY = 'theme';
  function theme() { try { return localStorage.getItem(TKEY) === 'dark' ? 'dark' : 'light'; } catch (e) { return 'light'; } }
  function applyTheme(t) { document.documentElement.setAttribute('data-theme', t); }
  // the phone browser's own bar follows the site's bars: cream by day, the night card colour by night
  function themeColor() {
    var m = document.querySelector('meta[name="theme-color"]');
    if (m) m.setAttribute('content', document.documentElement.getAttribute('data-theme') === 'dark' ? '#1a1917' : '#F1EADD');
  }
  applyTheme(theme()); themeColor();
  try { new MutationObserver(themeColor).observe(document.documentElement, {attributes: true, attributeFilter: ['data-theme']}); } catch (e) {}
  function themeWire() {
    var tools = document.querySelector('.top-tools'), inn = document.querySelector('.top .top-in');
    if (!tools && inn) { tools = document.createElement('div'); tools.className = 'top-tools'; inn.appendChild(tools); }
    if (!tools || document.getElementById('themeBtn')) return;
    var b = document.createElement('button');
    b.type = 'button'; b.id = 'themeBtn'; b.className = 'theme-btn';
    var mark = function () { var d = theme() === 'dark'; b.setAttribute('aria-pressed', d); b.title = d ? 'Day mode' : 'Night mode'; b.setAttribute('aria-label', b.title);
      b.innerHTML = d ? '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.5" fill="currentColor"/><g stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></g></svg>'
        : '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg>'; };
    mark();
    b.addEventListener('click', function () { var t = theme() === 'dark' ? 'light' : 'dark'; try { localStorage.setItem(TKEY, t); } catch (e) {} applyTheme(t); mark(); });
    tools.insertBefore(b, tools.firstChild);
  }
  if (document.readyState !== 'loading') themeWire(); else document.addEventListener('DOMContentLoaded', themeWire);

  // Tap the date at the head of the page: a month calendar opens under it (sets the Options date field, so each page handles it)
  function datePopWire() {
    var lab = document.getElementById('dayDate') || document.getElementById('dayMeta');
    var input = document.getElementById('date');
    if (!lab || !input || !window.OPCal || !lab.closest('.daybar')) return;
    lab.setAttribute('role', 'button'); lab.setAttribute('tabindex', '0'); lab.classList.add('day-pick');
    lab.title = 'Choose a day';
    var pop = document.createElement('div'); pop.className = 'date-pop'; pop.hidden = true; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', 'Choose a day');
    var calBox = document.createElement('div'); pop.appendChild(calBox);
    var todayB = document.createElement('button'); todayB.type = 'button'; todayB.className = 'date-today'; todayB.textContent = 'Today'; pop.appendChild(todayB);
    lab.closest('.daybar').appendChild(pop);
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
    document.addEventListener('click', function (e) { if (!pop.hidden && !pop.contains(e.target) && e.target !== lab && !lab.contains(e.target)) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !pop.hidden) { close(); lab.focus(); } });
  }
  if (document.readyState !== 'loading') datePopWire(); else document.addEventListener('DOMContentLoaded', datePopWire);
})();

/* One header and one language switch on every page (Mass, Office, Holy Week, Rubrics, Prayers, About) */
(function () {
  // the menu (Joseph, 3 Dec 2026, design "A+E 1"): the Library holds the rubrics, the Caeremoniale, the Processionarium,
  // the prayers and the page about the site
  // Today first, the home page (Joseph, 3 Dec 2026, design "H5"); on a phone the tab bar has five: Holy Week is left out
  // there (shell.css .nav-hw; it is on Today in Lent and in the Library) except on its own page, where Booklets gives way
  var NAV = [['today.html', 'Today', /today\.html$/, 'nav-today'], ['index.html', 'Mass', /(^|\/)(index\.html)?$/], ['office.html', 'Office', /office\.html$/],
    ['holyweek.html', 'Holy Week', /holyweek\.html$/, 'nav-hw'], ['booklet.html', 'Booklets', /booklet\.html$/, 'nav-bk'],
    ['library.html', 'Library', /(library|rubrics|prayers|processions|about)\.html$/]];   // the Library opens on its chants (Joseph, 3 Dec)
  // an icon for each page, shown alone when the computer's rail is folded (shell.css html.rail-closed)
  var ICON = {
    Today: '<circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="3.2" fill="currentColor"/>',
    Mass: '<path fill="currentColor" d="M10.6 3h2.8v7.6H21v2.8h-7.6V21h-2.8v-7.6H3v-2.8h7.6z"/>',
    Office: '<path fill="currentColor" d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/>',
    'Holy Week': '<path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" d="M12 21V8M12 8c0-3 2-5 5-5-0 3-2 5-5 5zM12 12c0-3-2-5-5-5 0 3 2 5 5 5zM12 16c0-3 2-5 5-5 0 3-2 5-5 5z"/>',
    Booklets: '<path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M6 9V3h12v6M6 17H4a1 1 0 0 1-1-1v-6a1 1 0 0 1 1-1h16a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1h-2M7 14h10v7H7z"/>',
    Library: '<path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M4 4.5A1.5 1.5 0 0 1 5.5 3H12v18H5.5A1.5 1.5 0 0 1 4 19.5zM20 4.5A1.5 1.5 0 0 0 18.5 3H12v18h6.5a1.5 1.5 0 0 0 1.5-1.5z"/>'
  };
  // the computer's side menu folds to a strip of icons (Joseph, 3 Dec 2026); remembered on the device
  var RKEY = 'railCollapsed';
  function railClosed() { try { return localStorage.getItem(RKEY) === '1'; } catch (e) { return false; } }
  document.documentElement.classList.toggle('rail-closed', railClosed());
  function wire() {
    var nav = document.querySelector('.top .nav'), path = location.pathname;
    if (nav) {
      nav.innerHTML = '';
      NAV.forEach(function (n) {
        var a = document.createElement('a'); a.href = n[0]; if (n[3]) a.className = n[3];
        a.innerHTML = '<svg class="nav-ic" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true">' + (ICON[n[1]] || '') + '</svg>';
        var l = document.createElement('span'); l.className = 'nav-l'; l.textContent = n[1]; a.appendChild(l);
        a.title = n[1];
        if (n[2].test(path)) a.setAttribute('aria-current', 'page');
        nav.appendChild(a);
      });
    }
    var brand = document.querySelector('.top .brand');   // the cross and the name lead home, to Today
    if (brand) { brand.href = 'today.html'; brand.setAttribute('aria-label', 'Dominican Rite, Today'); }
    var top = document.querySelector('.top');
    if (top && brand && !document.getElementById('railBtn')) {
      if (!top.id) top.id = 'siteMenu';
      var head = document.createElement('div'); head.className = 'rail-head';
      var rb = document.createElement('button'); rb.type = 'button'; rb.id = 'railBtn'; rb.className = 'rail-btn'; rb.setAttribute('aria-controls', top.id);
      rb.innerHTML = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6.5h16M4 12h16M4 17.5h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>';
      var railMark = function () { var c = document.documentElement.classList.contains('rail-closed'); rb.setAttribute('aria-expanded', c ? 'false' : 'true'); rb.title = c ? 'Show the menu' : 'Fold the menu'; rb.setAttribute('aria-label', rb.title); };
      railMark();
      brand.parentNode.insertBefore(head, brand); head.appendChild(rb); head.appendChild(brand);
      rb.addEventListener('click', function () {
        var main = document.getElementById('mass'), w0 = main ? main.clientWidth : 0;
        var c = !document.documentElement.classList.contains('rail-closed');
        document.documentElement.classList.toggle('rail-closed', c);
        try { localStorage.setItem(RKEY, c ? '1' : '0'); } catch (e) {}
        railMark();
        // the Mass's chants are laid out to the width of the column: drawn again when the column has changed
        setTimeout(function () { if (main && main.children.length && Math.abs(main.clientWidth - w0) > 30 && window.ProprOP && ProprOP.redraw) ProprOP.redraw(); }, 260);
      });
    }
    var inn = document.querySelector('.top .top-in');
    if (inn && !inn.querySelector('.top-tools')) { var t = document.createElement('div'); t.className = 'top-tools'; inn.appendChild(t); }
    // the language switch: Latin (tap a passage for its English) / Latin + English, under the title of the page
    var old = document.querySelector('.top .en-toggle');
    var seg = document.querySelector('.seg[data-lang]');
    if (old && !seg) {
      seg = document.createElement('div'); seg.className = 'seg'; seg.setAttribute('data-lang', ''); seg.setAttribute('role', 'radiogroup'); seg.setAttribute('aria-label', 'Language');
      seg.innerHTML = '<button type="button" role="radio" data-v="tap">Latin</button><button type="button" role="radio" data-v="both">Latin + English</button><button type="button" role="radio" data-v="en">English</button>';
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

  // a quiet line at the foot of every page (About, the disclaimer: not an authoritative liturgical text, not affiliated with the Order)
  function siteFoot() {
    if (document.querySelector('.site-foot') || /booklet\.html$/.test(location.pathname)) return;
    var f = document.createElement('footer'); f.className = 'site-foot hide-print';
    f.innerHTML = '<div class="support-links"><a class="support-btn" href="https://dominicanfriars.org/donate" target="_blank" rel="noopener">Support the Dominican Friars</a>' +
      '<a class="support-btn alt" href="http://www.lulu.com/spotlight/athompsonatdsptdotcom" target="_blank" rel="noopener">Buy the Order\u2019s books</a></div>' +
      'For private devotion and as a resource, not an authoritative liturgical text: if celebrating the Dominican rite, please consult the liturgical books. ' +
      'A private project, not affiliated with the Order of Preachers. ' +
      '<a href="about.html#disclaimer">About</a> · <a href="about.html#support">Books &amp; support the Order</a>';
    (document.querySelector('.content') || document.body).appendChild(f);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', siteFoot); else siteFoot();

  // Cloudflare Web Analytics: anonymous page counts, no cookies (see About). Added here so that every page that loads ui.js
  // is counted without editing each page; not on a local copy.
  (function () {
    if (!/^(www\.)?dominicanrite\.com$/.test(location.hostname) || document.querySelector('script[data-cf-beacon]')) return;
    var s = document.createElement('script'); s.defer = true; s.src = 'https://static.cloudflareinsights.com/beacon.min.js';
    s.setAttribute('data-cf-beacon', '{"token": "526dd2ddf79f492ab8d98e1598f6d9ed"}');
    document.head.appendChild(s);
  })();

  // a new version of the site has been installed (sw.js): offer to reload, once (speed: pages come from the cache, 3 Dec 2026)
  (function () {
    if (!('serviceWorker' in navigator) || location.protocol === 'file:') return;
    var had = !!navigator.serviceWorker.controller, shown = false;
    window.addEventListener('load', function () { navigator.serviceWorker.register('sw.js').catch(function () {}); });
    navigator.serviceWorker.addEventListener('controllerchange', function () {
      if (!had || shown) return; shown = true;
      var t = document.createElement('div'); t.className = 'sw-toast hide-print'; t.setAttribute('role', 'status');
      t.innerHTML = 'The site has been updated. <button type="button">Reload</button>';
      t.querySelector('button').addEventListener('click', function () { location.reload(); });
      document.body.appendChild(t);
      setTimeout(function () { t.classList.add('on'); }, 30);
    });
  })();
})();
