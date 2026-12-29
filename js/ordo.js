/* The Daily Ordo (ordo.html; feedback passed on by Joseph, 5 Dec 2026: "a 'daily ordo' page wherein the daily ordo can be
   printed"): a day or a week in short, as an Ordo gives it — the feast, its rank and colour, the Mass with its Gloria, Credo
   and Preface, the commemorations, and the other Masses allowed. Everything comes from the Mass page's own engine
   (js/app.js ProprOP.ordoOf, by the reader's calendar, 1939 or 1960); nothing liturgical is decided here. */
(function () {
  'use strict';
  var d = document, P = window.ProprOP;
  if (!P || !P.ordoOf || !d.getElementById('ordo')) return;
  function el(tag, attrs, kids) {
    var e = d.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { if (k === 'text') e.textContent = attrs[k]; else e.setAttribute(k, attrs[k]); });
    (kids || []).forEach(function (c) { if (c) e.appendChild(typeof c === 'string' ? d.createTextNode(c) : c); });
    return e;
  }
  var WD = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  var MO = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var HEX = {white: '#ffffff', red: '#b3313d', green: '#5f8f5f', violet: '#6a3d8f', rose: '#d98aa6', black: '#3a3a3a'};
  function add(x, n) { return new Date(x.getFullYear(), x.getMonth(), x.getDate() + n); }
  var iso = P.iso;
  function fromIso(s) { var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || ''); return m ? new Date(+m[1], m[2] - 1, +m[3]) : null; }
  var now = new Date(), start = new Date(now.getFullYear(), now.getMonth(), now.getDate()), week = true;
  (function () { var h = location.hash.replace(/^#/, '').split('&'); var x = fromIso(h[0]); if (x) start = x; if (h.indexOf('day') >= 0) week = false; })();
  var title = function (t) { return (t || '').replace(/\s+/g, ' ').trim(); };
  // an Ordo's capitals ("S. NICOLAI, E. C." → "S. Nicolai, E. C."; "Feria Adventus")
  var SMALL = {et: 1, de: 1, in: 1, ac: 1, ad: 1, cum: 1};
  var cap = function (t) { t = title(t); if (!t || t !== t.toUpperCase()) return t; return t.toLowerCase().replace(/[a-zæœ]+/g, function (w, i) { return i && SMALL[w] ? w : w.charAt(0).toUpperCase() + w.slice(1); }); };
  function dayCard(dt) {
    var o; try { o = P.ordoOf(dt); } catch (e) { o = null; }
    var box = el('article', {class: 'od-d' + (dt.getDay() === 0 ? ' sun' : ''), 'data-d': dt.getFullYear() + '-' + ('0' + (dt.getMonth() + 1)).slice(-2) + '-' + ('0' + dt.getDate()).slice(-2)});
    var now = new Date(), here = dt.toDateString() === now.toDateString();   // (the present day: named, framed in gold, and told to a screen reader)
    box.appendChild(el('h2', {class: 'od-dt', text: WD[dt.getDay()] + ' ' + dt.getDate() + ' ' + MO[dt.getMonth()]}));
    if (here) { box.classList.add('od-here'); box.setAttribute('aria-current', 'date'); box.appendChild(el('p', {class: 'od-now', text: 'Today'})); }
    if (!o) { box.appendChild(el('p', {text: '—'})); return box; }
    var X = o.info, R = o.day || {}, dot = el('span', {class: 'od-dot', 'aria-hidden': 'true'});
    dot.style.background = HEX[X.color] || 'transparent'; if (X.color === 'white') dot.classList.add('white');
    box.appendChild(el('p', {class: 'od-t', lang: 'la', text: X.la || ''}));
    if (X.en && X.en !== X.la) box.appendChild(el('p', {class: 'od-en', text: X.en}));
    box.appendChild(el('p', {class: 'od-rk'}, [X.color ? dot : null, [X.colorLa, X.rank].filter(Boolean).join(' · ')]));
    var lines = el('ul', {class: 'od-l'});
    var li = function (k, v) { if (v) lines.appendChild(el('li', {}, [el('span', {class: 'od-k', text: k}), el('span', {class: 'od-v'}, [v])])); };
    if (X.lack) li('Mass', 'its propers are not on this site yet');
    else if (o.requiem) li('Mass', 'of the Dead: no Gloria, no Credo, Requiescant in pace');
    else li('Mass', [o.gloria ? 'Gloria' : 'no Gloria', o.credo ? 'Credo' : 'no Credo', o.preface ? 'Preface ' + (/^(Communis|Communi)$/.test(o.preface) ? 'common' : o.preface) : '',
      o.dismiss === 'ite' ? 'Ite, missa est' : o.dismiss === 'ben' ? 'Benedicamus Domino' : ''].filter(Boolean).join(' · '));
    var com = (R.commems || []).map(function (c) { return c.title ? cap(c.title) + (c.privateOnly ? ' (at private Masses only)' : '') : ''; }).filter(Boolean);   // (js/mrank60.js: privateOnly)
    var mem = ((R.ordo || {}).memoriae || []).map(title).map(function (t) { return t && String(t).replace(/\s*\((M33|M39|M65):.*$/, ''); }).filter(Boolean);   // a regional Ordo line can carry the page references (Dec 12: 'Memoria feriæ Adventus (M33: 1*; …')
    li('Commemoration' + ((com.length || mem.length) > 1 ? 's' : ''), (com.length ? com : mem).join('; '));
    var off = R.office || {};
    if (off.title && off.key && off.key !== X.key) li('Office', cap(off.title) + (off.rank ? ', ' + off.rank : ''));
    if (off.transferredFrom) li('Note', 'transferred from ' + +off.transferredFrom.slice(8) + ' ' + MO[+off.transferredFrom.slice(5, 7) - 1]);
    ((R.ordo || {}).notes || []).concat(R.notes || []).forEach(function (n) { if (typeof n === 'string' && n) li('Note', n); else if (n && n.text) li('Note', n.text); });
    if (o.alts.length) li('Or', o.alts.map(function (a) { var l = a.label.replace(/^Or[^:]*:\s*/, '').split(';')[0]; return a.la + (l && !/Rorate/.test(l) ? ' (' + l + ')' : /option/.test(a.label) ? ' (an option)' : ''); }).join('; '));
    box.appendChild(lines);
    var mh = 'index.html#' + (X.key || 'day') + '&d=' + iso(dt);
    box.appendChild(el('p', {class: 'od-go hide-print'}, [el('a', {href: mh, text: 'The Mass'}), ' · ', el('a', {href: 'office.html#Laudes&d=' + iso(dt), text: 'The Office'}), ' · ', el('a', {href: 'booklet.html#' + (X.key || '') + '&d=' + iso(dt), text: 'Booklets'})]));
    return box;
  }
  var list = d.getElementById('odList'), dateIn = d.getElementById('odDate');
  function draw() {
    list.innerHTML = '';
    var n = week ? 7 : 1;
    for (var i = 0; i < n; i++) list.appendChild(dayCard(add(start, i)));
    dateIn.value = iso(start);
    d.getElementById('odPick').textContent = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'][start.getDay()] + ' ' + start.getDate() + ' ' + MO[start.getMonth()].slice(0, 3) + (start.getFullYear() !== new Date().getFullYear() ? ' ' + start.getFullYear() : '');
    d.getElementById('odDay').setAttribute('aria-pressed', week ? 'false' : 'true');
    d.getElementById('odWeek').setAttribute('aria-pressed', week ? 'true' : 'false');
    var end = add(start, n - 1);
    d.getElementById('odSub').textContent = (week ? start.getDate() + ' ' + MO[start.getMonth()] + (start.getFullYear() !== end.getFullYear() ? ' ' + start.getFullYear() : '') + ' – ' + end.getDate() + ' ' + MO[end.getMonth()] + ' ' + end.getFullYear() : WD[start.getDay()] + ' ' + start.getDate() + ' ' + MO[start.getMonth()] + ' ' + start.getFullYear());
    var c60 = P.cal60 && P.cal60();
    var sb = d.getElementById('odSub'), cc = OPPref.calChip(); cc.set(c60 ? '1960' : '1939'); sb.appendChild(el('span', {class: 'td-sep hide-print', text: ' · '})); sb.appendChild(cc);
    var f = d.getElementById('odFoot'); f.innerHTML = '';
    f.appendChild(d.createTextNode('By the ' + (c60 ? '1960' : '1939') + ' calendar.'));
    try { history.replaceState(null, '', '#' + iso(start) + (week ? '' : '&day')); } catch (e) {}
  }
  d.getElementById('odPrev').addEventListener('click', function () { start = add(start, week ? -7 : -1); draw(); });
  d.getElementById('odNext').addEventListener('click', function () { start = add(start, week ? 7 : 1); draw(); });
  d.getElementById('odDay').addEventListener('click', function () { week = false; draw(); });
  d.getElementById('odWeek').addEventListener('click', function () { week = true; draw(); });
  dateIn.addEventListener('change', function () { var x = fromIso(dateIn.value); if (x) { start = x; draw(); } });
  d.getElementById('odPrint').addEventListener('click', function () { window.print(); });
  draw();
})();
