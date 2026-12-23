/* The notation of the chant, chosen in the site's Settings (Joseph, 23 Dec 2026: "separate them as global settings for the website, whether
   you want the Jandel style or the Solesmes style technically, or you want the new style visually or the old style visually"):
     chantRhythm  ''     the notes of the later books, sung as equal (the way of Solesmes)
                  '1862' long and short notes, as the books of Master Jandel print them: the long (a square with a tail), the square, the diamond
     chantLook    ''     the engraving of the later books (js/exsurge.min.js)
                  'old'  the drawing of the book of 1862
   Loaded by js/flats.js, only when one of the two is chosen. Every page draws its chant with exsurge, so the two settings are put there:
   the score is given to exsurge as always (its notes are what the player sings), and what it draws is changed or replaced, line by line.

   data/chant/j62.json has the shape of every note of the pieces read from the Antiphonary of 1862 (op/J…), as the page prints them
   (tools/chant/jandel/): "s" square, "d" diamond, "r" "R" tail on the right, down or up, "l" "L" on the left; "." before a note that does
   not touch the one before. A chant that is not from that book takes its long and short notes from the book's own habit (rule, below),
   and a line under it says so. The common tones (psalms, versicles, prayers, lessons) take the look alone.
   The signs of flat and natural stand by the line, as in js/flats.js. */
