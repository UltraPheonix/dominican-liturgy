/* The sky over the Hours of the Office (Joseph, 25 Dec 2026: "Can you make the sun and the moon look nicer", "Maybe make it look a little more
   real"). It keeps the design of 17 Dec: the sun and the moon travel on their arc from Hour to Hour. Each Hour has its own picture of the same
   hills (art/sky, computed by tools/theme/sky.py); the sun or the moon stands where the light of that picture comes from. The moon is NASA's
   (Lunar Reconnaissance Orbiter), with the phase it has on the day that is open (Meeus, Astronomical Algorithms, ch. 48, the chief terms:
   right to a few hours). */
(function () {
  'use strict';
  var d = document, IW = 1200, IH = 760, BASE = new URL('art/sky/', d.baseURI).href;
  // where the light stands in the picture (tools/theme/sky.py SUN), and where it should stand on a wide and on a narrow head, in parts of width and height
  var SUN = {Laudes: [.30, .482, .30, .43, .30, .37], Prima: [.34, .37, .34, .37, .36, .36], Tertia: [.42, .30, .42, .34, .44, .35], Sexta: [.55, .25, .55, .31, .58, .33], Nona: [.68, .30, .68, .34, .72, .35],
    Vespera: [.72, .495, .72, .44, .76, .38], Completorium: [.34, .34, .36, .36, .30, .37], Matutinum: [.60, .27, .60, .33, .64, .35]};
  // the moon's elongation from the sun in degrees: 0 new, 90 first quarter, 180 full, 270 last quarter
  function moon(t) {
    var T = (t.getTime() / 864e5 + 2440587.5 - 2451545) / 36525, R = Math.PI / 180, s = function (x) { return Math.sin(x * R); };
    var D = 297.8501921 + 445267.1114034 * T, M = 357.5291092 + 35999.0502909 * T, N = 134.9633964 + 477198.8675055 * T;
    var e = D + 6.289 * s(N) - 2.1 * s(M) + 1.274 * s(2 * D - N) + .658 * s(2 * D) + .214 * s(2 * N) + .11 * s(D);
    return ((e % 360) + 360) % 360;
  }
  function disc(e) {
    // the lit part: the bright limb (right while the moon grows, left while it wanes), and the terminator as half an ellipse
    var k = Math.cos(e * Math.PI / 180), wax = e < 180, rx = Math.max(.01, Math.abs(k) * 51).toFixed(2);
    var lit = 'M0 -51A51 51 0 0 ' + (wax ? 1 : 0) + ' 0 51A' + rx + ' 51 0 0 ' + (wax ? (k > 0 ? 0 : 1) : (k > 0 ? 1 : 0)) + ' 0 -51Z';
    return '<svg class="sk-moon" viewBox="-54 -54 108 108"><defs><filter id="skt" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.6"/></filter>' +
      '<mask id="skm" maskUnits="userSpaceOnUse" x="-54" y="-54" width="108" height="108"><rect x="-54" y="-54" width="108" height="108" fill="#0d0d0d"/><path d="' + lit + '" fill="#fff" filter="url(#skt)"/></mask></defs>' +
      '<image href="' + BASE + 'moon.webp" x="-50" y="-50" width="100" height="100" mask="url(#skm)"/></svg>';
  }
  var last = '', hour = '', hero, pics, orb;
  function lay() {
    var S = SUN[hour], w = hero.clientWidth, h = hero.clientHeight; if (!S || !w || !h) return;
    var small = w < 600, s = Math.max(w / IW, h / IH) * (small ? 1.24 : 1), iw = IW * s, ih = IH * s, i = small ? 4 : 2;
    var x = Math.min(0, Math.max(w - iw, S[i] * w - S[0] * iw)), y = Math.min(0, Math.max(h - ih, S[i + 1] * h - S[1] * ih));
    var p = pics.lastChild; p.style.cssText = 'width:' + iw.toFixed(1) + 'px;height:' + ih.toFixed(1) + 'px;left:' + x.toFixed(1) + 'px;top:' + y.toFixed(1) + 'px';
    orb.style.transform = 'translate(' + (S[0] * iw + x).toFixed(1) + 'px,' + (S[1] * ih + y).toFixed(1) + 'px)';
  }
  // head: the head of the Hour; h: the Hour; day: YYYY-MM-DD
  window.OPSky = function (head, h, day) {
    if (!SUN[h]) return;
    if (!hero) {
      hero = head; var sky = hero.querySelector('.ph-osky'); sky.innerHTML = '<div class="sk-pics"></div><div class="sk-orb"><i class="sk-sun"></i><span class="sk-m"></span></div>';
      pics = sky.firstChild; orb = sky.lastChild; if (window.ResizeObserver) new ResizeObserver(lay).observe(hero); else addEventListener('resize', lay);
    }
    if (h !== hour) {
      var im = new Image(), old = [].slice.call(pics.children); im.alt = ''; im.decoding = 'async'; im.className = 'sk-in'; hour = h;
      im.onload = im.onerror = function () { im.classList.remove('sk-in'); setTimeout(function () { old.forEach(function (x) { x.remove(); }); }, 900); };
      im.src = BASE + h + '.webp'; pics.appendChild(im); if (!old.length) { orb.style.transition = 'none'; lay(); orb.offsetWidth; orb.style.transition = ''; } else lay();
    }
    var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(day || ''), t = m ? new Date(+m[1], m[2] - 1, +m[3], h === 'Matutinum' ? 2 : 21) : new Date(), e = moon(t), k = Math.round(e) + '';
    if (/^[MC]/.test(h) && k !== last) { last = k; var g = orb.querySelector('.sk-m'); g.innerHTML = disc(e); g.style.setProperty('--lit', ((1 - Math.cos(e * Math.PI / 180)) / 2).toFixed(2)); }
  };
  window.OPSky.moon = moon;
})();
