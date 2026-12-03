/* The other pages in the Mass page's design "A+E 1" (Joseph, 3 Dec 2026: "cluttered", "nothing is intuitive"): Holy Week,
   the Office and the Library. Like js/shell.js it only moves and labels the page's own controls, so app.js and office.js
   keep working on the same elements:
   - Holy Week: a day bar like the Mass page's (‹ day ›, a list of the seven days under the day, the rite in a chip on
     the right); the rite, the translation, the Order of Mass, the Kyriale and Print & share go in Settings, as rows.
   - Office: a chip by the day for Settings; Settings as rows (the Office, the translation, chant, the day).
   - Library: the contents of a long page fold away on a phone. */
(function () {
  'use strict';
  var d = document, path = (location.pathname.split('/').pop() || 'index.html');
  function el(tag, attrs, kids) {
    var e = d.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { if (k === 'text') e.textContent = attrs[k]; else e.setAttribute(k, attrs[k]); });
    (kids || []).forEach(function (c) { if (c) e.appendChild(typeof c === 'string' ? d.createTextNode(c) : c); });
    return e;
  }
  // the rows of Settings, as on the Mass page (shell.css: .grp, .row, .row-flat, .row-sw)
  var VALS = [];
  function group(title, rows) { return el('section', {class: 'grp'}, [el('h3', {text: title})].concat(rows.filter(Boolean))); }
  function flat(label, kids, hint) { return el('div', {class: 'row row-flat'}, [el('div', {class: 'rl', text: label})].concat(kids.filter(Boolean)).concat(hint ? [el('p', {class: 'sh-hint', text: hint})] : [])); }
  function row(label, value, kids, hint) {
    var v = el('span', {class: 'rv'});
    var dt = el('details', {class: 'row'}, [el('summary', {}, [el('span', {class: 'rl', text: label}), v]),
      el('div', {class: 'rb'}, (hint ? [el('p', {class: 'sh-hint', text: hint})] : []).concat(kids.filter(Boolean)))]);
    VALS.push(function () { try { v.textContent = value() || ''; } catch (e) {} });
    dt.addEventListener('toggle', function () { if (dt.open) dt.parentNode.querySelectorAll('details.row[open]').forEach(function (o) { if (o !== dt) o.open = false; }); });
    return dt;
  }
  function sw(label, small, input) {   // a switch row around the page's own checkbox (its listeners stay on it)
    if (!input) return null;
    var old = input.closest('label'); if (old) old.hidden = true;
    return el('label', {class: 'row row-sw'}, [el('span', {class: 'rl', text: label}), small ? el('small', {text: small}) : null, input]);
  }
  function selText(id) { var x = d.getElementById(id); if (!x || !x.options || x.selectedIndex < 0) return ''; return x.options[x.selectedIndex].text; }
  function refresh() { VALS.forEach(function (f) { f(); }); }
  function field(id) { var x = d.getElementById(id); return x && (x.closest('.field') || x); }
  // the sheet: called "Settings", as the gear in the menu is; a chip by the day opens it too
  function settingsSheet() {
    var sheet = d.getElementById('sheet'), gear = d.getElementById('gear');
    if (!sheet) return null;
    var h = sheet.querySelector('.sheet-head span'); if (h) h.textContent = 'Settings';
    sheet.setAttribute('aria-label', 'Settings');
    if (gear) { gear.title = 'Settings'; gear.querySelectorAll('span').forEach(function (s) { s.textContent = 'Settings'; }); }
    ['change', 'click'].forEach(function (ev) { sheet.addEventListener(ev, function () { setTimeout(refresh, 60); }); });
    if (gear) gear.addEventListener('click', function () { setTimeout(refresh, 0); });
    return sheet;
  }
  function chipFor(daybar, label) {
    var gear = d.getElementById('gear');
    var chip = el('button', {type: 'button', class: 'tm-chip pg-chip hide-print', 'aria-controls': 'sheet', title: 'Settings'}, [el('span', {class: 'tm-l', text: label}), ' ▾']);
    chip.addEventListener('click', function () { refresh(); if (gear) gear.click(); });
    daybar.appendChild(chip);
    return chip;
  }
  // "Thu 3 Dec 2026 · Today" → "Thu 3 Dec · Today" on a phone, as on the Mass page
  function shortOnPhone(node) {
    if (!node) return;
    function f() { if (!window.matchMedia('(max-width: 600px)').matches) return; var t = node.textContent, s = t.replace(/\s\d{4}/, ''); if (t !== s) node.textContent = s; }
    new MutationObserver(f).observe(node, {childList: true, characterData: true, subtree: true}); f();
  }

  // ================================================================ Holy Week
  function holyWeek() {
    var inner = d.querySelector('.content .inner'), pick = d.querySelector('.hw-pick'), days = d.getElementById('hwDays');
    var rite = d.getElementById('hwRite'), show59 = d.getElementById('hwShow59'), sheet = settingsSheet();
    if (!inner || !pick || !days || !sheet) return;
    d.body.classList.add('pg-hw');
    // the day bar: ‹ Palm Sunday ›, the seven days under the name, the rite in the chip
    var prev = el('button', {type: 'button', class: 'day-step', 'aria-label': 'Previous day', text: '‹'});
    var next = el('button', {type: 'button', class: 'day-step', 'aria-label': 'Next day', text: '›'});
    var lab = el('button', {type: 'button', class: 'hw-dlab day-pick', 'aria-haspopup': 'true', 'aria-expanded': 'false', title: 'Choose a day of Holy Week'});
    var pop = el('div', {class: 'hw-pop', role: 'dialog', 'aria-label': 'Days of Holy Week', hidden: ''});
    var bar = el('div', {class: 'daybar hw-daybar hide-print'}, [prev, lab, next, pop]);
    pop.appendChild(days);
    inner.insertBefore(bar, pick);
    pick.hidden = true;
    var chip = chipFor(bar, 'Traditional');
    // the date of each day this year (or next, once Easter is past), as app.js counts it
    function easter(y) {
      var a = y % 19, b = Math.floor(y / 100), c = y % 100, dd = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3),
        h = (19 * a + b - dd - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451);
      return new Date(y, Math.floor((h + l - 7 * m + 114) / 31) - 1, ((h + l - 7 * m + 114) % 31) + 1);
    }
    var today = new Date(); today.setHours(0, 0, 0, 0);
    var E = easter(today.getFullYear()); if (today > E) E = easter(today.getFullYear() + 1);
    var MO = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
    var btns = Array.prototype.slice.call(days.querySelectorAll('button'));
    btns.forEach(function (b, i) {
      var dt = new Date(E); dt.setDate(E.getDate() - 7 + i);
      var s = b.querySelector('small'), ds = dt.getDate() + ' ' + MO[dt.getMonth()]; if (s) s.setAttribute('data-date', ds); b.setAttribute('data-date', ds);
      b.setAttribute('role', 'menuitemradio');
    });
    function cur() { return days.querySelector('button.on') || btns[0]; }
    function draw() {
      var b = cur(), i = btns.indexOf(b), s = b.querySelector('small');
      lab.innerHTML = '';
      lab.appendChild(el('span', {class: 'hw-dn', text: s ? s.textContent : ''}));
      lab.appendChild(el('span', {class: 'hw-dd', text: s ? s.getAttribute('data-date') : ''}));
      prev.disabled = i <= 0; next.disabled = i >= btns.length - 1;
      btns.forEach(function (x) { x.setAttribute('aria-checked', x === b ? 'true' : 'false'); });
      var r = rite && rite.querySelector('button.on span');
      chip.querySelector('.tm-l').textContent = r ? r.textContent : 'Traditional';
    }
    function open(o) { pop.hidden = !o; lab.setAttribute('aria-expanded', o ? 'true' : 'false'); }
    lab.addEventListener('click', function () { open(pop.hidden); });
    days.addEventListener('click', function () { open(false); });
    prev.addEventListener('click', function () { var i = btns.indexOf(cur()); if (i > 0) btns[i - 1].click(); });
    next.addEventListener('click', function () { var i = btns.indexOf(cur()); if (i < btns.length - 1) btns[i + 1].click(); });
    d.addEventListener('click', function (e) { if (!pop.hidden && !pop.contains(e.target) && !lab.contains(e.target)) open(false); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !pop.hidden) { open(false); lab.focus(); } });
    new MutationObserver(draw).observe(days, {attributes: true, subtree: true, attributeFilter: ['class']});
    if (rite) new MutationObserver(draw).observe(rite, {attributes: true, subtree: true, attributeFilter: ['class', 'hidden']});
    draw();

    // Settings, as rows
    var b59 = rite && rite.querySelector('[data-r="1959"]');
    var chk59 = el('input', {type: 'checkbox'});
    function sync59() { chk59.checked = !!(b59 && !b59.hidden); }
    chk59.addEventListener('change', function () { if (show59 && b59 && (!b59.hidden) !== chk59.checked) show59.click(); sync59(); });
    if (b59) new MutationObserver(sync59).observe(b59, {attributes: true, attributeFilter: ['hidden']});
    sync59();
    if (show59) show59.hidden = true;
    var segLang = d.querySelector('.seg[data-lang]');
    var pm = d.querySelector('#hwbar .pmenu');
    var edit = d.getElementById('chkEdit');
    var oldSecs = Array.prototype.slice.call(sheet.querySelectorAll('.sh-sec'));
    var kept = el('div', {hidden: ''});
    var body = el('div', {class: 'tm-body'}, [
      group('Holy Week', [
        flat('Rite', [rite], 'The Holy Week of the Missale O.P. (1939). The reform of 1955 can be shown beside it, for reference.'),
        sw('Show the 1959 reform', 'For reference: the restored Holy Week', chk59)]),
      group('Reading', [
        segLang ? flat('Translation', [segLang]) : null,
        flat('Order of Mass', [d.getElementById('selOrdo')], 'Propers only, or the whole rite with the priest’s part.')]),
      group('Chants', [
        row('Kyriale', function () { return selText('selOrd').replace(/\s*\(.*\)$/, ''); }, [field('selOrd'), d.getElementById('kypField')])]),
      pm ? group('Print & share', [el('div', {class: 'row row-flat'}, [pm, el('a', {href: 'booklet.html', class: 'sh-link', text: 'Make booklets ›'})])]) : null,
      edit ? group('Advanced', [sw('Edit the chants', 'The GABC of each chant, to correct it', edit)]) : null
    ].filter(Boolean));
    oldSecs.forEach(function (x) { Array.prototype.slice.call(x.querySelectorAll('select, input, .field')).forEach(function (c) { if (!body.contains(c)) kept.appendChild(c); }); x.remove(); });
    var head = sheet.querySelector('.sheet-head');
    head.parentNode.insertBefore(body, head.nextSibling);
    sheet.insertBefore(kept, body.nextSibling);
    var hwbar = d.getElementById('hwbar'); if (hwbar && !hwbar.querySelector('button:not([hidden]), select')) hwbar.hidden = true;
    refresh();
  }

  // ================================================================ the Office
  function office() {
    var sheet = settingsSheet(), bar = d.querySelector('.daybar');
    if (!sheet || !bar) return;
    d.body.classList.add('pg-office');
    var chant = d.getElementById('chant'), priest = d.getElementById('priest'), riteSel = d.getElementById('rite');
    function chipText() { var r = riteSel && riteSel.value === '1909' ? '1909' : '1954'; return 'Office ' + r + (chant && chant.checked ? ' · Chant' : ''); }
    var chip = chipFor(bar, chipText());
    [chant, riteSel].forEach(function (x) { if (x) x.addEventListener('change', function () { chip.querySelector('.tm-l').textContent = chipText(); }); });
    // office.js sets the rite (from the last visit) after this runs: read it again once it has
    [0, 300, 1200].forEach(function (t) { setTimeout(function () { chip.querySelector('.tm-l').textContent = chipText(); }, t); });
    shortOnPhone(d.getElementById('dayMeta'));
    // the language switch, put by ui.js above the Hours, goes into Settings
    var segLang = d.querySelector('.seg[data-lang]'), pbar = segLang && segLang.closest('.pagebar');
    var date = d.getElementById('date'), cal = d.getElementById('cal');
    var oldSecs = Array.prototype.slice.call(sheet.querySelectorAll('.sh-sec'));
    var body = el('div', {class: 'tm-body'}, [
      group('This day', [
        row('Day', function () { var t = d.getElementById('dayMeta'); return t ? t.textContent : ''; }, [cal, date])]),
      group('Office', [
        flat('Breviary', [riteSel], '1954: the Breviary and Antiphonary in force before 1955. 1909: Master Cormier’s Breviary, the old Dominican psalter (its propers are in preparation).')]),
      group('Reading', [
        segLang ? flat('Translation', [segLang]) : null,
        sw('Chant', 'The notes of the Antiphonarium O.P.', chant),
        sw('A priest or deacon presides', 'His parts are shown as his', priest)])
    ]);
    oldSecs.forEach(function (x) { x.remove(); });
    if (pbar) pbar.remove();
    var head = sheet.querySelector('.sheet-head');
    head.parentNode.insertBefore(body, head.nextSibling);
    if (riteSel) { riteSel.options[0].text = '1954 — before the reform of 1955'; if (riteSel.options[1]) riteSel.options[1].text = '1909 — Breviary of Master Cormier'; }
    // choosing a day in the calendar closes Settings (ui.js does the same for the date field)
    refresh();
  }

  // ================================================================ the Library: the contents fold on a phone
  function library() {
    d.body.classList.add('pg-lib');
    var t = d.querySelector('details.lib-toc');
    if (t && window.matchMedia('(min-width: 1000px)').matches) t.open = true;
    // the row of the Library's pages: this page's name in view (on a phone the row scrolls)
    var nav = d.querySelector('.lib-nav'), on = nav && nav.querySelector('a[aria-current="page"]');
    if (on && nav.scrollWidth > nav.clientWidth) nav.scrollLeft = Math.max(0, on.offsetLeft - nav.offsetLeft - 24);
  }

  function start() {
    if (path === 'holyweek.html') holyWeek();
    else if (path === 'office.html') office();
    else if (['rubrics.html', 'prayers.html', 'processions.html', 'about.html'].indexOf(path) >= 0) library();
  }
  // after ui.js has put in the language switch and wired the sheet (both on DOMContentLoaded)
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', start); else start();
})();
