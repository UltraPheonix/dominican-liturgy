/* the Propers Sheet page (propers.html; Joseph, 11 Dec 2026: "a quick propers button to the today section … you should be
   able to select the day you want"): the sheet of any day (js/booklet.js b=sheet) shown here, in English or in Latin and
   English, and printed folded. The day's Mass comes from the Mass page's own engine (js/app.js ProprOP.dayInfo), by the
   reader's calendar; nothing liturgical is decided here. */
(function () {
  var d = document, P = window.ProprOP;
  if (!P || !d.getElementById('propers')) return;
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function iso(x) { return x.getFullYear() + '-' + pad(x.getMonth() + 1) + '-' + pad(x.getDate()); }
  function fromIso(s) { var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || ''); return m ? new Date(+m[1], m[2] - 1, +m[3]) : null; }
  function add(x, n) { var y = new Date(x); y.setDate(y.getDate() + n); return y; }
  function lsGet(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  function lsSet(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  var now = window.OPPlace ? OPPlace.now() : new Date(), day = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  var h0 = fromIso(location.hash.replace(/^#/, '').split('&')[0]); if (h0) day = h0;
  var lang = lsGet('bkSheetLang') === 'both' ? 'both' : 'en';
  var paper = window.OPPlace && OPPlace.letter() ? 'letter' : 'a4';
  try { var bp = JSON.parse(lsGet('bkPrefs') || '{}'); if (bp.paper === 'letter' || bp.paper === 'a4') paper = bp.paper; } catch (e) {}
  var frame = d.getElementById('psFrame'), dateIn = d.getElementById('psDate'), sub = d.getElementById('psSub'), msg = d.getElementById('psMsg');
  var bEn = d.getElementById('psEn'), bBoth = d.getElementById('psBoth'), X = null;
  function info() { try { return P.dayInfo(day); } catch (e) { return null; } }
  function url(mode) {
    return 'booklet.html?b=sheet' + (mode === 'print' ? '&print=1' : '&embed=1') + '&sl=' + lang + '&tr=facing&paper=' + paper +
      '&bind=' + (mode === 'print' ? 'fold' : 'sheets') + '#' + X.key + '&d=' + iso(day) + '&ordo=sung';
  }
  function draw() {
    X = info();
    dateIn.value = iso(day);
    try { history.replaceState(null, '', location.pathname + '#' + iso(day)); } catch (e) {}
    bEn.setAttribute('aria-pressed', String(lang === 'en')); bBoth.setAttribute('aria-pressed', String(lang === 'both'));
    var wd = day.toLocaleDateString('en-GB', {weekday: 'long', day: 'numeric', month: 'long', year: 'numeric'});
    sub.textContent = wd + (X ? ' · ' + (X.en || X.la || '') : '');
    var none = !X || !X.key || X.lack;
    msg.hidden = !none; frame.parentNode.hidden = none; d.getElementById('psPrint').disabled = none;
    if (none) { msg.textContent = 'The propers of this day’s Mass are not on the site yet.'; return; }
    frame.parentNode.classList.add('wait');
    frame.src = url('embed');
  }
  // the sheet's height, as the booklet tells it (js/booklet.js tell)
  window.addEventListener('message', function (e) {
    if (e.origin !== location.origin || !e.data || !e.data.opBooklet || e.source !== frame.contentWindow) return;
    if (e.data.h) frame.style.height = Math.ceil(e.data.h) + 'px';
    if (e.data.ready) frame.parentNode.classList.remove('wait');
  });
  d.getElementById('psPrev').addEventListener('click', function () { day = add(day, -1); draw(); });
  d.getElementById('psNext').addEventListener('click', function () { day = add(day, 1); draw(); });
  dateIn.addEventListener('change', function () { var x = fromIso(dateIn.value); if (x) { day = x; draw(); } });
  bEn.addEventListener('click', function () { if (lang === 'en') return; lang = 'en'; lsSet('bkSheetLang', 'en'); draw(); });
  bBoth.addEventListener('click', function () { if (lang === 'both') return; lang = 'both'; lsSet('bkSheetLang', 'both'); draw(); });
  d.getElementById('psPrint').addEventListener('click', function () {
    var coarse = window.matchMedia && matchMedia('(pointer: coarse)').matches;
    window.open(url('print'), '_blank');
  });
  draw();
})();
