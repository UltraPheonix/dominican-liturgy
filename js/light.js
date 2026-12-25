/* light.js: the light of the season over the painting at the head of a page (Joseph, 25 Dec 2026: "make the UI even more beautiful with animations").
   Christmastide: slow glints of gold; Advent: a few embers rising; Easter to Ascension: gold rising; the octave of Pentecost: small flames coming down;
   our Lady's feasts: petals; the rest of the year: dust in a shaft of light; Lent: little of it; from Passion Sunday to Holy Saturday, Ash Wednesday
   and All Souls: nothing. The Office has its own sky (js/sky.js). Drawn small, 24 pictures a second, only while the painting is on the screen and the
   page is before the reader; off with Settings > Animations, with "reduce motion", or when the phone saves data. js/shell.js brings it in when the page is still. */
(function () {
  'use strict';
  var d = document, w = window, H = d.documentElement;
  function calm() { try { if (localStorage.getItem('anim') === 'off') return true; } catch (e) {} return matchMedia('(prefers-reduced-motion: reduce)').matches || (navigator.connection && navigator.connection.saveData); }
  if (calm() || /[?&](print|embed)=1/.test(location.search)) return;
  function day(y, m, n) { return Math.round(Date.UTC(y, m - 1, n) / 864e5); }
  function easter(y) { var a = y % 19, b = y / 100 | 0, c = y % 100, e = (b - (b + 8) / 25 | 0), f = (b - ((b + 8) / 25 | 0) + 1) / 3 | 0, h = (19 * a + b - (b / 4 | 0) - f + 15) % 30, l = (32 + 2 * (b % 4) + 2 * (c / 4 | 0) - h - c % 4) % 7, m = (a + 11 * h + 22 * l) / 451 | 0, g = h + l - 7 * m + 114; return day(y, g / 31 | 0, g % 31 + 1); }
  function kind(t) {
    var y = t.getFullYear(), m = t.getMonth() + 1, n = t.getDate(), D = day(y, m, n), E = easter(y), md = m * 100 + n, x = D - E, xm = day(y, 12, 25), adv = xm - ((new Date(y, 11, 25).getDay() + 6) % 7 + 1) - 21;
    if (md === 1102 || x === -46 || (x >= -14 && x < 0)) return '';
    if (/^(1208|202|211|325|531|815|822|908|912|1007|1121)$/.test(md)) return 'petal';
    if (md >= 1225 || md <= 113) return 'star';
    if (D >= adv && D < xm) return 'ember';
    if (x < -14 && x > -46) return 'ash';
    if (x >= 0 && x < 40) return 'rise';
    if (x >= 49 && x < 56) return 'flame';
    return 'mote';
  }
  var wide = /today\.html$/.test(location.pathname) && matchMedia('(min-width: 768px)').matches;
  var K = kind(new Date()); try { K = sessionStorage.getItem('lightKind') || K; } catch (e) {}   // (lightKind: for the tests)
  if (!K) return;
  //          how many on a phone, on a computer; size; colours
  var SET = {star: [16, 34, 15, ['255,236,190', '255,248,226', '255,221,150']], ember: [13, 22, 7, ['255,170,84', '255,206,130']], mote: [24, 44, 5, ['255,240,214', '255,228,186']], ash: [9, 16, 4, ['226,222,216']],
    rise: [20, 36, 7, ['255,224,150', '255,242,206']], flame: [12, 20, 9, ['255,128,52', '255,186,84', '255,92,40']], petal: [11, 18, 14, ['255,232,232', '240,176,188', '255,250,246']]}[K];
  function sprite(rgb, s) {   // one light, drawn once
    var c = d.createElement('canvas'), z = 64, g = c.getContext('2d'), q; c.width = c.height = z; g.translate(z / 2, z / 2);
    if (K === 'petal') { q = g.createLinearGradient(-14, -26, 14, 26); q.addColorStop(0, 'rgba(' + rgb + ',.95)'); q.addColorStop(1, 'rgba(' + rgb + ',.45)'); g.fillStyle = q; g.beginPath(); g.moveTo(0, -28); g.bezierCurveTo(20, -14, 18, 16, 0, 28); g.bezierCurveTo(-18, 16, -20, -14, 0, -28); g.fill(); return c; }
    q = g.createRadialGradient(0, 0, 0, 0, 0, 30); q.addColorStop(0, 'rgba(' + rgb + ',1)'); q.addColorStop(.12, 'rgba(' + rgb + ',.85)'); q.addColorStop(.4, 'rgba(' + rgb + ',.2)'); q.addColorStop(1, 'rgba(' + rgb + ',0)'); g.fillStyle = q;
    if (K === 'flame') g.scale(.5, 1); g.beginPath(); g.arc(0, 0, 30, 0, 7); g.fill();
    if (K === 'star') for (var i = 0; i < 2; i++) { g.rotate(i * Math.PI / 2); q = g.createLinearGradient(0, -31, 0, 31); q.addColorStop(0, 'rgba(' + rgb + ',0)'); q.addColorStop(.5, 'rgba(' + rgb + ',.95)'); q.addColorStop(1, 'rgba(' + rgb + ',0)'); g.fillStyle = q; g.beginPath(); g.moveTo(0, -31); g.quadraticCurveTo(1.2, 0, 0, 31); g.quadraticCurveTo(-1.2, 0, 0, -31); g.fill(); }
    return c;
  }
  var S = SET[3].map(function (c) { return sprite(c); }), R = Math.random, cv, g, host, P = [], W, HT, on = false, seen = false, last = 0, t0 = 0, io, ro, warm;
  function born(first) {
    var p = {x: R(), y: R(), s: .45 + R() * .75, i: R() * S.length | 0, a: R() * 6.3, v: .5 + R(), r: R() * 6.3, k: R()};
    if (!first) { if (K === 'ember' || K === 'rise') p.y = 1.04; else if (K === 'petal' || K === 'flame') p.y = -.06; }
    if (K === 'star') p.y = p.y * .62;
    return p;
  }
  function frame(t) {
    if (!on) return; requestAnimationFrame(frame);
    if (t - last < 40) return; var dt = Math.min(.1, (t - last) / 1000 || .04); last = t; if (!t0) t0 = t;
    var life = Math.min(1, (t - t0) / 2600), T = t / 1000, i, p, o, z, x, y; g.clearRect(0, 0, W, HT); g.globalCompositeOperation = K === 'petal' ? 'source-over' : 'lighter';
    if (!wide && (K === 'mote' || K === 'star' || K === 'rise')) { g.globalAlpha = life * (.085 + .03 * Math.sin(T * .35)); g.fillStyle = warm; g.fillRect(0, 0, W, HT); }   // (the light it comes in)
    for (i = 0; i < P.length; i++) {
      p = P[i]; p.a += dt * p.v;
      if (K === 'star') { o = Math.pow(Math.max(0, Math.sin(p.a * .8)), 3); if (Math.sin(p.a * .8) < -.98) { p.x = R(); p.y = R() * .62; } p.y += dt * .0012; }
      else if (K === 'ember' || K === 'rise') { p.y -= dt * (.016 + .02 * p.v * p.k); p.x += Math.sin(p.a) * dt * .012; o = Math.min(1, Math.max(0, p.y * 1.5)) * (.55 + .45 * Math.sin(p.a * 2.3)); if (p.y < -.05) P[i] = born(); }
      else if (K === 'petal') { p.y += dt * (.022 + .016 * p.v); p.x += Math.sin(p.a * .7) * dt * .03; p.r += dt * .5 * (p.k - .5); o = .78 * Math.min(1, (1 - p.y) * 3.2); if (p.y > 1.05) P[i] = born(); }
      else if (K === 'flame') { p.y += dt * (.03 + .02 * p.v); p.x += Math.sin(p.a) * dt * .01; o = (.6 + .4 * Math.sin(p.a * 5)) * Math.min(1, (1 - p.y) * 2.4); if (p.y > 1) P[i] = born(); }
      else { p.x += dt * (.004 + .004 * Math.sin(p.a * .5)); p.y += dt * .004 * Math.cos(p.a * .4); if (p.x > 1.03) { P[i] = born(); P[i].x = -.02; } z = Math.abs((p.x - .1) * .8 - p.y * .62 - .12); o = (.16 + .84 * Math.max(0, 1 - z * 2.6)) * (.55 + .45 * Math.sin(p.a)); }
      z = SET[2] * p.s * (K === 'star' ? .5 + o : 1) * cv._q * 2; x = p.x * W; y = p.y * HT; g.globalAlpha = Math.max(0, Math.min(1, o * life * (K === 'petal' ? 1 : .9)));
      if (K === 'petal') { g.save(); g.translate(x, y); g.rotate(p.r); g.scale(.55 + .45 * Math.abs(Math.cos(p.a)), 1); g.drawImage(S[p.i], -z / 2, -z / 2, z, z); g.restore(); }
      else g.drawImage(S[p.i], x - z / 2, y - z / 2, z, z);
    }
  }
  function run() { var go = seen && !d.hidden && !H.classList.contains('no-anim') && cv && cv.isConnected; if (go && !on) { on = true; last = 0; requestAnimationFrame(frame); } else if (!go) { on = false; if (cv && H.classList.contains('no-anim')) g.clearRect(0, 0, W, HT); } }
  function size() { if (!host) return; var r = (wide ? cv : host).getBoundingClientRect(), q = Math.min(1.5, w.devicePixelRatio || 1); if (!r.width) return; cv._q = q; W = cv.width = Math.round(r.width * q); HT = cv.height = Math.round(r.height * q);
    warm = g.createLinearGradient(0, 0, W * .8, HT); warm.addColorStop(0, 'rgba(255,236,196,1)'); warm.addColorStop(.5, 'rgba(255,226,170,.35)'); warm.addColorStop(1, 'rgba(255,226,170,0)'); }
  function find() {   // the painting at the head of the page
    if (wide) return d.querySelector('.content');   // (there the painting lies under the whole page)
    var L = d.querySelectorAll('.cov:not(.cov-wait) > .cov-pic, .rt-hero > .rt-pic, #mhead, .td-day'), i, r;
    for (i = 0; i < L.length; i++) { r = L[i].getBoundingClientRect(); if (r.width > 240 && r.height > 150) return L[i]; }
    return null;
  }
  function lay() {
    var h = find(); if (h === host && cv && cv.isConnected) return; if (io && host) { io.unobserve(host); ro.unobserve(host); } host = h; seen = false; run(); if (!h) return;
    if (!cv) { cv = d.createElement('canvas'); cv.className = 'lightc hide-print' + (wide ? ' lightp' : ''); cv.setAttribute('aria-hidden', 'true'); g = cv.getContext('2d'); var n = SET[innerWidth < 768 ? 0 : 1]; while (n--) P.push(born(1));
      io = new IntersectionObserver(function (E) { E.forEach(function (e) { if (e.target === host) seen = e.isIntersecting; }); run(); }); ro = new ResizeObserver(size); }
    if (/(cov|rt)-pic/.test(h.className)) h.appendChild(cv); else h.insertBefore(cv, h.firstChild);
    t0 = 0; size(); io.observe(h); ro.observe(h);
  }
  var wait; new MutationObserver(function () { if (!wait) wait = setTimeout(function () { wait = 0; lay(); }, 400); }).observe(d.body, {childList: true, subtree: true});
  d.addEventListener('visibilitychange', run); new MutationObserver(run).observe(H, {attributes: true, attributeFilter: ['class']});
  lay();
})();
