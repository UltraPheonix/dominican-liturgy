/* A page's own language: Latin only, Latin on top, English on top, or English only (Joseph, 5 Dec 2026: "an independent ... English Latin
   switch"; "It should default to the site wide setting but you can change it").
   - The Chant library (js/library.js) and the Rubrics with the Cæremoniale (rubrics.html) each have one.
   - "English on top" (Joseph, 22 Dec 2026) is 'first' where the choice is kept; the pages are told 'both', and <html> has the class lang-first,
     by which each page's style sheet puts the English over the Latin.
   - It starts from Settings > Language. A choice made on the page is kept for that
     page, together with the Settings value it was made under; once Settings > Language is changed, the page follows
     Settings again until the reader picks on the page once more.
   - rubrics.html sets its class (rbl-la, rbl-both, rbl-en) on <html> in its <head> with the same rule, so the page is drawn
     in the right language from the first paint; js/rubrics.js puts the switch there. */
(function () {
  'use strict';
  var d = document, SITE = {tap: 'la', both: 'both', first: 'first', en: 'en'};
  function site() { var s = 'tap'; try { s = localStorage.getItem('enMode') || 'tap'; } catch (e) {} return SITE[s] ? s : 'tap'; }
  function read(key) {
    var v = ''; try { v = localStorage.getItem(key) || ''; } catch (e) {}
    var m = /^(la|both|first|en)@(tap|both|first|en)$/.exec(v), s = site();
    return m && m[2] === s ? m[1] : SITE[s];
  }
  function get(key) { var v = read(key); d.documentElement.classList.toggle('lang-first', v === 'first'); return v === 'first' ? 'both' : v; }
  function put(key, v) { try { localStorage.setItem(key, v + '@' + site()); } catch (e) {} }
  // the choice itself: a row of four buttons (js/ui.js OPLang.row), or one pill
  var all = [];
  function seg(key, label, onPick, one) {   // one: as a pill that opens the four (js/ui.js OPLang.pill)
    var w = OPLang[one ? 'pill' : 'row'](OPLang.names.map(function (x) { var o = [x[0] === 'tap' ? 'la' : x[0], x[1]]; return one && x[0] === site() ? o.concat('as the whole site') : o; }), read(key), label, function (v) {
      put(key, v); all.forEach(function (x) { if (x.key === key && x.w !== w) x.w.set(v); }); onPick(get(key));
    });
    w.setAttribute('data-key', key); all.push({key: key, w: w});
    return w;
  }
  window.OPPageLang = {get: get, first: function (key) { return read(key) === 'first'; }, set: put, seg: seg};

})();
