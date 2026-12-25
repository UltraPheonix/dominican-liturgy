/* processions.html (tools/proc/page.js, put into the page by build_proc.py). The first page is a list; a procession opens on its own place (#ascensio), its notes are drawn only then. The settings stand behind one button, as on Sacraments + Rites. */
(function () {
  'use strict';
  var d = document, H = d.documentElement, main = d.getElementById('proc'), KEY = 'proc', cur = null, y0 = 0, open = false, S = {rub: 'en', chant: 'yes', v: 2};
  try { var sv = JSON.parse(localStorage.getItem(KEY) || '{}'); if (sv.v === 2 && sv.rub === 'full') S.rub = 'full'; if (sv.chant === 'no') S.chant = 'no'; } catch (e) {}
  function all(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  function el(t, a, kids) { var e = d.createElement(t); Object.keys(a || {}).forEach(function (k) { if (k === 'text') e.textContent = a[k]; else if (k === 'html') e.innerHTML = a[k]; else e.setAttribute(k, a[k]); }); (kids || []).forEach(function (c) { if (c) e.appendChild(c); }); return e; }
  function secOf(x) { return x && x.closest('.pc-sec'); }

  // ---- the notes: those of the procession (or of the fold) that is open
  var G = all('.pc-gabc').map(function (b, i) { b.setAttribute('data-i', i); return b.querySelector('script').textContent; });   // (kept: the drawing takes the place of the score)
  function score(b) { var g = G[+b.getAttribute('data-i')]; return window.OPNames && OPNames.gabc ? OPNames.gabc(g) : g; }
  function opts(b, x) { var o = {label: b.getAttribute('data-label') || '', mode: b.getAttribute('data-mode') || '', keepTP: true, dropCap: !!b.getAttribute('data-label')}; Object.keys(x || {}).forEach(function (k) { o[k] = x[k]; }); return o; }
  function notes(r) { if (S.chant === 'no') return; all('.pc-gabc', r).forEach(function (b) { if (b.__done || b.closest('details:not([open])')) return; b.__done = true; OPChant.render(b, score(b), opts(b)); }); }
  all('.pc-fold').forEach(function (f) { f.addEventListener('toggle', function () { if (f.open) notes(f); }); });

  // ---- the directions: short and plain (tools/proc/dirs.txt); a tap opens the book's own rubric; Settings, Rubrics, In full shows them all
  all('.pr-rub').forEach(function (r) {
    var e = r.querySelector('.pr-en'), t = e ? e.textContent : '', k = Object.keys(DIR).filter(function (x) { return t.indexOf(x) === 0; })[0]; if (!k) return;
    var p = el('p', {class: 'pc-dir', lang: 'en', role: 'button', tabindex: '0', 'aria-expanded': 'false', html: DIR[k].replace(/&/g, '&amp;').replace(/\*([^*]+)\*/g, '<i>$1</i>')}), tog = function () { p.setAttribute('aria-expanded', r.classList.toggle('open') ? 'true' : 'false'); };
    r.classList.add('pc-has'); r.insertBefore(p, r.firstChild); p.addEventListener('click', function () { if (!String(window.getSelection())) tog(); }); p.addEventListener('keydown', function (x) { if (x.key === 'Enter' || x.key === ' ') { x.preventDefault(); tog(); } });
  });

  // ---- the settings
  function look() { H.classList.toggle('pc-ren', S.rub === 'en'); H.classList.toggle('pc-words', S.chant === 'no'); try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  function lang() { try { return localStorage.getItem('enMode') ? OPLang.get() : 'both'; } catch (e) { return 'both'; } }
  function langName() { return OPLang.names.filter(function (x) { return x[0] === lang(); })[0][1]; }
  function keep(f) { var a = all('.pc-sec.on > *, .pc-sec.on .pc-fold[open] > *').filter(function (x) { return x.getClientRects().length && x.getBoundingClientRect().bottom > 80; })[0], t = a && a.getBoundingClientRect().top; f(); if (a && a.getClientRects().length && window.scrollY > 200) window.scrollBy(0, a.getBoundingClientRect().top - t); }   // (what was being read stays where it was)
  function row(label, seg, many) { seg.classList.toggle('pc-many', !!many); return el('div', {class: 'pc-row2'}, [el('span', {class: 'pc-k', text: label}), seg]); }
  function sheet(on) { open = on; H.classList.toggle('pc-open', on); sb.setAttribute('aria-expanded', on ? 'true' : 'false'); if (on) done.focus({preventScroll: true}); else sb.focus({preventScroll: true}); }
  var SLID = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" d="M4 7h9m5 0h2M4 17h2m5 0h9"/><circle cx="15.5" cy="7" r="2.3" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="8.5" cy="17" r="2.3" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>';
  var up = el('a', {class: 'pc-up hide-print', href: '#list', html: '<svg width="8" height="13" viewBox="0 0 9 15" aria-hidden="true"><path d="M7.5 1.5 1.5 7.5 7.5 13.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>Processions'}), h1 = el('h1', {class: 'pc-title'});
  var sb = el('button', {type: 'button', class: 'pc-setbtn', 'aria-expanded': 'false', 'aria-label': 'Settings', html: SLID + '<span></span>'});
  var pb = el('button', {type: 'button', class: 'pc-print', 'aria-label': 'Print or save as PDF', html: '<svg width="17" height="17" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M6 9V3h12v6M6 17H4a1 1 0 0 1-1-1v-6a1 1 0 0 1 1-1h16a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1h-2M7 14h10v7H7z"/></svg><span>Print</span>'});
  var done = el('button', {type: 'button', class: 'pc-done', text: 'Done'}), back = el('div', {class: 'pc-back hide-print'}), rows = el('div', {});
  var act = el('div', {class: 'pc-act hide-print'}, [sb, pb, back, el('aside', {class: 'pc-side hide-print', 'aria-label': 'Settings of this page'}, [el('div', {class: 'pc-sideh'}, [el('h2', {text: 'Settings'}), done]), rows])]);
  // the head: the picture of the day or the saint (art/pd, all in the public domain; js/art.js has the names), the way back, the name and the book's title
  var ART = {genere: 'met435617', aspersio: 'cma127746', resurrectio: 'cma78982', ascensio: 'met436835', corpus: 'met437527', purificatio: 'met437298', dominici: 'met436054', assumptio: 'aic87479', bmv: 'aic16257', salve: 'aic25774', lauretanae: 'aic80526',
    'sanctorum-ordinis': 'nga47219', sanctorum: 'met461011', belli: 'aic234781', tedeum: 'met437607', rogationes: 'met670693', litaniae: 'met437743', extraordinariae: 'aic236975', defuncti: 'cma109283', hebdomada: 'cma109283', rosarium: 'met437216', nomen: 'met459063',
    sacramentum: 'met437527', 'altare-rosarii': 'met232207', 'altare-dominici': 'met436054', passio: 'aic56133', appendix1930: 'cma129220'};
  var img = el('img', {alt: '', decoding: 'async'}), hla = el('p', {class: 'pc-hla', lang: 'la'}), hero = el('header', {class: 'pc-hero'}, [el('div', {class: 'pc-pic', 'aria-hidden': 'true'}, [img]), up, h1, hla, act]);
  // the faces in sight, whatever the size (js/shell.js, which runs after this)
  var held = ''; function fit(A) { held = A; if (window.OPPictureIn) OPPictureIn(img.parentNode, A, function (p) { img.style.objectPosition = p; }); }
  window.addEventListener('load', function () { if (held) fit(held); });
  var tip = el('p', {class: 'pc-tip hide-print', text: 'Tap any line, or the notes, to see what it means.'});
  function said() { sb.querySelector('span').textContent = langName(); tip.hidden = lang() !== 'tap'; rubRow.hidden = lang() === 'en'; }
  var lr = OPLang.row(OPLang.names, lang(), 'Language', function (v) { keep(function () { OPLang.set(v); }); said(); });
  var rubRow = row('Rubrics', OPLang.row([['en', 'Short'], ['full', 'In full']], S.rub, 'Rubrics', function (v) { S.rub = v; keep(look); }));
  rows.appendChild(row('Language', lr, true)); rows.appendChild(rubRow);
  rows.appendChild(row('Chant', OPLang.row([['yes', 'Notes'], ['no', 'Words only']], S.chant, 'Chant', function (v) { S.chant = v; keep(function () { look(); if (cur) notes(cur); }); })));
  sb.addEventListener('click', function () { sheet(!open); }); done.addEventListener('click', function () { sheet(false); }); back.addEventListener('click', function () { sheet(false); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && open) sheet(false); });
  d.addEventListener('oplang', function (e) { lr.set(e.detail); said(); });   // (changed in the site's own settings)
  // Latin only: a tap on the notes shows the English under them, as a tap on a line does (js/ui.js); a tap on a note while the player is open belongs to the player
  main.addEventListener('click', function (e) {
    var b = e.target.closest('.pc-gabc'); if (!b || !d.body.matches('.en-tap.en-set') || e.target.closest('button, a') || (d.body.classList.contains('pl-open') && e.target.closest('.pn'))) return;
    var t = b.parentNode.querySelector('.pc-txt'); if (t) t.classList.toggle('show-en');
  });

  // ---- where one is in a long procession: the parts in one row, the one being read marked
  var jump = null, heads = [];
  function short(h) { var s = h.querySelector('.pr-h-en') || h; return s.textContent.replace(/\s*\((pp?\. .*|Cær.*)\)$/, '').replace(/,.*$/, '').replace(/^At the (\w+ station|entrance)/, function (m, a) { return a.charAt(0).toUpperCase() + a.slice(1); }).replace(/^At (the|a) /, 'The ').replace(/^The (\w+) station$/, function (m, a) { return a.charAt(0).toUpperCase() + a.slice(1) + ' station'; }); }
  function parts(sec) {
    if (jump) jump.remove(); jump = null; heads = all('.pc-h', sec).filter(function (h) { return !h.closest('.rt-fold'); }); if (heads.length < 3) return;
    var row = el('div', {class: 'pc-steps'}, heads.map(function (h) { var a = el('a', {href: '#' + h.id, text: short(h)}); a.addEventListener('click', function () { if (location.hash === '#' + h.id) h.scrollIntoView(); }); return a; })), b = el('button', {type: 'button', class: 'pc-jset', 'aria-label': 'Settings', html: SLID});
    b.addEventListener('click', function () { if (window.innerWidth > 760) window.scrollTo(0, 0); sheet(true); });   // (once the picture is out of sight)
    jump = el('nav', {class: 'pc-jump hide-print', 'aria-label': 'Parts of this procession'}, [row, b]); sec.insertBefore(jump, hero.nextSibling); mark();
  }
  function mark() {   // the part being read is marked in the row
    if (!jump) return; var i = -1, lim = window.innerHeight * .3; heads.forEach(function (h, k) { if (h.getBoundingClientRect().top < lim) i = k; }); jump.classList.toggle('past', hero.getBoundingClientRect().bottom < 0);
    if (jump.at === i) return; jump.at = i; var row = jump.firstChild; all('a', row).forEach(function (a, k) { a.classList.toggle('on', k === i); }); var l = row.children[Math.max(i, 0)]; if (row.scrollTo) row.scrollTo({left: l.offsetLeft - (row.clientWidth - l.offsetWidth) / 2, behavior: 'smooth'});
  }
  var tick = false; window.addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(function () { tick = false; mark(); }); } }, {passive: true});

  // ---- the screen stays on while a procession is open
  var lock = null;
  function awake() { if (!('wakeLock' in navigator)) return; if (cur && d.visibilityState === 'visible') { if (!lock) navigator.wakeLock.request('screen').then(function (w) { lock = w; w.addEventListener('release', function () { lock = null; }); }).catch(function () {}); } else if (lock) { lock.release().catch(function () {}); lock = null; } }
  d.addEventListener('visibilitychange', awake);

  // ---- which procession: the address says it (#ascensio; #proc-thomas opens the fold of St Thomas)
  function route() {
    var id = ''; try { id = decodeURIComponent(location.hash.slice(1)); } catch (e) {}
    var t = id && d.getElementById(id), sec = secOf(t), fold = t && t.closest('.pc-fold'), was = cur; if (open) sheet(false);
    unprint(); if (!cur && sec) y0 = window.scrollY;
    H.classList.toggle('pc-one', !!sec); d.body.classList.toggle('ph-pic', !!sec);   // (also when the address names nothing on this page: the list, not an empty page)
    if (sec !== cur) {
      if (cur) cur.classList.remove('on'); cur = sec;
      if (sec) {
        sec.classList.add('on'); var h2 = sec.querySelector('.pr-ph'); h1.textContent = sec.getAttribute('data-name');
        var A = ART[h2.id] || ART.genere; img.src = 'art/pd/w/' + A + '.webp'; fit(A); hla.textContent = h2.firstChild.textContent;
        sec.insertBefore(hero, h2); sec.insertBefore(tip, h2.nextSibling); parts(sec); notes(sec);
      }
      d.title = 'Dominican Rite — ' + (sec ? h1.textContent : 'Processions'); awake();
    }
    if (!sec) { window.scrollTo(0, was ? y0 : 0); return; }
    if (fold && !fold.open) { fold.open = true; notes(fold); }
    if (t.matches('.pr-ph')) window.scrollTo(0, 0); else (fold && fold.querySelector('.pc-h') === t ? fold : t).scrollIntoView();
  }
  window.addEventListener('hashchange', route);

  // ---- print, or save as PDF: this procession; of those folded, the ones that are open, or all of them. The notes are drawn again at the width of the paper while the window is open (the pages must be ready in the tap itself)
  function unprint() { var p = d.getElementById('pcPrint'); if (p) p.remove(); H.classList.remove('pc-printing'); }
  function paper() {
    var c = cur.cloneNode(true), box = el('div', {class: 'pc-draw'}), some = all('.pc-fold[open]', c).length, p = Promise.resolve();
    all('.pc-hero, .pc-tip, .pc-jump, .pc-foot, .pc-to, .pr-sect', c).forEach(function (x) { x.remove(); });
    all('.pc-fold', c).forEach(function (f) { if (some && !f.open) { f.remove(); return; } var w = el('div', {class: 'pp-f'}); w.appendChild(f.querySelector('.pc-h')); f.querySelector('summary').remove(); while (f.firstChild) w.appendChild(f.firstChild); f.parentNode.replaceChild(w, f); });
    var h = c.querySelector('.pr-ph'), en = h.querySelector('.pr-h-en'), pp = (/pp?\. [\d–]+$/.exec(en.textContent) || [''])[0]; en.remove(); h.remove();
    all('[id]', c).forEach(function (x) { x.removeAttribute('id'); });
    box.appendChild(el('header', {class: 'pp-h'}, [el('h1', {html: h1.textContent.replace(/&/g, '&amp;') + '<span lang="la">' + h.innerHTML + '</span>'}), el('p', {text: 'Processionarium O.P. ' + (cur.querySelector('#appendix1930') ? '1930' : '1913') + ', ' + pp})]));
    while (c.firstChild) box.appendChild(c.firstChild); box.appendChild(el('p', {class: 'pp-end', text: 'dominicanrite.com. The English is an unofficial AI translation, not yet checked by a human translator.'}));
    d.body.appendChild(box);
    all('.pc-dir', box).forEach(function (p) { var r = p.parentNode; if (S.rub === 'full') p.remove(); else { all(':scope > :not(.pc-dir)', r).forEach(function (x) { x.remove(); }); p.className = 'pr-en'; } });   // (on paper as on the page: short, or in full)
    if (S.rub !== 'full') all('.pr-rub', box).forEach(function (r) { r.classList.add('pp-one'); });
    if (S.chant === 'no') { all('.pc-gabc', box).forEach(function (b) { b.remove(); }); all('.pc-same', box).forEach(function (b) { b.classList.remove('pc-same'); }); }
    all('.pc-gabc', box).forEach(function (b, i) { p = p.then(function () { if (!box.isConnected) return; var g = score(b), n = el('div', {class: 'chant'}); b.parentNode.replaceChild(n, b); return OPChant.render(n, g, opts(b, {width: 640, now: true})); }).then(function () { return i % 4 ? 0 : new Promise(function (ok) { setTimeout(ok, 0); }); }); });
    return {box: box, ready: p.then(function () { all('.pl-row, .pl-btn', box).forEach(function (x) { x.remove(); }); })};
  }
  pb.addEventListener('click', function () {
    var dl = el('dialog', {class: 'pc-dlg hide-print', 'aria-labelledby': 'pcDlg'}), L = lang(), go = el('button', {type: 'button', class: 'pc-go', text: 'Print or save as PDF', disabled: ''}), no = el('button', {type: 'button', class: 'pc-no', text: 'Cancel'}), pr = paper();
    var radio = function (v, a, on) { var i = el('input', {type: 'radio', name: 'pcl', value: v}); i.checked = on; return el('label', {class: 'pc-rad'}, [i, el('span', {html: '<b>' + a + '</b>'})]); };
    var folds = all('.pc-fold', cur).length, n = all('.pc-fold[open]', cur).length;
    dl.appendChild(el('h2', {id: 'pcDlg', text: 'Print or save as PDF'}));
    if (folds) dl.appendChild(el('p', {text: n ? 'What you have opened on the page is printed.' : 'All of it is printed. To print only one, open it on the page first.'}));
    dl.appendChild(el('fieldset', {}, [el('legend', {text: 'Language'}), radio('both', 'Latin and English', L === 'both' || L === 'first'), radio('la', 'Latin only', L === 'tap'), radio('en', 'English only', L === 'en')]));
    dl.appendChild(el('p', {text: 'To keep a PDF, choose “Save as PDF” in the print window. On an iPhone, tap Share there, then Save to Files.'}));
    dl.appendChild(el('div', {class: 'pc-dbtn'}, [no, go]));
    var shut = function (x) { if (dl.close) dl.close(); dl.remove(); if (x) pr.box.remove(); };
    no.addEventListener('click', function () { shut(1); }); dl.addEventListener('cancel', function (e) { e.preventDefault(); shut(1); }); dl.addEventListener('click', function (e) { if (e.target === dl) shut(1); });
    pr.ready.then(function () { go.disabled = false; });
    go.addEventListener('click', function () {
      var l = dl.querySelector('[name=pcl]:checked').value; shut(); unprint(); pr.box.id = 'pcPrint'; pr.box.className = l === 'both' ? (lang() === 'first' ? 'pp-first' : '') : 'pp-' + l; H.classList.add('pc-printing'); window.print();
    });
    d.body.appendChild(dl); if (dl.showModal) dl.showModal(); else dl.setAttribute('open', '');
  });

  look(); said(); if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', said); route();
})();
