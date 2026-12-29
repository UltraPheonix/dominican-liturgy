/* Chant rendering for the Office page: GABC → exsurge → SVG, one staff line per <div class="line">.
   The context and the GABC adjustments follow the Mass page (js/app.js), which follows jgabc. */
(function () {
  'use strict';
  var ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'];

  function noteK() { return window.OPPref ? OPPref.notes() : 1; }   // (the size of the notes chosen in Settings, js/ui.js)
  function makeContext() {
    var ctxt = new exsurge.ChantContext(exsurge.TextMeasuringStrategy.Canvas);
    ctxt.condenseLineAmount = 1;
    ctxt.lineBreaking = 'optimal';
    ctxt.setGlyphScaling(1 / 16);
    ctxt.textColor = 'currentColor';
    ctxt.staffLineColor = ctxt.neumeLineColor = ctxt.dividerLineColor = 'currentColor';
    ctxt.negativeFillColor = 'var(--paper, #fff)';
    ctxt.setFont("'Crimson Text', 'Hw Cross', serif", 19.2 / 0.9);
    ctxt.spaceBetweenSystems = 0;
    ctxt.textStyles.dropCap.size = 56;
    ctxt.textStyles.annotation.size = 12.8;
    ctxt.minLyricWordSpacing *= 0.7;
    ctxt.accidentalSpaceMultiplier = 1.5;
    ctxt.specialCharProperties['font-family'] = "'Versiculum'";
    ctxt.specialCharProperties['font-variant'] = 'normal';
    ctxt.specialCharProperties['font-weight'] = '400';
    var defaultSpecialCharText = ctxt.specialCharText;
    ctxt.specialCharText = function (ch) { return defaultSpecialCharText(ch).toLowerCase(); };
    ctxt.setRubricColor('var(--rubric, #b3121f)');
    return ctxt;
  }

  // the optional Paschal Alleluia ("T. P.") is left out outside Paschaltide
  function stripTP(gabc) {
    var m = /<i>\s*T\.\s*P\.\s*<\/i>|T\.\s*P\.(?=\s*Al\()/.exec(gabc);      // (some sources write it without the slant: O lumen)
    if (!m) return gabc;
    var j = gabc.indexOf('(::)', m.index);
    var k = j < 0 ? -1 : (/\w\(/.test(gabc.slice(m.index + m[0].length, j)) ? j : gabc.indexOf('(::)', j + 4));
    var a = gabc.slice(0, m.index), e = /::\)\s*$/.test(a) ? '' : '(::)';      // (the bar may stand with the last note: "(d ::)")
    if (k < 0) return a + e;
    return a + e + gabc.slice(k + 4);
  }

  // after an antiphon some books print the first words of its psalm or canticle ("Ps. Venite.", "Cant. Nunc dimittis servum tuum, Domine."): the page has
  // the psalm itself, so the antiphon ends at its own last bar (29 Dec 2026: at Compline the canticle seemed to begin again after its last antiphon)
  function stripCue(gabc) {
    var m = /\s*(?:\([^()]*::[^()]*\))?\s*(?:<i>\s*(?:Ps|Cant)\.\s*<\/i>|(?:Ps|Cant)\.)\s*(?:\((?:::)?\))?\s*(?=[A-Z])/.exec(gabc);
    return m && m.index > gabc.length * .3 && gabc.length - m.index < 260 ? gabc.slice(0, m.index) + ' (::)' : gabc;
  }
  function prepare(gabc, keepTP, whole) {
    if (!keepTP) gabc = stripTP(gabc);
    if (!whole) gabc = stripCue(gabc);
    // the Roman books print the psalm ending (E u o u a e) after the antiphon: the psalm tone is shown with the psalm itself
    gabc = gabc.replace(/\s*E\([^)]*\)\s*u\([^)]*\)\s*o\([^)]*\)\s*u\([^)]*\)\s*a\([^)]*\)\s*e\.?\([^)]*\)(\s*\([:;,]*\))?/g, '');
    return gabc.replace(/([A-Za-zÀ-ÿǽǼ])-\(/g, '$1(').replace(/(?:\(::\)\s*){2,}/g, '(::) ')      // (the hyphens are drawn where they are needed)
      .replace(/(?:<c>)?<v>\\gre(?:alt)?cross<\/v>(?:<\/c>)?/g, '^✠^')      // the cross before the part sung again after the Glória Patri (Antiph. 1933, p. 335)
      .replace(/<v>\\'y<\/v>/g, 'ý').replace(/<v>\\'Y<\/v>/g, 'Ý').replace(/<v>([A-Za-z])<\/v>/g, '$1')
      .replace(/<v>\\emph\{([^}]*)\}<\/v>/g, '<i>$1</i>')
      .replace(/<i>\{([^}]*)\}<\/i>/g, '<i>$1</i>')
      .replace(/<i>(i+j)<\/i>\./g, '<i>$1.</i>')
      .replace(/<v>\\([VRA])bar<\/v>/g, function (m, b) { return b + '/.'; })
      .replace(/<sp>([VRA])\/<\/sp>\.?/g, function (m, b) { return b + '/.'; })
      .replace(/<sp>\*<\/sp>/g, '*')
      .replace(/<v>[^<]*<\/v>/g, '')
      .replace(/([^)]\s+)([*†]|<i>(?:i+j|Repet)\.<\/i>)\(/g, '$1^$2^(')
      .replace(/\^?(<i>[^(|]*? [^(|]*?<\/i>)\^?([^(|]*)/g, '^$1^$2')
      .replace(/(\s+)({?<i>(?:i+j|Repet)\.<\/i>}?)\(/g, '$1^$2^(')
      .replace(/\[[ou]ll:[01]?[{}][01]?\]/ig, '')
      .replace(/<alt>.*?<\/alt>/gi, '')
      .replace(/<\/?i>/g, '_')
      .replace(/\\hspace{[^}]*}/g, '')
      .replace(/\s(<nlba>)?\^?\*\^?(?=\s*[^(])/g, ' $1*()')
      .replace(/(\))\s*\(\)/g, ')')
      .replace(/<\/?(?:nlba|eu|clear|pr)>/g, '')
      .replace(/\^_([^_^]*)_\^/g, '^$1^');
  }

  function showError(container, e) {
    container.innerHTML = '';
    var p = document.createElement('p');
    p.className = 'o-msg';
    p.textContent = 'This chant could not be drawn.';
    container.appendChild(p);
    if (window.console) console.warn(e);
  }

  function lineY(svg) {
    var g = svg.querySelector('.chantLine'), m = g && /translate\([^,]*,\s*([-\d.e]+)/.exec(g.getAttribute('transform') || '');
    return m ? parseFloat(m[1]) : 0;
  }
  // the box of the large first letter reaches lower than the letter and the words beside it, and left more room under the first staff than under the others: how much
  function under(svg) {
    var c = svg.querySelector('.dropCap'), t = svg.querySelectorAll('.lyric'); if (!c || !t.length) return 0;
    var k = svg.getBoundingClientRect().width / parseFloat((svg.getAttribute('viewBox') || '').split(/\s+/)[2]), low = -1e9; if (!(k > 0)) return 0;
    for (var i = 0; i < t.length; i++) if (t[i].textContent.trim()) low = Math.max(low, t[i].getBoundingClientRect().bottom);
    var d = (c.getBoundingClientRect().bottom - low) / k; return d > 0 && d < 60 ? d : 0;
  }
  // fit each drawn line to its frame and inline the glyph references (printing ignores <use>)
  function finish(container, lines) {
    if (lines && !lines.length && lines.nodeType) lines = [lines];
    container.innerHTML = '';
    var glyphs = {};
    Array.prototype.forEach.call(lines, function (svg) {
      Array.prototype.forEach.call(svg.querySelectorAll('defs [id]'), function (n) { glyphs[n.getAttribute('id')] = n; });
    });
    Array.prototype.forEach.call(lines, function (svg) {
      Array.prototype.slice.call(svg.querySelectorAll('use')).forEach(function (u) {
        var g = glyphs[(u.getAttribute('xlink:href') || u.getAttribute('href') || '').replace(/^#/, '')];
        if (!g) { u.parentNode.removeChild(u); return; }
        var wrap = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        wrap.setAttribute('transform', 'translate(' + (parseFloat(u.getAttribute('x')) || 0) + ',' + (parseFloat(u.getAttribute('y')) || 0) + ')');
        ['class', 'fill', 'style'].forEach(function (a) { if (u.getAttribute(a)) wrap.setAttribute(a, u.getAttribute(a)); });
        var copy = g.cloneNode(true);
        copy.removeAttribute('id');
        wrap.appendChild(copy);
        u.parentNode.replaceChild(wrap, u);
      });
    });
    // speed (4 Dec 2026): the lines are all put in place first, then all measured, then all adjusted, so that the page is
    // laid out once for the whole chant rather than again for every line (the same measures, the same drawing)
    var frag = document.createDocumentFragment();
    Array.prototype.forEach.call(lines, function (svg) {
      var w = parseFloat(svg.getAttribute('width')), h = parseFloat(svg.getAttribute('height'));
      if (w && h && !svg.getAttribute('viewBox')) svg.setAttribute('viewBox', '0 0 ' + w + ' ' + h);
      svg.removeAttribute('width'); svg.removeAttribute('height');
      // exsurge "hides" the lyric of a bar it carries to the next line (a ℣. after a double bar) at y = Number.MAX_SAFE_INTEGER:
      // that invisible copy made the line unmeasurable and its frame wrong (lines over one another on the iPhone): it is dropped
      Array.prototype.slice.call(svg.querySelectorAll('text')).forEach(function (t) { if (Math.abs(parseFloat(t.getAttribute('y')) || 0) > 1e6) t.parentNode.removeChild(t); });
      var div = document.createElement('div');
      div.className = 'line';
      div.appendChild(svg);
      frag.appendChild(div);
    });
    container.appendChild(frag);
    var fits = Array.prototype.map.call(lines, function (svg) {
      var f = {trim: [], box: null};
      // the staff stops at the last sign instead of running empty to the margin
      try {
        Array.prototype.forEach.call(svg.querySelectorAll('.chantLine'), function (ln) {
          var right = 0;
          Array.prototype.forEach.call(ln.querySelectorAll(':scope > .ChantNotationElement'), function (el) {
            var m = /translate\(([-\d.e]+)/.exec(el.getAttribute('transform') || ''), tx = m ? parseFloat(m[1]) : 0;
            var nb = el.querySelector('.Notations') || el, bb = nb.getBBox();
            if (bb.width) right = Math.max(right, tx + bb.x + bb.width);
          });
          if (right > 0) f.trim.push([ln, right]);
        });
      } catch (e) {}
      // (the height of the drawing does not depend on where the staff lines stop, so it is measured in the same pass)
      try { f.box = svg.getBBox(); f.low = under(svg); } catch (e) {}
      return f;
    });
    Array.prototype.forEach.call(lines, function (svg, i) {
      fits[i].trim.forEach(function (t) {
        Array.prototype.forEach.call(t[0].querySelectorAll('.staffLine'), function (sl) {
          if (parseFloat(sl.getAttribute('x2')) > t[1] + 1) sl.setAttribute('x2', t[1].toFixed(2));
        });
      });
      try {
        var b = fits[i].box, vb = svg.getAttribute('viewBox').split(/\s+/).map(Number);
        if (!b) throw 0;
        var hh = (b.height > 0 && b.height < vb[3] * 2) ? b.height + 6 - (fits[i].low || 0) : vb[3] + 6;
        if (isFinite(b.y) && b.height > 0 && Math.abs(b.y) < vb[3] * 2) svg.setAttribute('viewBox', [vb[0], (b.y - 3).toFixed(2), vb[2], hh.toFixed(2)].join(' '));
        else {   // not measurable: at least undo exsurge's drift (each later line is drawn 1.5 staff spaces higher in its frame)
          var d = lineY(svg) - lineY(lines[0]);
          if (d) svg.setAttribute('viewBox', [vb[0], d.toFixed(2), vb[2], vb[3]].join(' '));
        }
      } catch (e) {}
    });
  }

  // the words are measured with the chant's own letters: a chant drawn before these have come was measured with the
  // browser's Times, and its words then stood with small gaps and overlaps (Joseph, 24 Dec 2026: "looks very wrong")
  var letters = null;
  function lettersReady() {
    if (!letters) letters = !(document.fonts && document.fonts.load) ? Promise.resolve() : Promise.race([
      Promise.all(['16px "Crimson Text"', 'italic 16px "Crimson Text"', 'bold 16px "Crimson Text"', '16px Versiculum'].map(function (f) { return document.fonts.load(f); })).catch(function () {}),
      new Promise(function (r) { setTimeout(r, 8000); })]);
    return letters;
  }
  var queue = Promise.resolve();
  // draw one chant now (in turn with the others): GABC → exsurge → one SVG per staff line
  function draw(container, gabc, opts) {
    queue = queue.then(function () { return window.exsurge && exsurge.opReady; }).then(lettersReady).then(function () {
      return new Promise(function (resolve) {
        if (!container.isConnected) { resolve(); return; }
        try {
          var ctxt = makeContext();
          // opts.width: a fixed width, for printing (the printed page is about 670 px wide whatever the screen)
          var width = opts.width || Math.min(container.clientWidth || 600, 720) / noteK();
          container.__last = [gabc, opts];
          var score = makeScore(ctxt, gabc, opts);
          ctxt.width = width;
          score.performLayoutAsync(ctxt, function () {
            try {
              lay(score, ctxt, width, opts);
              place(container, score.createSvgNodeForEachLine(ctxt));
              if (window.Jandel) Jandel.after(container, score);
            } catch (e) { showError(container, e); unwait(container); }
            resolve();
          });
        } catch (e) { showError(container, e); unwait(container); resolve(); }
      });
    });
    return queue;
  }
  // a last staff with only a note or two on it ("as." of Deo gratias): the chant is drawn a little smaller, by a tenth at most, when that takes them onto the staff before (29 Dec 2026)
  function lay(score, ctxt, width, opts) {
    score.layoutChantLines(ctxt, width);
    if (opts && opts.width) return width;      // (a printed page keeps its own measure)
    try {
      var L = score.lines, n = L.length; if (n < 2) return width;
      var last = L[n - 1], few = 0, N = score.notations;
      for (var i = last.notationsStartIndex; i < last.notationsStartIndex + last.numNotationsOnLine; i++) if (N[i] && N[i].notes && N[i].notes.length) few++;
      if (few > 3) return width;
      for (var k = 1.025; k < 1.11; k += .025) { ctxt.width = width * k; score.layoutChantLines(ctxt, width * k); if (score.lines.length < n) return width * k; }
      ctxt.width = width; score.layoutChantLines(ctxt, width);
    } catch (e) {}
    return width;
  }
  // opts.mel: a melody, not a common tone (the notation of 1862 gives it long and short notes; js/jandel.js)
  function makeScore(ctxt, gabc, opts) {
    ctxt.op = {mel: !!opts.mel, quiet: !!opts.quiet, en: !!opts.en, label: opts.label, mode: opts.mode};
    var mappings = exsurge.Gabc.createMappingsFromSource(ctxt, prepare(gabc, opts.keepTP, opts.whole));
    var dropCap = opts.dropCap !== false;
    var score = new exsurge.ChantScore(ctxt, mappings, dropCap);
    if (dropCap && opts.label) {
      var mode = ROMAN[parseInt(opts.mode, 10)] || '';
      score.annotation = mode ? new exsurge.Annotations(ctxt, '%' + opts.label + '%', '%' + mode + '%')
                              : new exsurge.Annotations(ctxt, '%' + opts.label + '%');
    }
    return score;
  }
  // the same, at once and in one piece: only for printing, when the page must be complete before the print is made
  function drawSync(container, gabc, opts) {
    try {
      var ctxt = makeContext(), width = opts.width || Math.min(container.clientWidth || 600, 720) / noteK(); if (!opts.width) container.__last = [gabc, opts];
      var score = makeScore(ctxt, gabc, opts);
      ctxt.width = width;
      score.performLayout(ctxt);
      score.layoutChantLines(ctxt, width);
      place(container, score.createSvgNodeForEachLine(ctxt));
    } catch (e) { showError(container, e); unwait(container); }
  }
  function unwait(c) { if (c.classList.contains('chant-wait')) { c.classList.remove('chant-wait', 'chant-far'); if (c.getAttribute('data-est')) { c.style.minHeight = ''; c.removeAttribute('data-est'); } } }
  // the drawn lines replace the waiting box in one step; a chant drawn above what is being read keeps the reader's
  // place: what follows it is held where it was on the screen (where the browser does not already do so itself)
  function place(container, lines) {
    var r0 = container.getBoundingClientRect(), above = r0.top < 0 && r0.height > 0;
    finish(container, lines);
    unwait(container);
    if (above) {
      var d = container.getBoundingClientRect().bottom - r0.bottom;
      if (Math.abs(d) >= 1) window.scrollBy(0, d);
    }
  }

  // speed (4 Dec 2026): a page with many chants (the Processionarium has 73) froze a phone for seconds while it drew
  // them all at load. Now a chant is drawn when it comes near the screen (the screen and about one more below it), and
  // the rest one at a time while the phone is idle, nearest first, so that in the end all are drawn (find in page,
  // printing). A waiting chant keeps about its height (the staves of the waiting box in style.css, .chant-wait), so the
  // page does not jump. opts.now draws at once; a fixed width (printing) always does.
  var LAZY = typeof IntersectionObserver === 'function' && typeof Promise === 'function';
  var pend = [], fresh = [], io = null, ro = null, busy = 0, idleOn = false, started = false;
  // (Safari has no requestIdleCallback; a phone that is never idle still gets on, one chant a second at least)
  var ric = window.requestIdleCallback ? function (f) { window.requestIdleCallback(f, {timeout: 1000}); } : function (f) { setTimeout(f, 60); };

  // the height a chant will take, foreseen from its length and the width of its column: one staff of about 88 px for
  // every 5.5 px of words and notes, less 20 px (measured on the 73 chants of the Processionarium: within about 2% on a
  // phone, 9% on a desktop);
  // a column wider than 720 px shows the staves drawn at 720 px a little larger, as the drawn chant will be
  function estimate(gabc, cw) {
    var b = String(gabc || ''), k = b.indexOf('%%');
    if (k >= 0) b = b.slice(k + 2);
    var txt = b.replace(/<[^>]+>|\([^)]*\)/g, '').length, nts = (b.match(/\(([^)]*)\)/g) || []).join('').replace(/[^a-mA-M]/g, '').length;
    var k = noteK(), w = Math.min(cw, 720) / k;
    return Math.round(Math.min(4000, (Math.max(1, Math.ceil((txt + nts) * 5.5 / Math.max(200, w))) * 88 - 20) * (cw / w)));
  }
  function colWidth(c) { return c.clientWidth || (c.parentNode && c.parentNode.clientWidth) || Math.min(720, window.innerWidth - 32); }
  // the chants asked for in one go are measured together, then given their waiting height together (one layout, not one each)
  function settle() {
    var cs = fresh; fresh = [];
    var ws = cs.map(function (c) { return c.__opc && !c.querySelector('svg') ? colWidth(c) : 0; });
    cs.forEach(function (c, i) {
      if (!c.__opc) return;
      // (a height the page gave the box itself is kept: the psalm tool's)
      if (ws[i]) { if (!c.style.minHeight) c.style.minHeight = estimate(c.__opc.g, ws[i]) + 'px'; c.setAttribute('data-est', ws[i]); }
      // a waiting box far from the screen shows its staves still: the moving light is for the chants about to be drawn
      // (72 boxes animated at once kept a slow phone from ever being idle)
      if (!c.querySelector('svg')) c.classList.add('chant-wait', 'chant-far');
      if (!io) io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) flush(e.target); });
      }, {rootMargin: '50% 0px 100% 0px'});
      io.observe(c);
      if (ro && ws[i]) ro.observe(c);
    });
    if (!started) {
      started = true;
      if (document.readyState === 'complete') idle();
      else window.addEventListener('load', function () { idle(); });
    } else idle();
  }
  function take(c) {
    var j = c.__opc; if (!j) return null;
    c.__opc = null;
    if (io) io.unobserve(c);
    if (ro) ro.unobserve(c);
    var i = pend.indexOf(c); if (i >= 0) pend.splice(i, 1);
    return j;
  }
  function flush(c) {
    var j = take(c);
    if (!j) return Promise.resolve();
    if (!c.isConnected) { j.done(); return Promise.resolve(); }
    c.classList.remove('chant-far');
    busy++;
    return draw(c, j.g, j.o).then(function () { busy--; j.done(); idle(); });
  }
  // the next chant to draw while idle: the nearest below the top of the screen, then those above it, nearest first;
  // hidden ones (in a closed section) last
  function next() {
    var best = null, bs = Infinity;
    pend.slice().forEach(function (c) {
      if (!c.isConnected) { var j = take(c); if (j) j.done(); return; }
      var r = c.getBoundingClientRect();
      var s = !r.width && !r.height ? 3e7 : r.bottom > 0 ? Math.max(0, r.top) : 1e7 - r.bottom;
      if (s < bs) { bs = s; best = c; }
    });
    return best;
  }
  function idle() {
    if (idleOn || !pend.length) return;
    idleOn = true;
    ric(function () {
      idleOn = false;
      if (busy) return;   // the chant being drawn asks again when it is done
      var c = next();
      if (c) flush(c);
    });
  }
  function render(container, gabc, opts) {
    opts = opts || {};
    // a new drawing of the same box replaces one still waiting
    var old = take(container);
    if (old) old.done();
    if (opts.now || opts.width || !LAZY) return draw(container, gabc, opts);
    return new Promise(function (resolve) {
      container.__opc = {g: gabc, o: opts, done: resolve};
      pend.push(container);
      if (fresh.push(container) === 1) Promise.resolve().then(settle);
    });
  }
  // every chant still waiting, drawn now (in turn, without waiting for the screen or for idle time)
  function drawAll() { return Promise.all(pend.slice().map(flush)); }
  if (LAZY) {
    // printing with the browser's own command: the print is made as soon as this returns, so what is still waiting is
    // drawn here at once (a box hidden on the screen is left: it does not print either)
    var aside = null;   // (the staves of the screen, kept while the paper has its own; and the line one was reading)
    window.addEventListener('beforeprint', function () {
      if (fresh.length) settle();
      if (!aside) { var el = document.elementFromPoint(innerWidth / 2, innerHeight / 2); aside = {el: el, y: el ? el.getBoundingClientRect().top : 0, l: []}; }
      pend.slice().forEach(function (c) {
        if (!c.isConnected || !c.getClientRects().length) return;
        var j = take(c);
        drawSync(c, j.g, j.o);
        j.done();
      });
      // a chant laid out for a phone (or with large notes) is laid out again for the width of the paper, and goes back afterwards
      Array.prototype.forEach.call(document.querySelectorAll('#office .chant'), function (c) {
        var L = c.querySelectorAll('.line svg'), a = c.__last; if (!a || a[1].width || !L.length || !c.getClientRects().length) return;
        var w = +((L[0].getAttribute('viewBox') || '').split(/[\s,]+/)[2]); if (!w || w > 560) return;
        var o = {}; Object.keys(a[1]).forEach(function (k) { o[k] = a[1][k]; }); o.width = 670;
        var was = document.createDocumentFragment(); while (c.firstChild) was.appendChild(c.firstChild); aside.l.push([c, was]); drawSync(c, a[0], o);
      });
    });
    window.addEventListener('afterprint', function () {
      var A = aside; aside = null; if (!A) return;
      A.l.forEach(function (x) { x[0].innerHTML = ''; x[0].appendChild(x[1]); });
      if (A.el && A.el.isConnected) { var d = A.el.getBoundingClientRect().top - A.y; if (Math.abs(d) > 1) window.scrollBy(0, d); }
    });
    // a column that changes width (the phone turned, the page's side menu laid out after the chant was asked for): the
    // waiting boxes take the height foreseen for the new width
    var rewidth = function (cs) {
      cs = cs.filter(function (c) { return c.__opc && c.getAttribute('data-est'); });
      var ws = cs.map(colWidth);
      cs.forEach(function (c, i) {
        if (Math.abs(ws[i] - c.getAttribute('data-est')) < 8) return;
        c.style.minHeight = estimate(c.__opc.g, ws[i]) + 'px'; c.setAttribute('data-est', ws[i]);
      });
    };
    if (typeof ResizeObserver === 'function') {
      ro = new ResizeObserver(function (es) { rewidth(es.map(function (e) { return e.target; })); });
    } else {
      var rt = 0;
      window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { rewidth(pend.slice()); }, 200); });
    }
  }

  // the key under which a text is looked up in data/chant/office.json (same as build/gb/build_chant.py)
  function key(s) {
    return String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')
      .replace(/æ/g, 'ae').replace(/œ/g, 'oe').replace(/j/g, 'i').replace(/[^a-z]/g, '');
  }

  // printing with the browser's own command: each staff keeps the size it was drawn at, rather than being stretched to
  // the width of the paper (a staff drawn on a phone is narrow); the pages' Print / PDF buttons draw it again at 670 px
  if (typeof window !== 'undefined' && window.addEventListener) {
    window.addEventListener('beforeprint', function () {
      Array.prototype.forEach.call(document.querySelectorAll('.chant .line svg'), function (svg) {
        var vb = (svg.getAttribute('viewBox') || '').split(/\s+/).map(Number);
        if (vb[2] > 0) { svg.style.width = Math.min(vb[2], 680) + 'px'; svg.setAttribute('data-pw', '1'); }
      });
    });
    window.addEventListener('afterprint', function () {
      Array.prototype.forEach.call(document.querySelectorAll('svg[data-pw]'), function (svg) { svg.style.width = ''; svg.removeAttribute('data-pw'); });
    });
  }
  // a score of the Office by its ID. "7239~Vincénti" = the score in which the Antiphonary prints "N.", with the Saint's name set
  // under the notes of "N."; "ID!R" = a responsory without its verse, "ID!g" = without its Glória Patri, "ID!q" = without the first word of it, "ID!2" = the second
  // half of an invitatory, from the star, "ID!k.from.n" = n letters of its text (the parts js/office.js asks for)
  function part(g, w) {
    var m;
    if (w === 'R') { m = /<sp>V\/?<\/sp>\.?|℣\.?|<i>=<\/i>/.exec(g); return m ? g.slice(0, m.index) : g; }
    if (w === 'g') {
      m = /<sp>V\/?<\/sp>|℣|<i>=<\/i>/.exec(g); var vg = m ? m.index + m[0].length : 0;      // (a responsory may itself begin with "Glória", and so may its verse)
      m = /(?:<sp>V\/?<\/sp>\.?|℣\.?)?\s*(?:\(::\))?\s*Gl[óo]\(/.exec(g.slice(vg + 40));
      return m ? g.slice(0, vg + 40 + m.index) + '(::)' : g;
    }
    // "q": without the first word of the Glória Patri, printed after the verse (the whole of it follows in its own tone; or it is not sung)
    if (w === 'q') {
      m = /<sp>V\/?<\/sp>|℣|<i>=<\/i>/.exec(g); var v0 = m ? m.index + m[0].length : 0;
      m = /^\.?\s*(?:\((?:::|:|;)?\))?\s*Gl[óo]\([^)]*\)\s*ri\([^)]*\)\s*a\(/.exec(g.slice(v0)); if (m) v0 += m[0].length;   // the verse itself begins "Glória in excélsis" (Christmas)
      m = /\s*(?:<sp>V\/?<\/sp>\.?|℣\.?)?\s*(?:\((?:::|z0?::?c?\d?)\))?\s*Gl[óo]\([^)]*\)\s*ri\([^)]*\)\s*a[.,…]*\(/.exec(g.slice(v0));
      return m ? g.slice(0, v0 + m.index) + ' (::)' : g;
    }
    if (w.charAt(0) === 'k') {                                  // "k.0.114": the 114 letters from the first on (a verse of Veníte)
      var q = w.split('.'), n0 = +q[1], n1 = n0 + +q[2], c0 = /\([cf]b?[1-4]\)/.exec(g), o = '', at = 0, r2 = /([^()]*)(\([^()]*\))/g, x2;
      r2.lastIndex = c0.index + c0[0].length;
      while ((x2 = r2.exec(g))) { var l2 = key(x2[1]).length; if (l2 ? at >= n1 : at >= n1 && /^\(::/.test(x2[2])) break; if (l2 ? at >= n0 : at > n0) o += x2[0]; at += l2; }
      return c0[0] + ' ' + o.replace(/\s*\([:;,]\)\s*$/, '').trim() + ' (::)';
    }
    g = g.replace(/\s*(?:<i>\s*Ps\.?\s*<\/i>\.?)?\s*Ve\s*\([^)]*\)\s*n[ií]\([^)]*\)te\.?\([^)]*\)(?:\s*\([^)]*\))*\s*$/, '');      // the first word of Veníte, after an invitatory
    if (w.charAt(0) === '2') {                                  // "2.31": from the 32nd letter of the text
      var n = +w.slice(2), c = /\([cf]b?[1-4]\)/.exec(g), from = c ? c.index + c[0].length : 0, j = from, k = 0, tag = false, par = false, ws = from;
      for (; j < g.length && k < n; j++) {
        var ch = g.charAt(j);
        if (ch === '<') tag = true; else if (ch === '>') tag = false; else if (ch === '(') par = true; else if (ch === ')') par = false;
        else if (!tag && !par) k += key(ch).length;
      }
      j = g.indexOf(')', j) + 1;
      return (c ? c[0] : '') + g.slice(j).replace(/^(?:\s|\*|\((?:::|:|;|,)?\d?\)|<sp>\*<\/sp>)+/, '');
    }
    return g;
  }
  function score(id, get) {
    var q = String(id).split('!'), p = q[0].split('~');
    return get((/^op/.test(p[0]) ? 'gabc/' : 'data/chant/op/') + p[0] + '.gabc').then(function (g) {
      if (window.Jandel && Jandel.on() && Jandel.has(p[0])) g = Jandel.mark(g, p[0]);      // the notation of 1862 (js/jandel.js)
      if (p[1]) g = g.replace(/<i>\s*N\.?\s*<\/i>\.?/g, p[1]);
      return q[1] ? part(g, q[1]) : g;
    });
  }

  // ---------- the strophes of a hymn
  // strophe(g, first, text): the notes of the first strophe (g, whose words are `first`) under the words of another one. Each line
  // must have as many sung syllables as the same line of the first, a vowel (or vowel + m) before a vowel being left out as in
  // the books (it is then printed small); otherwise null: nothing is stretched or squeezed.
  // own: the vowel left out has a note of its own, as the Completoria of 1911 and 1949 print it ('Cum Pa-tre et San-cto'): 'dup',
  // the (first) note of the syllable it runs into; 'next', the two take their note and the one after (Corpus Christi, 1911 p. 86)
  function strophe(g, first, text, own) {
    var P = window.OPPsalm, VW = /[aeiouyæœáéíóúýǽë]/i, clef = (/\([cf]b?[1-4]\)/.exec(g) || ['(c4)'])[0];
    var lines = function (t) { return String(t).split(/<br>\s*/).map(function (l) { return l.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim(); }).filter(Boolean); };
    var syl = function (l) { return P.analyse(l).map(function (s) { return {t: s.t, last: s.last, el: false}; }); };
    // up to n syllables fewer where the verse makes one of two: cui, huic ("In unitáte, cui manet impérium", Antiph. 1933 p. 840: one note; but
    // "Cui laus est et potéstas" has two), and Hya- in Hyacínthi ("In hoc Hyacínthi júbilo"); how many were joined
    var join = function (a, n) {
      for (var i = 0, k = 0; i < a.length - 1 && k < n; i++)
        if (!a[i].last && (/^cu$/i.test(a[i].t) && /^i\W*$/i.test(a[i + 1].t) && a[i + 1].last || /^hu$/i.test(a[i].t) && /^ic\W*$/i.test(a[i + 1].t) && a[i + 1].last || /^hy$/i.test(a[i].t) && /^a$/i.test(a[i + 1].t)))
          { a[i].t += a[i + 1].t; a[i].last = a[i + 1].last; a.splice(i + 1, 1); k++; }
      return k;
    };
    var elide = function (a, n) {                                   // n vowels to leave out
      for (var i = 0; i < a.length - 1 && n > 0; i++)
        if (a[i].last && /[aeiouyæœáéíóúýǽë]m?[,.;:]?$/i.test(a[i].t) && /^h?[aeiouyæœáéíóúýǽë]/i.test(a[i + 1].t)) { a[i].el = true; n--; }
      return n === 0;
    };
    // the notes: one group for each sung syllable, with the bar after it
    var body = g.slice(g.indexOf(clef) + clef.length), N = [], T = [], m, re = /([^()]*)\(([^()]*)\)/g;
    while ((m = re.exec(body))) {
      var tx = m[1].replace(/<i>[^<]*<\/i>/g, '').replace(/<[^>]+>/g, '').replace(/[*†]/g, '').trim();
      if (/^(::|:|;|,|')?\d?$/.test(m[2].trim()) || /^[zZ]/.test(m[2].trim())) { if (N.length && m[2].trim() && !/^[zZ]/.test(m[2].trim())) N[N.length - 1].bar = '(' + m[2].trim() + ')'; continue; }
      if (/^[cf]b?[1-4]$/.test(m[2].trim())) { if (N.length) N[N.length - 1].bar = (N[N.length - 1].bar || '') + '(' + m[2].trim() + ')'; clef = clef; continue; }
      if (tx) { N.push({n: m[2]}); T.push(tx); } else if (N.length) N[N.length - 1].n += '/' + m[2];
    }
    var amen = null;
    for (var z = T.length - 1; z > 0; z--) if (/^A$/i.test(T[z - 1]) && /^men/i.test(T[z])) { amen = N.slice(z - 1, z + 1); N = N.slice(0, z - 1); break; }
    if (/^Amen\.?$/.test(lines(text).join(' '))) return amen ? clef + ' A(' + amen[0].n + ')men.(' + amen[1].n + ') (::)' : null;
    var F = lines(first).map(syl), L = lines(text).map(syl), tot = F.reduce(function (a, b) { return a + b.length; }, 0);
    if (N.length > tot && N.length % tot) N = N.slice(0, tot);      // what follows the strophe (a second one, with its own words)
    if (F.length !== L.length) return null;
    F.forEach(function (x) { if (tot > N.length) tot -= join(x, tot - N.length); });
    // the elisions of the first strophe
    for (var i = 0; i < F.length && tot > N.length; i++) { for (var q = 0; q < 4 && tot > N.length; q++) { var f2 = F[i].filter(function (s) { return s.el; }).length; F[i].forEach(function (s) { s.el = false; }); if (elide(F[i], f2 + 1)) tot--; else { F[i].forEach(function (s) { s.el = false; }); elide(F[i], f2); break; } } }
    if (tot !== N.length) return null;
    var out = clef + ' ', k = 0, held = false;
    for (i = 0; i < L.length; i++) {
      var need = F[i].filter(function (s) { return !s.el; }).length;
      if (L[i].length > need) join(L[i], L[i].length - need);
      if (L[i].length < need || L[i].length > need && !elide(L[i], L[i].length - need)) return null;
      var pre = '';
      L[i].forEach(function (s) {
        if (s.el && own) { out += s.t + '(' + (own === 'next' ? N[k].n : (/[a-m]/i.exec(N[k].n.replace(/[a-m][xy#]/g, '')) || [''])[0]) + ') '; if (own === 'next') { k++; held = true; } return; }
        if (s.el) { var v = /^(.*?)([aeiouyæœáéíóúýǽë]m?)$/i.exec(s.t); pre += v ? v[1] + '<i>' + v[2] + '</i> ' : s.t + ' '; return; }
        out += pre + s.t + '(' + N[k].n + ')' + (s.last ? ' ' : '') + (N[k].bar && !held ? N[k].bar + ' ' : ''); pre = ''; if (held) held = false; else k++;
      });
    }
    return out.replace(/\s+/g, ' ').replace(/(\((?:::|:|;|,)\d?\))?\s*$/, ' (::)');
  }

  // the whole hymn: the page's strophes, one after another, to the notes of the score's first strophe, and its Amen; null if one does not fit
  function first(g) { var cut = g.search(/\s(?:<i>)?2\.(?:<\/i>)?(?=[\s(])/); return cut > 0 ? g.slice(0, cut) : g; }      // the first strophe of a score that has them all
  function amen(g) { return /A\(([^()]*)\)\s*men\.?\(([^()]*)\)[^A]*$/.test(g); }
  function hymn(g, words, own, noAmen) {
    var c = (/\([cf]b?[1-4]\)/.exec(g) || ['(c4)'])[0], one = first(g), out = [],
        am = /A\(([^()]*)\)\s*men\.?\(([^()]*)\)[^A]*$/.exec(g);
    var top = 3 + 2 * (c.replace(/[^1-4]/g, '') - 1) + (/f/.test(c) ? 3 : -1), bs = [top - 7, top].filter(function (n) { return n >= 0 && n < 13; }).map(function (n) { return 'abcdefghijklm'.charAt(n); });   // the letters of B under this clef
    for (var i = 0; i < words.length; i++) {
      var s = strophe(one, words[0], words[i], own); if (!s) return null;
      s = s.slice(s.indexOf(c) + c.length).trim();
      // a strophe ended with a flat B: the first natural B of the next one says so (tools/chant/FLATS.md)
      if (i) bs.forEach(function (l) {
        var last = (out.join(' ').match(new RegExp(l + '[xy]', 'g')) || []).pop();
var done = last !== l + 'x', at = new RegExp('[' + l + l.toUpperCase() + ']');
        s = s.replace(/\(([^()]*)\)/g, function (all, n) { if (done || !at.test(n)) return all; done = true; return '(' + (new RegExp(l + '[xy]').test(n) ? n : n.replace(at, l + 'y$&')) + ')'; });
      });
      if (i) out[i - 1] = out[i - 1].replace(/\s*\(::\)\s*$/, '') + ' ' + (i + 1) + '.(::)';      // the number stands at the double bar, as in the scores
      out.push(s);
    }
    return c + ' ' + out.join(' ') + (am && !noAmen ? ' A(' + am[1] + ')men.(' + am[2] + ') (::)' : '');
  }

  // whether a score with every strophe has just the strophes of the page (the Hours do not always say them all: Olívæ binæ is said at Lauds)
  function same(g, words, count) {
    var c = /\([cf]b?[1-4]\)/.exec(g), F = g.slice(c ? c.index : 0).split(/\s(?:<i>)?(?:[2-9]|1\d)\.(?:<\/i>)?(?=[\s(])/).map(function (x) { return key(x.replace(/\([^()]*\)/g, '').replace(/<sp>'?([ao]e)<\/sp>/g, '$1').replace(/<[^>]*>/g, '')); });
    if (count) return F.length === words.length;
    return F.length === words.length && words.every(function (w, i) { return key(String(w).replace(/<[^>]*>/g, ' ')).slice(0, 12) === F[i].slice(0, 12); });
  }
  window.OPChant = {hymn: hymn, amen: amen, same: same, first: first, strophe: strophe, score: score, render: render, drawAll: drawAll, waiting: function () { return pend.length; }, prepare: prepare, key: key};
})();
