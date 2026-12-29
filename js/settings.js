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
  function get(k) { return OPPref.get(k); }   // (js/ui.js: the one list of what is kept, and of what stands when nothing was chosen)
  var changed = null;
  function put(k, v) { OPPref.set(k, v); if (changed) changed(k); }
  var saved = el('div', {class: 'set-saved', role: 'status', 'aria-live': 'polite'});
  var savedT = null;
  function done(msg) { saved.textContent = msg || 'Saved'; saved.classList.add('on'); clearTimeout(savedT); savedT = setTimeout(function () { saved.classList.remove('on'); }, 1400); }

  // a row of choices
  function choice(key, opts, cur, onSet, label) {
    var g = el('div', {class: 'set-seg', role: 'radiogroup', 'aria-label': label || null, 'data-key': key || null});
    opts.forEach(function (o) {
      var b = el('button', {type: 'button', role: 'radio', 'aria-checked': String(cur === o[0]), class: cur === o[0] ? 'on' : null, text: o[1]});
      b.addEventListener('click', function () {
        if (b.classList.contains('on')) return;
        Array.prototype.forEach.call(g.children, function (x) { x.classList.remove('on'); x.setAttribute('aria-checked', 'false'); });
        b.classList.add('on'); b.setAttribute('aria-checked', 'true');
        if (onSet) onSet(o[0]); else put(key, o[0]);
        done();
      });
      g.appendChild(b);
    });
    return g;
  }
  var uid = 0;
  function toggle(key, on, onSet) {
    var i = el('input', {type: 'checkbox', class: 'set-sw', id: 'setSw' + (++uid)}); i.checked = on;
    i.addEventListener('change', function () { if (onSet) onSet(i.checked); else put(key, i.checked ? '1' : '0'); done(); });
    return i;
  }
  // a setting: its name and a line on what it does, the control beside it (a switch) or under it (a row of choices)
  function row(label, hint, control) {
    var sw = control && control.classList && control.classList.contains('set-sw');
    var name = sw ? el('label', {for: control.id, class: 'set-n', text: label}) : el('b', {class: 'set-n', text: label});
    return el('div', {class: 'set-row' + (sw ? ' set-row-sw' : '')}, [el('div', {class: 'set-l'}, [name, hint ? el('small', {text: hint}) : null]), el('div', {class: 'set-c'}, [control])]);
  }
  // a line that does something (opens, sends, clears): the whole line is the button, a chevron at its end
  var CHEV = '<svg class="set-chev" width="9" height="15" viewBox="0 0 9 15" aria-hidden="true"><path d="M1.5 1.5 7.5 7.5l-6 6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  function act(label, hint, onClick, href, cls) {
    var a = el(href ? 'a' : 'button', {class: 'set-act' + (cls ? ' ' + cls : ''), type: href ? null : 'button', href: href || null},
      [el('span', {class: 'set-l'}, [el('b', {class: 'set-n', text: label}), hint ? el('small', {text: hint}) : null])]);
    a.insertAdjacentHTML('beforeend', CHEV);
    if (onClick) a.addEventListener('click', onClick);
    return a;
  }
  function group(title, rows) { return el('section', {class: 'set-grp'}, [el('h2', {text: title})].concat(rows)); }
  var html = d.documentElement;
  // Only what holds for the whole site is here (Joseph, 5 Dec 2026: "only settings which apply universally should be in the
  // universal settings box on the side"). The Mass (I am, the form, the province, rubrics, study,
  // practice; Readings in English is in both, 5 Dec 10:42), the Office (breviary, chant, the priest's parts) and the booklets (design, rubrics, the Canon) keep theirs
  // in their own page's Settings, which read and write the same keys.
  function build(root, onChange) {
  changed = onChange || null;

  // ---- reading
  var reading = group('Reading', [
    row('Language', 'Latin alone (tap a line for its English), English alone, or both with the one you want on top', choice('enMode', OPLang.names, get('enMode'), function (v) { put('enMode', v); document.dispatchEvent(new CustomEvent('oplang', {detail: v})); OPLang.apply(); }, 'Language')),
    row('Calendar', 'The Dominican calendar of 1939, or the reformed calendar of 1960', choice('calendar', [['1939', '1939'], ['1960', '1960']], get('calendar'), null, 'Calendar')),
    // Readings in English here too, for the whole site (Joseph, 5 Dec 2026, 10:42: "put the readings in English in the universal
    // settings for the website"); the same key as the switch in the Mass page's own Settings (js/app.js ProprOP.setReadEn)
    row('Readings in English', 'Sing the lessons, Epistles, Gospels and the Passion in English, on the Dominican tones; in the booklets too', toggle('readEn', get('readEn') === '1', function (on) {
      if (window.ProprOP && ProprOP.setReadEn) ProprOP.setReadEn(on); else put('readEn', on ? '1' : '0');
      if (changed) changed('readEn');
    })),
    // the booklets' rubrics in English unless Latin is chosen (Joseph, 5 Dec 2026: "Rubrics should be in english and there should be a
    // setting to turn them into latin"; js/booklet.js, js/bkoffice.js rubLa)
    row('Rubrics in the booklets', 'The directions in the printed booklets, in English or in the Latin of the books', choice('rubLang', [['', 'English'], ['la', 'Latin']], get('rubLang') === 'la' ? 'la' : '', function (v) { put('rubLang', v); if (changed) changed('rubLang'); }, 'Rubrics in the booklets'))]);

  // ---- appearance
  var mq = window.matchMedia ? matchMedia('(prefers-color-scheme: dark)') : null;
  var night = el('span', {class: 'set-val'});
  function nightNow() { night.textContent = html.getAttribute('data-theme') === 'dark' || (mq && mq.matches) ? 'Dark now' : 'Light now'; }
  nightNow(); if (mq) { if (mq.addEventListener) mq.addEventListener('change', nightNow); else if (mq.addListener) mq.addListener(nightNow); }
  var appear = group('Appearance', [
    row('Text size', null, choice('textSize', [['', 'Normal'], ['l', 'Large'], ['xl', 'Larger']], get('textSize'), function (v) {
      put('textSize', v); html.classList.remove('ts-l', 'ts-xl'); if (v) html.classList.add('ts-' + v);
    }, 'Text size')),
    row('Night', 'Follows your phone or computer', night),
    row('Animations', 'The curtain between pages, the tour, the chants as they load', toggle('anim', get('anim') !== 'off', function (on) {
      put('anim', on ? '' : 'off'); html.classList.toggle('no-anim', !on);
    }))]);

  // ---- chant (Joseph, 23 Dec 2026: "separate them as global settings for the website, whether you want the Jandel style or the Solesmes
  // style technically, or you want the new style visually or the old style visually"; js/jandel.js)
  var sung = group('Chant', [
    row('Rhythm', 'Solesmes: equal notes. Jandel: long and short notes, as in the books of 1862', choice('chantRhythm', [['', 'Solesmes'], ['1862', 'Jandel']], get('chantRhythm') === '1862' ? '1862' : '', null, 'Rhythm of the chant')),
    row('Look', 'The notes drawn as in the later books, or as in the books of 1862', choice('chantLook', [['', 'New'], ['old', 'Old']], get('chantLook') === 'old' ? 'old' : '', null, 'Look of the chant')),
    row('Size of the notes', 'Larger notes break into more lines, so nothing runs past the edge', choice('chantSize', [['', 'Normal'], ['l', 'Large'], ['xl', 'Larger']], get('chantSize'), null, 'Size of the notes')),
    row('Play buttons', 'A Play button by each chant, to hear it on an organ or flute in the key you choose', toggle('playBtns', get('playBtns') !== '0', function (on) {
      put('playBtns', on ? '1' : '0'); if (window.OPPlay && OPPlay.buttons) OPPlay.buttons(on);
    }))]);

  // ---- app and offline
  var offl = el('div', {class: 'off-room'});
  if (window.OPOffline) OPOffline.load().then(function () { offl.appendChild(OPOffline.card()); }).catch(function () { offl.appendChild(el('p', {class: 'set-note', text: 'Not available without a connection.'})); });
  var app = group('App and offline', [offl]);

  // ---- help
  var mail = 'jcampion@friars.providence.edu';
  var help = group('Help', [
    window.OPTour ? act('Take the tour', 'A short walk through the whole site', function () { if (panel && panel.classList.contains('on') && closePanel('tour')) return; setTimeout(OPTour.start, 300); }) : null,
    window.OPWelcome ? act('Starting choices', 'Who you are, the language, text size and calendar, as on your first visit', function () { if (panel && panel.classList.contains('on') && closePanel()) return; setTimeout(function () { OPWelcome.open(false); }, 320); }) : null,
    act('What’s new', 'This week’s new features', function () { if (panel && panel.classList.contains('on') && closePanel()) return; if (window.OPNew) setTimeout(OPNew.show, 330); }),
    act('About this site', 'The books it comes from, who made it, and how to support it', null, 'about.html'),
    act('Project status', 'What is finished and what is still being checked', null, 'status.html'),
    act('Send feedback', 'What you like, what you would change or add', null, 'mailto:' + mail + '?subject=' + encodeURIComponent('Feedback on dominicanrite.com')),
    act('Report an error', 'In a text, a chant, a rubric or the calendar', function () { if (panel && panel.classList.contains('on')) closePanel(); setTimeout(function () { var b = d.getElementById('reportBtn'); if (b) b.click(); }, 330); })].filter(Boolean));

  // ---- this device
  var dev = group('This device', [
    // the chant editor is for those who correct the chants, and stands in no reader's way (28 Dec 2026, Joseph: behind "an opt-in Contributor / Advanced tools toggle")
    row('Contributor tools', 'Adds “Edit the chants” to the settings of the Mass, Holy Week and the booklets', toggle('tools', get('tools') === '1', function (on) { put('tools', on ? '1' : ''); })),
    act('Clear history', 'The searches, pages and chants you opened lately', function () { ['srchRecent', 'srchPages', 'libRecent'].forEach(function (k) { put(k, ''); }); done('History cleared'); }),
    act('Reset all settings', 'Everything back to how the site first opens', function () {
      if (!window.confirm('Reset every setting on this device to how the site first opens? (Anything downloaded for offline use is kept.)')) return;
      var keep = {offlineAll: 1, offlineV: 1, offlineDay: 1, offlineKB: 1, tourDone: 1, seenNew: 1};
      try { Object.keys(localStorage).forEach(function (k) { if (!keep[k]) localStorage.removeItem(k); }); } catch (e) {}
      location.reload();
    }, null, 'set-danger')]);

  [reading, appear, sung, app, help, dev].forEach(function (g) { root.appendChild(g); });
  root.appendChild(el('p', {class: 'set-foot', text: 'The Mass, the Office, Holy Week and the booklets each keep their own settings, under Settings at the top of that page.'}));
  if (!saved.parentNode) d.body.appendChild(saved);
  }

  // ---- the site's Settings, always at the foot of the menu (bottom left; on a phone, the gear in the top bar), apart from
  // each page's own settings, which are in the button at the top right (Joseph, 4 Dec 2026: "The universal settings should
  // take over the button in the bottom left, and it should always be there. Settings here should affect the whole website.
  // ... Settings for the mass and stuff should be in the button in the top right")
  var panel = null, dirty = {};
  var REDRAW = /^(calendar|enMode|textSize|chantRhythm|chantLook|chantSize|tools)$/;
  function openPanel(at) {
    if (!panel) {
      var back = el('div', {class: 'us-back hide-print'});
      var inner = el('div', {class: 'us-body'});
      var x = el('button', {type: 'button', class: 'us-x', 'aria-label': 'Close settings'});
      x.innerHTML = '<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M2 2l10 10M12 2 2 12" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>';
      panel = el('aside', {class: 'us-panel hide-print', role: 'dialog', 'aria-modal': 'true', 'aria-labelledby': 'usTitle'}, [
        el('div', {class: 'us-grip', 'aria-hidden': 'true'}), el('div', {class: 'us-head'}, [el('div', null, [el('h2', {id: 'usTitle', text: 'Settings'}), el('small', {text: 'For the whole site, on this device'})]), x]), inner]);
      build(inner, function (k) { if (REDRAW.test(k)) dirty[k] = 1; });
      x.addEventListener('click', closePanel); back.addEventListener('click', closePanel);
      d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && panel && panel.classList.contains('on')) closePanel(); });
      panel.back = back;
      d.body.appendChild(back); d.body.appendChild(panel);
      // on a phone the sheet follows the finger (Joseph, 11 Dec 2026): pulled down by its top, or by its list when the list is
      // at its top, it goes with the finger; let go far enough (or quickly) and it closes, otherwise it settles back
      (function () {
        var y0 = 0, t0 = 0, dy = 0, on = false, live = false, body = inner;
        panel.addEventListener('touchstart', function (e) {
          if (!matchMedia('(max-width: 600px)').matches || e.touches.length !== 1) return;
          var inHead = e.target.closest('.us-grip, .us-head'), inBody = body.contains(e.target) && body.scrollTop <= 0;
          if (!(inHead || inBody) || e.target.closest('input, select, textarea, .us-x')) return;
          y0 = e.touches[0].clientY; t0 = Date.now(); dy = 0; on = true; live = false;
        }, {passive: true});
        panel.addEventListener('touchmove', function (e) {
          if (!on) return;
          dy = e.touches[0].clientY - y0;
          if (!live && dy < 6) { if (dy < -4) on = false; return; }
          live = true; if (e.cancelable) e.preventDefault();
          panel.style.transition = 'none'; panel.style.transform = 'translateY(' + Math.max(0, dy) + 'px)';
          panel.back.style.opacity = String(Math.max(0, 1 - dy / (panel.offsetHeight * .9)));
        }, {passive: false});
        panel.addEventListener('touchend', function () {
          if (!on) return; on = false; if (!live) return;
          var v = dy / Math.max(1, Date.now() - t0);
          panel.style.transition = ''; panel.back.style.opacity = '';
          requestAnimationFrame(function () { panel.style.transform = ''; if (dy > 110 || v > .55) closePanel(); });
        });
      })();
    }
    else { var ub = panel.querySelector('.us-body'); ub.textContent = ''; build(ub, function (k) { if (REDRAW.test(k)) dirty[k] = 1; }); }   // (drawn anew each time: a choice may have been made on the page meanwhile)
    dirty = {};
    // speed-qol G: the backdrop's style is read once while it shows, so its fade-in runs (otherwise it was shown and marked .on in
    // the same frame and simply appeared); a close still under way is called off, or it would hide the panel just opened
    clearTimeout(panel.hideT); panel.back.hidden = false; panel.hidden = false; void panel.back.offsetWidth;
    requestAnimationFrame(function () { panel.classList.add('on'); panel.back.classList.add('on'); var f = panel.querySelector('.us-x'); if (f) f.focus();
      // opened at one row (the calendar, from the line of the day): the row is brought into sight and its choice has the focus
      var g = typeof at === 'string' && panel.querySelector('[data-key="' + at + '"]'); if (g) { var rw = g.closest('.set-row'); rw.scrollIntoView({block: 'center'}); rw.classList.add('set-here'); setTimeout(function () { rw.classList.remove('set-here'); }, 2600); var c = g.querySelector('.on') || g; c.focus({preventScroll: true}); }
    });
    if (btn) btn.setAttribute('aria-expanded', 'true');
  }
  // closePanel('tour'): closed for the tour, which then starts (after the page is drawn again, if it must be)
  function closePanel(why) {
    if (!panel) return false;
    var tour = why === 'tour';
    panel.classList.remove('on'); panel.back.classList.remove('on');
    if (btn) { btn.setAttribute('aria-expanded', 'false'); if (!tour) btn.focus(); }
    clearTimeout(panel.hideT); panel.hideT = setTimeout(function () { panel.hidden = true; panel.back.hidden = true; }, 320);
    // what changes how the page is drawn: the page drawn again, where one was
    if (Object.keys(dirty).length && !/settings\.html$/.test(location.pathname)) { var y = window.scrollY; try { sessionStorage.setItem('usY', String(y)); if (tour) sessionStorage.setItem('usTour', '1'); } catch (e) {} setTimeout(function () { location.reload(); }, 200); return true; }
    return false;
  }
  try { if (sessionStorage.getItem('usTour')) { sessionStorage.removeItem('usTour'); window.addEventListener('load', function () { setTimeout(function () { if (window.OPTour) OPTour.start(); }, 600); }); } } catch (e) {}
  try { var yy = sessionStorage.getItem('usY'); if (yy) { sessionStorage.removeItem('usY'); window.addEventListener('load', function () { setTimeout(function () { window.scrollTo(0, +yy); }, 400); }); } } catch (e) {}
  var btn = null;
  function wire() {
    if (!btn) { btn = d.getElementById('usBtn'); if (btn) btn.addEventListener('click', openPanel); }   // (in the menu of every page: tools/shell/build_shell.py)
    var root = d.getElementById('setBody'); if (root && !root.firstChild) build(root);
  }
  window.OPSettings = {open: function (at) { wire(); openPanel(at); }, close: closePanel, build: build};
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', function () { setTimeout(wire, 0); }); else setTimeout(wire, 0);
})();
