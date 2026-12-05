/* The Hours of the Office in a printed booklet (js/booklet.js with office=1909|1954&oh=<before>|<after>; the Holy Week set,
   holyweek-set.html). Each Hour is read from the Office chosen (js/office.js OfficeOP.hour) and laid out with the booklet's own
   pieces: whatever the Office holds for the day is printed, so that a day still "in præparatione" prints as such and fills in
   by itself when its Office is published (Joseph, 5 Dec 2026).
   The choir: the Latin, its antiphons, hymns and responsories in their notes. The people: the same chants with the English
   under them, the rest in Latin and English. The priest: the Latin of the hebdomadarian's Office, without notes. */
(function () {
  'use strict';
  var SRC = [];   // the sources of the Hours printed, for the set's page of credits

  function load(rite, day, oh, book) {
    var chant = book !== 'priest', names = [].concat(oh[0] || [], oh[1] || []);
    var got = {};
    // one Hour after another: the Office keeps one day in hand at a time
    var seq = names.reduce(function (p, h) {
      return p.then(function () { return OfficeOP.hour(day, h, {rite: rite, priest: book === 'priest', chant: chant}); })
        .then(function (H) { got[h] = H; }, function (e) { got[h] = {err: e && e.message, hour: h}; });
    }, Promise.resolve());
    return seq.then(function () {
      // the notes of every chant, read before the pages are built
      var files = {};
      names.forEach(function (h) { (got[h].rows || []).forEach(function (r) { r.segs.forEach(function (g) { if (g.file) files[g.file] = 1; }); }); });
      var gabc = {};
      return Promise.all(Object.keys(files).map(function (f) {
        return fetch('data/chant/op/' + f + '.gabc').then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); })
          .then(function (t) { gabc[f] = t; }, function () {});
      })).then(function () {
        names.forEach(function (h) { var H = got[h]; if (H && H.src && SRC.indexOf(H.src) < 0) SRC.push(H.src); });
        window.__bkOfficeSrc = SRC;
        return {before: function (k) { if (draw(k, oh[0] || [], got, gabc, book)) k.U(k.el('div'), {brk: 'page'}); }, after: function (k) { draw(k, oh[1] || [], got, gabc, book); }};
      });
    });
  }

  // a line of the Office: its leading mark (℣. ℟. Ant.), its words
  var MARK = /^<r>(℣\.|℟\.|℟\.br\.|Ant\.|V\.|R\.)<\/r>\s*/;
  function plain(l) { return OfficeOP.plain(l).replace(/\s+/g, ' ').trim(); }
  function kindOf(l) {
    var t = l.trim();
    if (!t) return 'gap';
    if (/^<r>[^<]*<\/r>$/.test(t) && !MARK.test(t)) return 'label';         // Psalmus 50, Isa 12:1-7, Hymnus
    if (/^<n>[\s\S]*<\/n>$/.test(t) && !/^<n>\d+:\d+/.test(t)) return 'rub';  // a rubric
    return 'text';
  }
  function split(l) {
    var m = MARK.exec(l.trim()), mk = m ? m[1] : '';
    var body = l.trim().replace(MARK, '').replace(/^<n>\d+:\d+[a-z]?<\/n>\s*/, '');
    return {mk: mk, t: plain(body)};
  }

  function draw(k, hours, got, gabc, book) {
    if (!hours.length) return false;
    style();
    k.section(book === 'priest' ? 'two' : 'one');
    var first = true;
    hours.forEach(function (h) {
      var H = got[h];
      if (!H || H.err) { k.rubric('This Hour could not be read' + (H && H.err ? ' (' + H.err + ')' : '') + '.'); return; }
      // each of the greater Hours on a new page; the little Hours run on after the one before
      if (!first && /^(Matutinum|Laudes|Vespera|Completorium)$/.test(h)) k.U(k.el('div'), {brk: 'page'});
      first = false;
      var u = k.heading(book === 'cong' ? H.en + ' · ' + H.la : H.la, book === 'cong' ? null : H.en);
      u.office = [H.la, H.en];
      if (book === 'choir') u.toc = k.tocEntry([H.la], u);
      H.rows.forEach(function (r) { row(k, r, gabc, book); });
    });
    return true;
  }
  // the few looks of the Hours' own (the rest is the booklet's)
  function style() {
    if (document.getElementById('bkoStyle')) return;
    var st = document.createElement('style'); st.id = 'bkoStyle';
    st.textContent = '.b-p.o{text-align:left;hyphens:manual;margin:0 0 1.5pt}' +
      '.b-pair.o p{text-align:left;hyphens:manual}.b-pair.o{margin-bottom:1.5pt}' +
      '.b-p.b-otr{font-style:italic;font-size:9.5pt;color:#555;margin:0 0 4pt;text-align:left}';
    document.head.appendChild(st);
  }

  function row(k, r, gabc, book) {
    var cong = book === 'cong';
    if (r.head && !/^Incipit$/.test(r.head)) k.U(k.el('p', {class: 'b-hl', text: r.head + (cong && r.headEn && r.headEn !== r.head ? ' · ' + r.headEn : '')}), {keep: true});
    var la = r.la, en = r.en, same = en.join('\n') === la.join('\n');
    var paired = cong && !same && en.length === la.length;
    var at = {};
    r.segs.forEach(function (g) { at[g.s] = g; });
    var i = 0;
    var flushEn = !paired && cong && !same && en.length ? [] : null;   // the English of a cell whose lines do not match, given after it
    while (i < la.length) {
      var g = at[i];
      if (g && (gabc[g.file] || g.gabc)) {
        var src = g.gabc || (k.A.splitGabc ? k.A.splitGabc(gabc[g.file]).body : gabc[g.file]);
        if (window.OPChant && OPChant.prepare) src = OPChant.prepare(src, g.tp);
        k.gabc(src, {dropCap: g.kind !== 'rb' && g.kind !== 'ben'});
        if (g.roman) k.rubric('Roman melody (Antiphonale Romanum, 1912): the Dominican one is not yet transcribed here.', {left: true});
        if (paired) {
          var tr = en.slice(g.s, g.e).filter(function (x) { return x.trim(); }).map(function (x) { var s0 = split(x); return (s0.mk ? s0.mk + ' ' : '') + s0.t; }).join(' ');
          if (tr) k.U(k.el('p', {class: 'b-p b-otr', text: tr}));
        }
        i = g.e; continue;
      }
      var l = la[i], kind = kindOf(l);
      if (kind === 'gap') { i++; continue; }
      if (kind === 'label') { k.U(k.el('p', {class: 'b-hl c', text: plain(l) + (paired && kindOf(en[i]) === 'label' && plain(en[i]) !== plain(l) ? ' · ' + plain(en[i]) : '')}), {keep: true}); i++; continue; }
      if (kind === 'rub') { k.rubric(paired ? plain(en[i]) || plain(l) : plain(l), {left: book !== 'cong'}); i++; continue; }
      var a = split(l);
      if (paired) { var b = split(en[i]); k.pair(a.t, b.t, {mk: a.mk, mkEn: b.mk || a.mk, cls: 'o'}); }
      else if (cong) k.pair(a.t, '', {mk: a.mk, cls: 'o'});
      else k.para(a.t, {mark: a.mk, cls: book === 'priest' ? 'pr' : 'o'});
      i++;
    }
    if (flushEn) en.forEach(function (l) { var kd = kindOf(l); if (kd === 'text') { var s1 = split(l); k.U(k.el('p', {class: 'b-p b-otr'}, [k.mark(s1.mk), s1.t])); } });
  }

  window.OPBookOffice = {load: load};
})();
