/* The day's meditation (meditation.html): the Medulla S. Thomæ Aquinatis of Fr D. Mézard O.P. (Paris 1906 and 1907), Latin with English.
   Joseph, 27 Dec 2026: "Put them all in a pdf ... in a way that they could easily be put on the website"; 28 Dec: "put it in the library or the
   website, I should wake up to it in English and in Latin".
   - One file for each meditation: data/medulla/<file>.json, and their titles in data/medulla/index.json. Both are written by
     tools/medulla/build.py from tools/medulla/src, where every correction is made.
   - Which one is read on a day: the book's own rule (vol. 1, p. viii, and p. 485), keyFor() below, the same as key_for() in build.py.
   - meditation.html: today's. #d=2027-02-10: that day's. #k=e-058: one of the book, whatever the day. */
(function () {
  'use strict';
  var d = document, box = d.getElementById('md');
  var MLA = 'Januarii Februarii Martii Aprilis Maii Junii Julii Augusti Septembris Octobris Novembris Decembris'.split(' '),
    MEN = 'January February March April May June July August September October November December'.split(' '),
    WEN = 'Sunday Monday Tuesday Wednesday Thursday Friday Saturday'.split(' ');
  function el(t, a, k) { var e = d.createElement(t); Object.keys(a || {}).forEach(function (n) { if (n === 'text') e.textContent = a[n]; else e.setAttribute(n, a[n]); }); (k || []).forEach(function (c) { if (c) e.appendChild(c); }); return e; }
  function two(n) { return (n < 10 ? '0' : '') + n; }
  function iso(t) { return t.getFullYear() + '-' + two(t.getMonth() + 1) + '-' + two(t.getDate()); }
  function day(y, m, n) { return new Date(y, m, n, 12); }                    // (at noon: no change of the clock can move the day)
  function plus(t, n) { return day(t.getFullYear(), t.getMonth(), t.getDate() + n); }
  function md(t) { return two(t.getMonth() + 1) + two(t.getDate()); }
  function easter(y) {
    var a = y % 19, b = Math.floor(y / 100), c = y % 100, e = b % 4, f = Math.floor(b / 4), g = Math.floor((8 * b + 13) / 25), h = (19 * a + b - f - g + 15) % 30,
      i = Math.floor(c / 4), k = c % 4, m = Math.floor((a + 11 * h) / 319), r = (2 * e + 2 * i - k - h + m + 32) % 7, n = Math.floor((h - m + r + 90) / 25);
    return day(y, n - 1, (h - m + r + n + 19) % 32);
  }
  // From Septuagesima the days go by Easter, to the Sunday after the Sacred Heart. The meditations of January and February left out for that are
  // read afterwards, until 1 July. Both volumes have 27 and 28 November: volume 1 once Advent has begun, volume 2 before it.
  function keyFor(t) {
    var y = t.getFullYear(), k = md(t), E = easter(y), off = Math.round((t - E) / 864e5);
    if (k === '1127' || k === '1128') { var x = day(y, 10, 30), w = x.getDay(), adv = w <= 3 ? plus(x, -w) : plus(x, 7 - w); return t >= adv ? k : 'v2-' + k; }
    if (off >= -63 && off <= 70) return 'e' + (off < 0 ? '-' : '+') + ('00' + Math.abs(off)).slice(-3);
    if (off > 70 && k < '0701') return md(plus(E, off - 71 - 63));
    return k;
  }
  function feastFor(t) {
    var k = {'1130': 'v1-1130', '0325': 'v1-0325', '0524': 'v1-0524', '0624': 'v1-0624'}[md(t)];
    if (!k && t.getMonth() === 9 && !t.getDay() && t.getDate() < 22) k = 'oct-' + Math.ceil(t.getDate() / 7);
    return k;
  }
  function file(k) { return k.replace('e-', 'b').replace('e+', 'a'); }        // (no + in the address of a file)
  window.OPMeditation = {keyFor: keyFor, feastFor: feastFor, file: file};
  if (!box) return;   // (Today asks only which one is the day's: js/shell.js medit)

  // the book's italic, its numbers in red, and the French spaces before a stop, as thin ones that never break
  function put(p, s) {
    s = s.replace(/'/g, '’').replace(/ ([:;?!»])/g, '\u202f$1').replace(/« /g, '«\u202f');
    var m = /^((?:\d+°|\d+\.|(?:IX|IV|V?I{0,3})\.(?: —)?)) (?=.)/.exec(s);
    if (m && m[1] !== '.') { p.appendChild(el('span', {class: 'md-n', text: m[1]})); s = ' ' + s.slice(m[0].length); }
    s.split('*').forEach(function (x, i) { if (x) p.appendChild(i % 2 ? el('i', {text: x}) : d.createTextNode(x)); });
    return p;
  }
  function get(u) { return fetch(u).then(function (r) { if (!r.ok) throw r.status; return r.json(); }); }
  var bar = d.getElementById('mdBar'), at = null, asked = 0, IDX = null;
  function index() { return IDX || (IDX = get('data/medulla/index.json').catch(function (e) { IDX = null; throw e; })); }

  function show(key, t) {   // t: the day, or none when a meditation was chosen from the list
    var n = ++asked; at = t;
    get('data/medulla/' + file(key) + '.json').then(function (M) {
      if (n !== asked) return;
      drawBar(M, t);
      var f = t && feastFor(t);
      if (f && f !== key) index().then(function (I) { var x = I.filter(function (y) { return y[0] === f; })[0]; if (n === asked && x) bar.appendChild(el('a', {class: 'md-also', href: '#k=' + f, text: 'Also for this day: ' + x[2]})); }, function () {});
      box.textContent = '';
      box.appendChild(el('h2', {class: 'md-t', lang: 'la', text: M.la}));
      box.appendChild(el('p', {class: 'md-te', text: M.en.replace(/'/g, '’')}));
      M.t.forEach(function (x, i) {
        var e = put(el('p', {class: 'pr-en', lang: 'en'}), x[1]);
        if (M.a.indexOf(i) >= 0) e.appendChild(el('small', {class: 'md-ai', text: 'AI', title: 'AI translation'}));
        box.appendChild(el('div', {class: 'pr-pair'}, [put(el('p', {class: 'pr-la', lang: 'la'}), x[0]), e]));
      });
      var by = {ai: 'AI translation', op: 'the English Dominican Fathers, fitted to this Latin', mix: 'the English Dominican Fathers, fitted to this Latin; where it says AI, an AI translation'}[M.by];
      var s = el('div', {class: 'md-src'}, [el('p', {text: M.src[1] + '. Medulla, vol. ' + M.vol + ', pp. ' + M.pp.replace('-', '–') + '.'}), el('p', {text: 'English: ' + by + '.'})]);
      if (M.read) s.appendChild(el('p', {text: 'The Latin has not yet been read on the printed page.'}));
      M.n.forEach(function (x) { s.appendChild(put(el('p'), x)); });
      box.appendChild(s);
      d.title = 'Dominican Rite — ' + M.en;
    }).catch(function () { if (n === asked) { drawBar(null, t); box.textContent = ''; box.appendChild(el('p', {class: 'md-src', text: 'This meditation could not be opened. Is there a connection?'})); } });
  }
  function drawBar(M, t) {
    bar.textContent = '';
    if (t) {
      var now = iso(new Date()) === iso(t), go = function (n) { var x = plus(t, n); return iso(x) === iso(new Date()) ? '#' : '#d=' + iso(x); };
      var date = el('input', {type: 'date', value: iso(t), 'aria-label': 'Choose a day'});
      date.addEventListener('change', function () { if (date.value) location.hash = 'd=' + date.value; });
      var name = el('label', {class: 'md-date'}, [el('b', {text: WEN[t.getDay()] + ', ' + t.getDate() + ' ' + MEN[t.getMonth()]}), M ? el('span', {text: under(M, t)}) : null, date]);
      bar.appendChild(el('div', {class: 'md-days'}, [el('a', {class: 'md-go', href: go(-1), 'aria-label': 'The day before', text: '‹'}), name, el('a', {class: 'md-go', href: go(1), 'aria-label': 'The day after', text: '›'})]));
      if (!now) bar.appendChild(el('a', {class: 'md-also', href: '#', text: 'Today’s meditation'}));
    } else {
      bar.appendChild(el('div', {class: 'md-days'}, [el('p', {class: 'md-date'}, [el('b', {text: M ? M.d[1] : ''}), M ? el('span', {lang: 'la', text: M.d[0]}) : null])]));
      bar.appendChild(el('a', {class: 'md-also', href: '#', text: 'Today’s meditation'}));
    }
  }
  // under the date: the day in the Church's year; in June, the day of the book whose meditation was left out
  function under(M, t) {
    if (M.k[0] === 'e') return M.d[1];
    return M.k === md(t) || M.k.length > 4 ? t.getDate() + ' ' + MLA[t.getMonth()] : 'Of ' + M.d[1] + ', left out for Septuagesima';
  }
  function open(scroll) {
    var h = location.hash, k = /[#&]k=([\w+-]+)/.exec(h), x = /[#&]d=(\d{4})-(\d\d)-(\d\d)/.exec(h), n = new Date();
    if (k) show(decodeURIComponent(k[1]), null); else { var t = x ? day(+x[1], x[2] - 1, +x[3]) : day(n.getFullYear(), n.getMonth(), n.getDate()); show(keyFor(t), t); }
    if (scroll && bar.getBoundingClientRect().top < 0) window.scrollTo(0, 0);
  }
  addEventListener('hashchange', function () { open(true); });
  // the page left open over night shows the new day in the morning
  d.addEventListener('visibilitychange', function () { if (d.visibilityState === 'visible' && !location.hash.replace('#', '') && at && iso(at) !== iso(new Date())) open(true); });

  // every day of the book, drawn when it is first asked for
  var all = d.getElementById('mdAll');
  all.addEventListener('toggle', function () {
    if (!all.open || all._done) return; all._done = true;
    index().then(function (I) {
      var was = '', ul = null, w = el('div', {class: 'md-list'});
      I.forEach(function (x) {   // [the key, the title in Latin, in English, the day, the part of the year]
        if (x[4] !== was) { was = x[4]; w.appendChild(el('h3', {text: was})); w.appendChild(ul = el('ul')); }
        var a = el('a', {href: '#k=' + x[0]}, [el('span', {text: x[3]}), el('b', {text: x[2].replace(/'/g, '’')})]);
        a.addEventListener('click', function () { all.open = false; window.scrollTo(0, 0); });
        ul.appendChild(el('li', {}, [a]));
      });
      all.appendChild(w);
    }, function () { all._done = false; all.open = false; });
  });
  open();
})();
