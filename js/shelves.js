/* The front page of the Library (shelves.html): the browser's own bar takes the dark of the page. */
(function () {
  'use strict';
  var m = document.querySelector('meta[name="theme-color"]'), c = '#100d0b';
  function bar() { if (m.getAttribute('content') !== c) m.setAttribute('content', c); }
  if (m && window.MutationObserver) { bar(); new MutationObserver(bar).observe(m, {attributes: true}); }
})();
