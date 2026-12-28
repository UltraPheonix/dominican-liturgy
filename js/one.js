/* One experience for every page (28 Dec 2026): the name on each painting stands as large as it can and still keep to three lines (one.css), and the Booklets open
   under the painting they have in the Library. It changes no word and no control. */
(function () {
  'use strict';
  var d = document, B = d.body; if (!B.classList.contains('one') || window !== window.top) return;
  var NAMES = '#mhead .mass-head h1, #rites .rt-hero h1, .pc-sec.on .pc-title, .cov h1, .hws-intro h1', S;
  // the largest size at which the name keeps to two lines and no word is cut; a long name goes on to a third line rather than turn small
  function fit(h) {
    var i, n, three = 0; for (i = 0; i < S.length; i++) { h.style.setProperty('--one-h', S[i] + 'px'); if (h.scrollWidth > h.clientWidth + 1) continue; n = Math.round(h.offsetHeight / S[i]); if (n < 3 && S[i] > (three ? 47 : 0)) return; if (n === 3 && !three) three = S[i]; }
    h.style.setProperty('--one-h', (three || S[S.length - 1]) + 'px');
  }
  function booklets() { var h = d.querySelector('.bk-h1'), c; if (!h || h.closest('.cov') || !window.OPCover) return; c = d.createElement('div'); c.className = 'ph-bcov'; h.parentNode.insertBefore(c, h); c.appendChild(h); OPCover(c, 'aic25778', '50% 16%', '50% 12%'); }
  function dress() {
    var wide = innerWidth > 767, c = d.querySelector('.content'); S = wide ? [80, 72, 64, 56, 48] : [68, 60, 54, 48, 42, 37];
    if (wide && c) B.style.setProperty('--one-w', c.clientWidth + 'px'); else B.style.removeProperty('--one-w');
    if (!wide && B.classList.contains('ph-booklet')) booklets();
    Array.prototype.forEach.call(d.querySelectorAll(NAMES), function (h) { var k = h.textContent + (c || h).clientWidth; if (h._one === k || !h.clientWidth) return; h._one = k; fit(h); });
  }
  var w = 0; function soon() { if (!w) w = requestAnimationFrame(function () { w = 0; dress(); }); }
  new MutationObserver(soon).observe(d.querySelector('.content') || B, {childList: true, subtree: true, characterData: true});
  addEventListener('hashchange', function () { setTimeout(dress, 60); }); addEventListener('resize', soon); if (window.ResizeObserver && d.querySelector('.content')) new ResizeObserver(soon).observe(d.querySelector('.content')); if (d.fonts && d.fonts.ready) d.fonts.ready.then(function () { Array.prototype.forEach.call(d.querySelectorAll(NAMES), function (h) { h._one = 0; }); dress(); });
  dress();
})();
