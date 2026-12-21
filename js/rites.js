/* Other Sacraments + Rites (rites.html), asked for by Joseph on 21 Dec 2026: the rites of the Order outside the Mass and the Office, from the Order's own
   books, in Latin and English. The texts are data/rites/*.json, built by tools/rites/build.py; nothing of a rite is written here.
   - Each rite has its own tab (rites.html#anointing; #anointing-un opens it at a section).
   - The choices are a plain panel of settings behind the Settings button: it opens under the button on a computer, as a sheet on a phone. The rite builds itself from them (Joseph, 21 Dec: "the rites should build themselves based on the options"): only what is said and done in the case chosen stands on the page;
     nothing is struck out or folded away as "not chosen".
   - Two editions, never mixed. A word that changes is {friar|sister|friars|sisters} in the data; [[choice=value|words]] stand only in that case.
   - Rubrics short (one paragraph in English, a tap opens the whole rubric) or in full. Print or save as PDF: this rite, or all of them. All choices stay on the device. */
(function () {
  'use strict';
  var d = document, H = d.documentElement, box = d.getElementById('rites'); if (!box) return;
  var FAC = 'These are the texts of the Order’s books as they stood. A priest uses them within the faculties and permissions he has.';
  var TABS = [
    {id: 'confession', file: 'penance', tab: 'Confession', la: 'Absolutiones', en: 'Absolution in Confession'},
    {id: 'general', file: 'penance', tab: 'General absolution', la: 'Absolutio generalis', en: 'General Absolution', ed: '1909'},
    {id: 'anointing', file: 'anointing', tab: 'Anointing', la: 'De Sacramento Extremæ Unctionis', en: 'The Anointing of a Sick Friar'},
    {id: 'dying', file: 'anointing', tab: 'Blessing of the dying', la: 'Benedictio Apostolica in articulo mortis', en: 'The Apostolic Blessing at the Hour of Death'}];
  var SHORT = {ad: 'Procession', 'in': 'In the sickroom', ven: 'Pardon and Confiteor', ps: 'Penitential Psalms', un: 'Anointing', or: 'Prayers', abs: 'Absolution', mort: 'Blessing at the hour of death', com: 'Holy Communion', fin: 'Conclusion', obit: 'If death comes'};
  var DATA = {}, PS = null, cur = null, KEY = 'rites2';
  var DEF = {era: 'new', rub: 'short', who: 'm', sex: 'm', num: 'one', pen: 'cleric', form: 'com', grp: 'friars', occ: 'feast', priest: 'no', unct: 'all', comm: 'no', death: 'no', time: 'whole'};
  var S = {}; Object.keys(DEF).forEach(function (k) { S[k] = DEF[k]; });
  try { var sv = JSON.parse(localStorage.getItem(KEY) || '{}'); Object.keys(DEF).forEach(function (k) { if (typeof sv[k] === 'string') S[k] = sv[k]; }); } catch (e) {}
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  var NAME = {la: '', en: ''};   // for this visit only: it is a sick person's name, and is not kept on the device

  function el(t, a, kids) {
    var e = d.createElement(t); Object.keys(a || {}).forEach(function (k) { if (k === 'text') e.textContent = a[k]; else if (k === 'html') e.innerHTML = a[k]; else e.setAttribute(k, a[k]); });
    (kids || []).forEach(function (c) { if (c) e.appendChild(typeof c === 'string' ? d.createTextNode(c) : c); }); return e;
  }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function lang() { return window.OPPageLang ? OPPageLang.get('ritesLang') : 'both'; }
  function tabOf(id) { return TABS.filter(function (t) { return t.id === id; })[0]; }
  function edOf(t, o) { if (t.ed) return t.ed; var E = DATA[t.file].editions, k = Object.keys(E), i; for (i = 0; i < k.length; i++) if (E[k[i]].era === o.era) return k[i]; return k[0]; }
  function partsOf(t, o) { return DATA[t.file].editions[edOf(t, o)].parts; }
  function P(t, o, id) { return partsOf(t, o).filter(function (p) { return p.id === id; })[0]; }
  function copy(o, x) { var n = {}; Object.keys(o).forEach(function (k) { n[k] = o[k]; }); Object.keys(x || {}).forEach(function (k) { n[k] = x[k]; }); return n; }

  // ---- a line's text: the words that change, the cases, what the book shortens, the words said inside a rubric
  function form(t, o) {
    if (t.file === 'penance') return t.id === 'general' ? (o.grp === 'sisters' ? 3 : 2) : o.pen === 'woman' ? 1 : 0;
    return {m: 0, f: 1, mm: 2, ff: 3}[o.who] || 0;
  }
  function txt(c, s, L) {
    var i = form(c.t, c.o), nm = NAME[L].trim(), pl = i > 1, out = esc(s);
    out = out.replace(/\[\[([a-z]+)=([a-z,]+)\|(.*?)\]\]/g, function (m, id, vs, t) {
      if (c.o[id] === '*') return vs === 'sisters' ? ' ' + t : t;   // every case (all the rites, printed): as the book prints it, brackets and all
      if (vs.split(',').indexOf(c.o[id]) < 0) return '';
      return t.replace(/^\((?:vel |or )?(.*)\)$/, '$1');   // the book's brackets mean "in this case": the case is chosen, so the words simply stand
    });
    out = out.replace(/\s·\s*(?=$|[),;.])/g, '').replace(/(^|\()\s*(?:·\s)?/g, '$1').replace(/ {2,}/g, ' ').replace(/ (?=[,;:.])/g, '');
    out = out.replace(/\{([^{}]*)\}/g, function (m, t) {
      if (t === 'N') return nm ? '<span class="rt-n">' + esc(nm) + '</span>' : pl ? (L === 'la' ? 'N. et N.' : 'N. and N.') : 'N.';
      return t.split('|')[i];
    });
    return out.replace(/\[\+([^\]]*)\]/g, '$1').replace(/\*([^*]+)\*/g, '<b class="rb-inc">$1</b>').replace(/⁎/g, '*').replace(/✠/g, '<span class="rt-x">✠</span>');
  }
  function pg(src) { return src.replace(/ \(pdf [^)]*\)/, ''); }
  function shortPg(src) { return pg(src).replace(/^.*?, (vol\. 1, )?(?=pp?\. )/, ''); }
  function bookOf(src) { return pg(src).replace(/, (vol\. 1, )?pp?\. .*$/, ''); }
  function range(ls) {   // the pages of a section, beside its heading
    var n = [], star = false; ls.forEach(function (l) { if (l.ref || l.help || l.k === 'S') return; (shortPg(l.src).match(/\d+\*?/g) || []).forEach(function (x) { if (/\*/.test(x)) star = true; n.push(parseInt(x, 10)); }); });
    if (!n.length) return ''; var a = Math.min.apply(null, n), b = Math.max.apply(null, n), q = star ? '*' : ''; return a === b ? 'p. ' + a + q : 'pp. ' + a + q + '–' + b + q;
  }

  var MARK = {V: '℣.', A: '℟.'}, CLS = {R: 'rt-rub', V: 'rt-v', A: 'rt-a', P: 'rt-pr', O: 'rt-o', F: 'rt-f', T: 'rt-t', H: 'rt-h', H2: 'rt-h2'};
  function where(l) {
    if (l.help) return 'Not printed in this place: from the ' + pg(l.src).replace('Breviarium', 'Breviary of');
    return (l.ref ? 'from ' : '') + shortPg(l.src);
  }
  function pair(c, l, cite) {
    var pre = MARK[l.k] ? '<span class="rt-m">' + MARK[l.k] + '</span> ' : l.lab ? '<span class="rt-m">' + l.lab + '</span> ' : '';
    var one = function (L) { var a = L === 'en' ? l.afteren || '' : l.after || ''; return pre + txt(c, l[L], L) + (a ? ' <span class="rt-cite">' + esc(a) + '</span>' : ''); };
    return '<div class="rt-pair"><p class="rt-la" lang="la">' + one('la') + '</p><p class="rt-en" lang="en">' + one('en') + '</p></div>' + (cite ? '<p class="rt-pg">' + esc(cite) + '</p>' : '');
  }
  function notes(l, into) { if (l.fix) into.appendChild(el('p', {class: 'rt-note', text: l.fix})); if (l.note) into.appendChild(el('p', {class: 'rt-note', text: l.note})); }
  function line(c, l) {
    var b = el('div', {class: 'rt-l ' + CLS[l.k] + (l.help ? ' rt-help' : ''), html: pair(c, l, l.help || (l.k === 'R' && c.o.rub === 'full') ? where(l) : '')});
    notes(l, b); return b;
  }
  // rubrics that follow one another, short: one paragraph, each sentence opening its whole rubric under it
  function rubrics(c, ls) {
    var w = el('div', {class: 'rt-l rt-rubs'}), p = el('p', {class: 'rt-short'});
    ls.forEach(function (l, i) {
      var b = el('span', {role: 'button', tabindex: '0', class: 'rt-r', 'aria-expanded': 'false', html: txt(c, l.sh, 'en')}), f = el('div', {class: 'rt-whole', hidden: '', html: pair(c, l, where(l))}); notes(l, f);
      var flip = function () { var on = f.hidden; f.hidden = !on; b.setAttribute('aria-expanded', on ? 'true' : 'false'); };
      b.addEventListener('click', flip); b.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); flip(); } });
      if (i) p.appendChild(d.createTextNode(' ')); p.appendChild(b); w.appendChild(f);
    });
    w.insertBefore(p, w.firstChild); return w;
  }
  function psalms(c, l, glo) {
    var w = el('details', {class: 'rt-ps', id: c.t.id + '-psalmi'}), Q = (PS || {})[l.ed] || []; if (c.print) w.open = true;
    w.appendChild(el('summary', {html: '<span><b>The seven Penitential Psalms</b><small>Psalms 6, 31, 37, 50, 101, 129 and 142. The community says them standing.</small></span>'}));
    Q.forEach(function (q) {
      var s = el('section', {class: 'rt-psalm'}); s.appendChild(el('h4', {html: 'Psalm' + (lang() === 'la' ? 'us' : '') + ' ' + q.n + ' <small>p. ' + q.p + '</small>'}));
      q.v.forEach(function (v) {
        s.appendChild(el('div', {class: 'rt-pair', html: '<p class="rt-la" lang="la">' + esc(v[1]).replace(/[*†]/g, '<span class="rt-m">$&</span>') + '</p><p class="rt-en" lang="en">' + esc(v[2]) + '</p>'}));
        if (v[3]) s.appendChild(el('p', {class: 'rt-note', text: v[3]}));
      });
      if (glo) s.appendChild(el('div', {class: 'rt-pair rt-glo', html: '<p class="rt-la" lang="la">' + esc(glo.la) + '</p><p class="rt-en" lang="en">' + esc(glo.en) + '</p>'}));
      w.appendChild(s);
    });
    if (glo) w.appendChild(el('p', {class: 'rt-note', text: 'The Processional prints only “Glória Patri” after each psalm; its words here are from the ' + pg(glo.src).replace('Breviarium', 'Breviary of') + '.'}));
    return w;
  }

  // ---- what of a section stands in the case chosen
  var CASE = /^(For a layman the word|For sisters, or for lay brothers only|For several together)/;   // rubrics that only tell what the choices already do: in full rubrics
  function starts(l, x) { return l.la.indexOf(x) === 0; }
  function linesOf(c, p) {
    var o = c.o, ls = p.lines.filter(function (l) { var m = l['if'] && l['if'].split('='); return !m || o[m[0]] === '*' || m[1].split(',').indexOf(o[m[0]]) >= 0; });
    if (p.id === 'un' && o.unct === 'one') ls = ls.filter(function (l) { return !starts(l, 'primo faciens'); });   // the order of the six places
    if (p.id === 'mort') ls = dyingLines(ls, c.t.id === 'dying' ? o.time : 'whole');
    if (p.id === 'jub') ls = jubilee(c, ls);
    if (o.rub === 'short') ls = ls.filter(function (l) { return !(l.k === 'R' && l.sh && CASE.test(l.sh)); });
    return ls;
  }
  // the blessing at the hour of death in the four cases of its own rubrics; "ut supra" gives the words themselves
  function dyingLines(ls, time) {
    var at = function (f) { return ls.filter(f)[0]; }, sh = function (x) { return at(function (l) { return l.k === 'R' && (l.sh || '').indexOf(x) === 0; }); };
    var fi = function (x) { return at(function (l) { return l.k === 'F' && starts(l, x); }); };
    var near = sh('If {he|she|he|she} is so near'), very = sh('If death presses'), need = sh('In necessity'), head = ls.filter(function (l) { return l.k === 'H' || l.k === 'H2'; }), i = ls.indexOf(near);
    var A = fi('Dóminus noster'), B = fi('Per sacrosáncta'), C = fi('Benedícat'), after = function (l) { return ls[ls.indexOf(l) + 1]; };
    if (time === 'near') return head.concat([near, A, B, C]);
    if (time === 'very') return head.concat([very, after(very)], /et benedíco/.test(after(very).la) || !sh('Then “Per sacrosáncta”') ? [] : [B, C]);
    if (time === 'need' && need) return head.concat([need, after(need)]);
    if (time === '*') return ls;
    return i > 0 ? ls.slice(0, i) : ls;
  }
  // the form for a Jubilee sends to the common form for two prayers ("Misereátur tui, etc. Dóminus noster, etc., ut pag. ..."): they stand here
  function jubilee(c, ls) {
    var com = P(c.t, c.o, 'com').lines, out = [];
    ls.forEach(function (l) { out.push(l); if (l.go === 'com') com.forEach(function (x) { if (starts(x, 'Misereátur tui') || starts(x, 'Dóminus noster')) { var y = copy(x); y.ref = 1; out.push(y); } }); });
    return out;
  }
  function section(c, p) {
    var ls = linesOf(c, p), glo = ls.filter(function (l) { return l.gloria; })[0], run = [], body = el('div', {class: 'rt-body'});
    var flush = function () { if (run.length) body.appendChild(rubrics(c, run)); run = []; };
    ls.forEach(function (l) {
      if (l.gloria) return;
      if (l.k === 'R' && c.o.rub === 'short' && l.sh && !l.full) { run.push(l); return; }
      flush(); body.appendChild(l.k === 'S' ? psalms(c, l, glo) : line(c, l));
    }); flush();
    var r = range(ls), h = el('h2', {class: 'rt-t2' + (p.la ? ' rt-two' : ''), html: (p.la ? '<span class="rt-la" lang="la">' + esc(p.la) + '</span><span class="rt-en" lang="en">' + esc(p.en) + '</span>' : '<span>' + esc(p.en) + '</span>') + (r ? ' <small class="rt-pp">' + r + '</small>' : '')});
    return el('section', {class: 'rt-part', id: (c.print ? 'pr-' : '') + c.t.id + '-' + p.id}, [c.t.id === 'dying' ? null : h, body]);   // (the blessing of the dying prints its own title)
  }
  function build(c) {
    var t = c.t, o = c.o, ids;
    if (t.id === 'confession') ids = o.form === '*' ? ['com', 'brevior', 'mortis', 'jub', 'frep', 'not'] : [o.form].concat(o.form === 'mortis' || o.form === 'frep' ? [] : ['not']);
    else if (t.id === 'general') { var g = o.grp === 'sisters'; ids = o.occ === '*' ? ['genf', 'gens', 'leo', 'elf', 'els'] : [o.occ === 'leo' ? 'leo' : o.occ === 'el' ? (g ? 'els' : 'elf') : (g ? 'gens' : 'genf')]; }
    else if (t.id === 'dying') ids = ['mort'];
    else ids = ['ad', 'in', 'ven', 'ps', 'un', 'or', 'abs'].concat(o.death === 'yes' ? ['mort'] : [], o.comm === '*' ? ['fin', 'com'] : o.comm === 'yes' ? ['com'] : ['fin'], ['obit']);
    var w = el('div', {class: 'rt-text'}); ids.forEach(function (id) { var p = P(t, o, id); if (p) w.appendChild(section(c, p)); });
    return w;
  }

  // ---- the settings: one row for each choice, plain buttons (Joseph, 21 Dec: "just give a simple settings view"; "in a button, not always there")
  var open = false;
  function row(id, label, opts, dflt) {
    var v = S[id]; if (!opts.some(function (x) { return x[0] === v; })) v = S[id] = dflt || opts[0][0];
    var g = el('div', {class: 'seg pl-lang' + (opts.some(function (x) { return x[1].length > (opts.length > 3 ? 8 : 14); }) ? (opts.length === 3 ? ' rt-many rt-stack' : ' rt-many') : ''), role: 'radiogroup', 'aria-label': label, 'data-c': id});
    var choose = function (x, focus) { if (x === S[id]) return; S[id] = x; save(); draw(true); if (focus) { var f = d.querySelector('#rites [data-c="' + id + '"] [aria-checked="true"]'); if (f) f.focus({preventScroll: true}); } };
    opts.forEach(function (x) { var on = x[0] === v, b = el('button', {type: 'button', role: 'radio', 'aria-checked': on ? 'true' : 'false', tabindex: on ? '0' : '-1', 'data-v': x[0], text: x[1]}); if (on) b.className = 'on'; b.addEventListener('click', function () { choose(x[0], true); }); g.appendChild(b); });
    g.addEventListener('keydown', function (e) { var n = /^Arrow(Right|Down)$/.test(e.key) ? 1 : /^Arrow(Left|Up)$/.test(e.key) ? -1 : 0; if (!n) return; e.preventDefault(); var q = opts.map(function (x) { return x[0]; }).indexOf(S[id]); choose(opts[(q + n + opts.length) % opts.length][0], true); });
    return el('div', {class: 'rt-row'}, [el('span', {class: 'rt-k', 'aria-hidden': 'true', text: label}), g]);
  }
  function nameRow(L, label, ph) {
    var i = el('input', {type: 'text', id: 'rtName-' + L, placeholder: ph, autocomplete: 'off', spellcheck: 'false', autocapitalize: 'words', maxlength: '60'}); i.value = NAME[L];
    i.addEventListener('input', function () { NAME[L] = i.value; var t = d.querySelector('#rites .rt-text'); if (t) t.replaceWith(build({t: tabOf(cur), o: S})); });
    return el('div', {class: 'rt-row'}, [el('label', {class: 'rt-k', for: 'rtName-' + L, text: label}), i]);
  }
  var NY = [['no', 'No'], ['yes', 'Yes']];
  function settings(t, r) {
    S.who = S.num === 'more' ? (S.sex === 'f' ? 'ff' : 'mm') : S.sex;   // friar or sister, one or several: which of the four forms of the words
    var b = el('div', {class: 'rt-rows'}), add = function (x) { b.appendChild(x); }, f = S.sex === 'f';
    if (t.id === 'confession') {
      add(row('pen', 'The penitent is', [['cleric', 'A cleric'], ['lay', 'A layman'], ['woman', 'A woman']]));
      var forms = [['com', 'Common form'], ['brevior', 'Shorter form'], ['mortis', 'In danger of death'], ['jub', 'For a Jubilee']]; if (P(t, S, 'frep')) forms.push(['frep', 'Sudden death (Formularium, 1913)']);
      add(row('form', 'Form of absolution', forms));
    } else if (t.id === 'general') {
      add(row('occ', 'When', [['feast', 'Great feasts and Chapters'], ['leo', 'With plenary indulgence'], ['el', 'Before an election']]));
      add(row('grp', 'Given to', S.occ === 'leo' ? [['friars', 'The friars'], ['conv', 'Lay brothers only'], ['sisters', 'The sisters']] : [['friars', 'The friars'], ['sisters', 'The sisters']]));
    } else {
      add(row('sex', 'The sick person is', [['m', 'A friar'], ['f', 'A sister']])); add(row('num', 'How many are sick', [['one', 'One'], ['more', 'Several']]));
      if (t.id === 'anointing') {
        if (S.who === 'm') add(row('priest', 'Is the friar a priest?', NY)); else S.priest = 'no';
        add(row('unct', 'Places anointed', [['all', 'All six'], ['one', 'One, in urgent need']])); add(row('comm', 'Give Holy Communion', NY)); add(row('death', 'Add the blessing at the hour of death', NY));
      } else {
        var tm = [['whole', 'For the whole rite'], ['near', 'None for the prayers'], ['very', 'Death is very near']]; if (P(t, S, 'mort').lines.some(function (l) { return (l.sh || '').indexOf('In necessity') === 0; })) tm.push(['need', 'Only a moment']);
        add(row('time', 'Time left', tm));
      }
      if (t.id === 'dying' ? S.time === 'whole' : S.death === 'yes') { add(nameRow('la', 'Name in Latin (accusative)', f ? 'Catharínam' : 'Thomam')); add(nameRow('en', 'Name in English', f ? 'Catharine' : 'Thomas')); }
    }
    b.appendChild(el('hr'));
    if (!t.ed) add(row('era', t.file === 'penance' ? 'Breviary of' : 'Processionarium of', Object.keys(r.editions).map(function (k) { return [r.editions[k].era, r.editions[k].label]; })));
    add(row('rub', 'Rubrics', [['short', 'Short'], ['full', 'In full']]));
    if (window.OPPageLang) add(el('div', {class: 'rt-row'}, [el('span', {class: 'rt-k', 'aria-hidden': 'true', text: 'Language'}), OPPageLang.seg('ritesLang', 'Language of the rite', function (v) { setLang(v); })]));
    return b;
  }
  function printBtn() {
    var pb = el('button', {type: 'button', class: 'rt-print', html: '<svg width="17" height="17" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M6 9V3h12v6M6 17H4a1 1 0 0 1-1-1v-6a1 1 0 0 1 1-1h16a1 1 0 0 1 1 1v6a1 1 0 0 1-1 1h-2M7 14h10v7H7z"/></svg>Print or PDF'}); pb.addEventListener('click', printBox); return pb;
  }
  function sheetOpen(on) { open = on; H.classList.toggle('rt-open', on); var b = d.querySelector('.rt-setbtn'); if (b) { b.setAttribute('aria-expanded', on ? 'true' : 'false'); if (!on) b.focus({preventScroll: true}); } if (on) { var f = d.querySelector('.rt-side .rt-done'); if (f) f.focus({preventScroll: true}); } }
  function sickTitle() { return {m: 'The Anointing of a Sick Friar', f: 'The Anointing of a Sick Sister', mm: 'The Anointing of Sick Friars', ff: 'The Anointing of Sick Sisters'}[S.who]; }
  function draw(keep) {
    var t = tabOf(cur), r = DATA[t.file], y = window.scrollY, was = d.querySelector('.rt-side'), sy = was ? was.scrollTop : 0;
    var set = settings(t, r);   // (it also sets right a choice this rite does not have)
    var E = r.editions[edOf(t, S)], c = {t: t, o: S}, h1 = t.id === 'anointing' ? sickTitle() : t.en;
    box.innerHTML = '';
    var nav = el('nav', {class: 'lib-nav rt-tabs hide-print', 'aria-label': 'The rites'});
    TABS.forEach(function (x) { var a = el('a', {href: '#' + x.id, text: x.tab}); if (x.id === cur) a.setAttribute('aria-current', 'page'); nav.appendChild(a); });
    box.appendChild(nav);
    box.appendChild(el('header', {class: 'rt-head'}, [el('h1', {html: '<span>' + esc(h1) + '</span><span class="rt-h1la" lang="la">' + esc(t.la) + '</span>'})]));
    var sb = el('button', {type: 'button', class: 'rt-setbtn', 'aria-expanded': open ? 'true' : 'false', html: '<svg width="17" height="17" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" d="M4 7h9M19 7h1M4 17h1M11 17h9"/><circle cx="16" cy="7" r="2.600" fill="none" stroke="currentColor" stroke-width="1.9"/><circle cx="8" cy="17" r="2.600" fill="none" stroke="currentColor" stroke-width="1.9"/></svg>Settings'}); sb.addEventListener('click', function () { sheetOpen(!open); });
    var done = el('button', {type: 'button', class: 'rt-done', text: 'Done'}); done.addEventListener('click', function () { sheetOpen(false); });
    var back = el('div', {class: 'rt-back hide-print'}); back.addEventListener('click', function () { sheetOpen(false); });
    var side = el('aside', {class: 'rt-side hide-print', 'aria-label': 'Settings of this rite'}, [el('div', {class: 'rt-sideh'}, [el('h2', {text: 'Settings'}), done]), set]);
    box.appendChild(el('div', {class: 'rt-act hide-print'}, [sb, printBtn(), back, side]));
    var tx = build(c), secs = tx.querySelectorAll('.rt-part'), main = el('div', {class: 'rt-main'});
    if (secs.length > 2) {
      var j = el('nav', {class: 'rt-jump hide-print', 'aria-label': 'Parts of this rite'});
      Array.prototype.forEach.call(secs, function (s) { j.appendChild(el('a', {href: '#' + s.id, text: SHORT[s.id.split('-')[1]]})); }); main.appendChild(j);
    }
    main.appendChild(el('p', {class: 'rt-hint hide-print', html: (S.rub === 'short' ? 'Tap a red line for the whole rubric. ' : '') + '<span class="rt-ai">The English is an unofficial AI translation.</span>' + (t.file === 'anointing' && (S.who === 'mm' || S.who === 'ff') ? ' ' + esc(r.sevnote) : '')}));
    main.appendChild(tx); main.appendChild(foot(t, r, E));
    box.appendChild(main); side.scrollTop = sy;
    d.title = 'Dominican Rite — ' + t.en;
    if (keep) window.scrollTo(0, y); spy();
  }
  function foot(t, r, E) {
    var f = el('footer', {class: 'rt-foot'}), add = function (h) { f.appendChild(el('p', {html: h})); };
    if (t.id === 'confession' && r.caer) { add(esc(r.intro)); add('The Cæremoniale of the Order (1869) on what the confessor wears: ' + r.caer.map(function (c) { return esc(c[1]) + ' (<a href="caeremoniale.html#caer-' + c[0] + '">n. ' + c[0] + '</a>)'; }).join(', ') + '.'); }
    if (E.note) add(esc(E.note)); add(esc(FAC));
    add('<b>Source.</b> ' + esc(E.book) + '. The Latin was read on the pages themselves, and follows their spelling; the accent is supplied on words printed in capitals.');
    add('<b>English.</b> Made for this site with AI from the Latin; it is unofficial, and no Dominican has checked it yet. The psalms are the Douay-Rheims; the Confiteor is as in the Office.');
    return f;
  }

  // the part being read, marked in the list of parts
  var secIO = null;
  function spy() {
    if (secIO) secIO.disconnect(); var links = {}; Array.prototype.forEach.call(d.querySelectorAll('.rt-jump a'), function (a) { links[a.getAttribute('href').slice(1)] = a; }); if (!Object.keys(links).length || !window.IntersectionObserver) return;
    secIO = new IntersectionObserver(function (es) { es.forEach(function (e) { if (!e.isIntersecting) return; Object.keys(links).forEach(function (k) { links[k].classList.toggle('on', k === e.target.id); });
      var a = links[e.target.id], n = a.parentNode; if (n.scrollWidth > n.clientWidth) n.scrollTo({left: a.offsetLeft - 40}); }); }, {rootMargin: '-18% 0px -72% 0px'});
    Array.prototype.forEach.call(d.querySelectorAll('.rt-text > .rt-part'), function (s) { secIO.observe(s); });
  }

  // ---- print, or save as PDF: this rite as it stands, or all the rites with every form
  function printBox() {
    var t = tabOf(cur), dl = el('dialog', {class: 'rt-dlg hide-print', 'aria-labelledby': 'rtDlg'}), L = lang();
    var radio = function (n, v, a, b, on) { var i = el('input', {type: 'radio', name: n, value: v}); i.checked = !!on; return el('label', {class: 'rt-rad'}, [i, el('span', {html: '<b>' + a + '</b>' + (b ? '<small>' + b + '</small>' : '')})]); };
    var go = el('button', {type: 'button', class: 'rt-go', text: 'Print or save as PDF'}), no = el('button', {type: 'button', class: 'rt-no', text: 'Cancel'});
    dl.appendChild(el('h2', {id: 'rtDlg', text: 'Print or save as PDF'}));
    dl.appendChild(el('fieldset', {}, [el('legend', {text: 'What'}), radio('w', 'one', 'This rite', esc(cur === 'anointing' ? sickTitle() : t.en) + ', as you have set it', true), radio('w', 'all', 'All the rites', 'every form, for friars and for sisters')]));
    dl.appendChild(el('fieldset', {}, [el('legend', {text: 'Language'}), radio('l', 'both', 'Latin and English', 'side by side', L !== 'la' && L !== 'en'), radio('l', 'la', 'Latin only', '', L === 'la'), radio('l', 'en', 'English only', '', L === 'en')]));
    dl.appendChild(el('p', {class: 'rt-hint', text: 'To keep a PDF, choose “Save as PDF” in the print window. On an iPhone, tap Share there, then Save to Files.'}));
    dl.appendChild(el('div', {class: 'rt-dbtn'}, [no, go]));
    var shut = function () { if (dl.close) dl.close(); dl.remove(); };
    no.addEventListener('click', shut); dl.addEventListener('cancel', function (e) { e.preventDefault(); shut(); }); dl.addEventListener('click', function (e) { if (e.target === dl) shut(); });
    go.addEventListener('click', function () { var w = dl.querySelector('[name=w]:checked').value, l = dl.querySelector('[name=l]:checked').value; shut(); print(w === 'all', l); });
    d.body.appendChild(dl); if (dl.showModal) dl.showModal(); else dl.setAttribute('open', '');
  }
  function sheet(t, o, title) {
    var E = DATA[t.file].editions[edOf(t, o)], h = title || t.en;
    return el('section', {class: 'pr-rite'}, [el('header', {class: 'pr-h'}, [el('h1', {html: esc(h) + '<span lang="la">' + esc(t.la) + '</span>'}), el('p', {text: E.book + '.'})]), build({t: t, o: o, print: 1})]);
  }
  function print(all, L) {
    var old = d.getElementById('rtPrint'); if (old) old.remove();
    var w = el('div', {id: 'rtPrint', class: 'rt pr-' + L}), T = tabOf, b = function (x) { return copy(S, x); };
    if (all) {
      w.appendChild(sheet(T('confession'), b({form: '*'})));
      w.appendChild(sheet(T('general'), b({grp: '*', occ: '*'})));
      w.appendChild(sheet(T('anointing'), b({unct: '*', comm: '*', death: 'no'}), sickTitle())); w.appendChild(sheet(T('dying'), b({time: '*'})));
    } else w.appendChild(sheet(T(cur), S, cur === 'anointing' ? sickTitle() : ''));
    w.appendChild(el('p', {class: 'pr-end', text: FAC + (L === 'la' ? '' : ' The English is an unofficial AI translation, for understanding only.') + ' The Latin is from the Order’s books named above. dominicanrite.com'}));
    d.body.appendChild(w); H.classList.add('rt-printing'); var was = d.title; d.title = (all ? 'Dominican Rites - Penance and Anointing' : tabOf(cur).en) + ' - Dominican Rite';
    var done = function () { window.removeEventListener('afterprint', done); H.classList.remove('rt-printing'); d.title = was; w.remove(); };
    window.addEventListener('afterprint', done); (d.fonts && d.fonts.ready ? d.fonts.ready : Promise.resolve()).then(function () { setTimeout(function () { window.print(); }, 60); });
  }

  function setLang(v) {
    var a = null; if (cur && window.scrollY > 200) Array.prototype.some.call(d.querySelectorAll('.rt-l'), function (x) { var q = x.getBoundingClientRect(); if (q.height && q.top > 60) { a = [x, q.top]; return true; } return false; });
    H.classList.remove('rtl-la', 'rtl-both', 'rtl-en'); H.classList.add('rtl-' + v);
    if (a) window.scrollBy(0, a[0].getBoundingClientRect().top - a[1]);
  }
  function get(u) { return fetch(u).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }); }
  var last = ''; try { last = localStorage.getItem('ritesTab') || ''; } catch (e) {}
  function go() {
    var h = ''; try { h = decodeURIComponent(location.hash.slice(1)); } catch (e) {}
    var id = h.split('-')[0], sec = h.split('-')[1] || '';
    if (id === 'penance') { id = /^(genf|gens|leo|elf|els)$/.test(sec) ? 'general' : 'confession'; if (/^(com|brevior|mortis|jub|frep)$/.test(sec)) S.form = sec; sec = ''; }   // the addresses of the first day
    if (!tabOf(id)) id = tabOf(last) ? last : 'confession';
    var t = tabOf(id), show = function () {
      if (cur !== id) { cur = id; open = false; H.classList.remove('rt-open'); try { localStorage.setItem('ritesTab', id); } catch (e) {} draw(false); var on = d.querySelector('.rt-tabs [aria-current]'); if (on) on.parentNode.scrollLeft = on.offsetLeft - 30; if (!sec) window.scrollTo(0, 0); }
      var q = sec && d.getElementById(id + '-' + sec); if (q) q.scrollIntoView();
    };
    if (DATA.penance && DATA.anointing && PS) { show(); return; }
    Promise.all([get('data/rites/penance.json'), get('data/rites/anointing.json'), get('data/rites/psalms.json')]).then(function (a) { DATA.penance = a[0]; DATA.anointing = a[1]; PS = a[2]; show(); })
      .catch(function () { box.innerHTML = ''; box.appendChild(el('p', {class: 'rt-hint', text: 'The rites could not be loaded. Check the connection and open the page again.'})); });
  }
  window.addEventListener('hashchange', go);
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && open) sheetOpen(false); });
  d.addEventListener('click', function (e) {   // a link to the place already in the address changes no hash
    var a = e.target.closest && e.target.closest('#rites a[href^="#"]'); if (a && a.getAttribute('href') === location.hash) { e.preventDefault(); go(); }
  });
  function start() { H.classList.remove('rtl-la', 'rtl-both', 'rtl-en'); H.classList.add('rtl-' + lang()); go(); }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', start); else start();
})();
