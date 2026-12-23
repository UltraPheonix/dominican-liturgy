// The notation of the Antiphonary of 1862 (Jandel): long (square with a tail), square and diamond, as that book prints each note.
// jandel(gabc, shapes, width) -> svg. shapes: one sign for each note, see tools/chant/ant62/shapes.py
var Jandel = (function () {
  var U = 4.6, HEAD = 8.2, TAIL = 17, FONT = 'EB Garamond', FS = 19;                    // U = half a space
  function parse(g) {
    var c = /\(([cf])(b?)([1-4])\)/.exec(g), T = [], re = /([^()]*)\(([^()]*)\)/g, m; re.lastIndex = c ? c.index + c[0].length : 0;
    while ((m = re.exec(g))) T.push({t: m[1], n: m[2]});
    return {clef: c, T: T};
  }
  function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
  function draw(g, sh, width, opt) {
    opt = opt || {}; var P = parse(g), cv = document.createElement('canvas').getContext('2d'); cv.font = FS + 'px "' + FONT + '"';
    var S = sh.match(/\.?[sdrRlL]/g) || [], k = 0, items = [];
    P.T.forEach(function (x) {
      var red = /<sp>V/.test(x.t), t = x.t.replace(/<sp>V\/?<\/sp>\.?/g, '℣.').replace(/<[^>]*>/g, ''), start = /^\s/.test(t), end = /\s$/.test(t); t = t.trim();
      var b = /^(::|:|;|,|;\d|,\d)$/.exec(x.n.trim());
      if (b) { items.push({bar: b[1].replace(/\d/, ''), text: t, start: true}); return; }
      var N = [], r = /([a-mA-M])([xy])?/g, q, acc = null;
      while ((q = r.exec(x.n))) { if (q[2]) { acc = {p: q[1].toLowerCase().charCodeAt(0) - 100, a: q[2]}; continue; } var s = S[k++] || 's'; N.push({p: q[1].toLowerCase().charCodeAt(0) - 100, s: s.slice(-1), gap: s.length > 1, acc: acc}); acc = null; }
      items.push({notes: N, text: t, start: start});
    });
    for (var i = 0; i < items.length; i++) { var n = null; for (var j = i + 1; j < items.length; j++) if (!items[j].bar || items[j].text) { n = items[j]; break; } items[i].last = !n || n.start || !items[i].text; }
    // widths
    items.forEach(function (it) {
      it.tw = it.text ? cv.measureText(it.text).width : 0;
      if (it.bar) { it.w = it.bar === '::' ? 13 : 8; it.w = Math.max(it.w + 8, it.tw ? it.tw + 6 : 0); return; }
      var x = 0; it.notes.forEach(function (n, i) { if (i) x += n.gap ? HEAD + 5 : HEAD - .3; if (n.acc) x += 9; n.x = x; }); it.nw = x + HEAD; it.w = Math.max(it.nw + 7, it.tw + (it.last ? 6 : 0)); if (!it.last && it.text && it.w - it.tw > .5) it.w = Math.max(it.w, it.tw + 9);
    });
    var L = [], cur = {it: [], w: 26}, clefw = 26;
    items.forEach(function (it, i) { if (cur.w + it.w > width - 10 && cur.it.length && !it.bar) { L.push(cur); cur = {it: [], w: clefw}; } cur.it.push(it); cur.w += it.w; }); L.push(cur);
    var H = 6 * U + 62, o = '<svg xmlns="http://www.w3.org/2000/svg" width="' + width + '" height="' + (L.length * H + 6) + '" class="jandel">', ink = 'currentColor';
    function head(x, y, d) { return d ? '<path d="M' + (x + HEAD / 2) + ' ' + (y - HEAD / 2 - .6) + 'l' + (HEAD / 2 + .3) + ' ' + (HEAD / 2 + .6) + ' ' + (-HEAD / 2 - .3) + ' ' + (HEAD / 2 + .6) + ' ' + (-HEAD / 2 - .3) + ' ' + (-HEAD / 2 - .6) + 'z"/>' : '<rect x="' + x + '" y="' + (y - HEAD / 2) + '" width="' + HEAD + '" height="' + HEAD + '"/>'; }
    function flat(x, y) { return '<path d="M' + x + ' ' + (y - 11) + 'v15c5 -2 7 -5 6 -8c-1 -2 -4 -1 -6 2" fill="none" stroke="' + ink + '" stroke-width="1.1"/>'; }
    function nat(x, y) { return '<path d="M' + x + ' ' + (y - 9) + 'v13l6 -2.4M' + x + ' ' + (y - 3) + 'l6 -2.4v13" fill="none" stroke="' + ink + '" stroke-width="1.2"/>'; }
    L.forEach(function (ln, li) {
      var y0 = li * H + 22 + 6 * U, x = 0, Y = function (p) { return y0 - p * U; }, W = li === L.length - 1 ? Math.min(width, ln.w + 2) : width, nl = ln.it.filter(function (a) { return a.last || a.bar; }).length, ex0 = li === L.length - 1 ? 0 : (width - ln.w - 6) / Math.max(nl, 1), ex = 0;
      for (var i = 0; i < 4; i++) o += '<path d="M0 ' + Y(2 * i) + 'H' + W + '" stroke="' + ink + '" stroke-width=".7"/>';
      var c = P.clef, cp = 2 * (+c[3] - 1), cx = c[1] === 'f' ? 9 : 3;
      if (c[1] === 'f') o += '<rect x="2" y="' + (Y(cp) - 4) + '" width="6" height="8"/>';
      o += '<path d="M' + cx + ' ' + (Y(cp) - 11) + 'l9 3.5v6l-9 -3.5zM' + cx + ' ' + (Y(cp) + 1.5) + 'l9 3.5v6l-9 -3.5z"/>'; x = clefw;
      ln.it.forEach(function (it, j) {
        ex = it.last || it.bar ? ex0 : 0;
        if (it.bar) {
          var bx = x + it.w / 2 - 2, full = it.bar === '::' || it.bar === ':', y1 = full ? Y(6) : Y(5), y2 = full ? Y(0) : Y(1);
          o += '<path d="M' + bx + ' ' + y1 + 'V' + y2 + (it.bar === '::' ? 'M' + (bx + 4.5) + ' ' + y1 + 'V' + y2 : '') + '" stroke="' + ink + '" stroke-width="1"/>';
          if (it.text) o += '<text x="' + (bx - 2) + '" y="' + (y0 + 34) + '" font-size="' + FS + '" fill="#a5161c" font-family="' + FONT + '">' + esc(it.text) + '</text>';
        } else {
          it.notes.forEach(function (n, i) {
            var nx = x + n.x, y = Y(n.p), pr = it.notes[i - 1];
            if (n.acc) o += n.acc.a === 'x' ? flat(nx - 9, Y(n.acc.p)) : nat(nx - 9, Y(n.acc.p));
            if (n.p < -0.5 && n.p <= -2 || n.p >= 8) o += '<path d="M' + (nx - 2.5) + ' ' + Y(n.p < 0 ? -2 : 8) + 'h' + (HEAD + 5) + '" stroke="' + ink + '" stroke-width=".7"/>';
            o += head(nx, y, n.s === 'd');
            if (pr && !n.gap && !n.acc && pr.s !== 'd' && n.s !== 'd' && Math.abs(pr.p - n.p) > 1) o += '<path d="M' + (nx + .3) + ' ' + Y(pr.p) + 'V' + y + '" stroke="' + ink + '" stroke-width=".9"/>';
            var tx = {r: nx + HEAD - .45, R: nx + HEAD - .45, l: nx + .45, L: nx + .45}[n.s];
            if (tx) o += '<path d="M' + tx + ' ' + y + 'v' + (/[RL]/.test(n.s) ? -TAIL : TAIL) + '" stroke="' + ink + '" stroke-width=".9"/>';
          });
          if (it.text) { o += '<text x="' + x + '" y="' + (y0 + 34) + '" font-size="' + FS + '" fill="' + ink + '" font-family="' + FONT + '">' + esc(it.text) + '</text>'; if (!it.last && it.w - it.tw > 5) o += '<text x="' + (x + it.tw + (it.w + ex - it.tw) / 2 - 3) + '" y="' + (y0 + 34) + '" font-size="' + FS + '" fill="' + ink + '" font-family="' + FONT + '">-</text>'; }
        }
        x += it.w + ex;
      });
      if (L[li + 1]) { var nn = null; L[li + 1].it.some(function (it) { if (it.notes) { nn = it.notes[0]; return true; } }); if (nn) o += '<rect x="' + (width - 4) + '" y="' + (Y(nn.p) - HEAD / 2) + '" width="4" height="' + HEAD + '"/>'; }
    });
    return o + '</svg>';
  }
  return {draw: draw};
})();
