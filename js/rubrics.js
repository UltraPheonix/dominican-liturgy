/* The Rubrics of the Missal and the Cæremoniale O.P. 1869 (rubrics.html, built by tools/rubrics/build_rubrics.py).
   Joseph, 5 Dec 2026: "On an iPhone scrolling freezes, lands in the wrong spot and goes to blank pages"; "I want an
   independent ... English Latin switch".
   - One chapter at a time: the page is cut into its chapters (div.rb-ch) and only the one being read is shown
     (html.rbr .rb-ch.on). A link to any paragraph or heading (the contents, the site's search, the Mass page's
     "In the Rubrics" links: rubrics.html#id) opens the chapter that holds it and puts it under the bar at the top; Back
     goes to the chapter before. At the foot of each chapter: the chapters before and after it, and the contents.
   - The language: Latin, Latin and English, English, beside the title (js/pagelang.js), starting from Settings >
     Language; changing it keeps the paragraph being read where it is.
   - The Library's row: the Cæremoniale has its own tab (rubrics.html#caer), lit while a chapter of the Cæremoniale is
     shown. */
(function () {
  'use strict';
  var d = document, H = d.documentElement;
  if (!d.body || !d.body.classList.contains('rb')) return;
  H.classList.add('rbr');
  var chs = d.querySelectorAll('main .rb-ch'), cur = d.querySelector('main .rb-ch.on') || chs[0];
  var nav = null, tRub = null, tCaer = null;
  function light() {
    if (!nav) return;
    var inCaer = cur && cur.getAttribute('data-part') === 'caer', on = inCaer ? tCaer : tRub, off = inCaer ? tRub : tCaer;
    if (!on || !off || on.getAttribute('aria-current')) return;
    on.setAttribute('aria-current', 'page'); off.removeAttribute('aria-current');
    if (nav.scrollWidth > nav.clientWidth) nav.scrollLeft = Math.max(0, on.offsetLeft - nav.offsetLeft - 24);
  }
  // the contents mark the chapter being read: its own entry (the first that leads into it) gets a red bar
  var marks = [];
  function markToc() { marks.forEach(function (m) { m[0].classList.toggle('here', m[1] === cur); }); }
  function showCh(ch, force) {
    if (!ch || (ch === cur && !force)) return;
    if (cur) cur.classList.remove('on');
    ch.classList.add('on'); cur = ch; light(); markToc();
  }
  // open the chapter that holds #id and bring #id to the top (scroll-margin keeps it clear of the bar)
  function go(id) {
    var t = id && d.getElementById(id);
    if (id === 'contents' && t) { t.open = true; t.scrollIntoView(); return; }
    var ch = t && t.closest('.rb-ch');
    if (!ch) { if (!id) { showCh(chs[0]); window.scrollTo(0, 0); } return; }
    // on a phone the contents fold away once a chapter is picked from them: at once, without their folding motion
    // (shell.css .fold-now), so that the place to go to does not move while the page goes there
    var toc = d.getElementById('contents');
    if (toc && toc.open && !window.matchMedia('(min-width: 1000px)').matches) {
      toc.classList.add('fold-now'); toc.open = false;
      requestAnimationFrame(function () { requestAnimationFrame(function () { toc.classList.remove('fold-now'); }); });
    }
    showCh(ch);
    // a chapter's own title: the chapter from its top, with the line over the title (the way back to the contents)
    if (t.getBoundingClientRect().top - ch.getBoundingClientRect().top < 120) ch.scrollIntoView(); else t.scrollIntoView();
  }
  function hashId() { try { return decodeURIComponent(location.hash.slice(1)); } catch (e) { return location.hash.slice(1); } }
  window.addEventListener('hashchange', function () { go(hashId()); });
  // a link to the place already in the address (the same contents entry twice, Next after scrolling back up) changes no
  // hash, so it is followed here
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey) return;
    var id = a.getAttribute('href').slice(1);
    if (id === hashId()) { e.preventDefault(); go(id); }
  });

  // the language switch, beside the title
  // the paragraph being read: the first whose top is on the screen. The chapter's sections are found by halving the list
  // (the section the screen is in: the last whose top is above it), then the paragraph inside that section.
  function split(list, top) {   // the index of the first element of an ordered list whose top is at or below top
    var lo = 0, hi = list.length;
    while (lo < hi) { var mid = (lo + hi) >> 1; if (list[mid].getBoundingClientRect().top < top) lo = mid + 1; else hi = mid; }
    return lo;
  }
  function anchor() {
    if (!cur || window.scrollY < 200) return null;
    var kids = cur.children, i = split(kids, 80), el = kids[i] || null, sec = kids[i - 1];
    if (sec && sec.classList.contains('rb-sec')) { var j = split(sec.children, 80); if (sec.children[j]) el = sec.children[j]; }
    return el ? {el: el, y: el.getBoundingClientRect().top} : null;
  }
  function setLang(v) {
    var a = anchor();
    H.classList.remove('rbl-la', 'rbl-both', 'rbl-en'); H.classList.add('rbl-' + v);
    d.title = v === 'en' ? 'Dominican Rite — Rubrics of the Mass' : 'Dominican Rite — Rubricae Missalis';
    if (a) { var dy = a.el.getBoundingClientRect().top - a.y; if (Math.abs(dy) > 1) window.scrollBy(0, dy); }
  }
  function start() {
    var main = d.querySelector('main'), h1 = main && main.querySelector('h1');
    if (h1 && window.OPPageLang && !d.querySelector('.rb-hrow')) {
      var row = d.createElement('div'); row.className = 'rb-hrow';
      h1.parentNode.insertBefore(row, h1); row.appendChild(h1);
      row.appendChild(OPPageLang.seg('rbLang', 'Language of the Rubrics', setLang));
      if (H.classList.contains('rbl-en')) d.title = 'Dominican Rite — Rubrics of the Mass';
    }
    nav = d.querySelector('.lib-nav');
    if (nav) {
      tRub = nav.querySelector('a[href="rubrics.html"]'); tCaer = nav.querySelector('a[href="rubrics.html#caer"]');
      // a tap on the other tab of this same page opens its chapter without loading the page again
      [tRub, tCaer].forEach(function (t) { if (t) t.addEventListener('click', function (e) {
        e.preventDefault();
        if (t === tCaer) { if (hashId() === 'caer') go('caer'); else location.hash = 'caer'; }
        else { history.pushState(null, '', location.pathname); showCh(chs[0]); window.scrollTo(0, 0); }
      }); });
    }
    Array.prototype.forEach.call(d.querySelectorAll('#contents a[href^="#"]'), function (a) {
      var t = d.getElementById(a.getAttribute('href').slice(1)), ch = t && t.closest('.rb-ch');
      if (ch && !marks.some(function (m) { return m[1] === ch; })) marks.push([a, ch]);
    });
    if (location.hash) go(hashId()); else { light(); markToc(); }
  }
  // the browser's own jump to #id found it hidden: the chapter is opened as soon as the page has been read
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', start); else start();
})();
