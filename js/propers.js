/* the Propers Sheet page (propers.html; Joseph, 11 Dec 2026: "a quick propers button to the today section … you should be
   able to select the day you want", then "add some calendar settings and some other options"): the sheet of any day
   (js/booklet.js b=sheet) shown here and printed. The day's Mass, and the other Masses allowed that day, come from the Mass
   page's own engine (js/app.js ProprOP.ordoOf), by the reader's calendar (localStorage 'calendar', the same setting as the
   Mass page's); nothing liturgical is decided here. */
(function () {
  var d = document, P = window.ProprOP;
  if (!P || !d.getElementById('propers')) return;
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function iso(x) { return x.getFullYear() + '-' + pad(x.getMonth() + 1) + '-' + pad(x.getDate()); }
  function fromIso(s) { var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || ''); return m ? new Date(+m[1], m[2] - 1, +m[3]) : null; }
  function add(x, n) { var y = new Date(x); y.setDate(y.getDate() + n); return y; }
  function lsGet(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  function lsSet(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function todayD() { var n = window.OPPlace ? OPPlace.now() : new Date(); return new Date(n.getFullYear(), n.getMonth(), n.getDate()); }
  function hashBits() { var b = location.hash.replace(/^#/, '').split('&'), o = {d: fromIso(b[0])}; b.slice(1).forEach(function (x) { var kv = x.split('='); if (kv[0] === 'm') o.m = decodeURIComponent(kv[1] || ''); }); return o; }
  var h0 = hashBits(), day = h0.d || todayD(), pick = h0.m || '';
  var bp = {}; try { bp = JSON.parse(lsGet('bkPrefs') || '{}') || {}; } catch (e) {}
  var O = {
    sl: lsGet('bkSheetLang') === 'both' ? 'both' : 'en',
    cal: lsGet('calendar') === '1939' ? '1939' : '1960',
    paper: /^(a4|letter)$/.test(lsGet('psPaper')) ? lsGet('psPaper') : (bp.paper === 'letter' || bp.paper === 'a4') ? bp.paper : (window.OPPlace && OPPlace.letter() ? 'letter' : 'a4'),
    bind: lsGet('psBind') === 'fold' ? 'fold' : 'sheets'   // single pages unless folding is chosen (Joseph, 12 Dec 2026: "supposed to be normal not folded")
  };
  var SAVE = {sl: 'bkSheetLang', cal: 'calendar', paper: 'psPaper', bind: 'psBind'};
  var frame = d.getElementById('psFrame'), box = frame.parentNode, dateIn = d.getElementById('psDate'), sub = d.getElementById('psSub'), msg = d.getElementById('psMsg');
  var fitH = 0, sel = d.getElementById('psMass'), massRow = d.getElementById('psMassRow'), foot = d.getElementById('psFoot'), key = '', X = null;
  function url(mode) {
    return 'booklet.html?b=sheet' + (mode === 'print' ? '&print=1' : '&embed=1') + '&sl=' + O.sl + '&tr=facing&paper=' + O.paper +
      '&bind=' + (mode === 'print' ? O.bind : 'sheets') + (O.bind === 'sheets' ? '&pg=full' : '') + '#' + key + '&d=' + iso(day) + '&ordo=sung';
  }
  function marks() {
    [].forEach.call(d.querySelectorAll('#psOpts [data-k]'), function (b) { b.setAttribute('aria-pressed', String(O[b.getAttribute('data-k')] === b.getAttribute('data-v'))); });
    foot.textContent = O.bind === 'fold'
      ? 'Folded booklet: two small pages to each side of the paper. Print on both sides, flipping on the short edge, then fold in half.'
      : 'Single pages: the sheet on whole ' + (O.paper === 'letter' ? 'Letter' : 'A4') + ' pages, printed one to a side.';
    foot.appendChild(d.createTextNode(' More choices on the ')); var a = d.createElement('a'); a.href = 'booklet.html'; a.textContent = 'Booklets'; foot.appendChild(a); foot.appendChild(d.createTextNode(' page.'));
  }
  function draw() {
    try { X = P.ordoOf(day); } catch (e) { X = null; }
    var I = X && X.info || {};
    var alts = X ? X.alts.filter(function (a) { return a.key; }) : [];
    key = I.key || '';
    if (pick && alts.some(function (a) { return a.key === pick; })) key = pick; else pick = '';
    dateIn.value = iso(day);
    try { history.replaceState(null, '', location.pathname + location.search + '#' + iso(day) + (pick ? '&m=' + encodeURIComponent(pick) : '')); } catch (e) {}
    // the Mass: the day's own, or one of the others the rubrics allow (as the Mass page offers them)
    sel.textContent = '';
    massRow.hidden = !alts.length;
    if (alts.length) {
      var o0 = d.createElement('option'); o0.value = ''; o0.textContent = (I.en || I.la || 'The Mass of the day') + ' (of the day)'; sel.appendChild(o0);
      alts.forEach(function (a) { var o = d.createElement('option'); o.value = a.key; o.textContent = a.la + (a.label ? ' — ' + a.label.replace(/^Or[^:]*:\s*/, '').split(';')[0] : ''); sel.appendChild(o); });
      sel.value = pick;
    }
    var wd = day.toLocaleDateString('en-GB', {weekday: 'long', day: 'numeric', month: 'long', year: 'numeric'});
    var nm = pick ? (sel.options[sel.selectedIndex] || {}).textContent : (I.en || I.la || '');
    if (!pick && day.getDay() !== 0 && /(^|\s)Sunday\b/.test(nm) && /^Feria|feria/.test(I.rank || '')) nm = 'Feria · Mass of the ' + nm;
    sub.textContent = wd + (nm ? ' · ' + nm : '');
    d.getElementById('psToday').hidden = iso(day) === iso(todayD());
    marks();
    var none = !key || (!pick && I.lack);
    msg.hidden = !none; box.hidden = none; d.getElementById('psPrint').disabled = none;
    if (none) { msg.textContent = 'The propers of this day’s Mass are not on the site yet.'; return; }
    var u = url('embed');
    if (frame.getAttribute('src') === u) return;
    box.classList.add('wait'); fitH = 0;
    // a frame out of sight (below the choices on a phone) is laid out at no height and shown when ready: Safari slows the
    // timers of a frame that is out of sight, and the sheet is laid out a timer at a time (as js/bbuilder.js does)
    var r = box.getBoundingClientRect();
    frame.classList.toggle('ps-lay0', r.top > (window.innerHeight || d.documentElement.clientHeight) || r.bottom < 0);
    frame.setAttribute('src', u);
  }
  // the sheet's height, as the booklet tells it (js/booklet.js tell); 'ready' when it is made
  window.addEventListener('message', function (e) {
    if (e.origin !== location.origin || !e.data || !e.data.opBooklet || e.source !== frame.contentWindow) return;
    if (e.data.h && !e.data.ready) fitH = e.data.h;
    var h = fitH || e.data.h;
    if (h && (!frame.classList.contains('ps-lay0') || e.data.ready || e.data.error)) frame.style.height = Math.ceil(h) + 'px';
    if (e.data.ready || e.data.error) { frame.classList.remove('ps-lay0'); box.classList.remove('wait'); }
  });
  function go(n) { day = n; pick = ''; draw(); }
  d.getElementById('psPrev').addEventListener('click', function () { go(add(day, -1)); });
  d.getElementById('psNext').addEventListener('click', function () { go(add(day, 1)); });
  d.getElementById('psToday').addEventListener('click', function () { go(todayD()); });
  dateIn.addEventListener('change', function () { var x = fromIso(dateIn.value); if (x) go(x); });
  sel.addEventListener('change', function () { pick = sel.value; draw(); });
  [].forEach.call(d.querySelectorAll('#psOpts [data-k]'), function (b) {
    b.addEventListener('click', function () {
      var k = b.getAttribute('data-k'), v = b.getAttribute('data-v');
      if (O[k] === v) return;
      O[k] = v; lsSet(SAVE[k], v);
      // the calendar is the site's own setting (js/app.js CAL, read when the page opens): open the page again with it
      if (k === 'cal') { location.reload(); return; }
      draw();
    });
  });
  window.addEventListener('hashchange', function () { var h = hashBits(); if (h.d && (iso(h.d) !== iso(day) || (h.m || '') !== pick)) { day = h.d; pick = h.m || ''; draw(); } });
  // (a phone: in the same window, as js/bbuilder.js printBook; the booklet's page has the way back)
  d.getElementById('psPrint').addEventListener('click', function () { if (window.matchMedia && matchMedia('(pointer: coarse)').matches) location.href = url('print'); else window.open(url('print'), '_blank'); });
  draw();
})();
