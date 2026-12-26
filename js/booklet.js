/* Booklets for any day: Choir Book, Priest's Missal, Congregation Booklet (A4, printed from the browser).
   booklet.html?b=choir|priest|cong#<the Mass page's hash>
   Everything is laid out here into explicit A4 pages, so that page numbers (contents, footers) are known. */
(function () {
  'use strict';
  var MM = 96 / 25.4;
  var params = new URLSearchParams(location.search);
  // booklet.html with no ?b= is the builder (js/bbuilder.js: Joseph, 3 Dec 2026, "the Booklets tab opens a builder page");
  // ?b=… lays out one booklet. Options from the builder: embed=1 (its live preview), print=1 (print when ready),
  // tr=facing|below|none (the people's English), paper=a4|letter, skip=<ids> (the day's special rites left out)
  var BUILDER = !params.get('b');
  var EMBED = params.get('embed') === '1', AUTOPRINT = params.get('print') === '1';
  // in a frame, a new day or Mass is only a new #hash, which the browser does not reload: build afresh (propers.html, the builder)
  if (EMBED) window.addEventListener('hashchange', function () { location.reload(); });
  // chk=1: the builder's hidden frame that lays out the other booklets only to count their pages and see that every page
  // fits (js/bbuilder.js checkNext). Nobody sees it, so its pictures are not downloaded: each keeps its address in
  // data-src, and its place on the page is held by its frame's proportions (CSS, PD_DIMS), so the pages break the same.
  var CHECK = EMBED && params.get('chk') === '1';
  // the address this booklet was opened at, before js/app.js rewrites it: told to the builder with every message, so that
  // a message from a booklet the frame has already left is known and set aside (js/bbuilder.js)
  var HREF = location.href;
  var TRANS = {facing: 'facing', below: 'below', none: 'none'}[params.get('tr')] || 'facing';
  var PAPER = params.get('paper') === 'letter' ? 'letter' : 'a4';
  var SKIP = (params.get('skip') || '').split(',').filter(Boolean);
  // ord=none: the propers only, without the Ordinary (Kyrie … Ite and the fixed Order of Mass); bind=: how the booklet is
  // printed and bound (Joseph, 9 Dec 2026: "an option to not include the ordinary … fold them or staple them or spiral them")
  //   sheets: one page to a side (staple in the corner) · side: single-sided, a binding margin on the left (staple at the side
  //   or spiral) · side2: double-sided, the margin mirrored · fold: double-sided booklet folded in half, two pages to a side of
  //   the paper (A4 → A5, Letter → half-Letter, pages reduced) · foldbig: the same at full size on A3 / Tabloid
  var NOORD = params.get('ord') === 'none';
  var BIND = {side: 'side', side2: 'side2', fold: 'fold', foldbig: 'foldbig'}[params.get('bind')] || 'sheets';
  // the Holy Week set (holyweek-set.html, js/hwset.js; Joseph, 5 Dec 2026): set=1 lays out a day without its own cover and
  // credits, for the set to gather; office=1909|1954 with oh=<Hours before the Mass>|<Hours after> adds the Hours of that
  // Office around the Mass (js/bkoffice.js)
  var SET = params.get('set') === '1', OFFICE = {'1909': '1909', '1954': '1954'}[params.get('office')] || null;
  var OH = (params.get('oh') || '').split('|').map(function (x) { return x.split(',').filter(Boolean); });
  // the Office alone (Joseph, 11 Dec 2026: "an office booklet feature"): mass=0 with office= and oh= prints only the Hours
  // chosen, with a cover of their own (the booklet builder's Office booklet)
  var ONLYOFF = params.get('mass') === '0' && !!OFFICE;
  // the layout (Joseph, 11 Dec 2026, of four drawn: "Choir book"): big notes and big type in one column, for singing from a
  // stall or a lectern, the Hour or part named at the head of each page with its number; lay=compact keeps the smaller
  // two-column pages of before (fewer pages)
  // lay=brev, the Breviary (Joseph, 11 Dec 2026: "Add the option for both"): a pocket book of A5 pages (half-Letter on Letter),
  // one column, red rules and running heads, the size of a real breviary
  // b=sheet, the Propers Sheet (Joseph, 11 Dec 2026, after extraordinaryform.org's sheets): the day's Proper alone on small
  // pages to fold, in English (sl=both: the Latin beside it), in a plain sans-serif, no cover and no Ordinary
  var SHEET = /^(sheet|propers)$/.test(params.get('b') || ''), SL = params.get('sl') === 'both' ? 'both' : 'en';
  var LAY = SET || SHEET ? 'compact' : ({compact: 'compact', brev: 'brev'}[params.get('lay')] || 'big');   // (the Holy Week set keeps its pages: js/hwset.js numbers them itself)
  // the Propers Sheet is laid out on half pages, to fold; pg=full: on whole pages of the paper, to print one to a side
  var FULLPG = SHEET && params.get('pg') === 'full';
  var BIG = LAY !== 'compact', BREV = LAY === 'brev' || (SHEET && !FULLPG), CS = LAY === 'big' ? 1.24 : BREV ? .86 : 1;
  if (document.body) { document.body.classList.add(SHEET ? 'bk-sheet' : 'lay-' + LAY, BIG ? 'lay-onecol' : 'lay-twocol'); if (SHEET && SL === 'both') document.body.classList.add('sl-both'); }
  var HNAME = {Matutinum: 'Matins', Laudes: 'Lauds', Prima: 'Prime', Tertia: 'Terce', Sexta: 'Sext', Nona: 'None', Vespera: 'Vespers', Completorium: 'Compline'};
  var HLA = {Matutinum: 'Ad Matutinum', Laudes: 'Ad Laudes', Prima: 'Ad Primam', Tertia: 'Ad Tertiam', Sexta: 'Ad Sextam', Nona: 'Ad Nonam', Vespera: 'Ad Vesperas', Completorium: 'Ad Completorium'};
  var OHALL = [].concat(OH[0] || [], OH[1] || []);
  // the text block stays 168 mm wide on both papers (the chant is laid out the same); Letter is shorter (279.4 mm)
  var G = BREV ? (PAPER === 'letter' ? {pageW: 139.7 * MM, pageH: 215.9 * MM, top: 17 * MM, bot: 15 * MM, side: 13 * MM, gap: 5 * MM}
      : {pageW: 148 * MM, pageH: 210 * MM, top: 17 * MM, bot: 15 * MM, side: 14 * MM, gap: 5 * MM})
    : PAPER === 'letter' ? {pageW: 215.9 * MM, pageH: 279.4 * MM, top: 19 * MM, bot: 24 * MM, side: 23.95 * MM, gap: 7 * MM}
    : {pageW: 210 * MM, pageH: 297 * MM, top: 19 * MM, bot: 24 * MM, side: 21 * MM, gap: 7 * MM};
  G.bodyW = G.pageW - 2 * G.side; G.bodyH = G.pageH - G.top - G.bot; G.colW = (G.bodyW - G.gap) / 2;
  var CANON = PAPER === 'letter' ? {w: 112 * MM, h: 186 * MM} : {w: 120 * MM, h: 201 * MM};
  var GOLD = '#BD9E5E', DEEP = '#8A7140', RED = '#9c1b26';   // RED: the site's rubric red (style.css --rubric), for the priest's book
  // the design of the booklets (Joseph, 3 Dec 2026: four options to choose from): ?style= or the builder's choice (bkStyle)
  var STYLES = ['classic', 'fiesole', 'woodcut', 'choirbook', 'disegno'];
  var STYLE = (function () { var v = params.get('style'); if (!v) try { v = localStorage.getItem('bkStyle'); } catch (e) {} return STYLES.indexOf(v) >= 0 ? v : 'disegno'; })();   // Disegno: Joseph's choice, 3 Dec 2026
  // the cover of each booklet in each design: public-domain works (Art Institute of Chicago, CC0; art/pd/CREDITS.md)
  var COVER = {
    classic: {choir: ['leaf_dominic', 'sq'], read: ['st_paul_arch', 'arch'], priest: ['init_g_dominic', 'sq'], cong: ['tiepolo_arch', 'arch']},
    fiesole: {choir: ['pd/aic16231', 'tall'], read: ['pd/aic16434', 'arch'], priest: ['pd/aic25770', 'arch'], cong: ['pd/aic184371', 'arch']},
    woodcut: {choir: ['pd/aic105719', 'tall'], read: ['pd/aic3675', 'tall'], priest: ['pd/aic11056', 'tall'], cong: ['pd/aic14448', 'tall']},
    choirbook: {choir: ['pd/aic45517', 'tall'], read: ['pd/aic71543', 'sq'], priest: ['pd/aic14691', 'sq'], cong: ['pd/aic95393', 'sq']},
    disegno: {choir: ['pd/aic6993', 'tall'], read: ['pd/aic81782', 'wide'], priest: ['pd/aic55565', 'tall'], cong: ['pd/aic7076', 'tall']}
  };
  function coverArt(book) {
    var c = (COVER[STYLE] || COVER.classic)[book];
    if (STYLE === 'disegno') { var pl = plate(c[0], 'cover ' + c[1]); return pl; }
    return el('div', {class: 'b-art cover ' + c[1]}, [el('div', {class: 'frame'}, [el('img', {src: 'art/' + c[0] + '.jpg', alt: ''})])]);
  }
  if (document.body) document.body.classList.add('bks-' + STYLE);
  if (CHECK && document.body) document.body.classList.add('b-chk');
  // the Canon: inside the illuminated border (ornamented), or laid out like the rest of the book (Joseph, 3 Dec 2026:
  // "it can be integrated into the book like the others with an option to ornament it"). ?canon=orn|plain or bkCanon.
  // the priest's rubrics, basic or full (?rub= or bkRub; full unless basic is chosen): full gives each paragraph of the
  // Modus et Ritus dicendi Missam (Missale O.P. 1939) where the Mass first reaches it, as the plain Canon does
  var RUBFULL = (function () { var v = params.get('rub'); if (!v) try { v = localStorage.getItem('bkRub'); } catch (e) {} return v !== 'basic'; })();
  // basic rubrics in every book, asked for by name (?rub=basic, the Holy Week set): each long direction given by its first
  // sentence, and by its last as well when that one leads into what follows (it ends in a colon); the rest marked by …
  var RUBSHORT = params.get('rub') === 'basic';
  function rubShort(t) {
    if (t.split(/\s+/).length <= 30) return t;
    var parts = [], last = 0, re = /([.;])\s+(?=[A-ZÁÉÍÓÚÆŒ])/g, m;
    while ((m = re.exec(t))) {
      var before = t.slice(last, m.index), word = (/(\S+)$/.exec(before) || ['', ''])[1];
      if (m[1] === '.' && (word.length <= 3 || /\./.test(word))) continue;   // pp. n. O.P. St.: not the end of a sentence
      parts.push(t.slice(last, m.index + 1)); last = re.lastIndex;
    }
    parts.push(t.slice(last));
    if (parts.length < 2) return t;
    var end = parts[parts.length - 1].trim();
    return parts[0].trim() + (/:$/.test(end) ? ' … ' + end : ' …');
  }
  var CANON_ORN = BREV ? false : (function () { var v = params.get('canon'); if (!v) try { v = localStorage.getItem('bkCanon'); } catch (e) {} return v === 'orn' ? true : v === 'plain' ? false : STYLE !== 'disegno'; })();
  // the plain Canon is laid in the priest's two columns like the rest of his book (Joseph, 3 Dec 2026: "the canon can have
  // two columbs when non ordimented"); the illuminated one keeps its single column inside the border
  if (!CANON_ORN) CANON = {w: G.colW, h: G.bodyH, cols: 2};
  // the proportions of each picture, so that a page is measured with the picture's true height before it has loaded
  var PD_DIMS = {"aic184371":[843,1175],"aic7076":[843,1096],"aic81782":[843,538],"aic3675":[843,1265],"aic95393":[843,878],"aic14691":[843,1108],"aic71543":[843,909],"aic11056":[843,1224],"aic45517":[843,1171],"aic45507":[843,1202],"aic14448":[843,1312],"aic25770":[843,1198],"aic3852":[843,1238],"aic19559":[843,1154],"aic105719":[843,1207],"aic45447":[843,1160],"aic16231":[843,1646],"aic6993":[843,1240],"aic81258":[549,768],"aic55565":[843,1366],"aic16434":[843,1586],"aic68":[843,1255],"aic4214":[843,1136]};
  function plate(file, cls) {
    var k = file.replace(/^pd\//, ''), dm = PD_DIMS[k];
    var fr = el('div', {class: 'frame'}, [el('img', {src: 'art/' + file + '.jpg', alt: ''})]);
    if (dm) fr.style.aspectRatio = dm[0] + ' / ' + dm[1];
    return el('div', {class: 'b-art plate' + (cls ? ' ' + cls : '')}, [fr]);
  }
  if (STYLE === 'disegno') { GOLD = '#1c1c1c'; DEEP = '#6b645a'; }
  var LINES = STYLE === 'disegno' ? '#a8a296' : null;   // the staff lines: a quiet grey in Disegno
  var BOOK = {choir: 'choir', priest: 'priest', cong: 'cong', congregation: 'cong', people: 'cong', missal: 'priest', read: 'read', readings: 'read', sheet: 'sheet', propers: 'sheet'}[params.get('b') || 'choir'] || 'choir';
  var BOOK_NAME = {choir: 'Choir Book', priest: 'Priest’s Missal', cong: 'People’s Booklet', read: 'Readings', sheet: 'Propers Sheet'}[BOOK];
  if (OFFICE && params.get('mass') === '0') BOOK_NAME = 'Office Booklet';   // (the Office booklet, whichever book it is set in)
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];

  function el(tag, a, kids) {
    var n = document.createElement(tag);
    if (a) Object.keys(a).forEach(function (k) {
      if (a[k] == null || a[k] === false) return;
      if (k === 'text') n.textContent = a[k]; else if (k === 'html') n.innerHTML = a[k]; else n.setAttribute(CHECK && k === 'src' && tag === 'img' ? 'data-src' : k, a[k]);
    });
    (kids || []).forEach(function (c) { if (c == null) return; n.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return n;
  }

  // ------------------------------------------------------------------ units
  // A unit is one block that is never split: a heading, a picture, a paragraph, one line of chant.
  // keep: stays on the same page/column as the unit after it.
  var A, D, S, M, R, ORD, units = [], pending = [];
  function U(node, o) { o = o || {}; var u = {n: node, keep: !!o.keep, tight: !!o.tight, brk: o.brk || '', sect: o.sect === 'two' && BIG ? 'one' : o.sect || null, toc: o.toc || null, id: 'u' + units.length}; units.push(u); return u; }
  function section(kind) { U(el('div'), {brk: 'section', sect: kind}); }

  function diamond() { return el('div', {class: 'b-dia'}, [el('span')]); }
  function heading(title, sub, o) {
    o = o || {};
    var n = el('div', {class: 'b-head'}, [el('div', {class: 'b-title', text: title}), sub ? el('div', {class: 'b-sub', text: sub}) : null, diamond()]);
    return U(n, {keep: true, toc: o.toc || null});
  }
  function rubric(t, o) { if (RUBSHORT && !(o && o.whole)) t = rubShort(t); var u = U(el('p', {class: 'b-rub' + (o && o.left ? ' left' : ''), text: t}), {keep: !(o && o.nokeep)}); if (o && o.nokeep) u.after = true; return u; }
  function posture(t) { return U(el('p', {class: 'b-post', text: t}), {keep: true}); }
  // the pictures inside the booklets, in the Disegno design: prints and drawings of the masters (art/pd/CREDITS.md)
  var ART_D = {init_prophet: 'pd/aic4214', sano_virgin_arch: 'pd/aic45447', tiepolo_arch: 'pd/aic81258', last_supper_arch: 'pd/aic81782',
    init_last_supper: 'pd/aic81782', crucifixion_arch: 'pd/aic11056', st_john_arch: 'pd/aic68', init_g_dominic: 'pd/aic3852', init_a_angel: 'pd/aic81258'};
  function art(file, o) {
    o = o || {};
    if (STYLE === 'disegno' && ART_D[file]) { var n0 = plate(ART_D[file], o.size); if (o.caption) n0.appendChild(el('div', {class: 'b-cap', text: o.caption})); var u0 = U(n0, {keep: true}); u0.art = true; return u0; }
    var arch = /_arch/.test(file);
    var n = el('div', {class: 'b-art ' + (arch ? 'arch' : 'sq') + (o.size ? ' ' + o.size : '')}, [el('div', {class: 'frame'}, [el('img', {src: 'art/' + file + '.jpg', alt: ''})])]);
    if (o.caption) n.appendChild(el('div', {class: 'b-cap', text: o.caption}));
    var ua = U(n, {keep: true}); ua.art = true; return ua;
  }

  // text paragraphs: long ones are cut at sentences so that they can run on to the next column
  function sentences(t) { return t.match(/[^.:;!?]+[.:;!?]+[»”’)]*\s*|[^.:;!?]+$/g) || [t]; }
  function chunks(t, max) {
    if (t.length <= max) return [t];
    var ss = sentences(t), out = [], cur = '';
    ss.forEach(function (s) { if (cur && (cur + s).length > max) { out.push(cur.trim()); cur = ''; } cur += s; });
    if (cur.trim()) out.push(cur.trim());
    return out;
  }
  function mark(w) { return w ? el('span', {class: 'b-mk', text: w + ' '}) : null; }
  function para(t, o) {
    o = o || {};
    t = o.en ? String(t || '') : J(t);   // (English keeps its own spelling)
    chunks(t, o.max || 420).forEach(function (c, i) {
      U(el('p', {class: 'b-p' + (o.cls ? ' ' + o.cls : '') + (i ? ' cont' : '')}, [i ? null : mark(o.mark), c]), {keep: o.keep && i === 0});
    });
  }
  // Latin | English side by side (congregation booklet)
  // the builder's choice (tr=): facing (two columns), below (the English under the Latin), none (Latin only)
  function pair(la, en, o) {
    o = o || {};
    la = J(la); en = en || '';
    var solo = TRANS === 'none' || !en.trim(), below = TRANS === 'below';
    var n = Math.max(1, Math.ceil((solo ? la.length * 0.55 : below ? (la.length + en.length) * 0.55 : Math.max(la.length, en.length * 0.9)) / (o.size || 380)));
    var a = splitN(la, n), b = splitN(en, n);
    // facing columns: a part whose English runs much longer or shorter than its Latin (the translation moves a clause across
    // the cut) is joined to the next part, so the shorter column is not left with a blank under it
    if (!solo && !below && n > 1) {
      var join = function (t, x, y) { return x + (t.indexOf(x + '\n') >= 0 || t.indexOf(x.trim() + '\n') >= 0 ? '\n' : ' ') + y; };   // as the text had it
      var lop = function (x, y) { var l = (x || '').length, e = (y || '').length * 0.9; return Math.abs(l - e) / Math.max(l, e, 1); };
      for (var j = 0; j < a.length - 1; j++) {
        if (lop(a[j], b[j]) > (o.lop || 0.25) && Math.max((a[j] + a[j + 1]).length, (b[j] + b[j + 1]).length * 0.9) <= (o.size ? o.size * 2.4 : 900)) {
          a.splice(j, 2, join(la, a[j], a[j + 1])); b.splice(j, 2, join(en, b[j], b[j + 1])); j--;
        }
      }
      n = a.length;
    }
    for (var i = 0; i < n; i++) {
      U(el('div', {class: 'b-pair' + (solo ? ' solo' : below ? ' below' : '') + (i ? ' cont' : '') + (o.cls ? ' ' + o.cls : '')}, [
        el('p', {class: 'la'}, [i ? null : mark(o.mk), a[i] || '']),
        solo ? null : el('p', {class: 'en'}, [i ? null : mark(o.mkEn || o.mk), b[i] || ''])]), {keep: o.keep && i === 0});
    }
  }
  // the Missal's spelling: consonantal i as j (Jesu, ejus, adjuvándo)
  // English text, without the Latin spelling of J()
  function paraEn(t, o) {
    o = o || {};
    chunks(String(t || ''), o.max || 420).forEach(function (c, i) {
      U(el('p', {class: 'b-p' + (o.cls ? ' ' + o.cls : '') + (i ? ' cont' : '')}, [c]), {keep: o.keep && i === 0});
    });
  }
  // the readings in English: the Holy Week set's choice (rdl=en|la), else the reader's own on the Mass page
  // the rubrics in English unless the reader chose Latin (Settings, rubLang; ?rubl=la|en for the Holy Week set)
  function rubLa() { var m = /[?&]rubl=(en|la)\b/.exec(location.search); if (m) return m[1] === 'la'; try { return localStorage.getItem('rubLang') === 'la'; } catch (e) { return false; } }
  function rubOf(b) { return hwPlain(rubLa() ? (b.la || b.en) : (b.en || b.la)); }
  function readEnOn() { var m = /[?&]rdl=(en|la)\b/.exec(location.search); if (m) return m[1] === 'en'; return SET ? false : !!(A.readEn && A.readEn()); }
  function J(t) {
    return String(t || '').replace(/\b([Ii])(?=[aeouáéóúæ])/g, function (m, c) { return c === 'I' ? 'J' : 'j'; })
      .replace(/([Qq]?)([aeouáéóúæ])i(?=[aeouáéóú])/g, function (m, q, v) { return q && /[uú]/.test(v) ? m : q + v + 'j'; }).replace(/\b(ad|con|in|sub|ab|ob)i(?=[uú])/gi, '$1j')   // (not after qu: quia, quiétam)
      .replace(/allelúja/g, 'allelúia').replace(/Allelúja/g, 'Allelúia');
  }
  function splitN(t, n) {
    if (n <= 1) return [t];
    var ss = sentences(t), total = t.length, out = [], cur = '', k = 1;
    ss.forEach(function (s) { cur += s; if (k < n && (t.indexOf(cur) >= 0) && out.join('').length + cur.length >= total * k / n) { out.push(cur.trim()); cur = ''; k++; } });
    out.push(cur.trim());
    while (out.length < n) out.push('');
    return out;
  }

  // ------------------------------------------------------------------ chant
  function chantCtx(o) {
    var w = o.width;
    return {font: "'EB Garamond', serif", size: (o.size || 17) * CS, dropSize: (o.drop || 50) * CS, dropFont: "'EB Garamond', serif", dropColor: GOLD,
      rubric: BOOK === 'priest' || STYLE === 'disegno' ? RED : GOLD, lines: LINES || GOLD, glyph: o.glyph, width: w, noAnno: true, noDrop: !!o.noDrop, mel: o.mel};
  }
  // placeholder unit; the lines become units of their own after drawing
  function chant(id, o) {
    o = o || {};
    var box = el('div', {class: 'b-chant'});
    var u = U(box, {keep: false});
    u.chant = true;
    var w = o.width || colWidth();
    pending.push(A.loadGabc(id).then(function (t) {
      var g = A.splitGabc(t), body = g.body;
      if (o.fix) body = o.fix(body);
      if (o.part === 'in' && A.fullIntroit) body = A.fullIntroit(body, g.header, A.state && A.state().key);
      return A.renderInto(box, body, g.header, o.part || null, chantCtx({width: w, size: o.size, glyph: o.glyph, drop: o.drop, noDrop: o.noDrop})).then(function () {
        if (o.initial) initialImage(box, o.initial);
      });
    }).catch(function (e) { box.appendChild(el('p', {class: 'b-err', text: 'Chant ' + id + ' could not be drawn: ' + e.message})); }));
    return u;
  }
  function gabcInline(gabc, o) {
    o = o || {};
    var box = el('div', {class: 'b-chant'}), u = U(box); u.chant = true;
    var w = o.width || colWidth();
    pending.push(A.renderInto(box, gabc, {}, null, chantCtx({width: w, size: o.size, glyph: o.glyph, noDrop: !o.dropCap, mel: !!o.mel})));
    return u;
  }
  // a manuscript initial in place of the drawn initial letter
  function initialImage(box, file) {
    var svg = box.querySelector('svg'); if (!svg) return;
    var cap = svg.querySelector('text.dropCap');
    if (!cap) return;
    try {
      var b0 = cap.getBBox(), cx = parseFloat(cap.getAttribute('x')), s = Math.max(2 * cx - 6, b0.height);
      var b = {x: cx - s / 2, width: s, y: b0.y + b0.height - s, height: s};
      var img = document.createElementNS('http://www.w3.org/2000/svg', 'image');
      if (!CHECK) { img.setAttribute('href', 'art/' + file + '.jpg'); img.setAttributeNS('http://www.w3.org/1999/xlink', 'href', 'art/' + file + '.jpg'); }
      img.setAttribute('x', b.x); img.setAttribute('y', b.y); img.setAttribute('width', s); img.setAttribute('height', s);
      img.setAttribute('preserveAspectRatio', 'xMidYMid slice');
      var r = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
      ['x', 'y', 'width', 'height'].forEach(function (k) { r.setAttribute(k, img.getAttribute(k)); });
      r.setAttribute('fill', 'none'); r.setAttribute('stroke', GOLD); r.setAttribute('stroke-width', '1');
      cap.style.display = 'none';
      cap.parentNode.appendChild(img); cap.parentNode.appendChild(r);
      var vb = svg.getAttribute('viewBox').split(/\s+/).map(Number);
      if (b.y < vb[1]) { var d = vb[1] - b.y + 2; vb[1] -= d; vb[3] += d; svg.setAttribute('viewBox', vb.join(' ')); }
    } catch (e) {}
  }

  var curCols = 1;
  function colWidth() { return curCols === 2 ? G.colW : curCols === 'canon' ? CANON.w : G.bodyW; }

  // ------------------------------------------------------------------ texts of the day
  function iso(d) { return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
  function dateLine(d) { return DAYS[d.getDay()] + ', ' + d.getDate() + ' ' + MONTHS[d.getMonth()] + ' ' + d.getFullYear(); }
  function feastLatin() {
    var t = A.clean(M.title).replace(/^\d+ [A-Za-z.]+ — /, '').replace(/FestivitaS/g, 'Festivitas');
    return FIX[S.key] ? FIX[S.key][0] : t;
  }
  function feastEnglish() { return FIX[S.key] ? FIX[S.key][1] : (M.name_en || A.clean(M.en || '') || feastLatin()); }
  var FIX = {S1112: ['In Festivitate Omnium Sanctorum Ordinis Prædicatorum', 'Feast of All Saints of the Order of Preachers']};
  function rankLine() {
    var r = M.rank, cls = {I: 'I classis', II: 'II classis', III: 'III classis', IV: 'IV classis'}[r] || '';
    var form = {solemn: 'Missa solemnis', sung: 'Missa cantata', low: 'Missa lecta', conv: 'Missa conventualis'}[S.ordo] || 'Missa solemnis';
    if (S.key === 'Quad6f') form = '';   // Good Friday has no Mass of its own
    return (cls ? 'Festum ' + cls + (form ? ' · ' : '') : '') + form;
  }
  function formEn() { return {solemn: 'Solemn Mass', sung: 'Sung Mass', low: 'Low Mass', conv: 'Conventual Mass'}[S.ordo] || 'Solemn Mass'; }

  var BOOKS_LA = [
    [/^Ad Romanos/, 'Léctio Epístolæ beáti Pauli Apóstoli ad Romános.', 'A Lesson from the Epistle of blessed Paul the Apostle to the Romans.', 'Fratres:', 'Brethren:'],
    [/^Ad Corinthios/, 'Léctio Epístolæ beáti Pauli Apóstoli ad Corínthios.', 'A Lesson from the Epistle of blessed Paul the Apostle to the Corinthians.', 'Fratres:', 'Brethren:'],
    [/^Ad Galatas/, 'Léctio Epístolæ beáti Pauli Apóstoli ad Gálatas.', 'A Lesson from the Epistle of blessed Paul the Apostle to the Galatians.', 'Fratres:', 'Brethren:'],
    [/^Ad Ephesios/, 'Léctio Epístolæ beáti Pauli Apóstoli ad Ephésios.', 'A Lesson from the Epistle of blessed Paul the Apostle to the Ephesians.', 'Fratres:', 'Brethren:'],
    [/^Ad Philippenses/, 'Léctio Epístolæ beáti Pauli Apóstoli ad Philippénses.', 'A Lesson from the Epistle of blessed Paul the Apostle to the Philippians.', 'Fratres:', 'Brethren:'],
    [/^Ad Colossenses/, 'Léctio Epístolæ beáti Pauli Apóstoli ad Colossénses.', 'A Lesson from the Epistle of blessed Paul the Apostle to the Colossians.', 'Fratres:', 'Brethren:'],
    [/^Ad Thessalonicenses/, 'Léctio Epístolæ beáti Pauli Apóstoli ad Thessalonicénses.', 'A Lesson from the Epistle of blessed Paul the Apostle to the Thessalonians.', 'Fratres:', 'Brethren:'],
    [/^Ad Timotheum/, 'Léctio Epístolæ beáti Pauli Apóstoli ad Timótheum.', 'A Lesson from the Epistle of blessed Paul the Apostle to Timothy.', 'Caríssime:', 'Dearly beloved:'],
    [/^Ad Titum/, 'Léctio Epístolæ beáti Pauli Apóstoli ad Titum.', 'A Lesson from the Epistle of blessed Paul the Apostle to Titus.', 'Caríssime:', 'Dearly beloved:'],
    [/^Ad Hebr/, 'Léctio Epístolæ beáti Pauli Apóstoli ad Hebrǽos.', 'A Lesson from the Epistle of blessed Paul the Apostle to the Hebrews.', 'Fratres:', 'Brethren:'],
    [/^Jacobi/, 'Léctio Epístolæ beáti Jacóbi Apóstoli.', 'A Lesson from the Epistle of blessed James the Apostle.', 'Caríssimi:', 'Dearly beloved:'],
    [/^Petri/, 'Léctio Epístolæ beáti Petri Apóstoli.', 'A Lesson from the Epistle of blessed Peter the Apostle.', 'Caríssimi:', 'Dearly beloved:'],
    [/^Joannis/, 'Léctio Epístolæ beáti Joánnis Apóstoli.', 'A Lesson from the Epistle of blessed John the Apostle.', 'Caríssimi:', 'Dearly beloved:'],
    [/^Actus/, 'Léctio Actuum Apostolórum.', 'A Lesson from the Acts of the Apostles.', 'In diébus illis:', 'In those days:'],
    [/^Apocalypsis/, 'Léctio libri Apocalýpsis beáti Joánnis Apóstoli.', 'A Lesson from the Book of the Apocalypse of blessed John the Apostle.', 'In diébus illis:', 'In those days:'],
    [/^(Sapientia|Ecclesiasticus|Proverbia|Canticum)/, 'Léctio libri Sapiéntiæ.', 'A Lesson from the Book of Wisdom.', '', ''],
    [/^Isaias/, 'Léctio Isaíæ Prophétæ.', 'A Lesson from Isaias the Prophet.', 'In diébus illis:', 'In those days:'],
    [/^Jeremias/, 'Léctio Jeremíæ Prophétæ.', 'A Lesson from Jeremias the Prophet.', 'In diébus illis:', 'In those days:'],
    [/^Ezechiel/, 'Léctio Ezechiélis Prophétæ.', 'A Lesson from Ezechiel the Prophet.', 'In diébus illis:', 'In those days:'],
    [/^Daniel/, 'Léctio Daniélis Prophétæ.', 'A Lesson from Daniel the Prophet.', 'In diébus illis:', 'In those days:'],
    [/^Joel/, 'Léctio Joélis Prophétæ.', 'A Lesson from Joel the Prophet.', '', ''],
    [/^Osee/, 'Léctio Oséæ Prophétæ.', 'A Lesson from Osee the Prophet.', '', ''],
    [/^Malachias/, 'Léctio Malachíæ Prophétæ.', 'A Lesson from Malachias the Prophet.', '', ''],
    [/^Zacharias/, 'Léctio Zacharíæ Prophétæ.', 'A Lesson from Zacharias the Prophet.', '', ''],
    [/^Genesis/, 'Léctio libri Genesis.', 'A Lesson from the Book of Genesis.', 'In diébus illis:', 'In those days:'],
    [/^Exodus/, 'Léctio libri Exodi.', 'A Lesson from the Book of Exodus.', 'In diébus illis:', 'In those days:'],
    [/^Esther/, 'Léctio libri Esther.', 'A Lesson from the Book of Esther.', 'In diébus illis:', 'In those days:'],
    [/^Tobi/, 'Léctio libri Tobíæ.', 'A Lesson from the Book of Tobias.', 'In diébus illis:', 'In those days:'],
    [/^Judith/, 'Léctio libri Judith.', 'A Lesson from the Book of Judith.', 'In diébus illis:', 'In those days:'],
    [/^Regum/, 'Léctio libri Regum.', 'A Lesson from the Book of Kings.', 'In diébus illis:', 'In those days:'],
    [/^Machab/, 'Léctio libri Machabæórum.', 'A Lesson from the Book of Machabees.', 'In diébus illis:', 'In those days:']];
  var GOSPEL = {Matthæus: ['Matthǽum', 'Matthew'], Marcus: ['Marcum', 'Mark'], Lucas: ['Lucam', 'Luke'], Joannes: ['Joánnem', 'John']};
  function readingHead(r) {
    if (r.type === 'Gospel') {
      var g = GOSPEL[r.ref.split(' ')[0]] || ['', ''];
      return {la: 'Sequéntia sancti Evangélii secúndum ' + g[0] + '.', en: 'The continuation of the holy Gospel according to ' + g[1] + '.', open: 'In illo témpore:', openEn: 'At that time:'};
    }
    var b = BOOKS_LA.filter(function (x) { return x[0].test(r.ref); })[0];
    if (!b) return {la: 'Léctio.', en: 'A Lesson.', open: '', openEn: ''};
    return {la: b[1], en: b[2], open: b[3], openEn: b[4]};
  }
  function shortRef(ref) {
    var m = /^(.*?)\s*(\d+):\s*(.*)$/.exec(ref); if (!m) return ref;
    var b = m[1].replace(/^Ad Corinthios (\d)/, '$1 Cor.').replace(/^Ad Thessalonicenses (\d)/, '$1 Thess.').replace(/^Ad Timotheum (\d)/, '$1 Tim.')
      .replace(/^Petri (\d)/, '$1 Pet.').replace(/^Joannis (\d)/, '$1 John').replace(/^Ad Romanos/, 'Rom.').replace(/^Ad Galatas/, 'Gal.')
      .replace(/^Ad Ephesios/, 'Eph.').replace(/^Ad Philippenses/, 'Phil.').replace(/^Ad Colossenses/, 'Col.').replace(/^Ad Titum/, 'Tit.').replace(/^Ad Hebræos/, 'Heb.')
      .replace(/^Matthæus/, 'Matth.').replace(/^Marcus/, 'Mark').replace(/^Lucas/, 'Luke').replace(/^Joannes/, 'John');
    return b + ' ' + m[2] + ', ' + m[3];
  }
  var EVANGELIST = function () {
    var g = (S._gos || {}).ref || ''; var k = g.split(' ')[0];
    return {Matthæus: 'Matthǽum', Marcus: 'Marcum', Lucas: 'Lucam', Joannes: 'Joánnem'}[k] || null;
  };

  // the readings and the proper texts are loaded first, so that the layout is synchronous
  var TX = {};
  function preload(seq) {
    var jobs = [];
    // the plain Canon prints the Missal's own directions in full (data/rubtext.js: Missale O.P. 1939, Modus et Ritus dicendi Missam)
    if (BOOK === 'priest' && RUBFULL && !window.RUBTEXT) jobs.push(new Promise(function (ok) { var sc = document.createElement('script'); sc.src = 'data/rubtext.js'; sc.onload = sc.onerror = ok; document.head.appendChild(sc); }));
    if ((BOOK === 'priest' || BOOK === 'read') && S.ordo !== 'low' && readEnOn() && A.enLoad) jobs.push(A.enLoad().catch(function () {}));
    seq.forEach(function (it) {
      if (it.t === 'read') {
        if (it.r.type === 'Gospel') S._gos = it.r;
        // [Latin, English, Latin with the ⟦rubrics⟧ printed inside the reading left out: the text that is sung]
        jobs.push((it.r.la ? Promise.resolve([A.rubPlain ? A.rubPlain(it.r.la) : it.r.la, A.rubPlain ? A.rubPlain(it.r.en || '') : (it.r.en || ''), it.r.la.replace(/⟦[^⟧]*⟧\s*/g, '')]) :Promise.all([A.readingText('la', it.r.ref), A.readingText('en', it.r.ref)])).then(function (v) { TX['r:' + it.r.ref] = v; }));
      }
      // (a chant with no Dominican melody is given as the Missal's text, it.c.vtext, with no gabc to load: C3, 2 Dec.)
      if (it.t === 'chant' && it.c.id) jobs.push(A.chantLatin(it.c.id).then(function (t) { TX['c:' + it.c.id] = t; }));
      // the 1959 Holy Week: the texts its sections read (a Gospel, the psalms), as the Mass page reads them
      if (it.t === 'hw') (it.s.lines || []).forEach(function (l) {
        if (l.read && !TX['r:' + l.read]) jobs.push(Promise.all([A.readingText('la', l.read), A.readingText('en', l.read)]).then(function (v) { TX['r:' + l.read] = v; }, function () {}));
      });
      // Holy Week: the choir's chants inside the rites (blocks C), given to the priest as text
      if (it.t === 'hwtext') (function walk(bl) { (bl || []).forEach(function (b) { if (b.t === 'P7') return;
        if (b.t === 'F') walk(b.blocks);
        var c = b.t === 'C' && (S.parts[b.p] || [])[b.i];
        if (c && c.id) jobs.push(A.chantLatin(c.id).then(function (t) { TX['c:' + c.id] = t; }, function () {}));
      }); })(it.s.blocks);
    });
    return Promise.all(jobs);
  }
  function chantEn(id) { var t = D.trans[id]; return t ? t.t : ''; }
  function chantRef(id) { var t = D.trans[id]; return t && t.r ? t.r.replace(/,\s*[\d\-–, ]+$/, '') : ''; }
  function modeOf(id) { return null; }

  var PART_LA = {in: 'Officium', gr: 'Responsorium', al: 'Alleluia', tr: 'Tractus', se: 'Sequentia', of: 'Offertorium', co: 'Communio', pr: 'Ante Missam', ad: 'Ad adorationem Crucis', an: 'Ad Vesperas'};
  var PART_EN = {in: 'Introit', gr: 'Gradual', al: 'Alleluia', tr: 'Tract', se: 'Sequence', of: 'Offertory', co: 'Communion', pr: 'Before Mass', ad: 'Adoration of the Cross', an: 'Vespers'};
  var ORD_LA = {as: 'Asperges', ky: 'Kyrie', gl: 'Gloria', cr: 'Credo', sa: 'Sanctus', ag: 'Agnus Dei', it: 'Ite, missa est'};
  var PART_ART = {gr: 'catherine_arch', of: 'peter_martyr_arch', co: 'last_supper_arch', sa: 'sano_virgin_arch'};

  function ordSub(id) {
    var c = D.chants[id]; if (!c) return '';
    var m = /\b([IVX]+)\b/.exec(c.i), n = m ? m[1] : '';
    var extra = /\(([^)]+)\)/.exec(c.i);
    return (n ? 'Ordinarium ' + n : A.clean(c.i)) + (extra ? ' · ' + extra[1] : '') + (c.pg ? ' · p. ' + c.pg : '');
  }
  function ordName(id) { var c = D.chants[id]; return c ? A.clean(c.i) : ''; }
  function propSub(id, c) {
    var ref = chantRef(id), ch = D.chants[id], bits = [];
    if (ref) bits.push(ref);
    if (ch && ch.m) bits.push('Mode ' + ch.m);
    if (ch && ch.pg) bits.push('Grad. O.P. p. ' + ch.pg);
    return bits.join(' · ');
  }
  function incipit(id) { var c = D.chants[id]; return c ? A.clean(c.i).replace(/\.\.\..*$/, '').replace(/\s*\(.*$/, '') : ''; }

  // ================================================================== ASPERGES (both books, Sundays)
  // Missale O.P. 1939, p. 33 (Ad aspersionem aquæ benedictæ in diebus Dominicis ante Missam) and p. 40 (De officio
  // ministrorum 2: "Cantoribus incipientibus Antiphonam Asperges me ... dicat ℣. Ostende nobis, etc. Dominus vobiscum.
  // Oremus. Exaudi nos"); the antiphon as on the Mass page (aspergesGabc), the versicles and prayer in their tones
  // (gabc/op-tone-asperges-*: Proc. O.P. 1913, pp. 395-396 and 407-408)
  function aspergesUnits(priest) {
    var id = ORD && ORD.as; if (!id || S.ordo === 'low') return;
    var vidi = /^Vidi/.test(ordName(id)), f = A.diffDays(S.date, A.easter(S.date.getFullYear())), tp = f >= 0 && f <= 49;
    var so = priest ? {noDrop: true, glyph: 1 / 19, size: 14} : {noDrop: true};
    var h = heading(vidi ? 'Vidi aquam' : 'Asperges', ordSub(id));
    if (!priest) h.toc = tocEntry(ordName(id), h);
    rubric('Before the principal Mass on Sundays the cantors begin the antiphon, while the priest sprinkles the altar, the ministers and the brethren (Missale O.P. 1939, pp. 33, 40).', {left: !!priest});
    chant(id, {part: null, noDrop: !!priest, glyph: so.glyph, size: so.size, fix: function (b) { return A.aspergesGabc ? A.aspergesGabc(b) : b; }});
    rubric('When the antiphon is finished, the priest, standing before the steps, sings:', {left: !!priest});
    chant(tp ? 'op-tone-asperges-v-tp' : 'op-tone-asperges-v', so);
    chant('op-tone-asperges-or', so);
  }

  // ================================================================== THE DAY'S SPECIAL RITES ("Also on this day")
  // Joseph, 3 Dec 2026: "Especially with the booklet builder, stuff needs to be included for every day which can be special like
  // processions and such": each is in the booklets by default, with a box in the builder to leave it out (skip=<id>). All are
  // found from the site's own data, in the order of the day:
  //   asp        the Asperges or Vidi aquam (Sundays, not at a Low Mass: js/app.js ordinaryIds; Missale O.P. 1939, pp. 33, 40)
  //   proc-*     a procession of the Processionarium O.P. 1913 (processions.html, from tools/proc/proc_data.py; the days as
  //              js/app.js procOf gives them): Candlemas pp. 66-72, the Ascension after Terce pp. 46-51, the Rogation days and
  //              the Greater Litany of St Mark (the Mass "In Litaniis Majoribus et Minoribus") pp. 124-130; the Salve
  //              procession after Compline pp. 89-95 (every day, so left out unless chosen)
  //   pr         the Missal's chants before Mass (data/masses.js parts.pr): the blessing of ashes on Ash Wednesday
  //   hw-<n>     a rite of Holy Week (data/holyweek_text.js), each section but the Mass itself; the Hours of the Office
  //              (Tenebrae, Lauds, the little Hours, Compline) are offered but left out unless chosen
  function extrasOf(api) {
    var S0 = api.state(), key = S0.key, d = S0.date, D0 = api.D, m = key && D0.masses[key], out = [];
    if (!m) return out;
    var f = d ? api.diffDays(d, api.easter(d.getFullYear())) : null, md = d ? api.iso(d).slice(5) : '';
    var day = null; try { day = d ? api.massesOf(d) : null; } catch (e) { day = null; }
    var said = function (k) { return key === k || !!(day && day.alts.some(function (x) { return x.key === k; })); };
    var o = {}; try { o = api.ordinaryIds() || {}; } catch (e) { o = {}; }
    var HT = window.HW_TEXT && HW_TEXT[S0.hwr || '1939'] && HW_TEXT[S0.hwr || '1939'][key];
    if (o.as && S0.ordo !== 'low') {
      var vidi = /^Vidi/.test(api.clean((D0.chants[o.as] || {}).i || ''));
      out.push({id: 'asp', la: vidi ? 'Vidi aquam' : 'Asperges me', en: (vidi ? 'The Vidi aquam (Paschaltide)' : 'The Asperges') + ': the sprinkling with holy water before the principal Mass on Sundays', src: 'Missale O.P. 1939, pp. 33, 40', on: true});
    }
    if (said('S0202')) out.push({id: 'proc-purificatio', proc: ['purificatio'], la: 'Benedictio candelarum et Processio', en: 'The blessing of candles and the procession, before Mass', src: 'Processionarium O.P. 1913, pp. 66-72', on: true});
    // Corpus Christi: the procession after Terce and the general procession (Processionarium O.P. 1913, pp. 51-66; main
    // session's task 3, 3 Dec 2026), both calendars (the key CorpusChristi in js/mrank.js and js/mrank60.js)
    if (said('CorpusChristi')) out.push({id: 'proc-corpus', proc: ['corpus'], la: 'Processio', en: 'The procession after Terce (the three stations, O sacrum convivium) and the hymns of the general procession, before Mass', src: 'Processionarium O.P. 1913, pp. 51-66', on: true});
    if (said('Asc')) out.push({id: 'proc-ascensio', proc: ['ascensio'], la: 'Processio post Tertiam', en: 'The procession after Terce, before Mass', src: 'Processionarium O.P. 1913, pp. 46-51', on: true});
    if (f !== null && f >= 36 && f <= 38) out.push({id: 'proc-rogationes', proc: ['rogationes', 'litaniae'], la: 'Processio et Litaniæ', en: 'The Rogation procession with the Litany of the Saints, before Mass', src: 'Processionarium O.P. 1913, pp. 124-130', on: true});
    // (25 April on Easter Sunday: the procession on Easter Tuesday, 27 April, Missale O.P. 1939, p. 418)
    // All Souls: the procession for the dead after the first Mass only (Processionarium O.P. 1913, pp. 292-300; processions.html
    // #defuncti, helper A; js/app.js procOf: S1102, after Mass). Its responsories are words only on the page, so here too.
    if (key === 'S1102') out.push({id: 'proc-defuncti', proc: ['defuncti'], after: true, la: 'Processio pro Defunctis', en: 'The procession for the dead, with its stations, after Mass', src: 'Processionarium O.P. 1913, pp. 292-300', on: true});
    else if ((md === '04-25' && (said('Litaniis') || f > 7)) || (md === '04-27' && f === 2)) out.push({id: 'proc-rogationes', proc: ['rogationes', 'litaniae'], la: 'Litaniæ majores', en: 'The Greater Litany of St Mark: the procession with the Litany of the Saints, before Mass (as on the Rogation days)', src: 'Processionarium O.P. 1913, pp. 124-130', on: true});
    if ((m.parts.pr || []).length && !HT && key !== 'S0202') {
      // Ash Wednesday: the whole rite (data/ashes.js, drawn as the items 'hwtext' n 'ash' of massSequence; Joseph, 3 Dec 2026)
      var c60 = !!(api.cal60 && api.cal60()), ash = window.ASHES && ASHES[key];
      out.push(key === '5aw' ? {id: 'pr', hw: ash ? 'ash' : undefined, la: 'Benedictio cinerum', en: ash ? 'The blessing and imposition of the ashes before Mass: the seven penitential psalms in full (Processionarium O.P. 1913, pp. 6-13), the absolution (sung), the blessing, the antiphons Exaudi nos, Inter vestibulum, Immutemur, and the prayer Concede' : 'The blessing and imposition of ashes: the antiphons Exaudi nos, Inter vestibulum, Immutemur', src: ash ? 'Missale O.P. 1939, pp. 54-56' : 'Missale O.P. 1939, p. 70', on: true}
        : {id: 'pr', la: 'Ante Missam', en: 'Before Mass: ' + (m.note || 'the chants the Missal gives'), src: '', on: true});
    }
    if (HT) HT.forEach(function (sec, n) {
      if (/^Ad Missam/.test(sec.la)) return;
      var office = /^Ad (Matutinum|Laudes|Horas|Completorium)/.test(sec.la);
      var i0 = (sec.blocks || []).filter(function (b) { return b.t === 'I' && /Ex |From /.test(b.en || b.la || ''); })[0];
      out.push({id: 'hw-' + n, hw: n, la: hwPlain(sec.la), en: hwPlain(sec.en || '') + (office ? ' (the Office)' : ''), src: sec.src || (i0 ? hwPlain(i0.en || i0.la).replace(/^From the /, '') : ''), on: true, office: office});   // Joseph, 3 Dec 2026 09:20: the Office hours ticked by default too
    });
    // the Salve procession after Compline belongs to the Office, not to a Mass booklet (Joseph, 3 Dec 2026, 13:30)
    if (false) out.push({id: 'proc-salve', proc: ['salve'], after: true, la: 'Processio de B. M. V. post Completorium', en: 'The Salve Regina procession after Compline (every day)', src: 'Processionarium O.P. 1913, pp. 89-95', on: true});   // ticked by default (Joseph, 3 Dec 2026 09:20)
    return out;
  }
  var XTR = [];   // the rites of the day kept in this booklet
  function xOn(id) { return XTR.some(function (x) { return x.id === id; }); }

  // the Processionarium page, read once: each section (h2.pr-ph#id) as a list of rubrics, chants with their words, headings and
  // litany rows
  var PROC = {};
  function loadProc() {
    var ids = []; XTR.forEach(function (x) { (x.proc || []).forEach(function (p) { ids.push(p); }); });
    if (!ids.length) return Promise.resolve();
    return fetch('processions.html').then(function (r) { return r.text(); }).then(function (h) {
      var doc = new DOMParser().parseFromString(h, 'text/html');
      var two = function (n) { var a = n.querySelector('p[lang="la"]'), b = n.querySelector('p.pr-en'); return [a ? a.textContent.trim() : '', b ? b.textContent.trim() : '']; };
      var head = function (n) { var s = n.querySelector('.pr-h-en'), en = s ? s.textContent : ''; return [n.textContent.slice(0, n.textContent.length - en.length).trim(), en.trim()]; };
      ids.forEach(function (id) {
        var h2 = doc.getElementById(id); if (!h2) return;
        var hh = head(h2), items = [], n = h2.nextElementSibling;
        for (; n && !n.matches('h2.pr-ph'); n = n.nextElementSibling) {
          if (n.matches('.pr-rub')) { var r = two(n); items.push({t: 'rub', la: r[0], en: r[1]}); }
          else if (n.matches('h3.pc-h')) { var h3 = head(n); items.push({t: 'h', la: h3[0], en: h3[1]}); }
          else if (n.matches('.pc-piece')) {
            var pc = {t: 'piece', g: [], la: '', en: ''};
            Array.prototype.forEach.call(n.children, function (c) {
              if (c.matches('.pc-gabc')) { var s = c.querySelector('script'); if (s) pc.g.push({gabc: s.textContent.replace(/^\s*%.*$/mg, '').trim(), label: c.getAttribute('data-label') || ''}); }
              else if (c.matches('.pc-txt')) { var t = two(c); pc.la = t[0]; pc.en = t[1]; }
            });
            items.push(pc);
          } else if ((id === 'corpus' || id === 'defuncti') && n.matches('.pr-pair') && !n.matches('.pr-rub')) {
            // words printed without notes on this site (a versicle and prayer; a chant not yet typeset): a piece with no chant
            var tw = two(n); items.push({t: 'piece', g: [], la: tw[0], en: tw[1]});
          } else if (n.matches('.pc-lit')) {
            items.push({t: 'lit', rows: Array.prototype.map.call(n.querySelectorAll('.pc-row'), two)});
          }
        }
        PROC[id] = {la: hh[0], en: hh[1].replace(/\s*·\s*pp?\.\s*[\d–-]+$/, ''), pp: (/pp?\.\s*[\d–-]+$/.exec(hh[1]) || [''])[0], items: items};
      });
    }).catch(function (e) { if (window.console) console.warn('processions', e); });
  }
  // a procession in a booklet: the choir has the chants (and the rubrics in English); the priest the rubrics in red and the
  // words, with the versicles and prayers he sings in their tones at a sung Mass; the people the words in Latin and English
  function procUnits(id, first) {
    var P = PROC[id]; if (!P) return;
    var sung = S.ordo !== 'low', SM = {noDrop: true, glyph: 1 / 19, size: 14};
    var h = heading(BOOK === 'cong' ? P.en + ' · ' + P.la : P.la, BOOK === 'cong' ? 'Processionarium O.P. 1913, ' + P.pp : P.en + (P.pp ? ' · ' + P.pp : ''));
    if (BOOK === 'choir' || BOOK === 'priest') h.toc = tocEntry(BOOK === 'choir' ? [P.la] : P.la, h);
    if (BOOK === 'cong' && first) posture(id === 'salve' ? 'After Compline' : id === 'defuncti' ? 'After Mass' : 'Before Mass');
    var hasChantLit = P.items.some(function (x) { return x.t === 'h' && /in cantu/.test(x.la); });
    P.items.forEach(function (x) {
      if (x.t === 'rub') { if (BOOK === 'priest') rubric(x.la, {left: true}); else rubric(x.en || x.la, {left: BOOK !== 'choir'}); return; }
      if (x.t === 'h') {
        if (/Litan[ií][æa]\s*$/.test(x.la) && hasChantLit && BOOK !== 'cong') return;   // the litany's texts: the choir and the priest have it in chant
        if (/in cantu/.test(x.la) && BOOK === 'cong') return;
        U(el('p', {class: 'b-hl c', text: BOOK === 'cong' ? x.en : x.la}), {keep: true}); return;
      }
      if (x.t === 'lit') {
        if (hasChantLit && BOOK !== 'cong') return;
        x.rows.forEach(function (r) { pair(r[0], r[1], {cls: 'lit'}); }); return;
      }
      if (x.t !== 'piece') return;
      var inChantLit = !x.la;   // the litany in chant: notes only, its words are in the litany in full
      if (BOOK === 'cong') { if (x.la) pair(x.la, x.en); return; }
      if (BOOK === 'choir') { x.g.forEach(function (g) { procChant(g.gabc, !!g.label); }); if (!x.g.length && x.la) para(x.la); return; }
      // the priest: what he sings himself (no label: Dóminus vobíscum, the versicles, the prayers) in its tone at a sung Mass
      var own = x.g.length && x.g.every(function (g) { return !g.label; }) && !inChantLit;
      if (own && sung) { x.g.forEach(function (g) { procChant(g.gabc, false, SM); }); return; }
      if (x.la) para(x.la, {cls: 'pr'});
    });
  }
  function procChant(gabc, drop, o) {
    o = o || {};
    var box = el('div', {class: 'b-chant'}), u = U(box); u.chant = true;
    var w = colWidth();
    pending.push(A.renderInto(box, gabc, {}, null, chantCtx({width: w, size: o.size, glyph: o.glyph, noDrop: !drop, mel: !!drop}))
      .catch(function (e) { box.appendChild(el('p', {class: 'b-err', text: 'A chant could not be drawn: ' + e.message})); }));
    return u;
  }
  function extrasBefore() {
    XTR.forEach(function (x) { if (x.proc && !x.after) x.proc.forEach(function (p, i) { procUnits(p, i === 0); }); });
  }
  function extrasAfter() {
    XTR.forEach(function (x) { if (x.proc && x.after) { if (BOOK !== 'read') U(el('div'), {brk: 'page'}); x.proc.forEach(function (p, i) { procUnits(p, i === 0); }); } });
  }

  // Holy Week in the choir's and the people's books (the priest's: hwSection below). The choir: its chants (blocks C, and the
  // processional chants given as G blocks with no tone named), the headings and the rubrics in English; the people: every text
  // in Latin and English, with the rubrics in English
  var PRIEST_G = /tone|Orémus|Dóminus vobíscum|Flectámus|Humiliáte|Sequéntia sancti|Lamentatio/i;
  function hwChoir(sec) {
    if (!sec.cont && sec.la) { var h = heading(hwPlain(sec.la), hwPlain(sec.en || '')); h.toc = tocEntry([hwPlain(sec.la)], h); }
    // what the choir sings: a heading over nothing it sings (the priest's prayers, the Passion) is left out
    function sings(b) {
      if (b.t === 'C') { var c = (S.parts[b.p] || [])[b.i]; return !!(c && c.id); }
      // Good Friday's Solemn Prayers: the choir answers each one (℟. Amen) and kneels at Flectámus génua, so it has the
      // prayers in their notes to follow (Joseph, 5 Dec 2026: the choir book "should have all the necessary chant")
      if (b.t === 'G' && /^Orationes solemnes/.test(sec.la || '')) return true;
      if (b.t === 'G') return !(b.n && PRIEST_G.test(b.n)) && !/^op-passio/.test(b.id);
      if (b.t === 'F') return (b.blocks || []).some(sings);
      return false;
    }
    function under(bl, j) { for (var x = j + 1; x < bl.length && bl[x].t !== 'H' && bl[x].t !== 'L'; x++) if (sings(bl[x])) return true; return false; }
    (function blocks(bl) {
      bl.forEach(function (b, j) {
        if (b.t === 'C') { var c = (S.parts[b.p] || [])[b.i]; if (c && c.id) chant(c.id, {part: b.p}); return; }
        // (the Passion is sung by the three deacons: it is in the Readings booklet, not in the choir's)
        if (b.t === 'G') { if (sings(b)) chant(b.id, {noDrop: true}); return; }
        if (b.t === 'F') { if (sings(b)) U(el('p', {class: 'b-hl', text: hwPlain(b.la)}), {keep: true}); blocks(b.blocks || []); return; }
        if (b.t === 'H') { if (hwKey(b.la) !== hwKey(sec.la || '') && under(bl, j)) U(el('p', {class: 'b-hl c', text: hwPlain(b.la)}), {keep: true}); return; }
        if (b.t === 'L') { if (under(bl, j)) U(el('p', {class: 'b-hl', text: hwPlain(b.la).split(' | ')[0]}), {keep: true}); return; }
        if (b.t === 'R' || b.t === 'I') rubric(rubOf(b), {left: true});
      });
    })(sec.blocks || []);
  }
  function hwCong(sec) {
    if (!sec.cont && sec.la) heading(hwPlain(sec.en || sec.la) + (sec.en ? ' · ' + hwPlain(sec.la) : ''), sec.src || null);
    (function blocks(bl) {
      bl.forEach(function (b, bi) {
        var rd = readEnOn() && b.t === 'T' && b.en && bi > 0 && bl[bi - 1].t === 'G' && bl[bi - 1].n && READ_G.test(bl[bi - 1].n) && !/Passio/.test(bl[bi - 1].n);
        if (rd) { para(hwEnClean(b.en), {en: true}); return; }   // a reading in English only (rdl=en)
        if (b.t === 'F') { U(el('p', {class: 'b-hl', text: hwPlain(b.en || b.la)}), {keep: true}); blocks(b.blocks || []); return; }
        if (b.t === 'H') { if (hwKey(b.la) !== hwKey(sec.la || '')) U(el('p', {class: 'b-hl c', text: hwPlain(b.en || b.la)}), {keep: true}); return; }
        if (b.t === 'L') { U(el('p', {class: 'b-hl', text: hwPlain(b.en || b.la).split(' | ')[0]}), {keep: true}); return; }
        if (b.t === 'R' || b.t === 'I') { rubric(rubOf(b)); return; }
        if (b.t === 'T' && b.la) pair(hwPlain(b.la), hwPlain(b.en || ''));
      });
    })(sec.blocks || []);
  }

  // ================================================================== READINGS (the chanted lessons, Epistle and Gospel)
  // for the subdeacon and the deacon (or the lector and the priest at a Sung Mass): each reading in its Dominican tone (js/app.js
  // toneReading: Proc. O.P. 1913 pp. 408-426), the Gospel with its Dóminus vobíscum and title as the Mass page sings them;
  // in Holy Week the lessons, Epistles, Gospels and Passions of the rite (blocks G set to the reading tones)
  var READ_G = /lesson tone|tone of the Lessons|Epistle tone|Gospel tone|Prophecies|Passio|^Lamentatio/i;
  // A reading of the Holy Week rites sung in English (the set's choice, rdl=en): its English text, the T block that
  // follows its chant, set to the same Dominican tone on the English stresses (js/mtones.js readingProcEn, lessonProcEn,
  // as on the Mass page). Returns false where it cannot be done.
  var enNoted = false;
  function hwEnClean(t) { return hwPlain(String(t || '').replace(/\{[^}]*\}/g, ' ').replace(/\^/g, '')).replace(/\s+/g, ' ').trim(); }
  // the Gospel's announcement sung before a Holy Week Gospel whose chant has none (Palm Sunday's at the blessing; and every
  // Gospel sung in English, whose English chant is the body only): Dóminus vobíscum (Latin always, Joseph 3 Dec 2026) and
  // Sequéntia sancti Evangélii secúndum N. (Graduale O.P. 1950, p. 147*), as the Mass page sings them (js/app.js singLines)
  function hwEvangelist(bl, i) {
    var t = [bl[i - 1], bl[i - 2], bl[i]].map(function (x) { return x ? (x.la || '') + ' ' + (x.n || '') : ''; }).join(' ');
    var m = /secúndum\s+\{?(Matth|Marc|Luc|I?o?ánn|Ioánn|Joánn)/.exec(t.replace(/[{}^]/g, ''));
    if (!m) return null;
    return /^Matth/.test(m[1]) ? 'Matthæus' : /^Marc/.test(m[1]) ? 'Marcus' : /^Luc/.test(m[1]) ? 'Lucas' : 'Joannes';
  }
  function gospelIntro(book, en, o) {
    if (!book || !window.OPMassTones) return;
    chant('7339', Object.assign({noDrop: true}, o || {}));
    var g = en && A.seqEn ? A.seqEn(book) : OPMassTones.sequentia(book);
    if (g) gabcInline(g, o || {});
  }
  function hwEnReading(bl, i, b, o) {
    var T = window.OPMassTones, nx = bl[i + 1], pv = bl[i - 1];
    if (!readEnOn() || !b.n || !READ_G.test(b.n) || /Passio/.test(b.n) || /^op-passio/.test(b.id) || !T || !T.readingProcEn || !window.OPEnglish) return false;
    if (!nx || nx.t !== 'T' || !nx.en) return false;
    var nn = hwPlain(b.n), gos = /Gospel tone/.test(nn), ep = /Epistle tone/.test(nn), txt = hwEnClean(nx.en);
    var title = pv && pv.t === 'T' && pv.en ? hwEnClean(pv.en) : '';
    var g1 = null, g2 = null;
    try {
      if (gos) { g2 = T.readingProcEn(txt, true); var ev0 = hwEvangelist(bl, i); if (g2 && ev0) gospelIntro(ev0, true, o); }
      else if (ep) { g1 = title && T.epistleTitleProcEn ? T.epistleTitleProcEn(title) : null; g2 = T.readingProcEn(txt, false); }
      else g2 = T.lessonProcEn ? T.lessonProcEn(txt, {title: ''}) : T.readingProcEn(txt, false);
    } catch (e) { return false; }
    if (!g2) return false;
    if (!enNoted) { enNoted = true; rubric('In English on the Dominican tone, for practice: the rite sings the readings in Latin' + (BOOK === 'read' ? '.' : '; the Passion stays in Latin.'), {left: true}); }
    if (g1) gabcInline(g1, o || {});
    gabcInline(g2, o || {});
    return true;
  }
  function buildRead(seq) {
    curCols = 1;
    var n = 0;
    seq.forEach(function (it) {
      // (in Holy Week the Gospel is among the rite's own chants, announcement and all: not a second time from the Order of Mass)
      if (it.t === 'ordo' && it.k === 'gospel' && seq.some(function (x) { return x.t === 'hwtext'; })) return;
      if (it.t === 'ordo' && it.k === 'gospel' && A.ordoLinesOf) {
        var s = A.ordoLinesOf('gospel', it), ev = EVANGELIST();
        if (!s || !s.lines) return;
        heading('Evangelium', (S._gos ? shortRef(S._gos.ref) : '') || null);
        rubric(S.ordo === 'sung' ? 'The priest (or the deacon) sings:' : 'The deacon sings:', {left: true});
        s.lines.forEach(function (l) {
          if (l.g) chant(l.g, {noDrop: true});
          else if (l.gabc) gabcInline(l.gabc);
          else if (l.r) rubric(l.r, {left: true});
          else if (l.la && !/^Munda cor|^Jube|^Dóminus sit|^Dóminus in corde/.test(l.la)) para(ev ? l.la.replace(/secúndum N\./, 'secúndum ' + ev + '.') : l.la, {cls: 'pr'});
        });
        S._gosHead = true; n++;
        return;
      }
      if (it.t === 'read') { reading(it.r, false, it.pro); n++; return; }
      if (it.t === 'hwtext') {
        (function blocks(bl, inF) {
          bl.forEach(function (b) {
            // a group (a psalm, the Litany) is headed only when it holds something read: no empty headings (Joseph, 5 Dec 2026:
            // "the readers booklets for holy week look terrible": every psalm of Tenebrae was headed over nothing)
            var hasRd = function (x) { return x.t === 'G' ? !!((x.n && READ_G.test(x.n)) || /^op-passio/.test(x.id)) : x.t === 'F' && (x.blocks || []).some(hasRd); };
            if (b.t === 'F') {
              if (hasRd(b)) heading(hwPlain(b.la), hwPlain(b.en || ''));
              // the Passion in English, where the readings are (Joseph, 26 Dec 2026: "make all the English passions chanted"): data/passion_en.js
              var PE = readEnOn() && window.PASSION_EN && A.passEn && (b.blocks || []).some(function (x) { return /^op-passio/.test(x.id || ''); }) && PASSION_EN[A.passEn(b)];
              if (PE) {
                rubric('In English, for practice: the rite sings the Passion in Latin. Setting: ' + PE.src + '.', {left: true});
                PE.blocks.forEach(function (x) { if (x.t === 'G') chant(x.id, {noDrop: true}); else rubric(x.en, {left: true}); });
                n++; return;
              }
              blocks(b.blocks || [], true); return;
            }
            var rd = b.t === 'G' && ((b.n && READ_G.test(b.n)) || /^op-passio/.test(b.id));
            if (!rd) return;
            if (!inF) {
              var nn = hwPlain(b.n || ''), segs = nn.split(' · ').map(function (x) { return x.replace(/\s*\((?:[^)]*(?:Processionarium|Proc\.|pp?\. )[^)]*)\)\s*$/, '').trim(); });
              // its name: the Gospel by its evangelist ("Secúndum Ioánnem"), a Lesson by its number and book ("Lectio I · Lamentatio",
              // "Lectio (Exodus 12)"), not "Dóminus vobíscum" or "Lectio" alone
              var t = (segs.filter(function (x) { return /secúndum/i.test(x); })[0] || segs[0] || '').replace(/^.*?(Sequéntia sancti Evangélii\s+)?(secúndum\s+\S+?)[.:]?$/i, function (m0, a, b0) { return /secúndum/i.test(m0) ? b0.charAt(0).toUpperCase() + b0.slice(1) : m0; });
              if (/Gospel tone/.test(nn) && !/secúndum/i.test(t)) { var evx = hwEvangelist(bl, bl.indexOf(b)); if (evx) t = 'Secúndum ' + {Matthæus: 'Matthǽum', Marcus: 'Marcum', Lucas: 'Lucam', Joannes: 'Ioánnem'}[evx]; }
              var bi1 = bl.indexOf(b), Lb = [bl[bi1 - 1], bl[bi1 - 2], bl[bi1 - 3]].filter(function (x) { return x && x.t === 'L'; })[0];
              if (Lb) { var ll = hwPlain(Lb.la).split(' | ')[0]; if (ll && t.indexOf(ll) < 0) t = ll + (t && t !== 'Lectio' ? ' · ' + t : ''); }
              // sung in English: its heading in English too, not the Latin incipit over the English (Joseph, 5 Dec 2026: "readings will
              // have english intonations and latin or other way around")
              var bi = bl.indexOf(b), nx0 = bl[bi + 1], pv0 = bl[bi - 1];
              if (readEnOn() && !/Passio/.test(b.n || '') && !/^op-passio/.test(b.id) && nx0 && nx0.t === 'T' && nx0.en) {
                var enT0 = pv0 && pv0.t === 'T' && pv0.en ? hwEnClean(pv0.en) : hwEnClean(nx0.en).split(/[:;.]/)[0];
                t = enT0.split(/\s+/).length > 9 ? enT0.split(/\s+/).slice(0, 8).join(' ') + '…' : enT0;
              }
              heading(/Gospel tone/.test(nn) ? 'Evangelium' : /Epistle tone/.test(nn) ? 'Epistola' : 'Lectio', t || null);
            }
            if (!hwEnReading(bl, bl.indexOf(b), b)) {
              if (/Gospel tone/.test(b.n || '') && !/Sequéntia|Dóminus vobíscum/.test(b.n || '')) gospelIntro(hwEvangelist(bl, bl.indexOf(b)), false);
              chant(b.id, {noDrop: true});
            }
            n++;
          });
        })(it.s.blocks || [], false);
      }
    });
    if (!n) { heading('Lectiones', null); rubric('This Mass has no chanted reading on this site yet.'); }
    creditsUnit();
  }

  // ================================================================== CHOIR BOOK
  var TOC = [];
  function tocEntry(label, it) { var e = {label: label, it: it}; TOC.push(e); return e; }
  function buildChoir(seq) {
    curCols = 1;
    var gloriaPatri = function (id) { return /Gl[oó]ria Patri/.test(TX['c:' + id] || ''); };
    var ini = {in: 'init_g_dominic', al: 'init_a_angel'};
    aspergesUnits(false);
    extrasBefore();
    seq.forEach(function (it) {
      if (it.t === 'hwtext') { hwChoir(it.s); return; }
      if (it.t === 'hw') { hw59(it.s, 'choir'); return; }
      if (it.t === 'chant') {
        var p = it.p, id = it.c.id;
        if (!id) { if (it.c.vtext) { heading(PART_LA[p] || p, ''); para(it.c.vtext, {cls: 'pr'}); if (it.c.vnote) rubric(it.c.vnote, {left: true}); } return; }
        var head = heading(PART_LA[p] || p, propSub(id), {toc: tocEntry(PART_LA[p] + ' ', null)});
        head.toc.it = head; head.toc.label = [PART_LA[p] + ' ', el('i', {text: incipit(id)})];
        if (PART_ART[p]) art(PART_ART[p]);
        var file = ini[p], first = (TX['c:' + id] || '').trim().charAt(0).toUpperCase();
        var useIni = file && ((p === 'in' && first === 'G') || (p === 'al' && first === 'A'));
        chant(id, {part: p, initial: useIni ? file : null, drop: useIni ? 54 : 50});
        // D.chants[id].norep: an Alleluia not repeated after its verse (Pent0s, G28 p. 262 "non repetuntur nec ante nec post Versum")
        if (p === 'al' && !(D.chants[id] && D.chants[id].norep) && !/Allel[uú]ia\.?\s*$/.test((TX['c:' + id] || '').trim())) rubric('After the verse the Allelúia is repeated.', {nokeep: true});
        if (p === 'of' && !A.paschal() && /T\.\s*P\./.test(TX['c:' + id] || '')) rubric('Outside Paschaltide, sung without the Allelúia.', {nokeep: true});
        return;
      }
      if (it.t === 'ord') {
        var oid = ORD[it.k]; if (!oid) return;
        var h = heading(it.k === 'it' && R.dismiss === 'ben' ? 'Benedicamus Domino' : ORD_LA[it.k], ordSub(oid)); h.toc = tocEntry(ordName(oid), h);
        if (it.k === 'gl') rubric('The celebrant intones Glória in excélsis Deo, the choir continues at Et in terra pax.');
        if (it.k === 'cr') { art('init_prophet', {size: 'small'}); rubric('The celebrant intones Credo in unum Deum, the choir continues at Patrem omnipoténtem.'); }
        if (it.k === 'sa') art('sano_virgin_arch');
        // the deacon at a Solemn Mass, the priest at a Sung Mass (M39 pp. 39, 44; M65 n. 478: see the priest's book below)
        if (it.k === 'it') { var dk = S.ordo === 'sung' ? 'The priest' : S.ordo ? 'The deacon' : 'The deacon (at a Sung Mass, the priest)';
          rubric(R.dismiss === 'ben' ? dk + ' sings Benedicámus Dómino, the choir answers Deo grátias.' : R.dismiss === 'req' ? dk + ' sings Requiéscant in pace, the choir answers Amen.' : dk + ' sings Ite, missa est, the choir answers Deo grátias.'); }
        chant(oid, {part: null, noDrop: false, fix: it.k === 'it' && A.dismissGabc ? function (b) { return A.dismissGabc(b, R.dismiss === 'ben'); } : null});
        return;
      }
      if (it.t === 'ordo' && it.k === 'collect') {
        heading('Ad Orationes', 'Modus respondendi · p. 146*');
        rubric('Before the Collect (I); after the Postcommunion (II, In fine).');
        chant(A.findKyriale('Ad Orationes I'), {noDrop: true});
        rubric('In fine'); chant(A.findKyriale('Ad Orationes II'), {noDrop: true});
        return;
      }
      if (it.t === 'ordo' && it.k === 'gospel') {
        heading('Ad Evangelium', 'Modus respondendi · p. 147*');
        var ev = EVANGELIST();
        chant(A.findKyriale('Ad Evangelium'), {noDrop: true, fix: function (b) {
          var r = {'Matthǽum': 'Mat(h)thǽ(g)um.(g)', 'Marcum': 'Mar(g)cum.(g)', 'Lucam': 'Lu(g)cam.(g)', 'Joánnem': 'Jo(h)án(g)nem.(g)'}[ev];
          return r ? b.replace('Lu(g)cam.(g)', r) : b;
        }});
        return;
      }
      if (it.t === 'pref') {
        var pn = A.prefaceOf(S.key, S.date), pcc = pn && A.prefaceChant(pn, S.key, S.date), solemn = pcc ? pcc.tone === 'solemn' : A.solemnDay(S.key, S.date);
        heading('Ad Præfationem', (solemn ? 'In tono solemni' : 'In tono feriali') + ' · p. 147*');
        chant(A.findKyriale(solemn ? 'Ad Praefationem in tono solemni' : 'Ad Praefationem in tono feriali'), {noDrop: true});
        return;
      }
      if (it.t === 'ordo' && it.k === 'pater') {
        heading('Ad Pater noster · Ad Pax Domini', 'Modus respondendi · p. 148*');
        chant(A.findKyriale('Ad Pater noster'), {noDrop: true});
        // at a Solemn Mass the deacon and the other ministers also answer it in a low voice (M39 p. 44, n. 24; Joseph 17:28: both)
        if (S.ordo === 'solemn' || S.ordo === 'conv') rubric('The choir sings ℟. Sed líbera nos a malo; the deacon and the other ministers answer it in a low voice (Missale O.P. 1939, p. 44, n. 24).');
        chant(A.findKyriale('Ad Pax Domini'), {noDrop: true});
      }
    });
    extrasAfter();
    creditsUnit();
  }
  // ================================================================== ORDO helpers (priest, congregation)
  var MODE = function () { return {low: 'l', sung: 's', solemn: 'm', conv: 'c'}[S.ordo] || 'm'; };
  // the priest's book takes each section as the Mass page shows it (js/app.js ordoLinesOf: the day's mode and conditions,
  // Requiem, proper Canon, Communion form, and at a sung Mass Dóminus vobíscum / Orémus / Sequéntia as chant lines {g|gabc});
  // the congregation booklet keeps the plain lines (it gives the responses in Latin and English)
  function ordoLines(k, it) {
    if (BOOK === 'priest' && A.ordoLinesOf) return A.ordoLinesOf(k, it);
    var O = window.ORDO, sec, lines;
    if (k === 'dismiss') { lines = O.dismiss[R.requiem ? 'req' : R.dismiss === 'ite' ? 'ite' : 'ben']; sec = {la: 'Dimissio', en: 'Dismissal'}; }
    else { sec = O[k]; if (!sec) return null; lines = sec.lines; }
    if (k === 'foot' && it && it.ash60 && window.ASHES && ASHES.foot60) lines = ASHES.foot60(lines, it.ash60);   // 1960: Ash Wednesday (M65 p. 41), Candlemas (p. 382)
    // the Communion of the faithful (or of the friars) as the Mass page gives it (js/app.js commRep), not the bare placeholder
    if (k === 'communion' && A.commRep) lines = A.commRep(lines, S.ordo);
    var md = MODE();
    var on = {full: true, req: !!R.requiem};
    var holds = function (c) { return !c || c.split(',').every(function (x) { var neg = x.charAt(0) === '!', v = !!on[neg ? x.slice(1) : x]; return neg ? !v : v; }); };
    lines = (lines || []).filter(function (l) { return (!l.m || l.m.indexOf(md) >= 0) && holds(l['if']); });
    if (R.requiem && k === 'communion') lines = lines.filter(function (l) { return !/^Pax tibi/.test(l.la || ''); });
    if (R.requiem && k === 'end') lines = lines.filter(function (l) { return !/^(Benedíctio Dei omnipoténtis|Amen\.$)/.test(l.la || ''); });
    if (k === 'end' && A.lastGospel39) lines = A.lastGospel39(lines);   // the proper last Gospels, 1939 (Rubr. gen. XVI.2, M39 pp. 54-55)
    return {la: sec.la, en: sec.en, lines: lines};
  }
  var WHO = {P: 'S.', S: 'M.', D: 'D.', C: ''};
  var WHO_EN = {P: 'P.', S: 'M.', D: 'D.', C: ''};
  function lineMark(l, en) {
    if (!l.w || /^(℟|℣|Ant\.)/.test(l.la || '')) return '';
    return (en ? WHO_EN : WHO)[l.w] || '';
  }

  // ================================================================== PRIEST'S MISSAL
  var RT_SHOWN = {};   // the paragraphs of the Modus already printed in this booklet
  function buildPriest(seq) {
    curCols = 2;
    var mk = function (l) { return lineMark(l); };
    var SM = {noDrop: true, glyph: 1 / 19, size: 14};
    // one section of the Order of Mass. At a sung Mass the Mass page has already turned the sung lines into chant
    // (js/app.js singLines: Dóminus vobíscum and Orémus, Graduale O.P. 1950 p. 146* and Proc. O.P. 1913 p. 405; the
    // Gospel's title, Proc. pp. 420-426; the Pater noster and Pax, Missale O.P. 1939 Appendix)
    var ordoSec = function (k, title, it, sub) {
      var o = {}; Object.keys(it || {}).forEach(function (n) { o[n] = it[n]; }); o[RUBFULL ? 'full' : 'basic'] = true;
      var s = ordoLines(k, o); if (!s || !s.lines.length) return;
      var RT = RUBFULL && window.RUBTEXT;
      var t = title === false ? '' : (title || s.la || '');
      if (t) heading(t, sub || null);
      var ev = EVANGELIST();
      s.lines.forEach(function (l) {
        // full: the directions of the Ritus servandus split up, each set just before the act it governs (data/ordo.js adv, as on
        // the Mass page). Printing a whole paragraph of the Modus at its first reference put some directions after the act
        // (Confitemini, Per omnia sæcula before the Pater noster, da propitius pacem): Joseph, 6 Dec 2026
        if (l.r) { rubric(l.r, {left: true}); return; }
        // a last Gospel given in full (l.r33: Rubr. gen. XVI.2, M39 pp. 54-55), else only its reference
        if (l.read && l.r33 && l.r33.la) { para(A.rubPlain(l.r33.la), {cls: 'pr'}); return; }
        if (l.read) { rubric('The Gospel: ' + shortRef(l.read) + '.', {left: true}); return; }
        if (l.g) { chant(l.g, SM); return; }
        if (l.gabc) { gabcInline(l.gabc, SM); return; }
        if (!l.la) return;
        para(ev ? l.la.replace(/secúndum N\./, 'secúndum ' + ev + '.') : l.la, {mark: mk(l), cls: 'pr'});
      });
    };
    var sung = S.ordo !== 'low', skipHead = {};
    aspergesUnits(true);
    extrasBefore();
    seq.forEach(function (it, n) {
      if (it.t === 'ordo') {
        if (it.k === 'canon') { canonPages(); curCols = 2; return; }
        if (it.k === 'collect') { ordoSec('collect', 'Oratio', it); return; }
        if (it.k === 'collectEnd' || it.k === 'offertoryEnd' || it.k === 'postEnd' || it.k === 'communion') { ordoSec(it.k, false, it); return; }
        // "Dóminus vobíscum ... Orémus" and the Offertory chant under one heading (with the chant's reference)
        if (it.k === 'offerDial') {
          var nx = seq[n + 1], ofId = nx && nx.t === 'chant' && nx.p === 'of' && nx.c.id;
          if (ofId) skipHead[ofId] = true;
          ordoSec('offerDial', 'Offertorium', it, ofId ? chantRef(ofId) : null); return;
        }
        ordoSec(it.k, null, it);
        return;
      }
      if (it.t === 'oratio' && it.inter) {
        // a Collect between the lessons (Ember days, 1939; js/app.js massSequence / drawInter): its Orémus (Proc. O.P. 1913
        // p. 405), Dóminus vobíscum (Graduale O.P. 1950 p. 146*), Flectámus génua (Missal Appendix p. 34) and the prayer in the
        // Mass oration tone
        var x = it.inter;
        if (x.rubric && !/^The first Collect/.test(x.rubric)) rubric(x.rubric, {left: true});
        rubric('Collect after the lesson:', {left: true});
        var pre = (x.pre || '').match(/[^.]+\./g) || [];
        pre.forEach(function (s0) {
          var s1 = s0.trim();
          if (s1 === 'Leváte.') return;
          if (!sung) { para(s1 === 'Dóminus vobíscum.' ? 'Dóminus vobíscum. ℟. Et cum spíritu tuo.' : s1 === 'Flectámus génua.' ? '℣. Flectámus génua. ℟. Leváte.' : s1, {cls: 'pr'}); return; }
          if (s1 === 'Dóminus vobíscum.') chant(A.findKyriale('Ad Orationes I'), SM);
          else if (s1 === 'Orémus.') chant('op-h-oremus', SM);
          else if (s1 === 'Flectámus génua.') chant('op-m39-flectamus', SM);
          else para(s1, {cls: 'pr'});
        });
        var ogi = sung ? A.tonePrayer(J(x.la), false) : null;
        if (ogi) { gabcInline(ogi, SM); return; }
        para(x.la, {cls: 'pr'}); para('℟. Amen.', {cls: 'pr'}); return;
      }
      if (it.t === 'oratio' && it.extra) {
        // a 2nd or 3rd prayer (commemoration or Oratio ad diversa): Orémus before the second, the conclusion on the last
        var mx = A.moreText(it, sung);
        rubric(mx.label, {left: true});
        var ogx = null;
        ogx = sung && it.k !== 'se' ? A.tonePrayer(J(mx.la), it.extra === 2) : null;   // the Mass oration tone (js/app.js tonePrayer)
        if (ogx) { gabcInline(ogx, {size: 14, glyph: 1 / 19}); return; }
        if (it.extra === 2) para('Orémus.', {cls: 'pr'});
        // at a sung Mass the last Secret's "Per ómnia sǽcula sæculórum" is sung at the beginning of the Preface
        para(it.last && it.k === 'se' && sung ? secretEnd(mx.la) : mx.la, {cls: 'pr'});
        if (it.last && it.k === 'se' && sung) rubric('Per ómnia sǽcula sæculórum is sung aloud at the beginning of the Preface.', {left: true});
        else if (it.last) para('℟. Amen.', {cls: 'pr'});
        return;
      }
      if (it.t === 'oratio') {
        if (it.k === 'or' && A.flectamusDay(S.key, S.date)) {
          rubric('Quotidie in Quadragesima: after Orémus the deacon, kneeling, sings Flectámus génua, and rising, Leváte.', {left: true});
          if (sung) chant('op-m39-flectamus', {noDrop: true, glyph: 1 / 19, size: 14}); else para('Orémus. ℣. Flectámus génua. ℟. Leváte.', {cls: 'pr'});
        }
        if (it.k === 'sp') { heading('Oratio super populum', null); if (sung) chant('op-h-oremus', {noDrop: true, glyph: 1 / 19, size: 14}); else para('Orémus.', {cls: 'pr'}); rubric(S.ordo === 'sung' ? 'The priest sings:' : 'The deacon sings:', {left: true}); if (sung) chant('op-m39-humiliate', {noDrop: true, glyph: 1 / 19, size: 14}); else para('℣. Humiliáte cápita vestra Deo.', {cls: 'pr'}); }
        // the Collect, Postcommunion and Prayer over the People sung in the Mass oration tone (js/app.js tonePrayer:
        // Proc. O.P. 1913 pp. 404-406); said at a Low Mass. The Secret is said in a low voice: at a sung Mass as far as
        // "Deus", its "Per ómnia sǽcula sæculórum" being sung at the beginning of the Preface (as on the Mass page)
        var og = sung && it.k !== 'se' ? A.tonePrayer(J(it.x[0]), false) : null;
        if (og) { gabcInline(og, {size: 14, glyph: 1 / 19}); return; }
        if (it.k === 'se' && sung && !it.more) {
          para(secretEnd(it.x[0]), {cls: 'pr'});
          rubric('Per ómnia sǽcula sæculórum is sung aloud at the beginning of the Preface.', {left: true});
          return;
        }
        para(it.x[0], {cls: 'pr'}); para('℟. Amen.', {cls: 'pr'}); return;
      }
      if (it.t === 'chant') {
        var p = it.p, id = it.c.id;
        if (!id) { if (it.c.vtext) { heading(PART_LA[p] || p, ''); para(it.c.vtext, {cls: 'pr'}); } return; }
        if (!skipHead[id]) heading(PART_LA[p] || p, chantRef(id));
        para(TX['c:' + id] || '', {cls: 'pr'});
        return;
      }
      if (it.t === 'ord') {
        var oid = ORD[it.k]; if (!oid) return;
        if (it.k === 'gl' || it.k === 'cr') {
          heading(ORD_LA[it.k], null);
          if (sung) { rubric('The celebrant intones:', {left: true}); intonation(oid); }
          var low = ordoLines(it.k + 'Low');
          // after the intonation the text goes on from "Et in terra pax" / "Patrem omnipotentem" (Joseph, 3 Dec 2026, 23:23)
          if (low) low.lines.forEach(function (l) { if (l.r) return; var t = l.la;
            if (sung) { t = it.k === 'gl' ? t.replace(/^Glória in excélsis Deo\.\s*/, '') : t.replace(/^Credo in unum Deum,\s*/, ''); t = t.charAt(0).toUpperCase() + t.slice(1); }
            para(t, {cls: 'pr'}); });
          return;
        }
        if (it.k === 'sa' || it.k === 'ag' || it.k === 'ky') {
          var lw = ordoLines(it.k + 'Low'); if (!lw) return;
          heading(ORD_LA[it.k], null);
          lw.lines.forEach(function (l) { if (l.r) rubric(l.r, {left: true}); else para(l.la, {cls: 'pr', mark: mk(l)}); });
          return;
        }
        if (it.k === 'it') {
          // the dismissal and its tone as chosen for the Mass page (js/app.js ordinaryIds, dismissGabc: Missale O.P. 1939,
          // Appendix pp. 33-34, and the Kyriale of the Graduale O.P.)
          heading(R.requiem ? 'Requiescant in pace' : R.dismiss === 'ben' ? 'Benedicamus Domino' : 'Ite, missa est', ordSub(oid));
          // who sings it: at a Solemn Mass the deacon (M39, De officio ministrorum n. 30 "Ad Ite Missa est", p. 44); at a Sung
          // Mass, without sacred ministers, the priest: the celebrant says Ite Missa est / Benedicamus Domino / Requiescant aloud
          // himself (M39, "De his quae clara voce … dicenda sunt", p. 39) and, in a Missa cantata, "tenetur partes ministris
          // sacris proprias cantu proferre" (M65, Rubricae generales n. 478 (514), p. xxiii); Joseph's ruling, 2 Dec.
          rubric(S.ordo === 'sung' ? 'The priest sings:' : 'The deacon sings (at a Sung Mass, the priest):', {left: true});
          chant(oid, {noDrop: true, glyph: 1 / 19, size: 14, fix: function (b) { return A.dismissGabc ? A.dismissGabc(b, R.dismiss === 'ben') : b; }});
        }
        return;
      }
      if (it.t === 'hwtext') { hwSection(it.s); return; }
      if (it.t === 'hw') { hw59(it.s, 'priest'); return; }
      if (it.t === 'read') { reading(it.r, false, it.pro); return; }
      if (it.t === 'pref') { preface(); return; }
    });
    curCols = 2;
    extrasAfter();
    creditsUnit();
  }
  // the celebrant's intonation of the Gloria / Credo: the opening of the day's Ordinary (the Graduale O.P. chant chosen
  // for the Mass page, js/app.js ordinaryIds), up to where the choir takes over (Et in terra pax / Patrem omnipotentem)
  // Holy Week (1939): the rites as the Mass page gives them (data/holyweek_text.js, js/app.js drawHwText). At a sung Mass
  // the priest's and ministers' chants (blocks G: the orations, lessons, Epistles, Gospels and Passions set to the
  // Dominican tones, each citing its page) stand in place of the text they set; the choir's chants (C) are given as text
  function hwPlain(t) {
    var s = String(t || '').replace(/\{([^}]*)\}/g, '$1').replace(/\*([^*]*)\*/g, '$1').replace(/\^(\S)/g, '$1').trim();
    // in the Holy Week set: no space before a colon or semicolon (the Missal's French spacing), and the antiphon marked Ant.
    // as its English is, not by the Missal's abbreviation Aña
    return SET ? s.replace(/\s+([:;])/g, '$1').replace(/^Aña\b\.?/, 'Ant.') : s;
  }
  function hwKey(t) { return hwPlain(t).normalize('NFD').replace(/[^A-Za-z]/g, '').toLowerCase().replace(/j/g, 'i').slice(0, 14); }
  // the Holy Week of 1959 (data/holyweek.js, js/app.js massSequence items {t: 'hw'}: sections of lines as the Mass page draws
  // them, drawSection): offered in the builder when Holy Week's rite is 1959 (the Holy Week page's choice; main session's
  // task 4, 3 Dec 2026). The choir: the chants (g), the rubrics and the psalms; the priest: everything, the chants in their
  // notes; the people: every text in Latin and English, the chants by their names
  function hw59(sec, book) {
    if (!sec || !(sec.lines || []).length) return;
    var h = heading(sec.la || '', sec.en || null);
    if (book === 'choir' && h) h.toc = tocEntry([sec.la || ''], h);
    sec.lines.forEach(function (l) {
      if (l.r) { rubric(l.r, book === 'cong' ? null : {left: true}); return; }
      if (l.g) {
        if (book === 'cong') { if (l.n) rubric('Sung: ' + l.n + '.'); return; }
        if (l.n) U(el('p', {class: 'b-hl', text: l.n}), {keep: true});
        chant(l.g, book === 'priest' ? {noDrop: true, glyph: 1 / 19, size: 14} : {noDrop: true});
        return;
      }
      if (l.read) {
        var v = TX['r:' + l.read] || ['', ''], lab = (l.type || 'Evangelium') + ' · ' + l.read;
        U(el('p', {class: 'b-hl', text: lab}), {keep: true});
        if (book === 'cong') { if (v[0]) pair(v[0], v[1]); } else if (v[0]) para(v[0], {cls: 'pr'});
        return;
      }
      if (!l.la || book === 'choir') return;
      if (book === 'cong') pair(l.la, l.en, {mk: lineMark(l), mkEn: lineMark(l, true)});
      else para(l.la, {mark: lineMark(l), cls: 'pr'});
    });
  }
  function hwSection(sec) {
    var sung = S.ordo !== 'low', SM = {noDrop: true, glyph: 1 / 19, size: 14};
    if (!sec.cont && sec.la) heading(hwPlain(sec.la), null);
    if (!sec.cont && sec.src) rubric(sec.src, {left: true});
    (function blocks(bl) {
      var prev = '';   // the type of the block before: a T right after a G is the text that G sets; a C right after a T is the chant of that text
      bl.forEach(function (b) {
        var p0 = prev; prev = b.t === 'T' && (p0 === 'G' || p0 === 'g') ? 'g' : b.t;
        if (b.t === 'G') {
          if (sung) {
            if (!hwEnReading(bl, bl.indexOf(b), b, SM)) {
              if (/Gospel tone/.test(b.n || '') && !/Sequéntia|Dóminus vobíscum/.test(b.n || '')) gospelIntro(hwEvangelist(bl, bl.indexOf(b)), false, SM);
              chant(b.id, SM);
            }
          } else prev = 'x';
          return;
        }
        if (b.t === 'T' && sung && (p0 === 'G' || p0 === 'g')) return;
        if (b.t === 'C') { var c = (S.parts[b.p] || [])[b.i]; if (p0 !== 'T' && c && c.id && TX['c:' + c.id]) { if (b.n) rubric(hwPlain(b.n), {left: true}); para(TX['c:' + c.id], {cls: 'pr'}); } return; }
        if (b.t === 'F') { U(el('p', {class: 'b-hl', text: hwPlain(b.la)}), {keep: true}); blocks(b.blocks || []); return; }
        if (b.t === 'H') { if (hwKey(b.la) !== hwKey(sec.la || '')) U(el('p', {class: 'b-hl c', text: hwPlain(b.la)}), {keep: true}); return; }
        if (b.t === 'I') { rubric(rubOf(b), {left: true}); return; }
        if (b.t === 'L') { var lp = hwPlain(b.la).split(' | '); U(el('p', {class: 'b-hl'}, [lp[0], lp[1] ? el('span', {class: 'b-hl-ref', text: ' · ' + lp[1]}) : null]), {keep: true}); return; }
        if (b.t === 'R') { rubric(rubOf(b), {left: true}); return; }
        // (the Gospel's announcement before a sung Gospel is sung with it: gospelIntro)
        var nb = bl[bl.indexOf(b) + 1];
        if (b.t === 'T' && sung && /Sequéntia sancti Evangélii/.test(hwPlain(b.la || '')) && nb && nb.t === 'G' && /Gospel tone/.test(nb.n || '')) return;
        if (b.t === 'T' && b.la) { if (p0 === 'x' && readEnOn() && b.en) para(hwEnClean(b.en), {cls: 'pr', en: true}); else para(hwPlain(b.la), {cls: 'pr'}); }
      });
    })(sec.blocks || []);
  }
  // the Secret said in a low voice as far as "Deus", keeping the Missal's mark before "per ómnia" (Deus: / Deus,)
  function secretEnd(t) { return String(t).replace(/([,:;])?\s*per ómnia sǽcula sæculórum\.?\s*$/i, function (m, p) { return p || ','; }).replace(/([:;]),$/, '$1'); }
  function intonation(id) {
    var box = el('div', {class: 'b-chant'}), u = U(box); u.chant = true;
    var w = colWidth();
    pending.push(A.loadGabc(id).then(function (t) {
      var b = A.splitGabc(t).body, cut = b.search(/\s(?:\((?:,|;|:|::)\d?\)\s*)*(Et|Pa)\{?\w*\}?\w*\(/);
      if (cut <= 0) throw new Error('no intonation found');
      var g = b.slice(0, cut).replace(/\s*\((?:,|;|:|::)\)\s*$/, '').replace(/\bGL\{ó\}/, 'Gló').replace(/<v>\\emph\{vel\}<\/v>/g, '<i>vel</i> ') + ' (::)';
      return A.renderInto(box, g, {}, null, chantCtx({width: w, size: 14, glyph: 1 / 19, noDrop: true}));
    }).catch(function (e) { box.appendChild(el('p', {class: 'b-err', text: 'Intonation ' + id + ' could not be drawn: ' + e.message})); }));
    return u;
  }
  function reading(r, cong, pro) {
    var v = TX['r:' + r.ref] || ['', ''], h = readingHead(r), gos = r.type === 'Gospel';
    var laT = v[0] || '', enT = v[1] || '';
    var dupOpen = h.open && laT.replace(/[^A-Za-z ]/g, '').toLowerCase().indexOf(h.open.replace(/[^A-Za-z ]/g, '').toLowerCase().trim()) === 0;
    // (nor the English opening twice: "Brethren: Brethren:", "At that time: At that time:")
    var dupEn = h.openEn && enT.replace(/[^A-Za-z ]/g, '').toLowerCase().indexOf(h.openEn.replace(/[^A-Za-z ]/g, '').toLowerCase().trim()) === 0;
    var la = (h.open && !dupOpen ? h.open + ' ' : '') + laT, en = (h.openEn && !dupEn ? h.openEn + ' ' : '') + enT;
    if (!cong) {
      // (the Readings booklet has already headed the Gospel with its Dóminus vobíscum and title)
      if (!(BOOK === 'read' && gos && S._gosHead)) heading(gos ? 'Evangelium' : (r.type === 'Lesson' ? 'Lectio' : 'Epistola'), shortRef(r.ref));
      if (BOOK === 'read' && !gos) rubric(r.type === 'Lesson' || pro ? 'The lector sings:' : S.ordo === 'sung' ? 'The lector (or the priest) sings:' : 'The subdeacon sings:', {left: true});
      // the Gospel's greeting and title are in the Order of Mass just before
      if ((BOOK === 'read' || (BOOK === 'priest' && S.ordo !== 'low')) && window.OPMassTones && la) {
        var RS = BOOK === 'read' ? {} : {size: 14, glyph: 1 / 19};
        // the lesson, Epistle and Gospel tones (js/app.js toneReading: Proc. O.P. 1913 pp. 408-426)
        // a rubric printed inside the reading ("Hic genuflectitur:", M39 p. 37 n. 1) is not sung (v[2]: the text without it)
        var laSung = v[2] ? (h.open && !dupOpen ? h.open + ' ' : '') + v[2] : la;
        // Readings in English (beta), as on the Mass page (js/app.js enTone): the same Dominican tone on the English stresses
        var eg = readEnOn() && /^(Lesson|Epistle|Gospel)$/.test(r.type) && !r.passion && A.enToneOf && A.enToneOf(r, pro);
        if (eg && eg[1]) {
          if (!enNoted) { enNoted = true; rubric('In English on the Dominican tone, for practice: the rite sings the readings in Latin.', {left: true}); }
          if (eg[0]) gabcInline(eg[0], RS);
          gabcInline(eg[1], RS);
          return;
        }
        var tr = A.toneReading(J(laSung), {type: r.type, ref: r.ref, title: J(h.la || '')}, pro), tg = tr && tr[0], rg = tr && tr[1];
        if (tg) gabcInline(tg, RS);
        if (rg) gabcInline(rg, RS); else para(la, {cls: 'pr', max: 360});
      } else if (readEnOn() && enT) {   // read in English (the Holy Week set's choice, rdl=en)
        if (!gos && h.en) paraEn(h.en, {cls: 'pr i'});
        paraEn(en, {cls: 'pr', max: 360});
      } else {
        if (!gos) para(h.la, {cls: 'pr i'});
        para(la, {cls: 'pr', max: 360});
      }
      // no response after the Epistle or the Gospel in the Dominican rite (Joseph, 3 Dec 2026: no stray Deo gratias / Laus tibi)
      return;
    }
    heading(gos ? 'Gospel · Evangelium' : (r.type === 'Lesson' ? 'Lesson · Lectio' : 'Epistle · Epistola'), shortRef(r.ref));
    art(gos ? 'st_matthew_arch' : 'st_paul_arch', {size: 'small'});
    posture(gos ? 'All stand' : 'All sit');
    if (gos) pair('℣. Dóminus vobíscum. ℟. Et cum spíritu tuo. ℣. ' + h.la + ' ℟. Glória tibi, Dómine.', '℣. The Lord be with you. ℟. And with thy spirit. ℣. ' + h.en + ' ℟. Glory be to thee, O Lord.');
    else if (readEnOn() && enT) paraEn(h.en, {cls: 'i'});
    else pair(h.la, h.en, {cls: 'i'});
    if (readEnOn() && enT && !r.passion) paraEn(en, {max: 360});   // the readings in English only (rdl=en)
    else pair(la, en);
  }
  function preface() {
    var name = A.prefaceOf(S.key, S.date); if (!name) return;
    var P = A.prefaceText(name, S.key, S.date), PC0 = A.prefaceChant(name, S.key, S.date), solemn = PC0 ? PC0.tone === 'solemn' : A.solemnDay(S.key, S.date);
    heading('Præfatio', P.name);
    if (BOOK === 'priest') {
      var PC = A.prefaceChant(name, S.key, S.date);
      if (S.ordo !== 'low' && PC) {
        if (name === 'Dominico') art('tiepolo_arch', {size: 'small'});
        chant(PC.id, {noDrop: true, glyph: 1 / 19, size: 14, fix: PC.fix});
      } else {
        if (S.ordo !== 'low') chant(A.findKyriale(solemn ? 'Ad Praefationem in tono solemni' : 'Ad Praefationem in tono feriali'), {noDrop: true, glyph: 1 / 19, size: 14});
        para(P.la, {cls: 'pr', max: 360});
        if (S.ordo !== 'low') rubric('The Preface is sung to the ' + (solemn ? 'solemn' : 'ferial') + ' tone of the Missal (Appendix).', {left: true});
      }
      return;
    }
    posture('All stand');
    if (S.ordo && S.ordo !== 'low') {
      chant(A.findKyriale(solemn ? 'Ad Praefationem in tono solemni' : 'Ad Praefationem in tono feriali'), {noDrop: true});
      if (TRANS !== 'none') paraEn('℣. The Lord be with you. ℟. And with thy spirit. ℣. Lift up your hearts. ℟. We have lifted them up to the Lord. ℣. Let us give thanks to the Lord our God. ℟. It is meet and just.', {cls: 'en-under'});
      pair(P.la, P.tr);
      return;
    }
    pair('℣. Dóminus vobíscum. ℟. Et cum spíritu tuo. ℣. Sursum corda. ℟. Habémus ad Dóminum. ℣. Grátias agámus Dómino Deo nostro. ℟. Dignum et justum est.',
      '℣. The Lord be with you. ℟. And with thy spirit. ℣. Lift up your hearts. ℟. We have lifted them up to the Lord. ℣. Let us give thanks to the Lord our God. ℟. It is meet and just.');
    pair(P.la, P.tr);
  }

  // the Canon: inside the illuminated border, one wide column
  function canonPages() {
    curCols = 'canon';
    U(el('div'), {brk: 'section', sect: 'canon'});
    if (!CANON_ORN) {
      // laid out like the other pages: Dürer's Calvary above the title, where there is room for it
      if (STYLE === 'disegno') { var cp = U(plate('pd/aic11056', 'mid'), {keep: true}); cp.art = true; }
    } else U(el('div', {class: 'c-front'}, [(STYLE === 'disegno' ? plate('pd/aic11056', 'big') : el('div', {class: 'b-art arch big'}, [el('div', {class: 'frame'}, [el('img', {src: 'art/crucifixion_arch.jpg', alt: ''})])])),
      el('div', {class: 'c-cap', text: 'Per ipsum, et cum ipso, et in ipso'})]), {});
    if (CANON_ORN) U(el('div'), {brk: 'page'});
    U(el('div', {class: 'b-head canon'}, [el('div', {class: 'b-title', text: 'Canon Missæ'}), diamond()]), {keep: true});
    // the plain Canon carries the rubrics of the Missale O.P. (Joseph, 3 Dec 2026: "In the non ornamented version add some
    // rubrics"): ORDO.canon.adv, the full rubrics, each cited there to the Ritus servandus / Modus (data/ordo.js refs)
    // Joseph, 3 Dec 2026, 20:39: "Add all the required rubrics": each paragraph of the Modus et Ritus dicendi Missam,
    // IX-XI (Missale O.P. 1939; the English as on the Rubrics page), in full where the Canon first reaches it; the
    // directions for the server and the ministers (Varia VI.7, Ministri XV.1) as the Mass page gives them
    var s = ordoLines('canon', RUBFULL && !CANON_ORN ? {full: true} : {basic: true}), first = true, shown = RT_SHOWN, RT = RUBFULL && !CANON_ORN && window.RUBTEXT;
    // Joseph, 6 Dec 2026: each direction at the very words it governs (js/app.js ORDO_CUES: the Modus IX-XI split at its cues),
    // no longer whole paragraphs of the Modus at their first reference
    s.lines.forEach(function (l) {
      if (l.r) { rubric(l.r, {left: true}); return; }
      var t = l.la || '';
      if (/^Qui prídie/.test(t)) art('last_supper_arch', {size: 'small'});
      var cons = /^(Hoc est enim Corpus meum|Hic est enim Calix Sánguinis mei|Hic est enim calix)/i.exec(t);
      if (cons) {
        var lines = t.split(/(?<=\.)\s+(?=Hæc quotiescúmque)/);
        U(el('div', {class: 'c-cons'}, [diamond(), el('p', {text: lines[0]}), diamond()]), {});
        if (lines[1]) para(lines[1], {cls: 'cn'});
        return;
      }
      var short = t.length < 50 || l.cont;   // a prayer cut at a direction goes on without a new initial
      var p = el('p', {class: 'b-p cn' + (first ? ' te' : '') + (short ? ' short' : '')}, short ? [J(t)] : [el('span', {class: 'lettrine', text: t.charAt(0)}), J(t.slice(1))]);
      first = false;
      U(p, {});
    });
    U(el('div'), {brk: 'section', sect: (BOOK === 'priest' && !BIG ? 'two' : 'one')});
  }

  // ================================================================== CONGREGATION BOOKLET
  // the people's postures: the customary (Roman) lay postures. No Dominican book gives any for the laity (the Caeremoniale
  // 1869, nn. 691-707, has only the friars in choir); Joseph, 3 Dec 2026, 17:28: keep the customary ones, labelled as such
  var POSTURE = {foot: 'All kneel', in: 'All stand', gr: 'All sit', al: 'All sit', of: 'All sit', sa: 'All kneel', co: 'All kneel', post: 'All stand', dismiss: 'All kneel for the blessing', end: 'All stand'};
  // at a Sung or Solemn Mass the people sing the Ordinary and the responses: their chant (the Kyriale and the Modus respondendi
  // of the Graduale O.P. 1950, pp. 146*-148*, as the choir's book), with the English below (Joseph, 6 Dec 2026)
  function congEn(t) { if (TRANS !== 'none' && t) paraEn(t, {cls: 'en-under'}); }
  // ---- the Propers Sheet: a box with the Mass's name, then each proper under its name in capitals with its source, in the
  // Mass's order; the readings in full; a commemoration under its own red line; the Preface by its name and text
  // a chant that names the feast by a word with its others after it, as the Introit Gaudeámus of Our Lady (Graduale O.P.
  // 1950, p. 566: "… de cujus Nativitáte gaudent … Glória. * Præsentatióne. * Visitatióne. * Assumptióne. In ceteris vero:
  // * Solemnitáte."): the word of the day's feast in its place, the others left out (the sheet is read, not sung)
  function feastWord(la, en) {
    var m = /\s*(Gl[oó]ria Patri\.)\s+((?:[^\s.]+\.\s+)+)In ceteris vero:\s*([^\s.]+)\.\s*$/.exec(la || '');
    if (!m) return [la, en];
    var alts = m[2].trim().split(/\.\s+/).map(function (w) { return w.replace(/\.$/, ''); }), other = m[3];
    var EN = {'Nativitáte': 'Nativity', 'Præsentatióne': 'Presentation', 'Visitatióne': 'Visitation', 'Assumptióne': 'Assumption', 'Solemnitáte': 'Solemnity'};
    var base = la.slice(0, m.index), first = Object.keys(EN).filter(function (w) { return base.indexOf(w) >= 0; })[0];
    if (!first) return [la, en];
    var di = {}; try { di = A.dayInfo(S.date) || {}; } catch (e) {}
    var t = [di.la, di.en, feastLatin(), feastEnglish()].join(' ');
    var want = /Nativit/.test(t) ? 'Nativitáte' : /Pr(æ|ae|e)sentat/.test(t) ? 'Præsentatióne' : /Visitat/.test(t) ? 'Visitatióne' : /Assumpt/.test(t) ? 'Assumptióne' : other;
    if (want !== first && alts.indexOf(want) < 0 && want !== other) return [la, en];
    var la2 = base.split(first).join(want) + ' ' + m[1];
    var en2 = EN[want] && EN[first] ? String(en || '').split(EN[first]).join(EN[want]) : en;
    return [la2, en2];
  }
  // the Graduale's directions to the singers, which a sheet to read leaves out: the Alleluias marked "T. P." kept in
  // Paschaltide (from Easter to the Saturday after Pentecost) and left out at other times; "Repet.", "Semel dicitur.",
  // "Chorus:" and the choir's kneeling at the Veni Sancte Spiritus left out (the words themselves are kept)
  function sheetRubrics(t) {
    if (!t) return t;
    var e = A.diffDays(S.date, A.easter(S.date.getFullYear())), tp = e >= 0 && e <= 55;
    return String(t)
      .replace(/\s*T\. ?P\.\s+(Allel[uú]ia(?:,\s*allel[uú]ia)*\.)/g, function (m, a) { return tp ? ' ' + a : ''; })
      // Easter week: the Gradual's respond given by its page ("Hæc dies, pag. 197"), in full as on Easter Sunday
      .replace(/H(æ|ae)c dies,\s*(?:pag\.|pp)\s*197\.?/g, 'Hæc dies, quam fecit Dóminus: exsultémus, et lætémur in ea.')
      .replace(/\s*Chorus genua flectit usque ad Reple,?/g, '')
      .replace(/(℣\.)\s*Ps\.\s*\d+\s+/g, '$1 ')   // a psalm's number written before its verse (℣. Ps. 44 Eructávit)
      // the Stabat Mater: "Amen. Die 15 Septembris: Allelúia." (the Alleluia on the feast's day only)
      .replace(/\s*Die 15 Septembris:\s*(Allel[uú]ia\.)/g, function (m, a) { return S.date.getMonth() === 8 && S.date.getDate() === 15 ? ' ' + a : ''; })
      .replace(/\bRepet\.?\s+/g, '').replace(/\s*Semel dicitur\./g, '').replace(/\bChorus:\s*/g, '')
      .replace(/\s{2,}/g, ' ').trim();
  }
  // the chant's source on the sheet by its book and chapter only ("Ps. 44; 5.11" → "Ps. 44", "1 Cor. 5, 7" → "1 Cor. 5")
  function sheetRef(r) { var m = /^(.*?\D)\s*(\d+)/.exec(r || ''); return m ? m[1].replace(/[\s,;:]+$/, '') + ' ' + m[2] : (r || ''); }
  function sheetCommon(di) { return /^C\d/.test(S.key) && di && di.key === S.key && !!di.la; }
  // a weekday that takes the Sunday's Mass is a feria (its rank, js/app.js dayInfo, as js/today.js names it): say so
  function sheetTitle() {
    var t = feastEnglish(), di = {}; try { di = A.dayInfo(S.date) || {}; } catch (e) {}
    // (or the Sunday's Mass chosen in place of the day's feast, R. 270 a)
    if (sheetCommon(di)) return A.clean ? A.clean(di.la) : di.la;   // a feast said from a Common: its own name (as the calendar gives it)
    return S.date.getDay() !== 0 && /(^|\s)Sunday\b/.test(t) && (/^Feria|feria/.test(di.rank || '') || (di.key && di.key !== S.key)) ? 'Feria · Mass of the ' + t : t;
  }
  function buildSheet(seq) {
    curCols = 1;
    var SH = function (t, ref) { U(el('p', {class: 's-h'}, [el('b', {text: t}), ref ? el('span', {class: 's-ref', text: ref}) : '']), {keep: true}); };
    // facing columns cut into few, long rows, so that a shorter Latin is not left with gaps under each of its paragraphs
    var TXT = function (la, en) { if (SL === 'both') pair(la || '', en || '', {size: 760, lop: 0.12}); else paraEn(en || la || ''); };
    var inc = (function () { var i0 = seq.filter(function (x) { return x.t === 'chant' && x.p === 'in'; })[0]; var t = i0 && (TX['c:' + (i0.c.id || '')] || i0.c.vtext || ''); return t ? t.split(/\s+/).slice(0, 3).join(' ').replace(/[,.:;*]+$/, '') : ''; })();
    var col = A.massColor ? A.massColor(S.key, S.date) : '';
    setTimeout(function () {   // the file's name and the bar, as the sheet's own title
      document.title = BOOK_NAME + ' — ' + sheetTitle() + ' ' + iso(S.date);
      var bt = document.querySelector('.b-bar-t'); if (bt) bt.textContent = BOOK_NAME + ' · ' + sheetTitle() + ' · ' + dateLine(S.date);
    }, 0);
    U(el('div', {class: 's-title'}, [el('div', {class: 's-cr', 'aria-hidden': 'true', text: '✠'}), el('div', {class: 's-t1', text: 'Traditional Latin Mass · Dominican Rite'}),
      el('div', {class: 's-t2', text: sheetTitle()}),
      el('div', {class: 's-t3'}, ['Mass Proper · ' + dateLine(S.date) + ' · ' + (function () { var di = {}; try { di = A.dayInfo(S.date) || {}; } catch (e) {} return sheetCommon(di) ? feastEnglish() + ' · ' : ''; })() + 'Mass ', inc ? el('i', {text: inc}) : '', col ? ' · ' + String(col).toLowerCase() : ''])]), {keep: true});
    var NAME = {in: 'Introit', gr: 'Gradual', al: 'Alleluia', tr: 'Tract', se: 'Sequence', of: 'Offertory', co: 'Communion'};
    var ORN = {or: 'Collect', se: 'Secret', pc: 'Postcommunion', sp: 'Prayer over the people'};
    seq.forEach(function (it) {
      if (it.t === 'chant') {
        var c = it.c, id = c.id;
        var la = id ? TX['c:' + id] || '' : c.vtext || '', en = id ? chantEn(id) : c.ven || '';
        if (!la && !en) return;
        var fw = feastWord(la, en); la = sheetRubrics(fw[0]); en = sheetRubrics(fw[1]);
        SH(NAME[it.p] || PART_EN[it.p] || it.p, id ? sheetRef(chantRef(id)) : ''); TXT(la, en); return;
      }
      if (it.t === 'oratio' && it.inter) { SH('Collect'); TXT(it.inter.la, it.inter.en); return; }
      if (it.t === 'oratio' && it.extra) {
        var my = A.moreText(it, false);
        var ct = it.p && it.p.title || '';
        U(el('p', {class: 's-com', text: /^Commemorati/i.test(ct) ? ct : 'Commemoration' + (ct ? (/^(of|for|the|against|in|at|on|to)\b/i.test(ct) ? ' ' : ' of ') + ct : '')}), {keep: true});
        TXT(my.la, my.en); return;
      }
      if (it.t === 'oratio') { SH(ORN[it.k] || 'Prayer'); TXT(it.x[0], it.x[1]); return; }
      if (it.t === 'read') {
        var r = it.r, v = TX['r:' + r.ref] || ['', ''], h = readingHead(r), gos = r.type === 'Gospel';
        var laT = v[0] || '', enT = v[1] || '';
        var la2 = (h.open && laT.toLowerCase().indexOf(h.open.toLowerCase().replace(/[:.]/g, '').trim()) !== 0 ? h.open + ' ' : '') + laT;
        var en2 = (h.openEn && enT.toLowerCase().indexOf(h.openEn.toLowerCase().replace(/[:.]/g, '').trim()) !== 0 ? h.openEn + ' ' : '') + enT;
        SH(gos ? 'Gospel' : r.type === 'Lesson' ? 'Lesson' : 'Epistle', shortRef(r.ref)); TXT(la2, en2); return;
      }
      if (it.t === 'pref') {
        var name = A.prefaceOf(S.key, S.date); if (!name) return;
        var P = A.prefaceText(name, S.key, S.date); SH('Preface', P.name); TXT(P.la, P.tr); return;
      }
    });
  }
  function buildCong(seq) {
    curCols = 1;
    var did = {}, LOW = S.ordo === 'low', SUNG = !LOW && !!S.ordo;
    var DV = '℣. The Lord be with you. ℟. And with thy spirit. Let us pray.';
    rubric('The postures given (All stand, All kneel …) are the customary ones: the Dominican books give none for the people.');
    var pairLines = function (k) {
      var s = ordoLines(k); if (!s) return;
      s.lines.forEach(function (l) {
        if (l.r) { rubric(l.r); return; }
        // a proper last Gospel (Rubr. gen. XVI.2): in full, or its reference where the 1933 text is not in the data
        if (l.read) { if (l.r33 && l.r33.la) pair(A.rubPlain(l.r33.la), A.rubPlain(l.r33.en || '')); else rubric('The Gospel: ' + shortRef(l.read) + '.'); return; }
        pair(l.la, l.en, {mk: lineMark(l), mkEn: lineMark(l, true)});
      });
      return s;
    };
    // the Asperges, in Latin and English (data/ordinary.js), then the day's processions
    if (ORD && ORD.as && S.ordo !== 'low' && window.ORDINARY) {
      var av = /^Vidi/.test(ordName(ORD.as)) ? ORDINARY.vidi : ORDINARY.as;
      heading((av === ORDINARY.vidi ? 'Vidi aquam' : 'Asperges me') + ' · The Sprinkling with Holy Water', null);
      posture('All stand');
      rubric('Before the principal Mass on Sundays the priest sprinkles the altar, the ministers and the people with holy water, while the choir sings:');
      pair(av.la, av.en);
    }
    extrasBefore();
    seq.forEach(function (it, n) {
      if (it.t === 'hwtext') { hwCong(it.s); return; }
      if (it.t === 'hw') { hw59(it.s, 'cong'); return; }
      if (it.t === 'ordo') {
        var k = it.k;
        if (k === 'foot' && it.ash60 && it.ash60 !== 'c' && window.ASHES && ASHES.foot60r) { heading('At the Altar', null); posture('All kneel'); rubric((it.ash60 === 'cx' ? ASHES.foot60c : ASHES.foot60r).r); return; }   // 1960: Ash Wednesday (M65 p. 41), Candlemas after the procession (p. 382)
        if (k === 'foot') { heading('Prayers at the Foot of the Altar', null); art('init_last_supper', {size: 'small'}); posture('All kneel'); rubric(LOW ? 'The priest and the server say the preparatory prayers at the foot of the altar. In the Dominican rite there is no Psalm 42; the confession is short.' : 'While the choir sings the Introit, the priest and ministers say the preparatory prayers at the foot of the altar. In the Dominican rite there is no Psalm 42; the confession is short.'); pairLines('foot'); return; }
        if (k === 'collect' && SUNG) { heading('Collect · Oratio', 'Modus respondendi · p. 146*'); posture('All stand'); chant(A.findKyriale('Ad Orationes I'), {noDrop: true}); congEn(DV); return; }
        if (k === 'gospel' && SUNG) {
          heading('At the Gospel · Ad Evangelium', 'Modus respondendi · p. 147*'); posture('All stand');
          var ev = EVANGELIST();
          chant(A.findKyriale('Ad Evangelium'), {noDrop: true, fix: function (b) {
            var r = {'Matthǽum': 'Mat(h)thǽ(g)um.(g)', 'Marcum': 'Mar(g)cum.(g)', 'Lucam': 'Lu(g)cam.(g)', 'Joánnem': 'Jo(h)án(g)nem.(g)'}[ev];
            return r ? b.replace('Lu(g)cam.(g)', r) : b;
          }});
          congEn('℣. The Lord be with you. ℟. And with thy spirit. ℣. The continuation of the holy Gospel … ℟. Glory be to thee, O Lord.');
          return;
        }
        if (k === 'collect') { heading('Collect · Oratio', null); posture('All stand'); pair('℣. Dóminus vobíscum. ℟. Et cum spíritu tuo. Orémus.', '℣. The Lord be with you. ℟. And with thy spirit. Let us pray.'); return; }
        if (k === 'collectEnd' || k === 'offertoryEnd' || k === 'postEnd' || k === 'chalice' || k === 'gospel' || k === 'offerDial') {
          if (k === 'offerDial') { if (SUNG) { chant(A.findKyriale('Ad Orationes I'), {noDrop: true}); congEn(DV); } else pair('℣. Dóminus vobíscum. ℟. Et cum spíritu tuo. Orémus.', '℣. The Lord be with you. ℟. And with thy spirit. Let us pray.'); }
          return;
        }
        if (k === 'afterGospel') { rubric('The sermon may follow; all sit.'); return; }
        if (k === 'offertory') { heading('The Offertory', null); posture('All sit'); pairLines('offertory'); return; }
        if (k === 'canon') {
          heading('The Canon of the Mass', null); art('crucifixion_arch'); posture('All kneel'); rubric('The priest says the Canon in silence.');
          var s = ordoLines('canon');
          s.lines.forEach(function (l) { if (!l.r) pair(l.la, l.en, {cls: /^(Hoc est enim|Hic est enim)/.test(l.la) ? 'cons' : ''}); });
          return;
        }
        if (k === 'pater') {
          heading('Pater noster', SUNG ? 'Modus respondendi · p. 148*' : null); pairLines('pater');
          if (SUNG) { rubric('Sung:'); chant(A.findKyriale('Ad Pater noster'), {noDrop: true}); congEn('℣. And lead us not into temptation. ℟. But deliver us from evil.'); chant(A.findKyriale('Ad Pax Domini'), {noDrop: true}); congEn('℣. World without end. ℟. Amen. ℣. The peace of the Lord be always with you. ℟. And with thy spirit.'); }
          // both forms of the response: the choir sings it (Graduale O.P. 1928, p. 139*; the Missal's Appendix chant); at a Solemn
          // Mass the deacon and the other ministers also answer it in a low voice (M39 p. 44, De officio ministrorum n. 24; Joseph 17:28)
          if (!LOW) rubric(S.ordo === 'sung' ? 'At a Sung Mass the choir sings ℟. Sed líbera nos a malo (Graduale O.P. 1928, p. 139*).' : 'The choir sings ℟. Sed líbera nos a malo (Graduale O.P. 1928, p. 139*); the deacon and the other ministers answer it in a low voice (Missale O.P. 1939, p. 44, n. 24).');
          return;
        }
        if (k === 'communion') { heading(S.ordo === 'conv' ? 'Communion · Communio' : 'Communion of the Faithful', null); art('last_supper_arch', {size: 'small'}); posture('All kneel'); pairLines('communion'); return; }
        if (k === 'post' && SUNG) { heading('Postcommunion · Postcommunio', null); posture('All stand'); chant(A.findKyriale('Ad Orationes I'), {noDrop: true}); congEn(DV); return; }
        if (k === 'rCr') return;   // the priest's own rubric for the Credo (data/ordo.js): nothing for the people
        if (k === 'post') { heading('Postcommunion · Postcommunio', null); posture('All stand'); pair('℣. Dóminus vobíscum. ℟. Et cum spíritu tuo. Orémus.', '℣. The Lord be with you. ℟. And with thy spirit. Let us pray.'); return; }
        if (k === 'dismiss') { heading('Dismissal and Blessing', null); pairLines('dismiss'); return; }
        // a proper last Gospel (1939, Rubr. gen. XVI.2, M39 pp. 54-55; js/app.js lastGospelOf39): its reference, no St John
        if (k === 'end') {
          var lg = !R.requiem && A.lastGospelOf39 ? A.lastGospelOf39() : null;
          if (lg) { heading('Last Gospel', shortRef(lg.g.ref)); posture('All stand'); }
          else { heading('Last Gospel', 'John 1, 1-14'); art('st_john_arch', {size: 'small'}); posture('All stand; kneel at Et Verbum caro factum est'); }
          pairLines('end'); return;
        }
        pairLines(k);
        return;
      }
      // a Collect between the lessons (1939 Ember days; js/app.js drawInter): it has no it.x (the booklet stopped on Quad1w)
      if (it.t === 'oratio' && it.inter) {
        var xi = it.inter, PE = {'Dóminus vobíscum.': 'The Lord be with you.', 'Orémus.': 'Let us pray.', 'Flectámus génua.': 'Let us kneel.', 'Leváte.': 'Arise.'};
        if (/Flectámus/.test(xi.pre || '')) posture('All kneel at Flectámus génua, and rise at Leváte');
        ((xi.pre || '').match(/[^.]+\./g) || []).forEach(function (s0) { var s1 = s0.trim(); pair(s1 === 'Dóminus vobíscum.' ? '℣. Dóminus vobíscum. ℟. Et cum spíritu tuo.' : s1, s1 === 'Dóminus vobíscum.' ? '℣. The Lord be with you. ℟. And with thy spirit.' : PE[s1] || ''); });
        pair(xi.la || '', xi.en || ''); pair('℟. Amen.', '℟. Amen.');
        return;
      }
      if (it.t === 'oratio' && it.extra) {
        var my = A.moreText(it, false);
        if (it.extra === 2) pair('Orémus.', 'Let us pray.');
        pair(my.la, my.en); if (it.last) pair('℟. Amen.', '℟. Amen.');
        return;
      }
      if (it.t === 'oratio') {
        if (it.k === 'se') { heading('Secret · Secreta', null); }
        if (it.k === 'or' && A.flectamusDay(S.key, S.date)) { posture('All kneel at Flectámus génua, and rise at Leváte'); pair('Orémus. ℣. Flectámus génua. ℟. Leváte.', 'Let us pray. ℣. Let us kneel. ℟. Arise.'); }
        if (it.k === 'sp') { heading('Prayer over the People · Oratio super populum', null); posture('All bow'); pair('Orémus. ℣. Humiliáte cápita vestra Deo.', 'Let us pray. ℣. Bow down your heads before God.'); }
        pair(it.x[0], it.x[1]); pair('℟. Amen.', '℟. Amen.');
        return;
      }
      if (it.t === 'chant') {
        var p = it.p, id = it.c.id;
        // a proper given as the Missal's text (no Dominican melody): its Latin with the English (data/masses.js vtext / ven)
        if (!id) { if (it.c.vtext) { heading(PART_EN[p] ? PART_EN[p] + ' · ' + PART_LA[p] : (PART_LA[p] || p), ''); pair(it.c.vtext, it.c.ven || ''); } return; }
        if ((p === 'gr' || p === 'al' || p === 'tr') && did.grad) { pair(TX['c:' + id] || '', chantEn(id)); return; }
        var title = p === 'gr' || p === 'al' || p === 'tr' ? 'Gradual and Alleluia · Responsorium' : (PART_EN[p] + ' · ' + PART_LA[p]);
        if (p === 'gr' || p === 'al' || p === 'tr') did.grad = true;
        heading(p === 'co' ? 'Communion Antiphon · Communio' : title, chantRef(id));
        var a = {in: 'init_g_dominic', gr: 'catherine_arch', of: 'peter_martyr_arch'}[p];
        if (a) art(a, {size: 'small'});
        if (POSTURE[p]) posture(POSTURE[p]);
        pair(TX['c:' + id] || '', chantEn(id));
        return;
      }
      if (it.t === 'ord') {
        // only the parts of the Ordinary said today (no Gloria or Credo where the rubrics have none: as the choir's book)
        if (it.k !== 'it' && ORD && !ORD[it.k]) return;
        var low = ordoLines(it.k + 'Low');
        if (it.k === 'it') {
          var dw = window.ORDINARY && ORDINARY[R.requiem ? 'req' : R.dismiss === 'ben' ? 'ben' : ORD.it && /Ite IV/.test(ordName(ORD.it)) ? 'itePasch' : 'ite'];
          if (SUNG && ORD && ORD.it) {
            heading('Dóminus vobíscum', 'Modus respondendi, In fine · p. 146*'); chant(A.findKyriale('Ad Orationes II'), {noDrop: true}); congEn('℣. The Lord be with you. ℟. And with thy spirit.');
            heading(dw ? dw.la_name : 'Ite, missa est', ordSub(ORD.it));
            chant(ORD.it, {part: null, fix: A.dismissGabc ? function (b) { return A.dismissGabc(b, R.dismiss === 'ben'); } : null});
            if (dw) congEn(dw.en);
          } else if (dw) { heading(dw.la_name, null); pair(dw.la, dw.en); }
          return;
        }
        if (!low) return;
        if (SUNG && ORD && ORD[it.k]) {
          var nm = {ky: 'Kyrie', gl: 'Gloria', cr: 'Credo', sa: 'Sanctus', ag: 'Agnus Dei'}[it.k];
          heading(nm, ordSub(ORD[it.k]));
          if (it.k === 'sa') { art('sano_virgin_arch', {size: 'small'}); posture('All kneel'); }
          if (it.k === 'gl') { posture('All stand'); rubric('The celebrant intones Glória in excélsis Deo; all continue at Et in terra pax.'); }
          if (it.k === 'cr') { posture('All stand; kneel at Et incarnatus est'); rubric('The celebrant intones Credo in unum Deum; all continue at Patrem omnipoténtem.'); }
          chant(ORD[it.k], {part: null});
          congEn(low.lines.filter(function (l) { return !l.r; }).map(function (l) { return l.en; }).join(' '));
          return;
        }
        var name = {ky: 'Kyrie', gl: 'Gloria', cr: 'Credo', sa: 'Sanctus', ag: 'Agnus Dei'}[it.k];
        heading(name, null);
        if (it.k === 'sa') { art('sano_virgin_arch', {size: 'small'}); posture('All kneel'); }
        if (it.k === 'cr') posture('All stand; kneel at Et incarnatus est');
        low.lines.forEach(function (l) { if (!l.r) pair(l.la, l.en); });
        return;
      }
      if (it.t === 'read') { reading(it.r, true); return; }
      if (it.t === 'pref') { preface(); return; }
    });
    extrasAfter();
    creditsUnit();
  }

  // ================================================================== covers, credits
  function cover() {
    var d = S.date, name = feastEnglish(), la = feastLatin();
    if (ONLYOFF) return OFF && OFF.title ? officeCover(d, OFF.title, OFF.rank) : officeCover(d, name, la);   // (the day of the Office, not that of the Mass: a feast of the Office may have the Mass of the Sunday)
    var band = el('div', {class: 'c-band'}, [el('div', {class: 'c-date', text: dateLine(d)}), el('div', {class: 'c-feast', text: name}),
      el('div', {class: 'c-la', text: la}), el('div', {class: 'c-rank', text: rankLine()})]);
    var kids = [];
    if (BOOK === 'choir') {
      kids = [el('div', {class: 'c-top', text: 'Liber Chori'}), el('div', {class: 'c-sub', text: 'Propria et Ordinarium Missæ juxta ritum Sacri Ordinis Prædicatorum'}),
        coverArt('choir'), band];
      var toc = el('div', {class: 'c-toc', id: 'toc'});
      kids.push(toc);
      kids.push(el('div', {class: 'c-note', text: 'All chants from the Graduale juxta ritum Sacri Ordinis Prædicatorum (Rome, 1950)' + (Object.keys(PROC).length ? '; the processions from the Processionarium O.P. (Rome, 1913)' : '')}));
    } else if (BOOK === 'read') {
      kids = [el('div', {class: 'c-top', text: 'Lectiones'}), el('div', {class: 'c-sub', text: 'Epistola et Evangelium in cantu juxta ritum Sacri Ordinis Prædicatorum'}),
        coverArt('read'), band,
        el('div', {class: 'c-toc', id: 'toc'}),
        el('div', {class: 'c-note', text: 'The tones of the Processionarium O.P. (Rome, 1913), pp. 404-426'})];
    } else if (BOOK === 'priest') {
      kids = [el('div', {class: 'c-top', text: 'Missale'}), el('div', {class: 'c-sub', text: 'Ordo et Proprium Missæ juxta ritum Sacri Ordinis Prædicatorum'}),
        coverArt('priest'), band,
        el('div', {class: 'c-toc', id: 'toc'})];
    } else {
      kids = [el('div', {class: 'c-top', text: S.key === 'Quad6f' ? 'Holy Week' : 'Holy Mass'}), el('div', {class: 'c-sub', text: 'according to the Rite of the Order of Preachers'}),
        coverArt('cong'), band,
        el('p', {class: 'c-intro', text: introText()})];
    }
    return el('div', {class: 'b-cover'}, kids);
  }
  // the long and short notes chosen in Settings (js/jandel.js): said once, where the books are named
  function jandel1862() { try { return localStorage.getItem('chantRhythm') === '1862' ? ', with long and short notes as in the books of 1862 (where a chant is not in ours, by their habit)' : ''; } catch (e) { return ''; } }
  // the cover of a booklet of the Hours alone: what it is, the day, the Hours in it, the books it is from
  function officeCover(d, name, la) {
    var hrs = OHALL.map(function (h) { return HLA[h] || h; }).join(' · ');
    var band = el('div', {class: 'c-band'}, [el('div', {class: 'c-date', text: dateLine(d)}), el('div', {class: 'c-feast', text: name}),
      el('div', {class: 'c-la', text: la}), el('div', {class: 'c-rank', text: hrs})]);
    var src = OFFICE === '1909' ? 'Breviarium juxta ritum S. Ordinis Prædicatorum (Cormier, 1909)' : 'Breviarium and Antiphonarium S. Ordinis Prædicatorum (before 1955)';
    var chantNote = /[?&]och=0\b/.test(location.search) ? '' : '; the chant from the Antiphonarium O.P. (1933)' + jandel1862();
    if (BOOK === 'cong') {
      var hEn = OHALL.map(function (h) { return HNAME[h] || h; });
      var list = hEn.length > 1 ? hEn.slice(0, -1).join(', ') + ' and ' + hEn[hEn.length - 1] : hEn[0] || 'the Hours';
      return el('div', {class: 'b-cover'}, [el('div', {class: 'c-top', text: 'The Divine Office'}), el('div', {class: 'c-sub', text: 'according to the Rite of the Order of Preachers'}),
        coverArt('cong'), band,
        el('p', {class: 'c-intro', text: 'This booklet gives ' + list + ' of ' + name + ' in Latin' + (TRANS === 'none' ? '' : ', with an English translation') + '. Text from the ' + src + chantNote + '.'})]);
    }
    return el('div', {class: 'b-cover'}, [el('div', {class: 'c-top', text: BOOK === 'priest' ? 'Officium Divinum' : 'Liber Chori'}),
      el('div', {class: 'c-sub', text: (BOOK === 'priest' ? 'Horæ Canonicæ' : 'Horæ Canonicæ in cantu') + ' juxta ritum Sacri Ordinis Prædicatorum'}),
      coverArt(BOOK === 'priest' ? 'priest' : 'choir'), band,
      el('div', {class: 'c-toc', id: 'toc'}),
      el('div', {class: 'c-note', text: 'Text from the ' + src + chantNote + '.'})]);
  }
  function introText() {
    var bits = [];
    if (FIX[S.key] && S.key === 'S1112') return 'Today the Order of Preachers keeps in one feast all its saints and blessed: the friars, nuns, sisters and laity who followed St Dominic in preaching the Gospel for the salvation of souls. The Mass takes its chants from the feast of All Saints; the Collect, Epistle and Gospel are proper to the day, and the Preface is that of our Holy Father St Dominic.';
    bits.push('This booklet gives the whole ' + (S.key === 'Quad6f' ? 'solemn liturgy' : formEn().toLowerCase()) + ' of ' + feastEnglish() + ' in Latin' + (TRANS === 'none' ? '.' : TRANS === 'below' ? ', with an English translation under it.' : ', with an English translation beside it.'));
    var pre = XTR.filter(function (x) { return x.proc && !x.after; }).map(function (x) { return x.en.replace(/,? before Mass.*$/, '').replace(/^The /, 'the '); });
    if (pre.length) bits.push('Before Mass: ' + pre.join('; ') + '.');
    var pn = A.prefaceOf(S.key, S.date); if (pn && window.PREFACES && PREFACES[pn]) bits.push('The Preface is ' + PREFACES[pn].en.replace(/^Preface/, 'the Preface') + '.');
    if (S.key !== 'Quad6f') bits.push(R.gloria ? 'The Gloria is sung' + (R.credo ? ' and the Creed is said.' : '; there is no Creed.') : 'There is no Gloria' + (R.credo ? ', but the Creed is said.' : ' and no Creed.'));
    return bits.join(' ');
  }
  function creditsUnit() {
    if (SET) return;   // (the set prints one page of credits for the whole week)
    var t = [
      ['Texts', 'Order of Mass and rubrics after the Missale juxta ritum Sacri Ordinis Prædicatorum (Rome, 1939); proper texts from the Graduale O.P. (1950) and the St Dominic Missal (1959), its English of the prayers corrected where it did not say what the Latin says; Epistle and Gospel from the Vulgate, in English from the Douay-Rheims Bible. The English of the chants is the Douay-Rheims where the chant is Scripture; other English translations are AI translations, not yet checked by a human translator.'],
      ['Chant', 'Graduale juxta ritum Sacri Ordinis Prædicatorum (Rome, 1950), GABC from GregoBase; the priest’s chants (Preface, Pater noster, Pax) transcribed from the Missale O.P., Appendix' + jandel1862() + '. Engraved with Exsurge.'],
      ['Art', 'All images public-domain works from the open-access collection of The Art Institute of Chicago (CC0): Neri da Rimini, antiphonary leaves with St Dominic and the angel in initials (c. 1300); G. B. Tiepolo, Virgin and Child with SS Dominic and Hyacinth; Lo Spagna, St Catherine of Siena; A. Vivarini, St Peter Martyr; Sano di Pietro, Virgin and Child with saints and angels; A. Dürer, The Last Supper; M. Raimondi, St Paul preaching; J. de Gheyn II, St Matthew; P. Farinati, St John; Giovanni di Paolo’s circle, Crucifixion; a French prayer-book leaf (c. 1500) for the Canon border.'],
      ['Please note', 'This is to be used for private devotion and as a useful resource, not as an authoritative liturgical text. Please consult actual liturgical texts if celebrating the Dominican rite. A private project, not affiliated with the Order of Preachers. Liturgical books of the Order: Dominican Liturgy Publications (lulu.com/spotlight/athompsonatdsptdotcom).'],
      ['Edition', (STYLE === 'disegno' ? 'Set in EB Garamond.' : 'Set in EB Garamond. Colours of Providence College: Providence Black and Providence Gold.') + ' Generated by dominicanrite.com for ' + dateLine(S.date) + '.']];
    if (STYLE === 'disegno') t[2] = ['Art', 'Prints and drawings of the masters, all public-domain works from the open-access collection of The Art Institute of Chicago (CC0): L. Giordano, Vision of St Dominic; B. Spranger, St Dominic Reading; L. Sabbatini, Head of St Dominic; Raphael, The Last Supper; M. Schongauer, Christ Blessing; B. Baldini, The Prophet Moses; F. Barocci, The Annunciation; G. Calandrucci, An Angel Appearing to St Dominic; A. Dürer, Calvary; P. Farinati, St John the Evangelist.'];
    U(el('div', {class: 'b-credits'}, [el('div', {class: 'b-title', text: 'Credits & Sources'}), el('div', {class: 'cr-rule'})].concat(t.map(function (x) { return el('p', null, [el('b', {text: x[0] + '. '}), x[1]]); }))), {brk: 'bottom'});
  }

  // ================================================================== pagination
  // ---- cutting a paragraph between two columns (Joseph, 3 Dec 2026: the booklets "should be dynamic, when things get
  // added on everything should fit together nicely"): a paragraph, or a Latin–English pair, is cut at a word so that a
  // column is filled; neither piece is left with fewer than two lines
  var NOSPLIT = params.get('nosplit') === '1', DBG = params.get('dbg') === '1';   // (a test switch: the layout without cut paragraphs)
  function cutWords(n, k, tail) {
    var c = n.cloneNode(true), seen = 0, walk = document.createTreeWalker(c, NodeFilter.SHOW_TEXT), t, list = [];
    while ((t = walk.nextNode())) list.push(t);
    list.forEach(function (tn) {
      var toks = tn.data.match(/\s*\S+\s*|\s+/g) || [], keep = [], rest = [];
      toks.forEach(function (w) { if (/\S/.test(w)) seen++; (seen <= k && !(seen === k + 1) ? keep : rest).push(w); });
      tn.data = tail ? rest.join('') : keep.join('');
    });
    if (tail) Array.prototype.forEach.call(c.querySelectorAll('.lettrine, .b-mk'), function (x) { x.remove(); });
    return c;
  }
  function countWords(n) { return (n.textContent.match(/\S+/g) || []).length; }
  function outerH(n) { var cs = getComputedStyle(n); return Math.ceil(n.getBoundingClientRect().height + parseFloat(cs.marginTop) + parseFloat(cs.marginBottom)); }
  function splittable(u) {
    var n = u.n, c = n.classList; if (!c || u.chant || n.querySelector('img, svg')) return false;
    if (n.tagName === 'P' && c.contains('b-p') && !c.contains('short')) return true;
    return c.contains('b-pair') && n.children.length >= 1 && Array.prototype.every.call(n.children, function (x) { return x.tagName === 'P'; });
  }
  function splitUnit(u, avail) {
    var n = u.n, par = n.parentNode; if (!par) return null;
    var lh = parseFloat(getComputedStyle(n.tagName === 'P' ? n : n.children[0]).lineHeight) || 18;
    if (avail < 2 * lh + 4 || u.h < 4 * lh) return null;
    var probe = function (x) { par.insertBefore(x, n.nextSibling); var hh = outerH(x); x.remove(); return hh; };
    var best = function (node, fit) {   // the most words of node that keep fit() true
      var N = countWords(node), lo = 1, hi = N - 1, k = 0;
      while (lo <= hi) { var m = (lo + hi) >> 1; if (fit(m)) { k = m; lo = m + 1; } else hi = m - 1; }
      return k;
    };
    var A, B;
    if (n.tagName === 'P') {
      var k = best(n, function (m) { return probe(cutWords(n, m, false)) <= avail; });
      if (!k) return null;
      // a single line left over goes over with the line before it (no widow)
      if (probe(cutWords(n, k, true)) < 2 * lh) {
        var N0 = countWords(n), k2 = k;
        while (k2 > 1 && probe(cutWords(n, k2, true)) < 2 * lh) k2 -= Math.max(1, Math.round(N0 / 60));
        k = k2;
      }
      A = cutWords(n, k, false); B = cutWords(n, k, true);
    } else {
      var ks = Array.prototype.map.call(n.children, function (ch, ci) {
        return best(ch, function (m) { var r = n.cloneNode(true); r.replaceChild(cutWords(ch, m, false), r.children[ci]); Array.prototype.forEach.call(r.children, function (o, oi) { if (oi !== ci) o.textContent = ''; }); return probe(r) <= avail; });
      });
      if (ks.every(function (k0) { return !k0; })) return null;
      A = n.cloneNode(false); B = n.cloneNode(false);
      Array.prototype.forEach.call(n.children, function (ch, ci) { A.appendChild(cutWords(ch, ks[ci], false)); B.appendChild(cutWords(ch, ks[ci], true)); });
    }
    A.style.textAlignLast = 'justify'; Array.prototype.forEach.call(A.children, function (x) { if (x.tagName === 'P') x.style.textAlignLast = 'justify'; });
    B.classList.add('cont');
    var hA = probe(A), hB = probe(B);
    if (hA > avail || hA < 2 * lh || hB < 2 * lh) return null;
    par.insertBefore(B, n.nextSibling); par.replaceChild(A, n);
    var ub = {n: B, keep: u.keep, tight: u.tight, brk: '', sect: null, toc: null, id: u.id + 's', h: hB};
    u.n = A; u.h = hA; u.keep = false;
    return ub;
  }
  // a picture at the end of a section where a column is left mostly empty (Disegno)
  var TAIL = ['pd/aic81258', 'pd/aic3852', 'pd/aic45447', 'pd/aic68', 'pd/aic6993', 'pd/aic55565', 'pd/aic4214', 'pd/aic7076'];
  function tailPiece(root, avail, width) {
    if (STYLE !== 'disegno') return null;
    var used = {}; Array.prototype.forEach.call(document.querySelectorAll('.b-page img, .b-measure img'), function (im) { used[(im.getAttribute('src') || im.getAttribute('data-src') || '').replace(/^art\/|\.jpg$/g, '')] = 1; });
    var f = TAIL.filter(function (x) { return !used[x]; })[0]; if (!f) return null;
    var dm = PD_DIMS[f.replace('pd/', '')], hMax = Math.min(avail - 40, 105 * MM), w = Math.min(width * 0.62, hMax * dm[0] / dm[1]);
    if (w < 30 * MM) return null;
    var n = plate(f, 'tail'); n.firstChild.style.width = Math.round(w) + 'px';
    n.style.marginTop = Math.max(0, Math.round((avail - w * dm[1] / dm[0]) / 2 - 20)) + 'px';
    return n;
  }
  function paginate(root, measure) {
    // the measuring area must have the width of the column each unit is laid in
    var pages = [], page = null, col = null, colsLeft = 0, h = 0, cap = 0, sect = (BOOK === 'priest' && !BIG ? 'two' : 'one');
    var geom = function () {
      if (sect === 'two') return {cols: 2, w: G.colW, h: G.bodyH};
      if (sect === 'canon') return {cols: CANON.cols || 1, w: CANON.w, h: CANON.h};
      return {cols: 1, w: G.bodyW, h: G.bodyH};
    };
    var newPage = function () {
      var g = geom();
      page = el('div', {class: 'b-page ' + (sect === 'canon' && CANON_ORN ? 'canon' : 'std') + (sect === 'two' || (sect === 'canon' && !CANON_ORN) ? ' two' : '') + (sect === 'canon' && !CANON_ORN ? ' canon-plain' : '')});
      if (sect === 'canon' && CANON_ORN) page.classList.add((pages.length + 2) % 2 ? 'odd' : 'even');
      var body = el('div', {class: 'b-body'}); page.appendChild(body);
      page._body = body; pages.push(page); root.appendChild(page);
      colsLeft = g.cols; newCol();
    };
    // the height the column's text really takes, as laid out on the page
    var realH = function () { var lc = col.lastChild; if (!lc || !lc.getBoundingClientRect) return h;
      return Math.ceil(lc.offsetTop + lc.offsetHeight - col.offsetTop + (parseFloat(getComputedStyle(lc).marginBottom) || 0)); };
    var newCol = function () {
      if (colsLeft <= 0) { newPage(); return; }
      colsLeft--;
      col = el('div', {class: 'b-col' + (sect === 'canon' ? ' in-canon' : '') + (sect === 'canon' && !CANON_ORN ? ' in-two' : '')}); page._body.appendChild(col); h = 0; cap = geom().h;
    };
    newPage();
    var i = 0;
    // speed-qol I (5 Dec 2026): the units are laid on the pages a few at a time, the browser getting its turn between the
    // batches (about 40 ms of work each): every unit placed is measured where it lies (realH), and a long booklet laid out
    // in one go froze a slow phone for eight seconds or more, and the builder's page with it (its frames share the page's
    // thread). The pages come out the same: only the waiting is cut up. (Each step places one unit or group; a step that
    // is done returns where the loop went on to the next unit.)
    var step = function () {
      var u = units[i];
      if ((u.brk === 'section' || u.brk === 'page') && h > 0 && STYLE === 'disegno') {
        // an empty column left on the page takes a picture; so does a column left more than a third empty
        if (colsLeft > 0) { var tp0 = tailPiece(root, cap, geom().w); if (tp0) { newCol(); col.appendChild(tp0); h = cap; } }
        else if (cap - h > cap * 0.38) { var tp = tailPiece(root, cap - h, geom().w); if (tp) { col.appendChild(tp); h = cap; } }
      }
      if (u.brk === 'section') { sect = u.sect || sect; if (h > 0 || colsLeft < geom().cols - 1 || page._body.childNodes.length > 1) { colsLeft = 0; newPage(); } else { page.remove(); pages.pop(); newPage(); } i++; return; }
      if (u.brk === 'page') { colsLeft = 0; newPage(); i++; return; }
      if (u.skip) { i++; return; }
      // the group of units that must stay together
      var j = i, gh = 0;
      while (true) { gh += units[j].skip ? 0 : units[j].h; if (!units[j].keep || j + 1 >= units.length || units[j + 1].brk) break; j++; }
      if (h > 0 && h + gh > cap) {
        // the booklet fits itself together (Joseph, 3 Dec 2026: "when things get added on everything should fit together
        // nicely"): rather than leave a large gap at the foot of a column, (1) a picture in the group is left out, then
        // (2) the group is cut after a paragraph or a line of chant (never after a heading, a rubric, a posture or a picture)
        var gap = cap - h, isRub = function (x) { return !!x && !!x.n.classList && x.n.classList.contains('b-rub'); };
        var lead = function (x, q) { var c = x.n.classList; if (!c) return false; if (isRub(x) && isRub(units[q + 1])) return false;   // a cut may fall between two rubrics
          return c.contains('b-head') || c.contains('b-rub') || c.contains('b-post') || c.contains('b-art') || c.contains('b-dia') || c.contains('b-hl') || c.contains('b-title') || c.contains('b-sub'); };
        if (gap > cap * 0.2) for (var q = i; q <= j; q++) if (units[q].art && !units[q].skip && h + gh - units[q].h <= cap) { units[q].skip = true; gh -= units[q].h; break; }
        if (h + gh > cap) {
          var k = i, kh = 0, last = -1;
          while (k <= j && h + kh + (units[k].skip ? 0 : units[k].h) <= cap) { kh += units[k].skip ? 0 : units[k].h; if (!units[k].skip && !lead(units[k], k)) last = k; k++; }
          if (gap > cap * 0.25 && last >= i && last < j && kh > gap * 0.5) {
            for (var m = i; m <= last; m++) { if (units[m].skip) continue; col.appendChild(units[m].n); units[m].page = pages.length; h += units[m].h; }
            i = last + 1; newCol(); return;
          }
          // the first unit that does not fit is cut, when it is a paragraph and the column would otherwise be left with a gap
          if (DBG) console.log('DBG', pages.length, units[i].n.textContent.slice(0, 30), 'gap', gap, 'cap', cap, 'k', k - i, 'j', j - i, 'split?', k <= j && splittable(units[k]));
          if (k <= j && gap > cap * 0.12 && !NOSPLIT && splittable(units[k])) {
            var before = 0; for (var m2 = i; m2 < k; m2++) before += units[m2].skip ? 0 : units[m2].h;
            var ub = splitUnit(units[k], cap - h - before);
            if (ub) {
              units.splice(k + 1, 0, ub);
              for (var m3 = i; m3 <= k; m3++) { if (units[m3].skip) continue; col.appendChild(units[m3].n); units[m3].page = pages.length; h += units[m3].h; }
              i = k + 1; newCol(); return;
            }
          }
          // a group taller than a column only keeps its first two units together
          if (gh > cap) { if (k - i < 2) newCol(); }
          else newCol();
        }
      }
      if (u.brk === 'bottom') { var sp = cap - h - u.h - 24; if (sp > 0) col.appendChild(el('div', {style: 'height:' + sp + 'px'})); }
      col.appendChild(u.n); u.page = pages.length; h += u.h;
      // what was measured apart must also fit in place: where the column, as laid out, runs past its foot, the unit
      // begins the next column (a measuring that differs from the page by a line, an image come late)
      if (u.brk !== 'bottom' && col.childNodes.length > 1) {
        var real = realH();
        if (real > cap + 2) { col.removeChild(u.n); newCol(); col.appendChild(u.n); u.page = pages.length; h = u.h; }
        else h = Math.max(h, real);
      }
      i++;
    };
    return new Promise(function (done, fail) {
      var run = function () {
        try {
          var t0 = Date.now();
          while (i < units.length) { step(); if (Date.now() - t0 > 40 && i < units.length) { breathe(run); return; } }
          done(pages);
        } catch (e) { fail(e); }
      };
      run();
    });
  }
  // the browser's turn between two batches of work: a message to itself, not a timer, because Safari slows the timers of a
  // frame that is out of sight to one a second (the builder's frames: js/bbuilder.js), where a message comes at once
  function breathe(f) {
    if (typeof MessageChannel !== 'function') { setTimeout(f, 0); return; }
    var ch = new MessageChannel(); ch.port1.onmessage = function () { ch.port1.onmessage = null; f(); }; ch.port2.postMessage(0);
  }
  function measureAll(area) {
    var widths = {one: G.bodyW, two: G.colW, canon: CANON.w}, sect = (BOOK === 'priest' && !BIG ? 'two' : 'one');
    units.forEach(function (u) {
      if (u.brk === 'section') { sect = u.sect; u.h = 0; return; }
      if (u.brk === 'page') { u.h = 0; return; }
      var box = el('div', {class: 'b-col ' + (sect === 'canon' ? 'in-canon' : '') + (sect === 'two' || (sect === 'canon' && !CANON_ORN) ? ' in-two' : ''), style: 'width:' + widths[sect] + 'px'});
      area.appendChild(box); box.appendChild(u.n);
    });
    // speed-qol I (5 Dec 2026): all are put in first, then all are measured: one layout of the measuring area, not one for
    // each unit (each unit stands alone in its own box, so what is beside it does not change its height)
    units.forEach(function (u) {
      if (u.brk === 'section' || u.brk === 'page') return;
      var cs = getComputedStyle(u.n);
      u.h = Math.ceil(u.n.getBoundingClientRect().height + parseFloat(cs.marginTop) + parseFloat(cs.marginBottom));
    });
  }
  // after drawing, every chant is cut into its lines, each a unit of its own
  function explodeChants() {
    var out = [];
    units.forEach(function (u, i) {
      if (!u.chant) { out.push(u); return; }
      var lines = Array.prototype.slice.call(u.n.querySelectorAll('.line'));
      if (!lines.length) { out.push(u); return; }
      lines.forEach(function (ln, k) {
        var w = el('div', {class: 'b-chant' + (k ? ' cont' : '')}); w.appendChild(ln);
        var nx = units[i + 1];
        out.push({n: w, keep: (k === 0 && lines.length > 1) || (k === lines.length - 1 && nx && nx.after), id: u.id + '_' + k, brk: ''});
      });
      // the last line keeps with a rubric that follows it
    });
    units = out;
  }

  // ================================================================== build
  // the set's contents for this day (js/hwset.js): the Hours, the rites of Holy Week by their sections, and where the Mass begins
  var OFF = null;
  function setOutline(seq, m0, m1) {
    var out = [], pg = function (u) { return u && u.page != null ? u.page : null; };
    units.forEach(function (u, i) { if (u.office) out.push({kind: 'hour', la: u.office[0], en: u.office[1], page: pg(u), i: i}); });
    var names = [];
    seq.forEach(function (it) { if (it.t === 'hwtext' && it.s && !it.s.cont && it.s.la) names.push([hwPlain(it.s.la), hwPlain(it.s.en || '')]); });
    var hit = {}, a = units.indexOf(m0), b = units.indexOf(m1);
    for (var i = a + 1; i < b; i++) {
      var u = units[i], t = u.n.classList && u.n.classList.contains('b-head') && u.n.querySelector('.b-title');
      if (!t) continue;
      names.forEach(function (nm, k) { if (!hit[k] && t.textContent.indexOf(nm[0]) >= 0) { hit[k] = 1; out.push({kind: 'rite', la: nm[0], en: nm[1], page: pg(u), i: i}); } });
    }
    var first = null; for (var j = a + 1; j < b && !first; j++) if (pg(units[j]) != null) first = units[j];
    if (first) out.push({kind: 'mass', page: pg(first), i: a + 1});
    return out.sort(function (a, b) { return a.i - b.i; });
  }
  function build(api) {
    A = api; D = api.D; S = api.state();
    // the Booklets tab: the builder (js/bbuilder.js) is drawn instead of a booklet
    if (BUILDER) { if (window.OPBuilder) OPBuilder.start(api, {extras: extrasOf}); return; }
    if (EMBED) document.body.classList.add('embed');
    if (PAPER === 'letter') {
      document.body.classList.add('paper-letter');
      document.head.appendChild(el('style', {text: '@page{size:letter;margin:0}'}));
    }
    if (BREV) {   // the Breviary's own page, and its text block, from G
      var mm = function (v) { return (v / MM).toFixed(2) + 'mm'; };
      document.head.appendChild(el('style', {text: '@page{size:' + mm(G.pageW) + ' ' + mm(G.pageH) + ';margin:0}' +
        // (above body.paper-letter's full Letter page in booklet.css: the Breviary and the Propers Sheet are half a Letter page)
        'html body .b-page.b-page{width:' + mm(G.pageW) + ';height:' + mm(G.pageH) + '}' +
        'html body .b-page.b-page .b-body{left:' + mm(G.side) + ';right:' + mm(G.side) + ';top:' + mm(G.top) + ';height:' + mm(G.bodyH) + ';gap:' + mm(G.gap) + '}'}));
    }
    if (!S.key) {   // the day's Mass is not on the site yet
      var r0 = document.getElementById('book'); if (r0) r0.innerHTML = '<p style="margin:3em auto;max-width:30em;text-align:center">Propers not available yet: this Mass is in the Missal, but its texts and chant are not on this site yet.</p>';
      tell({ready: true, pages: 0, none: true});
      return;
    }
    // votive Masses and Commons have no date of their own: print them for today
    if (!S.date) { S.date = new Date(); S.date.setHours(12, 0, 0, 0); }
    if (!S.ordo) S.ordo = params.get('ordo') || 'solemn';
    if (/^Quad6[hfs]?$/.test(S.key)) S.ordo = 'conv';   // Palm Sunday and the Triduum: the solemn conventual rite only (Joseph, 5 Dec 2026)
    M = D.masses[S.key]; R = api.rubricsOf(S.key, S.date); ORD = Object.assign({}, api.ordinaryIds());
    // the day's special rites kept in this booklet: those the builder ticked (x=<ids>), else those on by default
    var XALL = extrasOf(api), XP = params.get('x');
    XTR = XALL.filter(function (x) { return XP !== null ? XP.split(',').indexOf(x.id) >= 0 : x.on; });
    // the set with the Office of 1909: the Hours of Holy Thursday are that Office's, not the later Office printed with the rite
    if (OFFICE === '1909') XTR = XTR.filter(function (x) { return !x.office; });
    // the set: the Hours printed within a rite (Holy Thursday) only where chosen (xh=<letters> MLPTSNVC, the set's settings window)
    var XH = SET ? params.get('xh') : null;
    if (XH !== null) XTR = XTR.filter(function (x) {
      var h = x.office && /^Ad (Matutinum|Laudes|Horas|Completorium)/.exec(x.la);
      return !h || (h[1] === 'Horas' ? /[PTSN]/.test(XH) : XH.indexOf(h[1].charAt(0) === 'M' ? 'M' : h[1].charAt(0)) >= 0);
    });
    if (!xOn('asp')) ORD.as = null;
    document.title = BOOK_NAME + ' — ' + (SHEET ? sheetTitle() : feastEnglish()) + ' ' + iso(S.date);   // (the sheet's own title: the Advent Rorate, a Common's feast …)
    document.body.classList.add('bk-' + BOOK);
    var root = document.getElementById('book');
    root.innerHTML = '';
    var link = function (b) { var q = new URLSearchParams(location.search); q.set('b', b); q.delete('embed'); q.delete('print'); return '?' + q.toString() + location.hash; };
    // a phone (Joseph, 12 Dec 2026: "too many buttons, especially on this page"): the way back, the title, and one button
    // under the bar, which makes the PDF and then prints or saves it (makePdf); the pages fitted to the screen (fit)
    if (TOUCH && !EMBED) {
      var tb = el('div', {class: 'b-bar b-bar-m'}, [
        el('a', {class: 'b-bar-back', href: 'booklet.html' + location.hash, text: '‹ Booklets'}),
        el('span', {class: 'b-bar-t', text: BOOK_NAME + ' · ' + (SHEET ? sheetTitle() : feastEnglish()) + ' · ' + dateLine(S.date)}),
        el('span', {class: 'b-bar-s', id: 'bStatus', text: 'Laying out the pages…'})]);
      var go = el('div', {class: 'b-go'}, [el('button', {type: 'button', id: 'bGo', class: 'b-go-b', text: 'Preparing to print…', disabled: ''}),
        el('p', {class: 'b-go-n', id: 'bGoN', text: ''})]);
      document.body.appendChild(go); document.body.classList.add('bk-m');
      document.body.insertBefore(tb, document.body.firstChild);
      document.getElementById('bGo').addEventListener('click', function () { pdfFlow(); });
      // back where it came from (the Propers page, the Booklets page), else the Booklets page
      tb.querySelector('.b-bar-back').addEventListener('click', function (e) {
        var r = document.referrer; if (r && r.indexOf(location.origin) === 0 && history.length > 1) { e.preventDefault(); history.back(); }
      });
      if (/\/propers\.html/.test(document.referrer || '')) tb.querySelector('.b-bar-back').textContent = '‹ Propers';
    } else {
    var bar = el('div', {class: 'b-bar'}, [
      el('span', {class: 'b-bar-t', text: BOOK_NAME + ' · ' + (SHEET ? sheetTitle() : feastEnglish()) + ' · ' + dateLine(S.date)}),
      el('span', {class: 'b-bar-s', id: 'bStatus', text: 'Laying out the pages…'}),
      el('a', {href: 'booklet.html' + location.hash, text: 'Builder'}),
      el('a', {href: link('choir'), text: 'Choir'}), el('a', {href: link('priest'), text: 'Priest'}), el('a', {href: link('cong'), text: 'People'}), el('a', {href: link('read'), text: 'Readings'}),
      el('button', {type: 'button', id: 'bPdf', class: 'b-bar-pdf', text: 'Save PDF'}),
      el('button', {type: 'button', id: 'bPrint', text: 'Print'})]);
    document.body.insertBefore(bar, document.body.firstChild);
    document.getElementById('bPrint').addEventListener('click', function () { window.print(); });
    document.getElementById('bPdf').addEventListener('click', function () { pdfFlow(); });
    }
    var seq = api.massSequence(M, S.parts);
    var fonts = ['16px "EB Garamond"', 'italic 16px "EB Garamond"', '500 16px "EB Garamond"', '600 16px "EB Garamond"', '16px Versiculum'];
    Promise.all(fonts.map(function (f) { return document.fonts.load(f); })).then(loadProc).then(function () {
      // leave out what was not chosen: the chants before Mass (Ash Wednesday's ashes; at Candlemas they are in the procession,
      // pp. 66-72, unless it could not be read), and the rites of Holy Week left out
      seq = seq.filter(function (it) {
        if (it.t === 'chant' && it.p === 'pr') return S.key === 'S0202' ? xOn('proc-purificatio') && !PROC.purificatio : xOn('pr') || !XALL.some(function (x) { return x.id === 'pr'; });
        if (it.t === 'hwtext') { var hx = XALL.filter(function (x) { return x.hw === it.n; })[0]; return !hx || xOn(hx.id); }
        // propers only: no chant of the Ordinary, and of the fixed Order of Mass only the places of the Collect and Postcommunion
        // (their headings); Holy Week's own rites are proper and stay
        if (NOORD && it.t === 'ord') return false;
        if (NOORD && it.t === 'ordo' && it.k !== 'collect' && it.k !== 'post') return false;
        return true;
      }).map(function (it) {
        // the 1960 foot of the altar (data/ashes.js foot60): without the Confession only when the booklet prints the blessing
        // before the Mass (Ash Wednesday: M65 p. 41; Candlemas after the procession: p. 382); otherwise as on other days
        if (it.t !== 'ordo' || it.k !== 'foot' || !it.ash60) return it;
        if (it.ash60 === 1 && !xOn('pr')) return {t: 'ordo', k: 'foot'};
        if (it.ash60 === 'c') return xOn('proc-purificatio') ? {t: 'ordo', k: 'foot', ash60: 'cx'} : {t: 'ordo', k: 'foot'};
        return it;
      });
      return preload(seq);
    }).then(function () {
      if (!OFFICE || BOOK === 'read') return null;
      var load = function (src) { return new Promise(function (ok, no) { var sc = document.createElement('script'); sc.src = src; sc.onload = ok; sc.onerror = function () { no(new Error(src + ' could not be loaded')); }; document.head.appendChild(sc); }); };
      return (window.OfficeOP && OfficeOP.hour ? Promise.resolve() : load('js/chant.js').then(function () { return window.OPMassTones ? 0 : load('js/mtones.js'); }).then(function () { return window.OPTones ? 0 : load('js/tones.js'); }).then(function () { return load('js/office.js'); })).then(function () { return window.OPBookOffice ? 0 : load('js/bkoffice.js'); })
        .then(function () { return OPBookOffice.load(OFFICE, iso(S.date), OH, BOOK); }).then(function (o) { OFF = o; });
    }).then(function () {
      var kit = OFF && {U: U, el: el, heading: heading, rubric: rubric, para: para, pair: pair, section: function (s) { section(s); curCols = s === 'two' && !BIG ? 2 : 1; }, gabc: gabcInline, mark: mark, J: J, BOOK: BOOK, TRANS: TRANS, A: A, tocEntry: tocEntry};
      if (OFF) OFF.before(kit);
      var m0 = SET ? U(el('div', {class: 'b-mark'})) : null;   // (where the Mass and its rites begin and end, for the set's contents)
      if (ONLYOFF) { /* the Hours alone: no Mass between them */ } else if (SHEET) buildSheet(seq); else if (BOOK === 'choir') buildChoir(seq); else if (BOOK === 'priest') buildPriest(seq); else if (BOOK === 'read') buildRead(seq); else buildCong(seq);
      var m1 = SET ? U(el('div', {class: 'b-mark'})) : null;
      if (OFF) OFF.after(kit);
      var area = el('div', {class: 'b-measure'}), held = []; document.body.appendChild(area);
      // chants are drawn in the measuring area, at their column's width
      var sect = (BOOK === 'priest' && !BIG ? 'two' : 'one');
      units.forEach(function (u) {
        if (u.brk === 'section') sect = u.sect;
        if (u.chant) { var b = el('div', {class: 'b-col' + (sect === 'canon' ? ' in-canon' : '') + (sect === 'two' || (sect === 'canon' && !CANON_ORN) ? ' in-two' : '')}); b.style.width = ({one: G.bodyW, two: G.colW, canon: CANON.w})[sect] + 'px'; area.appendChild(b); b.appendChild(u.n); }
      });
      return Promise.all(pending).then(function () { return Promise.all(Array.prototype.map.call(document.images, function (im) { return im.complete ? 0 : new Promise(function (r) { im.onload = im.onerror = r; }); })); }).then(function () {
        explodeChants();
        // the drawn lines of chant are emptied while the pages are measured and laid out, and filled again once they are
        // (speed-qol I, 5 Dec 2026): a line's size is its frame's (its viewBox at the column's width: booklet.css .b-chant
        // .line svg), not what is drawn in it, so the pages break the same; but a line moved with its thousand copied notes
        // had them all styled again at every move (three quarters of a Priest's Missal's time on a phone). The hidden frame
        // that only checks the pages (CHECK) never fills them again.
        units.forEach(function (u) {
          if (u.n.querySelectorAll) Array.prototype.forEach.call(u.n.querySelectorAll('.line > svg'), function (sv) {
            var f = document.createDocumentFragment(); while (sv.firstChild) f.appendChild(sv.firstChild); held.push([sv, f]);
          });
        });
        measureAll(area);
        var cv = el('div', {class: 'b-page cover'}, [SHEET ? '' : cover()]);
        root.appendChild(cv);
        if (SHEET) cv.remove();   // (the sheet has no cover: its title is at the head of its first page)
        if (SET) { window.__bkCover = cv.cloneNode(true); cv.remove(); }
        return paginate(root, area);
      }).then(function (pages) {
        area.remove();
        if (!CHECK) held.forEach(function (x) { x[0].appendChild(x[1]); });
        // footers and contents
        var foot = (ONLYOFF ? (BOOK === 'cong' ? 'The Divine Office · ' : 'Officium · ') : ({choir: 'Choir Book · ', priest: 'Missale · ', read: 'Lectiones · '}[BOOK] || '')) + (ONLYOFF && OFF && OFF.title ? OFF.title : feastEnglish()) + (BOOK === 'cong' ? ' · ' + S.date.getDate() + ' ' + MONTHS[S.date.getMonth()] + ' ' + S.date.getFullYear() : '');
        if (SHEET) foot = 'Dominican Rite · dominicanrite.com · ' + feastEnglish();
        pages.forEach(function (p, i) { if (!p.classList.contains('canon')) p.appendChild(el('div', {class: 'b-foot'}, BIG ? [foot] : [foot, el('span', {class: 'dot', text: ' • '}), String(i + (SHEET ? 1 : 2))])); });
        // the Choir book layout: at the head of each page the part it is in (the last heading before or on it) and its number
        if (BIG) { var cur = ''; pages.forEach(function (p, i) {
          var hs = p.querySelectorAll('.b-head .b-title'), first = hs.length ? hs[0].textContent : '';
          var top = p.querySelector('.b-body') && p.querySelector('.b-body').firstElementChild;
          var lead = top && top.classList && (top.classList.contains('b-head') || (top.firstElementChild && top.firstElementChild.classList && top.firstElementChild.classList.contains('b-head')));
          var name = lead && first ? first : cur;
          if (hs.length) cur = hs[hs.length - 1].textContent;
          if (p.classList.contains('canon')) return;
          p.appendChild(el('div', {class: 'b-rh', style: 'left:' + (G.side / MM) + 'mm;right:' + (G.side / MM) + 'mm'}, [el('span', {text: name || feastLatin()}), el('span', {class: 'n', text: String(i + 2)})]));
        }); }
        if (!SET && window.OPBookOffice && OPBookOffice.refs) OPBookOffice.refs(document, function (pg) { var n = pages.indexOf(pg); return n < 0 ? 0 : n + 2; });   // the Hours' references to pages
        var toc = document.getElementById('toc');
        if (toc) {
          var rows = BOOK === 'choir' ? TOC : [];
          // (the readers' book: each reading named, "Lectio · Lectio prima", not a column of "Lectio")
          if (BOOK === 'priest' || BOOK === 'read') units.forEach(function (u) { if (u.n.classList && u.n.classList.contains('b-head')) { var sb = BOOK === 'read' && u.n.querySelector('.b-sub'), lb = u.n.querySelector('.b-title').textContent; if (sb && sb.textContent && sb.textContent.length < 48) lb = sb.textContent.indexOf(lb) === 0 ? sb.textContent : lb + ' · ' + sb.textContent; rows.push({label: lb, it: u}); } });
          rows.forEach(function (r) {
            var pg = r.it && r.it.page ? r.it.page + 1 : '';
            toc.appendChild(el('div', {class: 'toc-row'}, [el('span', {class: 'toc-l'}, [].concat(r.label)), el('span', {class: 'toc-p', text: String(pg)})]));
          });
          if ((BOOK === 'priest' || BOOK === 'read') && rows.length > 22) toc.classList.add('two');
        }
        if (SET) window.__bkOutline = setOutline(seq, m0, m1);
        document.getElementById('bStatus').textContent = (pages.length + (SHEET ? 0 : 1)) + ' pages · ready to print';
        document.body.classList.add('b-ready');
        if (EMBED || TOUCH) { fit(); window.addEventListener('resize', fit); }
        // the pages whose text runs past the foot of a column, for the builder's summary (Joseph, 4 Dec 2026)
        var over = [];
        Array.prototype.forEach.call(document.querySelectorAll('.b-page'), function (pg, pi) {
          var bad = Array.prototype.some.call(pg.querySelectorAll('.b-col'), function (c) { var lc = c.lastElementChild; return lc && lc.offsetTop - c.offsetTop + lc.offsetHeight > c.clientHeight + 4; });
          if (bad) over.push(pi + 1);
        });
        bindPages();
        tell({ready: true, pages: pages.length + (SHEET ? 0 : 1), over: over});
        // printed only when the pictures have come (at most 20 s), so that none prints blank on a slow phone
        // (a phone: the print window opens only from a tap, so the booklet asks for one: Joseph's iPhone, 12 Dec 2026)
        if (TOUCH && !EMBED) picturesIn(20000).then(function () { pdfFlow(); });   // the PDF made at once, ready for one tap
        else if (AUTOPRINT) picturesIn(20000).then(function () { setTimeout(function () { window.print(); }, 400); });
      });
    }).catch(function (e) { document.getElementById('bStatus').textContent = 'Error: ' + e.message; tell({error: e.message}); if (window.console) console.error(e); });
  }
  var TOUCH = !!(window.matchMedia && matchMedia('(pointer: coarse)').matches);

  // ---- The PDF made here, in the browser (Joseph, 12 Dec 2026: "It's still broken", a Propers Sheet printed from the iPhone
  // shrunk, half way down the sheet and split over two). Safari on the iPhone prints a web page inside margins of its own,
  // with the address and date at the head and foot, and does not let the page choose the paper: no layout survives that.
  // A PDF is printed as it is. So each printed sheet is drawn as it shows on the screen (modern-screenshot, at about
  // 220 dots to the inch) and put on a page of the paper chosen (a folded sheet as it is, landscape: Joseph, 12 Dec 2026,
  // the sheets turned onto upright pages showed sideways), and the pages are written out as a
  // PDF (pdfBytes: JPEG pictures, one to a page). Then the phone's share sheet: Print, or Save to Files.
  function loadScript(src) {
    return new Promise(function (ok, no) { var t = document.createElement('script'); t.src = src; t.onload = ok; t.onerror = no; document.head.appendChild(t); });
  }
  // the printed pieces: [{node, turn (1 a quarter turn clockwise, -1 the other way, 0 none), page [w, h] mm, box [x, y, w, h] mm}]
  function pdfPieces(root) {
    var LET = PAPER === 'letter', PW = LET ? 215.9 : 210, PH = LET ? 279.4 : 297;
    var sh = root.querySelectorAll('.b-sheet');
    if (sh.length) return Array.prototype.map.call(sh, function (n, i) {
      var w = n.offsetWidth / MM, h = n.offsetHeight / MM;   // landscape, as it is folded and read
      return {node: n, turn: 0, page: [w, h], box: [0, 0, w, h]};
    });
    return Array.prototype.map.call(root.querySelectorAll(':scope > .b-page, :scope > .b-ppage > .b-page'), function (n) {
      var w = n.offsetWidth / MM, h = n.offsetHeight / MM, k = Math.min(PW / w, PH / h);
      if (Math.abs(w - PW) < 1 && Math.abs(h - PH) < 1) k = 1;
      return {node: n, turn: 0, page: [PW, PH], box: [(PW - w * k) / 2, (PH - h * k) / 2, w * k, h * k]};
    });
  }
  // a PDF of JPEG pictures, one to a page: [{jpg: Uint8Array, px: [w, h], page: [w, h] mm, box: [x, y, w, h] mm (from the top left)}]
  function pdfBytes(pics, title) {
    var enc = new TextEncoder(), parts = [], off = 0, xref = [];
    function put(x) { var b = typeof x === 'string' ? enc.encode(x) : x; parts.push(b); off += b.length; }
    function obj(n, body, stream) { xref[n] = off; put(n + ' 0 obj\n' + body); if (stream) { put('\nstream\n'); put(stream); put('\nendstream'); } put('\nendobj\n'); }
    var pt = function (mm) { return (mm * 72 / 25.4).toFixed(3); }, hex = '';
    for (var i = 0; i < title.length; i++) hex += ('000' + title.charCodeAt(i).toString(16)).slice(-4);
    put('%PDF-1.4\n'); put(new Uint8Array([37, 226, 227, 207, 211, 10]));
    var n = pics.length, kids = [];
    for (i = 0; i < n; i++) kids.push((4 + i * 3) + ' 0 R');
    obj(1, '<< /Type /Catalog /Pages 2 0 R >>');
    obj(2, '<< /Type /Pages /Kids [' + kids.join(' ') + '] /Count ' + n + ' >>');
    obj(3, '<< /Title <FEFF' + hex + '> /Producer (dominicanrite.com) >>');
    pics.forEach(function (q, i) {
      var a = 4 + i * 3, W = q.page[0], H = q.page[1], b = q.box;
      var cs = 'q ' + pt(b[2]) + ' 0 0 ' + pt(b[3]) + ' ' + pt(b[0]) + ' ' + pt(H - b[1] - b[3]) + ' cm /Im Do Q';
      obj(a, '<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ' + pt(W) + ' ' + pt(H) + '] /Resources << /XObject << /Im ' + (a + 2) + ' 0 R >> >> /Contents ' + (a + 1) + ' 0 R >>');
      obj(a + 1, '<< /Length ' + cs.length + ' >>', enc.encode(cs));
      obj(a + 2, '<< /Type /XObject /Subtype /Image /Width ' + q.px[0] + ' /Height ' + q.px[1] + ' /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ' + q.jpg.length + ' >>', q.jpg);
    });
    var x0 = off, last = 4 + n * 3;
    put('xref\n0 ' + last + '\n0000000000 65535 f \n');
    for (i = 1; i < last; i++) put(('000000000' + xref[i]).slice(-10) + ' 00000 n \n');
    put('trailer\n<< /Size ' + last + ' /Root 1 0 R /Info 3 0 R >>\nstartxref\n' + x0 + '\n%%EOF\n');
    return new Blob(parts, {type: 'application/pdf'});
  }
  var pdfMade = null;
  if (EMBED) window.OPPdf = {make: function (say) { return makePdf(say || function () {}); }};   // (the Booklets page makes its Print ready with it: js/bbuilder.js makePdfNow)
  function makePdf(say) {
    if (pdfMade) return Promise.resolve(pdfMade);
    return (window.modernScreenshot ? Promise.resolve() : loadScript('js/modern-screenshot.min.js')).then(function () {
      return document.fonts && document.fonts.ready;
    }).then(function () {
      // drawn from a copy at full size, out of sight: the pages on the screen stay as they are, fitted to it (a page under
      // the phone's fitting is drawn wrong, and taking the fitting away made the screen jump: Joseph, 12 Dec 2026, "glitchy")
      document.body.classList.add('b-shooting');
      var orig = document.getElementById('book'), copy = orig.cloneNode(true);
      copy.removeAttribute('id'); copy.style.transform = ''; copy.style.marginBottom = ''; copy.style.zoom = '';
      var hold = el('div', {class: 'b-hold', 'aria-hidden': 'true'}); hold.appendChild(copy); document.body.appendChild(hold);
      var pieces = pdfPieces(copy), pics = [], DPI = 220;
      var done = function () { document.body.classList.remove('b-shooting'); hold.remove(); };
      return pieces.reduce(function (p, q, i) {
        return p.then(function () {
          say('Making page ' + (i + 1) + ' of ' + pieces.length + '…');
          var sc = DPI / 96;
          // never past the phone's largest picture (about 16 million dots)
          var area = q.node.offsetWidth * q.node.offsetHeight; if (area * sc * sc > 15e6) sc = Math.sqrt(15e6 / area);
          return modernScreenshot.domToCanvas(q.node, {scale: sc, backgroundColor: '#ffffff', timeout: 30000,
            style: {margin: '0', boxShadow: 'none', transform: 'none'}});
        }).then(function (c) {
          var out = c;
          if (q.turn) {   // turned onto the upright page
            out = document.createElement('canvas'); out.width = c.height; out.height = c.width;
            var g = out.getContext('2d');
            if (q.turn > 0) { g.translate(out.width, 0); g.rotate(Math.PI / 2); } else { g.translate(0, out.height); g.rotate(-Math.PI / 2); }
            g.drawImage(c, 0, 0); c.width = c.height = 0;
          }
          return new Promise(function (ok) { out.toBlob(ok, 'image/jpeg', 0.9); }).then(function (b) { return b.arrayBuffer(); }).then(function (ab) {
            pics.push({jpg: new Uint8Array(ab), px: [out.width, out.height], page: q.page, box: q.box}); out.width = out.height = 0;
          });
        });
      }, Promise.resolve()).then(function () {
        done();
        var title = document.title || 'Booklet', name = title.replace(/[\\/:*?"<>|]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 120) + '.pdf';
        pdfMade = {blob: pdfBytes(pics, title), name: name, title: title, pages: pics.length};
        return pdfMade;
      }, function (e) { done(); throw e; });
    });
  }
  // hand the PDF over: the share sheet on a phone (Print, Save to Files), else a download
  function givePdf(m) {
    var file = null;
    try { file = new File([m.blob], m.name, {type: 'application/pdf'}); } catch (e) {}
    if (file && navigator.canShare && navigator.canShare({files: [file]})) {
      return navigator.share({files: [file], title: m.title}).catch(function (e) { if (!e || e.name !== 'AbortError') saveBlob(m); });
    }
    saveBlob(m);
  }
  function saveBlob(m) {
    var u = URL.createObjectURL(m.blob), a = el('a', {href: u, download: m.name});
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(u); }, 60000);
  }
  // the flow: make (with progress), then a second tap to print or save (the phone opens its share sheet only straight
  // from a tap, and making the PDF takes some seconds). On a phone, the one button under the bar (#bGo); else a line
  // under the bar, and the file saved at once.
  function pdfFlow() {
    var fold = BIND === 'fold' || BIND === 'foldbig';
    var note = fold ? 'Print on both sides, flipping on the short edge, then fold the sheets in half, one inside the other.' : 'Print at actual size (100%).';
    var b = document.getElementById('bGo'), n = document.getElementById('bGoN');
    if (!b) {
      var box = document.querySelector('.b-pdf');
      if (!box) { box = el('div', {class: 'b-pdf b-go'}, [el('button', {type: 'button', id: 'bGo', class: 'b-go-b'}), el('p', {class: 'b-go-n', id: 'bGoN'})]); var bar = document.querySelector('.b-bar'); bar.parentNode.insertBefore(box, bar.nextSibling); box.querySelector('button').addEventListener('click', function () { pdfFlow(); }); }
      b = document.getElementById('bGo'); n = document.getElementById('bGoN');
    }
    if (pdfMade) { givePdf(pdfMade); return; }
    if (b.getAttribute('data-busy')) return;
    b.setAttribute('data-busy', '1'); b.disabled = true; n.textContent = '';
    makePdf(function (t) { b.textContent = TOUCH ? 'Preparing to print… ' + (t.match(/\d+ of \d+/) || [''])[0] : t; }).then(function (m) {
      b.removeAttribute('data-busy'); b.disabled = false;
      var sheets = fold ? Math.ceil(m.pages / 2) : 0;   // (a folded booklet: two sides to each sheet of paper)
      b.textContent = TOUCH ? 'Print' : 'Save the PDF (' + (fold ? sheets + (sheets === 1 ? ' sheet' : ' sheets') + ', both sides' : m.pages + (m.pages === 1 ? ' page' : ' pages')) + ')';
      if (TOUCH) note = (fold ? sheets + (sheets === 1 ? ' sheet' : ' sheets') + ', both sides, flip on the short edge, then fold.' : m.pages + (m.pages === 1 ? ' page' : ' pages') + ', actual size.') + ' Or Save to Files from the same menu.';
      n.textContent = note;
      if (!TOUCH) givePdf(m);
    }, function (e) { b.removeAttribute('data-busy'); b.disabled = false; b.textContent = 'Try again'; n.textContent = 'The PDF could not be made (' + (e && e.message || e) + ').'; });
  }
  function picturesIn(cap) {
    var ims = Array.prototype.slice.call(document.querySelectorAll('#book img'));
    var all = Promise.all(ims.map(function (im) { return im.complete ? 0 : new Promise(function (r) { im.addEventListener('load', r); im.addEventListener('error', r); }); }));
    return Promise.race([all, new Promise(function (r) { setTimeout(r, cap); })]);
  }
  // the builder's preview: the pages scaled to the frame's width (not when printed: booklet.css), and the builder told
  function fit() {
    var root = document.getElementById('book'); if (!root) return;
    // scaled with a transform, not zoom: Safari lays text out again under zoom, so that lines no longer fit the pages that
    // were measured (Joseph's iPad, 3 Dec 2026: text running into the foot of the page); a transform only shrinks the drawing
    var w = document.documentElement.clientWidth, s = Math.min(1, (w - 12) / G.pageW); if (!(s > 0)) s = 1;
    root.style.zoom = ''; root.style.transform = '';
    // centred by hand (speed-qol H, 5 Dec 2026): a page wider than the frame starts at the frame's left edge, so scaling it
    // about the frame's centre left it off to the right and cut it off on a phone; here the scaled page is put in the middle
    var pg = root.querySelector('.b-page'), rl = root.getBoundingClientRect().left + window.pageXOffset;
    var L = pg ? pg.getBoundingClientRect().left + window.pageXOffset - rl : (root.offsetWidth - G.pageW) / 2;
    var tx = Math.round(((w - G.pageW * s) / 2 - rl - L * s) * 10) / 10;
    root.style.transformOrigin = 'top left';
    root.style.transform = s < 1 || Math.abs(tx) > 0.5 ? 'translateX(' + tx + 'px) scale(' + s + ')' : '';
    root.style.marginBottom = s < 1 ? (-(root.offsetHeight * (1 - s))) + 'px' : '';
    tell({h: Math.ceil(root.offsetHeight * s) + 24});
  }
  // the printed form (BIND): pages moved for a binding margin, or set two to a side of the paper in folding order
  function bindPages() {
    var root = document.getElementById('book'); if (!root) return;
    var pgs = Array.prototype.slice.call(root.querySelectorAll(':scope > .b-page'));
    // printed on the paper itself, upright (Joseph, 12 Dec 2026: blank sheets, and pages printed small in one corner): Safari
    // and the iPhone/iPad ignore the CSS page size and print on an upright sheet of the paper in the printer, so every printed
    // page is now one upright A4 or Letter sheet, a hair shorter than the paper so that nothing spills onto a blank sheet
    var LET = PAPER === 'letter', PW = LET ? 215.9 : 210, PH = LET ? 279.4 : 297, sty = function (t) { document.head.appendChild(el('style', {text: t})); };
    if (BIND === 'sheets' || BIND === 'side' || BIND === 'side2') {
      // 7 mm towards the outer edge: every page (single-sided), or rectos right and versos left (double-sided)
      if (BIND !== 'sheets') pgs.forEach(function (p, i) { p.classList.add('gutter'); p.style.setProperty('--gut', (BIND === 'side' || i % 2 === 0 ? 7 : -7) + 'mm'); });
      if (!BREV) { sty('@media print{#book > .b-page.b-page{height:' + (G.pageH / MM - .5).toFixed(2) + 'mm!important}}'); return; }
      // the Breviary's half-size pages, one to a sheet: enlarged to fill the sheet, in the middle of it (were: half size, in a corner)
      var w0 = G.pageW / MM, h0 = G.pageH / MM, k = Math.min(PW / w0, PH / h0);
      sty('@page{size:' + PW + 'mm ' + PH + 'mm;margin:0}@media print{.b-ppage{position:relative;width:' + PW + 'mm;height:' + (PH - .5) + 'mm;overflow:hidden;break-after:page;page-break-after:always}' +
        '.b-ppage:last-child{break-after:auto;page-break-after:auto}' +
        '.b-ppage > .b-page.b-page{position:absolute;margin:0;left:' + ((PW - w0 * k) / 2).toFixed(2) + 'mm;top:' + ((PH - h0 * k) / 2).toFixed(2) + 'mm;transform:scale(' + k.toFixed(4) + ');transform-origin:top left;break-after:auto;page-break-after:auto}}');
      pgs.forEach(function (p) { var w = el('div', {class: 'b-ppage'}); p.parentNode.insertBefore(w, p); w.appendChild(p); });
      return;
    }
    // folding order: the pages padded with blanks to a multiple of four; each sheet's front carries the last and the first page,
    // its back the second and the second-to-last, and so on (print double-sided, flipped on the short edge, fold in half)
    while (pgs.length % 4) { var bl = el('div', {class: 'b-page blank'}); root.appendChild(bl); pgs.push(bl); }
    var N = pgs.length, LET = PAPER === 'letter', big = BIND === 'foldbig';
    var sheetW = big ? (LET ? 431.8 : 420) : (LET ? 279.4 : 297), sheetH = big ? (LET ? 279.4 : 297) : (LET ? 215.9 : 210);
    var pw = G.pageW / MM, ph = G.pageH / MM, slotW = sheetW / 2, sc = Math.min(slotW / pw, sheetH / ph);
    // the sheets as they are, landscape (Joseph, 12 Dec 2026: the sheets turned onto upright pages showed sideways): print on
    // both sides, flipping on the short edge; the PDF (makePdf) is the same, and is what a phone prints
    sty('@page{size:' + sheetW + 'mm ' + sheetH + 'mm;margin:0}');
    var sides = [];
    for (var i = 0; i < N / 4; i++) { sides.push([N - 1 - 2 * i, 2 * i]); sides.push([2 * i + 1, N - 2 - 2 * i]); }
    sides.forEach(function (pr) {
      var sh = el('div', {class: 'b-sheet'}); sh.style.width = sheetW + 'mm'; sh.style.height = sheetH + 'mm';
      pr.forEach(function (n) {
        var slot = el('div', {class: 'b-slot'}); slot.style.width = slotW + 'mm'; slot.style.height = sheetH + 'mm';
        var pg = pgs[n]; pg.style.transform = sc < 1 ? 'scale(' + sc + ')' : ''; pg.style.marginTop = ((sheetH - ph * sc) / 2) + 'mm';
        pg.style.marginLeft = ((slotW - pw * sc) / 2) + 'mm'; slot.appendChild(pg); sh.appendChild(slot);
      });
      root.appendChild(sh);
    });
    document.body.classList.add('bound-fold');
    var s0 = root.querySelector('.b-sheet'); if (s0) G.pageW = s0.offsetWidth;
    if (EMBED || TOUCH) fit();
  }
  function tell(o) {
    if (!EMBED || window.parent === window) return;
    o.bk = ONLYOFF ? 'office' : BOOK; o.h = o.h || document.documentElement.scrollHeight; o.src = HREF;
    try { window.parent.postMessage(Object.assign({opBooklet: true}, o), location.origin); } catch (e) {}
  }
  window.OPBookRubLa = rubLa;
  window.OPBook = {build: build, extras: extrasOf, units: function () { return units; }};
})();
