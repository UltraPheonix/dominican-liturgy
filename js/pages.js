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
  // a section of Settings as one card of plain rows (Joe, 17 Dec 2026: the options menus "really don't make sense"; shell.css .grp-plain)
  function plain(title, kids) { return el('section', {class: 'grp grp-plain'}, [el('h3', {text: title}), el('div', {class: 'gp-card'}, kids.filter(Boolean))]); }
  // a choice between two plain words, bound to one of the page's own checkboxes (its listeners stay on it):
  // off = the first word, on = the second (Joe, 17 Dec 2026: "do not have random abstractions")
  function pair(label, input, off, on) {
    if (!input) return null;
    var old = input.closest('label'); if (old) old.hidden = true;
    var seg = el('div', {class: 'seg seg-two seg-pair', role: 'radiogroup', 'aria-label': label});
    [[0, off], [1, on]].forEach(function (x) { seg.appendChild(el('button', {type: 'button', role: 'radio', 'data-v': String(x[0]), text: x[1]})); });
    function sync() { seg.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-checked', (b.getAttribute('data-v') === '1') === input.checked ? 'true' : 'false'); }); }
    seg.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; var want = b.getAttribute('data-v') === '1';
      if (input.checked !== want) { input.checked = want; input.dispatchEvent(new Event('change', {bubbles: true})); } sync(); });
    input.addEventListener('change', sync); [0, 300, 1200].forEach(function (t) { setTimeout(sync, t); });
    var r = el('div', {class: 'row row-flat row-pair'}, [el('div', {class: 'rl', text: label}), seg]);
    r.appendChild(input); input.hidden = true;
    return r;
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


  // Settings as one sentence, as on the Mass page (Joseph, 3 Dec 2026, 13:43): each word a native picker, as wide as its word
  var meas = null;
  function fit(sel) {
    if (!meas) { meas = el('span', {class: 'sent-meas', 'aria-hidden': 'true'}); d.body.appendChild(meas); }
    var o = sel.options[sel.selectedIndex]; meas.textContent = o ? o.text : '';
    var w = meas.getBoundingClientRect().width; if (w) sel.style.width = Math.ceil(w + 6) + 'px';
  }
  function sentPick(label, opts, onPick) {
    var s = el('select', {class: 'sent-sel', 'aria-label': label});
    opts.forEach(function (o) { s.appendChild(el('option', {value: o[0], text: o[1]})); });
    s.addEventListener('change', function () { onPick(s.value); fit(s); });
    return s;
  }
  function pushBtn(seg, v) { var b = seg && seg.querySelector('[data-v="' + v + '"]'); if (b) b.click(); }
  function segVal(seg, dflt) { var b = seg && seg.querySelector('[aria-checked="true"]'); return b ? (b.getAttribute('data-v') || '') : dflt; }
  // Readings in English (beta), shared with the Mass page (localStorage readEn; js/app.js ProprOP.setReadEn)
  function readEnSw() {
    var i = el('input', {type: 'checkbox'});
    try { i.checked = localStorage.getItem('readEn') === '1'; } catch (e) {}
    i.addEventListener('change', function () { if (window.ProprOP && ProprOP.setReadEn) ProprOP.setReadEn(i.checked); else { try { localStorage.setItem('readEn', i.checked ? '1' : '0'); } catch (e) {} } });
    return sw('Readings in English (beta)', 'Sing the lessons, Epistles, Gospels and the Passion in English, on the Dominican tones (for practice)', i);
  }
  // Night, in Settings on every page (the moon button is gone from the header: Design v2)
  function nightSw() {
    var i = el('input', {type: 'checkbox'}); i.checked = d.documentElement.getAttribute('data-theme') === 'dark';
    i.addEventListener('change', function () { var t = d.getElementById('themeBtn'); if (t) t.click(); else { d.documentElement.setAttribute('data-theme', i.checked ? 'dark' : ''); try { localStorage.setItem('theme', i.checked ? 'dark' : ''); } catch (e) {} } });
    return sw('Night', 'Light text on dark', i);
  }
  // ---- "I am" and "This Mass is", as on the Mass page (Joseph, 3 Dec 2026: the same design everywhere). The choice is
  // shared with the Mass page (localStorage 'role', 'mform'): the role decides what you see, the form which Mass it is.
  var ROLES = [['priest', 'Priest', 'The whole Mass with its rubrics'], ['choir', 'Choir', 'The sung propers, in order'],
    ['pews', 'In the pews', 'Sing the Ordinary and responses; read the rest'], ['friar', 'Friar', 'The Mass with the friars’ rubrics']];
  var FORMS = [['low', 'Low'], ['sung', 'Sung'], ['solemn', 'Solemn'], ['conv', 'Conventual']];
  function load(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  function store(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  // o: {getForm(), setForm(v), setFriars(on), setLang(v), onChange()}
  function rolePanel(o) {
    var roleSeg = el('div', {class: 'sh-roles', role: 'radiogroup', 'aria-label': 'I am'});
    ROLES.forEach(function (r) { roleSeg.appendChild(el('button', {type: 'button', role: 'radio', 'data-v': r[0], title: r[2], text: r[0] === 'pews' ? 'Pews' : r[1]})); });
    var formSeg = el('div', {class: 'seg', role: 'radiogroup', 'aria-label': 'This Mass is'});
    FORMS.forEach(function (f) { formSeg.appendChild(el('button', {type: 'button', role: 'radio', 'data-v': f[0], text: f[1]})); });
    function mform() { var f = load('mform'); return /^(low|sung|solemn|conv)$/.test(f) ? f : ''; }
    function defForm(r) { return mform() || (r === 'priest' ? 'low' : r === 'friar' ? 'conv' : 'sung'); }
    function sync() {
      var r = load('role'), f = r === 'choir' ? defForm('choir') : o.getForm();
      roleSeg.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-checked', b.getAttribute('data-v') === r ? 'true' : 'false'); });
      formSeg.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-checked', b.getAttribute('data-v') === f ? 'true' : 'false'); });
      if (o.onChange) o.onChange();
    }
    function apply(r, fresh) {
      o.setForm(r === 'choir' ? '' : defForm(r));
      if (o.setFriars) o.setFriars(r === 'friar');
      if (fresh && r === 'pews' && o.setLang) o.setLang('both');
      if (r === 'pews' && window.ProprOP && ProprOP.redraw) ProprOP.redraw();
      setTimeout(sync, 50);
    }
    roleSeg.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; store('role', b.getAttribute('data-v')); apply(b.getAttribute('data-v'), true); });
    formSeg.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; store('mform', b.getAttribute('data-v')); if (load('role') !== 'choir') o.setForm(b.getAttribute('data-v')); setTimeout(sync, 50); });
    function label() {
      var r = load('role'), rn = r === 'pews' ? 'Pews' : (ROLES.filter(function (x) { return x[0] === r; })[0] || [])[1];
      var f = o.getForm(), fn = (FORMS.filter(function (x) { return x[0] === f; })[0] || [])[1];
      return (r === 'choir' || !f ? [rn || 'Choir'] : [rn, fn === 'Conventual' ? 'Conv.' : fn]).filter(Boolean).join(' · ');
    }
    // on opening the page: the reader's last choice, unless the address names a form
    function init() { var r0 = load('role'); if (r0 && r0 !== 'choir' && !/[#&]ordo=/.test(location.hash) && !o.getForm()) apply(r0, false); else if (r0 === 'friar' && o.setFriars) o.setFriars(true); sync(); }
    return {roles: roleSeg, forms: formSeg, sync: sync, label: label, init: init};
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
    var chip = chipFor(bar, 'Traditional'), hwLabel = null;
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
      var r = rite && rite.querySelector('button.on span'), r59 = r && /1959|1955|Restored|Reform/i.test(r.textContent);
      chip.querySelector('.tm-l').textContent = [hwLabel ? hwLabel() : '', r59 ? r.textContent : ''].filter(Boolean).join(' · ') || (r ? r.textContent : 'Traditional');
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
    // the rite, as two buttons like the Calendar: choosing 1959 first makes it available (the page's "Show 1959")
    var riteSeg = el('div', {class: 'seg seg-two', id: 'segRite', role: 'radiogroup', 'aria-label': 'Holy Week rite'});
    [['1939', 'Traditional', 'Missale O.P. 1939'], ['1959', '1959 reform', 'For reference']].forEach(function (x) {
      riteSeg.appendChild(el('button', {type: 'button', role: 'radio', 'data-v': x[0]}, [el('b', {text: x[1]}), el('small', {text: x[2]})]));
    });
    function syncRite() { var on = rite && rite.querySelector('button.on'), v = on ? on.getAttribute('data-r') : '1939'; riteSeg.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-checked', b.getAttribute('data-v') === v ? 'true' : 'false'); }); }
    riteSeg.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b || !rite) return;
      var v = b.getAttribute('data-v'), t = rite.querySelector('[data-r="' + v + '"]');
      if (v === '1959' && t && t.hidden && show59) show59.click();
      t = rite.querySelector('[data-r="' + v + '"]'); if (t) t.click();
      setTimeout(syncRite, 50);
    });
    if (rite) new MutationObserver(syncRite).observe(rite, {attributes: true, subtree: true, attributeFilter: ['class']});
    syncRite();
    var keepRite = el('div', {hidden: ''}); if (rite) keepRite.appendChild(rite);
    var ordoSel = d.getElementById('selOrdo');
    var RP = rolePanel({
      getForm: function () { return ordoSel ? ordoSel.value : ''; },
      setForm: function (v) { if (ordoSel && ordoSel.value !== v) { ordoSel.value = v; ordoSel.dispatchEvent(new Event('change')); } },
      setFriars: function (on) { if (window.ProprOP && ProprOP.setFriars) ProprOP.setFriars(on); },
      setLang: function (v) { var b = segLang && segLang.querySelector('[data-v="' + v + '"]'); if (b && b.getAttribute('aria-checked') !== 'true') b.click(); },
      onChange: function () { draw(); refresh(); }
    });
    hwLabel = RP.label;
    // Settings as plain rows, as on the Mass page (Joe, 17 Dec 2026), in place of the sentence of pickers
    if (segLang) { segLang.hidden = false; segLang.removeAttribute('hidden'); }
    var hwSent = plain('', [flat('I am', [RP.roles]), flat('Mass', [RP.forms]), segLang ? flat('Language', [segLang]) : null,
      flat('Rite', [riteSeg], 'The rite of the Missale O.P. (1939); the reform of 1955 (1959 books) for reference only.')]);
    function syncHwSent() { syncRite(); if (RP.sync) RP.sync(); }
    var body = el('div', {class: 'tm-body'}, [
      hwSent,
      group('More', [
        row('Chants', function () { return [selText('selOrd').replace(/\s*\(.*\)$/, ''), load('readEn') === '1' ? 'Readings in English' : ''].filter(Boolean).join(' · '); }, [field('selOrd'), d.getElementById('kypField'), readEnSw()]),
        pm ? row('Print and booklets', function () { return ''; }, [pm, el('a', {href: 'booklet.html', class: 'sh-link', text: 'Make booklets ›'})]) : null,
        edit ? row('Display', function () { return ''; }, [sw('Edit the chants', 'The GABC of each chant, to correct it', edit)]) : null].filter(Boolean))
    ].filter(Boolean));
    ['click', 'change'].forEach(function (ev) { sheet.addEventListener(ev, function () { setTimeout(syncHwSent, 120); }); });
    if (chip) chip.addEventListener('click', function () { setTimeout(syncHwSent, 60); });
    setTimeout(syncHwSent, 700);
    var keepOrdo = el('div', {hidden: ''}); if (ordoSel) keepOrdo.appendChild(field('selOrdo')); body.appendChild(keepOrdo); body.appendChild(keepRite);
    oldSecs.forEach(function (x) { Array.prototype.slice.call(x.querySelectorAll('select, input, .field')).forEach(function (c) { if (!body.contains(c)) kept.appendChild(c); }); x.remove(); });
    var head = sheet.querySelector('.sheet-head');
    head.parentNode.insertBefore(body, head.nextSibling);
    sheet.insertBefore(kept, body.nextSibling);
    var hwbar = d.getElementById('hwbar'); if (hwbar && !hwbar.querySelector('button:not([hidden]), select')) hwbar.hidden = true;
    if (ordoSel) ordoSel.addEventListener('change', function () { setTimeout(RP.sync, 30); });
    setTimeout(RP.init, 600);
    refresh();
  }

  // ================================================================ the Office
  function office() {
    var sheet = settingsSheet(), bar = d.querySelector('.daybar');
    if (!sheet || !bar) return;
    d.body.classList.add('pg-office');
    var chant = d.getElementById('chant'), priest = d.getElementById('priest'), riteSel = d.getElementById('rite'), alone = d.getElementById('alone');
    // (the Breviary of the last visit from the first frame, before office.js sets the list: the label no longer changes from
    //  1954 to 1909 as the page comes in, 11 Dec 2026)
    var riteSet = false; if (riteSel) riteSel.addEventListener('change', function () { riteSet = true; });
    function chipText() {
      var r = riteSel ? riteSel.value : '1954', lo = (/&o=(\w+)/.exec(location.hash) || [])[1];
      if (!riteSet && r === '1954') { try { r = lo || localStorage.getItem('officeRite') || r; } catch (e) {} }
      if (/^dead/.test(r)) return 'Of the Dead' + (window.innerWidth >= 600 && chant && chant.checked ? ' · Chant' : '');
      if (/^bmv/.test(r)) return 'Little Office' + (window.innerWidth >= 600 && chant && chant.checked ? ' · Chant' : '');      // (of Our Lady: 25 Dec 2026)
      return (window.innerWidth < 600 ? '' : 'Office ') + (/^(1909|1962)$/.test(r) ? r : '1954') + (chant && chant.checked ? ' · Chant' : ''); }   // (on a phone the word was cut short; the page says Office already)
    var chip = chipFor(bar, chipText());
    [chant, riteSel].forEach(function (x) { if (x) x.addEventListener('change', function () { chip.querySelector('.tm-l').textContent = chipText(); }); });
    // office.js sets the rite (from the last visit) after this runs: read it again once it has
    [0, 300, 1200].forEach(function (t) { setTimeout(function () { chip.querySelector('.tm-l').textContent = chipText(); }, t); });
    window.addEventListener('hashchange', function () { riteSet = false; setTimeout(function () { chip.querySelector('.tm-l').textContent = chipText(); }, 60); });
    shortOnPhone(d.getElementById('dayMeta'));
    // the language switch, put by ui.js above the Hours, goes into Settings
    var segLang = d.querySelector('.seg[data-lang]'), pbar = segLang && segLang.closest('.pagebar');
    var date = d.getElementById('date'), cal = d.getElementById('cal');
    var oldSecs = Array.prototype.slice.call(sheet.querySelectorAll('.sh-sec'));
    var brevSeg = el('div', {class: 'seg seg-two', id: 'segBrev', role: 'radiogroup', 'aria-label': 'Office'});
    [['1909', '1909', 'Master Cormier'], ['1954', '1954', 'Before the 1955 reform'], ['1962', '1962', 'The rubrics of 1960'], ['bmv', 'Little Office', 'Of Our Lady'], ['dead', 'Of the Dead', 'For any day']].forEach(function (x) {
      brevSeg.appendChild(el('button', {type: 'button', role: 'radio', 'data-v': x[0], text: x[1]}));
    });
    // the Little Office of Our Lady stands in both Breviaries: which text
    var bmvSeg = el('div', {class: 'seg seg-two', id: 'segBmv', role: 'radiogroup', 'aria-label': 'Text of the Little Office'}), bmvRow = null;
    [['bmv', '1924'], ['bmv09', '1909']].forEach(function (x) { bmvSeg.appendChild(el('button', {type: 'button', role: 'radio', 'data-v': x[0], text: x[1]})); });
    // so has the Office of the Dead (25 Dec 2026)
    var deadSeg = el('div', {class: 'seg seg-two', id: 'segDead', role: 'radiogroup', 'aria-label': 'Text of the Office of the Dead'}), deadRow = null;
    [['dead', '1924'], ['dead09', '1909']].forEach(function (x) { deadSeg.appendChild(el('button', {type: 'button', role: 'radio', 'data-v': x[0], text: x[1]})); });
    function syncBrev() {
      var v = riteSel ? riteSel.value : '1954', lo = /^bmv/.test(v), de = /^dead/.test(v);
      brevSeg.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-checked', b.getAttribute('data-v') === (lo ? 'bmv' : de ? 'dead' : v) ? 'true' : 'false'); });
      deadSeg.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-checked', b.getAttribute('data-v') === v ? 'true' : 'false'); }); if (deadRow) deadRow.style.display = de ? '' : 'none';
      bmvSeg.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-checked', b.getAttribute('data-v') === v ? 'true' : 'false'); });
      if (bmvRow) bmvRow.style.display = lo ? '' : 'none';
    }
    [brevSeg, bmvSeg, deadSeg].forEach(function (sg) { sg.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b || !riteSel) return; var v = b.getAttribute('data-v'); if (riteSel.value !== v) { riteSel.value = v; riteSel.dispatchEvent(new Event('change')); } setTimeout(syncOSent, 30); }); });
    if (riteSel) riteSel.addEventListener('change', syncBrev);
    [0, 300, 1200].forEach(function (t) { setTimeout(syncBrev, t); });
    var keepBrev = el('div', {hidden: ''}); if (riteSel) keepBrev.appendChild(field('rite'));
    // Settings as plain rows (Joe, 17 Dec 2026: the options menus "really don't make sense, especially for the office and
    // the with or without"; simplify them "while still retaining all of the functionality"): the Breviary and the
    // language as buttons, the chant and the rest as switches, each with one line on what it does. The switches are the
    // page's own checkboxes (js/office.js listens on them), so every choice of the Office is here again: the hymn and
    // psalms in notes, the next Hour and the full rubrics had been left out of the sentence.
        if (segLang) { segLang.hidden = false; segLang.removeAttribute('hidden'); }
    var rdNote = d.getElementById('rdEnNote');
    if (rdNote) { rdNote.hidden = true; }
    // one choice for the language (Joseph, 17 Dec 2026: the Latin and English views "get confusing quick, with Latin and English and
    // English psalms options"): four plain lines instead of two switches that worked on each other. The page's own language
    // buttons and the checkbox "Readings and psalms in English" stay behind them.
    var rdBox = d.getElementById('rdEn'), lang4 = el('div', {class: 'lang4', role: 'radiogroup', 'aria-label': 'Language'});
    [['tap', 'Latin only', 'Tap a line to see its English'], ['read', 'Latin, with psalms and readings in English', 'Antiphons, hymns and prayers stay in Latin'],
     ['both', 'Latin on top', 'The English under each line'], ['first', 'English on top', 'The Latin under each line'], ['en', 'English only', 'Everything in English']].forEach(function (x) {
      var b = el('button', {type: 'button', role: 'radio', 'data-v': x[0], 'aria-checked': 'false'}), t = el('span', {class: 'l4-t'}), n = el('span', {class: 'l4-n'});
      t.textContent = x[1]; n.textContent = x[2]; b.appendChild(t); b.appendChild(n); lang4.appendChild(b);
      b.addEventListener('click', function () {
        var want = x[0] === 'read';
        if (rdBox && rdBox.checked !== want && (want || x[0] === 'tap')) { rdBox.checked = want; rdBox.dispatchEvent(new Event('change')); }
        var sb = segLang && segLang.querySelector('[data-v="' + (want ? 'tap' : x[0]) + '"]');
        if (sb) sb.click(); else if (window.OPLang) OPLang.set(want ? 'tap' : x[0]);
        setTimeout(syncOSent, 30);
      });
    });
    var keepLang = el('div', {hidden: ''}); if (segLang) keepLang.appendChild(segLang); if (rdBox) keepLang.appendChild(rdBox.closest('label') || rdBox);
    var chantRow = pair('Chant', chant, 'Off', 'On');
    var hyRow = pair('Hymn in notes', d.getElementById('allHy'), 'First verse', 'Every verse');
    var psRow = pair('Psalms in notes', d.getElementById('allPs'), 'First verse', 'Every verse');
    var prRow = pair('Priest or deacon', priest, 'Not present', 'Presiding');
    var alRow = pair('Prayed', alone, 'In choir', 'Alone');
    var nxRow = pair('Ending of the Hour', d.getElementById('nextHr'), 'Said', 'Left out');
    var ptRow = pair('Martyrology', d.getElementById('pretL'), 'After Prime', 'After Lauds');   // (with the Pretiosa: Joseph, 10 Dec 2026)
    // the rubrics, basic or full (office.html #oRub; Joseph, 17 Dec 2026), as plain buttons
    var oRub = d.getElementById('oRub'), oRubNote = d.getElementById('oRubNote');
    if (oRub) { oRub.classList.add('seg-two'); oRub.classList.remove('seg-sm'); }
    if (oRubNote) oRubNote.hidden = true;
    var frRow = oRub ? flat('Rubrics', [oRub]) : null;
    function syncOSent() {
      var r09 = riteSel && riteSel.value === '1909', lang = segVal(segLang, 'tap'), ch = !!(chant && chant.checked);
      var now = lang === 'tap' && rdBox && rdBox.checked ? 'read' : lang;
      Array.prototype.forEach.call(lang4.children, function (b) { b.setAttribute('aria-checked', b.getAttribute('data-v') === now ? 'true' : 'false'); });
      [hyRow, psRow].forEach(function (x) { if (x) x.style.display = ch ? '' : 'none'; });
      [nxRow, ptRow].forEach(function (x) { if (x) x.style.display = riteSel && /^bmv/.test(riteSel.value) ? 'none' : ''; });      // (the Little Office has neither)
      syncBrev();
    }
    var body = el('div', {class: 'tm-body'}, [
      el('section', {class: 'grp grp-plain grp-one'}, [el('div', {class: 'gp-card'}, [
        flat('Office', [brevSeg]), bmvRow = flat('Text', [bmvSeg]), deadRow = flat('Text', [deadSeg]),
        segLang ? flat('Language', [lang4, keepLang]) : null,
        chantRow, hyRow, psRow, prRow, alRow, nxRow, ptRow, frRow].filter(Boolean))]),
      group('', [
        row('Day', function () { var t = d.getElementById('dayMeta'); return t ? t.textContent : ''; }, [cal, date])])
    ].filter(Boolean));
    ['click', 'change'].forEach(function (ev) { sheet.addEventListener(ev, function () { setTimeout(syncOSent, 120); }); });
    bar.addEventListener('click', function () { setTimeout(syncOSent, 60); });
    [0, 300, 1200].forEach(function (t) { setTimeout(syncOSent, t); });
    body.appendChild(keepBrev);
    oldSecs.forEach(function (x) { x.remove(); });
    if (pbar) pbar.remove();
    var head = sheet.querySelector('.sheet-head');
    head.parentNode.insertBefore(body, head.nextSibling);
    syncBrev();
    if (riteSel) { riteSel.options[0].text = '1954 — before the reform of 1955'; if (riteSel.options[1]) riteSel.options[1].text = '1909 — Breviary of Master Cormier'; }
    // choosing a day in the calendar closes Settings (ui.js does the same for the date field)
    refresh();
  }

  // ================================================================ the Library: the contents fold on a phone
  function library() {
    d.body.classList.add('pg-lib');
    var t = d.querySelector('details.lib-toc:not(.pr-all):not(.pr-about)');
    // opened at once at load (no folding motion: the page would be seen to grow just after it appears); the class is
    // taken off two frames later, so a reader's own taps still fold smoothly (shell.css, speed-qol G)
    if (t && window.matchMedia('(min-width: 1000px)').matches) { t.classList.add('fold-now'); t.open = true;
      requestAnimationFrame(function () { requestAnimationFrame(function () { t.classList.remove('fold-now'); }); }); }
    // the row of the Library's pages: this page's name in view (on a phone the row scrolls)
    var nav = d.querySelector('.lib-nav'), on = nav && nav.querySelector('a[aria-current="page"]');
    if (on && nav.scrollWidth > nav.clientWidth) nav.scrollLeft = Math.max(0, on.offsetLeft - nav.offsetLeft - 24);
  }

  function start() {
    if (path === 'holyweek.html') holyWeek();
    else if (path === 'office.html') office();
    else if (['rubrics.html', 'caeremoniale.html', 'prayers.html', 'processions.html', 'about.html'].indexOf(path) >= 0) library();
  }
  // after ui.js has put in the language switch and wired the sheet (both on DOMContentLoaded)
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', start); else start();
})();
