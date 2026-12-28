/* The front page of the Library (shelves.html, made by tools/library/build_home.py). On a computer the painting beside the list is that of the book
   under the pointer, and Saint Thomas in his study again when the pointer leaves the list. The Daily Ordo has the painting of the day. */
(function () {
  'use strict';
  var d = document, list = d.querySelector('.lh-l'), pic = d.querySelector('#lh .cov-pic'); if (!list || !pic || !window.matchMedia || !matchMedia('(hover: hover) and (min-width: 1000px)').matches) return;
  var ord = list.querySelector('a:not([data-p])'), f = window.OPDayPicture && OPDayPicture(window.OPPlace ? OPPlace.now() : new Date()); if (ord && f) ord.setAttribute('data-p', f + '|50% 30%');
  var made = {}, on = null;
  function show(a) {
    var p = a && (a.getAttribute('data-p') || '').split('|'), k = p && p[0], im = k && made[k];
    if (k && !im) {
      im = made[k] = d.createElement('img'); im.className = 'lh-pic'; im.alt = ''; im.style.objectPosition = p[1]; im.onload = function () { im._ok = 1; if (on === im) im.classList.add('on'); };
      im.src = 'art/pd/w/' + k + '.webp'; pic.appendChild(im);
    }
    if (on && on !== im) on.classList.remove('on');
    on = im || null; if (im && im._ok) im.classList.add('on');
  }
  [].forEach.call(list.querySelectorAll('a'), function (a) { a.addEventListener('pointerenter', function () { show(a); }); a.addEventListener('focus', function () { show(a); }); });
  list.addEventListener('pointerleave', function () { show(null); }); list.addEventListener('focusout', function (e) { if (!list.contains(e.relatedTarget)) show(null); });
})();
