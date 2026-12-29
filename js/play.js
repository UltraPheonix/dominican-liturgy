/* Chant player (Joseph, 4 Dec 2026: "add an option to play the chants using a tone, you should be able to adjust the key it
   plays in, and the dialogue box should fit the theme of the website too").
   Every chant on the site is drawn by exsurge (js/exsurge.min.js), which already works out the pitch of each note. This file
   wraps exsurge's drawing so that each drawn score keeps its notes; a play button then sounds them with the Web Audio API
   (no recording, no download) and lights each note as it sounds. Nothing here changes how a chant is drawn.
   Settings kept on this device: playKey (semitones from the comfortable key), playSpeed, playSound, playBtns ('0' hides). */
(function () {
  'use strict';
  if (!window.exsurge || !exsurge.ChantScore) return;
  var d = document, html = d.documentElement;

  // ---------------------------------------------------------------- 1. every drawn score keeps its notes
  var proto = exsurge.ChantScore.prototype, orig = proto.createSvgNodeForEachLine;
  if (orig && !orig.__op) {
    proto.createSvgNodeForEachLine = function () {
      var lines = orig.apply(this, arguments);
      try { tag(this, lines); } catch (e) {}
      return lines;
    };
    proto.createSvgNodeForEachLine.__op = true;
  }
  var seq = 0, gk = 0, gs = 0;   // the numbers run on across scores, so that several scores can play as one (a psalm)
  function tag(score, lines) {
    var list = (lines && lines.length !== undefined) ? lines : [lines], id = ++seq;
    // each syllable (the words under a neume) is numbered too: it is lit with its notes
    var syl = -1;
    (score.notations || []).forEach(function (n) {
      if (!n || !n.notes || isCustos(n)) return;
      if (n.lyrics && n.lyrics.length) { syl = ++gs; n.lyrics.forEach(function (l) { if (l) l.__ps = syl; }); }
      n.notes.forEach(function (note) { if (note.__pi == null) note.__pi = gk++; note.__syl = syl; });
    });
    Array.prototype.forEach.call(list, function (svg) {
      if (!svg || !svg.setAttribute) return;
      svg.__pscore = score; svg.setAttribute('data-ps', id);
      // a note's glyph (<use>) knows its note: the class goes with it when the pages copy the glyph in (js/app.js, js/chant.js)
      Array.prototype.forEach.call(svg.querySelectorAll('*'), function (el) {
        var s = el.source;
        if (!s || /\bp[nw]\b/.test(el.getAttribute('class') || '')) return;
        if (s.__pi != null && s.pitch) el.setAttribute('class', ((el.getAttribute('class') || '') + ' pn pn' + s.__pi).trim());
        else if (s.__ps != null && el.tagName.toLowerCase() === 'text') el.setAttribute('class', ((el.getAttribute('class') || '') + ' pw pw' + s.__ps).trim());
      });
    });
    soon();
  }
  function isCustos(n) { var c = n.constructor && n.constructor.name; return c === 'Custos' || n.isCustos; }

  // ---------------------------------------------------------------- 2. the notes as a timeline
  // durations in pulses: a punctum is one; a dot (mora) doubles it; an episema lengthens it; a liquescent is lighter.
  // The bars are breaths, longer at the larger bars, and the note before a bar is drawn out a little.
  var BAR = {QuarterBar: 0.45, Virgula: 0.35, HalfBar: 0.9, FullBar: 1.4, DoubleBar: 2.2, DominicanBar: 0.9};
  function timeline(score) {
    var scores = Array.isArray(score) ? score : [score], ev = [], t = 0, last = null;
    scores.forEach(function (sc, si) {
    if (si) t += 0.6;   // between verses: a breath more than the double bar that ends each one
    (sc.notations || []).forEach(function (n) {
      if (!n) return;
      var name = n.constructor && n.constructor.name;
      if (BAR[name] != null || n.isDivider) {
        var r = BAR[name] != null ? BAR[name] : 0.9;
        if (last) { var add = last.d * (r >= 2 ? 0.45 : r >= 0.9 ? 0.2 : 0.08); last.d += add; t += add; }
        t += r; last = null; return;
      }
      if (!n.notes || isCustos(n)) return;
      n.notes.forEach(function (note, i) {
        if (!note.pitch || typeof note.pitch.toInt !== 'function') return;
        var dur = 1;
        if (note.morae && note.morae.length) dur *= 1.9;
        if (note.episemata && note.episemata.length) dur *= 1.45;
        if (note.liquescent) dur *= 0.7;
        var e = {t: t, d: dur, m: note.pitch.toInt(), pi: note.__pi, syl: note.__syl, first: i === 0};
        ev.push(e); t += dur; last = e;
      });
    });
    });
    // a note repeated at the same pitch (distropha, tristropha) is struck again: a short breath between them
    for (var i = 0; i < ev.length - 1; i++) ev[i].rep = ev[i + 1].m === ev[i].m;
    return {ev: ev, len: t};
  }

  // ---------------------------------------------------------------- 3. settings
  function get(k, dflt) { try { var v = localStorage.getItem(k); return v == null || v === '' ? dflt : v; } catch (e) { return dflt; } }
  function put(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  var SPEEDS = [['slow', 'Slow', 0.5], ['mod', 'Normal', 0.38], ['lively', 'Fast', 0.29]];
  var SOUNDS = [['organ', 'Organ'], ['flute', 'Flute'], ['pure', 'Tone']];
  var NAMES = ['C', 'D♭', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'A♭', 'A', 'B♭', 'B'];
  function noteName(midi) { return NAMES[((midi % 12) + 12) % 12]; }
  function speed() { var s = get('playSpeed', 'mod'); for (var i = 0; i < SPEEDS.length; i++) if (SPEEDS[i][0] === s) return SPEEDS[i][2]; return 0.38; }
  function keyShift() { var v = parseInt(get('playKey', '0'), 10); return isFinite(v) ? Math.max(-12, Math.min(12, v)) : 0; }
  // the comfortable key: the middle of the chant's range sung around G below middle C (a men's choir; raise the key for
  // higher voices). exsurge's pitches count from C, as MIDI does, but an octave apart: the base puts them in place.
  function baseShift(ev) {
    var lo = 1e9, hi = -1e9;
    ev.forEach(function (e) { lo = Math.min(lo, e.m); hi = Math.max(hi, e.m); });
    if (!ev.length) return 0;
    return Math.round(55 - (lo + hi) / 2);
  }

  // ---------------------------------------------------------------- 4. sound (Web Audio)
  var ac = null, master = null, waves = {};
  function audio() {
    if (!ac) {
      var AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return null;
      // on the iPhone, play even with the ring switch on silent (Safari 16.4 and later)
      try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch (e) {}
      ac = new AC();
      var comp = ac.createDynamicsCompressor();
      comp.threshold.value = -18; comp.ratio.value = 3;
      master = ac.createGain(); master.gain.value = 0.7;
      var warm = ac.createBiquadFilter(); warm.type = 'lowpass'; warm.frequency.value = 3200; warm.Q.value = 0.3;
      master.connect(warm); warm.connect(comp); comp.connect(ac.destination);
    }
    if (ac.state === 'suspended') ac.resume();
    return ac;
  }
  // the timbres, as the strength of each harmonic: a soft principal (organ), a flute, and the plain sine
  var PARTIALS = {organ: [0, 1, 0.42, 0.24, 0.12, 0.07, 0.04, 0.025, 0.015], flute: [0, 1, 0.16, 0.05, 0.02], pure: [0, 1]};
  function wave(kind) {
    if (waves[kind]) return waves[kind];
    var p = PARTIALS[kind] || PARTIALS.pure, real = new Float32Array(p.length), imag = new Float32Array(p);
    return (waves[kind] = ac.createPeriodicWave(real, imag));
  }
  function hz(midi) { return 440 * Math.pow(2, (midi - 69) / 12); }
  function voice(midi, at, dur, kind, vol) {
    var o = ac.createOscillator(), g = ac.createGain(), f = hz(midi);
    o.setPeriodicWave(wave(kind)); o.frequency.value = f;
    var nodes = [o];
    if (kind === 'flute' || kind === 'organ') {   // a breath of movement: a slow, very slight vibrato (flute) or chorus (organ)
      var lfo = ac.createOscillator(), lg = ac.createGain();
      lfo.frequency.value = kind === 'flute' ? 5 : 0.7; lg.gain.value = f * (kind === 'flute' ? 0.0035 : 0.0012);
      lfo.connect(lg); lg.connect(o.frequency); lfo.start(at); lfo.stop(at + dur + 0.3); nodes.push(lfo);
    }
    var a = kind === 'flute' ? 0.05 : 0.025, rel = kind === 'pure' ? 0.06 : 0.09, peak = (vol || 1) * (kind === 'pure' ? 0.42 : 0.3);
    g.gain.setValueAtTime(0.0001, at);
    g.gain.exponentialRampToValueAtTime(peak, at + a);
    g.gain.setValueAtTime(peak * 0.92, at + Math.max(a, dur - rel * 0.2));
    g.gain.exponentialRampToValueAtTime(0.0001, at + dur + rel);
    o.connect(g); g.connect(master);
    o.start(at); o.stop(at + dur + rel + 0.05);
    return nodes;
  }

  // ---------------------------------------------------------------- 5. playing
  var cur = null;   // {box, score, tl, at (ac time of pulse 0), from (pulse), playing, nodes, raf, sched}
  function pulseNow() { return cur.playing ? (ac.currentTime - cur.at) / speed() : cur.from; }
  // the moment the ear hears now: Joseph, 5 Dec 2026, "make sure that note highlighted is the one being played". What is
  // sent to the speakers is heard later by the output latency (a little on a phone, much more over Bluetooth), so the red
  // note goes by the time the browser says is coming out of the speakers, not the time it was scheduled.
  function heardTime() {
    try {
      if (ac.getOutputTimestamp) {
        var ts = ac.getOutputTimestamp();
        if (ts && ts.contextTime > 0 && ts.performanceTime > 0) return ts.contextTime + (performance.now() - ts.performanceTime) / 1000;
      }
    } catch (e) {}
    return ac.currentTime - (ac.outputLatency || 0) - (ac.baseLatency || 0);
  }
  function pulseHeard() { return cur.playing ? Math.max(cur.from, (heardTime() - cur.at) / speed()) : cur.from; }
  function schedule() {
    if (!cur || !cur.playing) return;
    var sp = speed(), until = ac.currentTime + 0.6, kind = get('playSound', 'organ'), sh = baseShift(cur.tl.ev) + keyShift();
    while (cur.next < cur.tl.ev.length) {
      var e = cur.tl.ev[cur.next], at = cur.at + e.t * sp;
      if (at > until) break;
      if (at >= ac.currentTime - 0.02) {
        var len = e.d * sp * (e.rep ? 0.82 : 0.97);
        cur.nodes = cur.nodes.concat(voice(e.m + sh, Math.max(at, ac.currentTime), len, kind, e.first ? 1 : 0.94));
      }
      cur.next++;
    }
  }
  function start(fromPulse) {
    if (!cur || !audio()) return;
    stopSound();
    cur.from = Math.max(0, Math.min(fromPulse || 0, cur.tl.len));
    if (cur.from >= cur.tl.len - 0.01) cur.from = 0;
    cur.at = ac.currentTime + 0.08 - cur.from * speed();
    cur.next = 0;
    while (cur.next < cur.tl.ev.length && cur.tl.ev[cur.next].t < cur.from - 0.001) cur.next++;
    cur.playing = true;
    schedule();
    cur.sched = setInterval(schedule, 120);
    tick();
    paint();
  }
  function stopSound() {
    if (!cur) return;
    clearInterval(cur.sched); cur.sched = null;
    cancelAnimationFrame(cur.raf);
    var now = ac ? ac.currentTime : 0;
    (cur.nodes || []).forEach(function (n) { try { n.stop(now + 0.03); } catch (e) {} });
    cur.nodes = [];
  }
  function pause() { if (!cur || !cur.playing) return; cur.from = pulseHeard(); cur.playing = false; stopSound(); paint(); }
  function toggle() { if (!cur) return; if (cur.playing) pause(); else start(cur.from); }
  function restart() { if (!cur) return; light(null); start(0); }
  // the first note alone, held: the pitch to start on, as from a pitch pipe
  function giveNote() {
    if (!cur || !audio() || !cur.tl.ev.length) return;
    if (cur.playing) pause();
    var e = cur.tl.ev[0];
    voice(e.m + baseShift(cur.tl.ev) + keyShift(), ac.currentTime + 0.05, 1.8, get('playSound', 'organ'), 1);
    flash(ui.give);
  }

  // the note that sounds is drawn in red, and the page follows it
  var lit = [], userScrolled = 0;
  addEventListener('wheel', function () { userScrolled = Date.now(); }, {passive: true});
  addEventListener('touchmove', function () { userScrolled = Date.now(); }, {passive: true});
  function light(e) {
    lit.forEach(function (n) { n.classList.remove('pl-on'); }); lit = [];
    if (!e || !cur) return;
    lit = Array.prototype.slice.call(cur.box.querySelectorAll('.pn' + e.pi + (e.syl >= 0 ? ', .pw' + e.syl : '')));
    lit.forEach(function (n) { n.classList.add('pl-on'); });
    var ln = lit[0] && lit[0].closest('.line');
    if (ln && Date.now() - userScrolled > 2500) {
      var r = ln.getBoundingClientRect(), dock = ui.box.getBoundingClientRect(), top = 90, bottom = Math.min(innerHeight, dock.top) - 16;
      if (r.top < top || r.bottom > bottom) {
        var y = scrollY + r.top - Math.max(top, (bottom - top) * 0.3);
        scrollTo({top: y, behavior: html.classList.contains('no-anim') ? 'auto' : 'smooth'});
      }
    }
  }
  function tick() {
    if (!cur) return;
    var p = pulseHeard(), raw = cur.playing ? (heardTime() - cur.at) / speed() : p;
    if (cur.playing && !cur.box.isConnected) { close(); return; }
    var ev = cur.tl.ev, e = null;
    for (var i = Math.max(0, cur.next - 16); i < ev.length && ev[i].t <= raw + 1e-6; i++) e = ev[i];
    if (e && (raw > e.t + e.d || raw < cur.from - 1e-6)) e = null;   // nothing red until its sound is heard
    if (e !== cur.lit) { cur.lit = e; light(e); }
    progress(p);
    if (cur.playing && p >= cur.tl.len + 0.4) { cur.playing = false; cur.from = 0; stopSound(); light(null); paint(); progress(0); return; }
    if (cur.playing) cur.raf = requestAnimationFrame(tick);
  }

  // ---------------------------------------------------------------- 6. the player
  function el(tag, attrs, kids) {
    var e = d.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { if (attrs[k] == null) return; if (k === 'text') e.textContent = attrs[k]; else if (k === 'html') e.innerHTML = attrs[k]; else e.setAttribute(k, attrs[k]); });
    (kids || []).forEach(function (c) { if (c != null) e.appendChild(typeof c === 'string' ? d.createTextNode(c) : c); });
    return e;
  }
  var I = {
    play: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.6v12.8c0 .8.9 1.3 1.6.8l9.7-6.4c.6-.4.6-1.2 0-1.6L9.6 4.8C8.9 4.3 8 4.8 8 5.6z" fill="currentColor"/></svg>',
    pause: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6.5" y="5" width="4" height="14" rx="1.2" fill="currentColor"/><rect x="13.5" y="5" width="4" height="14" rx="1.2" fill="currentColor"/></svg>',
    again: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.5 12a7.5 7.5 0 1 0 2.3-5.4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path d="M4 3.8v4.6h4.6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    note: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 17.5V5.2l8-1.7v11.8" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><ellipse cx="7.6" cy="17.6" rx="2.6" ry="2" fill="currentColor"/><ellipse cx="15.6" cy="15.6" rx="2.6" ry="2" fill="currentColor"/></svg>',
    x: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.5 6.5l11 11M17.5 6.5l-11 11" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    smallPause: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="7.5" y="6" width="3.2" height="12" rx="1" fill="currentColor"/><rect x="13.3" y="6" width="3.2" height="12" rx="1" fill="currentColor"/></svg>',
    small: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6.4v11.2c0 .7.8 1.1 1.4.7l8.4-5.6c.5-.3.5-1.1 0-1.4l-8.4-5.6C9.8 5.3 9 5.7 9 6.4z" fill="currentColor"/></svg>'
  };
  var ui = null;
  function seg(key, opts, dflt, onSet) {
    var g = el('div', {class: 'pl-seg', role: 'radiogroup'}), v = get(key, dflt);
    opts.forEach(function (o) {
      var b = el('button', {type: 'button', role: 'radio', 'aria-checked': String(v === o[0]), class: v === o[0] ? 'on' : null, text: o[1]});
      b.addEventListener('click', function () {
        Array.prototype.forEach.call(g.children, function (x) { x.classList.remove('on'); x.setAttribute('aria-checked', 'false'); });
        b.classList.add('on'); b.setAttribute('aria-checked', 'true'); put(key, o[0]); if (onSet) onSet(o[0]);
      });
      g.appendChild(b);
    });
    return g;
  }
  function build() {
    if (ui) return ui;
    ui = {};
    ui.kind = el('span', {class: 'pl-kind'});
    ui.title = el('span', {class: 'pl-title'});
    ui.x = el('button', {type: 'button', class: 'pl-ibtn pl-x', 'aria-label': 'Close the player', html: I.x});
    ui.again = el('button', {type: 'button', class: 'pl-ibtn', 'aria-label': 'From the beginning', title: 'From the beginning', html: I.again});
    ui.play = el('button', {type: 'button', class: 'pl-play', 'aria-label': 'Play', html: I.play});
    ui.give = el('button', {type: 'button', class: 'pl-ibtn', 'aria-label': 'Give the first note', title: 'Give the first note', html: I.note});
    ui.fill = el('div', {class: 'pl-fill'});
    ui.knob = el('div', {class: 'pl-knob'});
    ui.track = el('div', {class: 'pl-track', role: 'slider', tabindex: '0', 'aria-label': 'Place in the chant', 'aria-valuemin': '0', 'aria-valuemax': '100'}, [ui.fill, ui.knob]);
    ui.t0 = el('span', {class: 'pl-time'}); ui.t1 = el('span', {class: 'pl-time pl-time-r'});
    ui.down = el('button', {type: 'button', class: 'pl-step', 'aria-label': 'Lower the key a semitone', text: '−'});
    ui.up = el('button', {type: 'button', class: 'pl-step', 'aria-label': 'Raise the key a semitone', text: '+'});
    ui.keyName = el('b', {class: 'pl-keyname'});
    ui.keySub = el('small', {class: 'pl-keysub'});
    ui.key = el('div', {class: 'pl-key'}, [ui.down, el('div', {class: 'pl-keyval', 'aria-live': 'polite'}, [ui.keyName, ui.keySub]), ui.up]);
    ui.speed = seg('playSpeed', SPEEDS, 'mod', function () { if (cur && cur.playing) { var p = pulseNow(); start(p); } else progress(cur ? cur.from : 0); });
    ui.sound = seg('playSound', SOUNDS, 'organ', function () { if (cur && cur.playing) start(pulseNow()); });
    ui.box = el('div', {class: 'pl', role: 'dialog', 'aria-label': 'Chant player', hidden: 'hidden'}, [
      el('div', {class: 'pl-head'}, [el('div', {class: 'pl-name'}, [ui.kind, ui.title]), ui.x]),
      el('div', {class: 'pl-main'}, [
        el('div', {class: 'pl-ctl'}, [ui.again, ui.play, ui.give]),
        el('div', {class: 'pl-prog'}, [ui.track, el('div', {class: 'pl-times'}, [ui.t0, ui.t1])])]),
      el('div', {class: 'pl-opts'}, [
        el('div', {class: 'pl-opt'}, [el('span', {class: 'pl-lab', text: 'Key'}), ui.key]),
        el('div', {class: 'pl-opt'}, [el('span', {class: 'pl-lab', text: 'Speed'}), ui.speed]),
        el('div', {class: 'pl-opt'}, [el('span', {class: 'pl-lab', text: 'Sound'}), ui.sound])])]);
    d.body.appendChild(ui.box);
    ui.x.addEventListener('click', close);
    ui.play.addEventListener('click', toggle);
    ui.again.addEventListener('click', restart);
    ui.give.addEventListener('click', giveNote);
    ui.down.addEventListener('click', function () { setKey(keyShift() - 1); });
    ui.up.addEventListener('click', function () { setKey(keyShift() + 1); });
    // the place in the chant: drag or tap the line, or the arrow keys
    var drag = false;
    function seekAt(x) {
      var r = ui.track.getBoundingClientRect(), f = Math.max(0, Math.min(1, (x - r.left) / r.width));
      return f * cur.tl.len;
    }
    ui.track.addEventListener('pointerdown', function (e) { if (!cur) return; drag = true; ui.track.setPointerCapture(e.pointerId); cur.wasPlaying = cur.playing; pause(); cur.from = seekAt(e.clientX); progress(cur.from); });
    ui.track.addEventListener('pointermove', function (e) { if (drag && cur) { cur.from = seekAt(e.clientX); progress(cur.from); lightAt(cur.from); } });
    ui.track.addEventListener('pointerup', function () { if (!drag || !cur) return; drag = false; if (cur.wasPlaying) start(cur.from); else lightAt(cur.from); });
    ui.track.addEventListener('keydown', function (e) {
      if (!cur) return;
      var stepP = 5 / speed(), p = pulseNow();
      if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); p += e.key === 'ArrowRight' ? stepP : -stepP; if (cur.playing) start(p); else { cur.from = Math.max(0, Math.min(p, cur.tl.len)); progress(cur.from); lightAt(cur.from); } }
    });
    ui.box.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { e.preventDefault(); close(); }
      else if (e.key === ' ' && e.target === ui.box) { e.preventDefault(); toggle(); }
    });
    return ui;
  }
  function lightAt(p) {
    if (!cur) return; var e = null;
    cur.tl.ev.forEach(function (x) { if (x.t <= p + 0.001) e = x; });
    cur.lit = e; light(e);
  }
  function setKey(v) {
    v = Math.max(-12, Math.min(12, v)); put('playKey', String(v)); paintKey();
    if (cur && cur.playing) start(pulseNow()); else giveNote();
  }
  function paintKey() {
    if (!cur || !ui) return;
    var v = keyShift(), e = cur.tl.ev[0];
    ui.keyName.textContent = e ? noteName(e.m + baseShift(cur.tl.ev) + v) : '–';
    ui.keySub.textContent = 'first note' + (v ? ' · ' + (v > 0 ? '+' : '−') + Math.abs(v) : '');
    ui.down.disabled = v <= -12; ui.up.disabled = v >= 12;
  }
  function fmt(s) { s = Math.max(0, Math.round(s)); return Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2); }
  function progress(p) {
    if (!cur || !ui) return;
    var f = cur.tl.len ? Math.max(0, Math.min(1, p / cur.tl.len)) : 0;
    ui.fill.style.width = (f * 100).toFixed(2) + '%';
    ui.knob.style.left = (f * 100).toFixed(2) + '%';
    ui.track.setAttribute('aria-valuenow', Math.round(f * 100));
    ui.t0.textContent = fmt(p * speed()); ui.t1.textContent = fmt(cur.tl.len * speed());
  }
  function paint() {
    if (!cur || !ui) return;
    ui.play.innerHTML = cur.playing ? I.pause : I.play;
    ui.play.setAttribute('aria-label', cur.playing ? 'Pause' : 'Play');
    ui.box.classList.toggle('playing', cur.playing);
    Array.prototype.forEach.call(d.querySelectorAll('.pl-btn'), function (b) {
      var on = b.__box === cur.box;
      b.classList.toggle('on', on); b.classList.toggle('playing', on && cur.playing);
      b.setAttribute('aria-pressed', String(on));
      var pl = on && cur.playing; if (b.__pl !== pl) { b.__pl = pl; b.innerHTML = pl ? I.smallPause : I.small; b.setAttribute('aria-label', pl ? 'Pause this chant' : 'Play this chant'); }
    });
  }
  function flash(b) { b.classList.remove('pl-flash'); void b.offsetWidth; b.classList.add('pl-flash'); }

  // what the chant is called. The Mass parts and the psalms name themselves in their headings; elsewhere the player
  // shows the kind of chant and its mode above, and the chant's own first words (its incipit) as the title
  var KIND = {'ant.': 'Antiphon', 'an': 'Antiphon', 'hymn.': 'Hymn', 'hy': 'Hymn', 'r. br.': 'Short responsory', 'rb': 'Short responsory',
    'r.': 'Responsory', '℟.': 'Responsory', '℟': 'Responsory', 're': 'Responsory', 'ben': 'Benedicamus', 'v.': 'Versicle', '℣.': 'Versicle'};
  var ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'];
  function incipit(sc) {
    var words = [], w = '', more = false;
    (sc.notations || []).some(function (n) {
      var l = n && n.lyrics && n.lyrics[0];
      if (!l || !l.text) return false;
      if (words.length >= 5) { more = true; return true; }
      w += l.originalText || l.text;   // (the text before the drop cap took its first letter)
      if (l.lyricType !== 1 && l.lyricType !== 2) { words.push(w); w = ''; }
      return false;
    });
    if (w) words.push(w);
    var t = words.join(' ').replace(/<[^>]*>|\^/g, '').replace(/(^|\s)[VvRr]\/\.?/g, ' ').replace(/(^|\s)([℣℟]\.?|[vr]\.)(?=\s|[A-ZÁÉÍÓÚÆŒ])/gi, ' ').replace(/\s*[*†]\s*/g, ' ').replace(/\s+/g, ' ').trim();
    var ws = t.split(' ');
    // the first word as a sentence begins, not in the capitals of the books' first syllable (VIri, NON)
    if (ws[0] && /^\S[A-ZÁÉÍÓÚÆŒ]/.test(ws[0])) ws[0] = ws[0].charAt(0) + ws[0].slice(1).toLowerCase();
    if (ws.length > 4) { ws = ws.slice(0, 4); more = true; }
    t = ws.join(' ').replace(/[,.;:!?]+$/, '');
    return t ? t + (more ? '…' : '') : '';
  }
  function nameOf(box) {
    var pt = box.__plTitle;
    if (pt) { var h2 = pt.querySelector('h2'), tn = pt.querySelector('.pst-tn'); return [tn ? tn.textContent.split(' · ')[0] : 'Psalm', h2 ? h2.textContent : '']; }
    var part = box.closest('.part'), h = part && part.querySelector('.part-head');
    if (h && part.querySelector('.chant') === box) {
      var t = h.querySelector('h2'), inc = h.querySelector('.incipit, select'), mo = h.querySelector('.mode');
      var incT = inc ? (inc.tagName === 'SELECT' ? (inc.options[inc.selectedIndex] || {}).text : inc.textContent) : '';
      return [[t && t.textContent, mo && mo.textContent].filter(Boolean).join(' · '), (incT || '').trim()];
    }
    var svg = box.querySelector('svg[data-ps]'), first = incipit(svg.__pscore);
    // the Library: the chant's page has its name and kind at the top
    var lib = box.closest('.lbx-one');
    if (lib) {
      var h1 = lib.querySelector('h1'), sub = lib.querySelector('.lbx-sub');
      var parts = sub ? sub.textContent.replace(/Play|Pause/g, '').split('·').map(function (x) { return x.trim(); }).filter(Boolean) : [];
      if (parts.length > 2) parts = parts.slice(1);   // "Graduale (Responsorium) · Gradual · mode II": the English and the mode
      return [parts.join(' · ').replace(/\bmode\b/, 'Mode') || 'Chant', (h1 && h1.textContent.trim()) || first];
    }
    // an Office psalm's first verse: the psalm and its tone
    if (box.__plTone) return [box.__plTone.textContent.replace(/\s+/g, ' ').replace(/(Psalmus|Canticum)(.*?)\s+(Tonus)/, '$1$2 · $3').replace(/Play|Pause/g, '').trim(), first];
    var lab = (box.getAttribute('data-label') || '').trim().toLowerCase(), kd = box.getAttribute('data-kind') || '';
    var kind = KIND[lab] || KIND[kd] || '', mode = box.getAttribute('data-mode');
    if (!kind && h) kind = (h.querySelector('h2') || h).textContent.trim();   // a later chant of a Mass part
    if (!kind) {   // the heading the chant stands under (its Latin, where the heading gives Latin and English)
      var n = box, hd = null;
      for (var up = 0; n && up < 4 && !hd; up++, n = n.parentElement) {
        var p = n.previousElementSibling;
        for (var j = 0; p && j < 6 && !hd; j++, p = p.previousElementSibling) if ((/^H[1-6]$/.test(p.tagName) || p.matches('.o-h, .o-sec, .lbx-title, .pc-title, legend')) && !p.matches('.print-only')) hd = p;
      }
      if (hd) {
        var hc = hd.cloneNode(true);
        Array.prototype.forEach.call(hc.querySelectorAll('.o-h-en, .pr-h-en, .en, [lang="en"], .pl-btn'), function (x) { x.remove(); });
        kind = hc.textContent.replace(/\s+/g, ' ').trim().slice(0, 40);
      }
    }
    return [[kind, mode && ROMAN[+mode] ? 'Mode ' + ROMAN[+mode] : ''].filter(Boolean).join(' · ') || 'Chant', first];
  }

  // the scores a box plays, in order: one for a chant; every verse for a psalm
  function scoresIn(box) {
    var out = [];
    Array.prototype.forEach.call(box.querySelectorAll('svg[data-ps]'), function (s) { if (s.__pscore && out.indexOf(s.__pscore) < 0) out.push(s.__pscore); });
    return out;
  }
  // a psalm's verses are drawn as they come into view (js/psalmtool.js): the rest are drawn now, the same way, so that the
  // whole psalm plays
  function drawAll(box) {
    var todo = Array.prototype.filter.call(box.querySelectorAll('.pst-chant[data-g]:not([data-done])'), function () { return true; });
    if (!window.OPChant) return Promise.resolve();
    var mine = Promise.all(todo.map(function (c) {
      c.setAttribute('data-done', '1');
      return Promise.resolve(OPChant.render(c, c.getAttribute('data-g'), {dropCap: false, keepTP: true, now: true})).then(function () { c.style.minHeight = ''; });
    }));
    // verses already asked for but still waiting to come near the screen (js/chant.js draws chants lazily): drawn now too
    var waiting = OPChant.drawAll && Array.prototype.some.call(box.querySelectorAll('.pst-chant[data-done]'), function (c) { return !c.querySelector('svg'); });
    return Promise.all([mine, waiting ? OPChant.drawAll() : null]);
  }
  function open(box) {
    if (cur && cur.box === box) { build(); toggle(); return; }
    var pending = drawAll(box);
    pending.then(function () { open2(box); });
  }
  function open2(box) {
    var scores = scoresIn(box);
    if (!scores.length) return;
    build();
    if (cur && cur.box === box) { toggle(); return; }
    if (cur) { pause(); light(null); }
    cur = {box: box, score: scores, tl: timeline(scores), from: 0, playing: false, nodes: [], next: 0};
    var nm = nameOf(box);
    ui.kind.textContent = nm[0]; ui.title.textContent = nm[1];
    paintKey(); progress(0);
    d.body.classList.add('pl-open');
    if (ui.box.hidden) { ui.box.hidden = false; void ui.box.offsetWidth; }
    ui.box.classList.add('on');
    start(0);
  }
  function close() {
    if (!cur) return;
    pause(); light(null);
    var box = cur.box; cur = null;
    ui.box.classList.remove('on', 'playing');
    d.body.classList.remove('pl-open');
    setTimeout(function () { if (!cur) ui.box.hidden = true; }, html.classList.contains('no-anim') ? 0 : 260);
    Array.prototype.forEach.call(d.querySelectorAll('.pl-btn'), function (b) { b.classList.remove('on', 'playing'); b.setAttribute('aria-pressed', 'false'); if (b.__pl) { b.__pl = false; b.innerHTML = I.small; b.setAttribute('aria-label', 'Play this chant'); } });
    var b = box && box.__plBtn; if (b && b.isConnected) b.focus({preventScroll: true});
  }
  // a tap on a note of the chant that is open starts from that note
  d.addEventListener('click', function (e) {
    if (!cur) return;
    var n = e.target.closest && e.target.closest('.pn');
    if (!n || !cur.box.contains(n)) return;
    var m = /\bpn(\d+)\b/.exec(n.getAttribute('class') || ''), pi = m && +m[1];
    for (var i = 0; i < cur.tl.ev.length; i++) if (cur.tl.ev[i].pi === pi) { start(cur.tl.ev[i].t); return; }
  });

  // ---------------------------------------------------------------- 7. a play button by each chant
  var soonT = null;
  function soon() { clearTimeout(soonT); soonT = setTimeout(scan, 60); }
  function scan() {
    if (get('playBtns', '1') === '0' || d.body.classList.contains('booklet') || /booklet\.html/.test(location.pathname)) return;
    function button(box) {
      var b = el('button', {type: 'button', class: 'pl-btn hide-print', 'aria-label': 'Play this chant', 'aria-pressed': 'false', title: 'Play this chant', html: I.small});
      b.__box = box; box.__plBtn = b;
      b.addEventListener('click', function (e) { e.stopPropagation(); open(box); });
      return b;
    }
    // a psalm (psalms.html): one button by its title, for the whole psalm, verse after verse
    Array.prototype.forEach.call(d.querySelectorAll('.pst-out'), function (out) {
      var list = out.querySelector('.pst-verses'), title = out.querySelector('.pst-title');
      if (!list || !title || !list.querySelector('.pst-chant') || (list.__plBtn && list.__plBtn.isConnected)) return;
      list.__plTitle = title;
      var b = button(list); b.setAttribute('aria-label', 'Play this psalm'); b.title = 'Play this psalm';
      title.appendChild(b);
      if (cur && cur.box === list) paint();
    });
    Array.prototype.forEach.call(d.querySelectorAll('.chant'), function (box) {
      if (box.__plBtn && box.__plBtn.isConnected) return;
      if (box.closest('.pst-verses, .pst-print') || !box.querySelector('svg[data-ps]')) return;
      var b = button(box);
      // a Mass part: in its heading, beside the mode, for the part's own chant; the chants that follow in the same part
      // (the versicles after the Asperges, say) each get a line of their own
      var part = box.closest('.part'), head = part && part.querySelector(':scope > .part-head');
      // the people's answer (js/app.js respLine): beside its staff (style.css .o-resp), never in the heading or on a line of its own
      if (box.parentNode && box.parentNode.classList.contains('o-resp')) { b.classList.add('pl-side'); box.parentNode.insertBefore(b, box.nextSibling); }
      // a short tone of one line (js/app.js trimStaff): just after its final bar
      else if (box.classList.contains('tone-short') && box.closest('#mass') && !(head && part.querySelector('.chant') === box)) { b.classList.add('pl-side'); box.parentNode.insertBefore(b, box.nextSibling); }
      else if (head && part.querySelector('.chant') === box) {
        // beside the mode, the two kept together, so that on a narrow screen they go to the next line as a pair (play.css .pl-mode)
        var mo = head.querySelector('.mode');
        if (mo) { var pair = mo.parentNode.classList.contains('pl-mode') ? mo.parentNode : el('span', {class: 'pl-mode'}); if (!pair.parentNode) { head.insertBefore(pair, mo); pair.appendChild(mo); } pair.appendChild(b); }
        else { head.appendChild(b); b.classList.add('pl-push'); }
      }
      else {
        // beside a line that already names the chant, when there is one: the Library's line under the title, an Office
        // psalm's tone; otherwise on a line of its own above the chant, so that it never sits on the notes or the words
        var prev = box.previousElementSibling, tone = prev && prev.querySelector && prev.querySelector('.o-tone');
        if (prev && prev.classList.contains('hw-chant-n') && !prev.querySelector('.pl-btn')) { prev.classList.add('pl-has'); prev.appendChild(b); b.classList.add('pl-push'); }   // a Holy Week chant: on the line of its name
        else if (prev && prev.classList.contains('lbx-sub') && !prev.querySelector('.pl-btn')) { prev.classList.add('pl-has'); prev.appendChild(b); }
        else if (tone && !tone.parentNode.querySelector('.pl-btn')) { b.classList.add('pl-inline'); box.__plTone = tone.parentNode; tone.parentNode.insertBefore(b, tone.nextSibling); }
        else { var row = el('div', {class: 'pl-row hide-print'}, [b]); box.parentNode.insertBefore(row, box); tuck(row, box); }
      }
      if (cur && cur.box === box) paint();
    });
  }
  // a chant with no heading: its button takes no empty line of its own (28 Dec 2026). It stands at the right of the last line of the words
  // before the chant, when that line ends early enough; else, for a short chant, at the right of its last staff; else on its line, as before
  var ROOM = 54, tro = window.ResizeObserver ? new ResizeObserver(function (L) { L.forEach(function (x) { if (x.target.__plRow) place(x.target.__plRow, x.target); }); }) : null;
  function tuck(row, box) { if (d.body.classList.contains('pg-office') || !tro) return; box.__plRow = row; place(row, box); tro.observe(box); }
  function place(row, box) {
    if (!row.isConnected || !box.offsetHeight) return;
    var b = row.firstChild; row.classList.remove('pl-in'); b.style.top = '';
    var B = box.getBoundingClientRect(), z = B.width / box.offsetWidth || 1, after = row.getBoundingClientRect().top >= B.bottom - 6, p = row.previousElementSibling, up = row;   // (in the Rites the line of the button stands under the chant)
    var put = function (y) { row.classList.add('pl-in'); b.style.top = Math.round((y() - row.getBoundingClientRect().top) / z) + 'px'; };
    for (var i = 0; !p && i < 3; i++) { up = up.parentElement; if (!up || up.matches('.part, main')) break; p = up.previousElementSibling; }   // (the chant may stand in a frame of its own)
    if (p && p.offsetHeight && p.textContent.trim() && !p.querySelector('svg, button, img')) {
      var ends = function () {   // the lines of the words themselves (an element's own box is as wide as the page)
        var w = d.createTreeWalker(p, 4), g = d.createRange(), L = [], t; while ((t = w.nextNode())) if (t.data.trim()) { g.selectNodeContents(t); [].forEach.call(g.getClientRects(), function (q) { if (q.width > 1 && q.height > 4) L.push(q); }); }
        return L.sort(function (x, y) { return x.bottom - y.bottom; });
      }, L = ends(), e = L[L.length - 1];
      if (e && Math.abs((after ? B.top : row.getBoundingClientRect().top) - e.bottom) < 48 * z) {
        var right = Math.max.apply(null, L.filter(function (q) { return Math.abs(q.bottom - e.bottom) < 8; }).map(function (q) { return q.right; }));
        if (B.right - right > ROOM * z) { put(function () { var l = ends(), q = l.pop(), up = l.filter(function (r) { return r.bottom < q.bottom - 8; }).pop(), y = q.top + q.height / 2 - 18 * z; return up && up.right > B.right - ROOM * z ? Math.max(y, up.bottom + 1) : y; }); return; }   // (clear of the line above, when that one runs to the edge)
      }
    }
    var S = box.querySelectorAll('svg'), last = S[S.length - 1]; if (!last || (S.length > 3 && !after)) return;
    try {
      var bb = last.getBBox(), m = last.getScreenCTM();
      if (B.right - (bb.x + bb.width) * m.a - m.e > ROOM * z) put(function () { return last.getBoundingClientRect().top; });
    } catch (x) {}
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', soon); else soon();
  addEventListener('pagehide', function () { if (cur) pause(); });

  // the switch in Settings ("Play buttons on chants"): the buttons go at once, or come back
  function buttons(on) {
    if (on) { scan(); return; }
    close();
    Array.prototype.forEach.call(d.querySelectorAll('.pl-btn'), function (b) {
      var row = b.parentNode; if (b.__box) b.__box.__plBtn = null; b.remove();
      if (row && row.classList.contains('pl-row')) row.remove();
      if (row && row.classList.contains('pl-has')) row.classList.remove('pl-has');
    });
  }
  window.OPPlay = {open: open, close: close, timeline: timeline, scan: scan, buttons: buttons};
})();
