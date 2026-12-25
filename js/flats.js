/* Flats and naturals by the line, as the Order's books print them (js/flats.js; tools/chant/FLATS.md).
   "Signum b molle ... Effectus autem ejusmodi signi se extendit usque ad finem lineæ, nisi prius ♮ quadro evictus fuerit"
   (Processionarium O.P. 1913, De cantu; so also 1930): a flat holds to the end of the printed line, unless a natural takes it
   away. exsurge follows the Roman use: there a flat ends at the next bar or word. On a screen the lines also fall elsewhere than
   in the book. So the signs in our files say how every B sounds, and this file turns them into signs that are drawn only where
   the line needs them: one flat before the first flat B of a line, one natural when the B is natural again on that line.
   What sounds is not changed. A file in which some B could be read in both ways is left as it is. */
(function () {
  'use strict';
  var X = window.exsurge; if (!X || !X.Gabc || X.Gabc.opFlats) return;
  // the notation chosen in Settings (chantRhythm, chantLook: js/jandel.js), loaded only when it is not the usual one; the pages wait for
  // X.opReady before they draw
  try {
    if (localStorage.getItem('officeStyle') === '1862') { localStorage.setItem('chantRhythm', '1862'); localStorage.setItem('chantLook', 'old'); }      // (the one setting of 23 Dec 2026, now two)
    localStorage.removeItem('officeStyle');
    if (localStorage.getItem('chantRhythm') === '1862' || localStorage.getItem('chantLook') === 'old') X.opReady = new Promise(function (ok) {
      var j = document.createElement('script'); j.src = 'js/jandel.js'; j.onerror = ok;
      j.onload = function () { if (window.Jandel && Jandel.on()) Jandel.load().then(ok, ok); else ok(); };
      document.head.appendChild(j);
    });
  } catch (e) {}
  var CLEF = /^\s*([cf])(b?)(\d)\s*$/, NOTE = /^[a-mA-M]$/;
  function height(c) { var y = 2 * (+c[3] - 1); return c[1] === 'c' ? y - 1 : y + 3; }          // of B, in half spaces; d = 0
  function walk(gabc) {
    var ok = true, flat = false, h = null, roman = {}, line = {}, first = true;
    var out = gabc.replace(/([^()]*)\(([^()]*)\)/g, function (all, text, notes) {
      var c = CLEF.exec(notes);
      if (c) { h = c[2] ? null : height(c); roman = {}; line = {}; first = false; return all; }       // a flat at the clef: all is said
      var t = text.replace(/<[^>]*>/g, '');
      if (!first && /^\s/.test(t) && t.trim()) roman = {};
      first = false;
      var parts = notes.split(/([\/ `,;:]+)/), i, p, q, k, g, at, made;
      for (i = 0; i < parts.length; i++) {
        p = parts[i];
        if (!p) continue;
        if (i % 2) { if (/[:;,]/.test(p)) roman = {}; continue; }
        c = CLEF.exec(p); if (c) { h = c[2] ? null : height(c); roman = {}; line = {}; continue; }      // a new clef in the middle of the line, (z0::c3): as at the head of a line
        if (/[cf]b?[1-4](?!\d)/.test(p)) ok = false;                                               // (a clef not set apart by a bar: not touched)
        g = p.match(/\[[^\]]*\]|[a-m][xyXY#]|[a-mA-M]|[^]/g); made = {};
        for (q = 0; q < g.length; q++) {
          if (/^[a-m][xyXY]$/.test(g[q])) {
            k = g[q].charAt(0); roman[k] = line[k] = g[q].charAt(1).toLowerCase(); made[k] = 1;
            if (roman[k] === 'x') flat = true;
            if (h !== null && (k.charCodeAt(0) - 100 - h) % 7 === 0) g[q] = k + g[q].charAt(1).toUpperCase();
          } else if (NOTE.test(g[q])) {
            k = g[q].toLowerCase();
            if (h === null || (k.charCodeAt(0) - 100 - h) % 7) continue;
            if ((roman[k] || 'y') !== (line[k] || 'y')) ok = false;
            if (!made[k] && line[k]) {
              for (at = 0; at < q && !NOTE.test(g[at]); at++) if (/^[a-m][XY]$/.test(g[at])) break;
              g.splice(at, 0, k + line[k].toUpperCase()); q++;
            }
            made[k] = 1;
          }
        }
        parts[i] = g.join('');
      }
      return text + '(' + parts.join('') + ')';
    });
    return ok && flat ? out : gabc;
  }
  function soft(gabc) {
    if (typeof gabc !== 'string' || !/\([^()]*[a-m]x/.test(gabc)) return gabc;
    var i = gabc.lastIndexOf('%%'), head = i < 0 ? '' : gabc.slice(0, i + 2);
    try { return head + walk(gabc.slice(head.length)); } catch (e) { return gabc; }
  }
  // a long group is drawn as several neumes, and a line may end between two of them: each neume with a B has its own sign
  function between(maps) {
    var ref = null, key = false;
    maps.forEach(function (m) {
      var N = m.notations || [], i, j, n, k, t, s;
      for (i = 0; i < N.length; i++) {
        n = N[i];
        if (n.isClef) { key = !!n.defaultAccidental; continue; }
        if (n.isAccidental) { if (n.soft) ref = n; continue; }
        if (!ref || key || !i || !n.notes || n.firstOfParentheses || N[i - 1].isAccidental) continue;
        for (j = 0; j < n.notes.length; j++) {
          k = n.notes[j]; t = k.pitch && k.pitch.step;
          if (t !== X.Step.Ti && t !== X.Step.Te) continue;
          s = new X.Accidental(k.staffPosition, t === X.Step.Te ? X.AccidentalType.Flat : X.AccidentalType.Natural, true);
          s.pitch = ref.pitch; s.trailingSpace = ref.trailingSpace; s.sourceIndex = k.sourceIndex; s.sourceLength = 0;
          N.splice(i, 0, s); i++;
          break;
        }
      }
    });
    return maps;
  }
  var plain = X.Gabc.createMappingsFromSource;
  X.Gabc.createMappingsFromSource = function (ctxt, source) {
    var a = Array.prototype.slice.call(arguments); a[1] = soft(source);
    var m = plain.apply(X.Gabc, a);
    return a[1] === source ? m : between(m);
  };
  X.Gabc.opFlats = {soft: soft, between: between, plain: plain};
  // a chant whose first syllable is a single letter (A-dóro, O-ro): the letter is the initial, and no hyphen stands before the next syllable
  var L = X.Lyric && X.Lyric.prototype, init = L && L.generateDropCap;
  if (init && L.setPreventConnector) L.generateDropCap = function () {
    var c = init.apply(this, arguments); if (c && !this.text.replace(/\s/g, '')) this.setPreventConnector(true); return c;
  };
})();
