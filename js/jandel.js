/* The notation of the Antiphonary of 1862 (Master Jandel), chosen in the Office's Settings ("Chant style"; Joseph, 23 Dec 2026).
   That book prints three notes: the long (a square with a tail), the square and the diamond. data/chant/j62.json has the shape
   of every note of the pieces read from it (op/J…), as the page prints them (tools/chant/jandel/): "s" square, "d" diamond,
   "r" "R" tail on the right, down or up, "l" "L" on the left; "." before a note that does not touch the one before.
   A chant that is not from that book is drawn as always. The signs of flat and natural stand by the line, as in js/flats.js. */
(function () {
  'use strict';
  var KEY = 'officeStyle', DATA = null, wait = null, C0 = 0xE100, SH = 'srRlLd';
  var U = 4.7, HD = 8.4, TAIL = 17.5, FS = 21.3, FONT = "'Crimson Text', serif", RED = 'var(--rubric, #b3121f)';      // U = half a space
  function on() { try { return localStorage.getItem(KEY) === '1862'; } catch (e) { return false; } }
  function load() {
    if (DATA) return Promise.resolve(DATA);
    return wait || (wait = fetch('data/chant/j62.json').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) { DATA = j; return j; }).catch(function () { wait = null; return null; }));
  }
  var BAR = /^(?:[cf]b?\d|::|:|;\d?|,\d?|)$/;
  // the shapes written into the score, each before its note (letters of the private area, so that a score can be cut like any other)
  function mark(g, id) {
    var s = DATA && DATA[id], S = s && s.match(/\.?[srRlLd]/g), k = 0, i = g.lastIndexOf('%%'), h = i < 0 ? '' : g.slice(0, i + 2);
    if (!S) return g;
    var o = g.slice(h.length).replace(/\(([^()]*)\)/g, function (all, n) {
      if (BAR.test(n.trim())) return all;
      return '(' + n.replace(/[a-mA-M](?![xyXY#])/g, function (c) { var x = S[k++] || '.s'; return String.fromCharCode(C0 + SH.indexOf(x.slice(-1)) + (x.length > 1 ? 8 : 0)) + c; }) + ')';
    });
    return k === S.length ? h + o : g;                                   // another number of notes: the score is not the one that was read
  }
  function clean(g) { return g.replace(/[\uE100-\uE10F]/g, ''); }
  function marked(g) { return /[\uE100-\uE10F]/.test(g); }
  function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
  function parse(g) {
    g = g.slice(g.lastIndexOf('%%') + 1 && g.lastIndexOf('%%') + 2);
    var T = [], re = /([^()]*)\(([^()]*)\)/g, m, clef = null, B = null, rom = null, word = true, K0 = 0;
    while ((m = re.exec(g))) {
      var n = m[2].trim(), c = /^([cf])(b?)([1-4])$/.exec(n), raw = m[1];
      if (c) { if (!clef) { clef = c; B = 2 * (+c[3] - 1) + (c[1] === 'c' ? -1 : 3); } rom = null; continue; }
      var t = raw.replace(/<i>[^<]*<\/i>/g, function (x) { return /[*†]/.test(x) ? x.replace(/<[^>]*>/g, '') : x; }), it = {};
      it.verse = /<sp>V\/?<\/sp>|℣/.test(t); t = t.replace(/<sp>V\/?<\/sp>\.?|℣\.?/g, '').replace(/<sp>[^<]*<\/sp>/g, '').replace(/<[^>]*>/g, '');
      it.start = word || /^\s/.test(t); word = /\s$/.test(t); t = t.trim();
      if (/^\*/.test(t) && t.length > 1) { it.star = true; t = t.slice(1).trim(); }
      if (it.start) rom = null;
      if (/^(::|:|;|,)\d?$/.test(n) || n === '') { if (n) { it.bar = n.replace(/\d/, ''); rom = null; } if (t === '*') { it.star = true; t = ''; } it.text = t; if (!n) { it.notes = []; it.k = K0; } if (n || t || it.verse || it.star) T.push(it); continue; }
      it.text = t; it.notes = []; var q, r2 = /([a-m])([xyXY])|([\uE100-\uE10F])?([a-mA-M])/g;
      while ((q = r2.exec(n))) {
        if (q[1]) { rom = q[2].toLowerCase(); continue; }
        var s = q[3] ? q[3].charCodeAt(0) - C0 : 8, p = q[4].toLowerCase().charCodeAt(0) - 100, isB = B !== null && (p - B) % 7 === 0;
        it.notes.push({p: p, s: SH.charAt(s & 7), gap: s > 7, b: isB ? (rom === 'x' ? 'x' : 'y') : ''});
      }
      it.k = K0; K0 += it.notes.length; T.push(it);
    }
    return {clef: clef || ['', 'c', '', '4'], T: T, B: B};
  }
  var cv = null;
  function tw(s, f) { cv = cv || document.createElement('canvas').getContext('2d'); cv.font = f; return cv.measureText(s).width; }
  function draw(g, W, o) {
    var P = parse(g), T = P.T, f = FS + 'px ' + FONT, i, cap = null, ink = 'currentColor';
    T.forEach(function (it, j) { var n = null; for (var k = j + 1; k < T.length; k++) if (T[k].text || T[k].verse || T[k].star) { if (!T[k].start && !T[k].bar) n = T[k]; break; } it.last = !n; it.go = !!n; });       // go: the word goes on
    if (o && o.dropCap && T.length && T[0].text) { cap = T[0].text.charAt(0); T[0].text = T[0].text.slice(1); }
    var CF = 21, capW = cap ? Math.max(tw(cap, '46px ' + FONT), 24) + 8 : 0;
    // one syllable with its notes, as it stands on a line where the B is now flat (st) or not
    function size(it, st) {
      it.sg = [];
      it.tw = it.text ? tw(it.text, f) : 0;
      it.pre = (it.verse ? tw('℣. ', f) + 2 : 0) + (it.star ? tw('* ', f) + 1 : 0);
      if (it.bar) { it.w = Math.max(it.bar === '::' ? 20 : 15, it.tw + it.pre + 6); return st; }
      var x = 0;
      it.notes.forEach(function (n, q) {
        if (q) x += n.gap ? HD + 5 : HD - .3;
        n.x = x;
        if (n.b && (n.b === 'x') !== (st === 'x')) {                         // the sign stands before the group of notes that touch
          var a = q; while (a > 0 && !it.notes[a].gap) a--;
          var ax = it.notes[a].x; for (var z = a; z <= q; z++) it.notes[z].x += 9.5; x += 9.5; it.sg.push({n: q, k: n.b, x: ax}); st = n.b;
        }
      });
      it.nw = it.notes.length ? x + HD : 0; it.w = Math.max(it.nw + 8, it.pre + it.tw + (it.last ? 7 : 0));
      if (!it.last && it.text && it.w - it.tw - it.pre > .5) it.w = Math.max(it.w, it.pre + it.tw + 9);
      return st;
    }
    var L = [], cur = {it: [], w: CF, x0: capW}, st = '';
    T.forEach(function (it) {
      var s2 = size(it, st);
      if (cur.w + it.w > W - cur.x0 - 9 && cur.it.length && !it.bar) { L.push(cur); cur = {it: [], w: CF, x0: 0}; s2 = size(it, ''); }
      cur.it.push(it); cur.w += it.w; st = s2;
    });
    if (cur.it.length) L.push(cur);
    var hi = 6, lo = 0; T.forEach(function (it) { (it.notes || []).forEach(function (n) { hi = Math.max(hi, n.p + (/[RL]/.test(n.s) ? 4 : 0)); lo = Math.min(lo, n.p - (/[rl]/.test(n.s) && n.p < 1 ? 3.4 : 0)); }); });
    var up = (hi - 6) * U + 14, dn = Math.max(-lo * U + 22, 30), H = up + 6 * U + dn + 8, out = [];
    var line = function (x1, y1, x2, y2, w) { return '<path d="M' + r(x1) + ' ' + r(y1) + 'L' + r(x2) + ' ' + r(y2) + '" stroke="' + ink + '" stroke-width="' + w + '" fill="none"/>'; };
    function r(v) { return Math.round(v * 100) / 100; }
    function text(x, y, s, fill, size) { return '<text x="' + r(x) + '" y="' + r(y) + '" font-size="' + (size || FS) + '" fill="' + (fill || ink) + '" style="font-family:' + FONT + '">' + esc(s) + '</text>'; }
    L.forEach(function (ln, li) {
      var y0 = up + 6 * U, Y = function (p) { return y0 - p * U; }, X0 = ln.x0, end = li === L.length - 1, wd = end ? Math.min(W, X0 + ln.w + 2) : W, x = X0 + CF, s = '', base = y0 + dn;
      var ends = ln.it.filter(function (a) { return a.last || a.bar; }).length, free = W - X0 - ln.w - 7, ex = end ? 0 : Math.min(26, free / Math.max(ends, 1)), all = end ? 0 : Math.max(0, free - ex * ends) / ln.it.length;
      for (i = 0; i < 4; i++) s += line(X0, Y(2 * i), wd, Y(2 * i), .7);
      if (!li && cap) {
        s += text(0, base, cap, null, 46);
        if (o.label) s += text(1, up + 3, o.label, null, 12.8); if (o.label && o.mode) s += text(1, up + 16, 't. ' + o.mode + '.', null, 12.8);
      }
      var c = P.clef, cy = Y(2 * (+c[3] - 1)), cx = X0 + (c[1] === 'f' ? 9 : 2);
      if (c[1] === 'f') s += '<rect x="' + (X0 + 1) + '" y="' + r(cy - 4) + '" width="6" height="8" fill="' + ink + '"/>';
      s += '<path d="M' + cx + ' ' + r(cy - 11) + 'l9 3.6v5.8l-9 -3.6zM' + cx + ' ' + r(cy + 1.6) + 'l9 3.6v5.8l-9 -3.6z" fill="' + ink + '"/>';
      ln.it.forEach(function (it, at) {
        var add = all + (it.last || it.bar ? ex : 0), tx = x;
        if (it.verse) { s += text(tx, base, '℣.', RED); tx += tw('℣. ', f) + 2; }
        if (it.star) { s += text(tx, base, '*', RED); tx += tw('* ', f) + 1; }
        if (it.bar) {
          var bx = x + it.w / 2 - 3, full = it.bar === '::' || it.bar === ':';
          s += line(bx, Y(full ? 6 : 5), bx, Y(full ? 0 : 1), 1); if (it.bar === '::') s += line(bx + 4.6, Y(6), bx + 4.6, Y(0), 1);
          if (it.text) s += text(tx, base, it.text, /^[*†]$/.test(it.text) ? RED : null);
        } else {
          it.sg.forEach(function (a) {
            var ax = x + a.x, ay = Y(it.notes[a.n].p);
            s += a.k === 'x' ? '<path d="M' + r(ax) + ' ' + r(ay - 12) + 'v16.5c5.4 -2.2 7.6 -5.4 6.4 -8.4c-1.2 -2.2 -4.4 -1.2 -6.4 2.2" fill="none" stroke="' + ink + '" stroke-width="1.15"/>'
              : '<path d="M' + r(ax) + ' ' + r(ay - 10) + 'v14.4l6 -2.6M' + r(ax) + ' ' + r(ay - 3.2) + 'l6 -2.6v14.4" fill="none" stroke="' + ink + '" stroke-width="1.25"/>';
          });
          it.notes.forEach(function (n, q) {
            var nx = x + n.x, y = Y(n.p), pr = it.notes[q - 1], h = HD / 2, l;
            if (n.p <= -2) for (l = -2; l >= n.p; l -= 2) s += line(nx - 2.6, Y(l), nx + HD + 2.6, Y(l), .7);
            if (n.p >= 8) for (l = 8; l <= n.p; l += 2) s += line(nx - 2.6, Y(l), nx + HD + 2.6, Y(l), .7);
            s += '<g class="pn pn' + ((o && o.k0 || 0) + it.k + q) + '" fill="currentColor">' + (n.s === 'd' ? '<path d="M' + r(nx + h) + ' ' + r(y - h - .8) + 'l' + (h + .3) + ' ' + (h + .8) + ' ' + (-h - .3) + ' ' + (h + .8) + ' ' + (-h - .3) + ' ' + (-h - .8) + 'z"/>'
              : '<rect x="' + r(nx) + '" y="' + r(y - h) + '" width="' + HD + '" height="' + HD + '"/>') + '</g>';
            if (pr && !n.gap && pr.s !== 'd' && n.s !== 'd' && Math.abs(pr.p - n.p) > 1) s += line(nx + .3, Y(pr.p), nx + .3, y, .9);
            if (n.s !== 's' && n.s !== 'd') { l = /[rR]/.test(n.s) ? nx + HD - .45 : nx + .45; s += line(l, y, l, y + (/[RL]/.test(n.s) ? -TAIL : TAIL), .95); }
          });
          if (it.text) { s += text(tx, base, it.text); if (it.go && at === ln.it.length - 1) s += text(tx + it.tw + 1, base, '-'); else if (it.go && it.w + add - it.tw - it.pre > 5) s += text(tx + it.tw + (it.w + add - it.tw - it.pre) / 2 - 3.4, base, '-'); }
        }
        x += it.w + add;
      });
      if (!end) { var nn = null; L[li + 1].it.some(function (a) { nn = a.notes && a.notes[0]; return nn; }); if (nn) s += '<rect x="' + r(W - 4) + '" y="' + r(Y(nn.p) - HD / 2) + '" width="4" height="' + HD + '" fill="' + ink + '"/>'; }
      out.push('<svg xmlns="http://www.w3.org/2000/svg" width="' + r(W) + '" height="' + r(H) + '" viewBox="0 0 ' + r(W) + ' ' + r(H) + '" aria-hidden="true">' + s + '</svg>');
    });
    return out.join('');
  }
  var ro = null;
  function put(box) {
    var d = box.__jd; if (!d) return;
    var W = Math.floor(box.clientWidth); if (W < 120) return;
    if (d.w === W && box.querySelector('.jd')) return;
    var e = box.querySelector('.jd'); if (!e) { e = document.createElement('div'); e.className = 'jd'; box.insertBefore(e, box.firstChild); }
    // the numbers of the notes, as the player gives them to the usual drawing (js/play.js): the note that sounds is lit here too
    if (d.o.k0 == null) { var k0 = Infinity; Array.prototype.forEach.call(box.querySelectorAll('.line .pn'), function (x) { var m = /\bpn(\d+)/.exec(x.getAttribute('class')); if (m) k0 = Math.min(k0, +m[1]); }); if (k0 < Infinity) d.o.k0 = k0; }
    d.w = W; e.innerHTML = draw(d.g, W, d.o); box.classList.add('j62');
  }
  // the box drawn as always (the player sings from that drawing), and this notation over it
  function show(box, g, opts) {
    var p = OPChant.render(box, clean(g), opts);
    return Promise.resolve(p).then(function () {
      box.__jd = {g: g, o: {dropCap: opts && opts.dropCap !== false, label: opts && opts.label, mode: opts && opts.mode}, w: 0}; put(box);
      if (typeof ResizeObserver === 'function') { ro = ro || new ResizeObserver(function (es) { es.forEach(function (x) { put(x.target); }); }); ro.observe(box); }
    });
  }
  window.Jandel = {on: on, load: load, mark: mark, clean: clean, marked: marked, draw: draw, show: show, KEY: KEY, has: function (id) { return !!(DATA && DATA[id]); }};
})();
