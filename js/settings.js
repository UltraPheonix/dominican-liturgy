/* The Settings page (settings.html): every setting that holds for the whole site, on this device (Joseph, 4 Dec 2026: "Add a
   general settings page with site wide settings, and have a setting to turn off the animation, also in settings, add any
   settings you deem to be site wide"). Each setting is kept in localStorage under the same name the pages already read, so a
   choice made here is the one the Mass, the Office and the booklets use. */
(function () {
  'use strict';
  var d = document;
  // build(root, onChange): the groups of settings into root; onChange(key) after each change
  function el(tag, attrs, kids) {
    var e = d.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { if (attrs[k] == null) return; if (k === 'text') e.textContent = attrs[k]; else if (k === 'html') e.innerHTML = attrs[k]; else e.setAttribute(k, attrs[k]); });
    (kids || []).forEach(function (c) { if (c != null) e.appendChild(typeof c === 'string' ? d.createTextNode(c) : c); });
    return e;
  }
  function get(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  var changed = null;
  function put(k, v) { try { if (v === '' || v == null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) {} if (changed) changed(k); }
  var saved = el('div', {class: 'set-saved', role: 'status', 'aria-live': 'polite'});
  var savedT = null;
  function done(msg) { saved.textContent = msg || 'Saved'; saved.classList.add('on'); clearTimeout(savedT); savedT = setTimeout(function () { saved.classList.remove('on'); }, 1400); }

  // a row of choices
  function choice(key, opts, cur, onSet) {
    var g = el('div', {class: 'set-seg', role: 'radiogroup'});
    opts.forEach(function (o) {
      var b = el('button', {type: 'button', role: 'radio', 'aria-checked': String(cur === o[0]), class: cur === o[0] ? 'on' : null, text: o[1]});
      b.addEventListener('click', function () {
        Array.prototype.forEach.call(g.children, function (x) { x.classList.remove('on'); x.setAttribute('aria-checked', 'false'); });
        b.classList.add('on'); b.setAttribute('aria-checked', 'true');
        if (onSet) onSet(o[0]); else put(key, o[0]);
        done();
      });
      g.appendChild(b);
    });
    return g;
  }
  function toggle(key, on, onSet) {
    var i = el('input', {type: 'checkbox', class: 'set-sw'}); i.checked = on;
    i.addEventListener('change', function () { if (onSet) onSet(i.checked); else put(key, i.checked ? '1' : '0'); done(); });
    return i;
  }
  function row(label, hint, control) {
    return el('div', {class: 'set-row'}, [el('div', {class: 'set-l'}, [el('b', {text: label}), hint ? el('small', {text: hint}) : null]), el('div', {class: 'set-c'}, [control])]);
  }
  function group(title, rows) { return el('section', {class: 'set-grp'}, [el('h2', {text: title})].concat(rows)); }
  var html = d.documentElement;
  function build(root, onChange) {
  changed = onChange || null;

  // ---- you
  var you = group('You', [
    row('I am', 'What the Mass page shows you first', choice('role', [['priest', 'Priest'], ['choir', 'Choir'], ['pews', 'In the pews'], ['friar', 'Friar']], get('role'))),
    row('My usual Mass', 'The form the Mass page opens in', choice('mform', [['low', 'Low'], ['sung', 'Sung'], ['solemn', 'Solemn'], ['conv', 'Conventual']], get('mform') || 'sung')),
    row('Calendar', 'The Dominican calendar of 1939, or the reformed calendar of 1960', choice('calendar', [['1939', '1939'], ['1960', '1960']], get('calendar') === '1939' ? '1939' : '1960')),
    row('Province, diocese and house', 'For your local feasts and patrons: set them in a Mass page’s Settings', el('a', {class: 'set-link', href: 'index.html', text: 'Open the Mass ›'}))]);

  // ---- reading
  var langNow = get('enMode') || 'tap';
  var reading = group('Reading', [
    row('Language', 'Latin (tap a line for its English), both side by side, or English', choice('enMode', [['tap', 'Latin'], ['both', 'Latin and English'], ['en', 'English']], langNow, function (v) { put('enMode', v); if (window.OPLang && OPLang.set) try { OPLang.set(v); } catch (e) {} })),
    row('Readings in English', 'Sing the Epistle and Gospel in English on the Dominican tones (beta), on the Mass page and in the booklets', toggle('readEn', get('readEn') === '1')),
    row('Rubrics', 'Brief directions, or each one open to the whole rule', choice('rubrics', [['', 'Basic'], ['full', 'Full']], get('rubrics'))),
    row('Study mode', 'Every rubric of the Mass open, and everything shown whoever you are', toggle('study', get('study') === '1'))]);

  // ---- appearance
  var appear = group('Appearance', [
    row('Text size', 'For the whole site', choice('textSize', [['', 'Normal'], ['l', 'Large'], ['xl', 'Larger']], get('textSize'), function (v) {
      put('textSize', v); html.classList.remove('ts-l', 'ts-xl'); if (v) html.classList.add('ts-' + v);
    })),
    row('Animations', 'The curtain between pages, the tour’s movement, the chants’ shimmer while they load', toggle('anim', get('anim') !== 'off', function (on) {
      put('anim', on ? '' : 'off'); html.classList.toggle('no-anim', !on);
    })),
    row('Night', 'Follows your device: dark when your phone or computer is set to dark', el('span', {class: 'set-note', text: html.getAttribute('data-theme') === 'dark' ? 'Dark now' : 'Light now'})),
    row('Practice mode', 'Start the Mass page in practice mode: only the Mass, in larger type, the screen kept on', toggle('practice', get('practice') === '1'))]);

  // ---- the Office
  var office = group('The Office', [
    row('Breviary', 'The Dominican breviary of 1954, or of 1909', choice('officeRite', [['1954', '1954'], ['1909', '1909']], get('officeRite') === '1909' ? '1909' : '1954')),
    row('Chant', 'Show the chant of the Office in notes', toggle('officeChant', get('officeChant') === '1')),
    row('The priest’s parts', 'Show what the officiant says and sings', toggle('officePriest', get('officePriest') === '1'))]);

  // ---- booklets
  var books = group('Booklets', [
    row('Design', 'The look of the printed booklets', choice('bkStyle', [['disegno', 'Disegno'], ['classic', 'Classic'], ['fiesole', 'Fiesole'], ['woodcut', 'Woodcut'], ['choirbook', 'Choirbook']], get('bkStyle') || 'disegno')),
    row('Priest’s rubrics', 'Brief, or the Ritus servandus in full', choice('bkRub', [['basic', 'Basic'], ['full', 'Full']], get('bkRub') === 'basic' ? 'basic' : 'full')),
    row('The Canon', 'In the book, or in its illuminated border', choice('bkCanon', [['plain', 'In the book'], ['orn', 'Ornamented']], get('bkCanon') || ((get('bkStyle') || 'disegno') === 'disegno' ? 'plain' : 'orn')))]);

  // ---- app and offline
  var app = group('App and offline', [window.OPOffline ? OPOffline.card() : el('p', {text: 'Not available in this browser.'})]);

  // ---- help
  var tourB = window.OPTour ? OPTour.button('set-btn') : null;
  var newB = el('button', {type: 'button', class: 'set-btn', text: 'What’s new'});
  newB.addEventListener('click', function () { put('seenNew', ''); try { sessionStorage.removeItem('fbAsked'); } catch (e) {} location.reload(); });
  var mail = 'jcampion@friars.providence.edu';
  var help = group('Help', [
    row('The tour', 'A short walk through the whole site', tourB),
    row('What’s new', 'This week’s new features', newB),
    row('Feedback', 'What you like, what you would change, what you would like added', el('a', {class: 'set-btn', href: 'mailto:' + mail + '?subject=' + encodeURIComponent('Feedback on dominicanrite.com'), text: 'Send feedback'})),
    row('Report an error', 'A mistake in a text, a chant, a rubric or the calendar', el('a', {class: 'set-btn', href: 'mailto:' + mail + '?subject=' + encodeURIComponent('Error on dominicanrite.com'), text: 'Report an error'}))]);

  // ---- this device
  var clr = el('button', {type: 'button', class: 'set-btn', text: 'Clear'});
  clr.addEventListener('click', function () { ['srchRecent', 'srchPages', 'libRecent'].forEach(function (k) { put(k, ''); }); done('Cleared'); });
  var rst = el('button', {type: 'button', class: 'set-btn set-danger', text: 'Reset all settings'});
  rst.addEventListener('click', function () {
    if (!window.confirm('Reset every setting on this device to how the site first opens? (Anything downloaded for offline use is kept.)')) return;
    var keep = {offlineAll: 1, tourDone: 1, seenNew: 1};
    try { Object.keys(localStorage).forEach(function (k) { if (!keep[k]) localStorage.removeItem(k); }); } catch (e) {}
    location.reload();
  });
  var dev = group('This device', [
    row('History', 'The searches, pages and chants you opened lately', clr),
    row('Start again', 'Every setting back to how the site first opens', rst)]);

  [you, reading, appear, office, books, app, help, dev].forEach(function (g) { root.appendChild(g); });
  if (!saved.parentNode) d.body.appendChild(saved);
  }

  // ---- the site's Settings, always at the foot of the menu (bottom left; on a phone, the gear in the top bar), apart from
  // each page's own settings, which are in the button at the top right (Joseph, 4 Dec 2026: "The universal settings should
  // take over the button in the bottom left, and it should always be there. Settings here should affect the whole website.
  // ... Settings for the mass and stuff should be in the button in the top right")
  var GEAR = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M19.4 13a7.5 7.5 0 0 0 0-2l2.1-1.6-2-3.5-2.5 1a7.6 7.6 0 0 0-1.7-1L15 3.3h-4L10.6 6a7.6 7.6 0 0 0-1.7 1l-2.5-1-2 3.5L6.6 11a7.5 7.5 0 0 0 0 2l-2.1 1.6 2 3.5 2.5-1a7.6 7.6 0 0 0 1.7 1l.4 2.6h4l.4-2.6a7.6 7.6 0 0 0 1.7-1l2.5 1 2-3.5zM13 15.5a3.5 3.5 0 1 1 0-7 3.5 3.5 0 0 1 0 7z" transform="translate(-1 0)"/></svg>';
  var panel = null, dirty = {};
  var REDRAW = /^(role|mform|calendar|enMode|readEn|rubrics|study|textSize|practice|officeRite|officeChant|officePriest)$/;
  function openPanel() {
    if (!panel) {
      var back = el('div', {class: 'us-back hide-print'});
      var inner = el('div', {class: 'us-body'});
      var x = el('button', {type: 'button', class: 'us-x', 'aria-label': 'Close settings', text: '×'});
      panel = el('aside', {class: 'us-panel hide-print', role: 'dialog', 'aria-modal': 'true', 'aria-labelledby': 'usTitle'}, [
        el('div', {class: 'us-head'}, [el('div', null, [el('h2', {id: 'usTitle', text: 'Settings'}), el('small', {text: 'For the whole site, on this device'})]), x]), inner]);
      build(inner, function (k) { if (REDRAW.test(k)) dirty[k] = 1; });
      x.addEventListener('click', closePanel); back.addEventListener('click', closePanel);
      d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && panel && panel.classList.contains('on')) closePanel(); });
      panel.back = back;
      d.body.appendChild(back); d.body.appendChild(panel);
    }
    dirty = {};
    panel.back.hidden = false; panel.hidden = false;
    requestAnimationFrame(function () { panel.classList.add('on'); panel.back.classList.add('on'); var f = panel.querySelector('.us-x'); if (f) f.focus(); });
    if (btn) btn.setAttribute('aria-expanded', 'true');
  }
  function closePanel() {
    if (!panel) return;
    panel.classList.remove('on'); panel.back.classList.remove('on');
    if (btn) { btn.setAttribute('aria-expanded', 'false'); btn.focus(); }
    setTimeout(function () { panel.hidden = true; panel.back.hidden = true; }, 280);
    // what changes how the page is drawn: the page drawn again, where one was
    if (Object.keys(dirty).length && !/settings\.html$/.test(location.pathname)) { var y = window.scrollY; try { sessionStorage.setItem('usY', String(y)); } catch (e) {} setTimeout(function () { location.reload(); }, 200); }
  }
  try { var yy = sessionStorage.getItem('usY'); if (yy) { sessionStorage.removeItem('usY'); window.addEventListener('load', function () { setTimeout(function () { window.scrollTo(0, +yy); }, 400); }); } } catch (e) {}
  var btn = null;
  function wire() {
    var tools = d.querySelector('.top .top-tools'), inn = d.querySelector('.top .top-in');
    if (!tools && inn) { tools = el('div', {class: 'top-tools'}); inn.appendChild(tools); }
    if (tools && !d.getElementById('usBtn')) {
      btn = el('button', {type: 'button', class: 'us-btn', id: 'usBtn', 'aria-haspopup': 'dialog', 'aria-expanded': 'false', title: 'Settings for the whole site'});
      btn.innerHTML = GEAR + '<span>Settings</span>';
      btn.addEventListener('click', openPanel);
      tools.appendChild(btn);
    }
    // the page's own gear in the menu gives way: its settings are in the chip at the top right
    ['gear', 'gearSet'].forEach(function (id) { var g = d.getElementById(id); if (g) { g.hidden = true; g.style.display = 'none'; } });
    var root = d.getElementById('setBody'); if (root && !root.firstChild) build(root);
  }
  window.OPSettings = {open: function () { wire(); openPanel(); }, close: closePanel, build: build};
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', function () { setTimeout(wire, 0); }); else setTimeout(wire, 0);
})();
