/* The Holy Week set (holyweek-set.html; Joseph, 5 Dec 2026): one book for the whole week, Palm Sunday to Compline of Easter
   Sunday, with all the chants, prayers, the rites and the Mass of each day and the Hours of the Office around them, in each of
   the four versions of the booklets (Choir Book, Priest's Missal, People's Booklet, Readings). Each day is laid out by the day's
   own booklet (booklet.html?set=1, in a frame out of sight) and its pages are gathered here, after a cover, a contents and a
   picture for each day; the pages are numbered through, and one page of credits closes the book.
   With no ?b= the page offers the choices; ?b=choir|priest|cong|read lays out that version. */
(function () {
  'use strict';
  var q = new URLSearchParams(location.search);
  var $ = function (s) { return document.querySelector(s); };
  function el(tag, a, kids) {
    var n = document.createElement(tag);
    if (a) Object.keys(a).forEach(function (k) { if (a[k] == null) return; if (k === 'text') n.textContent = a[k]; else if (k === 'class') n.className = a[k]; else n.setAttribute(k, a[k]); });
    (kids || []).forEach(function (c) { if (c != null) n.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return n;
  }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function iso(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function easter(y) {
    var a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3),
      h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451);
    var mo = Math.floor((h + l - 7 * m + 114) / 31), da = ((h + l - 7 * m + 114) % 31) + 1;
    return new Date(y, mo - 1, da, 12);
  }
  function addDays(d, n) { var x = new Date(d); x.setDate(x.getDate() + n); return x; }
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];

  // the eight days, and the picture that opens each (all public-domain works of the Art Institute of Chicago, CC0: art/pd/CREDITS.md)
  var DAYS = [
    {key: 'Quad6', off: -7, en: 'Palm Sunday', la: 'Dominica in Palmis', art: 'pd/aic16231', why: 'The procession of palms'},
    {key: 'Quad6m', off: -6, en: 'Monday in Holy Week', la: 'Feria II Majoris Hebdomadæ', art: 'pd/aic68', why: 'The Gospel of the day, from St John'},
    {key: 'Quad6t', off: -5, en: 'Tuesday in Holy Week', la: 'Feria III Majoris Hebdomadæ', art: 'pd/aic25770', why: 'Nos autem gloriari oportet in cruce'},
    {key: 'Quad6w', off: -4, en: 'Wednesday in Holy Week', la: 'Feria IV Majoris Hebdomadæ', art: 'pd/aic81782', why: 'The Passion according to St Luke, which begins at the Supper'},
    {key: 'Quad6h', off: -3, en: 'Maundy Thursday', la: 'Feria V in Cœna Domini', art: 'last_supper_arch', why: 'The Supper of the Lord'},
    {key: 'Quad6f', off: -2, en: 'Good Friday', la: 'Feria VI in Parasceve', art: 'pd/aic11056', why: 'The Passion of the Lord'},
    {key: 'Quad6s', off: -1, en: 'Holy Saturday', la: 'Sabbatum Sanctum', art: 'pd/aic19559', why: 'The Lord in the tomb'},
    {key: 'Pasc0', off: 0, en: 'Easter Sunday', la: 'Dominica Resurrectionis', art: 'pd/aic3852', why: 'The risen Lord'}
  ];
  var ART = {
    'pd/aic105719': ['Unknown artist (German)', 'Man of Sorrows', 'hand-coloured woodcut, 1465/70', 105719],
    'pd/aic16231': ['Lorenzo Monaco', 'Processional Cross with Saint Mary Magdalene', '1392–95', 16231],
    'pd/aic68': ['Paolo Farinati', 'Saint John the Evangelist', '1567', 68],
    'pd/aic25770': ['Francescuccio Ghissi', 'The Crucifixion', 'c. 1370', 25770],
    'pd/aic81782': ['Raphael', 'The Last Supper', 'drawing', 81782],
    'last_supper_arch': ['Albrecht Dürer', 'The Last Supper', 'woodcut, 1510', null],
    'pd/aic11056': ['Albrecht Dürer', 'Calvary', 'woodcut, c. 1503–04', 11056],
    'pd/aic19559': ['Albrecht Dürer', 'The Lamentation, from the Large Passion', 'woodcut, c. 1498–99', 19559],
    'pd/aic3852': ['Martin Schongauer', 'Christ Blessing', 'engraving', 3852],
    // the pictures the day booklets put where a column is left empty (js/booklet.js TAIL; art/pd/CREDITS.md)
    'pd/aic81258': ['Giacinto Calandrucci', 'Angel Appearing to Saint Dominic', 'drawing', 81258],
    'pd/aic45447': ['Federico Barocci', 'The Annunciation', 'c. 1585', 45447],
    'pd/aic6993': ['Luca Giordano (attr.)', 'Vision of Saint Dominic', 'drawing', 6993],
    'pd/aic55565': ['Bartholomaeus Spranger', 'Saint Dominic Reading', 'c. 1573', 55565],
    'pd/aic4214': ['Baccio Baldini', 'The Prophet Moses', 'engraving, c. 1470', 4214],
    'pd/aic7076': ['Lorenzo Sabbatini', 'Upturned Head of Saint Dominic', 'drawing', 7076]
  };
  var COVER_ART = 'pd/aic105719';
  var BOOKS = [
    {id: 'choir', art: 'pd/aic16231', name: 'Choir Book', la: 'Liber Chori', sub: 'The chants of the Mass, the rites and the Office in their notes', for: 'For the schola and the choir'},
    {id: 'priest', art: 'last_supper_arch', name: 'Priest’s Missal', la: 'Missale', sub: 'The whole of each rite and Mass, with the rubrics, and the hebdomadarian’s Office', for: 'For the celebrant'},
    {id: 'cong', art: 'pd/aic105719', name: 'People’s Booklet', la: 'Hebdomada Sancta', sub: 'Latin and English, the people’s chants in their notes', for: 'For the people in the pews'},
    {id: 'read', art: 'pd/aic11056', name: 'Readings', la: 'Lectiones', sub: 'The lessons, Epistles, Gospels and Passions in their tones', for: 'For the deacon, subdeacon and readers'}
  ];
  var HOURS_ALL = ['Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona', 'Vespera', 'Completorium'];
  var HOURS_MAIN = ['Laudes', 'Vespera', 'Completorium'];

  // where the Mass and the rites fall among the Hours (the Hours before it, the Hours after):
  // Sundays after Terce (Missale O.P. tit. XVIII; Palm Sunday "Finita Tertia", Missale O.P. 1939 p. 137); in Lent the other days
  // after None (Caer. O.P. 1869 n. 604, p. 169; Good Friday "Finita Nona", p. 166; Holy Saturday "Dicta Nona", p. 179)
  // Holy Thursday (1939): the Hours are in the rite itself (data/holyweek_text.js: Tenebræ, Lauds, the little Hours before Mass,
  // Vespers and Compline after it); with the Office of 1909 they are that Office's, and Vespers stays in the rite.
  // Holy Saturday: Vespers are sung within the Mass of the Vigil.
  function hoursOf(day, rite, office, which) {
    var sunday = day.off === -7 || day.off === 0, pre, post;
    if (sunday) { pre = ['Matutinum', 'Laudes', 'Prima', 'Tertia']; post = ['Sexta', 'Nona', 'Vespera', 'Completorium']; }
    else { pre = ['Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona']; post = ['Vespera', 'Completorium']; }
    if (rite === '1939' && day.key === 'Quad6h') { if (office === '1954') { pre = []; post = []; } else post = ['Completorium']; }
    if (rite === '1939' && day.key === 'Quad6s') post = ['Completorium'];
    var keep = which === 'none' ? [] : which === 'main' ? HOURS_MAIN : HOURS_ALL;
    var f = function (l) { return l.filter(function (h) { return keep.indexOf(h) >= 0; }); };
    return [f(pre), f(post)];
  }

  var RANGES = {};
  function ranges() {
    return Promise.all(['1954', '1909'].map(function (o) {
      return fetch((o === '1909' ? 'data/office1909/' : 'data/office/') + 'range.json').then(function (r) { return r.json(); }).then(function (j) { RANGES[o] = j; }, function () {});
    }));
  }
  function covered(y, office) { var r = RANGES[office], e = easter(y); return !!r && iso(addDays(e, -7)) >= r.from && iso(e) <= r.to; }

  // ------------------------------------------------------------------ the choices
  var PREF = 'hwSet';
  function prefs() { var p = {}; try { p = JSON.parse(localStorage.getItem(PREF) || '{}') || {}; } catch (e) {} return p; }
  function savePrefs(p) { try { localStorage.setItem(PREF, JSON.stringify(p)); } catch (e) {} }

  function chooser() {
    var root = $('#hws');
    var p = prefs(), now = new Date();
    var years = [];
    for (var y = now.getFullYear(); y <= now.getFullYear() + 3; y++) if (iso(easter(y)) >= iso(now) || y > now.getFullYear()) years.push(y);
    Object.keys(RANGES).forEach(function (o) { var t = +RANGES[o].to.slice(0, 4); for (var y2 = now.getFullYear(); y2 <= t; y2++) if (years.indexOf(y2) < 0 && covered(y2, o)) years.push(y2); });
    years.sort();
    var st = {
      y: years.indexOf(p.y) >= 0 ? p.y : (years.filter(function (y3) { return covered(y3, '1954'); })[0] || years[0]),
      hw: p.hw === '1959' ? '1959' : '1939', off: p.off === '1909' ? '1909' : '1954', hrs: ['all', 'main', 'none'].indexOf(p.hrs) >= 0 ? p.hrs : 'all',
      ordo: ['low', 'sung', 'solemn'].indexOf(p.ordo) >= 0 ? p.ordo : 'solemn', tr: ['facing', 'below', 'none'].indexOf(p.tr) >= 0 ? p.tr : 'facing',
      paper: p.paper === 'letter' ? 'letter' : 'a4'
    };
    var seg = function (name, opts) {
      var box = el('div', {class: 'bld-seg', role: 'radiogroup'});
      opts.forEach(function (o) {
        var b = el('button', {type: 'button', role: 'radio', 'aria-checked': String(st[name] === o[0]), text: o[1]});
        b.addEventListener('click', function () { st[name] = o[0]; savePrefs(st); draw(); });
        box.appendChild(b);
      });
      return box;
    };
    var sec = function (title, small, kids) { return el('section', {class: 'bld-sec'}, [el('h2', null, [title, small ? el('small', {text: small}) : null])].concat(kids)); };
    function url(b) {
      return 'holyweek-set.html?b=' + b + '&y=' + st.y + '&hw=' + st.hw + '&off=' + st.off + '&hrs=' + st.hrs + '&ordo=' + st.ordo + '&tr=' + st.tr + '&paper=' + st.paper;
    }
    function draw() {
      var e = easter(st.y), ps = addDays(e, -7);
      var range = ps.getDate() + (ps.getMonth() !== e.getMonth() ? ' ' + MONTHS[ps.getMonth()] : '') + '–' + e.getDate() + ' ' + MONTHS[e.getMonth()] + ' ' + st.y;
      var yearSel = el('select', {class: 'bld-sel', id: 'hwsYear', 'aria-label': 'Year'});
      years.forEach(function (y) { var o = el('option', {value: y, text: 'Holy Week ' + y}); if (y === st.y) o.selected = true; yearSel.appendChild(o); });
      yearSel.addEventListener('change', function () { st.y = +this.value; savePrefs(st); draw(); });
      var notes = [];
      if (st.hrs !== 'none' && !covered(st.y, st.off)) notes.push(el('p', {class: 'bld-note', text: 'The Office of ' + st.off + ' is on the site for ' + (RANGES[st.off] ? RANGES[st.off].from + ' to ' + RANGES[st.off].to : 'other dates') + ': this year’s set has the rites and the Masses, without the Hours.'}));
      if (st.hrs !== 'none' && st.off === '1909') notes.push(el('p', {class: 'bld-note', text: 'The Office of 1909 for Maundy Thursday to Easter Sunday is still in preparation: those days print as such, and fill in by themselves once they are published.'}));
      var cards = el('div', {class: 'hws-cards'});
      BOOKS.forEach(function (b) {
        var a = el('a', {class: 'hws-card', href: url(b.id)}, [
          el('div', {class: 'hws-card-art'}, [el('img', {src: 'art/' + b.art + '.jpg', alt: '', loading: 'lazy'})]),
          el('div', {class: 'hws-card-t'}, [el('span', {class: 'hws-k', text: b.la}), el('b', {text: b.name}), el('span', {text: b.sub}), el('i', {text: b.for + (b.id === 'read' ? ' (no Hours)' : '')})]),
          el('span', {class: 'hws-open', text: 'Open the set'})]);
        a.addEventListener('click', function () { savePrefs(st); });
        cards.appendChild(a);
      });
      root.innerHTML = '';
      root.appendChild(el('div', {class: 'hws-pick'}, [
        el('div', {class: 'hws-intro'}, [
          el('p', {class: 'hws-kicker', text: 'Hebdomada Sancta'}),
          el('h1', {text: 'The Holy Week set'}),
          el('p', {class: 'bld-lead', text: 'One book for the whole week, from Palm Sunday to Compline of Easter Sunday: the Office, the rites and the Mass of each day, in four versions, with prints and drawings of the masters.'})]),
        el('div', {class: 'hws-grid'}, [
          el('div', {class: 'hws-side'}, [
            sec('Year', range, [yearSel]),
            sec('Holy Week', 'the rites', [seg('hw', [['1939', '1939'], ['1959', '1959 reformed']])]),
            sec('Office', 'the Breviary', [seg('off', [['1909', '1909'], ['1954', '1954']])]),
            sec('Hours', null, [seg('hrs', [['all', 'All'], ['main', 'Main'], ['none', 'None']]), st.hrs === 'main' ? el('p', {class: 'bld-note hws-hint', text: 'Main: Lauds, Vespers and Compline.'}) : null]),
            sec('Mass', null, [seg('ordo', [['low', 'Low'], ['sung', 'Sung'], ['solemn', 'Solemn']])]),
            sec('English', 'People’s Booklet', [seg('tr', [['facing', 'Facing'], ['below', 'Below'], ['none', 'None']])]),
            sec('Paper', null, [seg('paper', [['a4', 'A4'], ['letter', 'Letter']])])].concat(notes)),
          el('div', {class: 'hws-main'}, [cards, el('p', {class: 'hws-fine', text: 'Each set is laid out in your browser, a day at a time; the longer versions take a few minutes. When it is ready, print it or save it as a PDF.'})])])]));
    }
    draw();
  }

  // ------------------------------------------------------------------ one version, gathered
  function book() {
    var B = BOOKS.filter(function (b) { return b.id === q.get('b'); })[0] || BOOKS[0];
    var y = +q.get('y') || (function () { var n = new Date(), y0 = n.getFullYear(); return iso(easter(y0)) >= iso(n) ? y0 : y0 + 1; })(), hw = q.get('hw') === '1959' ? '1959' : '1939', off = q.get('off') === '1909' ? '1909' : '1954';
    var hrs = ['all', 'main', 'none'].indexOf(q.get('hrs')) >= 0 ? q.get('hrs') : 'all';
    var ordo = ['low', 'sung', 'solemn'].indexOf(q.get('ordo')) >= 0 ? q.get('ordo') : 'solemn';
    var tr = ['facing', 'below', 'none'].indexOf(q.get('tr')) >= 0 ? q.get('tr') : 'facing', paper = q.get('paper') === 'letter' ? 'letter' : 'a4';
    if (B.id === 'read' || !covered(y, off)) hrs = 'none';
    var E = easter(y);
    document.body.classList.add('hws-book', 'bks-disegno', 'bk-' + B.id); document.body.classList.remove('shell'); document.body.setAttribute('data-page', 'book');
    if (paper === 'letter') { document.body.classList.add('paper-letter'); document.head.appendChild(el('style', {text: '@page{size:letter;margin:0}'})); }
    document.title = B.name + ' — Holy Week ' + y;
    var root = $('#hws');
    document.body.appendChild(root);
    root.innerHTML = '';
    var status = el('span', {class: 'b-bar-s', id: 'hwsStatus', text: 'Laying out the pages…'});
    var printBtn = el('button', {type: 'button', id: 'hwsPrint', disabled: 'disabled', text: 'Print / Save as PDF'});
    printBtn.addEventListener('click', function () { window.print(); });
    var bar = el('div', {class: 'b-bar hws-bar'}, [el('span', {class: 'b-bar-t', text: B.name + ' · Holy Week ' + y}), status,
      el('a', {href: 'holyweek-set.html', text: 'Choices'})].concat(BOOKS.filter(function (b) { return b.id !== B.id; }).map(function (b) {
        var u = new URLSearchParams(location.search); u.set('b', b.id); return el('a', {href: '?' + u.toString(), text: b.name.replace('’s Missal', '').replace(' Booklet', '').replace(' Book', '')});
      })).concat([printBtn]));
    var prog = el('div', {class: 'hws-prog'}, [el('span')]);
    root.appendChild(bar); root.appendChild(prog);
    var pages = el('div', {id: 'book', class: 'hws-pages'});
    root.appendChild(pages);
    var cover = el('div', {class: 'hws-part'}), toc = el('div', {class: 'hws-part'}), body = el('div', {class: 'hws-part'}), end = el('div', {class: 'hws-part'});
    [cover, toc, body, end].forEach(function (x) { pages.appendChild(x); });

    var ps = addDays(E, -7), span = ps.getDate() + (ps.getMonth() !== E.getMonth() ? ' ' + MONTHS[ps.getMonth()] : '') + ' – ' + E.getDate() + ' ' + MONTHS[E.getMonth()] + ' ' + y;
    cover.appendChild(coverPage(B, span, hw, off, hrs));

    var got = [], srcs = [];
    var step = function (n) {
      prog.firstChild.style.width = (100 * n / DAYS.length) + '%';
    };
    var seq = DAYS.reduce(function (pr, day, n) {
      return pr.then(function () {
        status.textContent = 'Laying out ' + day.en + ' (' + (n + 1) + ' of ' + DAYS.length + ')…';
        step(n);
        return layDay(B, day, addDays(E, day.off), {hw: hw, off: off, hrs: hrs, ordo: ordo, tr: tr, paper: paper});
      }).then(function (r) {
        got.push(r);
        (r.src || []).forEach(function (s) { if (srcs.indexOf(s) < 0) srcs.push(s); });
        body.appendChild(platePage(day, r));
        r.pages.forEach(function (pg) { body.appendChild(pg); });
        fit();
      });
    }, Promise.resolve());
    seq.then(function () {
      step(DAYS.length);
      end.appendChild(creditsPage(B, hw, off, hrs, srcs, y));
      // the contents, then the page numbers through the book (the cover and the contents are counted, not numbered)
      var rows = [];
      got.forEach(function (r, n) {
        rows.push({day: true, la: DAYS[n].la, en: DAYS[n].en, page: r, at: 'plate'});
        var o = r.outline || [], rites = o.filter(function (x) { return x.kind === 'rite'; });
        o.forEach(function (x) {
          if (x.kind === 'hour') rows.push({la: x.la, en: x.en, page: r, at: x.page});
          else if (x.kind === 'rite') rows.push({la: x.la, en: x.en, page: r, at: x.page});
          else if (x.kind === 'mass' && !rites.length && B.id !== 'read') rows.push(massRow(DAYS[n].key, hw, r, x.page));
        });
      });
      fillToc(rows, B, toc);
      var all = Array.prototype.slice.call(pages.querySelectorAll('.b-page'));
      var foot = 'Holy Week · ' + B.name;
      all.forEach(function (pg, i) {
        var f = pg.querySelector(':scope > .b-foot');
        if (pg.classList.contains('hws-nofoot')) { if (f) f.remove(); return; }
        if (!f) { if (pg.classList.contains('canon')) return; f = el('div', {class: 'b-foot'}); pg.appendChild(f); }
        f.textContent = '';
        f.appendChild(document.createTextNode(foot + (pg._day ? ' · ' + pg._day : '')));
        f.appendChild(el('span', {class: 'dot', text: ' • '}));
        f.appendChild(document.createTextNode(String(i + 1)));
      });
      // the page numbers in the contents
      Array.prototype.forEach.call(pages.querySelectorAll('.toc-p[data-k]'), function (s) {
        var r = s._row, target = r.at === 'plate' ? r.page.plate : null;
        if (!target) for (var k = r.at - 1; k < r.page.byNum.length && !target; k++) if (r.page.pages.indexOf(r.page.byNum[k]) >= 0) target = r.page.byNum[k];
        s.textContent = target ? String(all.indexOf(target) + 1) : '';
      });
      status.textContent = all.length + ' pages · ready to print';
      printBtn.removeAttribute('disabled');
      prog.remove();
      document.body.classList.add('b-ready');
      fit();
      if (q.get('print') === '1') setTimeout(function () { window.print(); }, 400);
    }).catch(function (e) { status.textContent = 'Error: ' + e.message; if (window.console) console.error(e); });
    window.addEventListener('resize', fit);
  }

  // the contents line for the Mass (and the rites) of a day, where the day's booklet names no rites of its own (1959)
  var MASS59 = {Quad6: ['Benedictio et processio ramorum, Missa', 'The blessing and procession of palms, and the Mass'], Quad6h: ['Missa in Cena Domini', 'The Mass of the Lord’s Supper'],
    Quad6f: ['Actio liturgica in Passione et Morte Domini', 'The Liturgy of the Passion and Death of the Lord'], Quad6s: ['Vigilia Paschalis', 'The Easter Vigil']};
  function massRow(key, hw, r, at) {
    var t = (hw === '1959' && MASS59[key]) || (key === 'Quad6f' ? ['Ad Missam', 'The Liturgy of Good Friday'] : ['Ad Missam', 'The Mass']);
    return {la: t[0], en: t[1], page: r, at: at};
  }

  // a day's booklet, laid out in a frame out of sight; its pages taken over
  function layDay(B, day, date, o) {
    var hrs = B.id === 'read' ? [[], []] : hoursOf(day, o.hw, o.off, o.hrs);
    var u = 'booklet.html?b=' + B.id + '&set=1&style=disegno&tr=' + o.tr + '&paper=' + o.paper +
      (hrs[0].length || hrs[1].length ? '&office=' + o.off + '&oh=' + hrs[0].join(',') + '|' + hrs[1].join(',') : '') +
      '#' + day.key + '&d=' + iso(date) + '&ordo=' + o.ordo + (o.hw === '1959' ? '&hw=1959' : '');
    return new Promise(function (ok, no) {
      var f = el('iframe', {class: 'hws-frame', src: u, title: day.en, 'aria-hidden': 'true', tabindex: '-1'});
      document.body.appendChild(f);
      var t0 = Date.now();
      var poll = setInterval(function () {
        var d, w;
        try { d = f.contentDocument; w = f.contentWindow; } catch (e) { return; }
        if (!d || !d.body) return;
        var st = d.getElementById('bStatus');
        if (st && /^Error/.test(st.textContent)) { clearInterval(poll); f.remove(); no(new Error(day.en + ': ' + st.textContent.replace(/^Error:\s*/, ''))); return; }
        if (!d.body.classList.contains('b-ready')) return;
        clearInterval(poll);
        // the frame's own styles that its pages need here (the chant fonts, the Hours' looks)
        Array.prototype.forEach.call(d.querySelectorAll('head style[id]'), function (x) { if (!document.getElementById(x.id)) document.head.appendChild(document.importNode(x, true)); });
        var cv = w.__bkCover, pick = function (s) { var n = cv && cv.querySelector(s); return n ? n.textContent : ''; };
        var r = {feast: pick('.c-feast'), la: pick('.c-la'), date: pick('.c-date'), rank: pick('.c-rank'), outline: w.__bkOutline || [], src: (w.__bkOfficeSrc || []).slice(), ms: Date.now() - t0, pages: [], byNum: []};
        Array.prototype.forEach.call(d.querySelectorAll('#book > .b-page'), function (p) {
          var c = document.importNode(p, true);
          Array.prototype.forEach.call(c.querySelectorAll('.b-credits'), function (x) { x.remove(); });
          Array.prototype.forEach.call(c.querySelectorAll('.b-mark'), function (x) { x.remove(); });
          c._day = day.en;
          r.byNum.push(c);
          var txt = Array.prototype.some.call(c.querySelectorAll('.b-col'), function (col) { return col.children.length; });
          if (!txt && !c.classList.contains('canon')) return;   // a page left empty
          r.pages.push(c);
        });
        f.remove();
        ok(r);
      }, 300);
    });
  }

  function plateArt(file, cls) {
    return el('div', {class: 'b-art plate ' + (cls || '')}, [el('div', {class: 'frame'}, [el('img', {src: 'art/' + file + '.jpg', alt: ''})])]);
  }
  function caption(file) { var a = ART[file]; return a ? a[0] + ', ' + a[1] + (a[2] ? ' (' + a[2] + ')' : '') : ''; }
  function coverPage(B, span, hw, off, hrs) {
    var what = 'Holy Week of ' + (hw === '1959' ? '1959 (Ordo Hebdomadæ Sanctæ instauratus)' : '1939 (Missale O.P.)') +
      (hrs === 'none' ? '' : ' · the Office of ' + off + (hrs === 'main' ? ': Lauds, Vespers and Compline' : ''));
    return el('div', {class: 'b-page cover hws-cover hws-nofoot'}, [el('div', {class: 'b-cover'}, [
      el('div', {class: 'c-top', text: B.la}),
      el('div', {class: 'c-sub', text: B.id === 'cong' ? 'according to the Rite of the Order of Preachers' : 'juxta ritum Sacri Ordinis Prædicatorum'}),
      plateArt(COVER_ART, 'cover hws-cover-art'),
      el('div', {class: 'c-band'}, [el('div', {class: 'c-date', text: span}), el('div', {class: 'c-feast', text: 'Holy Week'}),
        el('div', {class: 'c-la', text: 'Hebdomada Sancta · a Dominica in Palmis ad Completorium Dominicæ Resurrectionis'}),
        el('div', {class: 'c-rank', text: B.name + ' · ' + what})]),
      el('div', {class: 'c-note', text: caption(COVER_ART)})])]);
  }
  function platePage(day, r) {
    var pg = el('div', {class: 'b-page hws-plate'}, [el('div', {class: 'hws-plate-in'}, [
      el('div', {class: 'hws-pdate', text: r.date || ''}),
      el('div', {class: 'hws-pfeast', text: day.en}),
      el('div', {class: 'hws-pla', text: r.la || day.la}),
      r.rank ? el('div', {class: 'hws-prank', text: r.rank}) : null,
      plateArt(day.art, 'hws-big'),
      el('div', {class: 'hws-pcap', text: caption(day.art)})])]);
    pg._day = day.en;
    r.plate = pg;
    return pg;
  }
  // the contents, filled a row at a time onto as many pages as they need (a day's heading never left alone at the foot)
  function fillToc(rows, B, into) {
    var page, inn, box;
    var open = function (first) {
      box = el('div', {class: 'hws-toc'});
      inn = el('div', {class: 'hws-toc-in'}, [first ? el('div', {class: 'hws-toc-h', text: 'Contents'}) : null, first ? el('div', {class: 'cr-rule'}) : null, box]);
      page = el('div', {class: 'b-page hws-tocpage'}, [inn]);
      into.appendChild(page);
    };
    open(true);
    rows.forEach(function (r) {
      var p = el('span', {class: 'toc-p', 'data-k': '1'});
      p._row = r;
      var lab = B.id === 'cong' ? [r.en, r.la && r.la !== r.en ? el('i', {text: ' · ' + r.la}) : null] : [r.la, r.en && r.en !== r.la ? el('i', {text: ' · ' + r.en}) : null];
      var row = el('div', {class: 'toc-row' + (r.day ? ' day' : '')}, [el('span', {class: 'toc-l'}, lab), p]);
      box.appendChild(row);
      if (inn.scrollHeight > inn.clientHeight + 1 && box.children.length > 1) {
        var carry = [row], last = row.previousElementSibling;
        if (last && last.classList.contains('day') && box.children.length > 2) carry.unshift(last);
        open(false);
        carry.forEach(function (c) { box.appendChild(c); });
      }
    });
  }
  function creditsPage(B, hw, off, hrs, srcs, y) {
    var art = [COVER_ART].concat(DAYS.map(function (d) { return d.art; }));
    Array.prototype.forEach.call(document.querySelectorAll('.hws-pages img'), function (im) { var k = (im.getAttribute('src') || '').replace(/^art\/|\.jpg$/g, ''); if (ART[k]) art.push(k); });
    var t = [
      ['Texts', 'The rites of Holy Week ' + (hw === '1959' ? 'as reformed in 1959 (Ordo Hebdomadæ Sanctæ, as given on this site)' : 'after the Missale juxta ritum Sacri Ordinis Prædicatorum (Rome, 1939), with Tenebræ and the Hours of Maundy Thursday from the Ecclesiasticum Officium (1927)') +
        '; the Order of Mass and the propers after the Missale O.P. (1939), the Graduale O.P. (1950) and the St Dominic Missal; Epistle and Gospel from the Vulgate, in English from the Douay-Rheims Bible. English translations not from Scripture are AI translations, not yet checked by a human translator.'],
      ['Chant', 'Graduale juxta ritum Sacri Ordinis Prædicatorum (Rome, 1950), GABC from GregoBase; the lessons, Passions and orations in the tones of the Processionarium O.P. (1913) and the Missale O.P., Appendix; the chants of the Office as on this site’s Office page. Engraved with Exsurge.']
    ];
    if (hrs !== 'none' && B.id !== 'read') t.push(['The Office', 'The Office of ' + off + '. ' + srcs.join(' ')]);
    t.push(['Art', 'Prints, drawings and panels of the masters, all public-domain works from the open-access collection of The Art Institute of Chicago (CC0): ' + art.filter(function (a, i) { return art.indexOf(a) === i; }).map(function (a) { var x = ART[a]; return x[0] + ', ' + x[1] + ' (' + x[2] + (x[3] ? '; AIC ' + x[3] : '') + ')'; }).join('; ') + '.']);
    t.push(['Please note', 'This is to be used for private devotion and as a useful resource, not as an authoritative liturgical text. Please consult actual liturgical texts if celebrating the Dominican rite. A private project, not affiliated with the Order of Preachers. Liturgical books of the Order: Dominican Liturgy Publications (lulu.com/spotlight/athompsonatdsptdotcom).']);
    t.push(['Edition', 'Set in EB Garamond. Generated by dominicanrite.com for Holy Week ' + y + '.']);
    return el('div', {class: 'b-page hws-credpage'}, [el('div', {class: 'hws-cred-in'}, [
      plateArt('pd/aic105719', 'hws-tail'),
      el('div', {class: 'b-credits'}, [el('div', {class: 'b-title', text: 'Credits & Sources'}), el('div', {class: 'cr-rule'})].concat(t.map(function (x) { return el('p', null, [el('b', {text: x[0] + '. '}), x[1]]); })))])]);
  }

  // the pages scaled to a narrow screen (not when printed: hwset.css)
  function fit() {
    var pg = $('#book'); if (!pg) return;
    var w = document.documentElement.clientWidth, pw = (document.body.classList.contains('paper-letter') ? 215.9 : 210) / 25.4 * 96, s = Math.min(1, (w - 12) / pw);
    // on a narrow screen the pages are drawn at their size and scaled down from their left edge, then centred
    pg.style.transformOrigin = 'top left'; pg.style.transform = s < 1 ? 'scale(' + s + ')' : '';
    pg.style.width = s < 1 ? pw + 'px' : ''; pg.style.marginLeft = s < 1 ? Math.round((w - pw * s) / 2) + 'px' : '';
    pg.style.marginBottom = s < 1 ? (-(pg.offsetHeight * (1 - s))) + 'px' : '';
  }

  ranges().then(function () { if (q.get('b')) book(); else chooser(); });
})();
