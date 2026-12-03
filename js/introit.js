/* The Introit sung in full, for the Mass page, the booklets and the chant library: window.OPIntroit.full(body, header, key).
   Data: data/introit_gp.js (the Glória Patri of the Introit in each mode, Graduale O.P. 1950 pp. IX-XI). */
(function () {
  'use strict';
  // The Introit sung in full: antiphon, psalm verse, the whole Glória Patri in the Introit tone of its mode (Graduale O.P. pp. IX-XI,
  // data/introit_gp.js), then the antiphon again. In Passiontide and at Masses for the dead there is no Glória Patri: the antiphon is
  // repeated straight after the verse. The books print only "Glória Patri. E u o u a e"; GregoBase files differ in how they mark the verse.
  function fullIntroit(body, header, key) {
    var GP = window.INTROIT_GP; if (!GP || !body) return body;
    var clef = (/^\s*\(([cf]b?[1-4])\)/.exec(body) || [])[1]; if (!clef) return body;
    if (/repetitur|<i>[^<]*(Ant|Repet)\.?<\/i>/i.test(body)) return body;                   // the book already shows the repetition
    var vm = /(<sp>V\/<\/sp>\.?|\bV\/\.|<i>Ps\.<\/i>)/.exec(body), ant;
    var g = /\(::\)\s*(?:<eu>)?\s*Gl[oó]\([^)]*\)\s*ri\([^)]*\)\s*a[.,]?\(/.exec(body);
    if (vm) ant = body.slice(0, vm.index).replace(/\s*\(::\)\s*$/, '');
    else {                                                // no verse sign: the antiphon ends at the double bar before the verse's own
      var bars = [], re = /\(::\)/g, m; while ((m = re.exec(body)) && (!g || m.index <= g.index)) bars.push(m.index);
      if (bars.length < 2) return body; ant = body.slice(0, bars[bars.length - 2]);
    }
    ant = ant.replace(/^\s*\([cf]b?[1-4]\)\s*/, '').replace(/\s+$/, '');
    if (!/\(::\)\s*$/.test(ant)) ant += ' (::)';
    var verse = g ? body.slice(0, g.index) + '(::)' : body.replace(/\s+$/, '');
    // a file that ends with the antiphon's incipit written out again (Nos autem, GregoBase 6834): it is dropped here, the
    // repetition being added below after the Glória Patri
    var words = function (x) { return x.replace(/\([^)]*\)/g, '').replace(/<[^>]+>/g, '').replace(/[^A-Za-zÀ-ÿæœǽ ]/g, '').trim().toLowerCase(); };
    if (!g) { var e2 = verse.lastIndexOf('(::)'), e1 = verse.lastIndexOf('(::)', e2 - 1), seg = e1 >= 0 ? verse.slice(e1 + 4, e2) : '';
      if (words(seg) && words(ant).indexOf(words(seg)) === 0 && words(seg).split(' ').length <= 4) verse = verse.slice(0, e1) + '(::)'; }
    if (!/\(::\)\s*$/.test(verse)) return body;
    // (Quad5f is the Compassion of Our Lady, not a Mass de Tempore: it keeps the Gloria Patri, Rubr. gen. IX.1)
    // (the Mass for the dead is known by its Requiem; not every Introit that begins Re-: Reminiscere, Resurrexi… keep it)
    var noGP = (/^Quad[56]/.test(key || '') && key !== 'Quad5f') || /^\s*\([cf]b?[1-4]\)\s*R[eé]\([^)]*\)\s*qui/i.test(body) || /^(?:C114|S1102)/.test(key || '');
    var mode = parseInt(header && header.mode, 10), gp = GP[mode];
    if (!noGP && !gp) return body;
    // the Gloria Patri and the repeat continue on the same staff: a clef is drawn again only where it changes
    var gpClef = gp && (/^\s*\(([cf]b?[1-4])\)/.exec(gp) || [])[1];
    if (gpClef === clef) gp = gp.replace(/^\s*\([cf]b?[1-4]\)\s*/, '');
    // the repeat is written as in the Graduale: 'Ant.' and the incipit up to the asterisk (Joseph, 25 Nov.)
    // (the Dominican Graduale marks the end of the intonation with a double bar instead of an asterisk)
    var star = ant.search(/\*\s*\(/); if (star < 0) { star = ant.search(/\(::\)/); if (star === ant.search(/\(::\)\s*$/)) star = -1; }
    var inc = star > 0 ? ant.slice(0, star).replace(/\s+$/, '') + ' (::)' : ant;
    inc = inc.replace(/^(\s*)([^\s(]+)\(/, '$1<i>Ant.</i>() $2(');
    return verse + (noGP ? '' : ' ' + gp.replace(/\s+$/, '')) + (gpClef && gpClef !== clef && !noGP ? ' (' + clef + ') ' : ' ') + inc;
  }
  window.OPIntroit = {full: fullIntroit};

  // A hymn's staves broken only at the ends of its lines (Joseph, 3 Dec 2026: the Tantum ergo's "lines split mid-verse"):
  // the lines (the text up to each bar) are gathered onto a staff while they fit the width, by an estimate of their
  // width, and a new staff (Z: not stretched) begins with the next line. The stanzas run on (Joseph, 3 Dec: not each on
  // a staff of its own); a bar followed by notes with no text (a melisma after the line) is not a line's end.
  function hymnBreaks(gabc, width) {
    var body = String(gabc).replace(/\((?:z|Z)[+-]?\)/g, '(Z)');
    var re = /([^()]*)\(([^)]*)\)/g, m, toks = [];
    while ((m = re.exec(body))) toks.push({t: m[1], n: m[2]});
    var BAR = /^(?:;\d?|:|::|,|Z)$/, END = /^(?:;\d?|:|::)$/;
    var est = function (k) {   // the width a token takes, in px (lyrics about 8 px a letter; a note about 10 px)
      var x = toks[k], txt = x.t.replace(/<[^>]+>/g, '').trim(), notes = (x.n.match(/[a-mA-M]/g) || []).length;
      if (/^[cf]b?\d$/.test(x.n)) return 34;
      if (BAR.test(x.n)) return 14;
      return Math.max(txt.length * 7.4, notes * 9.6) + 5;
    };
    var room = width * 0.95 - 30, used = 60, lineW = 0, out = '', cur = '', broke = true;
    for (var k = 0; k < toks.length; k++) {
      var x = toks[k], raw = x.t + '(' + x.n + ')';
      if (x.n === 'Z') { if (!broke) out += cur + ' (Z) '; else out += cur; cur = ''; used = 40; lineW = 0; broke = true; continue; }
      cur += raw; lineW += est(k);
      var next = toks[k + 1];
      if (END.test(x.n) && next && !(next.t.trim() === '' && !BAR.test(next.n) && !/^[cf]b?\d$/.test(next.n))) {
        // the line ends here: it goes on this staff if it fits, else a new staff begins before it
        if (used + lineW > room && used > 60 && !broke) { out += ' (Z) ' + cur; used = 40 + lineW; }
        else { out += cur; used += lineW; }
        cur = ''; lineW = 0; broke = false;
      }
    }
    if (cur) { if (used + lineW > room && used > 60) out += ' (Z) ' + cur; else out += cur; }
    return out.replace(/^\s*\(Z\)\s*/, '').replace(/\s+/g, ' ').trim();
  }
  window.OPHymn = {breaks: hymnBreaks};
})();
