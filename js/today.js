/* Today, the home page (Joseph, 3 Dec 2026, design "H5 · A home page: the day, the box, four tiles"): the day's feast,
   large and centred, the question box (it opens the site's search, js/shell.js), suggestions from the day, four tiles
   (the Mass, the Hour now, Booklets, Rubrics) and the week. The day, its Mass, title, colour and rank come from the Mass
   page's own engine (js/app.js ProprOP.dayInfo, with js/mrank.js / js/mrank60.js and the reader's calendar, 1939 or
   1960, as the Mass page keeps it); nothing liturgical is decided here. */
(function () {
  'use strict';
  var d = document, P = window.ProprOP;
  if (!P || !P.dayInfo || !d.getElementById('today')) return;
  function el(tag, attrs, kids) {
    var e = d.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { if (k === 'text') e.textContent = attrs[k]; else e.setAttribute(k, attrs[k]); });
    (kids || []).forEach(function (c) { if (c) e.appendChild(typeof c === 'string' ? d.createTextNode(c) : c); });
    return e;
  }
  function load(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  var WD = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  var MO = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var now, today;   // the moment the page was last drawn, and its day (draw() below)
  function add(dt, n) { return new Date(dt.getFullYear(), dt.getMonth(), dt.getDate() + n); }
  var iso = P.iso, memo = {};
  function info(dt) { var k = iso(dt); if (!memo[k]) { try { memo[k] = P.dayInfo(dt); } catch (e) { memo[k] = {key: '', la: '', en: '', color: '', rank: '', lack: true, day: {}}; } } return memo[k]; }
  function massHref(dt, x) { return 'index.html#' + ((x || info(dt)).key || 'day') + '&d=' + iso(dt); }
  // the dot of the day's colour (the colours of the Mass page's calendar, js/shell.js)
  var HEX = {white: '#ffffff', red: '#b3313d', green: '#5f8f5f', violet: '#6a3d8f', rose: '#d98aa6', black: '#3a3a3a'};
  function dot(c) { var s = el('span', {class: 'td-dot' + (c === 'white' ? ' white' : ''), 'aria-hidden': 'true'}); s.style.background = HEX[c] || 'transparent'; if (!c) s.style.visibility = 'hidden'; return s; }
  // the Hour by the clock: as the Office page chooses it when no Hour is named (js/office.js hourNow)
  var HOURS = {Matutinum: 'Matins', Laudes: 'Lauds', Prima: 'Prime', Tertia: 'Terce', Sexta: 'Sext', Nona: 'None', Vespera: 'Vespers', Completorium: 'Compline'};
  function hourNow(n) {
    var h = (n || now).getHours();
    return h < 5 ? 'Matutinum' : h < 8 ? 'Laudes' : h < 9 ? 'Prima' : h < 11 ? 'Tertia' : h < 14 ? 'Sexta' : h < 16 ? 'Nona' : h < 20 ? 'Vespera' : 'Completorium';
  }
  // a short name for the week: the English title; "Feria" on a weekday that takes the Sunday's Mass
  function shortName(dt, x) {
    if (!x.key && !x.la) return '';
    var t = x.en || x.la;
    if (dt.getDay() !== 0 && /(^|\s)(Sunday|Dominica)\b/.test(t) && /^Feria|feria/.test(x.rank || '')) return 'Feria';
    if (dt.getDay() !== 0 && /^(Adv|Epi|Pent|Pasc|Quad|7a|6a|5a)\d*$/.test(x.key) && /Sunday/.test(t)) return 'Feria';
    return t;
  }
  function ask(v) { if (window.OPSearch) window.OPSearch.open(v || ''); }
  // a question asked on a page without the calendar engine (js/ask.js) arrives here as ?ask=…: answer it at once
  (function () { var m = /[?&]ask=([^&#]*)/.exec(location.search); if (m) setTimeout(function () { try { history.replaceState(null, '', location.pathname + location.hash); } catch (e) {} ask(decodeURIComponent(m[1].replace(/\+/g, ' '))); }, 300); })();



  // ---- everything that hangs on the day and the hour, drawn again when they change (fresh() below)
  var drawn = '';
  function draw() {
  now = (window.OPPlace ? OPPlace.now() : new Date()); today = new Date(now.getFullYear(), now.getMonth(), now.getDate()); drawn = stamp(now);
  var mk = P.massNow ? P.massNow(today, now.getHours()) : '', X = mk ? P.dayInfo(today, mk) : info(today);   // (Christmas: the Mass of the hour)
  // what an earlier drawing put in (nothing, the first time)
  ['tdRank', 'tdCal'].forEach(function (id) { var e = d.getElementById(id); if (e) e.textContent = ''; });

  // ---- the day
  d.getElementById('tdDate').innerHTML = '';
  d.getElementById('tdDate').appendChild(el('span', {text: WD[today.getDay()]}));
  d.getElementById('tdDate').appendChild(el('span', {class: 'td-sep', text: ' · '}));
  d.getElementById('tdDate').appendChild(el('span', {text: today.getDate() + ' ' + MO[today.getMonth()]}));
  d.getElementById('tdDate').appendChild(el('span', {class: 'td-yr', text: ' ' + today.getFullYear()}));
  d.getElementById('tdTitle').textContent = X.la || '';
  var en = d.getElementById('tdEn');
  en.textContent = ''; en.hidden = false;
  if (X.en && X.en !== X.la) en.textContent = X.en; else en.hidden = true;
  var rk = d.getElementById('tdRank');
  if (X.color) rk.appendChild(dot(X.color));
  rk.appendChild(d.createTextNode([X.colorLa, X.rank].filter(Boolean).join(' · ') + (X.lack ? ' · propers not on this site yet' : '')));
  // the quick Propers Sheet (Joseph, 11 Dec 2026): a small button on the day's line, to the sheet of this day (propers.html)
  if (!X.lack) {
    var psI = el('span', {'aria-hidden': 'true'}); psI.innerHTML = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M7 3.5h7l4 4v13H7z"/><path d="M14 3.5v4h4M9.5 12h6M9.5 15.5h6"/></svg>';
    // on a phone the button opens the day's propers to read, in Latin and English (Joe, 17 Dec 2026), not the sheet to print
    var psPh = window.matchMedia && matchMedia('(max-width: 767px)').matches;
    rk.appendChild(el('a', {class: 'td-ps hide-print', href: psPh ? 'index.html?p#' + (X.key || 'day') + '&d=' + iso(today) + '&ordo=low' : 'booklet.html#&d=' + iso(today) + '&view=sheet', title: psPh ? 'The propers of this day, in Latin and English' : 'The propers of this day, on a sheet to print'}, [psI, 'Propers']));
    // the day's other two papers (a phone has the Daily Ordo at the head of its own list of the day, and the booklets among the books)
    [['ordo.html#' + iso(today), 'Daily Ordo', 'The day in short, to read or print'], ['booklet.html#' + (X.key || '') + '&d=' + iso(today), 'Booklets', 'The booklets for this Mass, to print']].forEach(function (p) {
      rk.appendChild(el('a', {class: 'td-ps td-ps2 hide-print', href: p[0], title: p[2], text: p[1]}));
    });
  }
  d.title = (X.la ? X.la + ' — ' : '') + 'Dominican Rite — Today';
  var c60 = P.cal60 && P.cal60();
  var cal = d.getElementById('tdCal');
  cal.appendChild(d.createTextNode('By the ' + (c60 ? '1960' : '1939') + ' calendar. '));
  cal.appendChild(el('a', {href: massHref(today), text: 'Change it in the Mass’s Settings'}));
  if (window.OPTour) { var t1 = el('span', {class: 'td-tour1'}); t1.appendChild(d.createTextNode(' · ')); t1.appendChild(OPTour.button()); cal.appendChild(t1); }   // the tour again
  // on a phone Today fits one screen (Joseph, 11 Dec 2026: "on the today screen you didn't have to scroll at all"): the foot of
  // the page (the support buttons, the note, Report an error) is folded into one quiet line here; the full foot is on every other page
  var tl = el('p', {class: 'td-links hide-print'});
  tl.appendChild(el('a', {href: 'https://dominicanfriars.org/donate', target: '_blank', rel: 'noopener', text: 'Support the Friars'}));
  tl.appendChild(d.createTextNode(' · '));
  tl.appendChild(el('a', {href: 'about.html#disclaimer', text: 'About'}));
  tl.appendChild(d.createTextNode(' · '));
  var rep = el('a', {href: '#', text: 'Report an error'});
  rep.addEventListener('click', function (e) { e.preventDefault(); var b = d.querySelector('.report-btn'); if (b) b.click(); });
  tl.appendChild(rep);
  if (window.OPTour) { tl.appendChild(d.createTextNode(' · ')); tl.appendChild(OPTour.button()); }   // (on a phone the tour is named here, not in the line above)
  // (Joseph, 12 Dec 2026, decluttering: the calendar line and the links are not on Today; the foot of every other page has
  // the links, Settings the calendar)
  cal.hidden = true;

  // (24 Dec 2026, Joseph: "It feels very bloated ... using the data": the tiles and the desk of fifteen links that stood here led
  // to pages the menu and the Library lead to already; from Today three readers in four went on to the Mass or the Office. The
  // day's own papers, the Propers, the Daily Ordo and the booklets, are on the day's line; the books stand once, under the week.)
  // The Hour now, the Mass and the whole day in order are drawn by js/shell.js (drawDay), on every screen.
  // ---- the site as an app: on Today, until it is installed and saved (js/ui.js OPOffline)
  if (false && window.OPOffline && !(OPOffline.standalone() && OPOffline.saved())) {   // (in Settings now: the home page is simple, Joseph 5 Dec 2026)
    var calP = d.getElementById('tdCal'); calP.parentNode.insertBefore(OPOffline.card(), calP);
  }

  }
  draw();

  // ---- the room of each block (speed-qol E): today.html holds it, from the last visit today, before this script has run,
  // so that nothing moves when the day is drawn; now that it is drawn the blocks take their own height again, and the
  // heights are kept for the next visit, once the page and its fonts have settled (the same day, width and text size)
  var HOLD = ['tdDay', 'today'];
  HOLD.forEach(function (id) { var e = d.getElementById(id); if (e) e.style.minHeight = ''; });
  d.getElementById('tdDay').style.minWidth = '';   // the day, centred: its width too, so it stays where it is
  function keepHeights() {
    try {
      var h = {}, k = today.getFullYear() + '-' + (today.getMonth() + 1) + '-' + today.getDate() + '|' + window.innerWidth + '|' + load('textSize');
      // the computed height, in the page's own pixels (the larger text sizes zoom the column, and the held height with it)
      HOLD.forEach(function (id) { var e = d.getElementById(id), v = e ? parseFloat(getComputedStyle(e).height) : NaN; if (v >= 0) h[id] = Math.round(v * 10) / 10; });
      var w = parseFloat(getComputedStyle(d.getElementById('tdDay')).width);
      localStorage.setItem('tdHold', JSON.stringify({k: k, h: h, w: w >= 0 ? Math.round(w * 10) / 10 : 0}));
    } catch (e) {}
  }
  var settled = function () { setTimeout(keepHeights, 300); };
  if (d.readyState === 'complete') settled(); else window.addEventListener('load', settled);
  if (d.fonts && d.fonts.ready) d.fonts.ready.then(settled);

  // ---- a page left open (Joseph, 9 Dec 2026: "it's stuck on Wednesday for me and does not update"). The day, the Hour
  // now and the next Mass were worked out once, when the page was opened: a page left open, kept in the background by the
  // phone, opened again from the home-screen app or brought back by the browser's Back went on showing the day and the
  // Hour it was first opened at. Now the page is drawn again whenever the day, the Hour or the next Mass has changed:
  // when it is seen again, and every half minute while it is on the screen (not in the middle of the tour, which points
  // at what is drawn; it is drawn after the tour instead).
  function stamp(n) { var h = n.getHours(); return n.getFullYear() + '-' + n.getMonth() + '-' + n.getDate() + '|' + hourNow(n) + '|' + (h < 13) + '|' + (h >= 20) + '|' + (P.massNow ? P.massNow(n, h) : ''); }
  function fresh() {
    if (d.visibilityState === 'hidden' || d.querySelector('.tour')) return;
    if (stamp((window.OPPlace ? OPPlace.now() : new Date())) !== drawn) draw();
  }
  d.addEventListener('visibilitychange', fresh);
  window.addEventListener('pageshow', fresh);
  window.addEventListener('focus', fresh);
  setInterval(fresh, 30000);
})();
