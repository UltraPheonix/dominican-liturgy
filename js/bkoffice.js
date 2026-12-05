/* The Hours of the Office in a printed booklet (js/booklet.js with office=1909|1954&oh=<before>|<after>; the Holy Week set,
   holyweek-set.html). Each Hour is read from the Office chosen (js/office.js OfficeOP.hour) and laid out with the booklet's own
   pieces: whatever the Office holds for the day is printed, so that a day still "in præparatione" prints as such and fills in
   by itself when its Office is published (Joseph, 5 Dec 2026).
   The choir: the Latin, its antiphons, hymns and responsories in their notes. The people: the same chants with the English
   under them, the rest in Latin and English. The priest: the Latin of the hebdomadarian's Office, without notes. */
(function () {
  'use strict';
  var SRC = [];   // the sources of the Hours printed, for the set's page of credits

  function load(rite, day, oh, book) {
    var chant = book !== 'priest', names = [].concat(oh[0] || [], oh[1] || []);
    var got = {};
    // one Hour after another: the Office keeps one day in hand at a time
    var seq = names.reduce(function (p, h) {
      return p.then(function () { return OfficeOP.hour(day, h, {rite: rite, priest: book === 'priest', chant: chant}); })
        .then(function (H) { got[h] = H; }, function (e) { got[h] = {err: e && e.message, hour: h}; });
    }, Promise.resolve());
    return seq.then(function () {
      // the notes of every chant, read before the pages are built
      var files = {};
      var hymns = {};
      names.forEach(function (h) { (got[h].rows || []).forEach(function (r) { r.segs.forEach(function (g) { if (g.file) files[g.file] = 1; if (g.kind === 'hy' && g.file && !g.whole && !g.gabc) hymns[g.file] = 1; });
        if (PANGE.test(r.la.join('\n'))) hymns['pange-passio'] = 1; }); });
      var gabc = {};
      var get = function (url, key) {
        return fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); }).then(function (t) { gabc[key] = t; }, function () {});
      };
      // the hymns: every stanza in notes (Joseph, 5 Dec 2026: "Hymns should be completely set to music"), from the whole hymns
      // of the chant library (gabc/op-hyf-*, tools/hymns/build_full.py), where the Office sings only its first stanza from notes
      return Promise.all(Object.keys(files).map(function (f) { return get('data/chant/op/' + f + '.gabc', f); })
        .concat(Object.keys(hymns).map(function (f) { return get('gabc/op-hyf-' + (f === 'pange-passio' ? '' : 'o') + f + '.gabc', 'hyf:' + f); }))).then(function () {
        names.forEach(function (h) { var H = got[h]; if (H && H.src && SRC.indexOf(H.src) < 0) SRC.push(H.src); });
        window.__bkOfficeSrc = SRC;
        return {before: function (k) { if (draw(k, oh[0] || [], got, gabc, book)) k.U(k.el('div'), {brk: 'page'}); }, after: function (k) { draw(k, oh[1] || [], got, gabc, book); }};
      });
    });
  }

  // a line of the Office: its leading mark (℣. ℟. Ant.), its words
  var MARK = /^<r>(℣\.|℟\.|℟\.br\.|Ant\.|V\.|R\.)<\/r>\s*/;
  function plain(l) { return OfficeOP.plain(l).replace(/\s+/g, ' ').trim(); }
  function kindOf(l) {
    var t = l.trim();
    if (!t) return 'gap';
    if (/^<r>[^<]*<\/r>$/.test(t) && !MARK.test(t)) return 'label';         // Psalmus 50, Isa 12:1-7, Hymnus
    if (/^<n>[\s\S]*<\/n>$/.test(t) && !/^<n>\d+:\d+/.test(t)) return 'rub';  // a rubric
    return 'text';
  }
  function split(l) {
    var m = MARK.exec(l.trim()), mk = m ? m[1] : '';
    var body = l.trim().replace(MARK, '').replace(/^<n>\d+:\d+[a-z]?<\/n>\s*/, '');
    return {mk: mk, t: plain(body)};
  }

  function draw(k, hours, got, gabc, book) {
    if (!hours.length) return false;
    style();
    k.section(book === 'priest' ? 'two' : 'one');
    var first = true;
    hours.forEach(function (h) {
      var H = got[h];
      if (!H || H.err) { k.rubric('This Hour could not be read' + (H && H.err ? ' (' + H.err + ')' : '') + '.'); return; }
      // each of the greater Hours on a new page; the little Hours run on after the one before
      if (!first && /^(Matutinum|Laudes|Vespera|Completorium)$/.test(h)) k.U(k.el('div'), {brk: 'page'});
      first = false;
      var u = k.heading(book === 'cong' ? H.en + ' · ' + H.la : H.la, book === 'cong' ? null : H.en);
      u.office = [H.la, H.en];
      if (book === 'choir') u.toc = k.tocEntry([H.la], u);
      var ps = {};   // the antiphon whose tone the psalms that follow take (as on the Office page)
      H.rows.forEach(function (r) { row(k, r, gabc, book, ps); });
    });
    return true;
  }
  // the few looks of the Hours' own (the rest is the booklet's)
  function style() {
    if (document.getElementById('bkoStyle')) return;
    var st = document.createElement('style'); st.id = 'bkoStyle';
    st.textContent = '.b-p.o{text-align:left;hyphens:manual;margin:0 0 1.5pt}' +
      '.b-pair.o p{text-align:left;hyphens:manual}.b-pair.o{margin-bottom:1.5pt}' +
      '.b-p.b-otr{font-style:italic;font-size:9.5pt;color:#555;margin:0 0 4pt;text-align:left}' +
      '.b-rin{color:#9c1b26;font-style:italic;font-weight:normal}.b-verse,.b-pair.b-verse p{text-align:left!important;padding-top:5pt}.b-tone{font-style:italic;font-weight:normal;letter-spacing:0;text-transform:none}.b-pt b{font-weight:600}.b-pt i{font-style:italic}';
    document.head.appendChild(st);
  }

  // psalms in their tone (Joseph, 5 Dec 2026: "Make sure the chant tones are in there for the psalms, use the psalm tool
  // which we have"): the tone and ending of the antiphon before them (js/psalm.js, as js/office.js drawPsalms and
  // psalms.html); the first verse in notes, the others pointed for the tone (accents bold, preparatory syllables italic)
  function isVerse(l) { return /^<n>\d+:\d+[a-z]?<\/n>/.test(l.trim()) || /^<r>[℣℟]\.<\/r>\s*(Glória Patri|Sicut erat)/.test(l.trim()); }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  // A few antiphon sources run on into a sample of their psalm, written as one run-together
  // syllable and a "[flex]" example. The psalm is set from its tone below, so the chant
  // stops at the double bar after the antiphon's last word.
  function antOnly(src, txt) {
    if (!/\[flex\]/.test(src)) return src;
    var n = plain(txt).replace(/^\s*Ant\.\s*/, '').split(/\s+/).filter(function (w) { return /[A-Za-z\u00C0-\u024F]/.test(w); }).length;
    var re = /([^()\s]*)\(([^)]*)\)(\s*)/g, m, words = 0;
    while ((m = re.exec(src))) {
      if (words >= n && m[2] === '::') return src.slice(0, re.lastIndex).replace(/<i>Ps\.[^<]*<\/i>/g, '').replace(/\.Ps\.\(/g, '.(');
      if (/[A-Za-z\u00C0-\u024F]/.test(m[1].replace(/<[^>]*>/g, '')) && (m[3] || re.lastIndex >= src.length)) words++;
    }
    return src;
  }

  function toneFor(g, gabc) {
    var P = window.OPPsalm, mode = parseInt(g.mode, 10);
    if (P && /^p/i.test(g.mode || '')) return P.toneOf('PER', '');   // the antiphon in the tonus peregrinus: its own tone
    if (!P || !(mode >= 1 && mode <= 8)) return null;
    return P.toneOf(mode, g.diff || P.chooseDiff(mode, gabc[g.file] || g.gabc || ''));
  }
  // every verse in notes where the reader chose it in the set's settings (holyweek-set.html: psn=all)
  var ALLN = /[?&]psn=all\b/.test(location.search);
  function psalmVerse(k, l, enLine, ps, book, paired) {
    var P = window.OPPsalm, T = ps.tone, cant = ps.cant, first = ps.first;
    var t = plain(l.trim().replace(/^<n>[^<]*<\/n>\s*/, '').replace(/^<r>[℣℟]\.<\/r>\s*/, ''));
    var heb = '';   // Psalm 118's Hebrew letter: a heading above the notes, not a sung word
    if (first || ALLN) t = t.replace(/^\((Aleph|Beth|Ghimel|Gimel|Daleth|He|Vau|Zain|Heth|Teth|Jod|Caph|Lamed|Mem|Nun|Samech|Ain|Phe|Sade|Coph|Res|Sin|Tau)\)\s*/, function (x, n) { heb = n; return ''; });
    var pv = P.pointVerse(k.J ? k.J(t) : t, T, {inton: first || cant, solemn: cant});
    var en = paired && enLine != null ? split(enLine).t : '';
    if (first || ALLN) {
      ps.first = false;
      if (!first) { if (heb) k.U(k.el('p', {class: 'b-hl c', text: heb}), {keep: true}); k.gabc(P.verseGabc(pv, T), {dropCap: false}); if (en) k.U(k.el('p', {class: 'b-p b-otr', text: en})); return; }
      var tname = T.name === 'PER' ? 'Tonus peregrinus' : 'Tonus ' + T.name.replace('IVA', 'IV') + (T.diff ? ' ' + (T.diff === 'a2' ? 'a²' : T.diff) : '') + (cant ? ', solemnis' : '');
      if (heb) tname = heb + ' · ' + tname;
      if (ps.lab && !ps.lab.querySelector('.b-tone')) ps.lab.appendChild(k.el('span', {class: 'b-tone', text: ' · ' + tname}));
      else k.U(k.el('p', {class: 'b-hl c b-tone', text: tname}), {keep: true});
      k.gabc(P.verseGabc(pv, T), {dropCap: false});
      if (en) k.U(k.el('p', {class: 'b-p b-otr', text: en}));
      return;
    }
    var h = P.verseHtml(pv, esc).replace(/\((fit reverentia|genuflect[^)]*)\)\s*/gi, '<span class="b-rin">($1)</span> ');   // a direction inside the verse, in red
    if (book === 'cong') k.U(k.el('div', {class: 'b-pair o' + (!en || k.TRANS === 'none' ? ' solo' : k.TRANS === 'below' ? ' below' : '')}, [
      k.el('p', {class: 'la b-pt', html: h}), en && k.TRANS !== 'none' ? k.el('p', {class: 'en', text: en}) : null]));
    else k.U(k.el('p', {class: 'b-p o b-pt', html: h}));
  }

  // the end of a hymn's stanzas (to its Amen) when the whole hymn's file has the same words; else 0
  function letters(t) { return t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/æ/g, 'ae').replace(/œ/g, 'oe').replace(/j/g, 'i').replace(/[^a-z ]+/g, ' ').split(/\s+/).filter(Boolean); }
  function wholeHymn(la, g, full) {
    var e = g.s;
    while (e < la.length && !/^Amen\.?$/.test(plain(la[e])) && !/^<r>℣\.<\/r>/.test(la[e].trim())) e++;
    if (e < la.length && /^Amen/.test(plain(la[e]))) e++;
    if (e <= g.e) return 0;
    var body = full.slice(full.indexOf('%%') + 2).replace(/<[^>]*>/g, '').replace(/\([^)]*\)/g, '').replace(/[{}]/g, '');
    var want = letters(la.slice(g.s, e).map(plain).join(' ')), have = {};
    letters(body.replace(/-/g, '')).forEach(function (x) { have[x] = 1; });
    var hit = want.filter(function (x) { return have[x]; }).length;
    return want.length && hit / want.length >= 0.9 ? e : 0;
  }

  // the lines of a stanza from line i: short lines of plain words, no marks, no psalm asterisk, up to the next empty line
  function verseRun(la, i) {
    var n = 0;
    while (i + n < la.length && kindOf(la[i + n]) === 'text' && !split(la[i + n]).mk && !/[*†]/.test(la[i + n]) && plain(la[i + n]).length < 48) n++;
    return n;
  }
  var PANGE = /ange, lingua, glori[oó]si\s*\n\s*(<[^>]*>)?Pr[œo]e?lium/;
  function row(k, r, gabc, book, ps) {
    ps = ps || {};
    var cong = book === 'cong';
    ps.cant = /Benedictus|Magnificat/.test(r.head || '');
    // a cell that holds the Chapter, the hymn and the verse is headed by the Chapter: the hymn has its own heading below
    var head = /^Capitulum Hymnus Versus$/.test(r.head || '') ? 'Capitulum' : r.head, headEn = /^Chapter Hymn Verse$/i.test(r.headEn || '') ? 'Chapter' : r.headEn;
    if (head && !/^Incipit$/.test(head)) k.U(k.el('p', {class: 'b-hl', text: head + (cong && headEn && headEn !== head ? ' · ' + headEn : '')}), {keep: true});
    var la = r.la, en = r.en, same = en.join('\n') === la.join('\n');
    var paired = cong && !same && en.length === la.length;
    var at = {};
    r.segs.forEach(function (g) { at[g.s] = g; });
    var i = 0;
    var flushEn = !paired && cong && !same && en.length ? [] : null;   // the English of a cell whose lines do not match, given after it
    while (i < la.length) {
      var g = at[i];
      // Pange, lingua, gloriósi Prœlium certáminis (Passiontide, at Matins), which has no melody of its own on the site: sung
      // to that of Lustris sex, the same hymn continued at Lauds (Joseph, 5 Dec 2026: "Yes"), gabc/op-hyf-pange-passio.gabc
      if (!g && book !== 'priest' && gabc['hyf:pange-passio'] && PANGE.test(la[i] + '\n' + (la[i + 1] || ''))) {
        var pe = wholeHymn(la, {s: i, e: i}, gabc['hyf:pange-passio']);
        if (pe) g = {s: i, e: pe, kind: 'hy', file: 'pange-passio', mode: '3', tp: false, whole: true,
          gabc: k.A.splitGabc ? k.A.splitGabc(gabc['hyf:pange-passio']).body : gabc['hyf:pange-passio'].slice(gabc['hyf:pange-passio'].indexOf('%%') + 2)};
      }
      if (g && g.kind === 'hy' && !g.gabc && gabc['hyf:' + g.file] && !g.whole) {
        var w = wholeHymn(la, g, gabc['hyf:' + g.file]);
        if (w) g = {s: g.s, e: w, kind: 'hy', file: g.file, mode: g.mode, tp: g.tp, gabc: k.A.splitGabc ? k.A.splitGabc(gabc['hyf:' + g.file]).body : gabc['hyf:' + g.file].slice(gabc['hyf:' + g.file].indexOf('%%') + 2), whole: true};
      }
      if (g && (gabc[g.file] || g.gabc)) {
        var src = g.gabc || (k.A.splitGabc ? k.A.splitGabc(gabc[g.file]).body : gabc[g.file]);
        if (g.kind === 'an') src = antOnly(src, la.slice(g.s, Math.max(g.e, g.s + 1)).join(' '));
        if (window.OPChant && OPChant.prepare) src = OPChant.prepare(src, g.tp);
        k.gabc(src, {dropCap: g.kind !== 'rb' && g.kind !== 'ben'});
        if (g.kind === 'an' && book !== 'priest') { ps.tone = toneFor(g, gabc); ps.first = true; ps.lab = null; }
        if (g.roman) k.rubric('Roman melody (Antiphonale Romanum, 1912): the Dominican one is not yet transcribed here.', {left: true});
        if (paired) {
          var tr = en.slice(g.s, g.e).filter(function (x) { return x.trim(); }).map(function (x) { var s0 = split(x); return (s0.mk ? s0.mk + ' ' : '') + s0.t; }).join(g.kind === 'hy' ? ' / ' : ' ');   // a hymn's lines kept apart
          if (tr) k.U(k.el('p', {class: 'b-p b-otr', text: tr}));
        }
        i = g.e; continue;
      }
      var l = la[i], kind = kindOf(l);
      if (kind === 'gap') { i++; continue; }
      if (kind === 'label') { var lab = k.el('p', {class: 'b-hl c', text: plain(l) + (paired && kindOf(en[i]) === 'label' && plain(en[i]) !== plain(l) && plain(en[i]) !== plain(l).replace(/^Psalmus/, 'Psalm').replace(/^Canticum/, 'Canticle') ? ' · ' + plain(en[i]) : '')}); k.U(lab, {keep: true}); ps.lab = /^(Psalmus|Canticum)/.test(plain(l)) ? lab : null; i++; continue; }
      if (/^<r>Ant\.<\/r>/.test(l.trim())) ps.tone = null;      // an antiphon without its chant: its psalm stays read
      if (ps.tone && book !== 'priest' && isVerse(l)) { psalmVerse(k, l, paired ? en[i] : null, ps, book, paired); i++; continue; }
      if (kind === 'rub') { k.rubric(paired ? plain(en[i]) || plain(l) : plain(l), {left: book !== 'cong'}); i++; continue; }
      // a hymn without its notes: each stanza as one block of lines, not a line to a paragraph
      var vl = verseRun(la, i);
      if (vl > 2) {
        var lines = function (arr) { return arr.slice(i, i + vl).map(function (x) { return esc(plain(x)); }).join('<br>'); };
        if (paired) k.U(k.el('div', {class: 'b-pair o b-verse' + (k.TRANS === 'none' ? ' solo' : k.TRANS === 'below' ? ' below' : '')}, [
          k.el('p', {class: 'la', html: lines(la)}), k.TRANS !== 'none' ? k.el('p', {class: 'en', html: lines(en)}) : null]));
        else k.U(k.el('p', {class: 'b-p o b-verse', html: lines(la)}));
        i += vl; continue;
      }
      var a = split(l);
      if (paired) { var b = split(en[i]); k.pair(a.t, b.t, {mk: a.mk, mkEn: b.mk || a.mk, cls: 'o'}); }
      else if (cong) k.pair(a.t, '', {mk: a.mk, cls: 'o'});
      else k.para(a.t, {mark: a.mk, cls: book === 'priest' ? 'pr' : 'o'});
      i++;
    }
    if (flushEn) en.forEach(function (l) { var kd = kindOf(l); if (kd === 'text') { var s1 = split(l); k.U(k.el('p', {class: 'b-p b-otr'}, [k.mark(s1.mk), s1.t])); } });
  }

  window.OPBookOffice = {load: load};
})();
