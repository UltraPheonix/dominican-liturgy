/* The site's shell (Joseph, 3 Dec 2026, design "A+E 1"): one menu on every page (a side rail on a computer, a tab bar
   on a phone), a search box over the whole site, and on the Mass page the settings split into "Settings" (my place, I am,
   show) and "This Mass" (the day, the form of Mass, the Kyriale, the rubrics' options). Moves the page's own controls; it
   adds no logic of its own to the Mass, so app.js keeps working on the same elements. */
(function () {
  'use strict';
  var d = document, path = (location.pathname.split('/').pop() || 'index.html');
  function el(tag, attrs, kids) {
    var e = d.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { if (k === 'text') e.textContent = attrs[k]; else e.setAttribute(k, attrs[k]); });
    (kids || []).forEach(function (c) { if (c) e.appendChild(typeof c === 'string' ? d.createTextNode(c) : c); });
    return e;
  }
  var LIB = ['rubrics.html', 'prayers.html', 'processions.html', 'about.html'];
  var TABS = [['index.html', 'Mass', './'], ['office.html', 'Office', 'office.html'], ['holyweek.html', 'Holy Week', 'holyweek.html'],
    ['booklet.html', 'Booklets', 'booklet.html'], ['rubrics.html', 'Library', 'rubrics.html']];
  function current(file) { return file === path || (path === '' && file === 'index.html') || (file === 'rubrics.html' && LIB.indexOf(path) >= 0); }

  // ---- the menu
  // the menu itself is drawn by js/ui.js (its NAV list)
  if (d.querySelector('.top .nav')) d.body.classList.add('shell');
  // the Library's own pages, under the menu
  if (LIB.indexOf(path) >= 0) {
    var inner = d.querySelector('.content .inner') || d.querySelector('main') || d.body;
    var sub = el('nav', {class: 'lib-nav hide-print', 'aria-label': 'Library'});
    [['rubrics.html', 'Rubrics of the Missal'], ['rubrics.html#caer', 'Cæremoniale 1869'], ['processions.html', 'Processionarium'],
     ['prayers.html', 'Prayers of the priest'], ['about.html', 'About &amp; sources']].forEach(function (t) {
      var a = el('a', {href: t[0]}); a.innerHTML = t[1];
      if (t[0] === path) a.setAttribute('aria-current', 'page');
      sub.appendChild(a);
    });
    inner.insertBefore(sub, inner.firstChild);
  }

  // ---- search
  var tools = d.querySelector('.top .top-tools');
  var sbtn = el('button', {type: 'button', class: 'srch-btn', 'aria-label': 'Search', title: 'Search (Ctrl K)'});
  sbtn.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><span class="srch-l">Search</span><kbd>⌘K</kbd>';
  if (tools) tools.insertBefore(sbtn, tools.firstChild);
  var dlg = el('div', {class: 'srch hide-print', role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Search', hidden: ''});
  var inp = el('input', {type: 'text', enterkeyhint: 'search', placeholder: 'A day, a feast, a chant, a rubric…', 'aria-label': 'Search the site', autocomplete: 'off', spellcheck: 'false'});
  var res = el('div', {class: 'srch-res', role: 'listbox'});
  var box = el('div', {class: 'srch-box'}, [el('div', {class: 'srch-in'}, [inp, el('button', {type: 'button', class: 'srch-x', 'aria-label': 'Close search', text: '×'})]), res]);
  dlg.appendChild(box);
  d.body.appendChild(dlg);
  var loaded = null;
  function loadIndex() {
    if (loaded) return loaded;
    loaded = new Promise(function (ok) {
      if (window.SEARCH) return ok(window.SEARCH);
      var s = el('script', {src: 'data/search.js'}); s.onload = function () { ok(window.SEARCH || []); }; s.onerror = function () { ok([]); };
      d.head.appendChild(s);
    });
    return loaded;
  }
  function norm(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/æ/g, 'ae').replace(/œ/g, 'oe').replace(/j/g, 'i'); }
  var MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];
  function dateHit(q) {   // "3 dec", "dec 3", "2027-02-02"
    var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(q.trim()), dt = null;
    if (m) dt = m[0];
    else {
      var a = /^(\d{1,2})\s+([a-z]{3})[a-z]*\.?(?:\s+(\d{4}))?$/.exec(q.trim()) || null, b = /^([a-z]{3})[a-z]*\.?\s+(\d{1,2})(?:,?\s+(\d{4}))?$/.exec(q.trim());
      var day, mon, yr;
      if (a) { day = +a[1]; mon = MONTHS.indexOf(a[2]); yr = a[3]; } else if (b) { day = +b[2]; mon = MONTHS.indexOf(b[1]); yr = b[3]; }
      if (mon >= 0 && day) { var y = yr ? +yr : new Date().getFullYear(); dt = y + '-' + String(mon + 1).padStart(2, '0') + '-' + String(day).padStart(2, '0'); }
    }
    return dt ? ['Day', 'The Mass of ' + dt, 'Go to that day', 'index.html#&d=' + dt] : null;
  }
  function search(q) {
    return loadIndex().then(function (ix) {
      var n = norm(q).trim(); if (!n) return [];
      var toks = n.split(/\s+/), out = [];
      ix.forEach(function (r) {
        var t = norm(r[1]), s = norm(r[2]), k = norm(r[0]), all = t + ' ' + s + ' ' + k;
        if (!toks.every(function (w) { return all.indexOf(w) >= 0; })) return;
        var score = (t.indexOf(n) === 0 ? 0 : t.indexOf(n) >= 0 ? 1 : toks.every(function (w) { return t.indexOf(w) >= 0; }) ? 2 : 3) * 10 + Math.min(9, t.length / 20 | 0);
        out.push([score, r]);
      });
      out.sort(function (a, b) { return a[0] - b[0]; });
      var hits = out.slice(0, 40).map(function (x) { return x[1]; }), dh = dateHit(n);
      if (dh) hits.unshift(dh);
      return hits;
    });
  }
  var seq = 0, sel = 0;
  function render(hits) {
    res.innerHTML = ''; sel = 0;
    if (!hits.length) { res.appendChild(el('p', {class: 'srch-none', text: inp.value.trim() ? 'Nothing found.' : 'Try “candlemas”, “kyrie iv”, “3 dec”, “gloria”, “prostration”.'})); return; }
    var last = '';
    hits.forEach(function (r, i) {
      if (r[0] !== last) { res.appendChild(el('div', {class: 'srch-k', text: r[0]})); last = r[0]; }
      var a = el('a', {href: r[3], class: 'srch-r', role: 'option', id: 'srch-' + i}, [el('b', {text: r[1]}), r[2] ? el('span', {text: r[2]}) : null]);
      a.addEventListener('click', close);
      res.appendChild(a);
    });
    mark();
  }
  function mark() { var rs = res.querySelectorAll('.srch-r'); rs.forEach(function (a, i) { a.classList.toggle('on', i === sel); }); if (rs[sel]) rs[sel].scrollIntoView({block: 'nearest'}); }
  inp.addEventListener('input', function () { var my = ++seq; search(inp.value).then(function (h) { if (my === seq) render(h); }); });
  inp.addEventListener('keydown', function (e) {
    var rs = res.querySelectorAll('.srch-r');
    if (e.key === 'ArrowDown') { sel = Math.min(rs.length - 1, sel + 1); mark(); e.preventDefault(); }
    else if (e.key === 'ArrowUp') { sel = Math.max(0, sel - 1); mark(); e.preventDefault(); }
    else if (e.key === 'Enter' && rs[sel]) { rs[sel].click(); location.href = rs[sel].getAttribute('href'); }
    else if (e.key === 'Escape') close();
  });
  function open() { dlg.hidden = false; d.body.classList.add('srch-open'); render([]); loadIndex(); setTimeout(function () { inp.focus(); inp.select(); }, 30); }
  function close() { dlg.hidden = true; d.body.classList.remove('srch-open'); }
  sbtn.addEventListener('click', open);
  box.querySelector('.srch-x').addEventListener('click', close);
  dlg.addEventListener('click', function (e) { if (e.target === dlg) close(); });
  d.addEventListener('keydown', function (e) {
    if ((e.metaKey || e.ctrlKey) && (e.key === 'k' || e.key === 'K')) { e.preventDefault(); dlg.hidden ? open() : close(); }
    else if (e.key === '/' && dlg.hidden && !/INPUT|TEXTAREA|SELECT/.test((d.activeElement || {}).tagName || '')) { e.preventDefault(); open(); }
  });
  // a link from the search to a place in this same page: the hash change is enough on the Mass page (app.js reads it)
  window.addEventListener('hashchange', function () { if (!dlg.hidden) close(); });

  // ---- the Mass page: Settings and This Mass
  var sheet = d.getElementById('sheet'), mass = d.getElementById('mass');
  if (!sheet || !mass || path === 'holyweek.html' || path === 'booklet.html') return;
  function sec(title, kids, cls) { return el('section', {class: 'sh-sec' + (cls ? ' ' + cls : '')}, [el('h3', {text: title})].concat(kids)); }
  // Settings and This Mass are lists of rows (Joseph, 3 Dec 2026: "everything should be intuitive"): each row shows what is
  // chosen; tapping it opens its choices under it. A group heading names what the rows are for.
  var VALS = [];
  function row(label, value, kids, hint) {
    var v = el('span', {class: 'rv'});
    var dt = el('details', {class: 'row'}, [el('summary', {}, [el('span', {class: 'rl', text: label}), v]),
      el('div', {class: 'rb'}, (hint ? [el('p', {class: 'sh-hint', text: hint})] : []).concat(kids.filter(Boolean)))]);
    VALS.push(function () { try { v.textContent = value() || ''; } catch (e) {} });
    dt.addEventListener('toggle', function () { if (dt.open) dt.parentNode.querySelectorAll('details.row[open]').forEach(function (o) { if (o !== dt) o.open = false; }); });
    return dt;
  }
  function flat(label, kids, hint) { return el('div', {class: 'row row-flat'}, [el('div', {class: 'rl', text: label})].concat(kids.filter(Boolean)).concat(hint ? [el('p', {class: 'sh-hint', text: hint})] : [])); }
  function group(title, rows) { return el('section', {class: 'grp'}, [el('h3', {text: title})].concat(rows)); }
  function selText(id) { var x = d.getElementById(id); if (!x || x.closest('[hidden]') || !x.options || x.selectedIndex < 0) return ''; var t = x.options[x.selectedIndex].text; return /^(None|Automatic|From the date)/.test(t) ? '' : t; }
  function segText(seg) { var b = seg && seg.querySelector('[aria-checked="true"]'); return b ? b.textContent.trim() : ''; }
  var set = el('aside', {class: 'sheet hide-print', id: 'setSheet', 'aria-label': 'Settings', hidden: ''});
  var setX = el('button', {type: 'button', class: 'sheet-x', 'aria-label': 'Close', text: '×'});
  set.appendChild(el('div', {class: 'sheet-head'}, [el('span', {text: 'Settings'}), setX]));
  var segCal = d.getElementById('segCal'), calHint = d.getElementById('calHint');
  var oldCalSec = segCal && segCal.closest('.sh-sec');
  var segLang = d.getElementById('segLang'), segRub = d.getElementById('segRub');
  var ROLES = [['priest', 'Celebrant', 'The whole Order of Mass, with its rubrics'], ['choir', 'Choir', 'Only what is sung, in order'],
    ['friar', 'Friar in choir', 'The conventual Mass with the choir’s rubrics'], ['pews', 'In the pews', 'Latin and English, with when to stand and kneel']];
  var roleSeg = el('div', {class: 'sh-roles', role: 'radiogroup', 'aria-label': 'I am'});
  ROLES.forEach(function (r) { roleSeg.appendChild(el('button', {type: 'button', role: 'radio', 'data-v': r[0]}, [el('b', {text: r[1]}), el('small', {text: r[2]})])); });
  var chkStudyIn = el('input', {type: 'checkbox', id: 'chkStudy'});
  var themeIn = el('input', {type: 'checkbox', id: 'chkDark'});
  set.appendChild(group('You', [
    row('I am', function () { var r = getRole(); return (ROLES.filter(function (x) { return x[0] === r; })[0] || [0, 'Choose…'])[1]; }, [roleSeg])]));
  set.appendChild(group('Where you pray', [
    row('Calendar', function () { var b = segCal && segCal.querySelector('[aria-checked="true"] b'); return b ? 'Missal of ' + b.textContent : ''; }, [segCal, calHint]),
    row('Province, diocese, house', function () { return [selText('selProv'), selText('selDioc'), selText('selConv')].filter(Boolean).join(' · ') || 'The whole Order'; },
      ['provField', 'diocField', 'convField'].map(function (id) { return d.getElementById(id); }), 'For the local feasts, patrons, the dedication and title, and the bishop’s name.')]));
  set.appendChild(group('Reading', [
    flat('Translation', [segLang]),
    flat('Rubrics', [segRub], 'Basic: short directions in the text. Full: each one opens to the whole rubric beside the text.'),
    el('label', {class: 'row row-sw'}, [el('span', {class: 'rl', text: 'Study mode'}), el('small', {text: 'Every rubric of the Mass open in full'}), chkStudyIn]),
    el('label', {class: 'row row-sw'}, [el('span', {class: 'rl', text: 'Night'}), el('small', {text: 'Light text on dark'}), themeIn])]));
  if (oldCalSec) oldCalSec.remove();
  sheet.parentNode.insertBefore(set, sheet.nextSibling);
  themeIn.checked = d.documentElement.getAttribute('data-theme') === 'dark';
  themeIn.addEventListener('change', function () { var t = d.getElementById('themeBtn'); if (t) t.click(); else { d.documentElement.setAttribute('data-theme', themeIn.checked ? 'dark' : ''); try { localStorage.setItem('theme', themeIn.checked ? 'dark' : ''); } catch (e) {} } });
  // This Mass
  var head = sheet.querySelector('.sheet-head span'); if (head) head.textContent = 'This Mass';
  var segForm = d.getElementById('segForm'), rubopts = d.getElementById('rubopts');
  var choirNote = el('p', {class: 'sh-hint', text: 'Showing the choir’s view: the sung propers only. Choose a form to see the whole Mass.'});
  var oldSecs = Array.prototype.slice.call(sheet.querySelectorAll('.sh-sec'));
  var calBox = d.getElementById('cal'), dateRow = d.getElementById('date') && d.getElementById('date').closest('.sh-row'), dateRes = d.getElementById('dateResults');
  var votF = d.getElementById('votField'), massF = d.getElementById('selMass') && d.getElementById('selMass').closest('.field'), alts = d.getElementById('dayAlts');
  var chantF = ['selSeason', 'selOrd', 'selCredo', 'selAsp'].map(function (id) { var x = d.getElementById(id); return x && x.closest('.field'); });
  var kyp = d.getElementById('kypField');
  var pm = d.querySelector('#massbar .pmenu'); if (pm) pm.classList.add('pm-sheet');
  var edit = d.getElementById('chkEdit'); edit = edit && edit.closest('label');
  var foot = sheet.querySelector('.side-foot');
  var body = el('div', {class: 'tm-body'});
  body.appendChild(group('Form of Mass', [el('div', {class: 'row row-flat'}, [segForm, choirNote])]));
  body.appendChild(group('This day', [
    row('Day', function () { var t = d.getElementById('dayDate'); return t ? t.textContent : ''; }, [calBox, dateRow, dateRes]),
    row('Mass', function () { var h = d.querySelector('#mhead h1'); return h ? h.textContent : ''; }, [votF, massF, alts], 'The Mass of the day, or another the rubrics allow today.')]));
  body.appendChild(group('Music and options', [
    row('Chants', function () { var rl = d.querySelector('#mhead .rubric-line'), m = rl && /Missa [IVX]+/.exec(rl.textContent); return [m ? m[0] : '', selText('selCredo')].filter(Boolean).join(' · '); },
      chantF.concat([kyp])),
    row('Who is present', function () { return [selText('selComm'), selText('selPrel'), selText('selSac')].filter(Boolean).join(' · ') || 'As usual'; }, [rubopts],
      'Communion, a prelate, the Blessed Sacrament, the servers: they change the rubrics shown.')]));
  body.appendChild(group('Share', [el('div', {class: 'row row-flat'}, [pm, el('a', {href: 'booklet.html', class: 'sh-link', text: 'Make booklets for this Mass ›'})]), edit ? el('div', {class: 'row row-flat row-adv'}, [edit]) : null].filter(Boolean)));
  var ordoSel = d.getElementById('selOrdo'); if (ordoSel) { var keep = el('div', {hidden: ''}); keep.appendChild(ordoSel.closest('.field') || ordoSel); body.appendChild(keep); }
  oldSecs.forEach(function (x) { x.remove(); });
  var headEl = sheet.querySelector('.sheet-head');
  headEl.parentNode.insertBefore(body, headEl.nextSibling);
  if (foot) sheet.appendChild(foot);
  function refreshVals() { VALS.forEach(function (f) { f(); }); }
  ['change', 'click'].forEach(function (ev) { set.addEventListener(ev, function () { setTimeout(refreshVals, 60); }); sheet.addEventListener(ev, function () { setTimeout(refreshVals, 60); }); });
  // the gear opens Settings; a chip by the day opens This Mass
  var gear = d.getElementById('gear'), back = d.getElementById('sheetBack');
  function openSet() { set.hidden = false; if (back) back.hidden = false; d.body.classList.add('sheet-open'); syncRole(); refreshVals(); }
  function closeSet() { set.hidden = true; if (back && sheet.hidden) back.hidden = true; if (sheet.hidden) d.body.classList.remove('sheet-open'); }
  // the old gear (wired by ui.js) now opens "This Mass" through the chip; a new gear opens Settings
  if (gear) {
    gear.hidden = true; gear.style.display = 'none';
    var g2 = el('button', {type: 'button', class: 'gear', id: 'gearSet', title: 'Settings', 'aria-controls': 'setSheet'});
    g2.innerHTML = gear.innerHTML; g2.querySelectorAll('span').forEach(function (sp) { sp.textContent = 'Settings'; });
    gear.parentNode.insertBefore(g2, gear);
    g2.addEventListener('click', openSet);
  }
  setX.addEventListener('click', closeSet);
  if (back) back.addEventListener('click', closeSet);
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !set.hidden) closeSet(); });
  var chip = el('button', {type: 'button', class: 'tm-chip hide-print', 'aria-controls': 'sheet'}, [el('span', {class: 'tm-l', text: 'This Mass'}), ' ▾']);
  var daybar = d.querySelector('.daybar');
  if (daybar) daybar.appendChild(chip);
  chip.addEventListener('click', function () { refreshVals(); if (gear) gear.click(); });
  // Study (in Settings): every rubric of this Mass open, in full (Joseph, 3 Dec 2026)
  var chkStudy = chkStudyIn;
  function studyOn() { return d.body.classList.contains('study'); }
  function openAll() {
    if (!studyOn()) return;
    mass.querySelectorAll('details.rx').forEach(function (x) { if (!x.open && !x.dataset.dup) x.open = true; });
    // the same paragraph of the rubrics under several directions: shown once, at its first place
    setTimeout(function () {
      var seen = {};
      mass.querySelectorAll('details.rx').forEach(function (x) {
        var f = x.querySelector('.rx-full'), t = f ? f.textContent.trim() : '';
        if (!t || /^Opening/.test(t)) return;
        if (seen[t]) { x.open = false; x.dataset.dup = '1'; } else seen[t] = 1;
      });
    }, 900);
  }
  chkStudy.addEventListener('change', function () {
    var on = chkStudy.checked;
    d.body.classList.toggle('study', on);
    try { localStorage.setItem('study', on ? '1' : '0'); } catch (e) {}
    if (on) { if (segRub) click(segRub, 'full'); if (segForm && !segForm.querySelector('[aria-checked="true"]:not([data-v=""])')) click(segForm, 'low'); setTimeout(openAll, 400); }
    else mass.querySelectorAll('details.rx[open]').forEach(function (x) { x.open = false; });
  });
  try { if (localStorage.getItem('study') === '1') { chkStudy.checked = true; d.body.classList.add('study'); } } catch (e) {}
  // the chip says what is chosen: the form of Mass and the Kyriale
  function chipLabel() {
    var on = segForm && segForm.querySelector('[aria-checked="true"]');
    var f = on ? on.textContent.trim() : '';
    var rl = d.querySelector('#mhead .rubric-line'), ky = rl ? (/Missa [IVX]+/.exec(rl.textContent) || [''])[0] : '';
    var choir = !on || on.getAttribute('data-v') === '';
    choirNote.hidden = !choir;
    chip.querySelector('.tm-l').textContent = [choir ? 'Choir' : f, ky.replace('Missa ', 'Missa ')].filter(Boolean).join(' · ');
  }
  // ---- roles
  function click(seg, v) { if (!seg) return; var b = seg.querySelector('[data-v="' + v + '"]'); if (b && b.getAttribute('aria-checked') !== 'true') b.click(); }
  function getRole() { try { return localStorage.getItem('role') || ''; } catch (e) { return ''; } }
  function syncRole() { var r = getRole(); roleSeg.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-checked', b.getAttribute('data-v') === r ? 'true' : 'false'); }); }
  roleSeg.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    var r = b.getAttribute('data-v');
    try { localStorage.setItem('role', r); } catch (er) {}
    var fr = d.getElementById('chkFr');
    if (r === 'priest') { click(segForm, 'low'); click(segRub, 'full'); click(segLang, 'tap'); }
    if (r === 'choir') { click(segForm, ''); click(segLang, 'tap'); }
    if (r === 'friar') { click(segForm, 'conv'); click(segLang, 'tap'); }
    if (r === 'pews') { click(segForm, 'sung'); click(segRub, ''); click(segLang, 'both'); }
    if (fr && fr.checked !== (r === 'friar')) fr.click();
    syncRole();
  });
  function chips() { openAll(); chipLabel(); refreshVals(); }
  var pend = 0;
  new MutationObserver(function () { if (pend) return; pend = requestAnimationFrame(function () { pend = 0; chips(); }); }).observe(mass, {childList: true, subtree: false});
  if (segForm) new MutationObserver(chipLabel).observe(segForm, {attributes: true, subtree: true, attributeFilter: ['aria-checked']});
  // the date, shorter on a phone: "Thu 3 Dec · Today" (the year is in the full label)
  var dd = d.getElementById('dayDate');
  function shortDate() { if (!dd || !window.matchMedia('(max-width: 600px)').matches) return; var t = dd.textContent, sh = t.replace(/\s\d{4}/, ''); if (t !== sh) dd.textContent = sh; }
  if (dd) new MutationObserver(shortDate).observe(dd, {childList: true, characterData: true, subtree: true});
  shortDate();
  chips(); syncRole();
})();
