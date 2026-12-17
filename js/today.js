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
  // ---- the question box: typing opens the site's search with the words
  var q = d.getElementById('tdQ');
  function ask(v) { if (window.OPSearch) { q.value = ''; window.OPSearch.open(v || ''); } }
  // a question asked on a page without the calendar engine (js/ask.js) arrives here as ?ask=…: answer it at once
  (function () { var m = /[?&]ask=([^&#]*)/.exec(location.search); if (m) setTimeout(function () { try { history.replaceState(null, '', location.pathname + location.hash); } catch (e) {} ask(decodeURIComponent(m[1].replace(/\+/g, ' '))); }, 300); })();
  q.addEventListener('input', function () { if (q.value) ask(q.value); });
  q.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); ask(q.value); } });

  // ---- everything that hangs on the day and the hour, drawn again when they change (fresh() below)
  var drawn = '';
  function draw() {
  now = (window.OPPlace ? OPPlace.now() : new Date()); today = new Date(now.getFullYear(), now.getMonth(), now.getDate()); drawn = stamp(now);
  var X = info(today);
  // what an earlier drawing put in (nothing, the first time)
  ['tdRank', 'tdCal', 'tdPills', 'tdTiles', 'tdDays'].forEach(function (id) { var e = d.getElementById(id); if (e) e.textContent = ''; });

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

  // ---- suggestions from the day
  var pills = d.getElementById('tdPills') || d.createElement('nav');   // (the home page is simple now: no suggestions, Joseph 5 Dec 2026)
  function pill(text, href, title) { var a = el('a', {class: 'td-pill', href: href, text: text}); if (title) a.title = title; pills.appendChild(a); }
  var late = now.getHours() >= 20;
  pill(late ? 'Compline tonight' : 'Vespers tonight', 'office.html#' + (late ? 'Completorium' : 'Vespera') + '&d=' + iso(today));
  var sun = add(today, 7 - today.getDay()), xs = info(sun);
  pill('Next Sunday', massHref(sun, xs), [xs.la, xs.en].filter(Boolean).join(' — '));
  // the next feast of the I or II class in the coming two weeks (not a Sunday or a day of the Time)
  for (var i = 1; i <= 14; i++) {
    var fd = add(today, i), fx = info(fd), o = fx.day && fx.day.office || {};
    var hi = o.cls ? /^(I|II)$/.test(o.cls) : /\b(I|II) classis\b/.test(o.rank || '');
    if (fx.key && hi && /^(feast|tfeast)$/.test(o.kind || '') && iso(fd) !== iso(sun)) {
      pill(fx.en || fx.la, massHref(fd, fx), WD[fd.getDay()] + ' ' + fd.getDate() + ' ' + MO[fd.getMonth()] + ' · ' + (fx.rank || ''));
      break;
    }
  }
  // Lent and Holy Week: the way to Holy Week (it is not in the phone's tab bar)
  var E = P.easter(today.getFullYear()), toE = P.diffDays(E, today), HWK = ['Quad6', 'Quad6m', 'Quad6t', 'Quad6w', 'Quad6h', 'Quad6f', 'Quad6s'];
  var inHW = toE >= 1 && toE <= 7, inLent = toE >= 1 && toE <= 46;
  if (inLent) pill('Holy Week', 'holyweek.html' + (inHW ? '#' + HWK[7 - toE] : ''));
  // no more: the week is on the page and Booklets is a tile (Joseph, 5 Dec 2026: "I like the cards that we have now, just so cluttered")

  // ---- four tiles
  var SVG = {
    mass: '<svg viewBox="0 0 40 40" aria-hidden="true"><rect x="17" y="3" width="6" height="34" fill="currentColor"/><rect x="3" y="17" width="34" height="6" fill="currentColor"/><circle cx="20" cy="4" r="3.6" fill="currentColor"/><circle cx="20" cy="36" r="3.6" fill="currentColor"/><circle cx="4" cy="20" r="3.6" fill="currentColor"/><circle cx="36" cy="20" r="3.6" fill="currentColor"/></svg>',
    hour: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg>',
    book: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M6 9V3h12v6M6 17H4a1 1 0 0 1-1-1v-6a1 1 0 0 1 1-1h16a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1h-2M7 14h10v7H7z"/></svg>',
    ordo: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" d="M5 3h10l4 4v14H5zM14 3v5h5M8.5 12h7M8.5 15.5h7M8.5 19h4"/></svg>',
    rub: '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M4 4.5A1.5 1.5 0 0 1 5.5 3H12v18H5.5A1.5 1.5 0 0 1 4 19.5zM20 4.5A1.5 1.5 0 0 0 18.5 3H12v18h6.5a1.5 1.5 0 0 0 1.5-1.5z"/></svg>'
  };
  function tile(icon, title, sub, href) {
    var a = el('a', {class: 'td-tile', href: href}, [el('span', {class: 'td-ic'}), el('span', {class: 'td-tt', text: title}), el('span', {class: 'td-ts', text: sub})]);
    a.firstChild.innerHTML = SVG[icon];
    return a;
  }
  // "I am · this Mass is", as the Mass page's chip says it (js/shell.js chipLabel)
  var role = load('role'), mf = load('mform');
  if (!/^(low|sung|solemn|conv)$/.test(mf)) mf = role === 'priest' ? 'low' : role === 'friar' ? 'conv' : 'sung';
  var RN = {priest: 'Priest', choir: 'Choir', pews: 'Pews', friar: 'Friar'}, FN = {low: 'Low', sung: 'Sung', solemn: 'Solemn', conv: 'Conv.'};
  var massSub = role === 'choir' ? 'Choir · the propers' : role ? RN[role] + ' · ' + FN[mf] : 'Today’s propers';
  var hwKey = /^Quad6[mtwhfs]?$/.test(X.key);
  var hr = hourNow(), tiles = d.getElementById('tdTiles');
  tiles.appendChild(tile('mass', 'The Mass', hwKey ? 'in Holy Week' : 'today’s Mass, as you need it', hwKey ? 'holyweek.html#' + X.key : massHref(today)));
  tiles.appendChild(tile('hour', 'The Office', 'the Hours of the day', 'office.html#' + hr + '&d=' + iso(today)));
  tiles.appendChild(tile('ordo', 'Daily Ordo', 'the day in short, to print', 'ordo.html#' + iso(today)));
  tiles.appendChild(tile('book', 'Booklets', 'to print for this Mass', 'booklet.html#' + (X.key || '') + '&d=' + iso(today)));

  // ---- on a computer, Today is a desk for study (Joseph, 17 Dec 2026: "keeping it mainly research focused not really prayer
  // focused ... research and chant practice should come above booklets"): the day's books for study, the chants to practise, then
  // this Mass's booklets, each opening on its own tab of the Booklets page. A tablet keeps the four tiles over study and
  // practice, with no booklet grid ("on tablet ... a happy middle ground ... with prayer and research but not as much
  // booklets"); a phone keeps its own Today.
  (function () {
    var bk = 'booklet.html#' + (X.key || '') + '&d=' + iso(today) + '&view=';
    var B = [['choir', 'Choir Book', 'the chants, in square notation'], ['priest', 'Priest’s Missal', 'the Order of Mass with the propers'],
      ['cong', 'People’s Booklet', 'Latin and English, with the postures'], ['read', 'Readings', 'the lessons set to their tones'],
      ['sheet', 'Propers Sheet', 'one page: the day’s propers'], ['office', 'Office Booklet', 'an Hour of the day, to sing']];
    var S = [['ordo', 'Daily Ordo', 'the day in short', 'ordo.html#' + iso(today)],
      ['mass', 'The Mass', 'the texts and chants', hwKey ? 'holyweek.html#' + X.key : massHref(today)],
      ['hour', 'The Office', 'the Hours of the day', 'office.html#' + hr + '&d=' + iso(today)],
      ['rub', 'Rubrics', 'the Missal’s rubrics', 'rubrics.html'],
      ['rub', 'Breviary rubrics', 'how the Office is said', 'breviary-rubrics.html'],
      ['rub', 'Cæremoniale', 'the Order’s ceremonial, 1869', 'caeremoniale.html']];
    var NOTE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M9 18V5l11-2v13"/><circle cx="6.5" cy="18" r="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.5" cy="16" r="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>';
    var C = [['Today’s chants', 'the Mass’s chants, to play and sing', hwKey ? 'holyweek.html#' + X.key : massHref(today)],
      ['Psalm tones', 'any psalm, on any Dominican tone', 'psalms.html'],
      ['Chant library', 'every chant, with its score and its days', 'library.html']];
    var desk = el('section', {class: 'td-desk hide-print', 'aria-label': 'Study, chant practice and booklets'});
    var h = function (t, sub, href, more, cls) { return el('div', {class: 'td-dh' + (cls ? ' ' + cls : '')}, [el('h2', {text: t}), el('span', {text: sub}), href ? el('a', {href: href, text: more}) : null]); };
    var card = function (cls, ic, t, sub, href) { var a = el('a', {class: cls, href: href}, [el('span', {class: 'td-ic'}), el('b', {text: t}), el('span', {text: sub})]); a.firstChild.innerHTML = ic; return a; };
    var g2 = el('div', {class: 'td-dst'});
    S.forEach(function (x) { g2.appendChild(card('td-ds', SVG[x[0]], x[1], x[2], x[3])); });
    var g3 = el('div', {class: 'td-dbk td-dpr'});
    C.forEach(function (x) { g3.appendChild(card('td-db', NOTE, x[0], x[1], x[2])); });
    var g1 = el('div', {class: 'td-dbk td-dbks'});
    B.forEach(function (b) { g1.appendChild(card('td-db', SVG.book, b[1], b[2], bk + b[0])); });
    desk.appendChild(h('Study the day', X.en || X.la || '', 'library.html', 'The Library ›'));
    desk.appendChild(g2);
    desk.appendChild(h('Practise the chants', '', 'library.html', 'All chants ›'));
    desk.appendChild(g3);
    desk.appendChild(h('Booklets for this Mass', '', bk + 'choir', 'Open Booklets ›', 'td-dbh'));
    desk.appendChild(g1);
    tiles.parentNode.insertBefore(desk, tiles.nextSibling);
  })();

  // ---- next up (Joseph, 4 Dec 2026: "Next-up card on Today"): the Hour now and the one after it, and the next Mass (today's
  // until one in the afternoon, then tomorrow's), each with its page; the booklets of that Mass
  var ORDER = ['Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona', 'Vespera', 'Completorium'];
  var FROM = {Matutinum: 'until 5', Laudes: '5 – 8', Prima: '8 – 9', Tertia: '9 – 11', Sexta: '11 – 2', Nona: '2 – 4', Vespera: '4 – 8', Completorium: 'from 8 pm'};
  var hNext = ORDER[(ORDER.indexOf(hr) + 1) % ORDER.length];
  var mDay = now.getHours() < 13 ? today : add(today, 1), mx = info(mDay);
  var mWhen = mDay === today ? 'Today' : 'Tomorrow';
  var row = function (k, name, when, href, extra) { return el('div', {class: 'td-nr'}, [el('span', {class: 'td-nk', text: k}), el('a', {class: 'td-nn', href: href, text: name}), when ? el('span', {class: 'td-nt', text: when}) : null, extra || null]); };
  var nx = el('section', {class: 'td-next', 'aria-label': 'Next up'}, [
    row('Now', HOURS[hr], FROM[hr], 'office.html#' + hr + '&d=' + iso(today)),
    row('Next', HOURS[hNext], FROM[hNext], 'office.html#' + hNext + '&d=' + iso(hNext === 'Matutinum' ? add(today, 1) : today)),
    row('Mass', mx.en || mx.la || 'The Mass', mWhen.toLowerCase(), hwKey && mDay === today ? 'holyweek.html#' + X.key : massHref(mDay, mx))]);
  nx.children[0].classList.add('td-now'); nx.children[2].classList.add('td-mass');
  // where you left off, in the last half day (js/ui.js keeps it): first, with how far through you were
  try {
    var lp = JSON.parse(localStorage.getItem('lastPlace') || 'null');
    if (lp && Date.now() - lp.t < 12 * 3600e3 && lp.href) {
      var cr = row('Continue', lp.label, lp.pct + '%', lp.href); cr.classList.add('td-cont');
      nx.insertBefore(cr, nx.firstChild); nx.classList.add('has-cont');
    }
  } catch (e) {}
  // (into the place today.html keeps for it, so the page below does not move when it comes)
  var nxSlot = d.getElementById('tdNext'); nx.id = 'tdNext';
  if (nxSlot) nxSlot.parentNode.replaceChild(nx, nxSlot); else tiles.parentNode.insertBefore(nx, tiles);
  // ---- the site as an app: on Today, until it is installed and saved (js/ui.js OPOffline)
  if (false && window.OPOffline && !(OPOffline.standalone() && OPOffline.saved())) {   // (in Settings now: the home page is simple, Joseph 5 Dec 2026)
    var calP = d.getElementById('tdCal'); calP.parentNode.insertBefore(OPOffline.card(), calP);
  }

  // ---- the week: seven days from today
  var days = d.getElementById('tdDays');
  for (var w = 0; days && w < 7; w++) {   // (the week is in the Daily Ordo now)
    var dt = add(today, w), x = info(dt);
    var a = el('a', {class: 'td-dcard' + (w ? '' : ' on'), href: massHref(dt, x), title: [x.la, x.en].filter(Boolean).join(' — ')},
      [el('span', {class: 'td-dd', text: WD[dt.getDay()].slice(0, 3) + ' ' + dt.getDate()}), dot(x.color), el('span', {class: 'td-dn', text: shortName(dt, x) || '—'})]);
    if (!w) a.setAttribute('aria-current', 'date');
    days.appendChild(a);
  }
  }
  draw();

  // ---- the room of each block (speed-qol E): today.html holds it, from the last visit today, before this script has run,
  // so that nothing moves when the day is drawn; now that it is drawn the blocks take their own height again, and the
  // heights are kept for the next visit, once the page and its fonts have settled (the same day, width and text size)
  var HOLD = ['tdDay', 'tdPills', 'tdNext', 'tdTiles', 'tdDays', 'today'];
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
  function stamp(n) { var h = n.getHours(); return n.getFullYear() + '-' + n.getMonth() + '-' + n.getDate() + '|' + hourNow(n) + '|' + (h < 13) + '|' + (h >= 20); }
  function fresh() {
    if (d.visibilityState === 'hidden' || d.querySelector('.tour')) return;
    if (stamp((window.OPPlace ? OPPlace.now() : new Date())) !== drawn) draw();
  }
  d.addEventListener('visibilitychange', fresh);
  window.addEventListener('pageshow', fresh);
  window.addEventListener('focus', fresh);
  setInterval(fresh, 30000);
})();
