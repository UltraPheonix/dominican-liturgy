/* The Introit sung in full, for the Mass page, the booklets and the chant library: window.OPIntroit.full(body, header, key).
   Data: data/introit_gp.js (the Glória Patri of the Introit in each mode, Graduale O.P. 1950 pp. IX-XI). */
(function () {
  'use strict';
  // The Introit sung in full: antiphon, psalm verse, the whole Glória Patri in the Introit tone of its mode (Graduale O.P. pp. IX-XI,
  // data/introit_gp.js), then the antiphon again. In Passiontide and at Masses for the dead there is no Glória Patri: the antiphon is
  // repeated straight after the verse. The books print only "Glória Patri. E u o u a e"; GregoBase files differ in how they mark the verse.
  // Gaudeámus of our Lady (Graduale O.P. 1950, p. 566): the book prints it with "Nativitáte" and, after the Introit, the notes of the
  // other feasts' words: "* Præsentatióne. * Visitatióne. * Assumptióne. In ceteris vero: * Solemnitáte." The word of the day's feast
  // in its place, the others left out (23 Dec 2026: every feast had "Nativitáte", or its text without notes)
  var GAUD = {S0908: 0, S1121: 'Præsentatióne', S0702: 'Visitatióne', S0815: 'Assumptióne'};
  function gaudWord(key) { return key in GAUD ? GAUD[key] || 'Nativitáte' : 'Solemnitáte'; }
  function gaudeamus(body, key) {
    var i = body.search(/\*\(\) ?Na\(/), j = body.search(/\(::\)\s*\* ?Pr[æǽ]\(/); if (!key || i < 0 || j < 0) return body;
    var alts = body.slice(j).split(/\*(?:\(\))?/).map(function (x) { return x.replace(/^\s*\(::\)\s*/, '').replace(/\(::\)[\s\S]*$/, '').trim(); }), w = gaudWord(key);
    var m = /\*\(\) ?(Na\([^)]*\)ti\([^)]*\)vi\([^)]*\)t[áa]\([^)]*\)te\.?\([^)]*\))/.exec(body); if (!m) return body;
    var plain = function (x) { return x.replace(/\([^)]*\)/g, '').replace(/[.\s]/g, ''); }, alt = w === 'Nativitáte' ? m[1] : alts.filter(function (x) { return plain(x) === w; })[0];
    if (!alt) return body;
    alt = alt.replace(/\.\(/, '(').replace(/^So\(/, 'so(');
    return body.slice(0, i) + alt + body.slice(i + m[0].length, j) + '(::)';
  }
  function fullIntroit(body, header, key) {
    body = body && gaudeamus(body, key);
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
  window.OPIntroit = {full: fullIntroit, gaudWord: gaudWord};

})();
