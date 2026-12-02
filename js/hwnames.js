// Maundy Thursday, the washing of the altars (Officium Triduo ante Pascha O.P. 1927, pp. 109-111): the prayers of the
// commons print "N." for the saint of the altar. Joseph (2 Dec. 2026): "the saint of the chosen House's altars where
// known, otherwise a name box (the name typed in fills text and chant)". No House's altars are recorded yet, so each such
// prayer gets a name box: the name typed (in the case the prayer needs, shown beside the box) replaces "N." in the Latin
// text and in the chant, each syllable recited on the tenor (the gabc carries "N.(h)", never at a cadence). Where the book
// gives alternatives in brackets (several Apostles; a Martyr or Confessor who was a bishop), a choice beside the box takes
// the gabc with those words (gabc/<id>-pl, -pt). Values are kept in localStorage ("hwName:<id>", "hwVar:<id>").
// Needs js/psalm.js (OPPsalm.analyse) and js/app.js (OPGabcFilter is called before drawing; OPHwRedraw draws again).
(function () {
  'use strict';
  var NAMED = {
    'op-hw-quad6h-ao28': {hint: 'genitive, e.g. Andréæ', alt: {v: 'pl', label: 'several Apostles (vel Apostolórum tuórum NN. patrocíniis)', hint: 'e.g. Petri et Pauli', re: /N\. et N\./}},
    'op-hw-quad6h-ao29': {hint: 'genitive, e.g. Lauréntii', alt: {v: 'pt', label: 'a bishop (atque Pontíficis)'}},
    'op-hw-quad6h-ao31': {hint: 'ablative, e.g. Martíno', alt: {v: 'pt', label: 'a bishop (atque Pontífice)'}},
    'op-hw-quad6h-ao32': {hint: 'accusative, e.g. Augustínum'},
    'op-hw-quad6h-ao33': {hint: 'nominative, e.g. Agnes'},
    'op-hw-quad6h-ao34': {hint: 'genitive, e.g. Claræ'},
    'op-hw-quad6h-ao35': {hint: 'genitive, e.g. Mónicæ'}
  };
  function get(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  function set(k, v) { try { if (v) localStorage.setItem(k, v); else localStorage.removeItem(k); } catch (e) {} }
  // the typed name, cleaned of anything GABC would read as notation
  function nameOf(id) { return get('hwName:' + id).replace(/[()\[\]{}<>|*;:%$#@!^_~`\\\/]/g, '').replace(/\s+/g, ' ').trim(); }
  function variantOf(id) { var n = NAMED[id]; return n && n.alt && get('hwVar:' + id) === n.alt.v ? n.alt.v : ''; }
  // the name as GABC: one syllable per note, all on the tenor (h)
  function nameGabc(name) {
    var P = window.OPPsalm;
    if (!P || !P.analyse) return name.split(' ').map(function (w) { return w + '(h)'; }).join(' ');
    return P.analyse(name).map(function (s) { return s.t + '(h)' + (s.last ? ' ' : ''); }).join('').trim();
  }
  function fill(id, text) {
    var nm = nameOf(id);
    return nm ? text.replace(/ N\.\(h\) /, ' ' + nameGabc(nm) + ' ') : text;
  }
  // called by js/app.js before a Holy Week chant is drawn; may return a promise
  window.OPGabcFilter = function (id, text) {
    if (!NAMED[id]) return text;
    var v = variantOf(id);
    if (!v) return fill(id, text);
    return fetch('gabc/' + id + '-' + v + '.gabc').then(function (r) { if (!r.ok) throw new Error('gabc/' + id + '-' + v + '.gabc: ' + r.status); return r.text(); })
      .then(function (t) { return fill(id, t); });
  };
  // the Latin text below the chant: "N." (or "N. et N." for several Apostles) becomes the typed name
  function fillText(wrap) {
    var id = wrap.getAttribute('data-id'), t = wrap.nextElementSibling;
    while (t && !(t.classList.contains('hw-t'))) t = t.nextElementSibling;
    var p = t && t.querySelector('p.la');
    if (!p) return;
    if (!p.hasAttribute('data-hw-orig')) p.setAttribute('data-hw-orig', p.innerHTML);
    var html = p.getAttribute('data-hw-orig'), nm = nameOf(id), n = NAMED[id];
    if (nm) {
      var esc = nm.replace(/&/g, '&amp;').replace(/</g, '&lt;');
      var span = '<span class="hw-name-fill">' + esc + '</span>';
      if (variantOf(id) && n.alt.re) html = html.replace(n.alt.re, span);
      else html = html.replace(/\bN\./, span);
    }
    p.innerHTML = html;
  }
  function redraw(wrap) {
    fillText(wrap);
    if (window.OPHwRedraw && wrap.getAttribute('data-done')) window.OPHwRedraw(wrap);
  }
  function addBox(wrap) {
    var id = wrap.getAttribute('data-id'), n = NAMED[id];
    if (!n || wrap.previousElementSibling && wrap.previousElementSibling.classList.contains('hw-name')) return;
    var box = document.createElement('div'); box.className = 'hw-name hide-print';
    var lab = document.createElement('label');
    var inp = document.createElement('input'); inp.type = 'text'; inp.value = get('hwName:' + id); inp.setAttribute('aria-label', 'Name of the saint for N. in this prayer');
    inp.placeholder = 'N.'; inp.spellcheck = false;
    var hint = document.createElement('span'); hint.className = 'hw-name-hint';
    var setHint = function () { hint.textContent = ' (' + (variantOf(id) && n.alt.hint ? n.alt.hint : n.hint) + ')'; };
    lab.appendChild(document.createTextNode('Saint of this altar, for N.: ')); lab.appendChild(inp); lab.appendChild(hint);
    box.appendChild(lab); setHint();
    var timer = null;
    inp.addEventListener('input', function () {
      clearTimeout(timer);
      timer = setTimeout(function () { set('hwName:' + id, inp.value.trim()); redraw(wrap); }, 400);
    });
    if (n.alt) {
      var cl = document.createElement('label'), cb = document.createElement('input'); cb.type = 'checkbox'; cb.checked = !!variantOf(id);
      cl.className = 'hw-name-alt'; cl.appendChild(cb); cl.appendChild(document.createTextNode(' ' + n.alt.label));
      cb.addEventListener('change', function () { set('hwVar:' + id, cb.checked ? n.alt.v : ''); setHint(); redraw(wrap); });
      box.appendChild(cl);
    }
    wrap.parentNode.insertBefore(box, wrap);
    fillText(wrap);
  }
  function scan() {
    Object.keys(NAMED).forEach(function (id) {
      Array.prototype.forEach.call(document.querySelectorAll('.hw-chant[data-id="' + id + '"]'), addBox);
    });
  }
  var css = '.hw-name{font-size:15px;margin:10px 0 2px;color:var(--muted,#666)}.hw-name input[type=text]{font:inherit;width:12em;max-width:60%;padding:1px 4px}' +
    '.hw-name-alt{display:block;margin-top:2px}.hw-name-fill{font-style:italic}';
  var st = document.createElement('style'); st.textContent = css; (document.head || document.documentElement).appendChild(st);
  var pending = false;
  function schedule() { if (pending) return; pending = true; setTimeout(function () { pending = false; scan(); }, 50); }
  if (typeof MutationObserver !== 'undefined') {
    var start = function () { scan(); new MutationObserver(schedule).observe(document.body, {childList: true, subtree: true}); };
    if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
  }
  window.OPHwNames = {fill: fill, nameGabc: nameGabc, scan: scan};
})();
