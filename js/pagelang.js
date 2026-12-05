/* A page's own language: Latin, Latin and English, or English (Joseph, 5 Dec 2026: "an independent ... English Latin
   switch"; "It should default to the site wide setting but you can change it").
   - The Chant library (js/library.js) and the Rubrics with the Cæremoniale (rubrics.html) each have one.
   - It starts from Settings > Language (Latin, Latin and English, English). A choice made on the page is kept for that
     page, together with the Settings value it was made under; once Settings > Language is changed, the page follows
     Settings again until the reader picks on the page once more.
   - rubrics.html sets its class (rbl-la, rbl-both, rbl-en) on <html> in its <head> with the same rule, so the page is drawn
     in the right language from the first paint; js/rubrics.js puts the switch there. */
(function () {
  'use strict';
  var d = document, SITE = {tap: 'la', both: 'both', en: 'en'};
  function site() { var s = 'tap'; try { s = localStorage.getItem('enMode') || 'tap'; } catch (e) {} return SITE[s] ? s : 'tap'; }
  function get(key) {
    var v = ''; try { v = localStorage.getItem(key) || ''; } catch (e) {}
    var m = /^(la|both|en)@(tap|both|en)$/.exec(v), s = site();
    return m && m[2] === s ? m[1] : SITE[s];
  }
  function put(key, v) { try { localStorage.setItem(key, v + '@' + site()); } catch (e) {} }
  // the switch: three even buttons; on a phone it runs the width of the page (shell.css: .pl-lang)
  var OPTS = [['la', 'Latin', 'Latin'], ['both', 'Latin and English', 'Both'], ['en', 'English', 'English']];
  function mark(key, v) {
    Array.prototype.forEach.call(d.querySelectorAll('.pl-lang[data-key="' + key + '"] button'), function (b) {
      var on = b.getAttribute('data-v') === v; b.classList.toggle('on', on); b.setAttribute('aria-checked', on ? 'true' : 'false');
    });
  }
  function seg(key, label, onPick) {
    var w = d.createElement('div'), cur = get(key);
    w.className = 'seg pl-lang'; w.setAttribute('role', 'radiogroup'); w.setAttribute('aria-label', label); w.setAttribute('data-key', key);
    OPTS.forEach(function (o) {
      var b = d.createElement('button'), lg = d.createElement('span'), sm = d.createElement('span');
      b.type = 'button'; b.setAttribute('role', 'radio'); b.setAttribute('data-v', o[0]);
      lg.className = 'lg'; lg.textContent = o[1]; sm.className = 'sm'; sm.textContent = o[2];
      b.appendChild(lg); b.appendChild(sm);
      b.addEventListener('click', function () { if (get(key) === o[0]) return; put(key, o[0]); mark(key, o[0]); onPick(o[0]); });
      w.appendChild(b);
    });
    w.querySelectorAll('button').forEach(function (b) { var on = b.getAttribute('data-v') === cur; if (on) b.classList.add('on'); b.setAttribute('aria-checked', on ? 'true' : 'false'); });
    return w;
  }
  window.OPPageLang = {get: get, set: put, seg: seg};

})();
