/* The sky over the Hours of the Office (Joseph, 25 Dec 2026: "Can you make the sun and the moon look nicer", "Maybe make it look a little more
   real", "Make the sun and moon look ablsoutely stunning"). It keeps the design of 17 Dec: the sun and the moon travel on their arc from Hour to
   Hour. Each Hour has its own picture of the same lake and hills (art/sky, computed as light by tools/theme/sky.py); the sun stands in the
   picture itself, and a likeness of it crosses the sky when the Hour changes. The moon is NASA's (Lunar Reconnaissance Orbiter), with the phase
   it has on the day that is open (Meeus, Astronomical Algorithms, ch. 48, the chief terms: right to a few hours); what it lights (clouds,
   haze, the path on the water) is a second picture laid over the first, as strong as the moon is full. */
(function () {
  'use strict';
  var d = document, IW = 1920, IH = 1216, BASE = new URL('art/sky/', d.baseURI).href;
  // where the light stands in the picture (tools/theme/sky.py SUN), and where it should stand on a wide and on a narrow head, in parts of width and height
  var SUN = {Laudes: [.30, .482, .30, .43, .30, .37], Prima: [.34, .37, .36, .37, .36, .36], Tertia: [.42, .30, .42, .34, .44, .35], Sexta: [.55, .25, .55, .31, .58, .33], Nona: [.68, .30, .68, .34, .72, .35],
    Vespera: [.72, .487, .72, .43, .76, .37], Completorium: [.34, .34, .38, .37, .32, .375], Matutinum: [.60, .27, .62, .36, .62, .375]};
  // the moon's elongation from the sun in degrees: 0 new, 90 first quarter, 180 full, 270 last quarter
  function moon(t) {
    var T = (t.getTime() / 864e5 + 2440587.5 - 2451545) / 36525, R = Math.PI / 180, s = function (x) { return Math.sin(x * R); };
    var D = 297.8501921 + 445267.1114034 * T, M = 357.5291092 + 35999.0502909 * T, N = 134.9633964 + 477198.8675055 * T;
    var e = D + 6.289 * s(N) - 2.1 * s(M) + 1.274 * s(2 * D - N) + .658 * s(2 * D) + .214 * s(2 * N) + .11 * s(D);
    return ((e % 360) + 360) % 360;
  }
  var nth = 0;
  function disc(e, dark) {   // dark: the night behind its unlit side
    // the lit part: the bright limb (right while the moon grows, left while it wanes), and the terminator as half an ellipse
    nth++; var k = Math.cos(e * Math.PI / 180), wax = e < 180, rx = Math.max(.01, Math.abs(k) * 51).toFixed(2);
    var lit = 'M0 -51A51 51 0 0 ' + (wax ? 1 : 0) + ' 0 51A' + rx + ' 51 0 0 ' + (wax ? (k > 0 ? 0 : 1) : (k > 0 ? 1 : 0)) + ' 0 -51Z';
    return '<svg class="sk-moon" viewBox="-54 -54 108 108"><defs><filter id="skt' + nth + '" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.6"/></filter>' +
      '<mask id="skm' + nth + '" maskUnits="userSpaceOnUse" x="-54" y="-54" width="108" height="108"><rect x="-54" y="-54" width="108" height="108" fill="#0d0d0d"/><path d="' + lit + '" fill="#fff" filter="url(#skt' + nth + ')"/></mask></defs>' +
      '<circle r="49.4" fill="' + dark + '" opacity=".93"/><image href="' + BASE + 'moon.webp" x="-50" y="-50" width="100" height="100" mask="url(#skm' + nth + ')"/></svg>';
  }
  // ---- the sky alive (Joseph, 25 Dec 2026: "add some animations to the sky for the office which make it even more beautiful", "I want people to
  // feel relaxed after they use it"): the clouds pass slowly, the light moves on the water, the stars twinkle, now and then one falls. One small
  // program on the device's graphics chip moves the picture that is there already; nothing is drawn while the sky is out of sight, and not at all
  // when Settings > Animations is off or the device asks for less motion.
  var VS = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  var FS = ['precision highp float;uniform sampler2D A,L,M;uniform vec4 R;uniform vec2 S;uniform vec3 G;uniform float T,N,F,W,Z;',
    'float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}',
    'float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}',
    'vec3 pic(vec2 u){vec3 c=texture2D(A,u).rgb;if(N>.5){vec3 l=texture2D(L,u).rgb*F;c=1.-(1.-c)*(1.-l);}return c;}',
    'void main(){vec2 p=vec2(gl_FragCoord.x,Z-gl_FragCoord.y)/W,u=(p-R.xy)/R.zw;vec4 m=texture2D(M,u);vec3 c;float d=distance(u*vec2(1.58,1.),S*vec2(1.58,1.));',
    // the clouds: the same picture seen a little further on, twice, the one fading into the other, so that they pass and never jump
    'if(m.g>.004){float k=(.56-u.y)/.56;',
    'if(N<.5){float q=T/36.,a=fract(q),b=fract(q+.5),w=abs(1.-2.*a),v=.058*(.25+k)*smoothstep(.035,.17,d)*smoothstep(0.,.16,k);vec2 e=vec2(v,v*.10);',
    'c=mix(pic(u-e*(a-.5)),pic(u-e*(b-.5)),w);',
    'float g=atan(u.y-S.y,(u.x-S.x)*1.58);c*=1.+.075*(n(vec2(g*7.,T*.10))-.5)*exp(-d*3.2)*smoothstep(.03,.10,d);c+=G*.030*sin(T*.42)*exp(-d*7.);}',
    'else{c=pic(u);vec3 b=.25*(pic(u+vec2(.0035,0.))+pic(u-vec2(.0035,0.))+pic(u+vec2(0.,.0055))+pic(u-vec2(0.,.0055)));vec3 s=max(c-b,0.);vec2 g=floor(u*vec2(150.,95.));float r=h(g);',
    'float t=.5+.5*sin(T*(.5+1.7*r)+r*40.);c=c+s*(1.5*t*t-.55)*step(.25,r)*smoothstep(.10,.20,d);',
    // a falling star, at the most three in a minute
    'float z=T/23.+.35,f=floor(z),l=fract(z)*23.;if(l<1.5){vec2 o=vec2(.12+.72*h(vec2(f,3.1)),.05+.16*h(vec2(f,7.7)));vec2 y=normalize(vec2(h(vec2(f,1.3))>.5?1.:-1.,.42));vec2 e=(u-o)*vec2(1.58,1.);float x=dot(e,y),j=abs(dot(e,vec2(-y.y,y.x))),H=l*.30,B=smoothstep(H-.13,H,x)*step(x,H);c+=vec3(.95,.97,1.)*B*exp(-j*j*2.4e6*.35)*smoothstep(0.,.18,l)*smoothstep(1.4,.7,l)*step(0.,x);}}',
    '}else c=pic(u);',
    // the lake: ripples small and close far off, long and slow near by, and the glitter under the light
    'if(m.r>.004){float q=clamp((u.y-.588)/.17,0.,1.),z=1./(.05+q);vec2 g=vec2(u.x*52.*(.35+z*.10),z*13.);float a=n(g+vec2(T*.10,T*.55)),b=n(g*vec2(2.3,1.9)+vec2(-T*.16,T*.85));',
    'vec2 e=vec2((a-.5)*.015+(b-.5)*.007,(b-.5)*.015)*(.24+q);vec2 v=u+e;if(texture2D(M,v).r<.6)v=u;vec3 w=pic(v);',
    'float y=exp(-pow((u.x-S.x)/(.014+.105*q),2.));float s=pow(n(vec2(u.x*340.*(.3+z*.045),z*62.+T*1.5))*n(vec2(u.x*190.*(.3+z*.045)+T*.7,z*37.-T*1.1)),3.);w+=G*s*y*(N>.5?1.1*F:1.5);c=mix(c,w,m.r);}',
    'gl_FragColor=vec4(c,1.);}'].join('\n');
  var live = null;
  function calm() { try { if (localStorage.getItem('anim') === 'off') return true; } catch (e) {} return matchMedia('(prefers-reduced-motion: reduce)').matches; }
  function Live() {
    var c = d.createElement('canvas'), g = c.getContext('webgl', {alpha: false, antialias: false, powerPreference: 'low-power', depth: false, stencil: false}); if (!g) return null;
    var hp = g.getShaderPrecisionFormat(g.FRAGMENT_SHADER, g.HIGH_FLOAT); if (!hp || !hp.precision) return null;
    var P = g.createProgram(); [[g.VERTEX_SHADER, VS], [g.FRAGMENT_SHADER, FS]].forEach(function (x) { var s = g.createShader(x[0]); g.shaderSource(s, x[1]); g.compileShader(s); if (!g.getShaderParameter(s, g.COMPILE_STATUS)) { if (window.console) console.warn('sky', g.getShaderInfoLog(s)); P.bad = 1; } g.attachShader(P, s); });
    if (P.bad) return null; g.linkProgram(P); if (!g.getProgramParameter(P, g.LINK_STATUS)) return null; g.useProgram(P);
    g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.bindAttribLocation(P, 0, 'a'); var al = g.getAttribLocation(P, 'a'); g.enableVertexAttribArray(al); g.vertexAttribPointer(al, 2, g.FLOAT, false, 0, 0);
    var U = {}; 'A L M R S G T N F W Z'.split(' ').forEach(function (k) { U[k] = g.getUniformLocation(P, k); }); g.uniform1i(U.A, 0); g.uniform1i(U.L, 1); g.uniform1i(U.M, 2);
    var tex = [0, 1, 2].map(function (i) { var t = g.createTexture(); g.activeTexture(g.TEXTURE0 + i); g.bindTexture(g.TEXTURE_2D, t); [[g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE], [g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR]].forEach(function (x) { g.texParameteri(g.TEXTURE_2D, x[0], x[1]); }); g.texImage2D(g.TEXTURE_2D, 0, g.RGB, 1, 1, 0, g.RGB, g.UNSIGNED_BYTE, new Uint8Array([0, 0, 0])); return t; });
    function put(i, im) { g.activeTexture(g.TEXTURE0 + i); g.bindTexture(g.TEXTURE_2D, tex[i]); g.texImage2D(g.TEXTURE_2D, 0, g.RGB, g.RGB, g.UNSIGNED_BYTE, im); }
    var mask = new Image(), ready = 0, seen = true, raf = 0, lastT = 0, t0 = performance.now() - 9000, me = {el: c, on: false}; c.className = 'sk-live'; c.setAttribute('aria-hidden', 'true');
    mask.onload = function () { put(2, mask); ready = 1; wake(); }; mask.src = BASE + 'mask.webp';
    function draw(now) {
      raf = 0; if (!me.on || !ready || !seen || d.hidden || calm()) { if (calm()) c.classList.remove('on'); return; }
      if (now - lastT >= 30) { lastT = now; g.uniform1f(U.T, (now - t0) / 1000); g.drawArrays(g.TRIANGLES, 0, 3); if (!c.classList.contains('on')) c.classList.add('on'); }   // (some thirty pictures a second: enough for slow things, and easy on the battery)
      raf = requestAnimationFrame(draw);
    }
    function wake() { if (!raf && me.on) raf = requestAnimationFrame(draw); }
    if (window.IntersectionObserver) new IntersectionObserver(function (e) { seen = e[0].isIntersecting; wake(); }).observe(hero);
    d.addEventListener('visibilitychange', wake); c.addEventListener('webglcontextlost', function (e) { e.preventDefault(); me.on = false; c.classList.remove('on'); });
    me.place = function (x, y, w, h) {
      var q = Math.min(window.devicePixelRatio || 1, hero.clientWidth < 600 ? 2 : 1.6), cw = Math.round(hero.clientWidth * q), ch = Math.round(hero.clientHeight * q);
      if (c.width !== cw || c.height !== ch) { c.width = cw; c.height = ch; g.viewport(0, 0, cw, ch); } g.uniform4f(U.R, x, y, w, h); g.uniform1f(U.W, q); g.uniform1f(U.Z, ch); wake();
    };
    me.show = function (h, imgs, lit) {
      put(0, imgs[0]); if (imgs[1]) put(1, imgs[1]); var S = SUN[h], G = /^[MC]/.test(h) ? [.85, .9, 1] : h === 'Laudes' ? [1, .78, .42] : h === 'Vespera' ? [1, .66, .30] : h === 'Prima' ? [1, .93, .78] : [1, 1, .97];
      g.uniform2f(U.S, S[0], S[1]); g.uniform3f(U.G, G[0], G[1], G[2]); g.uniform1f(U.N, imgs[1] ? 1 : 0); g.uniform1f(U.F, +lit); me.on = true; wake();
    };
    me.lit = function (v) { g.uniform1f(U.F, +v); wake(); };
    me.hide = function () { me.on = false; c.classList.remove('on'); };
    return me;
  }
  var last = '', hour = '', shine = 1, gone, hero, pics, orb;
  function lay() {
    var S = SUN[hour], w = hero.clientWidth, h = hero.clientHeight; if (!S || !w || !h) return;
    var small = w < 600, s = Math.max(w / IW, h / IH) * (small ? 1.24 : 1), iw = IW * s, ih = IH * s, i = small ? 4 : 2;
    var x = Math.min(0, Math.max(w - iw, S[i] * w - S[0] * iw)), y = Math.min(0, Math.max(h - ih, S[i + 1] * h - S[1] * ih));
    var p = pics.lastChild; p.style.cssText = '--lit:' + shine + ';width:' + iw.toFixed(1) + 'px;height:' + ih.toFixed(1) + 'px;left:' + x.toFixed(1) + 'px;top:' + y.toFixed(1) + 'px';
    if (live) live.place(x, y, iw, ih);
    orb.style.transform = 'translate(' + (S[0] * iw + x).toFixed(1) + 'px,' + (S[1] * ih + y).toFixed(1) + 'px)';
  }
  // head: the head of the Hour; h: the Hour; day: YYYY-MM-DD
  window.OPSky = function (head, h, day) {
    if (!SUN[h]) return;
    if (!hero) {
      hero = head; var sky = hero.querySelector('.ph-osky'); sky.innerHTML = '<div class="sk-pics"></div><div class="sk-orb"><i class="sk-sun"></i><span class="sk-m"></span></div>';
      pics = sky.firstChild; orb = sky.lastChild; if (!calm()) { try { live = Live(); } catch (e) { live = null; } if (live) sky.insertBefore(live.el, orb); }
       if (window.ResizeObserver) new ResizeObserver(lay).observe(hero); else addEventListener('resize', lay);
    }
    // the moon of that night
    var night = h === 'Matutinum' || h === 'Completorium', m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(day || ''), t = m ? new Date(+m[1], m[2] - 1, +m[3], h === 'Matutinum' ? 2 : 21) : new Date(), e = moon(t), k = Math.round(e) + h;
    if (night && k !== last) { last = k; shine = ((1 - Math.cos(e * Math.PI / 180)) / 2).toFixed(2); var g = orb.querySelector('.sk-m'); g.innerHTML = disc(e, h === 'Matutinum' ? '#111b3b' : '#231d45'); g.style.setProperty('--lit', shine); g.style.setProperty('--dark', Math.pow(shine, 1.6).toFixed(2)); g.style.setProperty('--dir', (e < 180 ? 90 : 270) - (h === 'Matutinum' ? 0 : 24) + 'deg'); if (h === hour) { lay(); if (live) live.lit(shine); } }
    if (h === hour) return;
    if (live) live.hide();
    var p = d.createElement('div'), old = [].slice.call(pics.children), first = !old.length, n = 0, imgs = [], src = [h].concat(night ? [h + '-moon'] : []); p.className = 'sk-pic sk-in'; hour = h;
    src.forEach(function (f, i) {
      var im = new Image(); im.alt = ''; im.decoding = 'async'; if (i) im.className = 'sk-lit'; im.src = BASE + f + '.webp'; p.appendChild(im); imgs.push(im);
      im.onload = im.onerror = function () { if (++n === src.length) { p.classList.remove('sk-in'); if (live && h === hour) setTimeout(function () { if (h === hour && imgs[0].naturalWidth) live.show(h, imgs, shine); }, first ? 60 : 1000); setTimeout(function () { old.forEach(function (x) { x.remove(); }); }, 1100); } };
    });
    pics.appendChild(p);
    if (first) { orb.style.transition = 'none'; lay(); orb.offsetWidth; orb.style.transition = ''; return; }
    orb.classList.add('sk-go'); lay(); clearTimeout(gone); gone = setTimeout(function () { orb.classList.remove('sk-go'); }, 1500);
  };
  window.OPSky.moon = moon;
  // the same moon in small, on a card that leads to a night Hour (Joseph, 25 Dec 2026: "Can the moon be in the correct phase of each day?")
  window.OPSky.mini = function (card, h, t) {
    if (h !== 'Matutinum' && h !== 'Completorium') return;
    var e = moon(new Date(t.getFullYear(), t.getMonth(), t.getDate(), h === 'Matutinum' ? 2 : 21)), i = d.createElement('i'); i.className = 'sk-mini'; i.setAttribute('aria-hidden', 'true'); i.setAttribute('data-e', Math.round(e));
    i.innerHTML = disc(e, h === 'Matutinum' ? '#111b3b' : '#231d45'); i.style.setProperty('--lit', ((1 - Math.cos(e * Math.PI / 180)) / 2).toFixed(2)); if (h === 'Completorium') i.style.setProperty('--turn', '-24deg');
    card.appendChild(i);
  };
})();
