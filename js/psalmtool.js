/* The psalm-tone tool (psalms.html): any psalm or canticle of the Vulgate psalter set to any of the Dominican psalm tones.
   Tones and the fitting of the words: js/psalm.js (OPPsalm), after the "Tonorum communium iuxta ritum Ordinis Prædicatorum
   regulæ" (Rome, 1965), art. I-II; the solemn mediations of the Benedictus and Magnificat as in the Office (js/office.js).
   Text: data/psalter_all.js (Divinum Officium, MIT licence; tools/psalms/build_psalter.py).
   How the psalms are sung: J. Harrison O.P., How to Sing Plain Chant (1920), ch. V, cited by page in the guide below.
   State in the address: #ps=109&t=VIII&e=G&gp=1&in=1&sol=1&v=notes&a=1&b=9 */
(function () {
  'use strict';
  var d = document, main = d.getElementById('pst');
  if (!main || !window.OPPsalm || !window.PSALTER_ALL) return;
  var P = OPPsalm, LA = window.PSALTER_ALL, ALL = LA, byId = {};
  function index() { byId = {}; ALL.forEach(function (x) { byId[x[0]] = x; }); }
  index();
  // English (Douay-Rheims): its text, the stresses (data/en_stress.js + data/en_stress_ps.js) and js/entone.js, loaded when chosen
  var enP = null;
  function loadEn() {
    if (enP) return enP;
    var add = function (src) { return new Promise(function (ok, no) { var sc = d.createElement('script'); sc.src = src; sc.onload = ok; sc.onerror = no; d.head.appendChild(sc); }); };
    enP = add('data/psalter_en.js').then(function () { return add('data/en_stress.js'); }).then(function () { return add('data/en_stress_ps.js'); }).then(function () { return window.OPEnglish ? null : add('js/entone.js'); });
    enP.catch(function () { enP = null; });
    return enP;
  }
  function el(tag, attrs, kids) {
    var e = d.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { if (attrs[k] == null || attrs[k] === false) return; if (k === 'text') e.textContent = attrs[k]; else if (k === 'html') e.innerHTML = attrs[k]; else e.setAttribute(k, attrs[k]); });
    (kids || []).forEach(function (c) { if (c != null) e.appendChild(typeof c === 'string' ? d.createTextNode(c) : c); });
    return e;
  }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  // the tones and their endings as the Regulae name them (js/psalm.js TONES); IV with the ending A is the tone IVA there
  var TONES = [['I', ['D', 'g', 'a']], ['II', ['D']], ['III', ['a', 'a2']], ['IV', ['E', 'A']], ['V', ['a']], ['VI', ['F']],
    ['VII', ['a', 'd']], ['VIII', ['G', 'c']], ['PER', ['']]];
  var TNAME = {PER: 'Peregrinus'};
  var GOSPEL = {'231': 1, '232': 1};   // the Benedictus and the Magnificat: solemn, the intonation at every verse
  var GLORIA = ['Glória Patri, et Fílio, * et Spirítui Sancto.', 'Sicut erat in princípio, et nunc, et semper, * et in sǽcula sæculórum. Amen.'];
  var GLORIA_EN = ['Glory be to the Father, and to the Son, * and to the Holy Ghost.', 'As it was in the beginning, is now, and ever shall be, * world without end. Amen.'];

  function readH() {
    var o = {}; location.hash.slice(1).split('&').forEach(function (kv) { var p = kv.split('='); if (p[0]) o[p[0]] = decodeURIComponent(p[1] || ''); });
    return o;
  }
  function defaults(o) {
    if (!byId[o.ps]) o.ps = '109';
    if (!TONES.some(function (t) { return t[0] === o.t; })) o.t = 'VIII';
    ['gp', 'in'].forEach(function (k) { if (o[k] !== '0') o[k] = '1'; });
    if (o.v !== 'text') o.v = 'notes';
    if (o.sol !== '0') o.sol = '1';
    if (o.lang !== 'en') o.lang = '';
    return o;
  }
  var S = defaults(readH());
  function writeH() { history.replaceState(null, '', '#' + Object.keys(S).filter(function (k) { return S[k] !== '' && S[k] != null; }).map(function (k) { return k + '=' + encodeURIComponent(S[k]); }).join('&')); }
  function endings() { return TONES.filter(function (t) { return t[0] === S.t; })[0][1]; }
  function tone() {
    var e = endings(); if (e.indexOf(S.e) < 0) S.e = e[0];
    return P.toneOf(S.t, S.e);
  }
  function label(x) { var n = parseInt(x[0], 10); return n <= 150 ? 'Psalm ' + n : x[1].replace(/^Canticum\s*/, 'Canticle ').replace(/^Canticle of\s*/, 'Canticle of ') + (x[2] ? ' (' + x[2] + ')' : ''); }
  function incipit(x) { return (x[3][0] ? x[3][0][1] : '').split(/\s*\*\s*/)[0].replace(/[,:;.]+$/, '').split(' ').slice(0, 6).join(' '); }

  // ---------------------------------------------------------------- the controls
  function seg(items, cur, onPick, cls) {
    var w = el('div', {class: 'lbx-seg ' + (cls || ''), role: 'group'});
    items.forEach(function (it) {
      var b = el('button', {type: 'button', class: 'lbx-tab' + (cur === it[0] ? ' on' : ''), 'aria-pressed': cur === it[0] ? 'true' : 'false'}, [it[1]]);
      b.addEventListener('click', function () { onPick(it[0]); });
      w.appendChild(b);
    });
    return w;
  }
  function check(key, text) {
    var i = el('input', {type: 'checkbox'}); i.checked = S[key] === '1';
    i.addEventListener('change', function () { S[key] = i.checked ? '1' : '0'; go(); });
    return el('label', {class: 'pst-chk'}, [i, ' ' + text]);
  }
  function draw() {
    if (S.lang === 'en' && !window.PSALTER_EN) { main.innerHTML = '<h1>Psalm tones</h1><p class="loading">Loading the English psalter…</p>'; loadEn().then(draw, function () { S.lang = ''; draw(); }); return; }
    if (S.lang === 'en' && !window.OPEnglish) { loadEn().then(draw); return; }
    ALL = S.lang === 'en' ? window.PSALTER_EN : LA; index();
    if (!byId[S.ps]) S.ps = '109';
    main.innerHTML = '';
    main.appendChild(el('header', {class: 'lbx-head'}, [el('h1', {text: 'Psalm tones'}),
      el('p', {class: 'lbx-lede'}, ['Any psalm or canticle, set to any of the Dominican psalm tones. ', el('a', {href: '#guide', class: 'pst-jump', text: 'How the psalms are sung'})])]));
    main.appendChild(el('div', {class: 'pst-row'}, [el('span', {class: 'lbx-fl', text: 'Text'}),
      seg([['', 'Latin'], ['en', 'English']], S.lang, function (v) { S.lang = v; go(); }, 'pst-lang')]));
    // the psalm
    var sel = el('select', {class: 'lbx-sel pst-sel', 'aria-label': 'Psalm or canticle'});
    var groups = [['Psalms', function (x) { return +x[0] <= 150; }], ['Gospel canticles', function (x) { return GOSPEL[x[0]] || x[0] === '233'; }],
      ['Canticles of Lauds', function (x) { return +x[0] >= 210 && +x[0] <= 226; }], ['Other canticles', function (x) { return +x[0] > 233 || (+x[0] > 226 && +x[0] < 231); }]];
    groups.forEach(function (g) {
      var og = el('optgroup', {label: g[0]});
      ALL.filter(g[1]).forEach(function (x) { var o = el('option', {value: x[0], text: label(x) + ' · ' + incipit(x)}); if (x[0] === S.ps) o.selected = true; og.appendChild(o); });
      sel.appendChild(og);
    });
    sel.addEventListener('change', function () { S.ps = sel.value; delete S.a; delete S.b; S.sol = '1'; go(); });
    var num = el('input', {type: 'text', inputmode: 'numeric', class: 'pst-num', placeholder: 'No.', 'aria-label': 'Psalm number', value: +S.ps <= 150 ? S.ps : ''});
    num.addEventListener('change', function () { var n = String(parseInt(num.value, 10)); if (byId[n] && +n <= 150) { S.ps = n; delete S.a; delete S.b; go(); } else num.value = ''; });
    main.appendChild(el('div', {class: 'pst-row'}, [el('span', {class: 'lbx-fl', text: 'Psalm'}), num, sel]));
    // the tone and its ending
    main.appendChild(el('div', {class: 'pst-row'}, [el('span', {class: 'lbx-fl', text: 'Tone'}),
      seg(TONES.map(function (t) { return [t[0], TNAME[t[0]] || t[0]]; }), S.t, function (v) { S.t = v; S.e = ''; go(); }, 'pst-tones')]));
    var es = endings();
    if (es.length > 1) main.appendChild(el('div', {class: 'pst-row'}, [el('span', {class: 'lbx-fl', text: 'Ending'}),
      seg(es.map(function (e) { return [e, e === 'a2' ? 'a²' : e]; }), tone().diff, function (v) { S.e = v; go(); }, 'pst-ends')]));
    // the options
    var x = byId[S.ps], n = x[3].length;
    var from = el('input', {type: 'number', min: 1, max: n, class: 'pst-vv', value: S.a || 1, 'aria-label': 'From verse'});
    var to = el('input', {type: 'number', min: 1, max: n, class: 'pst-vv', value: S.b || n, 'aria-label': 'To verse'});
    var setR = function () { var a = Math.max(1, Math.min(n, +from.value || 1)), b = Math.max(a, Math.min(n, +to.value || n)); S.a = a > 1 ? String(a) : ''; S.b = b < n ? String(b) : ''; go(); };
    from.addEventListener('change', setR); to.addEventListener('change', setR);
    var opts = el('div', {class: 'pst-opts'}, [
      seg([['notes', 'Every verse in notes'], ['text', 'First verse in notes, then pointed']], S.v, function (v) { S.v = v; go(); }, 'pst-view'),
      check('in', 'Intonation'), check('gp', 'Glória Patri'),
      GOSPEL[S.ps] ? check('sol', 'Solemn (Lauds, Vespers)') : null,
      n > 8 ? el('span', {class: 'pst-range'}, ['Verses ', from, ' to ', to]) : null,
      (function () { var b = el('button', {type: 'button', class: 'lbx-btn', text: 'Print / PDF'}); b.addEventListener('click', printAll); return b; })()]);
    main.appendChild(opts);
    main.appendChild(el('div', {id: 'pst-out', class: 'pst-out'}));
    main.appendChild(guide());
    drawPsalm();
  }
  function go() { writeH(); var y = window.scrollY; draw(); window.scrollTo(0, y); }

  // ---------------------------------------------------------------- the psalm, set to the tone
  // the numbers of the verses, each once (28 Dec 2026): a line that holds two verses of the Bible says so, 4–5 (the source marks the second in
  // brackets, or leaves its number out); a verse sung as two lines is 4a and 4b. The canticles are taken from longer chapters, so there a number
  // left out is a verse left out. Psalms 128:4 then 6 and 22:4 twice are what was seen before
  function numbers(x) {
    var psalm = +x[0] <= 150, R = x[3].map(function (v) { var m = /^(\d+):(\d+)([a-z]?)$/.exec(v[0]), b = String(v[1]).match(/\((\d+)[a-z]?\)/g); return m ? {c: m[1], n: +m[2], to: b ? +b[b.length - 1].replace(/\D/g, '') : +m[2]} : null; });
    R.forEach(function (r, i) { var q = R[i + 1]; if (r && q && q.c === r.c && psalm && q.n > r.to + 1) r.to = q.n - 1; });
    var parts = {}; R.forEach(function (r) { if (r) for (var k = r.n; k <= r.to; k++) parts[r.c + ':' + k] = (parts[r.c + ':' + k] || 0) + 1; });
    var seen = {}, one = function (c, k) { var id = c + ':' + k; if (parts[id] < 2) return String(k); seen[id] = (seen[id] || 0) + 1; return k + 'abcdefgh'.charAt(seen[id] - 1); };
    return R.map(function (r) { if (!r) return ''; var f = one(r.c, r.n); for (var k = r.n + 1; k < r.to; k++) one(r.c, k); return r.to > r.n ? f + '–' + one(r.c, r.to) : f; });
  }
  function drawPsalm() {
    var out = d.getElementById('pst-out'), x = byId[S.ps], T = tone();
    if (!T) return;
    var gospel = !!GOSPEL[S.ps], solemn = gospel && S.sol === '1';
    var a = Math.max(1, +S.a || 1), b = Math.min(x[3].length, +S.b || x[3].length);
    var num = numbers(x), verses = x[3].map(function (v, i) { return {n: num[i], t: String(v[1]).replace(/\(\d+[a-z]?\)\s*/g, '')}; }).slice(a - 1, b);
    if (S.gp === '1') (S.lang === 'en' ? GLORIA_EN : GLORIA).forEach(function (g) { verses.push({n: '', t: g, gp: true}); });
    var tname = 'Tonus ' + (TNAME[S.t] || S.t) + (T.diff ? ' ' + (T.diff === 'a2' ? 'a²' : T.diff) : '') + (solemn ? ', solemn' : '');
    out.innerHTML = '';
    out.appendChild(el('div', {class: 'pst-title'}, [el('h2', {text: x[1]}), el('span', {class: 'pst-tn', text: tname + (x[2] ? ' · ' + x[2] : '') + (a > 1 || b < x[3].length ? ' · verses ' + a + '–' + b : '')})]));
    var list = el('div', {class: 'pst-verses' + (S.v === 'text' ? ' pointed' : '')});
    out.appendChild(list);
    verses.forEach(function (v, i) {
      // the intonation on the first verse only, after the antiphon (Harrison p. 36); at every verse of the Benedictus and
      // Magnificat (p. 37), which have no flex
      var inton = (S.in === '1' && i === 0) || (gospel && S.in === '1');
      var pv = P.pointVerse(v.t, T, {inton: inton, solemn: solemn, noFlex: gospel, en: S.lang === 'en'});
      var row = el('div', {class: 'pst-v' + (v.gp ? ' gp' : '')});
      if (S.v === 'notes' || i === 0) {
        var box = el('div', {class: 'chant pst-chant', 'data-g': P.verseGabc(pv, T), style: 'min-height:' + (v.t.length > 110 ? 150 : 82) + 'px'});
        row.appendChild(box);
        paint(box);   // js/chant.js draws it when it comes near the screen, or when the phone is idle
      } else row.appendChild(el('p', {class: 'pst-pt', html: (v.n ? '<span class="pst-n">' + esc(v.n).replace(/([a-h])/g, '<i>$1</i>') + '</span> ' : '') + P.verseHtml(pv, esc)}));
      list.appendChild(row);
    });
    if (S.lang === 'en') out.appendChild(el('p', {class: 'pst-key', text: 'English: the Douay-Rheims psalter set to the Dominican tones by the English stresses, as the Latin is by its accents. An adaptation for practice: the Dominican books give the tones for Latin only.'}));
    if (S.v === 'text') out.appendChild(el('p', {class: 'pst-key', html: '<b>Bold</b>: the syllables that take the accents of the cadence. <i>Italic</i>: the preparatory notes, one syllable each. † the flex, * the mediation.'}));
  }
  // Print / PDF: every verse drawn again at the width of the printed page (about 670 px), so that a page printed from a
  // phone is not a few notes stretched across the paper; then drawn again for the screen
  function printAll() {
    // the printed page (Joseph, 3 Dec 2026: "The psalm tool printing sucks"): the whole psalm as one score that runs on
    // from verse to verse, as the books print a psalm in notes, drawn for the page's width a little narrow so that the
    // notes print large; in "pointed" view the first verse in notes and the pointed verses in a reading size
    var out = d.getElementById('pst-out'); if (!out) return;
    var old = d.getElementById('pst-print'); if (old) old.remove();
    var pr = el('div', {id: 'pst-print', class: 'pst-print'});
    var title = out.querySelector('.pst-title');
    pr.appendChild(el('div', {class: 'pst-ph'}, [el('h1', {text: title ? title.querySelector('h2').textContent : ''}), el('p', {text: title ? title.querySelector('.pst-tn').textContent : ''})]));
    var gs = Array.prototype.map.call(d.querySelectorAll('.pst-chant'), function (b) { return b.getAttribute('data-g'); });
    var score = el('div', {class: 'chant pst-pscore'});
    pr.appendChild(score);
    var texts = d.querySelectorAll('.pst-pt');
    if (texts.length) {
      var tl = el('div', {class: 'pst-ptext'});
      Array.prototype.forEach.call(texts, function (t) { tl.appendChild(t.cloneNode(true)); });
      pr.appendChild(tl);
    }
    pr.appendChild(el('p', {class: 'pst-pfoot', text: 'The Dominican psalm tones (Tonorum communium iuxta ritum Ordinis Prædicatorum regulæ, 1965) · dominicanrite.com'}));
    out.parentNode.insertBefore(pr, out);
    d.body.classList.add('pst-printing');
    var one = gs.map(function (g, i) { return i ? g.replace(/^\s*\([cf]b?\d\)\s*/, '') : g; }).join(' ');
    OPChant.render(score, one, {dropCap: false, keepTP: true, width: 540}).then(function () {
      setTimeout(function () {
        try { window.print(); } finally { if (!window.__pstKeepPrint) { d.body.classList.remove('pst-printing'); pr.remove(); } }   // (__pstKeepPrint: for the page tests)
      }, 80);
    });
  }
  function paint(box) { if (box.getAttribute('data-done')) return; box.setAttribute('data-done', '1'); OPChant.render(box, box.getAttribute('data-g'), {dropCap: false, keepTP: true}).then(function () { box.style.minHeight = ''; }); }

  // ---------------------------------------------------------------- how the psalms are sung
  function guide() {
    var H = 'J. Harrison O.P., <i>How to Sing Plain Chant</i> (1920)', R = '<i>Tonorum communium iuxta ritum Ordinis Prædicatorum regulæ</i> (Rome, 1965)';
    var sec = el('section', {class: 'pst-guide', id: 'guide'});
    sec.innerHTML = [
      '<h2>How the Dominican psalms are sung</h2>',
      '<p class="pst-src">After ' + H + ', ch. V (<a href="https://media.musicasacra.com/dominican/howtosing.pdf">PDF</a>), and the ' + R + ', art. I–II, from which the tones on this page are taken.</p>',
      '<h3>The parts of a tone</h3>',
      '<p>Every psalm tone has five parts: the <b>intonation</b>, the <b>reciting note</b> (the dominant), the <b>flex</b>, the <b>mediation</b> in the middle of the verse, and the <b>termination</b> at its end (Harrison, p. 36). In the books the flex is marked † and the mediation by the asterisk *. Most of each half-verse is sung on the reciting note; only the last words take the cadence.</p>',
      '<h3>The intonation</h3>',
      '<p>The intonation is sung only on the first verse, when the psalm follows an antiphon that has been intoned. The other verses, and the Glória Patri, begin straight on the reciting note (Harrison, p. 36). The Magnificat and the Benedictus are the exception: their intonation is sung at every verse, and they have no flex (p. 37). At Lauds and Vespers they also take the solemn mediation of the Dominican books (the “Solemn” option here). The other canticles are sung like psalms (p. 37).</p>',
      '<h3>The accents</h3>',
      '<p>The cadences follow the accents of the Latin words (Regulae, art. I). Each cadence has one or two accent notes, which fall on accented syllables; the notes before an accent are preparatory notes, one syllable to each. When an accent is followed by two light syllables, as in <i>Dó-mi-nus</i>, an extra note is added for the middle one; the books print it hollow, because only such a word sings it. In the pointed text on this page the syllables that take the accents are in <b>bold</b> and the preparatory syllables in <i>italic</i>.</p>',
      '<p>If the last word of a half-verse is a monosyllable, the accent of the word before it is taken as the last accent. A Hebrew word of two syllables is accented on the first, a longer one on the antepenultimate (Harrison, p. 41). The last syllable of a word never takes an added accent (p. 42).</p>',
      '<h3>The pauses</h3>',
      '<p>At the flex the choir takes a short breath. At the asterisk the pause is clearly longer, of about two to four beats according to the solemnity of the day (Harrison, pp. 29, 37). Between verses there is no pause, but one side does not begin before the other has finished its verse (p. 30). The double bar in the books marks where the singers alternate (p. 26).</p>',
      '<h3>The pace and the pitch</h3>',
      '<p>The recitation is neither hurried nor dragged, as the Constitutions of the Order require; the cantor settles any change of speed beforehand. The choir keeps the same reciting pitch through the whole Office, chosen so that most voices can sing it, and the book recommends a tuning fork (Harrison, pp. 28–30).</p>',
      '<h3>The ending</h3>',
      '<p>Tones I, III, IV, VII and VIII have more than one ending (I has three, the others two); only one is used in a psalm (Harrison, p. 37). The antiphon decides which: its ending is printed after it. The Regulae (art. II) choose it from the way the antiphon begins. In tone I: <b>D</b> if the antiphon begins on <i>ut</i>, <b>g</b> if on <i>re</i>, <b>a</b> if on <i>la</i>. In tone III: <b>a²</b> when it begins on the low <i>mi</i>, otherwise <b>a</b>. In tone VII: <b>a</b> when it begins on <i>sol</i> and rises at once to <i>la</i>, <i>si</i> or <i>ut</i>, otherwise <b>d</b>. In tone VIII: <b>c</b> when it begins on the high <i>ut</i>, otherwise <b>G</b>. In tone IV: the ending <b>A</b> goes with the antiphons that end on <i>la</i>.</p>',
      '<h3>The tonus peregrinus</h3>',
      '<p>The “wandering” tone, with its two reciting notes, is sung for the psalm <i>In exitu Israël</i> (Psalm 113) outside Paschaltide (Harrison, pp. 62–63).</p>',
      '<h3>The Glória Patri</h3>',
      '<p>The Glória Patri ends the psalm, sung to the same tone as two more verses, beginning on the reciting note (Harrison, p. 36).</p>',
      '<p class="pst-src">The text of the psalms is the Vulgate, from <a href="https://github.com/DivinumOfficium/divinum-officium">Divinum Officium</a> (MIT licence). The flex is placed here by the rule of the Regulae, so it may differ from the † of other editions.</p>'
    ].join('');
    return sec;
  }

  window.addEventListener('hashchange', function () { S = defaults(readH()); draw(); });
  draw();
})();
