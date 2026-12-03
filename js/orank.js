/* Office ranking engine for the Breviary as in force in 1954 (pre-1955 Dominican rite): what Office is said on a date, at what
 * rank, and what the rank changes in the Hours (Vespers concurrence, commemorations, preces, Compline psalms, Te lucis,
 * Te Deum, Athanasian Creed).
 *
 * One calendar for Mass and Office: the occurrence (which Office wins, transfers, resumed Sundays, the Saturday Office of
 * Our Lady) is js/mrank.js `_office` / `day().office`, which already follows the Breviary's precedence (Brev. S.O.P. 1924,
 * Rubricae generales § II, VII, XXI, XXVIII-XXX, checked against the Ordo O.P. 1944) with the Kalendarium of the Missale
 * O.P. 1939 and its supplements to 1954 (data/kalendar39.js). This file adds only what belongs to the Office.
 *
 * Source: Breviarium juxta ritum S. Ordinis Praedicatorum (Theissling, Rome 1924), Rubricae generales, printed pages [17]-[49]
 * (text layer: tools/office/b24/rubricae_generales.txt); cited "§ n.m, p. [x]". Te lucis: Completorium O.P. (Suarez, Rome
 * 1949) pp. 9-18 ("C49"). Where the Office differs from the Missal: see DIFF below.
 *
 * Usage: OPOfficeRank(KAL39, OPMissalRank).day(date) -> see day(); in node: require('./js/orank.js')(KAL39, require('./js/mrank.js'))
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory;
  else root.OPOfficeRank = factory;
})(typeof window !== 'undefined' ? window : this, function (KAL, MissalRank) {
  'use strict';
  var R = MissalRank(KAL, {});
  var DAY = 864e5;
  function addDays(d, n) { var r = new Date(d.getFullYear(), d.getMonth(), d.getDate()); r.setDate(r.getDate() + n); return r; }
  function iso(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function mmdd(d) { return String(d.getMonth() + 1).padStart(2, '0') + String(d.getDate()).padStart(2, '0'); }
  function fromEaster(d) { var E = R.easter(d.getFullYear()); return Math.round((Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) - Date.UTC(E.getFullYear(), E.getMonth(), E.getDate())) / DAY); }

  // DIFF (where the Office does not follow the Missal engine's result):
  //  - mrank's `privateOnly` and the limits of Missal Rubr. VIII.2 on commemorations are the Mass's; the Office's are § XXXII
  //    (p. [41]-[42]) and are applied below.
  //  - the resumed / anticipated Sunday is not commemorated in the Office: its Homily is read (§ VII.2-3, p. [20]).
  //  - Compline and its preces follow the Office of Vespers (Ordo 1944: 22 Jun. "VF. a cap. seq." -> "Compl. Dom.").

  // the octaves and their grades (§ XXII.2-6, p. [28]); the Sacred Heart (added 1928) as the Ordo 1944 keeps it (solemn,
  // "Solemnis" on 23 Jun.); the Solemnity of St Joseph and the Rosary are in § XXII.3
  var OCT_GRADE = {Dec25_3: 'solemnissima', Pasc0: 'solemnissima', Pent0: 'solemnissima', CorpusChristi: 'solemnissima',
    Asc: 'solemnis', Pent1: 'solemnis', Pasc2w: 'solemnis', S1007: 'solemnis', SCJ: 'solemnis', Epi: 'simplex'};
  var PRIV = /^(Dec25|Epi|Pasc0|Asc|Pent0|CorpusChristi|SCJ)/;     // § XXII.7 (p. [28]): the privileged octaves; the Sacred Heart's
  // (added 1928) kept so by the Ordo 1944 (17-18 Jun.: no I Vespers of the Sunday within it)
  var LORD = /\bDomini\b|D\. ?N\. ?J\. ?C|Salvatoris|S\. Crucis|Sanguinis|Jesu\b|Christi Regis|Corporis Christi|Cordis Jesu|Trinitat|Transfigur|Dedicatio/;
  var BVM = /B\. ?Mari(æ|ae)|Mariæ V|B\. ?M\. ?V|Deiparæ|Rosarii|Immaculat|Annuntiat|Purificat|Visitat|Assumpt|Nativitas B|Septem Dolor|Compassio|Purissimi Cordis/;
  function isBVM(t) { return BVM.test(t) && !/Matris B|Patris B|Sponsi B/.test(t); }   // St Anne, St Joachim, St Joseph are not Our Lady's feasts
  var ANGEL = /Michaëlis|Michaelis|Gabriëlis|Gabrielis|Raphaëlis|Raphaelis|Angel/;
  var APOST = /\bApp?\.|Apost|Evang|Petri et Pauli|Cathedra|Joannis ante Portam|Petri ad Vincula/;

  function gradeOf(c) {
    if (!c) return '';
    if (c.grade) return c.grade;
    var k = c.of || c.key || '';
    if (OCT_GRADE[k]) return OCT_GRADE[k];
    var m = /oct=(solemnissima|solemnis|simplex|Tres|solius)/.exec(c.note || '');
    if (m) return m[1] === 'Tres' ? 'trium' : m[1];
    // § XXII.5-6 (p. [28]): the octaves of three lessons and "de sola Memoria", by name
    var ti = c.title || '';
    if (/Stephani|Joannis Ap|Innocent/.test(ti)) return 'trium';
    if (/Andre|Laurent|Nativitat.*B\. ?M|Augustin|Martini Ep/.test(ti)) return 'solius';
    if (/Octava solemnis/.test(c.rank || '')) return 'solemnis';
    if (/Octava solemnissima/.test(c.rank || '')) return 'solemnissima';
    return 'solemnis';
  }

  // ---------------------------------------------------------------- the celebration
  // cls: TD1 TD2 TD D SD S 3L | OCTD (octave day) | INOCT (within an octave) | SUN1 SUN2 SUN | FERP (privileged feria) FERM
  // (major feria) FER | VIG | BVM (Saturday Office) | DEF (All Souls)
  function celebration(d, m, o) {
    var off = m.office, t = o.t, win = o.win, title = off.title || '', rank = off.rank || '', c = {title: title, rank: rank, key: off.key, kind: off.kind};
    if (off.kind === 'bvmSat') { c.cls = 'BVM'; c.rank = 'Officium B. Mariæ V. in Sabbato'; c.lessons = 3; return c; }
    if (win.allSouls) { c.cls = 'DEF'; c.rank = 'Commemoratio Omnium Fidelium Defunctorum'; c.lessons = 9; return c; }
    if (off.kind === 'feast' || off.kind === 'tfeast') {
      c.cls = {'Totum Duplex I classis': 'TD1', 'Totum Duplex II classis': 'TD2', 'Totum Duplex': 'TD', 'Duplex': 'D', 'Semiduplex': 'SD',
               'Simplex': 'S', 'Tres Lectiones': '3L'}[rank] || 'D';
      // § I.3 (p. [17]) and § XII.1 (p. [21]): Simplex and above nine lessons (three in Paschaltide, § III p. [18])
      c.lessons = c.cls === '3L' ? 3 : 9;
    } else if (off.kind === 'octday') {
      c.cls = 'OCTD'; c.grade = gradeOf(win); c.rank = 'Dies Octava (' + c.grade + ')'; c.lessons = c.grade === 'trium' ? 3 : 9;
    } else if (off.kind === 'octave') {
      c.cls = 'INOCT'; c.grade = gradeOf(win); c.rank = 'Infra Octavam (' + c.grade + ')'; c.lessons = 3;
      c.title = title || ('Infra Octavam ' + (win.title || ''));
    } else if (off.kind === 'vigil') {
      c.cls = 'VIG'; c.rank = 'Vigilia'; c.lessons = 3;
    } else {
      if (t.kind === 'sunday') {
        // § II.1 (p. [17]): the major Sundays of the I class and of the II class; the others minor
        c.cls = /^(Adv1|Quad[1-6]|Pasc0|Pasc1|Pent0)$/.test(t.key) ? 'SUN1' : /^(Adv[2-4]|7a|6a|5a)$/.test(t.key) ? 'SUN2' : 'SUN';
        c.rank = {SUN1: 'Dominica major I classis', SUN2: 'Dominica major II classis', SUN: 'Dominica minor'}[c.cls];
        c.lessons = t.season === 'pasch' ? 3 : 9;
      } else if (t.key === '5aw' || /^Quad6[mtwhfs]$/.test(t.key)) {
        c.cls = 'FERP'; c.rank = 'Feria major privilegiata'; c.lessons = /^Quad6[hfs]$/.test(t.key) ? 9 : 3;   // § II.2 (pp. [17]-[18]); § I.3
      } else if (/^(Pasc0|Pent0)[mtwhfs]$/.test(t.key) || t.pv >= 97) {
        c.cls = 'INOCT'; c.grade = 'solemnissima'; c.rank = 'Infra Octavam (solemnissima)'; c.lessons = 3;
      } else if (/^(Dec24|Pasc6s|Jan5a)$/.test(t.key)) {
        c.cls = 'VIG'; c.rank = 'Vigilia privilegiata'; c.lessons = 3;   // § II.3 (p. [18])
      } else if (t.key === '5aw' || /^Quad6[mtwhfs]$/.test(t.key)) {
        c.cls = 'FERP'; c.rank = 'Feria major privilegiata'; c.lessons = /^Quad6[hfs]$/.test(t.key) ? 9 : 3;   // § II.2 (pp. [17]-[18])
      } else if (t.major) { c.cls = 'FERM'; c.rank = 'Feria major'; c.lessons = 3; }
      else { c.cls = 'FER'; c.rank = 'Feria'; c.lessons = 3; }
      if ((t.kind === 'feast' || win.kind === 'tfeast') && c.cls !== 'FERP') c.cls = 'TD1';
    }
    // the feasts of the Time that win as the day of the Time itself (Christmas, Easter, Pentecost, the Epiphany, the Circumcision)
    if (off.kind === 'temporal' && t.pv >= 100 && !/^Quad6/.test(t.key)) {
      var tf = t.feast || {};
      c.cls = 'TD1'; c.rank = tf.rank || 'Totum Duplex I classis';
      if (tf.rank === 'Totum Duplex II classis') c.cls = 'TD2';
      c.title = tf.title || {Dec25_3: 'Nativitas Domini', Pasc0: 'Dominica Resurrectionis', Pent0: 'Dominica Pentecostes'}[t.key] || c.title;
      c.lessons = /^(Pasc0|Pent0)$/.test(t.key) ? 3 : 9;
    }
    return c;
  }
  // the nobility of an Office in concurrence (§ XXXI.2-4, p. [39]; § XXVIII.1, p. [31]); higher has the Vespers
  function nobility(c, other) {
    var v = {TD1: 90, TD2: 80, TD: 60, D: 50, SD: 40, S: 30, '3L': 20, BVM: 5, DEF: 95, FERP: 97, VIG: 10, FER: 1, FERM: 2}[c.cls];
    if (c.cls === 'TD1' && /^(Dec25|Epi|Pasc0|Asc|Pent0|Pent1|CorpusChristi|SCJ|ChristusRex)/.test(c.key || '')) v = 95;
    if (c.cls === 'OCTD') v = {solemnissima: 85, solemnis: 65, simplex: 30, trium: 20, solius: 0}[c.grade] || 30;   // § XXVI.3, XXXI.7
    if (c.cls === 'INOCT') v = {solemnissima: 26, solemnis: 25, simplex: 22}[c.grade] || 22;
    // § XXXI.3: the major Sundays keep their Vespers against every feast not Totum Duplex I or II classis
    if (c.cls === 'SUN1' || c.cls === 'SUN2') v = 79;
    // § XXXI.4: the minor Sundays yield to the Totum Duplex I and II classis and to all feasts of the Lord (not to octave
    // days of the Lord that are not privileged); else they keep their Vespers
    if (c.cls === 'SUN') v = 61;
    if (other && other.cls === 'SUN' && /^(TD|D|SD|S)$/.test(c.cls) && LORD.test(c.title)) v = 62;
    // the feasts of the Lord on a Sunday keep their Vespers against Totum Duplex and Duplex not of the Lord (§ XXXI.4 end)
    if (c.lordOnSunday && other && /^(TD|D)$/.test(other.cls) && !LORD.test(other.title)) v = Math.max(v, 61);
    return v;
  }
  // has the Office second Vespers? Not the feast of three lessons, which ends at None (§ XV.1, p. [25]), nor the Office of Our
  // Lady on Saturday (§ XXI.2, p. [27]); the octave day of three lessons is kept as such a feast (§ XXIV.2, p. [29])
  // All Souls: its Vespers are the Office of the Dead after the Vespers of All Saints, and on 2 Nov. the Vespers are of the
  // following (Ordo 1944, 1-2 Nov.: "Vesp. nulla mem." / "VF. a cap. seq., m. oct.")
  function hasII(c) { return !(c.cls === 'DEF' || c.cls === '3L' || c.cls === 'BVM' || (c.cls === 'OCTD' && c.grade === 'trium') || c.cls === 'FERP' && /Quad6[hf]/.test(c.key || '')); }
  // has the Office first Vespers? Feasts of Simplex and above (§ XVI.1 p. [25]: "a Capitulo in primis Vesperis"), feasts of three
  // lessons only after a feria (§ XV.3, p. [25]), Sundays (§ IV.1, p. [18]: "ejus solemnitas a Vesperis Sabbati præcedentis
  // incipiat"), octave days (§ XXV.2, p. [29]); not ferias, vigils, days within an octave (the octave goes on), the Saturday
  // Office of Our Lady (begins at Matins)
  function hasI(c, prev) {
    if (/^(FER|FERM|FERP|VIG|BVM|INOCT|DEF)$/.test(c.cls)) return false;
    // § XXXI.4 (p. [39]): the minor Sundays within the privileged octaves have no I Vespers; § VI.1 (p. [19])
    if (c.cls === 'SUN' && c.inPrivOct) return false;
    if (c.cls === '3L' || (c.cls === 'OCTD' && c.grade === 'trium')) return /^(FER|FERM|VIG)$/.test(prev.cls) && !(prev.sunday);
    return true;
  }

  // ---------------------------------------------------------------- commemorations at Lauds (§ XXXII, XXXIII)
  // § XXXIII.1 (p. [42]): 1 Sunday / Vigil of the Epiphany; 2 day within a privileged octave; 3 solemn octave day; 4 Totum Duplex
  // communis; 5 Duplex; 6 Semiduplex; 7 Simplex; 8 simple octave day; 9 day within a solemn octave; 10 within a simple octave;
  // 11 major feria; 12 Saturday Office of Our Lady; 13 octave day of three lessons; 14 three lessons; 15 octave day "solius
  // memoriae"; 16 Memoria (Vespers and Lauds); 17 Memoria (Lauds only); 18 the Cross in Paschaltide; 19 Our Lady on Sundays
  function orderOf(x) {
    if (x.kind === 'sunday' || /Vigilia Epiph/.test(x.title)) return 1;
    if (x.kind === 'octave' && PRIV.test(x.key || '')) return 2;
    if (x.kind === 'octday' || /^Octava /.test(x.title)) return x.grade === 'simplex' ? 8 : x.grade === 'trium' ? 13 : x.grade === 'solius' ? 15 : 3;
    if (x.kind === 'feast') return {'Totum Duplex': 4, 'Totum Duplex II classis': 4, 'Totum Duplex I classis': 4, 'Duplex': 5, 'Semiduplex': 6, 'Simplex': 7, 'Tres Lectiones': 14}[x.rank] || 16;
    if (x.kind === 'octave') return x.grade === 'simplex' ? 10 : 9;
    if (x.kind === 'feria') return 11;
    if (x.kind === 'vigil') return 11;
    if (x.kind === 'bvm') return 12;
    if (x.kind === 'memoria') return x.lauds ? 17 : 16;
    return 16;
  }
  function laudsMemoriae(d, m, o, cel) {
    var out = [], t = o.t;
    m.commems.forEach(function (c) {
      if (c.privateOnly && /^(sunday)$/.test(c.kind) && (c.resumedSunday || c.anticipated)) return;   // DIFF: the Homily is read
      if (c.key === 'Adv4' && c.privateOnly) return;
      var x = {kind: c.kind, key: c.key, title: c.title, rank: c.rank, grade: c.okind === 'octave' || c.okind === 'octday' ? gradeOf(c) : ''};
      if (c.okind === 'octday') x.kind = 'octday';
      x.order = orderOf(x);
      // § XXXII.1 b (p. [41]): in a Totum Duplex I classis, the Sunday, a privileged octave, the Vigil of the Epiphany and a major
      // feria are commemorated; Totum Duplex communis to Simplex at Lauds only; in the primary feasts of the Lord of the I class
      // of the universal Church not even those
      if (cel.cls === 'TD1') {
        if (x.order === 14 || x.order >= 16 && x.order <= 17) return;           // § XV.5 (p. [25]), § XIV.2: three lessons, Memoria omitted
        if (x.order >= 4 && x.order <= 7) { if (/^(Dec25|Epi|Pasc0|Asc|Pent0|Pent1|CorpusChristi|SCJ|ChristusRex)/.test(cel.key || '')) return; x.laudsOnly = true; }
        if (x.order === 9 || x.order === 10) return;                             // § XXV.4, XXVI.5 (p. [30]): within a non-privileged octave omitted
      }
      // § XXXII.2 b (p. [41]): in a Totum Duplex II classis, the minor Sunday, the Vigil of the Epiphany, Totum Duplex communis
      // to Simplex, a day within a privileged octave and the major feria; three lessons at Lauds only
      if (cel.cls === 'TD2') {
        if (x.order === 14) x.laudsOnly = true;
        if (x.order === 9 || x.order === 10) return;                             // § XXV.4 (p. [30])
      }
      out.push(x);
    });
    // § XXXII.10 (p. [43]): the Cross, Low Sunday to the Vigil of the Ascension, not on Duplex and above, within solemn octaves,
    // nor on the Sundays after the octave of Easter when a Totum Duplex communis or Duplex is commemorated
    var f = fromEaster(d);
    if (f >= 7 && f < 38 && !/^(TD1|TD2|TD|D|OCTD)$/.test(cel.cls) && !(cel.cls === 'INOCT' && /solemn/.test(cel.grade)) &&
        !(d.getDay() === 0 && out.some(function (x) { return x.order === 4 || x.order === 5; })))
      out.push({kind: 'cross', title: 'De Cruce', order: 18});
    // § XXXII.9 (p. [42]-[43]): Our Lady on Sundays when the Sunday is kept (not within solemn octaves and those of Our Lady and on
    // their octave days, nor when a Totum Duplex communis or Duplex is commemorated), and from the octave day of St Stephen to
    // the I Vespers of the octave day of the Epiphany (not at Lauds of the Vigil of the Epiphany, nor on the Holy Name, the
    // Epiphany, the Holy Family)
    var md = mmdd(d);
    if ((cel.cls === 'SUN' || cel.cls === 'SUN1' || cel.cls === 'SUN2') && !(cel.inSolOct) && !out.some(function (x) { return x.order === 4 || x.order === 5 || x.order === 3 || x.order === 9; }))
      out.push({kind: 'bvmSun', title: 'De B. Maria V.', order: 19});
    if ((md >= '1226' && md !== '1226' || md <= '0112') && md !== '0105' && !/Nominis Jesu|Epiphania|Familiæ|Familiae/.test(cel.title) && !out.some(function (x) { return x.kind === 'bvm'; }))
      if (md >= '1227' || md <= '0112') out.push({kind: 'bvmNat', title: 'De B. Maria V.', order: 19});
    out.sort(function (a, b) { return a.order - b.order; });
    return out;
  }

  // ---------------------------------------------------------------- Vespers (§ XXXI, pp. [39]-[41])
  function vespers(d, cur, nxt, curM, nxtM) {
    var r = {of: 'cur', how: 'integral', memoriae: [], cite: ''};
    // § XXXI.11 (p. [41]): the Vespers within the octave of Christmas have laws of their own (Proper of the Time); the Ordo
    // 1944 (26-30 Dec.): of the day, with a Memoria of the following and of the Nativity
    var md = mmdd(d);
    if (md >= '1226' && md <= '1230') { r.cite = '§ XXXI.11 (p. [41]); Ordo O.P. 1944, 26-30 Dec.'; addMem(r, nxt, 'next'); return r; }
    // the Triduum: Vespers of the day (Holy Thursday and Good Friday after the Communion; Holy Saturday within the Mass)
    if (cur.cls === 'FERP' && /^Quad6[hfs]$/.test(cur.key || '')) { r.cite = 'Proper of the Time, the Triduum'; return r; }
    // the Vigil of Christmas on a Sunday: the Saturday has the I Vespers of the Sunday (Ordo 1944, 23 Dec.: "VF. Dom. (cum R.)
    // seq. (ad Magn. ant. O Emmanuel)")
    if (nxt.key === 'Dec24' && nxt.sunday) { r.of = 'next'; r.how = 'integral'; r.cite = 'Ordo O.P. 1944, 23 Dec.'; r.sundayOf = true; addMem(r, cur, 'prev'); return r; }
    var a = hasII(cur), b = hasI(nxt, cur);
    if (!a && !b) { r.of = 'none'; r.cite = '§ XV.1, § XXI.2 (pp. [25], [27]): neither Office has these Vespers: of the feria'; return r; }
    if (!b) { r.cite = 'the following Office has no I Vespers'; addMem(r, nxt, 'next'); return r; }
    if (!a) { r.of = 'next'; r.how = /^(TD1|TD2|TD)$/.test(nxt.cls) ? 'integral' : 'capitulo'; r.cite = '§ XV.1 / § XXI.2: the Office of the day ends at None'; return r; }
    // same Person (§ XXXI.12, p. [41]): the octave goes on, or two Offices of the same feast
    if (cur.cls === 'INOCT' && (nxt.cls === 'INOCT' || nxt.cls === 'OCTD') && cur.octOf && cur.octOf === nxt.octOf) { r.cite = '§ XXXI.12 (p. [41])'; if (nxt.cls === 'OCTD') { r.of = 'next'; } return r; }
    var nc = nobility(cur, nxt), nn = nobility(nxt, cur);
    // § XXXI.6 (p. [40]): a Totum Duplex communis or Duplex after the octave day of the Epiphany, the Ascension or a solemn octave
    // has only a Memoria in its I Vespers
    if (cur.cls === 'OCTD' && (/^(Epi|Asc)/.test(cur.key || '') || /solemn/.test(cur.grade)) && /^(TD|D)$/.test(nxt.cls)) nn = -1;
    // in parity of rite: § XXVIII.1 (p. [31]) b) the greater solemnity (an octave, a holy day) on the feast and its octave day,
    // c) primary before secondary (not in our data), d) the dignity of the Person: the Lord, Our Lady, the Angels, St John the
    // Baptist, St Joseph, the Apostles, the Evangelists (the example of § XXXI.2: the Rosary, with its octave, keeps its II
    // Vespers against St Francis)
    if (nn === nc && nc >= 30) {
      var sc = (cur.withOct ? 2 : 0), sn = (nxt.withOct ? 2 : 0);
      if (sc === sn) { sc = dignity(cur); sn = dignity(nxt); }
      if (sc > sn) nc += 0.5; else if (sn > sc) nn += 0.5;
    }
    if (nn > nc || (nn === nc && nc >= 30)) {
      // § XXXI.2 (p. [39]): in parity the I Vespers are the nobler; § XII.8 (p. [23]): the I Vespers of a Totum Duplex are never
      // divided; § XXXI.7-9 (p. [40]): Duplex, Semiduplex, Simplex of equal nobility, and a Duplex after a Semiduplex, Simplex or
      // a day within an octave: "a Capitulo" of the following, psalms of the feria
      r.of = 'next'; r.how = /^(TD1|TD2|TD|SUN|SUN1|SUN2|OCTD)$/.test(nxt.cls) && !(nxt.cls === 'OCTD' && /simplex|trium/.test(nxt.grade)) ? 'integral' : 'capitulo';
      r.cite = nn === nc ? '§ XXXI.2, 7 (pp. [39]-[40])' : '§ XXXI.2 (p. [39])';
      addMem(r, cur, 'prev');
    } else {
      r.cite = '§ XXXI.2 (p. [39])'; addMem(r, nxt, 'next');
    }
    return r;
  }
  function dignity(c) {
    var t = c.title || '';
    return LORD.test(t) ? 7 : isBVM(t) ? 6 : ANGEL.test(t) ? 5 : /Joannis Bapt/.test(t) ? 4 : /Joseph/.test(t) ? 3 : /\bApp?\.|Apost/.test(t) ? 2 : /Evang/.test(t) ? 1 : 0;
  }
  // the Memoria of the concurring Office (§ XXXII.1 a, c and 2 a, c, p. [41]; § XXXIII.2, p. [42]: it is always the first)
  function addMem(r, x, side) {
    var win = r.of === 'next' ? 'next' : 'cur';
    if (/^(FER|VIG)$/.test(x.cls)) return;                               // § XXXII.4 (p. [41]): no Memoria of a minor feria
    if (x.cls === 'INOCT' && !PRIV.test(x.octOf || '')) { if (side === 'next') return; }   // § XXXII.1 c, 2 c
    if (x.cls === '3L' && side === 'next') return;                        // § XXXII.1 c, 2 c; § XV.3
    if (x.cls === 'BVM') return;
    r.memoriae.unshift({kind: side === 'next' ? 'sequentis' : 'praecedentis', title: x.title, rank: x.rank, cls: x.cls});
  }

  // ---------------------------------------------------------------- preces (§ XLII, pp. [47]-[48])
  function preces(d, cel, mems, vespOf) {
    var f = fromEaster(d), pasch = f >= 0 && f < 56, sat = d.getDay() === 6, out = {laudes: false, horae: false, nona: false, vesperae: false, prima: false, completorium: false, cite: '§ XLII (pp. [47]-[48])'};
    var feria = /^(FER|FERM|VIG)$/.test(cel.cls);
    // § XLII.5: all the preces cease on ferias with a Memoria of a Totum Duplex communis or Duplex; with a Memoria of a
    // Semiduplex, Simplex or feast of three lessons, at Prime and Compline only
    var memD = mems.some(function (x) { return x.order === 4 || x.order === 5; }), memS = mems.some(function (x) { return x.order === 6 || x.order === 7 || x.order === 14; });
    // § XLII.1-3: at Vespers, Lauds and the little Hours "cum de Feria agitur", not in Paschaltide; not at None on Saturdays and on
    // the vigils of feasts of nine lessons, except in Lent
    if (feria && !pasch && !memD && !memS) {
      out.laudes = out.horae = true;
      out.nona = !((sat || cel.cls === 'VIG') && !(cel.quad));
      out.vesperae = !sat && vespOf === 'cur';                          // § XLII.5: not at Vespers of Saturday
    }
    // § XLII.4 (p. [47]): at Prime and Compline daily, except on Sundays, Duplex feasts and above, every day of the solemn and
    // most solemn octaves and within them even on a feast or simple octave kept in them; § XLII.5: not within the privileged
    // octave of the Epiphany; § XV.1, XVI.1, XVII (p. [25]-[26]): feasts of three lessons, Simplex, Semiduplex have them;
    // § XXV.1 (p. [29]): within simple octaves too
    var no = /^(SUN|SUN1|SUN2|TD1|TD2|TD|D|DEF)$/.test(cel.cls) || (cel.cls === 'OCTD' && /solemn/.test(cel.grade)) ||
      (cel.cls === 'INOCT' && /solemn/.test(cel.grade)) || cel.inSolOct || cel.inEpiOct || memD || cel.cls === 'FERP' && /Quad6[hfs]/.test(cel.key || '');
    out.prima = !no;
    out.completorium = !no && !sat;                                      // § XLII.5: not at Compline of Saturday
    return out;
  }

  // Compline psalms (§ XII.3, p. [22]; § XII.6, p. [23]): of Sunday in the feasts of nine lessons of the Lord, Our Lady, the Angels,
  // St John the Baptist, St Joseph, the Apostles and Evangelists, all feasts of the I and II class, the Vigils of the Epiphany and
  // Pentecost, Sundays within octaves and whole octaves of the Lord, the Friday after the octave of the Ascension; proper on the
  // Vigil of Christmas, the Triduum and All Souls; else of the feria
  function complinePsalms(d, cel) {
    if (/^(SUN|SUN1|SUN2)$/.test(cel.cls)) return 'dom';
    if (cel.cls === 'DEF' || /^(Dec24|Quad6[hfs])$/.test(cel.key || '')) return 'proper';
    var nine = /^(TD1|TD2|TD|D|SD|S|OCTD)$/.test(cel.cls) && cel.grade !== 'trium';
    if (/^(TD1|TD2)$/.test(cel.cls)) return 'dom';
    if (nine && (LORD.test(cel.title) || isBVM(cel.title) || ANGEL.test(cel.title) || /Joannis Bapt|Joseph/.test(cel.title) || APOST.test(cel.title))) return 'dom';
    if (/^(Jan5a|Pasc6s)$/.test(cel.key || '') || (fromEaster(d) === 47 && /^FER/.test(cel.cls))) return 'dom';
    // within octaves (and feasts kept in them): the octaves of Christmas, the Epiphany and Corpus Christi ("integræ Octavæ
    // Domini", § XII.3) and the solemn octaves of Our Lady (her Compline, C49 pp. 74-80) take the psalms of Sunday; the octaves
    // of the Ascension, the Sacred Heart and the other Saints those of the feria (Ordo O.P. 1944: 7-12 Jan., 27-30 Dec. "Compl.
    // oct. (Ps. Dom.)"; 12-14 Dec., 18 Aug. "Compl. B.M.V. (Ps. Dom.)"; 19 and 23 May, 20-21 Jun., 3 Jul. "Compl. fer.")
    var oc = cel.octOf || cel.inOctOf || '';
    if (/^(Dec25|Epi|CorpusChristi)/.test(oc) || (cel.solOctTitle && isBVM(cel.solOctTitle))) return 'dom';
    return 'feria';
  }

  // Te lucis (C49 pp. 9-18): the tune by rank; the seasons and feasts with a tune of their own are js/office.js teLucisTune's
  function teLucis(cel, d) {
    if (cel.cls === 'TD1') return 'i';                                                    // ¶ I, p. 13
    if (cel.inSolOct && !/^(TD1)$/.test(cel.cls)) return cel.cls === 'OCTD' ? 'td' : 'd'; // pp. 17-18: within a solemn octave
    if (cel.cls === 'TD2' || (cel.cls === 'TD' && APOST.test(cel.title))) return 'tdii';  // ¶ II, p. 14
    if (cel.cls === 'TD') return 'td';                                                    // ¶ III, p. 15
    if (cel.cls === 'D') return 'd';                                                      // ¶ IV, p. 16
    if (cel.cls === 'OCTD') return /solemn/.test(cel.grade) ? 'td' : 'd';                 // p. 18: octave days
    if (cel.cls === 'INOCT') return /solemn/.test(cel.grade) ? 'd' : 'sd';                // pp. 17-18
    if (/^(SD|S|3L|BVM)$/.test(cel.cls)) return 'sd';                                     // ¶ V, p. 17
    return null;                                                                          // the Time: office.js (pp. 9-12)
  }

  // Te Deum: § XV.2 (p. [25]) never in three lessons; § XVI.1 (pp. [25]-[26]) Simplex (and § XVII Semiduplex) always, save from
  // Septuagesima to Palm Sunday; § XVIII.1 (p. [26]) Duplex and above always; § XXI.2 (p. [27]) Our Lady's Saturday outside
  // Septuagesima; § XXIV.1 (p. [29]) octaves of three lessons always; § XXV.1 (p. [29]) simple octaves save in Septuagesima;
  // § XXVI.2 (p. [30]) solemn octaves always; Sundays: Psalterium, Dominica ad Matutinum (p. 9): "omnibus Dominicis, praeterquam
  // in Adventu et a Septuagesima usque ad Pascha exclusive"; ferias: never (the Office of the feria has no Te Deum)
  function teDeum(cel, t) {
    var sept = t.season === 'sept' || t.season === 'quad' || t.season === 'pass';
    if (/^(FER|FERM|FERP|VIG|3L|DEF)$/.test(cel.cls)) return false;
    if (/^(SUN|SUN1|SUN2)$/.test(cel.cls)) return !(t.season === 'adv' || sept);
    if (/^(S|SD|BVM)$/.test(cel.cls)) return !sept;
    if (cel.cls === 'INOCT' && cel.grade === 'simplex') return !sept;
    return true;
  }

  var cache = {};
  function base(d) {
    var k = iso(d);
    if (cache[k]) return cache[k];
    var m = R.day(d), o = R._office(d), cel = celebration(d, m, o);
    // the octave the day is in (solemn octaves change preces, Te lucis; § XXVI.2, p. [30]; C49 p. 17)
    var octs = o.cands.filter(function (c) { return (c.kind === 'octave' || c.kind === 'octday'); });
    octs.forEach(function (c) { c.grade = gradeOf(c); });
    cel.inSolOct = octs.some(function (c) { return c.kind === 'octave' && /solemn/.test(c.grade); }) || (cel.cls === 'INOCT' && /solemn/.test(cel.grade));
    var w = o.win;
    var so = octs.filter(function (c) { return c.kind === 'octave' && /solemn/.test(c.grade); })[0];
    cel.solOctTitle = so ? so.title : (cel.cls === 'INOCT' && /solemn/.test(cel.grade) ? (w.title || '') : '');
    cel.inOctOf = (octs.filter(function (c) { return c.kind === 'octave'; })[0] || {}).key || '';
    cel.inPrivOct = octs.some(function (c) { return c.kind === 'octave' && PRIV.test(c.key || ''); });
    cel.inEpiOct = octs.some(function (c) { return /^Epi/.test(c.key || ''); });
    cel.octOf = (w.kind === 'octave' || w.kind === 'octday') ? (w.of || w.key) : null;
    cel.withOct = (w.kind === 'feast' || w.kind === 'tfeast' || w.kind === 'octday') && (/oct=/.test(w.note || '') || !!OCT_GRADE[w.key] || w.kind === 'octday');
    if (o.t.kind === 'sunday' && w.kind === 'tfeast' && LORD.test(w.title || '')) cel.lordOnSunday = true;
    cel.quad = o.t.season === 'quad' || o.t.season === 'pass';
    cel.sunday = d.getDay() === 0;
    cache[k] = {m: m, o: o, cel: cel};
    return cache[k];
  }

  function day(date) {
    var d = new Date(date.getFullYear(), date.getMonth(), date.getDate());
    var b = base(d), n = base(addDays(d, 1)), cel = b.cel;
    var lauds = laudsMemoriae(d, b.m, b.o, cel);
    var v = vespers(d, cel, n.cel, b.m, n.m);
    var vcel = v.of === 'next' ? n.cel : cel;
    // the other commemorations of Vespers: those of the Office whose Vespers these are (II Vespers: today's; I Vespers: tomorrow's)
    var vm = (v.of === 'next' ? laudsMemoriae(addDays(d, 1), n.m, n.o, n.cel) : lauds).filter(function (x) { return !x.laudsOnly && x.order !== 17; });
    v.memoriae = v.memoriae.concat(vm.filter(function (x) { return !v.memoriae.some(function (y) { return y.title === x.title; }); }));
    var pr = preces(d, cel, lauds, v.of);
    // Compline follows the Vespers' Office (DIFF above)
    var cp = preces(v.of === 'next' ? addDays(d, 1) : d, vcel, v.of === 'next' ? laudsMemoriae(addDays(d, 1), n.m, n.o, n.cel) : lauds, 'cur');
    pr.completorium = d.getDay() !== 6 && cp.prima && !(v.of === 'next' && /^(SUN|SUN1|SUN2)$/.test(n.cel.cls));
    var res = {
      date: iso(d), title: cel.title, rank: cel.rank, cls: cel.cls, key: cel.key, kind: cel.kind, grade: cel.grade || '', lessons: cel.lessons,
      octaveOf: cel.octOf, inSolemnOctave: !!cel.inSolOct, transferredFrom: b.m.office.transferredFrom || null,
      laudes: {memoriae: lauds},
      vesperae: v,
      preces: pr,
      // the Compline after the I Vespers of a Sunday is Saturday's (Ordo 1944, 9 Dec., 19 Aug.: "Compl. Sabb.")
      completorium: {psalms: v.of === 'next' && /^SUN/.test(n.cel.cls) ? 'feria' : complinePsalms(v.of === 'next' ? addDays(d, 1) : d, vcel), teLucis: teLucis(vcel, d), of: v.of === 'next' ? 'next' : 'cur'},
      teLucis: teLucis(cel, d),
      teDeum: teDeum(cel, b.o.t),
      // § XXXIX.1 (p. [46]): the Athanasian Creed at Prime on Trinity Sunday and on the Sundays after the Epiphany and after
      // Trinity when their Office is said; not when a Totum Duplex communis, Duplex or solemn octave is commemorated
      athanasian: (fromEaster(d) === 56) || (cel.cls === 'SUN' && /^(Epi[2-6]r?|Pent([2-9]|1\d|2[0-4])|Epi[3-6]r)$/.test(b.o.t.key || '') &&
                  !lauds.some(function (x) { return x.order === 3 || x.order === 4 || x.order === 5; })),
      resumedSunday: b.o.resume ? b.o.resume.key : null,
      season: b.o.t.season
    };
    return res;
  }
  return {day: day, missal: R, _celebration: function (d) { return base(d).cel; }};
});
