/* One experience for every page that is prayed from (28 Dec 2026): the painting has one button, one sheet holds the day, the parts and the tools, and one line at
   the foot comes back when one scrolls back. The model is the Office (js/office-look.js). It presses the page's own buttons and changes no word (one.css). */
(function () {
  'use strict';
  var d = document, B = d.body, R = d.documentElement, $ = function (q) { return d.querySelector(q); }, all = function (q) { return Array.prototype.slice.call(d.querySelectorAll(q)); };
  var page = B.classList.contains('ph-index') ? 'mass' : B.classList.contains('ph-rites') ? 'rites' : ''; if (!page) return;
  function el(t, c, x) { var e = d.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; }
  function btn(c, x, label, f) { var b = el('button', c, x); b.type = 'button'; if (label) b.setAttribute('aria-label', label); b.addEventListener('click', f); return b; }
  function press(q) { var b = typeof q === 'string' ? $(q) : q; if (b) b.click(); }
  var MENU = '<svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true"><path d="M3 9h20M3 17h20" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>';
  var PL = '<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 3l12 7-12 7z" fill="currentColor"/></svg>', PA = '<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 3h3.500v14H5zM11.500 3H15v14h-3.500z" fill="currentColor"/></svg>';
  var CF = {
    mass: {cover: function () { return $('#mhead'); }, h1: '#mhead .mass-head h1', parts: '#jump a', day: ['#prevDay', '#dayDate', '#nextDay'], sub: ['#mhead .ph-kick', '#mhead .rubric-line'], set: '.tm-chip', print: null},
    rites: {cover: function () { return $('#rites .rt-hero:not(.rt-cov)'); }, h1: '#rites .rt-hero h1', parts: '.rt-steps a', day: null, sub: ['#rites .rt-hla'], set: '.rt-setbtn', print: '.rt-act .rt-print'}
  }[page];

  // ---- the opening
  function fit(h) {   // the largest of the site's sizes at which a name keeps to three lines and no word is cut
    var S = [68, 60, 54, 48, 42, 37], i, w = h.clientWidth; for (i = 0; i < S.length; i++) { h.style.setProperty('--one-h', S[i] + 'px'); if (h.scrollWidth <= w + 1 && h.offsetHeight <= S[i] * (S[i] > 60 ? 2.1 : 3.1)) break; }
  }
  function dress() {
    var c = CF.cover(); B.classList.toggle('one', !!c); if (!c || innerWidth > 767) return;
    if (!c.querySelector('.one-menu')) { var m = btn('one-menu hide-print', null, 'Contents and settings', open); m.innerHTML = MENU; c.appendChild(m); }
    var h = $(CF.h1); if (h && h.getAttribute('data-one') !== h.textContent) { h.setAttribute('data-one', h.textContent); fit(h); }
    if (page === 'mass' && h) { var t = ($('#dayDate') || {}).textContent || '', dt = $('.one-date'); if (!dt || !dt.isConnected) { dt = el('p', 'one-date hide-print'); h.parentNode.insertBefore(dt, h.parentNode.firstChild); } var s = /Today/.test(t) ? '' : t.trim(); if (dt.textContent !== s) dt.textContent = s; dt.hidden = !s; }
    if (page === 'rites') { var sb = $(CF.set); B.classList.toggle('one-plain', !sb || /^\s*Settings\s*$/.test(sb.textContent)); }
  }

  // ---- the line at the foot
  var line = el('div', 'one-line hide-print'), nm = btn('one-name', null, 'Contents and settings', open), pb = btn('one-play', null, 'Play the chant on the screen', function () { var b = pick(); if (b) b.click(); }), nt = el('span');
  nm.innerHTML = MENU.replace(/26/g, '22'); nm.appendChild(nt); pb.innerHTML = PL; line.appendChild(nm); line.appendChild(pb); B.appendChild(line);
  function pick() { var on = $('.pl-btn.playing'); if (on) return on; var P = all('#mass .pl-btn, #rites .pl-btn'), i, r, best = null; for (i = 0; i < P.length; i++) { r = P[i].getBoundingClientRect(); if (r.top > innerHeight * .7) break; if (r.width) best = P[i]; } return best; }
  function see() { var b = pick(), on = !!(b && b.classList.contains('playing')); pb.hidden = !b; if (pb._on !== on) { pb._on = on; pb.innerHTML = on ? PA : PL; pb.setAttribute('aria-label', on ? 'Pause the chant' : 'Play the chant on the screen'); }
    var p = $(CF.parts + '.on') || $(CF.parts); nt.textContent = p ? p.textContent : ($(CF.h1) || {}).textContent || ''; }
  var y0 = scrollY, up = 0, st = 0;
  function scrolled() { var y = scrollY, end = R.scrollHeight - innerHeight - y; up = y < y0 ? up + y0 - y : 0; if (up > 24) B.classList.add('one-back'); else if (y > y0 + 2) B.classList.remove('one-back'); y0 = y; B.classList.toggle('one-read', y > 160 && end > 260); clearTimeout(st); st = setTimeout(see, 100); }
  addEventListener('scroll', scrolled, {passive: true});

  // ---- the sheet
  var scrim = el('div', 'one-scrim hide-print'), sh = el('div', 'one-sheet hide-print'), from = null; scrim.hidden = sh.hidden = true; sh.setAttribute('role', 'dialog'); sh.setAttribute('aria-modal', 'true'); sh.setAttribute('aria-label', 'Contents and settings'); B.appendChild(scrim); B.appendChild(sh);
  function close() { sh.classList.remove('open'); scrim.classList.remove('open'); setTimeout(function () { sh.hidden = scrim.hidden = true; }, 280); if (from && from.isConnected) from.focus({preventScroll: true}); }
  function leave(q) { return function () { close(); setTimeout(function () { press(q); }, 290); }; }
  function draw() {
    sh.textContent = ''; var top = el('div', 'one-top');
    if (CF.day) { var row = el('div', 'one-day'), t = $(CF.day[1]).textContent.trim(); row.setAttribute('role', 'group'); row.setAttribute('aria-label', 'The day');
      row.appendChild(btn('', '\u2039', 'The day before', function () { press(CF.day[0]); setTimeout(draw, 900); })); row.appendChild(btn('', t, t + ', choose a day', leave(CF.day[1]))); row.appendChild(btn('', '\u203a', 'The day after', function () { press(CF.day[2]); setTimeout(draw, 900); })); top.appendChild(row); }
    else top.appendChild(el('span', '', ($(CF.h1) || {}).textContent || ''));
    top.appendChild(btn('one-x', '\u00d7', 'Close', close)); sh.appendChild(top);
    var s = CF.sub.map(function (q) { var e = $(q); return e ? e.textContent.trim() : ''; }).filter(Boolean); s.forEach(function (x) { sh.appendChild(el('p', 'one-sub', x)); });
    var P = all(CF.parts); if (P.length) { var ol = el('ol', 'one-parts'); P.forEach(function (a) { var li = el('li'); li.appendChild(btn(a.classList.contains('on') ? 'on' : '', a.textContent, null, function () { close(); setTimeout(function () { a.click(); }, 40); })); ol.appendChild(li); }); sh.appendChild(ol); }
    var ft = el('div', 'one-tools'); [['Search', '.top .srch-btn'], ['Settings', CF.set], CF.print && $(CF.print) ? ['Print', CF.print] : null, ['Emergency', '.top .em-cross', 'one-em']].forEach(function (x) { if (x) ft.appendChild(btn(x[2] || '', x[0], null, leave(x[1]))); }); sh.appendChild(ft);
  }
  function open(e) { from = e && e.currentTarget; draw(); sh.hidden = scrim.hidden = false; requestAnimationFrame(function () { sh.classList.add('open'); scrim.classList.add('open'); sh.querySelector('.one-x').focus({preventScroll: true}); }); }
  scrim.addEventListener('click', close); sh.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });

  var w = 0; new MutationObserver(function () { if (w) return; w = requestAnimationFrame(function () { w = 0; dress(); }); }).observe($('#mass') ? $('.content') : $('#rites'), {childList: true, subtree: true, characterData: true});
  dress(); scrolled(); addEventListener('resize', function () { var h = $(CF.h1); if (h) h.removeAttribute('data-one'); dress(); });
})();
