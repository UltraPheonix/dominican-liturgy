/* The Hours of the Office in a printed booklet (js/booklet.js with office=1909|1954&oh=<before>|<after>; the Holy Week set,
   holyweek-set.html). Each Hour is read from the Office chosen (js/office.js OfficeOP.hour) and laid out with the booklet's own
   pieces: whatever the Office holds for the day is printed, so that a day still "in præparatione" prints as such and fills in
   by itself when its Office is published (Joseph, 5 Dec 2026).
   The choir: the Latin, its antiphons, hymns and responsories in their notes. The people: the same chants with the English
   under them, the rest in Latin and English. The priest: the hebdomadarian's Office, with every chant he and the choir sing (Joseph, 5 Dec 2026:
   "The priests booklet doesn't have all the chant it needs for the office"). The common tones (versicles, chapter, prayers,
   Benedicamus) come from js/tones.js, as on the Office page. */
(function () {
  'use strict';
  var SRC = [];   // the sources of the Hours printed, for the set's page of credits
  // och=0: the Hours in words only, without their notes (the booklet builder's Office booklet, "Text only"; 11 Dec 2026)
  var NOCH = /[?&]och=0\b/.test(location.search);

  function load(rite, day, oh, book) {
    var chant = !NOCH, names = [].concat(oh[0] || [], oh[1] || []);
    var got = {};
    // one Hour after another: the Office keeps one day in hand at a time
    var seq = names.reduce(function (p, h) {
      return p.then(function () { return OfficeOP.hour(day, h, {rite: rite, priest: book === 'priest', chant: chant, full: /[?&]rub=full(?:&|#|$)/.test(location.href)}); })
        .then(function (H) { got[h] = H; }, function (e) { got[h] = {err: e && e.message, hour: h}; });
    }, Promise.resolve());
    // the psalms in English (the set's choice, psl=en): the stresses of the English words, as the psalm-tone page loads them
    if (PSEN) seq = seq.then(function () {
      var add = function (src) { return new Promise(function (ok) { var sc = document.createElement('script'); sc.src = src; sc.onload = ok; sc.onerror = ok; document.head.appendChild(sc); }); };
      return (window.EN_STRESS ? Promise.resolve() : add('data/en_stress.js')).then(function () { return window.EN_STRESS_PS || /en_stress_ps/.test(Array.prototype.map.call(document.scripts, function (x) { return x.src; }).join(' ')) ? 0 : add('data/en_stress_ps.js'); })
        .then(function () { return window.OPEnglish ? 0 : add('js/entone.js'); });
    });
    return seq.then(function () {
      // the notes of every chant, read before the pages are built
      var files = {};
      var hymns = {};
      names.forEach(function (h) { (got[h].rows || []).forEach(function (r) { r.segs.forEach(function (g) { if (g.file) files[g.file] = 1; if (g.full) files[g.full] = 1; if (g.kind === 'hy' && g.file && !g.whole && !g.gabc) hymns[g.file] = 1; });
        if (PANGE.test(r.la.join('\n'))) hymns['pange-passio'] = 1; }); });
      var gabc = {};
      var get = function (url, key) {
        return fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); }).then(function (t) { gabc[key] = t; }, function () {});
      };
      // the hymns: every stanza in notes (Joseph, 5 Dec 2026: "Hymns should be completely set to music"), from the whole hymns
      // of the chant library (gabc/op-hyf-*, tools/hymns/build_full.py), where the Office sings only its first stanza from notes
      return Promise.all(Object.keys(files).map(function (f) { return OPChant.score(f, function (u) { return fetch(u).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); }); }).then(function (t) { gabc[f] = t; }, function () {}); })
        .concat(Object.keys(hymns).map(function (f) { return get('gabc/op-hyf-' + (f === 'pange-passio' ? '' : 'o') + f + '.gabc', 'hyf:' + f); }))).then(function () {
        names.forEach(function (h) { var H = got[h]; if (H && H.src && SRC.indexOf(H.src) < 0) SRC.push(H.src); });
        window.__bkOfficeSrc = SRC;
        var one = names.map(function (h) { return got[h]; }).filter(function (H) { return H && H.title; })[0] || {};   // the Office's own title, for a booklet of the Hours alone
        return {title: one.title || '', rank: one.rank || '', before: function (k) { if (draw(k, oh[0] || [], got, gabc, book)) k.section(book === 'priest' ? 'two' : 'one'); },   // (the Mass after it in its own columns)
        after: function (k) { draw(k, oh[1] || [], got, gabc, book); }};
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
    var body = l.replace(/\u2060/g, '').trim().replace(MARK, '').replace(/^<n>\d+:\d+[a-z]?<\/n>\s*/, '');
    return {mk: mk, t: plain(body)};
  }

  // A chant or a psalm printed in full once is given later by its first words and the page where it stands (Joseph,
  // 5 Dec 2026: "for elements that are reused you can just refer back to them using page numbers to shorten the booklets").
  // What is printed comes from the Office files each time; only its second and later printings in other Hours become a
  // reference. Across the days of the Holy Week set the pieces already printed are kept by the set (holyweek-set.html,
  // window.__hwsSeen); the page numbers are filled in once the pages are numbered (refs(), and js/hwset.js).
  var SEEN = (function () { try { if (window.parent !== window && window.parent.__hwsSeen) return window.parent.__hwsSeen; } catch (e) {} return {}; })();
  var HOUR = '';
  function hash(t) { var h = 5381; for (var i = 0; i < t.length; i++) h = ((h * 33) ^ t.charCodeAt(i)) >>> 0; return h.toString(36); }
  function incipit(ls) {
    var w = ls.map(function (x) { return split(x).t; }).join(' ').replace(/\s*[*†✠]\s*/g, ' ').replace(/^\s+/, '').split(/\s+/);
    return w.length > 7 ? w.slice(0, 7).join(' ').replace(/[,;:.]$/, '') + '…' : w.join(' ');
  }
  // true where the piece was printed in an earlier Hour: the reference is printed in its place
  function reused(k, key, ls, min) {
    if (key.length < min) return false;
    var h = hash(key), at = SEEN[h];
    if (!at) { SEEN[h] = HOUR; k.U(k.el('div', {class: 'b-oanchor', 'data-osrc': h}), {keep: true}); return false; }
    if (at === HOUR) return false;
    k.U(k.el('p', {class: 'b-oref'}, [k.el('span', {class: 'b-oinc', text: incipit(ls)}), k.el('span', {class: 'lead'}), k.el('span', {class: 'b-pref', 'data-oref': h, text: 'p.'})]));
    return true;
  }
  // the page numbers of the references, once the pages are numbered: num(page) gives a page's number
  function refs(root, num) {
    var first = {};
    Array.prototype.forEach.call(root.querySelectorAll('.b-oanchor'), function (a) { var h = a.getAttribute('data-osrc'); if (!first[h]) first[h] = a.closest('.b-page'); });
    Array.prototype.forEach.call(root.querySelectorAll('.b-pref[data-oref]'), function (s) {
      var pg = first[s.getAttribute('data-oref')], n = pg && num(pg);
      s.textContent = n ? 'p. ' + n : '';
    });
  }

  function draw(k, hours, got, gabc, book) {
    if (!hours.length) return false;
    style();
    // the priest's chant at the size of the rest of his Missal (js/booklet.js: 14, glyph 1/19): the sizes of the notes' words are
    // set by one stylesheet for the whole page, so one book keeps one size
    if (book === 'priest') { var k0 = k; k = Object.assign({}, k0, {gabc: function (src, o) { o = Object.assign({}, o || {}); o.size = 14; o.glyph = 1 / 19; return k0.gabc(src, o); }}); }
    k.section('one');
    var first = true;
    hours.forEach(function (h) {
      var H = got[h];
      if (!H || H.err) { k.rubric('This Hour could not be read' + (H && H.err ? ' (' + H.err + ')' : '') + '.'); return; }
      // each of the greater Hours on a new page; the little Hours run on after the one before
      if (!first && /^(Matutinum|Laudes|Vespera|Completorium)$/.test(h)) k.U(k.el('div'), {brk: 'page'});
      first = false;
      HOUR = book + ':' + H.la + ':' + (H.title || '');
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
      '.b-oanchor{height:0;margin:0}.b-oref{display:flex;align-items:baseline;gap:5pt;margin:1pt 0 5pt;font-size:10.5pt}.b-oref .b-oinc{font-style:italic}.b-oref .lead{flex:1;border-bottom:1px dotted #b9b2a5;min-width:12pt}.b-pref{color:#9c1b26;white-space:nowrap}' +
      '.b-rin{color:#9c1b26;font-style:italic;font-weight:normal}.b-verse,.b-pair.b-verse p{text-align:left!important;padding-top:5pt}.b-tone{font-style:italic;font-weight:normal;letter-spacing:0;text-transform:none}.b-pt b{font-weight:600}.b-pt i{font-style:italic}';
    document.head.appendChild(st);
  }

  // psalms in their tone (Joseph, 5 Dec 2026: "Make sure the chant tones are in there for the psalms, use the psalm tool
  // which we have"): the tone and ending of the antiphon before them (js/psalm.js, as js/office.js drawPsalms and
  // psalms.html); the first verse in notes, the others pointed for the tone (accents bold, preparatory syllables italic)
  function isVerse(l) { return /^\s*\u2060/.test(l) || /^(?:Glória Patri|Sicut erat|Glory be|As it was)[^\n]* \* /.test(l.trim()) || /^<n>\d+:\d+[a-z]?<\/n>/.test(l.trim()) || /^<r>[℣℟]\.<\/r>\s*(Glória Patri|Sicut erat|Glory be|As it was)/.test(l.trim()); }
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
    return P.toneOf(mode, g.diff || P.chooseDiff(mode, gabc[g.full] || gabc[g.file] || g.gabc || ''));
  }
  // every verse in notes where the reader chose it in the set's settings (holyweek-set.html: psn=all)
  var ALLN = /[?&]psn=all\b/.test(location.search);
  // the psalms, and the lessons of Matins, in English where the reader chose it (holyweek-set.html: psl=en, rdl=en): the
  // Douay-Rheims lines the Office gives beside the Latin, the psalms on the same Dominican tones by the English stresses
  // (js/psalm.js pointVerse en, as on the psalm-tone page)
  var PSEN = /[?&]psl=en\b/.test(location.search), RDEN = /[?&]rdl=en\b/.test(location.search);
  function psalmVerse(k, l, enLine, ps, book, paired) {
    var P = window.OPPsalm, T = ps.tone, cant = ps.cant, first = ps.first;
    var eng = PSEN && enLine != null && isVerse(enLine) && !!window.OPEnglish;
    if (eng) { l = enLine; enLine = null; }
    var t = plain(l.trim().replace(/^<n>[^<]*<\/n>\s*/, '').replace(/^<r>[℣℟]\.<\/r>\s*/, ''));
    var heb = '';   // Psalm 118's Hebrew letter: a heading above the notes, not a sung word
    if (first || ALLN) t = t.replace(/^\((Aleph|Beth|Ghimel|Gimel|Daleth|He|Vau|Zain|Heth|Teth|Jod|Caph|Lamed|Mem|Nun|Samech|Ain|Phe|Sade|Coph|Res|Sin|Tau)\)\s*/, function (x, n) { heb = n; return ''; });
    // the English Sicut erat as the psalm-tone page divides it (js/psalmtool.js GLORIA_EN), its mediation after "ever shall be"
    if (eng && /^As it was in the beginning/.test(t)) t = 'As it was in the beginning, is now, and ever shall be, * world without end. Amen.';
    var pv = P.pointVerse(eng ? t : k.J ? k.J(t) : t, T, {inton: first || cant, solemn: cant, en: eng});
    if (first && ps.go && !eng) pv = P.goesOn(pv, ps.go);
    var en = paired && enLine != null ? split(enLine).t : '';
    if (eng) paired = false;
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
    var enOk = !same && en.length === la.length;   // the English, line for line
    var lesson = RDEN && enOk && /^Lectio\b/.test(r.head || '');
    var at = {};
    r.segs.forEach(function (g) { at[g.s] = g; });
    var i = 0;
    var flushEn = !paired && cong && !same && en.length ? [] : null;   // the English of a cell whose lines do not match, given after it
    while (i < la.length) {
      var g = at[i];
      // Pange, lingua, gloriósi Prœlium certáminis (Passiontide, at Matins), which has no melody of its own on the site: sung
      // to that of Lustris sex, the same hymn continued at Lauds (Joseph, 5 Dec 2026: "Yes"), gabc/op-hyf-pange-passio.gabc
      if (!g && gabc['hyf:pange-passio'] && PANGE.test(la[i] + '\n' + (la[i + 1] || ''))) {
        var pe = wholeHymn(la, {s: i, e: i}, gabc['hyf:pange-passio']);
        if (pe) g = {s: i, e: pe, kind: 'hy', file: 'pange-passio', mode: '3', tp: false, whole: true,
          gabc: k.A.splitGabc ? k.A.splitGabc(gabc['hyf:pange-passio']).body : gabc['hyf:pange-passio'].slice(gabc['hyf:pange-passio'].indexOf('%%') + 2)};
      }
      if (g && g.kind === 'hy' && !g.gabc && gabc['hyf:' + g.file] && !g.whole) {
        var w = wholeHymn(la, g, gabc['hyf:' + g.file]);
        if (w) g = {s: g.s, e: w, kind: 'hy', file: g.file, mode: g.mode, tp: g.tp, gabc: k.A.splitGabc ? k.A.splitGabc(gabc['hyf:' + g.file]).body : gabc['hyf:' + g.file].slice(gabc['hyf:' + g.file].indexOf('%%') + 2), whole: true};
      }
      if (g && !NOCH && (gabc[g.file] || g.gabc)) {
        var src = g.gabc || (k.A.splitGabc ? k.A.splitGabc(gabc[g.file]).body : gabc[g.file]);
        if (g.words && window.OPPsalm && !(g.whole && OPChant.same(src, g.words))) {      // the strophes of the day, to the day's tune
          var hs = OPChant.hymn(src, g.words, g.own, g.noAmen);
          if (!hs && g.ends && !(g.whole && OPChant.same(src, g.words, true))) {      // a strophe whose syllables do not fit the notes stays in letters, with those after it; never the words of another hymn
            for (var fit = 0; fit < g.words.length && OPChant.hymn(src, g.words.slice(0, fit + 1), g.own, true); ) fit++;
            if (!fit) { at[i] = null; continue; }
            hs = OPChant.hymn(src, g.words.slice(0, fit), g.own, true); g.e = g.ends[fit - 1]; g.amen = false;
          }
          src = hs || src;
        }
        if (g.kind === 'an') src = antOnly(src, la.slice(g.s, Math.max(g.e, g.s + 1)).join(' '));
        if (window.OPChant && OPChant.prepare) src = OPChant.prepare(src, g.tp);
        if (g.kind === 'an') { ps.tone = toneFor(g, gabc); ps.first = true; ps.lab = null; ps.go = ''; }
        if (g.amen && OPChant.amen && !OPChant.amen(src)) g.e--;      // the score has no Amen: it stays in letters
        if (reused(k, 'c:' + book + ':' + src, la.slice(g.s, Math.max(g.e, g.s + 1)), 350)) { i = g.e; continue; }
        k.gabc(src, {dropCap: g.kind !== 'rb' && g.kind !== 'ben' && g.kind !== 'ln', mel: g.kind !== 'ben' && g.kind !== 'ln'});
        if (g.roman) k.rubric('Roman melody (Antiphonale Romanum, 1912): the Dominican one is not yet transcribed here.', {left: true});
        if (paired) {
          var tr = en.slice(g.s, g.e).filter(function (x) { return x.trim(); }).map(function (x) { var s0 = split(x); return (s0.mk ? s0.mk + ' ' : '') + s0.t; }).join(g.kind === 'hy' ? ' / ' : ' ');   // a hymn's lines kept apart
          if (tr) k.U(k.el('p', {class: 'b-p b-otr', text: tr}));
        }
        i = g.e; continue;
      }
      var l = la[i], kind = kindOf(l);
      ps.go = (/^<n>The psalm goes on from the antiphon, at “([^”]+)”/.exec(l) || ['', ps.go || ''])[1];      // js/office.js begin(): Cæremoniale 1869, n. 895
      if (kind === 'gap') { i++; continue; }
      if (kind === 'label' && /^(Psalmus|Canticum)/.test(plain(l))) {
        var pj = i + 1;
        while (pj < la.length && (kindOf(la[pj]) === 'gap' || isVerse(la[pj]))) pj++;
        var vs = la.slice(i + 1, pj).filter(function (x) { return x.trim(); });
        if (vs.length >= 5) {
          var key = 'p:' + book + (PSEN ? 'E' : '') + ':' + (ps.tone ? ps.tone.name + (ps.tone.diff || '') + (ps.first ? 'f' + (ps.go || '') : '') + (ps.cant ? 's' : '') : '') + (ALLN ? 'n' : '') + ':' + la.slice(i, pj).join('\n');
          if (reused(k, key, PSEN && enOk ? en.slice(i + 1, pj).filter(function (x) { return x.trim(); }) : vs, 0)) { k.U(k.el('p', {class: 'b-hl c', text: PSEN && enOk && kindOf(en[i]) === 'label' ? plain(en[i]) : plain(l)}), {keep: true}); ps.first = false; i = pj; continue; }
        }
      }
      if (kind === 'label') { var lab = k.el('p', {class: 'b-hl c', text: PSEN && enOk && /^(Psalmus|Canticum)/.test(plain(l)) && kindOf(en[i]) === 'label' ? plain(en[i]) : plain(l) + (paired && kindOf(en[i]) === 'label' && plain(en[i]) !== plain(l) && plain(en[i]) !== plain(l).replace(/^Psalmus/, 'Psalm').replace(/^Canticum/, 'Canticle') ? ' · ' + plain(en[i]) : '')}); k.U(lab, {keep: true}); ps.lab = /^(Psalmus|Canticum)/.test(plain(l)) ? lab : null; i++; continue; }
      if (/^<r>Ant\.<\/r>/.test(l.trim())) ps.tone = null;      // an antiphon without its chant: its psalm stays read
      if (ps.tone && isVerse(l)) { psalmVerse(k, l, paired || (PSEN && enOk) ? en[i] : null, ps, book, paired); i++; continue; }
      // a psalm read, not sung, and a lesson, in English where chosen
      if (enOk && ((PSEN && isVerse(l) && isVerse(en[i])) || (lesson && kindOf(l) === 'text' && !split(l).mk && plain(en[i])))) { var se = split(en[i]); k.para(se.t, {mark: se.mk, cls: 'o', en: true}); i++; continue; }
      // the rubric in English unless Latin is chosen (Settings: Rubrics in the booklets), where the English is there
      if (kind === 'rub') { var rla = false; try { rla = localStorage.getItem('rubLang') === 'la'; } catch (e) {} k.rubric(paired ? plain(en[i]) || plain(l) : !rla && enOk && plain(en[i] || '') ? plain(en[i]) : plain(l), {left: book !== 'cong', whole: true}); i++; continue; }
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

  window.OPBookOffice = {load: load, refs: refs};
})();
