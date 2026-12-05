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
      if (document.querySelector('.tour') || tState()) return;   // a tour began meanwhile: the list waits for another visit
      newShown = true; showNew(W);
    }).catch(function () {});
  }
  function showNew(W) {
    var NEW_ID = W.id, NEW = W.items.map(function (x) { return [x.t, x.d]; });
    var dl = document.createElement('dialog'); dl.className = 'new-dlg hide-print'; dl.setAttribute('aria-labelledby', 'newTitle');
    dl.innerHTML = '<p class="new-k"></p><h2 id="newTitle"></h2><ul class="new-list"></ul>' +
      '<div class="new-row"><button type="button" class="new-tour">Take the tour</button><button type="button" class="new-ok" autofocus>Got it</button></div>';
    dl.querySelector('.new-k').textContent = W.week || 'New on dominicanrite.com'; dl.querySelector('h2').textContent = W.title || 'What’s new';
    var ul = dl.querySelector('.new-list');
    NEW.forEach(function (x) { var li = document.createElement('li'); var b = document.createElement('b'); b.textContent = x[0]; var sp = document.createElement('span'); sp.textContent = x[1]; li.appendChild(b); li.appendChild(sp); ul.appendChild(li); });
    var done = function () { try { localStorage.setItem('seenNew', NEW_ID); sessionStorage.setItem('fbAsked', '1'); } catch (e) {} if (dl.close) dl.close(); dl.remove(); };
    dl.querySelector('.new-ok').addEventListener('click', done);
    dl.querySelector('.new-tour').addEventListener('click', function () { done(); setTimeout(OPTour.start, 250); });
    dl.addEventListener('cancel', function (e) { e.preventDefault(); done(); });
    dl.addEventListener('click', function (e) { if (e.target === dl) done(); });
    document.body.appendChild(dl);
    setTimeout(function () { if (document.querySelector('.tour') || tState()) { dl.remove(); return; }   // a tour began meanwhile
      if (dl.showModal) dl.showModal(); else dl.setAttribute('open', ''); }, 700);
  }
  // ---- the tour (Joseph, 4 Dec 2026: "a website tour animation on first open with a button somewhere to play again"): a soft
  // light moves from one part of the page to the next, each with a line on what it is for; Settings and Today play it again
  // ---- the tour (Joseph, 4 Dec 2026: "a website tour animation on first open with a button somewhere to play again"; "should
  // explain as much as the user needs to know"; "how to do things"; "take you everywhere and be animated really nicely"): it
  // goes through the site page by page (Today, the Mass, the Office, Booklets, the library), a soft light moving to each thing
  // with a line on how to use it; between pages a curtain falls and rises on the next. Settings and Today play it again.
  function isoToday() { var t = new Date(); return t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0'); }
  var TPAGES = [
    {id: 'today', name: 'Today', url: function () { return 'today.html'; }, test: /today\.html$/, steps: [
      [null, 'Welcome', 'The Mass, the Office and the chant of the Dominican Rite, for every day of the year, from the Order’s own books. This tour takes you round the whole site: tap Next, or use the arrow keys.'],
      ['.td-day', 'See today’s feast', 'The feast, its colour and its rank, by the calendar you follow (1939 or 1960).'],
      ['.td-box', 'Ask anything', 'Type a question as you would say it: “Vespers tonight”, “booklets for Sunday”, “when is Ash Wednesday”, a chant, a saint or a rubric. Tap a result to go there.'],
      ['.td-next', 'Pray the Hour now', 'Tap the Hour to open it, already set for today. Tap the Mass to open it, or Booklets to print it.'],
      ['.td-week', 'Plan the week', 'Tap any day to open its Mass.'],
      ['.td .app-card', 'Install it, use it offline', 'Tap “Add to home screen” to open it like an app. Tap “Download everything” once, on Wi-Fi, to use it with no connection.']]},
    {id: 'mass', name: 'The Mass', url: function () { return 'index.html#&d=' + isoToday(); }, test: /(index\.html|\/)$/, steps: [
      ['#mhead h1', 'The Mass of the day', 'Every proper, prayer, reading and rubric of the Mass, in Latin and English, with its chant.'],
      ['.daybar', 'Change the day', 'Tap ‹ or › to go a day back or forward, or tap the date to pick any day.'],
      ['.who', 'Choose your part and language', 'Tap “I am”: Priest, Choir, In the pews or Friar, and the page shows what you need. Study shows everything. Tap “Reading” for Latin, both, or English.'],
      ['.who-altar', 'Practise', 'Tap Practice to hide everything but the Mass, in larger type, with the screen kept on. “Exit practice” in the corner brings you back.'],
      ['#jump', 'Jump to a part', 'Tap a part (Introit, Epistle, Canon…) to go straight to it. The part you are reading is marked as you scroll.'],
      ['#mass .part .chant', 'Read a chant’s English', 'With Reading set to Latin, tap a passage to show its English underneath; tap again to hide it.'],
      ['#mass details.rx, #mass .o-rub', 'Open a rubric', 'The red lines are the Missal’s directions. Tap one to read the whole rule, with the book and page it comes from.'],
      ['.tm-chip', 'The Mass’s settings', 'Top right: this Mass’s settings. Low, Sung, Solemn or Conventual; another Mass for the day (a votive, a requiem); who is present; the Kyriale and Credo; your province and house.'],
      ['#usBtn', 'The site’s settings', 'This gear is always here: settings for the whole site. Who you are, language, text size, animations, the calendar, the Office, booklets, the app and offline, and this tour again.']]},
    {id: 'office', name: 'The Office', url: function () { return 'office.html'; }, test: /office\.html$/, steps: [
      ['.hours', 'Choose an Hour', 'Matins, Lauds, Prime, Terce, Sext, None, Vespers, Compline: tap one. The page opens at the Hour of the clock.'],
      ['.day-title', 'The Office of the day', 'The feast and its rank, from the Dominican breviary. Change the day with the arrows above, as on the Mass.'],
      ['#office', 'Pray it', 'Hymns, psalms and antiphons in order, with their chant and the psalm tones, and the English when you want it.'],
      ['.tm-chip', 'The Office’s settings', 'Top right: the breviary (1954 or 1909), Latin or English, the chant in notes, the officiant’s parts, and the day.']]},
    {id: 'book', name: 'Booklets', url: function () { return 'booklet.html'; }, test: /booklet\.html$/, steps: [
      ['.bld-date', 'Pick the day', 'Choose the day, then the Mass if there is more than one.'],
      ['.bld-books', 'Print a booklet', 'The choir book, the priest’s missal, the people’s booklet and the chanted readings. Tap a name to see it; Print / PDF to print or save it. Each shows its pages and a ✓ when every page fits.'],
      ['.bld-pall', 'Print them all', 'One tap prints every booklet, one after another.'],
      ['.bld-frame', 'See it first', 'The pages exactly as they will print. The options on the left (design, paper, rubrics, the Canon) change it at once.']]},
    {id: 'lib', name: 'The library', url: function () { return 'library.html'; }, test: /library\.html$/, steps: [
      ['.lib-nav', 'Everything to look up', 'The chants, the psalm tones, the rubrics of the Missal, the Cæremoniale, the Processionarium, the priest’s prayers and Holy Week.'],
      ['.lbx-q', 'Find a chant', 'Type a few words of a chant, a day or a saint, in Latin or English.'],
      ['.lbx-groups', 'Narrow it down', 'Mass propers, the Ordinary, hymns, the Office; then the time of the year, the mode and the book.'],
      ['.lbx-item', 'Open a chant', 'Its score, its English, the days it is sung, and a button to print it.'],
      ['.srch-btn', 'Search from any page', 'Tap the magnifying glass (or ⌘K / Ctrl K) and type in English or Latin; a typo is forgiven.'],
      ['.report-btn', 'Report a mistake', 'Tap “Report an error” at the foot of any page to write to us.'],
      [null, 'That’s the tour', 'You can play it again any time from Settings, or from the foot of Today. May it serve your prayer.']]}];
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
      var steps = P.steps.filter(function (t) { return !t[0] || vis(t[0]); });
      var total = TPAGES.length;
      var hero = '<svg class="tour-hero" viewBox="0 0 240 64" aria-hidden="true">' + [14, 24, 34, 44].map(function (y, k) { return '<line x1="8" x2="232" y1="' + y + '" y2="' + y + '" style="animation-delay:' + (k * 90) + 'ms"/>'; }).join('') +
        '<path class="tc" d="M14 18h6v4h-3v14h3v4h-6z" style="animation-delay:380ms"/>' +
        [[48, 34], [72, 29], [92, 24], [112, 29], [140, 19], [160, 24], [184, 29], [208, 34]].map(function (n, k) { return '<rect x="' + n[0] + '" y="' + (n[1] - 4) + '" width="10" height="8" rx="1.5" style="animation-delay:' + (520 + k * 140) + 'ms"/>'; }).join('') + '</svg>';
      var root = document.createElement('div'); root.className = 'tour hide-print' + (fromCurtain ? ' from-curtain' : ''); root.setAttribute('role', 'dialog'); root.setAttribute('aria-label', 'Tour of the site');
      root.innerHTML = '<div class="tour-spot"></div><div class="tour-card" aria-live="polite">' + hero + '<p class="tour-n"></p><h2></h2><p class="tour-t"></p>' +
        '<div class="tour-pages"></div><div class="tour-dots"></div><div class="tour-row"><button type="button" class="tour-skip">End tour</button><span></span><button type="button" class="tour-back">Back</button><button type="button" class="tour-next">Next</button></div></div>';
      document.body.appendChild(root);
      // where in the site: the pages of the tour, this one marked
      var pg = root.querySelector('.tour-pages');
      TPAGES.forEach(function (x, k) { var sp = document.createElement('span'); sp.textContent = x.name; if (k === pi) sp.className = 'on'; else if (k < pi) sp.className = 'done'; pg.appendChild(sp); });
      var spot = root.querySelector('.tour-spot'), card = root.querySelector('.tour-card'), i = Math.min(si, steps.length - 1);
      steps.forEach(function () { root.querySelector('.tour-dots').appendChild(document.createElement('i')); });
      // (4 Dec 2026, reliability, Joseph: "make the tour reliable"): the light waits until the page has stopped scrolling,
      // follows the thing it shows when the page moves under it (a scroll, a part drawn late, a turned phone), keeps clear
      // of the bars at the top and foot of the page, and leaves room for the card under a tall part
      var shown = true, cur = null, busy = false, seq = 0, last = '', drawn = '';
      var follow = setInterval(function () {
        if (!shown || busy || !cur) return;
        if (!cur.isConnected) { cur = vis(steps[i][0]); if (!cur) return; }
        var r = cur.getBoundingClientRect();
        if (Math.round(r.left) + ',' + Math.round(r.top) + ',' + Math.round(r.width) + ',' + Math.round(r.height) !== last) draw(true);
      }, 120);
      var close = function (done) { if (done) { try { localStorage.setItem('tourDone', '1'); } catch (e) {} tSave(null); }
        shown = false; clearInterval(follow); clearTimeout(landT);
        var sr = spot.getBoundingClientRect(); spot.classList.remove('track', 'land');
        spot.style.cssText = 'left:' + (sr.left + sr.width / 2) + 'px;top:' + (sr.top + sr.height / 2) + 'px;width:0;height:0';   // drawn in to its middle
        root.classList.add('out'); setTimeout(function () { root.remove(); }, 450); document.removeEventListener('keydown', key); window.removeEventListener('resize', onResize); };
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
      var draw = function (track) {
        var t = cur; if (!t) return;
        var r2 = t.getBoundingClientRect(), vw = window.innerWidth, vh = window.innerHeight, pad = 8;
        last = Math.round(r2.left) + ',' + Math.round(r2.top) + ',' + Math.round(r2.width) + ',' + Math.round(r2.height);
        var h = Math.min(r2.height, vh * 0.42);   // a great block (the Office, the preview): its top only
        var cw = Math.min(360, vw - 24);
        card.style.width = cw + 'px'; var ch = card.offsetHeight || 220;
        var below = r2.top + h + pad + 14 + ch < vh - 8, above = r2.top - pad - 14 - ch > 8;
        var right = r2.right + 20 + cw < vw, left0 = r2.left - 20 - cw > 0;
        // a tall part with no room beside it: the light shows less of it, and the card goes under
        if (!below && !above && !right && !left0) { var h2 = vh - 8 - ch - 14 - pad - r2.top; if (h2 >= 40) { h = h2; below = true; } }
        var top = below ? r2.top + h + pad + 14 : above ? r2.top - pad - 14 - ch : vh - ch - 16;
        var left = Math.min(Math.max(12, r2.left + r2.width / 2 - cw / 2), vw - cw - 12);
        // beside it, where there is no room above or below (a tall column): to the right, or the left
        if (!below && !above) { if (right) { left = r2.right + 20; top = Math.min(Math.max(12, r2.top), vh - ch - 12); } else if (left0) { left = r2.left - 20 - cw; top = Math.min(Math.max(12, r2.top), vh - ch - 12); } }
        top = Math.min(Math.max(12, top), vh - ch - 12);
        spot.classList.toggle('track', !!track); card.classList.toggle('track', !!track);
        var s = 'left:' + (r2.left - pad) + 'px;top:' + (r2.top - pad) + 'px;width:' + (r2.width + 2 * pad) + 'px;height:' + (h + 2 * pad) + 'px';
        var c = 'left:' + left + 'px;top:' + top + 'px;width:' + cw + 'px';
        if (s + c !== drawn) { spot.style.cssText = s; card.style.cssText = c; drawn = s + c; if (!track) moved(); }
      };
      // the light while it glides, and once it has landed (a ring that settles, then breathes: style.css)
      var landT = 0;
      var moved = function () {
        spot.classList.remove('land'); spot.classList.add('moving'); clearTimeout(landT);
        landT = setTimeout(function () { spot.classList.remove('moving'); void spot.offsetWidth; spot.classList.add('land'); }, 560);
      };
      var place = function () {
        var st = steps[i], vw = window.innerWidth, vh = window.innerHeight;
        seq++; busy = false;
        tSave({p: pi, s: i});
        card.querySelector('.tour-n').textContent = P.name + ' · ' + (i + 1) + ' of ' + steps.length;
        card.querySelector('h2').textContent = st[1]; card.querySelector('.tour-t').textContent = st[2];
        Array.prototype.forEach.call(root.querySelectorAll('.tour-dots i'), function (d0, k) { d0.classList.toggle('on', k === i); d0.classList.toggle('past', k < i); });
        root.querySelector('.tour-back').hidden = i === 0 && pi === 0;
        var last1 = i === steps.length - 1;
        root.querySelector('.tour-next').textContent = last1 ? (pi < total - 1 ? 'Next: ' + TPAGES[pi + 1].name + ' ›' : 'Finish') : (i === 0 && pi === 0 ? 'Start the tour' : 'Next');
        card.classList.remove('in'); void card.offsetWidth; card.classList.add('in');
        cur = vis(st[0]); drawn = '';
        if (!cur) {
          // nothing to show: the light draws in to the middle, the card comes to the middle (in pixels, so that it glides there)
          spot.classList.remove('track'); card.classList.remove('track'); card.classList.add('mid');
          var mw = Math.min(380, vw - 24); card.style.width = mw + 'px'; var mh = card.offsetHeight || 300;
          spot.style.cssText = 'left:' + vw / 2 + 'px;top:' + vh / 2 + 'px;width:0;height:0';
          card.style.cssText = 'left:' + (vw - mw) / 2 + 'px;top:' + Math.max(12, (vh - mh) / 2) + 'px;width:' + mw + 'px';
          return;
        }
        card.classList.remove('mid');
        var t = cur, r = t.getBoundingClientRect(), topC = cover(t, false), footC = cover(t, true), room = vh - topC - footC;
        var tall = r.height > room * 0.5;
        if (r.top < topC + 4 || r.top > topC + room * 0.55 || (!tall && r.bottom > vh - footC - 4)) {
          busy = true;
          // to just under the bars at the top (a tall part), or the middle of what is left between the bars
          var want = tall ? topC + 14 : topC + Math.max(14, (room - r.height) / 2);
          // (a long way, as to the foot of the library: at once, not a long glide past everything)
          var reduce = document.documentElement.classList.contains('no-anim') || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
          var sc = t.parentElement; while (sc && sc !== document.body && !(sc.scrollHeight > sc.clientHeight + 4 && /(auto|scroll)/.test(getComputedStyle(sc).overflowY))) sc = sc.parentElement;
          try { (sc && sc !== document.body ? sc : window).scrollBy({top: r.top - want, behavior: reduce || Math.abs(r.top - want) > vh * 1.5 ? 'auto' : 'smooth'}); } catch (e) { window.scrollBy(0, r.top - want); }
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
      var onResize = function () { if (!shown) return; if (cur) draw(false); };
      var nextPage = function () {
        if (pi >= total - 1) { close(true); return; }
        tSave({p: pi + 1, s: 0});
        root.classList.add('leave');
        curtain(TPAGES[pi + 1].name, function () { location.href = TPAGES[pi + 1].url(); });
      };
      var prevPage = function () { if (pi === 0) return; tSave({p: pi - 1, s: 99}); curtain(TPAGES[pi - 1].name, function () { location.href = TPAGES[pi - 1].url(); }); };
      var go = function (n) { if (n >= steps.length) { nextPage(); return; } if (n < 0) { prevPage(); return; } i = n; place(); };
      var key = function (e) { if (e.key === 'Escape') close(true); else if (e.key === 'ArrowRight' || e.key === 'Enter') { e.preventDefault(); go(i + 1); } else if (e.key === 'ArrowLeft') go(i - 1); };
      root.querySelector('.tour-next').addEventListener('click', function () { go(i + 1); });
      root.querySelector('.tour-back').addEventListener('click', function () { go(i - 1); });
      root.querySelector('.tour-skip').addEventListener('click', function () { close(true); });
      document.addEventListener('keydown', key); window.addEventListener('resize', onResize);
      spot.style.cssText = 'left:' + window.innerWidth / 2 + 'px;top:' + window.innerHeight / 2 + 'px;width:0;height:0';
      card.classList.add('first'); setTimeout(function () { card.classList.remove('first'); }, 700);
      requestAnimationFrame(function () { root.classList.add('on'); go(i); setTimeout(function () { root.querySelector('.tour-next').focus(); }, 60); });
    },
    // a button that plays it again (Settings, Today)
    button: function (cls) { var b = document.createElement('button'); b.type = 'button'; b.className = cls || 'tour-again'; b.textContent = 'Take the tour'; b.addEventListener('click', function () {
      var sh = document.getElementById('sheet'); if (sh && !sh.hidden) { var x = document.getElementById('sheetX'); if (x) x.click(); }
      setTimeout(OPTour.start, 250); }); return b; }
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
    'library.html': 'The library', 'psalms.html': 'Psalm tones', 'rubrics.html': 'Rubrics', 'processions.html': 'Processions', 'prayers.html': 'Prayers', 'about.html': 'About', 'settings.html': 'Settings'};
  function fileOf(u) { return (u.pathname.split('/').pop() || ''); }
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
    if (/[?&](embed|print)=1/.test(u.search) || document.documentElement.classList.contains('no-anim') || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
    var same = u.pathname === location.pathname, fromSearch = !!a.closest('.srch');
    if (same && (!fromSearch || u.hash === location.hash)) return;   // on this page: no curtain, but for a search result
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
    if (document.fonts && document.fonts.load) ['16px "Crimson Text"', 'italic 16px "Crimson Text"', 'bold 16px "Crimson Text"'].forEach(function (f) { document.fonts.load(f).catch(function () {}); });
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
  // back to a page from the browser's cache: no curtain left down
  window.addEventListener('pageshow', function (e) { if (e.persisted) Array.prototype.forEach.call(document.querySelectorAll('.pt-curtain'), function (x) { x.remove(); }); });
  // a tour under way, on a page opened without the curtain (a reload)
  (function () {
    var st = tState(); if (!st || pageIdx() !== st.p || document.querySelector('.pt-curtain')) return;
    window.addEventListener('load', function () { if (!document.querySelector('.tour') && !document.querySelector('.pt-curtain')) setTimeout(function () { OPTour.run(st.p, st.s || 0, false); }, 600); });
  })();
  function feedback() {
    if (tState()) return;   // a tour under way
    // the first visit of all: the tour (the list of what is new is then not needed until the next one)
    var first = false; try { first = !localStorage.getItem('tourDone') && !localStorage.getItem('seenNew'); } catch (e) {}
    // (on Today, where the site opens: a link to a Mass opened from outside is not taken away; not under automation)
    if (first && !navigator.webdriver && pageIdx() === 0 && !/[?&](embed|print|autoprint)=1/.test(location.search) && window.self === window.top) {
      try { sessionStorage.setItem('fbAsked', '1'); } catch (e) {}
      fetch('data/whatsnew.json', {cache: 'no-store'}).then(function (r) { return r.json(); }).then(function (W) { try { localStorage.setItem('seenNew', W.id); } catch (e) {} }).catch(function () {});
      setTimeout(OPTour.start, 1200);
      return;
    }
    whatsNew();   // the list of what is new, when there is a new one: the feedback card then waits for another visit
    // on every visit (Joseph, 3 Dec 2026, 23:40), once: closed, it stays closed until the site is next opened
    try { if (sessionStorage.getItem('fbAsked')) return; } catch (e) { return; }
    if (/[?&](embed|print|autoprint)=1/.test(location.search) || window.self !== window.top) return;
    setTimeout(function () {
      if (document.getElementById('fbCard') || newShown || document.querySelector('.tour') || tState()) return;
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
    if (m) m.setAttribute('content', document.documentElement.getAttribute('data-theme') === 'dark' ? '#1a1917' : '#F1EADD');
  }
  if (!/booklet\.html$/.test(location.pathname) || !/[?&]b=/.test(location.search)) applyTheme(theme());
  themeColor();
  try { new MutationObserver(themeColor).observe(document.documentElement, {attributes: true, attributeFilter: ['data-theme']}); } catch (e) {}
  if (darkQ) { var onDark = function () { applyTheme(theme()); }; if (darkQ.addEventListener) darkQ.addEventListener('change', onDark); else if (darkQ.addListener) darkQ.addListener(onDark); }
  try { localStorage.removeItem('theme'); } catch (e) {}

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

  // ---- offline: a small mark while there is no connection (Joseph, 3 Dec 2026: "Save for offline")
  function offMark() {
    var m = document.getElementById('offMark');
    if (navigator.onLine) { if (m) m.remove(); return; }
    if (m) return;
    m = document.createElement('div'); m.id = 'offMark'; m.className = 'off-mark hide-print'; m.setAttribute('role', 'status');
    m.textContent = OPOffline.saved() ? 'Offline · the whole site is saved' : 'Offline · pages you have opened still work';
    document.body.appendChild(m);
  }
  window.addEventListener('online', offMark); window.addEventListener('offline', offMark);

  // ---- the site as an app (Joseph, 3 Dec 2026, 23:58: "add a download entire website button so people can bookmark it on a
  // phone and kinda treat like an app"): add it to the home screen (the browser's own install, or the steps on an iPhone),
  // and keep every file for use without a connection (data/offline.json, tools/offline/build_list.py; sw.js FILES)
  var deferred = null;
  window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); deferred = e; });
  function lsGet(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  function lsSet(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  var OPOffline = window.OPOffline = {
    standalone: function () { return (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true; },
    ios: function () { return /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1); },
    saved: function () { return !!lsGet('offlineAll'); },
    canPrompt: function () { return !!deferred; },
    install: function () {
      if (deferred) { var p = deferred; deferred = null; p.prompt(); return p.userChoice.then(function (c) { return c && c.outcome === 'accepted' ? 'installed' : 'dismissed'; }); }
      return Promise.resolve(OPOffline.ios() ? 'ios' : 'other');
    },
    // every file, eight at a time, into the lasting cache; onProgress(done, total, bytes)
    download: function (onProgress) {
      if (!('caches' in window)) return Promise.reject(new Error('This browser cannot keep files for offline use.'));
      return fetch('data/offline.json', {cache: 'no-store'}).then(function (r) { return r.json(); }).then(function (L) {
        var files = L.files, i = 0, done = 0, failed = 0;
        return caches.open('propria-files').then(function (c) {
          var next = function () {
            if (i >= files.length) return Promise.resolve();
            var f = files[i++];
            return fetch(f, {cache: 'no-cache'}).then(function (r) { if (r.ok) return c.put(f, r); failed++; }).catch(function () { failed++; })
              .then(function () { done++; if (onProgress) onProgress(done, files.length, L.bytes); return next(); });
          };
          var workers = []; for (var w = 0; w < 8; w++) workers.push(next());
          return Promise.all(workers).then(function () { lsSet('offlineAll', new Date().toISOString().slice(0, 10)); return {files: files.length, failed: failed, bytes: L.bytes}; });
        });
      });
    },
    remove: function () { lsSet('offlineAll', ''); return 'caches' in window ? caches.delete('propria-files') : Promise.resolve(); },
    // the card: "Install" and "Download everything", used on Today and in Settings
    card: function () {
      var c = document.createElement('section'); c.className = 'app-card hide-print';
      var st = OPOffline.standalone();
      c.innerHTML = '<h2>Use it like an app</h2>' +
        '<p class="app-p">' + (st ? 'You are using the app. ' : 'Add the site to your home screen: it opens full screen, like an app. ') + 'Download everything to use it with no connection: every Mass, Hour, chant and reading (about ' + '60 MB).</p>' +
        '<div class="app-row">' + (st ? '' : '<button type="button" class="app-btn app-install">Add to home screen</button>') +
        '<button type="button" class="app-btn app-dl"></button></div>' +
        '<div class="app-bar" hidden><i></i></div><p class="app-note" hidden></p>';
      var dl = c.querySelector('.app-dl'), bar = c.querySelector('.app-bar'), note = c.querySelector('.app-note');
      var label = function () { dl.textContent = OPOffline.saved() ? 'Saved for offline ✓ · update' : 'Download everything'; };
      label();
      dl.addEventListener('click', function () {
        dl.disabled = true; bar.hidden = false; note.hidden = false; note.textContent = 'Downloading…';
        OPOffline.download(function (d, t, b) { bar.firstChild.style.width = Math.round(100 * d / t) + '%'; note.textContent = 'Downloading… ' + Math.round(100 * d / t) + '% (' + Math.round(b * d / t / 1e6) + ' of ' + Math.round(b / 1e6) + ' MB)'; })
          .then(function (r) { note.textContent = 'Done: the whole site works with no connection.' + (r.failed ? ' (' + r.failed + ' files could not be saved; try again later.)' : ''); bar.hidden = true; dl.disabled = false; label(); },
                function (e) { note.textContent = 'Could not download: ' + e.message; dl.disabled = false; bar.hidden = true; });
      });
      var ins = c.querySelector('.app-install');
      if (ins) ins.addEventListener('click', function () {
        OPOffline.install().then(function (r) {
          note.hidden = false;
          note.innerHTML = r === 'installed' ? 'Added. Open it from your home screen.' : r === 'dismissed' ? 'Not added. You can add it later from here.' :
            r === 'ios' ? 'In Safari, tap the <b>Share</b> button (the square with an arrow), then <b>Add to Home Screen</b>.' :
            'In your browser’s menu, choose <b>Install</b> or <b>Add to Home screen</b>.';
        });
      });
      return c;
    }
  };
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
      t.innerHTML = '<b>Updated</b> · tap to reload <span aria-hidden="true">↻</span>';
      t.addEventListener('click', function () { location.reload(); });
      document.body.appendChild(t);
      setTimeout(function () { t.classList.add('on'); }, 30);
    });
    var check = function () { navigator.serviceWorker.getRegistration().then(function (r) { if (r) r.update().catch(function () {}); }); };
    document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') check(); });
    setInterval(check, 30 * 60 * 1000);
  })();
})();
