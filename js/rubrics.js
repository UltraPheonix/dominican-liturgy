/* The Rubrics of the Missal (rubrics.html) and the Cæremoniale O.P. 1869 (caeremoniale.html), each a page of its own,
   built by tools/rubrics/build_rubrics.py.
   Joseph, 5 Dec 2026: "On an iPhone scrolling freezes, lands in the wrong spot and goes to blank pages"; "give the
   ceremonials and rubrics its own pages"; "the UI is really bad, it's confusing, and overwhelming".
   - Two views. The contents: the title, the language switch, a word on the book and its chapters as a list
     (html.rbv-home). A chapter: only that chapter, under a bar with "All chapters" and the switch (html.rbv-read).
   - A link to any paragraph or heading (the list, the site's search, the Mass page: rubrics.html#id) opens the chapter
     that holds it, at that place; Back goes to where the reader was. Going back to the contents shows the chapter just
     read in the list.
   - The language: Latin, Latin and English, English (js/pagelang.js), starting from Settings > Language; changing it
     keeps the paragraph being read where it is. */
(function () {
  'use strict';
  var d = document, H = d.documentElement, B = d.body;
  if (!B || !B.classList.contains('rb')) return;
  H.classList.add('rbr');
  var cur = null, rows = {};

  function view(v) { H.classList.toggle('rbv-read', v === 'read'); H.classList.toggle('rbv-home', v !== 'read'); }
  function showCh(ch) {
    if (cur && cur !== ch) cur.classList.remove('on');
    ch.classList.add('on'); cur = ch;
    var dt = ch.querySelector('details.rb-in'); if (dt) dt.open = false;
  }
  // the contents, with the chapter just read marked and in view
  function home(id) {
    view('home');
    Object.keys(rows).forEach(function (k) { rows[k].classList.toggle('here', !!cur && cur.getAttribute('data-first') === k); });
    var t = id && id !== 'contents' && d.getElementById(id), r = cur && rows[cur.getAttribute('data-first')];
    if (t && t.tagName !== 'H1') t.scrollIntoView();
    else if (r) { var y = r.getBoundingClientRect().top + window.scrollY - window.innerHeight / 3; window.scrollTo(0, Math.max(0, y)); }
    else window.scrollTo(0, 0);
  }
  // open the chapter that holds #id and bring #id to the top (scroll-margin keeps it clear of the bar)
  function go(id) {
    var t = id && d.getElementById(id), ch = t && t.closest('.rb-ch');
    // a paragraph of the other book (an old link, rubrics.html#caer-...): its own page
    var other = B.getAttribute('data-book') === 'rub' ? /^caer/ : /^(tit-|defectus|praeparatio|modus|varia|ministri|communio|generales|prooemium|colores)/;
    if (!t && id && other.test(id)) { location.replace((B.getAttribute('data-book') === 'rub' ? 'caeremoniale.html#' : 'rubrics.html#') + id); return; }
    if (!ch) { home(id); return; }
    showCh(ch); view('read');
    var top = ch.getAttribute('data-first') === id || t.classList.contains('rb-cht');
    function put() { if (top) window.scrollTo(0, 0); else t.scrollIntoView(); }
    // again once drawn: the browser's own jump to #id may come after this
    put(); requestAnimationFrame(function () { requestAnimationFrame(put); });
  }
  function hashId() { try { return decodeURIComponent(location.hash.slice(1)); } catch (e) { return location.hash.slice(1); } }
  window.addEventListener('hashchange', function () { go(hashId()); });
  // a link to the place already in the address changes no hash, so it is followed here
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey) return;
    var id = a.getAttribute('href').slice(1);
    if (id === hashId()) { e.preventDefault(); go(id); }
  });

  // the paragraph being read: the first whose top is on the screen (found by halving the chapter's list, then the section's)
  function split(list, top) {
    var lo = 0, hi = list.length;
    while (lo < hi) { var mid = (lo + hi) >> 1; if (list[mid].getBoundingClientRect().top < top) lo = mid + 1; else hi = mid; }
    return lo;
  }
  function anchor() {
    if (!cur || !H.classList.contains('rbv-read') || window.scrollY < 200) return null;
    var kids = cur.children, i = split(kids, 80), el = kids[i] || null, sec = kids[i - 1];
    if (sec && sec.classList.contains('rb-sec')) { var j = split(sec.children, 80); if (sec.children[j]) el = sec.children[j]; }
    return el ? {el: el, y: el.getBoundingClientRect().top} : null;
  }
  function title(v) { d.title = B.getAttribute(v === 'en' ? 'data-title-en' : 'data-title-la') || d.title; }
  function setLang(v) {
    var a = anchor();
    H.classList.remove('rbl-la', 'rbl-both', 'rbl-en'); H.classList.add('rbl-' + v); title(v);
    if (a) { var dy = a.el.getBoundingClientRect().top - a.y; if (Math.abs(dy) > 1) window.scrollBy(0, dy); }
  }
  function start() {
    var label = B.getAttribute('data-lang-label') || 'Language', h1 = d.querySelector('.rb-home h1'), bar = d.querySelector('.rb-bar');
    if (window.OPPageLang && h1 && !d.querySelector('.rb-hrow')) {
      var row = d.createElement('div'); row.className = 'rb-hrow';
      h1.parentNode.insertBefore(row, h1); row.appendChild(h1);
      row.appendChild(OPPageLang.seg('rbLang', label, setLang));
      if (bar) bar.appendChild(OPPageLang.seg('rbLang', label, setLang));
      title(OPPageLang.get('rbLang'));
    }
    Array.prototype.forEach.call(d.querySelectorAll('.rb-contents a.rb-row, .rb-contents a.rb-g-t'), function (a) { rows[a.getAttribute('href').slice(1)] = a; });
    go(hashId());
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', start); else start();
})();
