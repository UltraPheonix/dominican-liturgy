/* What office-look.css cannot do alone, for office.html: a long rubric folds to its first clause, the sky has one button, the sheet of contents holds the
   day and the settings too, one line at the foot comes back when one scrolls back, and one button sings the chant on the screen.
   It changes no word, rubric or note: the page's own buttons are pressed, never replaced (js/office.js, js/shell.js). */
(function () {
  'use strict';
  var d = document, B = d.body, R = d.documentElement, m = d.getElementById('office'); if (!m) return;
  function phone() { return innerWidth < 768; }
  function mk(cls, label, html) { var b = d.createElement('button'); b.type = 'button'; b.className = cls; b.setAttribute('aria-label', label); b.innerHTML = html || ''; return b; }
  function each(q, f) { Array.prototype.forEach.call(m.querySelectorAll(q), f); }

  // ---- a rubric of more than a line shows its first clause (or the clauses of its first two lines); the rest waits in the page, whole, for a touch.
  // The point after a short word (℣., n., S.) ends no clause
  function fold(r) {
    r.setAttribute('data-ty', '1'); var a = r.querySelector('.o-la') || r; if (!a.offsetHeight) return;
    var lh = parseFloat(getComputedStyle(a).lineHeight), top = a.getBoundingClientRect().top, lines = Math.round(a.offsetHeight / lh); if (lines < 2) return;
    var w = d.createTreeWalker(a, NodeFilter.SHOW_TEXT), n, N = [], one = null, two = null, g = d.createRange();
    while ((n = w.nextNode())) N.push(n);
    N.forEach(function (n, k) {
      var re = /[.;:](?=\s)/g, x; while ((x = re.exec(n.data))) {
        if (x[0] === '.' && !/[A-Za-z\u00c0-\u017f]{3}$/.test(n.data.slice(0, x.index))) continue;
        g.setStart(n, x.index); g.setEnd(n, x.index + 1); var ln = Math.round((g.getBoundingClientRect().top - top) / lh - .1);
        if (ln < 1) one = [k, x.index + 1]; else if (ln < 2) two = [k, x.index + 1];
      }
    });
    var c = one || (lines > 2 ? two : null); if (!c) return;
    N.forEach(function (n, k) {
      if (k < c[0]) return; var t = k === c[0] ? n.splitText(c[1]) : n; if (!t.data.trim() && k === N.length - 1) return;
      var s = d.createElement('span'); s.className = 'ty-rest'; t.parentNode.insertBefore(s, t); s.appendChild(t);
    });
    r.classList.add('ty-cut'); r.tabIndex = 0; r.setAttribute('role', 'button'); r.setAttribute('aria-expanded', 'false');
  }
  function unfold(r) {
    Array.prototype.forEach.call(r.querySelectorAll('.ty-rest'), function (s) { var p = s.parentNode; while (s.firstChild) p.insertBefore(s.firstChild, s); s.remove(); p.normalize(); });
    r.classList.remove('ty-cut'); r.removeAttribute('data-ty'); r.removeAttribute('role'); r.removeAttribute('tabindex'); r.removeAttribute('aria-expanded');
  }
  m.addEventListener('click', function (e) { var r = e.target.closest('.ty-cut'); if (r && !e.target.closest('button, a')) r.setAttribute('aria-expanded', r.classList.toggle('ty-open')); });
  m.addEventListener('keydown', function (e) { if ((e.key === 'Enter' || e.key === ' ') && e.target.classList.contains('ty-cut')) { e.preventDefault(); e.target.click(); } });

  // ---- a star or a dagger never begins a line: it stays with the word before it
  function star(s) {
    s.setAttribute('data-ts', '1'); if (!/^\s*[*\u2020]/.test(s.textContent)) return;
    var p = s.previousSibling; if (p && p.nodeType === 1) p = p.lastChild; if (p && p.nodeType === 3 && / $/.test(p.data)) p.data = p.data.replace(/ $/, '\u00a0');
  }
  // ---- the lines that the page's own marks do not tell apart, so that every Office (1909, 1954, 1962, the Little Office, the Dead) has them alike (28 Dec 2026).
  // Classes only, and the star of a responsory in red as elsewhere; no word is changed.
  //   ty-v: a verse with its star outside a psalm (Te Deum, Réquiem ætérnam); ty-go: what is repeated of a responsory, from the star; ty-src: where a lesson is taken from (1962 prints it
  //   without a mark); ty-psn: a psalm that follows another under one antiphon; ty-nox: the first antiphon under a name, which needs no cross to part it from what is before
  var SRC = /^(De (libro|Epístola|Act)|De \S+ Prophéta|Secúndum |Léctio |(Ex )?Homilía |Sermo |Ex |Incipit |Séquitur in )/;
  var seen0 = null, seenN = 0;
  function marks() {
    var all = m.querySelectorAll('.o-h, .o-l, .o-lp, .o-chant'), last = '', sec = ''; if (!all.length || (all[0] === seen0 && all.length === seenN)) return; seen0 = all[0]; seenN = all.length;   // (once for each Hour drawn)
    Array.prototype.forEach.call(all, function (e) {
      if (e.classList.contains('o-h')) { last = 'h'; sec = e.textContent.trim(); return; }
      if (e.classList.contains('o-chant')) { last = 'chant'; return; }
      if (e.parentElement.closest('.o-lp')) return; var c = e.classList, la = e.querySelector('.o-la') || e, t = la.textContent.trim(); if (!t) return;
      if (c.contains('rubl')) { if (last !== 'h') last = 'r'; return; }
      if (c.contains('pst')) { c.toggle('ty-psn', !/^(h|ant|r|chant)$/.test(last)); last = 'pst'; return; }
      if (c.contains('ant')) { c.toggle('ty-nox', last === 'h'); last = 'ant'; return; }
      if (c.contains('vs')) { last = 'vs'; return; }
      if (c.contains('vr')) { last = /Amen\.?$/.test(t) ? 'amen' : 'vr'; return; }
      if (c.contains('rub')) { last = 'rub'; return; }
      if (/^\* /.test(t)) { c.add('ty-go'); [la].concat([].slice.call(e.querySelectorAll('.o-en'))).forEach(function (x) { var n = x.firstChild; if (n && n.nodeType === 3 && /^\s*\* /.test(n.data)) { n.data = n.data.replace(/^\s*\*/, ''); var r = d.createElement('span'); r.className = 'r'; r.textContent = '*'; x.insertBefore(r, n); } }); }
      else if (c.contains('ty-go')) { /* (seen before) */ }
      else if (last === 'amen' && /^Lectio/.test(sec) && t.length < 91 && SRC.test(t)) c.add('ty-src');
      else if (!c.contains('ty-src') && [].some.call(la.children, function (r) { return r.className === 'r' && r.textContent === '*'; }) && la.firstChild.nodeType === 3) c.add('ty-v');
      last = c.contains('ty-v') ? 'vs' : '';
    });
  }
  // the English under a chant: each versicle and response on a line of its own that hangs from its sign, as the Latin's do (29 Dec 2026; no word is changed)
  function lines(e) {
    e.setAttribute('data-ln', '1'); var S = [[]], sign = /^\s*[\u2123\u211f]/;
    [].slice.call(e.childNodes).forEach(function (n) { if (n.nodeName === 'BR') { S.push([]); n.remove(); } else S[S.length - 1].push(n); });
    if (S.length < 2 && !sign.test(e.textContent)) return;
    S.forEach(function (L) { if (!L.length) return; var s = d.createElement('span'); s.className = 'ty-ln'; L.forEach(function (n) { s.appendChild(n); }); while (s.firstChild && s.firstChild.nodeType === 3 && !s.firstChild.data.trim()) s.firstChild.remove(); var f = s.firstElementChild; if (f && f === s.firstChild && f.classList.contains('r') && sign.test(f.textContent)) s.classList.add('ty-hg'); e.appendChild(s); });
  }
  // two languages side by side keep their own columns
  function cols() { var p = m.querySelector('.o-lp.vs:not(.no-en), .o-lp.vr:not(.no-en)'); B.classList.toggle('ty-cols', !!p && getComputedStyle(p).display === 'grid'); }
  var busy = false;
  function work() { if (busy) return; busy = true; cols(); marks(); each('.o-tr:not([data-ln])', lines); each('.o-l.rubl:not([data-ty])', fold); each('.o-l:not(.rubl):not(.o-lp) > .r:not(.vn):not([data-ts]), .o-lp:not(.rubl) > :is(.o-la, .o-en) > .r:not(.vn):not([data-ts]), .o-tr > .r:not(.vn):not([data-ts])', star); ob.takeRecords(); busy = false; }
  var ob = new MutationObserver(work); ob.observe(m, {childList: true, subtree: true}); work(); addEventListener('resize', cols);
  // (measured again once the letters have come, as a fallback letter has other widths)
  if (d.fonts && d.fonts.status !== 'loaded') d.fonts.ready.then(function () { each('.o-l.rubl[data-ty]:not(.ty-open)', function (r) { unfold(r); fold(r); }); });

  // on paper the long rubric of the Office of the Dead is not folded
  addEventListener('beforeprint', function () { each('.o-dead-w', function (e) { e.open = true; }); });

  // ---- the sky: one button, and on a phone the name of the Hour too, open the sheet of contents (js/shell.js)
  var hero = d.querySelector('.ph-ohero'), cap = d.querySelector('.ph-cap'), toc = cap && cap.querySelector('.ph-cap-b'), sh = d.querySelector('.ph-toc'), dm = d.getElementById('dayMeta');
  if (hero && toc) {
    var mb = mk('ty-menu hide-print', 'The Hours, the day and the settings', '<svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true"><path d="M3 9h20M3 17h20" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>');
    hero.appendChild(mb); mb.addEventListener('click', function () { toc.click(); });
    // Emergency Rites one tap away, as at the head of every other section (Joseph, 28 Dec 2026): the red cross beside the button, on a phone and a tablet
    var ec = d.querySelector('.top-tools > .em-cross'); if (ec) { ec = ec.cloneNode(true); ec.className = 'ty-em hide-print'; hero.appendChild(ec); }
    hero.addEventListener('click', function (e) { if (phone() && e.target.closest('.ph-on, .ph-oday')) toc.click(); });
  }
  // the day stands on the sky only when it is not today
  function away() { B.classList.toggle('ty-away', !!dm && !/Today/.test(dm.textContent)); }
  away(); if (dm) new MutationObserver(away).observe(dm, {childList: true, characterData: true, subtree: true});

  // ---- the sheet: the day at its head, and at its foot Search, Settings and Emergency; each presses the page's own button
  function press(q) { var b = d.querySelector(q); if (b) b.click(); }
  function leave(q) { return function () { var x = sh.querySelector('.ph-toc-x'); if (x) x.click(); setTimeout(function () { press(q); }, 280); }; }
  function turn(q) { return function () { press(q); setTimeout(function () { if (!sh.hidden) toc.click(); }, 900); }; }   // (the sheet is drawn again with the new day)
  function dress() {
    if (!sh.firstChild || sh.querySelector('.ty-day')) return; var h = sh.querySelector('.ph-toc-h'); if (!h) return;
    var t = dm ? dm.textContent.trim() : '', row = d.createElement('div'); row.className = 'ty-day'; row.setAttribute('role', 'group'); row.setAttribute('aria-label', 'The day');
    [['The day before', '\u2039', turn('#prevDay')], [t + ', choose a day', t, leave('#dayMeta')], ['The day after', '\u203a', turn('#nextDay')]].forEach(function (x) { var b = mk('', x[0]); b.textContent = x[1]; b.addEventListener('click', x[2]); row.appendChild(b); });
    h.insertBefore(row, h.firstChild.nextSibling);
    var f = Array.prototype.map.call(d.querySelectorAll('.ph-oday > span'), function (s) { return s.textContent.trim(); }).filter(Boolean).join(', ');
    if (f) { var p = d.createElement('p'); p.className = 'ty-feast'; p.textContent = f; h.parentNode.insertBefore(p, h.nextSibling); }
    var ft = d.createElement('div'); ft.className = 'ty-tools';
    [['Search', '.top .srch-btn'], ['Settings', '.ph-cap-g'], ['Emergency', '.top .em-cross', 'ty-em']].forEach(function (x) { var b = mk(x[2] || '', x[0]); b.textContent = x[0]; b.addEventListener('click', leave(x[1])); ft.appendChild(b); });
    sh.appendChild(ft);
  }
  if (sh && toc) new MutationObserver(dress).observe(sh, {childList: true});

  // ---- one play button, for the chant on the screen
  if (cap) {
    var PL = '<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 3l12 7-12 7z" fill="currentColor"/></svg>', PA = '<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 3h3.500v14H5zM11.500 3H15v14h-3.500z" fill="currentColor"/></svg>';
    var pb = mk('ty-play', 'Play the chant on the screen', PL), was = false; cap.appendChild(pb);
    var own = function (c) { var p = c.previousElementSibling; for (var i = 0; p && i < 3; i++, p = p.previousElementSibling) { var b = p.matches('.pl-row, .pst, .o-lp') && p.querySelector('.pl-btn'); if (b) return b; } return null; };
    var pick = function () {
      var on = m.querySelector('.pl-btn.on.playing'), C = m.querySelectorAll('.o-chant'), i, r, b; if (on) return on;
      for (i = 0; i < C.length; i++) { r = C[i].getBoundingClientRect(); if (r.top > innerHeight - 60) break; if (!r.height || r.bottom < 60) continue; b = own(C[i]); if (b) return b; }
      return null;
    };
    var see = function () { var b = pick(), on = !!(b && b.classList.contains('playing')); pb.hidden = !b; if (was !== on) { was = on; pb.innerHTML = on ? PA : PL; pb.setAttribute('aria-label', on ? 'Pause the chant' : 'Play the chant on the screen'); } };
    pb.addEventListener('click', function () { var b = pick(); if (b) b.click(); }); see();
    setInterval(function () { if (phone() && B.classList.contains('ty-foot')) see(); }, 700);
  }

  // ---- while one reads on there is only the page: the line (a phone), or the row of the Hours (a computer), comes back when one scrolls back a little
  var y0 = scrollY, up = 0, st = 0;
  function scrolled() {
    var y = scrollY, end = R.scrollHeight - innerHeight - y; up = y < y0 ? up + y0 - y : 0;
    if (up > 24) B.classList.add('ty-foot'); else if (y > y0 + 2) B.classList.remove('ty-foot'); y0 = y;
    B.classList.toggle('ty-read', y > 160 && end > 260); B.classList.toggle('ty-end', y > 160 && end <= 260);
    if (see) { clearTimeout(st); st = setTimeout(see, 120); }
  }
  addEventListener('scroll', scrolled, {passive: true}); scrolled();

  // the width beside a computer's menu, for the sky
  var c = d.querySelector('.content'); if (c) { var wide = function () { R.style.setProperty('--cw', c.clientWidth / (R.classList.contains('ts-xl') ? 1.17 : R.classList.contains('ts-l') ? 1.08 : 1) + 'px'); }; wide(); new MutationObserver(wide).observe(R, {attributes: true, attributeFilter: ['class']});   // (the larger letters zoom the page: a width in it is so much less)
    if (window.ResizeObserver) new ResizeObserver(wide).observe(c); }
})();
