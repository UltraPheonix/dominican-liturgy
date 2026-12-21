/* Other Sacraments + Rites (rites.html), asked for by Joseph on 21 Dec 2026: the rites of the Order outside the Mass and the Office, from the Order's own
   books, in Latin and English. The texts are data/rites/*.json, built by tools/rites/build.py; nothing of a rite is written here.
   - Two views, as on the rubrics pages: the list of the rites, and one rite (rites.html#anointing; #anointing-un opens it at a section).
   - Two editions, never mixed, with a switch as for the two Offices (the earlier: 1909, 1913; the later: 1924, 1930); the choice holds for every rite.
   - What is asked of the reader: friar or sister, one or several, the name, and the cases the rubrics speak of. A word that changes is {friar|sister|friars|sisters}
     in the data. What a rubric gives for another case is dimmed or folded, never taken away.
   - Rubrics short (a line in English, a tap opens the whole) or in full. Language: Latin / Both / English (js/pagelang.js). All choices stay on the device. */
(function () {
  'use strict';
  var d = document, H = d.documentElement, box = d.getElementById('rites'); if (!box) return;
  var LIST = [['penance', 'Absolutiones', 'The Rite of Penance', 'the absolutions in confession, in danger of death, in time of Jubilee; the general absolutions'],
    ['anointing', 'De Sacramento Extremæ Unctionis', 'The Anointing of a Sick Friar', 'from the bell to the end, with the seven Penitential Psalms; for a friar or a sister']];
  var DATA = {}, PS = null, cur = null, KEY = 'rites';
  var S = {era: 'old', rub: 'short', f: '', n: '', la: '', en: '', sw: {}};
  try { var sv = JSON.parse(localStorage.getItem(KEY) || '{}'); Object.keys(S).forEach(function (k) { if (typeof sv[k] === typeof S[k]) S[k] = sv[k]; }); } catch (e) {}
  // the name is for this visit only: it is a sick man's name, and is not kept on the device
  function save() { try { localStorage.setItem(KEY, JSON.stringify({era: S.era, rub: S.rub, sw: S.sw})); } catch (e) {} }
  S.la = S.en = S.f = S.n = '';

  function el(t, a, kids) {
    var e = d.createElement(t); Object.keys(a || {}).forEach(function (k) { if (k === 'text') e.textContent = a[k]; else if (k === 'html') e.innerHTML = a[k]; else e.setAttribute(k, a[k]); });
    (kids || []).forEach(function (c) { if (c) e.appendChild(typeof c === 'string' ? d.createTextNode(c) : c); }); return e;
  }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function lang() { return window.OPPageLang ? OPPageLang.get('ritesLang') : 'both'; }
  function edOf(r) { var k = Object.keys(r.editions), i; for (i = 0; i < k.length; i++) if (r.editions[k[i]].era === S.era) return k[i]; return k[0]; }
  function swOf(r, id) { var w = r.sw.filter(function (x) { return x.id === id; })[0]; return w ? (w.m && S.f === 'f' ? w.dflt : S.sw[r.id + '.' + id] || w.dflt) : ''; }
  function fem(r) { if (r.who) return S.f === 'f'; return r.sw.some(function (w) { return w.g && w.g[swOf(r, w.id)] === 'f'; }); }
  function form(r) { return (fem(r) ? 1 : 0) + (r.several && S.n === 'p' ? 2 : 0); }

  // ---- a line's text: the words that change, the cases, what the book shortens, the words said inside a rubric
  function txt(r, s, L, said) {
    var i = form(r), nm = r.name ? (L === 'la' ? S.la : S.en).trim() : '', out = esc(s);
    out = out.replace(/\{([^{}]*)\}/g, function (m, t) {
      if (t === 'N') return nm ? '<span class="rt-n">' + esc(nm) + '</span>' : r.several && S.n === 'p' ? (L === 'la' ? 'N. et N.' : 'N. and N.') : 'N.';
      return t.split('|')[i];
    });
    out = out.replace(/\[\[([a-z]+)=([a-z,]+)\|(.*?)\]\]/g, function (m, id, vs, t) {
      var on = vs.split(',').indexOf(swOf(r, id)) >= 0; return '<span class="rt-cs' + (on ? '' : ' off') + (said && !on ? ' cut' : '') + '">' + t + '</span>';
    });
    out = out.replace(/\[\+([^\]]*)\]/g, '<span class="rt-add">$1</span>').replace(/\*([^*]+)\*/g, '<b class="rb-inc">$1</b>').replace(/⁎/g, '*').replace(/✠/g, '<span class="rt-x">✠</span>');
    return out;
  }
  function pg(src) { return src.replace(/ \(pdf [^)]*\)/, ''); }
  function shortPg(src) { return pg(src).replace(/^.*?, (vol\. 1, )?(?=pp?\. )/, ''); }
  function bookOf(src) { return pg(src).replace(/, (vol\. 1, )?pp?\. .*$/, ''); }

  var MARK = {V: '℣.', A: '℟.'};
  function line(r, l, st) {
    var k = l.k, rub = k === 'R', sm = rub && S.rub === 'short' && l.sh && !l.full, said = k === 'F' || k === 'P' || k === 'T';
    var c = {R: 'rt-rub', V: 'rt-v', A: 'rt-a', P: 'rt-pr', O: 'rt-o', F: 'rt-f', T: 'rt-t', H: 'rt-h', H2: 'rt-h2'}[k];
    var pre = MARK[k] ? '<span class="rt-m">' + MARK[k] + '</span> ' : l.lab ? '<span class="rt-m">' + l.lab + '</span> ' : '';
    var aft = function (L) { var a = L === 'en' ? l.afteren || '' : l.after || ''; return a ? ' <span class="rt-cite">' + esc(a) + '</span>' : ''; };
    // where it stands in the book: told when the page changes, when the rite sends to another page, and when the words come from another book
    var p = shortPg(l.src), t = '';
    if (l.help) t = 'Not printed in this place: from the ' + pg(l.src).replace('Breviarium', 'Breviary of');
    else if (l.ref) { if (st.ref !== l.src) t = 'from ' + p; st.ref = l.src; }
    else { if (st.p !== p || st.ref) t = (st.b !== bookOf(l.src) && st.b ? bookOf(l.src) + ', ' : '') + p; st.p = p; st.b = bookOf(l.src); st.ref = ''; }
    var cite = t ? ' <span class="rt-pg">' + esc(t) + '</span>' : '';
    var pair = '<div class="rt-pair"><p class="rt-la" lang="la">' + pre + txt(r, l.la, 'la', said) + aft('la') + (sm ? '' : cite) + '</p><p class="rt-en" lang="en">' + pre + txt(r, l.en, 'en', said) + aft('en') + (sm ? '' : cite) + '</p></div>';
    var box = el('div', {class: 'rt-l ' + c + (l.help ? ' rt-help' : '') + (l.urg ? ' rt-urg' : '')});
    if (sm) box.innerHTML = '<details class="rt-sh"><summary><span><i>' + txt(r, l.sh, 'en') + '</i>' + cite + '</span></summary>' + pair + '</details>'; else box.innerHTML = pair;
    if (l.fix) box.appendChild(el('p', {class: 'rt-note', text: l.fix}));
    if (l.note) box.appendChild(el('p', {class: 'rt-note', text: l.note}));
    if (l.go) box.appendChild(el('p', {class: 'rt-go'}, [el('a', {href: '#' + r.id + '-' + l.go, text: 'To the common form ›'})]));
    return box;
  }
  function psalms(r, l, glo) {
    var w = el('details', {class: 'rt-ps', id: r.id + '-psalmi'}), P = (PS || {})[l.ed] || [];
    w.appendChild(el('summary', {html: '<span><b>The seven Penitential Psalms</b><small>6, 31, 37, 50, 101, 129, 142 · the community says them standing, ' + esc(shortPg(l.src)) + '</small></span>'}));
    P.forEach(function (q) {
      var s = el('section', {class: 'rt-psalm'}); s.appendChild(el('h4', {html: 'Psalm' + (lang() === 'la' ? 'us' : '') + ' ' + q.n + ' <small>p. ' + q.p + '</small>'}));
      q.v.forEach(function (v) {
        var la = esc(v[1]).replace(/[*†]/g, '<span class="rt-m">$&</span>');
        s.appendChild(el('div', {class: 'rt-pair', html: '<p class="rt-la" lang="la">' + la + '</p><p class="rt-en" lang="en">' + esc(v[2]) + '</p>'}));
        if (v[3]) s.appendChild(el('p', {class: 'rt-note', text: v[3]}));
      });
      if (glo) s.appendChild(el('div', {class: 'rt-pair rt-glo', html: '<p class="rt-la" lang="la">' + esc(glo.la) + '</p><p class="rt-en" lang="en">' + esc(glo.en) + '</p>'}));
      w.appendChild(s);
    });
    if (glo) w.appendChild(el('p', {class: 'rt-note', text: 'The Processional prints only “Glória Patri” after each psalm; its words here are from the ' + pg(glo.src).replace('Breviarium', 'Breviary of') + '.'}));
    return w;
  }
  function off(r, o) { if (!o) return null; var m = o.split('='); return m[1].split(',').indexOf(swOf(r, m[0])) >= 0 ? null : m; }
  function swName(r, m) { var w = r.sw.filter(function (x) { return x.id === m[0]; })[0], v = w.vals.filter(function (x) { return x[0] === m[1]; })[0]; return w.label + ': ' + v[1]; }
  function part(r, p) {
    var st = {p: '', b: '', ref: ''}, body = el('div', {class: 'rt-body'}), glo = p.lines.filter(function (l) { return l.gloria; })[0], fold = null, fk = '';
    p.lines.forEach(function (l) {
      if (l.gloria) return;
      var e = l.k === 'S' ? psalms(r, l, glo) : line(r, l, st), m = off(r, l['if']);
      if (m) {
        if (fk !== l['if']) { fold = el('details', {class: 'rt-off'}, [el('summary', {html: '<span>Not chosen · ' + esc(swName(r, m)) + '</span>'})]); fk = l['if']; body.appendChild(fold); }
        fold.appendChild(e);
      } else { fk = ''; body.appendChild(e); }
    });
    var h = el('h2', {class: 'rt-t2', html: (p.la ? '<span class="rt-la" lang="la">' + esc(p.la) + '</span><span class="rt-en" lang="en">' + esc(p.en) + '</span>' : esc(p.en))});
    if (p.la) h.className += ' rt-two';
    var m2 = off(r, p['if']), s = el('section', {class: 'rt-part', id: r.id + '-' + p.id});
    if (m2) { s.className += ' rt-poff'; s.appendChild(el('details', {class: 'rt-off'}, [el('summary', {html: '<span><b>' + esc(p.en) + '</b><small>Not chosen above · tap to see it</small></span>'}), body])); }
    else { s.appendChild(h); s.appendChild(body); }
    return s;
  }

  // ---- the choices
  function seg(label, opts, val, pick, cls) {
    var w = el('div', {class: 'rt-seg' + (cls ? ' ' + cls : ''), role: 'radiogroup', 'aria-label': label});
    opts.forEach(function (o) {
      var on = o[0] === val, b = el('button', {type: 'button', role: 'radio', 'aria-checked': on ? 'true' : 'false', tabindex: on ? '0' : '-1', text: o[1]}); b.setAttribute('data-v', o[0]);
      b.addEventListener('click', function () { if (o[0] !== val) pick(o[0]); }); w.appendChild(b);
    });
    w.addEventListener('keydown', function (e) {
      var i = opts.map(function (o) { return o[0]; }).indexOf(val), n = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? i + 1 : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? i - 1 : -9;
      if (n === -9) return; e.preventDefault(); pick(opts[(n + opts.length) % opts.length][0]);
      var f = d.querySelector('.rt-seg[aria-label="' + label + '"] [aria-checked="true"]'); if (f) f.focus();
    });
    return w;
  }
  function row(label, ctl) { return el('div', {class: 'rt-row'}, [el('span', {class: 'rt-k', text: label}), ctl]); }
  var open = null;
  function choices(r, ed) {
    var b = el('div', {class: 'rt-set'}), re = function () { save(); draw(true); };
    var words = [];
    if (r.who) {
      b.appendChild(row('For a', seg('For a', [['m', r.who.m], ['f', r.who.f]], S.f || 'm', function (v) { S.f = v; re(); })));
      if (r.several) b.appendChild(row('How many', seg('How many', [['s', 'One'], ['p', 'Several']], S.n || 's', function (v) { S.n = v; re(); })));
      words.push((S.n === 'p' ? 'several ' : 'a ') + (S.f === 'f' ? r.who.f : r.who.m).toLowerCase() + (S.n === 'p' ? 's' : ''));
    }
    r.sw.forEach(function (w) {
      if (w.eds && w.eds.indexOf(ed) < 0) return; if (w.m && S.f === 'f') return;
      var v = swOf(r, w.id);
      b.appendChild(row(w.label, seg(w.label, w.vals, v, function (x) { S.sw[r.id + '.' + w.id] = x; re(); })));
      if (v !== w.dflt || w.id === 'pen') words.push(w.id === 'pen' || w.id === 'priest' ? w.vals.filter(function (q) { return q[0] === v; })[0][1] : (w.label + ' ' + w.vals.filter(function (q) { return q[0] === v; })[0][1]).toLowerCase());
    });
    if (r.name) {
      var inp = function (id, lab, ph, L) {
        var i = el('input', {type: 'text', id: id, placeholder: ph, autocomplete: 'off', spellcheck: 'false', autocapitalize: 'words', maxlength: '80'}); i.value = S[L];
        i.addEventListener('input', function () { S[L] = i.value; Array.prototype.forEach.call(d.querySelectorAll('#rtText'), function (t) { t.replaceWith(text(r, ed)); }); });
        return el('div', {class: 'rt-name'}, [el('label', {for: id, text: lab}), i]);
      };
      b.appendChild(el('div', {class: 'rt-names'}, [inp('rtLa', 'Name in the Latin', S.f === 'f' ? 'Catharínam' : 'Thomam', 'la'), inp('rtEn', 'Name in the English', S.f === 'f' ? 'Catharine' : 'Thomas', 'en')]));
      b.appendChild(el('p', {class: 'rt-hint', text: 'Only the blessing at the hour of death has the name. In the Latin it stands in the accusative (Thomam, Catharínam). Left empty, N. stays, as in the book. The name is not kept.'}));
    }
    b.appendChild(row('Rubrics', seg('Rubrics', [['short', 'Short'], ['full', 'In full']], S.rub, function (v) { S.rub = v; re(); })));
    words.push(S.rub === 'short' ? 'short rubrics' : 'full rubrics');
    if (r.whonote) b.appendChild(el('p', {class: 'rt-hint', text: r.whonote}));
    if (r.several && S.n === 'p') b.appendChild(el('p', {class: 'rt-hint', text: r.sevnote}));
    var dt = el('details', {class: 'rt-opt hide-print'}, [el('summary', {html: '<span><b>Choices</b><small>' + esc(words.join(' · ')) + '</small></span>'}), b]);
    dt.open = open === null ? false : open; dt.addEventListener('toggle', function () { open = dt.open; });
    return dt;
  }
  function text(r, ed) {
    var w = el('div', {id: 'rtText'}), g = '', E = r.editions[ed];
    E.parts.forEach(function (p) { if (p.group && p.group !== g) { g = p.group; w.appendChild(el('p', {class: 'rt-grp', text: g})); } w.appendChild(part(r, p)); });
    return w;
  }
  function draw(keep) {
    var r = DATA[cur], ed = edOf(r), E = r.editions[ed], y = window.scrollY, eds = Object.keys(r.editions).map(function (k) { return [r.editions[k].era, r.editions[k].label]; });
    box.innerHTML = '';
    var bar = el('div', {class: 'rt-bar hide-print'}, [el('a', {class: 'rt-back', href: '#', html: '<span aria-hidden="true">‹</span> All rites'})]);
    if (window.OPPageLang) bar.appendChild(OPPageLang.seg('ritesLang', 'Language of the rite', function (v) { setLang(v); }));
    var head = el('header', {class: 'rt-head'}, [
      el('h1', {html: '<span class="rt-h1en">' + esc(r.title.en) + '</span><span class="rt-h1la" lang="la">' + esc(r.title.la) + '</span>'}),
      el('p', {class: 'rt-sub', text: r.sub})]);
    var edrow = el('div', {class: 'rt-edrow'}, [el('span', {class: 'rt-k', text: 'Edition'}), seg('Edition', eds, S.era, function (v) { S.era = v; save(); draw(true); }, 'rt-eds')]);
    box.appendChild(bar); box.appendChild(head); box.appendChild(edrow);
    box.appendChild(el('p', {class: 'rt-ed', text: E.book + '.'}));
    box.appendChild(el('p', {class: 'rt-fac', text: 'These are the texts of the Order’s books as they stood. A priest uses them within the faculties and permissions he has. The English is an unofficial AI translation, for understanding only.'}));
    if (r.intro) box.appendChild(el('p', {class: 'rt-fac', text: r.intro}));
    if (E.note) box.appendChild(el('p', {class: 'rt-fac', text: E.note}));
    box.appendChild(choices(r, ed));
    var ol = el('ol'); E.parts.forEach(function (p) {
      var o = off(r, p['if']); ol.appendChild(el('li', {class: o ? 'off' : ''}, [el('a', {href: '#' + r.id + '-' + p.id, text: p.en})]));
    });
    box.appendChild(el('details', {class: 'rt-in hide-print'}, [el('summary', {html: '<span>In this rite</span>'}), ol]));
    box.appendChild(text(r, ed));
    if (r.caer) box.appendChild(el('p', {class: 'rt-caer', html: 'The Cæremoniale of the Order (1869) on what the confessor wears: ' + r.caer.map(function (c) { return esc(c[1]) + ' (<a href="caeremoniale.html#caer-' + c[0] + '">n. ' + c[0] + '</a>)'; }).join(', ') + '.'}));
    box.appendChild(el('footer', {class: 'rt-foot'}, [el('p', {html: '<b>Source.</b> ' + esc(E.book) + '. The page of the book stands at each place where it changes; “from p. ...” is a page to which the rite itself sends. The Latin was read on the pages themselves, and follows their spelling; the accent is supplied on words printed in capitals.'}),
      el('p', {html: '<b>English.</b> Made for this site with AI from the Latin; it is unofficial, and no Dominican has checked it yet. The psalms are the Douay-Rheims; the Confiteor is as in the Office.'})]));
    d.title = 'Dominican Rite — ' + r.title.en;
    if (keep) window.scrollTo(0, y);
  }
  function setLang(v) {
    var a = null; if (cur && window.scrollY > 200) Array.prototype.some.call(d.querySelectorAll('.rt-l'), function (x) { var q = x.getBoundingClientRect(); if (q.height && q.top > 60) { a = [x, q.top]; return true; } return false; });
    H.classList.remove('rtl-la', 'rtl-both', 'rtl-en'); H.classList.add('rtl-' + v);
    if (a) window.scrollBy(0, a[0].getBoundingClientRect().top - a[1]);
  }
  function home() {
    cur = null; box.innerHTML = '';
    var bar = el('div', {class: 'rt-hrow'}, [el('h1', {text: 'Other Sacraments + Rites'})]); box.appendChild(bar);
    box.appendChild(el('p', {class: 'rt-sub', text: 'The rites of the Order of Preachers outside the Mass and the Office, from the Order’s own books, in Latin and English.'}));
    var ul = el('ul', {class: 'rt-list'});
    LIST.forEach(function (x) { ul.appendChild(el('li', {}, [el('a', {href: '#' + x[0], html: '<span><b>' + esc(x[2]) + '</b><i lang="la">' + esc(x[1]) + '</i><small>' + esc(x[3]) + '</small></span><svg width="9" height="15" viewBox="0 0 9 15" aria-hidden="true"><path d="M1.5 1.5 7.5 7.5 1.5 13.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'})])); });
    box.appendChild(ul);
    box.appendChild(el('p', {class: 'rt-fac', text: 'These are the texts of the Order’s books as they stood. A priest uses them within the faculties and permissions he has. The English is an unofficial AI translation, for understanding only.'}));
    box.appendChild(el('p', {class: 'rt-hint', text: 'More rites are being prepared.'}));
    d.title = 'Dominican Rite — Other Sacraments + Rites';
  }
  function get(u) { return fetch(u).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }); }
  function go() {
    var h = ''; try { h = decodeURIComponent(location.hash.slice(1)); } catch (e) {}
    var id = h.split('-')[0], at = h.indexOf('-') > 0 ? h : '';
    if (!LIST.some(function (x) { return x[0] === id; })) { home(); window.scrollTo(0, 0); return; }
    var show = function () {
      if (cur !== id) { cur = id; draw(false); }
      var t = at && d.getElementById(at); if (t) { var dt = t.querySelector(':scope > details.rt-off'); if (dt) dt.open = true; t.scrollIntoView(); } else window.scrollTo(0, 0);
    };
    if (DATA[id] && PS) { show(); return; }
    Promise.all([get('data/rites/' + id + '.json'), PS || get('data/rites/psalms.json')]).then(function (a) { DATA[id] = a[0]; PS = a[1]; show(); })
      .catch(function () { box.innerHTML = ''; box.appendChild(el('p', {class: 'rt-fac', text: 'The text could not be loaded. Please check the connection and open the page again.'})); });
  }
  window.addEventListener('hashchange', go);
  d.addEventListener('click', function (e) {   // a link to the place already in the address changes no hash
    var a = e.target.closest && e.target.closest('#rites a[href^="#"]'); if (!a) return;
    if (a.getAttribute('href') === '#') { e.preventDefault(); history.pushState(null, '', location.pathname + location.search); go(); }
    else if (a.getAttribute('href') === location.hash) { e.preventDefault(); go(); }
  });
  window.addEventListener('popstate', function () { if (!location.hash && cur) go(); });
  function start() { H.classList.remove('rtl-la', 'rtl-both', 'rtl-en'); H.classList.add('rtl-' + lang()); go(); }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', start); else start();
})();