(function () {
  'use strict';
  var X = window.exsurge, DATA = null, wait = null, C0 = 0xE100, SH = 'srRlLd', RHY = '', LOOK = '';
  if (!X || !X.Gabc || X.opJandel) return;
  X.opJandel = true;
  try { RHY = localStorage.getItem('chantRhythm') === '1862' ? '1862' : ''; LOOK = localStorage.getItem('chantLook') === 'old' ? 'old' : ''; } catch (e) {}
  var U = 4.7, HD = 8.4, TAIL = 17.5, FS = 21.3, FONT = "'Crimson Text', serif", RED = 'var(--rubric, #b3121f)';      // U = half a space
  function on() { return RHY === '1862'; }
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
  // ---------- what stands on the staff: syllables with their notes, bars, clefs
  // the text as OPChant.prepare leaves it: ^red^, _italic_, "V/." "R/."
  function runs(t) {
    var o = [], red = false, it = false, buf = '', put = function () { if (buf) o.push({t: buf, red: red, it: it}); buf = ''; };
    t = t.replace(/<sp>'(?:ae|æ)<\/sp>/g, 'ǽ').replace(/<sp>'(?:oe|œ)<\/sp>/g, 'œ\u0301').replace(/<sp>(?:ae)<\/sp>/g, 'æ').replace(/<sp>(?:oe)<\/sp>/g, 'œ').replace(/<sp>\+<\/sp>/g, '†').replace(/<[^>]*>/g, '').replace(/[{}$~]/g, '').replace(/([VRA])\/\.?/g, function (m, c) { return (c === 'V' ? '℣.' : c === 'R' ? '℟.' : 'A.') + ' '; });
    for (var i = 0; i < t.length; i++) { var c = t.charAt(i); if (c === '^') { put(); red = !red; } else if (c === '_') { put(); it = !it; } else if (/[*†✠+℣℟]/.test(c) && !red) { put(); red = true; buf = c; if (/[℣℟]/.test(c) && t.charAt(i + 1) === '.') { buf += '.'; i++; } put(); red = false; } else buf += c; }
    put(); return o;
  }
  function parse(g, en, mel) {
    g = g.slice(g.lastIndexOf('%%') + 1 && g.lastIndexOf('%%') + 2);
    var T = [], re = /([^()]*)\(([^()]*)\)/g, m, clef = null, K0 = 0, rom = null, B = null, first = true;
    var high = function (c) { return 2 * (+c[3] - 1) + (c[1] === 'c' ? -1 : 3); };
    while ((m = re.exec(g))) {
      var raw = m[1], n = m[2].replace(/\[[^\]]*:[^\]]*\]/g, '').replace(/[\[\]@!]/g, '').replace(/([:;,]\d?)([cf]b?[1-4])$/, '$1 $2').trim(), R = runs(raw), plain = R.map(function (x) { return x.t; }).join('');
      var it = {start: first || /^\s/.test(raw), R: null, w: 0}, cur = null, gap = true, made = false; first = false;
      if (R.length) { R[0].t = R[0].t.replace(/^\s+/, ''); R[R.length - 1].t = R[R.length - 1].t.replace(/\s+$/, ''); R = R.filter(function (x) { return x.t; }); }
      if (!plain.trim()) R = [];
      it.R = R; it.text = R.length ? plain.trim() : ''; it.letters = R.filter(function (x) { return !x.red && !x.it; }).map(function (x) { return x.t; }).join('').replace(/[^A-Za-zÀ-ÿœŒæÆǽǼ\u0301]/g, '');
      if (it.start && it.letters) rom = null;
      var push = function (x) { if (!made) { x.R = it.R; x.text = it.text; x.letters = it.letters; x.start = it.start; made = true; } else { x.R = []; x.text = x.letters = ''; } T.push(x); return x; };
      var r2 = /(?:^|\s)([cf])(b?)([1-4])(?=$|\s)|([a-m])([xyXY#])|([\uE100-\uE10F])?([a-mA-M])(?!\+)(vv?v?|ss?s?|V)?([wo~<>.'_][0-5]?)*|(::|:|;|,|`)\d?|([\/ ]+)|z\d?|./gi, q;
      while (n && (q = r2.exec(n))) {
        if (q[1]) { var c = [q[0], q[1].toLowerCase(), q[2], q[3]]; if (!clef) clef = c; else { push({clef: c, notes: []}).k = K0; } B = high(c); rom = null; cur = null; continue; }
        if (q[4]) { rom = q[5].toLowerCase(); continue; }
        if (q[7]) {
          if (!cur) { cur = push({notes: [], k: K0}); gap = true; }
          var k = /^[vs]{2,3}$/i.test(q[8] || '') ? q[8].length : 1, p = q[7].toLowerCase().charCodeAt(0) - 100, isB = B !== null && (p - B) % 7 === 0, v = q[6] ? q[6].charCodeAt(0) - C0 : -1, sg = q[0].slice((q[6] ? 1 : 0) + 1);
          while (k--) {
            cur.notes.push({p: p, s: v >= 0 ? SH.charAt(v & 7) : null, gap: v >= 0 ? v > 7 : gap, dia: v >= 0 ? SH.charAt(v & 7) === 'd' : /[A-M]/.test(q[7]), b: isB ? (rom === 'x' || (rom === null && clef && clef[2]) ? 'x' : 'y') : '',
              v: /v/.test(q[8] || '') ? 'r' : q[8] === 'V' ? 'l' : '', sm: /[~<>]/.test(sg), mo: /\./.test(sg), ep: /_/.test(sg), qu: /w/.test(sg)});
            K0++; gap = false;
          }
          continue;
        }
        if (q[10]) { push({bar: q[10] === '`' ? ',' : q[10]}); cur = null; rom = null; gap = true; continue; }
        if (q[11]) gap = true;
      }
      if (!made && it.text) push({notes: [], k: K0});
    }
    // a star or a cross before a bar stands on the bar
    for (var z = 0; z < T.length - 1; z++) if (T[z].R.length && !T[z].letters && !T[z].bar && !T[z].clef && !(T[z].notes || []).length && /^[*†✠]$/.test(T[z].text) && T[z + 1].bar && !T[z + 1].text) { T[z + 1].R = T[z].R; T[z + 1].text = T[z].text; T.splice(z, 1); }
    var P = {clef: clef || ['', 'c', '', '4'], T: T, n: K0, exact: true, own: !(mel && on())};
    if (P.own) own(P); else rule(P, en);
    return P;
  }
  // the notes of the later books as they print them: square, virga, diamond, and the stroke before a clivis
  function own(P) {
    P.T.forEach(function (it) {
      (it.notes || []).forEach(function (a, j, N) {
        var up = a.p <= 0, nx = N[j + 1];
        a.s = a.dia ? 'd' : a.v === 'r' ? (up ? 'R' : 'r') : a.v === 'l' || ((!j || a.gap) && nx && !nx.gap && !nx.dia && nx.p < a.p) ? (up ? 'L' : 'l') : 's';
      });
    });
  }
  // ---------- the habit of the book of 1862, for a chant that is not in it (Joseph, 23 Dec 2026). Tried on the 1,378 pieces read from
  // the book it gives 96 notes in 100 as they are printed there (tools/chant/jandel/simple.py):
  // a syllable of one note is long when it has the accent or is a word of its own, else square; in a group of notes that touch, the first
  // has its tail when the next is lower, the last when the one before is lower, and the note before diamonds has it always.
  function rule(P, en) {
    var W = [], w = null, y = null, last = '';
    P.T.forEach(function (it) {
      if (it.letters) { y = {l: it.letters, N: []}; if (!w || it.start || /[,.;:!?]$/.test(last)) { w = []; W.push(w); } w.push(y); last = it.text; }
      else if (!y) { y = {l: '', N: []}; W.push([y]); }
      (it.notes || []).forEach(function (n) { n.sm = n.mo = n.ep = n.qu = false; y.N.push(n); });      // (that book prints none of these signs)
    });
    W.forEach(function (w) {
      var A = accent(w.map(function (x) { return x.l; }));
      w.forEach(function (x, k) {
        var N = x.N, n = N.length;
        N.forEach(function (a, j) {
          if (a.s) return;
          P.exact = false;
          if (a.dia) { a.s = 'd'; return; }
          var up = a.p <= 0, R = up ? 'R' : 'r', L = up ? 'L' : 'l';
          if (n === 1) { a.s = !en && A[k] ? R : 's'; return; }
          var pr = j && !a.gap ? N[j - 1] : null, nx = N[j + 1] && !N[j + 1].gap ? N[j + 1] : null;
          if (!pr && !nx) a.s = j === n - 1 ? 's' : R;
          else if (nx && nx.dia && nx.p < a.p) a.s = R;
          else if (!nx) a.s = !pr.dia && pr.p < a.p && a.p - pr.p <= 2 ? R : 's';
          else if (!pr) a.s = nx.p < a.p && a.p - nx.p <= 2 ? L : 's';
          else if (pr.p === a.p && nx.p < a.p) a.s = L;
          else if (pr.p < a.p && nx.p === a.p && a.p - pr.p <= 2) a.s = R;
          else a.s = 's';
        });
      });
    });
  }
  function accent(S) {
    var A = S.map(function (x) { return /[áéíóúýǽÁÉÍÓÚÝǼ\u0301]/.test(x); });
    if (A.some(Boolean)) return A;
    if (S.length < 3) return S.map(function (x, i) { return !i; });
    var flat = S.map(function (x) { return x.toLowerCase().replace(/æ/g, 'ae').replace(/œ/g, 'oe'); }), at = DATA && DATA._w && DATA._w[flat.join('')], n = 0;
    if (at == null) return A;
    return flat.map(function (x) { var r = at >= n && at < n + x.length; n += x.length; return r; });
  }
  var cv = null;
  function tw(s, f) { cv = cv || document.createElement('canvas').getContext('2d'); cv.font = f; return cv.measureText(s).width; }
  function draw(g, W, o) {
    o = o || {}; var P = o.P || parse(g, o.en, o.mel), T = P.T, FS = o.fs || 21.3, FONT = o.font || "'Crimson Text', serif", f = FS + 'px ' + FONT, i, cap = null, ink = 'currentColor', RED = o.red || 'var(--rubric, #b3121f)', CAP = o.cap || 46, SL = o.lines || ink;
    var wide = function (x) { return tw(x.t, (x.it ? 'italic ' : '') + f); };
    T.forEach(function (it, j) { var n = null; for (var k = j + 1; k < T.length; k++) if (T[k].text) { if (!T[k].start && T[k].letters && !/[,.;:!?]$/.test(it.text)) n = T[k]; break; } it.go = !!(it.letters && n); });       // go: the word goes on
    if (o.dropCap) for (i = 0; i < T.length && !cap; i++) if (T[i].letters) { var R0 = T[i].R.filter(function (x) { return !x.red && !x.it; })[0]; cap = R0.t.charAt(0); T[i].R = T[i].R.map(function (x) { return x === R0 ? {t: x.t.slice(1)} : x; }).filter(function (x) { return x.t; }); if (!T[i].R.length) T[i].go = false; }      // (the large letter is the whole syllable: no hyphen after it)
    var CF = 21, capW = cap ? Math.max(tw(cap, CAP + 'px ' + FONT), 24) + 8 : 0;
    // one syllable with its notes, as it stands on a line where the B is now flat (st) or not
    function size(it, st) {
      it.sg = []; it.tw = 0; it.R.forEach(function (x) { x.t = x.t.replace(/^\s+/, ' '); x.w = wide({t: x.t.replace(/ /g, '\u00a0'), it: x.it}); it.tw += x.w; });
      if (it.clef) { it.w = 20; it.nw = 0; return it.clef[2] ? 'x' : ''; }
      if (it.bar) { it.w = Math.max(it.bar === '::' ? 20 : it.bar === ',' ? 11 : 15, it.tw + (it.tw ? 6 : 0)); return st; }
      var x = 0;
      it.notes.forEach(function (n, q) {
        if (q) x += n.gap ? HD + 5 : HD - .3; if (q && it.notes[q - 1].mo) x += 6;
        n.x = x;
        if (n.b && (n.b === 'x') !== (st === 'x')) {                         // the sign stands before the group of notes that touch
          var a = q; while (a > 0 && !it.notes[a].gap) a--;
          var ax = it.notes[a].x; for (var z = a; z <= q; z++) it.notes[z].x += 9.5; x += 9.5; it.sg.push({n: q, k: n.b, x: ax}); st = n.b;
        }
      });
      it.nw = it.notes.length ? x + HD + (it.notes[it.notes.length - 1].mo ? 6 : 0) : 0; it.w = Math.max(it.nw + (it.more ? 5 : it.notes.length ? 8 : 0), it.tw + (it.go || !it.tw ? 0 : 7));
      if (it.go && !it.cont && it.w - it.tw > .5) it.w = Math.max(it.w, it.tw + 9);
      return st;
    }
    var clef = P.clef, st0 = function () { return clef[2] ? 'x' : ''; }, L = [], cur = {it: [], w: CF + (clef[2] ? 8 : 0), x0: capW, c: clef}, st = st0();
    // a long group of notes on one syllable goes over to the next line, between two of its neumes, as in the books
    for (var k0 = 0; k0 < T.length; k0++) {
      var a0 = T[k0], room = W - 9 - CF - 8, q0 = -1, x0 = 0;
      if (a0.bar && a0.R.length) { size(a0, ''); if (a0.tw > 24) { T.splice(k0 + 1, 0, {notes: [], k: 0, R: a0.R, text: a0.text, letters: '', start: true, w: 0}); a0.R = []; a0.text = ''; } }      // words on a bar ("Extra T. P.") may go to the next line
      if (!a0.notes || a0.notes.length < 6 || a0.clef) continue;
      size(a0, ''); if (a0.w <= room * .42 && a0.w <= 190) continue;
      for (var j0 = 3; j0 < a0.notes.length - 2; j0++) if (a0.notes[j0].gap && a0.notes[j0].x >= a0.tw + 6 && a0.notes[j0].x <= room) { q0 = j0; x0 = a0.notes[j0].x; if (x0 > 90) break; }
      if (q0 < 0) continue;
      T.splice(k0 + 1, 0, {notes: a0.notes.slice(q0), k: a0.k + q0, R: [], text: '', letters: '', start: false, go: a0.go, w: 0, cont: true});
      a0.notes = a0.notes.slice(0, q0); a0.more = true;
    }
    T.forEach(function (it, k) {
      var s2 = size(it, st), tail = 0;                                      // a bar stays with the note before it
      if (T[k + 1] && T[k + 1].bar) tail = 15;
      if (cur.w + it.w + (it.bar ? 0 : tail) > W - cur.x0 - 9 && cur.it.length && !it.bar) { L.push(cur); cur = {it: [], w: CF + (clef[2] ? 8 : 0), x0: 0, c: clef}; s2 = size(it, st0()); }
      cur.it.push(it); cur.w += it.w; st = s2; if (it.clef) clef = it.clef;
    });
    if (cur.it.length) L.push(cur);
    var hi = 6, lo = 0; T.forEach(function (it) { (it.notes || []).forEach(function (n) { hi = Math.max(hi, n.p + (/[RL]/.test(n.s) ? 4 : 0)); lo = Math.min(lo, n.p - (/[rl]/.test(n.s) && n.p < 1 ? 3.4 : 0)); }); });
    var up = (hi - 6) * U + 14, dn = Math.max(-lo * U + 22, 30), H = up + 6 * U + dn + 8, out = [];
    function r(v) { return Math.round(v * 100) / 100; }
    var line = function (x1, y1, x2, y2, w, c) { return '<line x1="' + r(x1) + '" y1="' + r(y1) + '" x2="' + r(x2) + '" y2="' + r(y2) + '" stroke="' + (c ? SL : ink) + '" stroke-width="' + w + '"' + (c ? ' class="' + c + '"' : '') + '/>'; };
    function text(x, y, s, fill, size, it, c) { return '<text class="' + (c || 'lyric') + '" x="' + r(x) + '" y="' + r(y) + '" font-size="' + (size || FS) + '"' + (fill ? ' fill="' + fill + '"' : ' fill="' + ink + '"') + (it ? ' font-style="italic"' : '') + ' style="font-family:' + FONT + (fill ? ';fill:' + fill : '') + '">' + esc(s) + '</text>'; }
    function flat(ax, ay) { return '<path d="M' + r(ax) + ' ' + r(ay - 12) + 'v16.5c5.4 -2.2 7.6 -5.4 6.4 -8.4c-1.2 -2.2 -4.4 -1.2 -6.4 2.2" fill="none" stroke="' + ink + '" stroke-width="1.15"/>'; }
    L.forEach(function (ln, li) {
      var y0 = up + 6 * U, Y = function (p) { return y0 - p * U; }, X0 = ln.x0, end = li === L.length - 1, wd = end ? Math.min(W, X0 + ln.w + 2) : W, x = X0 + CF, s = '', base = y0 + dn;
      var ends = ln.it.filter(function (a) { return !a.go && !a.more; }).length || 1, free = W - X0 - ln.w - 7, some = ln.it.filter(function (a) { return !a.more; }).length || 1, ex = end ? 0 : Math.max(0, Math.min(26, free / Math.max(ends, 1))), all = end ? 0 : Math.max(0, free - ex * ends) / some;
      for (i = 0; i < 4; i++) s += line(X0, Y(2 * i), wd, Y(2 * i), .7, 'staffLine');
      if (!li && cap) {
        s += text(0, base, cap, o.capColor, CAP, false, 'dropCap');
        if (o.label) s += text(1, up + 3, o.label, null, 12.8, false, 'annotation'); if (o.label && o.mode) s += text(1, up + 16, 't. ' + o.mode + '.', null, 12.8, false, 'annotation');
      }
      var key = function (c, cx) {
        var cy = Y(2 * (+c[3] - 1)), z = '';
        if (c[1] === 'f') { z += '<rect x="' + r(cx - 1) + '" y="' + r(cy - 4) + '" width="6" height="8" fill="' + ink + '"/>'; cx += 7; }
        return z + '<path d="M' + r(cx) + ' ' + r(cy - 11) + 'l9 3.6v5.8l-9 -3.6zM' + r(cx) + ' ' + r(cy + 1.6) + 'l9 3.6v5.8l-9 -3.6z" fill="' + ink + '"/>' + (c[2] ? flat(cx + 13, Y(2 * (+c[3] - 1) + (c[1] === 'c' ? -1 : 3))) : '');
      };
      s += key(ln.c, X0 + 2); if (ln.c[2]) x += 8;
      ln.it.forEach(function (it, at) {
        var add = it.more ? 0 : all + (it.go ? 0 : ex), tx = x;
        if (it.R.length) s += '<g' + (it.notes && it.notes.length ? ' data-w="' + it.k + '"' : '') + '>'; it.R.forEach(function (t) { var sp = /^\s+/.test(t.t) ? wide({t: '\u00a0', it: t.it}) : 0; s += text(tx + sp, base, t.t.trim(), t.red ? RED : null, null, t.it); tx += t.w; }); if (it.R.length) s += '</g>';
        if (it.clef) s += key(it.clef, x + 3);
        else if (it.bar) {
          var bx = x + it.w / 2 - 3, full = it.bar === '::' || it.bar === ':';
          s += '<g class="ChantNotationElement">' + line(bx, Y(full ? 6 : it.bar === ',' ? 7 : 5), bx, Y(full ? 0 : it.bar === ',' ? 5 : 1), 1) + (it.bar === '::' ? line(bx + 4.6, Y(6), bx + 4.6, Y(0), 1) : '') + '</g>';
        } else {
          it.sg.forEach(function (a) {
            var ax = x + a.x, ay = Y(it.notes[a.n].p);
            s += a.k === 'x' ? flat(ax, ay) : '<path d="M' + r(ax) + ' ' + r(ay - 10) + 'v14.4l6 -2.6M' + r(ax) + ' ' + r(ay - 3.2) + 'l6 -2.6v14.4" fill="none" stroke="' + ink + '" stroke-width="1.25"/>';
          });
          it.notes.forEach(function (n, q) {
            var nx = x + n.x, y = Y(n.p), pr = it.notes[q - 1], h = HD / 2, l;
            if (n.p <= -2) for (l = -2; l >= n.p; l -= 2) s += line(nx - 2.6, Y(l), nx + HD + 2.6, Y(l), .7);
            if (n.p >= 8) for (l = 8; l <= n.p; l += 2) s += line(nx - 2.6, Y(l), nx + HD + 2.6, Y(l), .7);
            var hs = n.sm ? h * .68 : h, dot = function (a, b) { return '<circle cx="' + r(a) + '" cy="' + r(b) + '" r="1.7"/>'; };
            s += '<g class="ChantNotationElement" data-k="' + (it.k + q) + '" fill="currentColor">' + (n.mo ? dot(nx + HD + 4, y - (n.p % 2 ? 0 : U)) : '') + (n.ep ? '<rect x="' + r(nx) + '" y="' + r(y - h - 4) + '" width="' + HD + '" height="1.1"/>' : '') + (n.s === 'd' ? '<path d="M' + r(nx + h) + ' ' + r(y - h - .8) + 'l' + (h + .3) + ' ' + (h + .8) + ' ' + (-h - .3) + ' ' + (h + .8) + ' ' + (-h - .3) + ' ' + (-h - .8) + 'z"/>'
              : n.qu ? '<path d="M' + r(nx) + ' ' + r(y + h) + 'v' + (-HD) + 'l1.4 2.4l1.4 -2.4l1.4 2.4l1.4 -2.4l1.4 2.4l1.4 -2.4v' + HD + 'z"/>'
              : '<rect x="' + r(nx + h - hs) + '" y="' + r(y - hs) + '" width="' + r(2 * hs) + '" height="' + r(2 * hs) + '"/>') + '</g>';
            if (pr && !n.gap && pr.s !== 'd' && n.s !== 'd' && Math.abs(pr.p - n.p) > 1) s += line(nx + .3, Y(pr.p), nx + .3, y, .9);
            if (n.s !== 's' && n.s !== 'd') { l = /[rR]/.test(n.s) ? nx + HD - .45 : nx + .45; s += line(l, y, l, y + (/[RL]/.test(n.s) ? -TAIL : TAIL), .95); }
          });
        }
        if (it.go) { if (at === ln.it.length - 1) s += text(tx + 1, base, '-'); else if (it.w + add - it.tw > 5) s += text(tx + (it.w + add - it.tw) / 2 - 3.4, base, '-'); }
        x += it.w + add;
      });
      if (!end) { var nn = null; L[li + 1].it.some(function (a) { nn = a.notes && a.notes[0]; return nn; }); if (nn) s += '<rect class="ChantNotationElement" x="' + r(W - 4) + '" y="' + r(Y(nn.p) - HD / 2) + '" width="4" height="' + HD + '" fill="' + ink + '"/>'; }
      out.push('<svg xmlns="http://www.w3.org/2000/svg" class="Exsurge jd" width="' + r(W) + '" height="' + r(H) + '" viewBox="0 0 ' + r(W) + ' ' + r(H) + '"><g class="chantLine">' + s + '</g></svg>');
    });
    return out;
  }
  // ---------- the two settings, put into exsurge
  var maps0 = X.Gabc.createMappingsFromSource, S = X.ChantScore.prototype, svgs0 = S.createSvgNodeForEachLine;
  // ctxt.op, given by the page: mel (a melody, not a common tone), quiet (a later strophe: the word stands under the first), en, label, mode
  X.Gabc.createMappingsFromSource = function (ctxt, gabc) {
    var o = ctxt.op || {}, src = String(gabc), txt = clean(src), P = null, J = null;
    try { P = parse(src, o.en, o.mel); if (!P.own && !LOOK) { J = later(src, P); txt = J.g; } } catch (e) { P = null; if (window.console) console.warn(e); }
    var r = maps0.call(this, ctxt, txt); r.__jd = P && {src: src, P: P, J: J, o: o}; return r;
  };
  // the long and short notes in the engraving of the later books: the shape of each note is written for exsurge, which joins the notes as those
  // books do; a tail it would not draw (S.tail) is added when the score is laid out
  function later(src, P) {
    var L = [], tail = [], K = 0, i0 = src.lastIndexOf('%%'), h = i0 < 0 ? '' : src.slice(0, i0 + 2);
    P.T.forEach(function (it) { (it.notes || []).forEach(function (n, j, N) { L.push({s: n.s, pr: j && !n.gap, nx: N[j + 1] && !N[j + 1].gap ? N[j + 1] : null}); }); });
    var g = src.slice(h.length).replace(/\(([^()]*)\)/g, function (all, n) {
      if (BAR.test(n.trim())) return all;
      return '(' + n.replace(/\[[^\]]*:[^\]]*\]|(?:^|[\s:;,])[cf]b?[1-4](?=$|\s)|[a-m][xyXY#]|[\uE100-\uE10F]?([a-mA-M])(?!\+)(vv?v?|ss?s?|V)?([wo~<>.'_][0-5]?)*/g, function (t, c, v) {
        if (!c) return t;
        if (/^[vs]{2,3}$/.test(v || '')) { K += v.length; return c + v; }
        var x = L[K], q = x.s.toLowerCase(), k = K++;
        if (q === 'd') return c.toUpperCase();
        c = c.toLowerCase();
        if (q === 's') return c;
        if (!x.pr && (!x.nx || (q === 'r' && x.nx.s === 'd'))) return c + (q === 'r' ? 'v' : 'V');
        tail[k] = q; return c;
      }) + ')';
    });
    return {g: h + g, tail: tail, n: K};
  }
  function notesOf(score) {
    var a = [];
    (score.notations || []).forEach(function (n) { if (n && n.notes && !n.isCustos && !(n.constructor && n.constructor.name === 'Custos')) n.notes.forEach(function (x) { a.push({n: x, of: n}); }); });
    return a;
  }
  S.createSvgNodeForEachLine = function (ctxt) {
    var j = this.mappings && this.mappings.__jd, N = j ? notesOf(this) : [];
    this.opNote = false;
    if (!j || N.length !== j.P.n) return svgs0.apply(this, arguments);
    this.opNote = !j.P.own && !j.P.exact && !j.o.quiet;
    if (LOOK) return old(this, ctxt, j, N, svgs0.apply(this, arguments));
    if (j.J && !this.__jt) {
      this.__jt = true;
      var seen = [];
      N.forEach(function (x, k) {
        var V = x.of.visualizers, v = V && V[0];
        if (V && seen.indexOf(x.of) < 0) { seen.push(x.of); if (v && v.constructor.name === 'NeumeLineVisualizer' && v.bounds.x >= 0) V.shift(); }      // the stroke before a clivis is no long note
        var t = j.J.tail[k]; if (!t || !V) return;
        var l = new X.VirgaLineVisualizer(ctxt, x.n); l.bounds.x = t === 'l' ? x.n.bounds.x : x.n.bounds.x + x.n.bounds.width - l.bounds.width; V.push(l);
      });
    }
    return svgs0.apply(this, arguments);
  };
  // the drawing of 1862 in the place of the lines exsurge drew: the same score behind them, so the player sings and lights it as always
  function old(score, ctxt, j, N, was) {
    var ly = ctxt.textStyles && ctxt.textStyles.lyric || {}, dc = ctxt.textStyles && ctxt.textStyles.dropCap || {}, k = (ctxt.glyphScaling || 1 / 16) * 16, W = ctxt.width / k, first = (was.length !== undefined ? was[0] : was) || {};
    var o = {P: j.P, dropCap: !!score.useDropCap, label: j.o.label, mode: Math.max(0, ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'].indexOf(String(j.o.mode))) || (/^[1-8]$/.test(j.o.mode) ? j.o.mode : ''), fs: (ly.size || 21.33) / k, font: ly.font, red: j.o.red, lines: j.o.lines, capColor: j.o.capColor, cap: j.o.capSize ? j.o.capSize / k : 46};
    var box = document.createElement('div'); box.innerHTML = draw(j.src, W, o).join('');
    return Array.prototype.map.call(box.children, function (v) { return v; }).map(function (v) {
      v.setAttribute('width', (v.getAttribute('width') * k).toFixed(2)); v.setAttribute('height', (v.getAttribute('height') * k).toFixed(2));
      if (first.__pscore) { v.__pscore = first.__pscore; v.setAttribute('data-ps', first.getAttribute('data-ps')); }
      Array.prototype.forEach.call(v.querySelectorAll('[data-k]'), function (e) {
        var x = N[+e.getAttribute('data-k')].n; e.source = x; e.removeAttribute('data-k');
        if (x.__pi != null) e.setAttribute('class', e.getAttribute('class') + ' pn pn' + x.__pi);
      });
      Array.prototype.forEach.call(v.querySelectorAll('[data-w]'), function (e) {
        var x = N[+e.getAttribute('data-w')], l = x && x.of.lyrics && x.of.lyrics[0]; e.removeAttribute('data-w');
        Array.prototype.forEach.call(e.children, function (t) { t.source = l; if (x && x.n.__syl >= 0) t.setAttribute('class', 'lyric pw pw' + x.n.__syl); });
      });
      return v;
    });
  }
  // under a melody whose long and short notes are not those of a page of 1862: a small word at the right, and what it means at the first of the page
  function after(box, score) {
    if (!score || !score.opNote || (box.nextElementSibling && box.nextElementSibling.classList.contains('jd-note')) || !box.parentNode) return;
    var p = document.createElement('p'), all = document.querySelectorAll('.jd-note'), why = document.querySelector('.jd-why');
    p.className = 'jd-note'; p.lang = 'en'; p.textContent = 'after 1862';
    if (!why || !why.isConnected) { p.classList.add('jd-why'); p.textContent = 'Chants marked “after 1862” are not in our book of 1862. Their long and short notes follow its habit.'; }
    box.parentNode.insertBefore(p, box.nextSibling);
  }
  window.Jandel = {on: on, old: LOOK === 'old', load: load, mark: mark, clean: clean, marked: marked, parse: parse, draw: draw, later: later, after: after, has: function (id) { return !!(DATA && DATA[id]); }};
})();
