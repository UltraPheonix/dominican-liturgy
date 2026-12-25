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
  // the corrected rubrics of "MUTANDA ET CORRIGENDA" (Brev. S.O.P. 1924, pdf 2129) on the Memoriæ of the Cross and of Our Lady and on the Athanasian Creed
  var MUTANDA_ON = true;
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

  // the grade of the octaves of the Kalendarium by the key of their feast ("oct=..." in data/kalendar39.js)
  var KAL_GRADE = {};
  Object.keys(KAL || {}).forEach(function (md) { (KAL[md] || []).forEach(function (e) { var m = /oct=(solemnissima|solemnis|simplex|Tres|solius)/.exec(e[3] || ''); if (m && e[2]) KAL_GRADE[e[2]] = m[1] === 'Tres' ? 'trium' : m[1]; }); });
  function gradeOf(c) {
    if (!c) return '';
    if (c.grade) return c.grade;
    var k = c.of || c.key || '';
    if (OCT_GRADE[k]) return OCT_GRADE[k];
    var m = /oct=(solemnissima|solemnis|simplex|Tres|solius)/.exec(c.note || '');
    if (m) return m[1] === 'Tres' ? 'trium' : m[1];
    if (KAL_GRADE[k]) return KAL_GRADE[k];
    // § XXII.4-6 (p. [28]): the simple octaves, those of three lessons and those "de sola Memoria", by name (the octave days of
    // the Kalendarium, "Octava S. Andreae" etc., carry no key: audit 16 Dec 2026, they were taken for solemn octave days)
    var ti = c.title || '';
    if (/Stephani|Joannis Ap|Innocent/.test(ti)) return 'trium';
    if (/Andre|Laurent|Nativitat.*B\. ?M|Augustin|Martini/.test(ti)) return 'solius';
    if (/Joannis Bapt|Dedicat/.test(ti)) return 'simplex';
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
    } else if (off.key === 'Nat1') {
      // the Office of the Sunday within the octave of Christmas kept on 30 Dec. (§ XXIX.3, p. [36]: "quo in casu die 30 Decembris
      // ..."; Missal p. 28): a Sunday's Office, nine lessons (§ I.3, p. [17]), within the solemnissima octave (audit 16 Dec 2026:
      // it was taken for a feria, with preces and without Te Deum)
      c.cls = 'SUN'; c.rank = 'Dominica minor'; c.lessons = 9; c.title = title || 'Dominica infra Octavam Nativitatis';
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
    // the Holy Name of Jesus: "Dominica inter Circumcisionem et Epiphaniam SS. NOMINIS JESU Totum duplex II classis" (Proper of the
    // Time, p. 322, pdf 400); Joseph's ruling 16 Dec 2026 (the Missal's rank in mrank.js is left as it is)
    if (c.key === 'Nat2' && c.cls === 'TD1') { c.cls = 'TD2'; c.rank = 'Totum Duplex II classis'; }
    // Paschaltide: "sive fiat de Tempore, sive de Sanctis, dicendi sunt tantum tres Psalmi ... et tres Lectiones" (§ III, p. [18];
    // § XII.1, p. [21]); audit 16 Dec 2026 (the feasts kept nine)
    if (t.season === 'pasch' && c.lessons === 9) c.lessons = 3;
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
    // § XXXI.4 (p. [39]): the minor Sunday keeps its Vespers against octave days "quae non sint privilegiatae" (Tabella II, p. [50]:
    // Dies octava solemnis -> Dominica 3, Dominica -> dies octava solemnis 4); the privileged octave days of the Lord are
    // preferred to it (Notanda 8, p. [52])
    if (c.cls === 'OCTD' && other && other.cls === 'SUN') v = /^(Epi|EpiOct|Asc|CorpusChristi)/.test(c.key || '') ? 62 : 60;
    return v;
  }
  // has the Office second Vespers? Not the feast of three lessons, which ends at None (§ XV.1, p. [25]), nor the Office of Our
  // Lady on Saturday (§ XXI.2, p. [27]); the octave day of three lessons is kept as such a feast (§ XXIV.2, p. [29])
  // All Souls: its Vespers are the Office of the Dead after the Vespers of All Saints, and on 2 Nov. the Vespers are of the
  // following (Ordo 1944, 1-2 Nov.: "Vesp. nulla mem." / "VF. a cap. seq., m. oct.")
  // the octave day of three lessons has its II Vespers: "Earum Officium in die Octava durat per totum diem" (§ XXIV.1, p. [29];
  // Ordo 1944, 4 Jan.: "VF. (de die oct.), m. B. V."; audit 16 Dec 2026)
  function hasII(c) { return !(c.cls === 'DEF' || c.cls === '3L' || c.cls === 'BVM' || c.cls === 'FERP' && /Quad6[hf]/.test(c.key || '')); }
  // has the Office first Vespers? Feasts of Simplex and above (§ XVI.1 p. [25]: "a Capitulo in primis Vesperis"), feasts of three
  // lessons only after a feria (§ XV.3, p. [25]), Sundays (§ IV.1, p. [18]: "ejus solemnitas a Vesperis Sabbati præcedentis
  // incipiat"), octave days (§ XXV.2, p. [29]); not ferias, vigils, days within an octave (the octave goes on); the Saturday
  // Office of Our Lady after a feria (below)
  // The Office of Our Lady on Saturday has its I Vespers on the Friday, from the chapter, with the psalms of the feria ("Feria
  // sexta praecedenti in Vesperis Psalmi feriales cum suis Antiphonis ... Capitulum", Officium B. M. V. in Sabbato, p. 129*;
  // § XII.7, p. [23]; Tabella II, p. [50]), as a feast of three lessons (§ XV.1); audit 16 Dec 2026 (it had none)
  function hasI(c, prev) {
    if (/^(FER|FERM|FERP|VIG|INOCT|DEF)$/.test(c.cls)) return false;
    if (c.cls === 'BVM') return /^(FER|FERM|VIG)$/.test(prev.cls) && !(prev.sunday);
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
  var LAUDS_MEM = {'0503': /Alexandri/, '0510': /Gordiani/, '0616': /Quirici/, '0702': /Processi/, '0723': /Apollinaris/, '0724': /Christinæ/, '0725': /Christophori/,
    '0728': /Nazarii/, '0729': /Felicis/, '0801': /Mac+hab/, '0806': /X[yi]sti/, '0807': /Donati/, '0808': /Cyriaci/, '0811': /Tiburtii/, '0814': /Eusebii/, '0818': /Agapiti/,
    '0822': /Timothei/, '0829': /Sabinæ/, '0830': /Felicis/, '0915': /Nicomedis/, '1002': /Leodegarii/, '1007': /Sergii/, '1031': /Quintini/, '1111': /Mennæ/, '1114': /Britii/,
    '1129': /Saturnini/};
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
  // the primary feasts of the Lord of the I class (§ XXVIII, p. [32]: Christmas, the Epiphany, Easter, the Ascension, Pentecost,
  // the Trinity, Corpus Christi); the Sacred Heart is secondary (p. [33]), Christ the King a feast of the Lord "sub aliquo
  // peculiari titulo" (p. [35]), so secondary (audit 16 Dec 2026)
  var PRIMARY_LORD = /^(Dec25|Epi|Pasc0|Asc|Pent0|Pent1|CorpusChristi)/;
  // no Memoria of the Sunday, occurring or concurring, on Christmas and the three days after, the Circumcision, the Holy Name, the
  // Epiphany (Notanda 9, p. [52]); the Holy Family holds the place of the Sunday (ibid.; Ordo 1944, 9 Jan.: "Dom. infra oct.
  // Epiph. (de qua nihil)")
  function noSunday(cel, d) {
    var md = mmdd(d);
    return (md >= '1225' && md <= '1228') || (cel.cls !== 'INOCT' && /^(Jan1|Nat2|Epi|Epi1)$/.test(cel.key || '') && !/^Epi[2-6]/.test(cel.key || '')) ||
      /Nominis Jesu|Circumcisio|Familiæ|Familiae/.test(cel.title || '') || (cel.cls !== 'INOCT' && /^Epiphania Domini$/.test(cel.title || ''));
  }
  // the day of the week on which the Homily of an impeded Sunday is read (§ VII.2, p. [20], pdf 39: "semper dies minus solemnis eligatur respectivæ hebdomadæ; in paritate die priore
  // legatur"): the day js/mrank.js marks (o.resume), but its list NOT_VACANT has 3 Nov. in it by a slip of the reading: B. Simon Ballacchi, Semiduplex, has the Homily "ut in Communi
  // unius Abbatis, pag. 98*" (p. 1752, pdf 1828, seen on the page image 22 Dec 2026), none of his own, so that he comes before S. Charles, Duplex (4 Nov. 2027; Ordo 1944, 30 Oct. and
  // 14 Nov.: on a Semiduplex). Without effect once mrank.js is put right.
  var VACANT = {'1103': 1}, HW = {FER: 0, INOCT: 1, '3L': 2, S: 3, SD: 4, D: 5, TD: 6};
  function resumed(d) {
    var r = base(d).o.resume || null, s = addDays(d, -d.getDay()), w = HW[base(d).cel.cls];
    for (var j = 1; j < 7; j++) {
      var x = addDays(s, j), i = Math.round((x - d) / DAY); if (!i) continue;
      var y = base(x).o.resume, v = HW[base(x).cel.cls], first = i < 0;
      if (r && !r.anticipated && VACANT[mmdd(x)] && v !== undefined && (v < w || (v === w && first))) return null;
      if (!r && VACANT[mmdd(d)] && y && !y.anticipated && (w < v || (w === v && !first))) return y.key;
    }
    return r ? r.key : null;
  }
  // the Sundays after the Octave of the Epiphany that Septuagesima cuts off and that find no place after the XXI Sunday after the Octave of the Trinity: "tunc
  // aliqua die hebdomadæ ante Septuagesimam, quæ juxta § VII num. 2 Rubricarum Generalium pro legenda Homilia Dominicali vacat, dicantur Oratio, Homilia et
  // Antiphonæ ad Benedictus et Magnificat Dominicæ, quæ resumi non potest, vel saltem fiat Memoria ejusdem Dominicæ, de qua lecta est Homilia" (p. 384, pdf 462, read
  // on the page image 22 Dec 2026); "Similiter de Dominica fiat Memoria in Laudibus, et Vesperis aliquo die infra hebdomadam" (§ XXXII.3, p. [41], pdf 61). The day:
  // "Dies vacantes pro legenda Homilia dominicali sunt Tota Duplicia communia et infra ... semper dies minus solemnis eligatur ...; in paritate die priore legatur"
  // (§ VII.2, p. [20], pdf 39). Returns the number of the Sunday (II-V) whose Homily belongs to the day d, or 0. In 2027: the II, on 20 Jan.
  function lostEpi(d) {
    var y = d.getFullYear(), E = R.easter(y), S = addDays(E, -63), i = Math.round((d - S) / DAY);
    if (i < -6 || i > -1) return 0;
    var s = new Date(y, 0, 14); while (s.getDay() !== 0) s = addDays(s, 1);
    var before = 0; while (s < S) { before++; s = addDays(s, 7); }
    var a = new Date(y, 10, 27); while (a.getDay() !== 0) a = addDays(a, 1);                       // Advent I; the Sundays after the Octave of the Trinity: Easter + 70 to it
    var n = Math.round((a - addDays(E, 70)) / DAY / 7), lost = [], v = {FER: 0, INOCT: 1, S: 2, SD: 3, D: 4, TD: 5}, free = [];
    for (var k = before + 1; k <= 5 - Math.max(0, n - 22); k++) lost.push(k);
    for (var j = -6; j < 0; j++) { var c = base(addDays(S, j)).cel; if (c.cls in v) free.push([v[c.cls], j]); }
    free.sort(function (x, z) { return x[0] - z[0] || x[1] - z[1]; });
    var days = free.slice(0, lost.length).map(function (x) { return x[1]; }).sort(function (x, z) { return x - z; }), at = days.indexOf(i);
    return at < 0 ? 0 : lost[at];
  }
  function laudsMemoriae(d, m, o, cel) {
    var out = [], t = o.t, md0 = mmdd(d), le = lostEpi(d);
    if (le && cel.cls !== 'FER') out.push({kind: 'sunday', key: 'Epi' + (le + 1), title: 'Dominica ' + ['', 'I', 'II', 'III', 'IV', 'V'][le] + ' post Octavam Epiphaniæ', rank: '', grade: '', order: 1, homilia: le});
    // All Souls: "In ejus autem Officio nulla fit Memoria" (Notanda 10, p. [52]; § XXXII.11, p. [43]); the Triduum: nothing of any
    // feast (§ XXIX.5, p. [36]; § XVI.4, p. [26]); audit 16 Dec 2026
    if (cel.cls === 'DEF' || (cel.cls === 'FERP' && /^Quad6[hfs]$/.test(cel.key || ''))) return out;
    var noSun = noSunday(cel, d);
    (m.commemsAll || m.commems).forEach(function (c) {   // (all that occurs: js/mrank.js leaves out of commems what Lauds leave out)
      if (c.privateOnly && /^(sunday)$/.test(c.kind) && (c.resumedSunday || c.anticipated)) return;   // DIFF: the Homily is read
      if (c.key === 'Adv4' && c.privateOnly) return;
      if (c.kind === 'sunday' && noSun) return;
      // the Trinity is the Office of the first Sunday after Pentecost (§ XXX.3, p. [38]): no Memoria of it (Ordo 1944, 4 Jun.:
      // "Offic. festiv." without "m. Dom."; but the Rosary, 1 Oct.: "m. Dom. ttm."); audit 16 Dec 2026
      if (c.kind === 'sunday' && cel.key === 'Pent1') return;
      // the feria is commemorated only in Advent, Lent and the Rogations (and the Friday after the octave of the Ascension):
      // "aliis vero temporibus nulla est facienda Memoria de Feria" (§ XXXII.4, p. [41]): not the September Ember days (Ordo 1944,
      // 20 and 23 Sept.: "Vesp. seq. ..., m. praec.", "m. B.M.V." only); audit 16 Dec 2026
      if (c.kind === 'feria' && !/^(adv|quad|pass)$/.test(t.season) && !t.rogation && fromEaster(d) !== 47) return;
      // the Vigil of a Saint on a feria: "totum Officium fit de Feria cum Homilia Vigiliæ" (§ XXXVII.1, p. [46], pdf 66): nothing of the feria to
      // commemorate (Ordo 1944, 29 Nov.: no "m. fer."); 29 Nov. 2027 gave the Advent feria twice; 22 Dec 2026
      if (c.kind === 'feria' && cel.cls === 'VIG') return;
      // the days within the octaves of three lessons (St Stephen, St John, the Innocents) are not commemorated in a Totum Duplex I or
      // II classis: "Memoria vero diei infra Octavam omittitur in utrisque Vesperis et Laudibus Festi I et II classis" (§ XXV.4, p.
      // [29]; Ordo 1944, 27 and 28 Dec.: "m. Nat." only, 1 Jan.: no Memoria); audit 16 Dec 2026
      if (/^(TD1|TD2)$/.test(cel.cls) && /^Infra Octavam/.test(c.title || '')) return;
      // a vigil falling on an Office of nine lessons: "Dimittitur Homilia, sed non Missa Vigiliae" (§ XXXVII.2, p. [46]): it is
      // commemorated in the Mass only (Ordo 1944, 7 Dec.: "(Vigilia) S. Ambrosii ... m. fer. et diei oct. S. Andreae"; 31 Oct.:
      // "Vigil. ... Reliquiarum ... m. S. Quintini"); audit 16 Dec 2026
      if (c.kind === 'vigil' && (/^(TD1|TD2|TD|D|SD|S|SUN|SUN1|SUN2)$/.test(cel.cls) || (cel.cls === 'OCTD' && cel.grade !== 'trium'))) return;
      // a vigil on a day within an octave: its Homily is read ("duæ priores erunt de Feria currenti vel de Homilia Feriæ currentis",
      // § XXV.1, p. [29]), no Memoria (the order of § XXXIII.1, p. [43], knows only the Vigil of the Epiphany; Ordo 1944, 27 Oct.:
      // "(Vigilia) De oct. Dedic. ... Lect. I et II Homil. Vigil. ... Lect. III de oct.", and no "m."); 17 Dec 2026
      if (c.kind === 'vigil' && cel.cls === 'INOCT' && !/Epiph/.test(c.title || '')) return;
      var x = {kind: c.kind, key: c.key, title: c.title, rank: c.rank, grade: c.okind === 'octave' || c.okind === 'octday' || /^Octava /.test(c.title || '') ? gradeOf(c) : ''};
      if (c.okind === 'octday') x.kind = 'octday';
      x.order = orderOf(x);
      // the feasts of which only the Lauds have a Memoria: "In Laudibus Memoria" in the Proper of the Saints, "Memoria in L." in the
      // Kalendarium (pp. [6]-[15]); § XXXIII.1 (p. [43]) 17 "de Festo solius Memoriæ in Laudibus tantum" (Ordo 1944, 7 Aug.: "VF. a
      // cap. seq., m. praec. et oct.", no S. Cyriacus); 17 Dec 2026
      if (c.kind === 'memoria' && LAUDS_MEM[md0] && LAUDS_MEM[md0].test(x.title)) { x.order = 17; x.laudsOnly = true; }
      // three lessons and "solius Memoriæ" are omitted with their Memoria "in diebus Ascensionis, Pentecostes, Trinitatis, et Corporis
      // Christi, usque ad eorum Octavas inclusive" (§ XV.5, p. [25]; § XIV.2; § XXVI.3, p. [30]); so too in the octave of the Sacred
      // Heart (Ordo 1944: 19 May S. Pudentiana, 9 June SS. Primus and Felicianus, 18-19 June: "hoc anno nihil fit")
      var fe = fromEaster(d);
      if (x.order >= 13 && x.order <= 17 && (fe >= -3 && fe <= 7 || fe >= 39 && fe <= 46 || fe >= 49 && fe <= 75)) return;   // ("in Coena Domini, et deinceps usque ad Dominicam in Albis inclusive"; Ordo 1944, 14 Apr.)
      // Monday and Tuesday of Pentecost, I class: nothing of the feasts up to Totum Duplex (§ XVI.4, p. [26]: "Omittitur Festum Simplex et
      // ejus Memoria ... Feria II et III Paschæ et Pentecostes"; p. [37]; Ordo 1944, 30 May: "De B. Andrea Franchi hoc anno nihil fit")
      if ((fe === 1 || fe === 2 || fe === 50 || fe === 51) && x.kind === 'feast' && x.order >= 4) return;   // (and of Easter: Ordo 1944, 10 and 11 Apr., B. Antonius Neyrot, S. Leo: "hoc anno nihil fit")
      // § XXXII.1 b (p. [41]): in a Totum Duplex I classis, the Sunday, a privileged octave, the Vigil of the Epiphany and a major
      // feria are commemorated; Totum Duplex communis to Simplex at Lauds only; in the primary feasts of the Lord of the I class
      // of the universal Church not even those
      if (cel.cls === 'TD1') {
        // § XV.5 (p. [25]), § XIV.2, § XXIII.2 (p. [28]): three lessons, their octave days, Memoriae and octave days "solius
        // Memoriae" omitted (audit 16 Dec 2026: 13 and 15 were kept)
        if (x.order >= 13 && x.order <= 17) return;
        // the octave days of nine lessons (3, 8) as the Totum Duplex communis to Simplex: at Lauds only, nothing in the primary
        // feasts of the Lord (§ XXV.4, p. [29]; Notanda 4, p. [51]: "Idem valet pro diebus Octavis novem Lectionum")
        if (x.order >= 3 && x.order <= 8) { if (PRIMARY_LORD.test(cel.key || '')) return; x.laudsOnly = true; }
        if (x.order === 9 || x.order === 10) return;                             // § XXV.4, XXVI.5 (p. [30]): within a non-privileged octave omitted
      }
      // § XXXII.2 b (p. [41]): in a Totum Duplex II classis, the minor Sunday, the Vigil of the Epiphany, Totum Duplex communis
      // to Simplex, a day within a privileged octave and the major feria; three lessons at Lauds only
      if (cel.cls === 'TD2') {
        // three lessons and their octave days at Lauds only (§ XV.4, p. [25]; Notanda 5, p. [51]), and so the feasts and octave
        // days "solius Memoriae" (§ XIV.2, § XXIII.2, p. [24], [28]; Ordo 1944, 8-9 Nov.: "Vesp. seq., m. praec. ttm.", Lauds "m. S.
        // Theodori", "Vesp. m. seq."); not within the octave of Christmas nor on the Circumcision, whose Vespers have laws of
        // their own (§ XXXI.11; Ordo 1944, 29 Dec.)
        if (x.order >= 13 && x.order <= 17 && !(md0 >= '1226' && md0 <= '1231')) x.laudsOnly = true;
        if (x.order === 9 || x.order === 10) return;                             // § XXV.4 (p. [30])
      }
      // the octave of the Trinity within that of Corpus Christi: on the Friday at Lauds and Vespers, "Sabbato vero in Laudibus
      // tantum" (§ XXVII, p. [31]; Ordo 1944, 10 Jun.)
      if (d.getDay() === 6 && /Trinit/.test(x.title || '') && (cel.octOf === 'CorpusChristi' || cel.inOctOf === 'CorpusChristi')) x.laudsOnly = true;
      // two Offices of the same Person: "omittitur, nisi agatur de mysteriis Domini diversis, Memoria alterius" (§ XXIX.9, p. [37]; Notanda 7, p. [51]; Joseph,
      // 16 Dec 2026): no Memoria of an octave of Our Lady, or of its octave day, on a feast of hers (22 Aug., the Immaculate Heart); 22 Dec 2026
      if ((x.kind === 'octday' || x.kind === 'octave') && isBVM(x.title || '') && /^(TD1|TD2|TD|D|SD|S)$/.test(cel.cls) && isBVM(cel.title || '')) return;
      out.push(x);
    });
    // Our Lady's Saturday in Advent commemorates the Advent feria at Lauds (and so at the Vespers whose Office it is): "De Feria fiat
    // quotidie Memoria in Adventu ... cum aliquod Festum in iisdem contigerit celebrari" (§ XXXII.4, p. [41]; § XIII.1, p. [24]
    // counts the Office of Our Lady among the "Festa"); Joseph 16 Dec 2026 (audit Q2)
    if (cel.cls === 'BVM' && t.season === 'adv' && !out.some(function (x) { return x.kind === 'feria'; })) {
      var fx = {kind: 'feria', key: t.key || null, title: 'Feria', rank: '', grade: '', order: 11};
      var at = out.findIndex(function (x) { return (x.order || 99) > 11; });
      if (at < 0) out.push(fx); else out.splice(at, 0, fx);
    }
    // § XXXII.10 (p. [43]): the Cross, Low Sunday to the Vigil of the Ascension, not on Duplex and above, within solemn octaves,
    // nor on the Sundays after the octave of Easter when a Totum Duplex communis or Duplex is commemorated
    var f = fromEaster(d);
    // ("diebus infra Octavam Solemnem": also on a feast kept within it, § XXVI.2 p. [30]; audit 16 Dec 2026)
    // ("MUTANDA ET CORRIGENDA", pdf 2129, read on the page image 22 Dec 2026: "In Rubricis de Memoria B. Mariæ V. et S. Crucis, Dominicis diebus ad utrasque
    // Vesperas et Laudes facienda, deleas verba: exceptis Dominicis infra Octavas Solemnes, vel: omittitur infra Octavas Solemnes"; "§ XXXII - n. 9, linea 10,
    // deleas verba Solemnis et"; "§ XXVI - n. 4, legas sic: Quæcumque Octava Solemnis occurrens in Dominica... consideretur tamquam Octava Simplex": so on a
    // Sunday kept within a solemn octave the Cross and Our Lady have their Memoria, but not Our Lady within an octave of her own. The Sundays within the
    // privileged octaves are not "de simplici Dominica": Ordo 1944, 21 May "m. Ascens." only, 11 June "m. oct. et S. Barnabae", 18 June "m. SS. Cordis".
    // Switched on (MUTANDA_ON) 22 Dec 2026, when the checker had the corrected rule: 17 Apr. (Vespers), 18 Apr., 4 July, 7 Nov. 2027)
    var sunSol = MUTANDA_ON && /^SUN/.test(cel.cls) && cel.inSolOct && !cel.inPrivOct;
    if (f >= 7 && f < 38 && !/^(TD1|TD2|TD|D|OCTD)$/.test(cel.cls) && (!cel.inSolOct || sunSol) &&
        !(d.getDay() === 0 && f !== 7 && out.some(function (x) { return x.order === 4 || x.order === 5; })))          // "Dominicis post Octavam Paschæ": not Low Sunday, which has it always (p. 619, pdf 697: "Postea fiat Memoria de Cruce")
      out.push({kind: 'cross', title: 'De Cruce', order: 18});
    // § XXXII.9 (p. [42]-[43]): Our Lady on Sundays when the Sunday is kept (not within solemn octaves and those of Our Lady and on
    // their octave days, nor when a Totum Duplex communis or Duplex is commemorated), and from the octave day of St Stephen to
    // the I Vespers of the octave day of the Epiphany (not at Lauds of the Vigil of the Epiphany, nor on the Holy Name, the
    // Epiphany, the Holy Family)
    var md = mmdd(d);
    if ((cel.cls === 'SUN' || cel.cls === 'SUN1' || cel.cls === 'SUN2') && (!cel.inSolOct || sunSol) &&
        !out.some(function (x) { return x.order === 4 || x.order === 5 || x.order === 3 || (x.order === 9 && (!MUTANDA_ON || isBVM(x.title || ''))); }))
      out.push({kind: 'bvmSun', title: 'De B. Maria V.', order: 19});
    // (from the octave day of St Stephen, 2 Jan., not from 27 Dec.: Ordo 1944, 29 and 31 Dec. without it, 3 Jan. "m. ... B.M.V.";
    // and on the days within the octave of the Epiphany, which are not the feast: Ordo 1944, 8 Jan. "m. B. V."; audit 16 Dec 2026)
    if (md >= '0102' && md <= '0112' && md !== '0105' && !(cel.cls !== 'INOCT' && /Nominis Jesu|Epiphania|Familiæ|Familiae/.test(cel.title)) && !out.some(function (x) { return x.kind === 'bvm'; }))
      out.push({kind: 'bvmNat', title: 'De B. Maria V.', order: 19});
    out.sort(function (a, b) { return a.order - b.order; });
    return out;
  }

  // ---------------------------------------------------------------- Vespers (§ XXXI, pp. [39]-[41])
  // two days of the same octave, or the feast and a day of its octave (the same Person: § XXXI.12, p. [40]); Easter Saturday and
  // Low Sunday, its octave day
  function sameOctave(a, b) {
    var x = a.octOf || a.key || '', y = b.octOf || b.key || '';
    if (!(a.cls === 'INOCT' || a.cls === 'OCTD' || a.octOf || /^(TD1|TD2)$/.test(a.cls)) || !(b.cls === 'INOCT' || b.cls === 'OCTD' || b.key === 'Pasc1')) return false;
    if (x && x === y) return true;
    var p = /^(Pasc0|Pent0)/.exec(x), q = /^(Pasc0|Pent0)/.exec(y);
    if (p && q && p[1] === q[1]) return true;
    return /^Pasc0/.test(x) && b.key === 'Pasc1';
  }
  function vespers(d, cur, nxt, curM, nxtM, curL) {
    var r = {of: 'cur', how: 'integral', memoriae: [], cite: ''};
    r.ctx = {cur: cur, curL: curL || []}; r.nxt = nxt;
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
    // same Person (§ XXXI.12, p. [40]): the octave goes on, or the feast is followed by a day of its octave: no Memoria of the
    // other (audit 16 Dec 2026: the days within the octaves of the Epiphany, the Ascension, Corpus Christi, the Sacred Heart
    // each commemorated the next, and the Epiphany its octave); the octave day has its I Vespers from the chapter (§ XXV.2)
    if (sameOctave(cur, nxt)) { r.cite = '§ XXXI.12 (p. [40])'; if (nxt.cls === 'OCTD' || (nxt.cls === 'SUN1' && nxt.key === 'Pasc1')) { r.of = 'next'; r.how = nxt.cls === 'OCTD' && !LORD_OCTD.test(nxt.key || '') ? 'capitulo' : 'integral'; } return r; }
    if (!b) { r.cite = 'the following Office has no I Vespers'; addMem(r, nxt, 'next'); return r; }
    if (!a) { r.of = 'next'; r.how = /^(TD1|TD2|TD)$/.test(nxt.cls) ? 'integral' : 'capitulo'; r.cite = '§ XV.1 / § XXI.2: the Office of the day ends at None'; return r; }
    var nc = nobility(cur, nxt), nn = nobility(nxt, cur);
    // Ash Wednesday gives its Vespers to a following Office of nine lessons like the other major ferias: its Vespers print "Si Vesperæ
    // de Feria non fuerint, fiet de ea Memoria per Ant. Thesaurizáte" (p. 459, pdf 537); 17 Dec 2026
    if (cur.key === '5aw') nc = 2;
    // § XXXI.6 (p. [40]): a Totum Duplex communis or Duplex after the octave day of the Epiphany, the Ascension or a solemn octave
    // has only a Memoria in its I Vespers
    if (cur.cls === 'OCTD' && (/^(Epi|Asc)/.test(cur.key || '') || /solemn/.test(cur.grade)) && /^(TD|D)$/.test(nxt.cls)) nn = -1;
    // in parity of rite: § XXVIII.1 (p. [31]) b) the greater solemnity (an octave, a holy day) on the feast and its octave day,
    // c) primary before secondary (not in our data), d) the dignity of the Person: the Lord, Our Lady, the Angels, St John the
    // Baptist, St Joseph, the Apostles, the Evangelists (the example of § XXXI.2: the Rosary, with its octave, keeps its II
    // Vespers against St Francis)
    if (nn === nc && nc >= 30) {
      var sc = (cur.withOct || feriata(cur) ? 2 : 0), sn = (nxt.withOct || feriata(nxt) ? 2 : 0);
      if (sc === sn) { sc = dignity(cur); sn = dignity(nxt); }
      if (sc > sn) nc += 0.5; else if (sn > sc) nn += 0.5;
    }
    if (nn > nc || (nn === nc && nc >= 30)) {
      // § XXXI.2 (p. [39]): in parity the I Vespers are the nobler; § XII.8 (p. [23]): the I Vespers of a Totum Duplex are never
      // divided; § XXXI.7-9 (p. [40]): Duplex, Semiduplex, Simplex of equal nobility, and a Duplex after a Semiduplex, Simplex or
      // a day within an octave: "a Capitulo" of the following, psalms of the feria
      // the I Vespers of an octave day begin at the chapter, without the responsory (§ XXV.2, p. [29]; § XXVI.1, p. [30]; Ordo 1944,
      // 7 Nov.: "VF. a cap. (sine R.) seq."); that of the Epiphany has its own page (LORD_OCTD)
      r.of = 'next'; r.how = /^(TD1|TD2|TD|SUN|SUN1|SUN2)$/.test(nxt.cls) || (nxt.cls === 'OCTD' && LORD_OCTD.test(nxt.key || '')) ? 'integral' : 'capitulo';
      r.cite = nn === nc ? '§ XXXI.2, 7 (pp. [39]-[40])' : '§ XXXI.2 (p. [39])';
      addMem(r, cur, 'prev');
    } else {
      r.cite = '§ XXXI.2 (p. [39])'; addMem(r, nxt, 'next');
    }
    return r;
  }
  // § XXVIII.1 b (p. [31], pdf 51): "Major solemnitas, scilicet si Festum celebretur cum feriatione etiam in foro reducta vel sublata, aut cum Octava": the
  // "FESTA FERIATA" listed p. [35] (pdf 55): S. Joachim is one, S. Hyacinth is not, so 16 Aug. keeps its II Vespers; 22 Dec 2026
  var FERIATA = /^(Nativitas Domini|Circumcisio|Epiphania|Ascensio Domini|(SS\. )?Corpus Christi|Inventio (S\.|Sanctæ) Crucis|Conceptio Immaculata|Immaculata Conceptio|Purificatio|Annuntiatio|Assumptio B|Nativitas B\. ?M|Dedicatio S\. Mich|S\. Micha[ëe]lis|Nativitas S\. Joannis Bapt|(Solemnitas )?S\. Joseph( |$)|(Solemnitas )?S\. Joseph,|S\. Andreæ Ap|S\. Thomæ Ap|S\. Joannis Ap|S\. Mat+h?iæ Ap|SS\. Philippi et Jacobi|SS\. (App\. )?Petri et Pauli|S\. Jacobi Ap|S\. Bartholomæi|S\. Matthæi Ap|SS\. Simonis et Judæ|S\. Stephani Protom|SS\. Innocentium|S\. Annæ|S\. Laurentii M|S\. Joachim|(Festivitas )?Omnium Sanctorum)/;
  function feriata(c) { return /^(TD1|TD2)$/.test(c.cls) && FERIATA.test(c.title || '') && !/Calasan|Cupert/.test(c.title || ''); }
  function dignity(c) {
    var t = c.title || '';
    return LORD.test(t) ? 7 : isBVM(t) ? 6 : ANGEL.test(t) ? 5 : /Joannis Bapt/.test(t) ? 4 : /Joseph/.test(t) ? 3 : /\bApp?\.|Apost/.test(t) ? 2 : /Evang/.test(t) ? 1 : 0;
  }
  // the octave days of the Ascension, of Corpus Christi and of the Sacred Heart begin at the chapter without the responsory as every other: "In primis Vesperis Octavæ diei, quæ a Capitulo sine
  // Responsorio incipiunt" (§ XXV.2, p. [29], pdf 49; § XXVI.1); "Festa Tota Duplicia (exceptis diebus Octavis solemnibus) in I Vesperis semper habeant quinque Psalmos proprios" (§ XII.8, p.
  // [23]); Ordo 1944, 24 May: "Vesp. ... a cap. (sine R.) seq. (ad Magn. ant. ut in I Vesp.)", 14 June: "Vesp. a cap. (sine R.) seq.", 22 June: "VF. a cap. (sine R.) seq."; 22 Dec 2026
  var LORD_OCTD = /^(Dec25|Epi|EpiOct|Pasc0|Pent0)/;
  // the Memoria of the concurring Office (§ XXXII.1 a, c and 2 a, c, p. [41]; § XXXIII.2, p. [42]: it is always the first)
  function addMem(r, x, side) {
    var cur = (r.ctx || {}).cur || {}, curL = (r.ctx || {}).curL || [];
    // § XXXII.4 (p. [41]): no Memoria of a minor feria; the Advent and Lent feria is commemorated once, from the list of the
    // Office of the Vespers (audit 16 Dec 2026: a second, untitled Memoria of the following feria)
    if (/^(FER|FERM|FERP|VIG|DEF)$/.test(x.cls)) return;                // All Souls: Ordo 1944, 1 Nov. "Vesp. nulla mem."
    if (x.cls === 'INOCT' && !PRIV.test(x.octOf || '')) { if (side === 'next') return; }   // § XXXII.1 c, 2 c
    // the Sunday within the octaves of Christmas, the Epiphany, the Ascension, Corpus Christi (and the Sacred Heart) is not
    // commemorated at the Vespers of the Saturday (§ VI.1, p. [19]; § XXXII.3, p. [41]; Ordo 1944, 20 May, 10 and 17 Jun.: "nihil
    // de Dominica")
    if (side === 'next' && /^SUN/.test(x.cls) && x.inPrivOct) return;
    // a following feast of three lessons, octave day of three lessons, Office of Our Lady on Saturday: a Memoria only after a
    // Semiduplex, Simplex or simple octave day, and on the Monday after the Sunday (if the Sunday commemorated no Totum Duplex or
    // Duplex); nothing after a Duplex and above (§ XV.3, p. [25]; § XXXII.1 c, 2 c; Tabella II, p. [50]; Notanda 12, p. [52])
    if (side === 'next' && (x.cls === '3L' || x.cls === 'BVM' || (x.cls === 'OCTD' && x.grade === 'trium'))) {
      var after = /^(S|SD)$/.test(cur.cls) || (cur.cls === 'OCTD' && cur.grade === 'simplex') ||
        (x.cls !== 'BVM' && /^SUN/.test(cur.cls) && !curL.some(function (y) { return y.order === 4 || y.order === 5; }));
      if (!after) return;
    }
    if (x.cls === 'BVM' && side !== 'next') return;
    // § XXXII.1 a (p. [40]): in the I Vespers of a Totum Duplex I classis a Memoria of the preceding Office only if it is a Sunday,
    // a privileged octave, a Totum Duplex I or II classis or a feria of Advent or Lent; § XXXII.2 a (p. [41]): in those of a Totum
    // Duplex II classis not of a Semiduplex, Simplex, day within a non-privileged octave or other feria (Tabella II: "1. Totum de
    // sequenti, nihil de praecedenti"; Ordo 1944, 7 Dec. "Vesp. seq. ..., m. fer."); audit 16 Dec 2026
    if (side === 'prev' && r.of === 'next') {
      var nx = r.nxt || {};
      if (nx.cls === 'TD1' && !(/^SUN/.test(x.cls) || /^(TD1|TD2)$/.test(x.cls) || (x.cls === 'INOCT' && PRIV.test(x.octOf || '')))) return;
      if (nx.cls === 'TD2' && (/^(SD|S)$/.test(x.cls) || (x.cls === 'OCTD' && x.grade === 'simplex') || (x.cls === 'INOCT' && !PRIV.test(x.octOf || '')))) return;
    }
    var mem = {kind: side === 'next' ? 'sequentis' : 'praecedentis', title: x.title || (/^SUN/.test(x.cls) ? 'Dominica' : ''), rank: x.rank, cls: x.cls, key: x.key || null};
    r.memoriae.unshift(mem);
  }

  // ---------------------------------------------------------------- preces (§ XLII, pp. [47]-[48])
  function preces(d, cel, mems, vespOf) {
    var f = fromEaster(d), pasch = f >= 0 && f < 56, sat = d.getDay() === 6, out = {laudes: false, horae: false, nona: false, vesperae: false, prima: false, completorium: false, cite: '§ XLII (pp. [47]-[48])'};
    // Ash Wednesday and Monday to Wednesday of Holy Week (major privileged ferias) too: Brev. 1924 p. 457-459 (pdf 535-537), the
    // Kyrie printed at Lauds, the Hours and Vespers of Ash Wednesday; p. 458: "usque ad Feriam iv ante Cenam Domini inclusive"
    var feria = /^(FER|FERM|VIG)$/.test(cel.cls) || (cel.cls === 'FERP' && /^(5aw|Quad6[mtw])$/.test(cel.key || ''));
    // § XLII.5: all the preces cease on ferias with a Memoria of a Totum Duplex communis or Duplex; with a Memoria of a
    // Semiduplex, Simplex or feast of three lessons, at Prime and Compline only
    var memD = mems.some(function (x) { return x.order === 4 || x.order === 5; }), memS = mems.some(function (x) { return x.order === 6 || x.order === 7 || x.order === 14; });
    // but not on Ash Wednesday and Monday to Wednesday of Holy Week, whose own place says "Ab hac die usque ad Feriam iv ante Cenam Domini inclusive, quando fit Officium de Feria,
    // non omittantur Preces ... ad Nonam" (p. 458, pdf 536; the Kyrie printed at Lauds, p. 457, pdf 535, and p. 531, pdf 609, with "Deinde dicantur Preces" at Prime); Ordo 1944, each day with a Duplex commemorated: 23 Feb., 3 and 4 Apr. "Preces et
    // Prostr. ad omnes Horas", 5 Apr. "usque ad Nonam incl."; the coordinator's decision, 22 Dec 2026
    if (cel.cls === 'FERP' && feria) memD = memS = false;
    // § XLII.1-3: at Vespers, Lauds and the little Hours "cum de Feria agitur", not in Paschaltide; not at None on Saturdays and on
    // the vigils of feasts of nine lessons, except in Lent
    if (feria && !pasch && !memD && !memS) {
      out.laudes = out.horae = true;
      out.nona = !((sat || cel.cls === 'VIG') && !(cel.quad));
      out.vesperae = !sat && vespOf === 'cur';                          // § XLII.5: not at Vespers of Saturday
      // from 17 Dec. "in Vesperis nec Preces dicantur nec prostrationes fiant, etiam si Officium de Feria fuerit" (Brev. 1924 p. 238,
      // VII Antiphonae majores; Ordo 1944, 18 Dec.: "Preces et Prostr. ad omnes Horas, exc. Vesp."); audit 16 Dec 2026
      var md = mmdd(d);
      if (md >= '1217' && md <= '1223') out.vesperae = false;
    }
    // a feast of three lessons ends at None and the Vespers are of the feria: "Preces dicuntur in Vesperis ... cum de Feria agitur" (§ XLII.1,
    // p. [47]; § XV.1, p. [25]), not in Paschaltide nor on Saturday (§ XLII.2, 5); 17 Dec 2026
    if (cel.cls === '3L' && vespOf === 'none' && !pasch && !sat && !memD) out.vesperae = true;
    // § XLII.4 (p. [47]): at Prime and Compline daily, except on Sundays, Duplex feasts and above, every day of the solemn and
    // most solemn octaves and within them even on a feast or simple octave kept in them; § XLII.5: not within the privileged
    // octave of the Epiphany; § XV.1, XVI.1, XVII (p. [25]-[26]): feasts of three lessons, Simplex, Semiduplex have them;
    // § XXV.1 (p. [29]): within simple octaves too
    var no = /^(SUN|SUN1|SUN2|TD1|TD2|TD|D|DEF)$/.test(cel.cls) || (cel.cls === 'OCTD' && /solemn/.test(cel.grade)) ||
      (cel.cls === 'INOCT' && /solemn/.test(cel.grade)) || cel.inSolOct || cel.inEpiOct || memD || cel.cls === 'FERP' && /Quad6[hfs]/.test(cel.key || '');
    out.prima = !no;
    out.completorium = !no && !sat;                                      // § XLII.5: not at Compline of Saturday
    // the Vigil of Christmas: "Hac die in Laudibus et deinceps usque ad Vesperas exclusive fiat Officium sicut in festo Duplici"
    // (Brev. 1924 p. 250, pdf 328): no Preces at Lauds, Prime and the little Hours (§ XLII.1, 4, p. [47]); Prime has the
    // "Oratio In hac hora" of the days without them (p. 251, pdf 329; p. 31, pdf 109); advent helper 16 Dec 2026
    if (cel.key === 'Dec24') out.laudes = out.horae = out.nona = out.vesperae = out.prima = false;
    // the Vigil of the Epiphany "locum tenet Officii Dominicæ ... proinde gaudet omnibus privilegiis Dominicæ. Ideo non dicuntur
    // Preces" (Proper of the Time, p. 345, pdf 423; at Prime "Nullæ Preces", p. 346, pdf 424); lead's ruling 16 Dec 2026
    // Wednesday of Holy Week, Vespers: "Non dicantur Preces." (p. 536, pdf 614); Ordo 1944, 5 Apr.: "Preces et Prostr. usque ad Nonam incl."
    if (cel.key === 'Quad6w') out.vesperae = out.completorium = false;
    if (cel.key === 'Jan5a') out.laudes = out.horae = out.nona = out.vesperae = out.prima = out.completorium = false;
    return out;
  }

  // Compline psalms (§ XII.3, p. [22]; § XII.6, p. [23]): of Sunday in the feasts of nine lessons of the Lord, Our Lady, the Angels,
  // St John the Baptist, St Joseph, the Apostles and Evangelists, all feasts of the I and II class, the Vigils of the Epiphany and
  // Pentecost, Sundays within octaves and whole octaves of the Lord, the Friday after the octave of the Ascension; proper on the
  // Vigil of Christmas, the Triduum and All Souls; else of the feria
  function complinePsalms(d, cel) {
    // the octaves of Easter and Pentecost: p. 599 (pdf 677): "Idem modus dicendi Completorium [Dicantur tres Psalmi de Dominica, p. 598] servetur
    // usque ad Sabbatum subsequens exclusive"; the Saturday, p. 620 (pdf 698): "Psalmi de Dominica"; p. 682 (pdf 760): "Hodie et per totam
    // Octavam dicuntur Psalmi de Dominica"
    var fE = fromEaster(d); if (fE >= 0 && fE < 7 || fE >= 49 && fE < 56) return 'dom';
    if (/^(SUN|SUN1|SUN2)$/.test(cel.cls)) return 'dom';
    if (cel.cls === 'DEF' || /^(Dec24|Quad6[hfs])$/.test(cel.key || '')) return 'proper';
    var nine = /^(TD1|TD2|TD|D|SD|S|OCTD)$/.test(cel.cls) && cel.grade !== 'trium';
    if (/^(TD1|TD2)$/.test(cel.cls)) return 'dom';
    if (nine && (LORD.test(cel.title) || isBVM(cel.title) || ANGEL.test(cel.title))) return 'dom';
    // the feasts of S. John the Baptist, S. Joseph and the Apostles, not their octave days, which are not among those excepted: "Ad Horas minores et Completorium Antiphonæ cum Psalmis semper
    // de Feria currenti" (§ XII.6, p. [23], pdf 42; p. 1407, pdf 1483, 6 July; Ordo 1944, 11 Aug. and 7 Nov., octave days: "Compl. fer."); nor S. Joseph Calasanctius (27 Aug.) and BB.
    // Joseph and Melchior (27 July), whose names matched; 22 Dec 2026
    if (nine && cel.cls !== 'OCTD' && (/Joannis Bapt|(^|[^B])S\. Joseph( |,|$)/.test(cel.title) || APOST.test(cel.title)) && !/Calasan|Cupert/.test(cel.title)) return 'dom';
    if (/^(Jan5a|Pasc6s)$/.test(cel.key || '') || (fromEaster(d) === 47 && /^FER/.test(cel.cls))) return 'dom';
    // within octaves (and feasts kept in them): the octaves of Christmas, the Epiphany and Corpus Christi ("integræ Octavæ
    // Domini", § XII.3) and the solemn octaves of Our Lady (her Compline, C49 pp. 74-80) take the psalms of Sunday; the octaves
    // of the Ascension, the Sacred Heart and the other Saints those of the feria (Ordo O.P. 1944: 7-12 Jan., 27-30 Dec. "Compl.
    // oct. (Ps. Dom.)"; 12-14 Dec., 18 Aug. "Compl. B.M.V. (Ps. Dom.)"; 19 and 23 May, 20-21 Jun., 3 Jul. "Compl. fer.")
    var oc = cel.octOf || cel.inOctOf || '';
    if (/^(Dec25|Epi|CorpusChristi)/.test(oc) || (cel.solOctTitle && isBVM(cel.solOctTitle))) return 'dom';
    // Brev. S.O.P. 1924, p. 271 (pdf 349), at Christmas: "Prædictæ Antiphonæ et Psalmi dicantur quotidie in Completorio usque ad
    // Vigiliam Epiphaniæ"; so on the octave day of the Innocents, p. 344 (pdf 422): "AD COMPLETORIUM Super Psalmos Dominicæ Ant.
    // Natus est nobis" (25 Dec. - 4 Jan.)
    if ((d.getMonth() === 11 && d.getDate() >= 25) || (d.getMonth() === 0 && d.getDate() <= 4)) return 'dom';
    return 'feria';
  }

  // Te lucis (C49 pp. 9-18): the tune by rank; the seasons and feasts with a tune of their own are js/office.js teLucisTune's
  function teLucis(cel, d) {
    if (cel.cls === 'TD1') return 'i';                                                    // ¶ I, p. 13
    if (cel.inSolOct && !/^(TD1)$/.test(cel.cls)) return cel.cls === 'OCTD' ? 'td' : 'd'; // pp. 17-18: within a solemn octave
    if (cel.cls === 'TD2' || (cel.cls === 'TD' && APOST.test(cel.title) && !/^Dedicatio/.test(cel.title))) return 'tdii';  // ¶ II, p. 14 (the Dedication of the Apostles' basilicas is no feast of the Apostles)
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
    // the Vigil of Pentecost: "Dicitur Canticum Te Deum" (Proper of the Time, Sabbato in Vigilia Pentecostes, after the third
    // lesson, p. 677, pdf 755; Ordo 1944, 27 May: "Dic. Te Deum"); Joseph 16 Dec 2026 (audit Q5)
    if (cel.key === 'Pasc6s') return true;
    // the Vigil of the Epiphany: "Dicatur Canticum Te Deum laudámus" (Proper of the Time, p. 346, pdf 424); it "gaudet omnibus
    // privilegiis Dominicæ" (p. 345, pdf 423); lead's ruling 16 Dec 2026
    if (cel.key === 'Jan5a') return true;
    if (/^(FER|FERM|FERP|VIG|3L|DEF)$/.test(cel.cls)) return false;
    if (/^(SUN|SUN1|SUN2)$/.test(cel.cls)) return !(t.season === 'adv' || sept);
    if (/^(S|SD|BVM)$/.test(cel.cls)) return !sept;
    if (cel.cls === 'INOCT' && cel.grade === 'simplex') return !sept;
    // the Holy Innocents on a weekday: "Non dicatur Canticum Te Deum, sed repetatur ix. Responsorium Centum quadraginta quátuor
    // míllia, usque ad Versum Hi empti sunt, nisi Dominica fuerit" (Proper of the Time, 28 Dec., p. 293, pdf 371; Ordo 1944,
    // 28 Dec.: "Omitt. Te Deum et repet. ult. R."); not the octave day (4 Jan.); audit Q4 settled 16 Dec 2026
    if (cel.key === 'S1228' && cel.cls !== 'OCTD' && !cel.sunday) return false;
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
    var v = vespers(d, cel, n.cel, b.m, n.m, lauds);
    delete v.ctx; delete v.nxt;
    var vcel = v.of === 'next' ? n.cel : cel, md = mmdd(d), xmas = (md >= '1224' && md <= '1231') || md === '0101';
    // the other commemorations of Vespers: those of the Office whose Vespers these are (II Vespers: today's; I Vespers: tomorrow's)
    var vm = (v.of === 'next' ? laudsMemoriae(addDays(d, 1), n.m, n.o, n.cel) : lauds).filter(function (x) { return !x.laudsOnly && x.order !== 17; });
    // a feria has no I Vespers: on a Sunday evening that gives the I Vespers of a feast, the Advent (or Lent) Memoria is that of
    // the Sunday, made as the Memoria of the preceding Office, and the following feria is not commemorated a second time (Brev.
    // 1924 p. 1002, pdf 1076: "Memoria de Adventu in Vesperis fiat per unam ex sequentibus Antiphonis"; § XXXII.4, p. [41]: the
    // feria is commemorated on its own day); 20 Dec 2026 gave the Sunday and the feria, both "O Clavis" and "Excita"; advent
    // helper 16 Dec 2026
    if (v.of === 'next' && d.getDay() === 0) vm = vm.filter(function (x) { return x.kind !== 'feria'; });
    // in Lent the feria ends before the Vespers of Saturday: on a Saturday whose feast keeps its II Vespers, the Memoria is that of the
    // following Sunday, not of the feria as well (Brev. 1924 p. 459, pdf 537, Ash Wednesday: "Ordo hujus Feriæ servetur usque ad
    // Vesperas proximi Sabbati exclusive"; the Vespers printed after each Saturday are those of the Sunday); 13 Feb 2027 gave both
    if (v.of === 'cur' && d.getDay() === 6 && /^(quad|pass)$/.test(b.o.t.season)) vm = vm.filter(function (x) { return x.kind !== 'feria'; });
    // the Memoriae of three lessons (§ XXIX.6, p. [37]: "in I Vesperis et Laudibus"), of the feasts "solius Memoriae" (§ XIV.1,
    // p. [24]: "in primis Vesperis et in Laudibus") and of the octave days "solius Memoriae" (§ XXIII.1, p. [28]: they end "per
    // Memoriam in Laudibus diei Octavae") are not made in the II Vespers (Ordo 1944, 14 Jan.: St Felix at Lauds, not at the
    // Vespers; 28 Jan.: St Agnes "secundo" likewise); not within the octave of Christmas, whose Vespers keep the days within the
    // octaves of St Stephen, St John and the Innocents (§ XXXI.11; § XXIV.1; Ordo 1944, 29 Dec.); audit 16 Dec 2026
    if (v.of === 'cur' && !xmas) vm = vm.filter(function (x) { return !(x.order >= 14 && x.order <= 17); });
    // the I Vespers keep the Memoria of today's Offices impeded by the Office of the day, "etiam a nobiliori impedito" (§ XXXII.1 a,
    // 2 a, p. [40]-[41]; Tabella II, p. [50], "3. Totum de sequenti, Memoria de praecedenti"; Ordo 1944, 23 Apr.: "Vesp. seq., m.
    // Dom. et S. Adalberti ttm."): the Sunday, the privileged octave, the octave days and feasts of nine lessons; before a Totum
    // Duplex I classis only the Sunday and the privileged octave, before a Totum Duplex II classis not the Semiduplex, Simplex,
    // simple octave day nor a day within a non-privileged octave; the feria is the following Office's own (§ XXXII.4); audit 16 Dec 2026
    if (v.of === 'next' && !xmas) {
      var nc = n.cel.cls, add = [];
      lauds.forEach(function (x) {
        if (x.laudsOnly || !(x.order >= 1 && x.order <= 10) || x.kind === 'feria' || x.kind === 'vigil') return;
        if (x.kind === 'sunday' && noSunday(n.cel, addDays(d, 1))) return;
        if (nc === 'TD1' && !(x.order === 1 || x.order === 2)) return;
        if (nc === 'TD2' && (x.order === 6 || x.order === 7 || x.order === 8 || x.order === 9 || x.order === 10)) return;
        if (x.title && (x.title === n.cel.title || x.title === n.cel.solOctTitle)) return;
        if (x.kind === 'octave' && n.cel.octOf && x.key === n.cel.octOf) return;
        add.push({kind: x.kind, key: x.key, title: x.title, rank: x.rank, grade: x.grade, order: x.order, fromPrev: true});
      });
      // in parity, the Office of the following day before that of the preceding (§ XXXIII.x2, p. [43])
      vm = vm.concat(add.filter(function (x) { return !vm.some(function (y) { return y.title === x.title; }); })).sort(function (a, b) { return a.order - b.order || (a.fromPrev ? 1 : 0) - (b.fromPrev ? 1 : 0); });
    }
    v.memoriae = v.memoriae.concat(vm.filter(function (x) { return !v.memoriae.some(function (y) { return y.title === x.title; }); }));
    // (a feria whose own Office was said that day is the concomitant Office too: "in Vesperis semper fit prima Memoria de Officio concomitanti, cujusvis ritus et dignitatis",
    // § XXXIII.2, p. [43], pdf 63, page image 22 Dec 2026: Ash Wednesday 2027, before S. Scholastica impeded)
    if (v.of === 'next' && /^FER/.test(cel.cls)) v.memoriae = v.memoriae.filter(function (x) { return x.kind === 'feria'; }).concat(v.memoriae.filter(function (x) { return x.kind !== 'feria'; }));
    // the II Vespers keep the Memoria of tomorrow's Offices impeded by tomorrow's Office (§ XXXII.1 c, 2 c, p. [40]-[41]: "De sequenti
    // Officio, etiam a nobiliore impedito, semper facienda est Memoria"; Tabella II "4. Totum de praecedenti, Memoria de
    // sequenti"; Ordo 1944, 18 Nov.: "Vesp. m. Dom. ... et S. Elisabeth Vid. (Dupl. imped.)", 13 Jan.: "Vesp. m. seq. et S.
    // Felicis", 26 May: "m. S. Bedae (Dupl. imped.)"): not a day within a non-privileged octave nor three lessons after a Totum
    // Duplex I or II classis, which also omit the Memoriae (§ XV.4-5); three lessons and Our Lady's Saturday only after a
    // Semiduplex, Simplex or simple octave day (§ XV.3, Notanda 12, p. [52]); audit 16 Dec 2026
    if (v.of === 'cur' && !xmas && !(cel.cls === 'FERP' && /^Quad6[hfs]$/.test(cel.key || ''))) {
      // (after a feria too: in Holy Week "commemorantur in utrisque Vesperis et Laudibus", § XXIX.5, p. [36]; Ordo 1944, 3-4 Apr.;
      // three lessons impeded by a feria "fiet Memoria in Vesperis et in Laudibus", § XV.4)
      var nl = laudsMemoriae(addDays(d, 1), n.m, n.o, n.cel), low = /^(S|SD|FER|FERM|FERP|VIG)$/.test(cel.cls) || (cel.cls === 'OCTD' && cel.grade === 'simplex'), addn = [];
      nl.forEach(function (x) {
        if (x.laudsOnly || x.order === 17 || x.order === 11 || x.order >= 18 || x.kind === 'feria' || x.kind === 'vigil') return;
        if (x.kind === 'sunday' || x.order === 1) return;                       // the Sunday: by the concurrence above
        if (/^(TD1|TD2)$/.test(cel.cls) && (x.order === 9 || x.order === 10 || x.order >= 13)) return;
        if ((x.order === 14 || x.order === 12) && !low) return;
        if (x.kind === 'octave' && sameOctave(cel, {cls: 'INOCT', octOf: x.key, key: x.key})) return;
        if (x.title && (x.title === cel.title || x.title === cel.solOctTitle)) return;
        addn.push({kind: x.kind, key: x.key, title: x.title, rank: x.rank, grade: x.grade, order: x.order, ofNext: true});
      });
      v.memoriae = v.memoriae.concat(addn.filter(function (x) { return !v.memoriae.some(function (y) { return y.title === x.title; }); }));
      // the concomitant Office first (§ XXXIII.2), then by § XXXIII.1, the following day's before the preceding's (§ XXXIII.x2)
      var head = v.memoriae.filter(function (x) { return x.kind === 'sequentis' || x.kind === 'praecedentis'; }), rest = v.memoriae.filter(function (x) { return head.indexOf(x) < 0; });
      v.memoriae = head.concat(rest.sort(function (a, b) { return (a.order || 99) - (b.order || 99) || (b.ofNext ? 1 : 0) - (a.ofNext ? 1 : 0); }));
    }
    // Our Lady's impeded Saturday Office: her Memoria "in Vesperis et Laudibus" (§ XXXII.8, p. [42]) at the Friday Vespers too,
    // unless the Friday is a Duplex or above (Notanda 12, p. [52]); made above when the Vespers are of the day or of the following
    // Office; here when neither has them and they are of the feria (a Friday of three lessons); Joseph 16 Dec 2026 (audit Q3)
    if (v.of === 'none' && !/^(TD1|TD2|TD|D)$/.test(cel.cls)) {
      laudsMemoriae(addDays(d, 1), n.m, n.o, n.cel).forEach(function (x) {
        if (x.kind === 'bvm' && !v.memoriae.some(function (y) { return y.kind === 'bvm'; })) v.memoriae.push({kind: x.kind, key: x.key, title: x.title, rank: x.rank, grade: x.grade, order: x.order, ofNext: true});
      });
    }
    // Easter week: at Vespers the Memoria of the Cross daily (§ XXXII.10, p. [43]: "quotidie per hebdomadam Paschae ad Vesperas") and
    // of Our Lady on Easter and the two days after (§ XXXII.9, p. [42]); Ordo 1944, 9-10 Apr.: "In Vesp. m. Cruc. et B.M.V."; the
    // Saturday's Vespers are those of Low Sunday (Ordo 1944, 15 Apr., no Memoria); audit 16 Dec 2026
    var fE = fromEaster(d);
    if (fE >= 0 && fE <= 5 && v.of === 'cur') {
      if (!v.memoriae.some(function (x) { return x.kind === 'cross'; })) v.memoriae.push({kind: 'cross', title: 'De Cruce', order: 18});
      if (fE <= 2) v.memoriae.push({kind: 'bvmPasch', title: 'De B. Maria V.', order: 19});
    }
    // the same Person (§ XXXI.12, p. [40]): SS. Peter and Paul and the Commemoration of St Paul (Ordo 1944, 29 Jun.: "Vesp. nulla
    // mem."); audit 16 Dec 2026
    if (/Petri et Pauli/.test(cel.title || '') && /Commemoratio S\. Pauli/.test(n.cel.title || '')) v.memoriae = v.memoriae.filter(function (x) { return !/Pauli/.test(x.title || ''); });
    // Holy Wednesday: the feasts falling then are commemorated "solum in primis Vesperis et Laudibus" (§ XVI.2, p. [26]; § XXIX.5,
    // p. [36]: "usque ad Vesperas Feriae IV immediate sequentis exclusive"); audit 16 Dec 2026
    if (cel.key === 'Quad6w' && v.of === 'cur') v.memoriae = v.memoriae.filter(function (x) { return x.kind === 'sequentis' || x.kind === 'feria'; });
    // the I Vespers of the Circumcision: "non fit Memoria Dominicae, neque Festi Totius Duplicis communis et infra" (§ XXXII.2 a,
    // p. [41]), "non admittit Memoriam Officii praecedentis, quod non fuerit II classis" (§ XXIX.10, p. [37]; Notanda 9, p. [52]);
    // audit 16 Dec 2026 (St Silvester and the octaves of three lessons were commemorated)
    if (v.of === 'next' && n.cel.key === 'Jan1') v.memoriae = v.memoriae.filter(function (x) { return /^(TD1|TD2)$/.test(x.cls || '') && x.kind === 'praecedentis'; });
    // no Memoria of the Sunday in the Vespers of Christmas and three days, the Circumcision, the Holy Name, the Epiphany, the Holy
    // Family (Notanda 9, p. [52]: "nec etiam de Dominica concurrenti")
    if (noSunday(vcel, v.of === 'next' ? addDays(d, 1) : d)) v.memoriae = v.memoriae.filter(function (x) { return !(x.kind === 'sunday' || /^SUN/.test(x.cls || '')); });
    // one octave has one Memoria at an Hour: before the octave day its I Vespers ("In primis Vesperis Octavae diei ... Antiphona ad
    // Magnificat ... ex primis Vesperis Festi", § XXV.2, p. [29]; p. 1763, pdf 1839), not also a day within it; 17 Dec 2026
    v.memoriae = v.memoriae.filter(function (x) { return !(x.kind === 'octave' && v.memoriae.some(function (y) { return (y.kind === 'sequentis' || y.kind === 'octday') && y !== x && y.key === x.key; })); });
    // Our Lady on Sundays: "in omnibus Dominicis per totum annum, quando de Dominica agitur, fiat Memoria de B. Maria V. in ij Vesperis ut in Psalterio pag. 45
    // notatum est; exceptis Dominicis infra Octavas ejusdem B. Virginis ..., et exceptis Dominicis, in quibus facta fuerit Memoria Totius Duplicis, Duplicis vel diei
    // Oct. Solemnis" (p. 398, pdf 476, read on the page image 22 Dec 2026; p. 45, pdf 123): not at the Vespers of the Saturday (Ordo 1944, 19 and 26 Feb., 2
    // Sept., 16 Dec.: none), nor when such an Office, going before, following or impeded, has its Memoria at those II Vespers (Ordo 1944, 25 June: "m. seq. et S. Joan.
    // Bapt. ttm.")
    if (v.of === 'next' || v.memoriae.some(function (x) { return /^(TD1|TD2|TD|D)$/.test(x.cls || '') || (x.cls === 'OCTD' && /solemn/.test(gradeOf({key: x.key, title: x.title, rank: x.rank}))) || x.order === 3 || x.order === 4 || x.order === 5; }))
      v.memoriae = v.memoriae.filter(function (x) { return x.kind !== 'bvmSun'; });
    var pr = preces(d, cel, lauds, v.of);
    // no preces at None on the eve of a feast of nine lessons, save in Lent: "in Vigilia cujuslibet Festi novem Lectionum, nisi in
    // Quadragesima" (§ XLII.3, p. [47]; § XLI.1), the eve being the day whose Vespers are the feast's I Vespers (Ordo 1944, 5 and 19
    // Dec.: "Preces et Prostr. usque ad Nonam exclus." before St Nicholas and St Dominic of Silos); audit 16 Dec 2026
    if (pr.nona && !cel.quad && v.of === 'next' && (/^(TD1|TD2|TD|D|SD|S|SUN|SUN1|SUN2)$/.test(n.cel.cls) || (n.cel.cls === 'OCTD' && n.cel.grade !== 'trium'))) pr.nona = false;
    // Compline follows the Vespers' Office (DIFF above)
    var cp = preces(v.of === 'next' ? addDays(d, 1) : d, vcel, v.of === 'next' ? laudsMemoriae(addDays(d, 1), n.m, n.o, n.cel) : lauds, 'cur');
    pr.completorium = d.getDay() !== 6 && cp.prima && !(v.of !== 'next' && cel.key === 'Quad6w') && !(v.of === 'next' && /^(SUN|SUN1|SUN2)$/.test(n.cel.cls));
    var res = {
      date: iso(d), title: cel.title, rank: cel.rank, cls: cel.cls, key: cel.key, kind: cel.kind, grade: cel.grade || '', lessons: cel.lessons,
      octaveOf: cel.octOf, inSolemnOctave: !!cel.inSolOct, transferredFrom: b.m.office.transferredFrom || null,
      laudes: {memoriae: lauds},
      vesperae: v,
      preces: pr,
      // the Compline after the I Vespers of a Sunday is Saturday's (Ordo 1944, 9 Dec., 19 Aug.: "Compl. Sabb.")
      completorium: {psalms: v.of === 'next' && /^SUN/.test(n.cel.cls) && fromEaster(d) !== 6 ? 'feria' : complinePsalms(v.of === 'next' ? addDays(d, 1) : d, vcel), teLucis: teLucis(vcel, d), of: v.of === 'next' ? 'next' : 'cur'},
      teLucis: teLucis(cel, d),
      teDeum: teDeum(cel, b.o.t),
      // § XXXIX.1 (p. [46]): the Athanasian Creed at Prime on Trinity Sunday and on the Sundays after the Epiphany and after
      // Trinity when their Office is said; not when a Totum Duplex communis, Duplex or solemn octave is commemorated
      // (with MUTANDA_ON: "§ XXXIX - n. 1, linea 2, legatur: et in Dominicis post Octavas Epiphaniæ et Trinitatis; et in fine diei Octavæ Solemnis pro Octavæ
      // Solemnis", pdf 2129: only the octave day, not a day within a solemn octave, 22 Dec 2026)
      // ("vel Octavae solemnis": a day within a solemn octave too, and the solemnissimae, § XXVII p. [31]; audit 16 Dec 2026)
      athanasian: (fromEaster(d) === 56) || (cel.cls === 'SUN' && /^(Epi[2-6]r?|Pent([2-9]|1\d|2[0-4])|Epi[3-6]r)$/.test(b.o.t.key || '') &&
                  !lauds.some(function (x) { return x.order === 3 || x.order === 4 || x.order === 5 || (x.order === 9 && !MUTANDA_ON) || (x.order === 2 && /solemn/.test(x.grade || gradeOf({key: x.key, title: x.title}))); })),
      resumedSunday: resumed(d),
      season: b.o.t.season
    };
    return res;
  }
  return {day: day, missal: R, _celebration: function (d) { return base(d).cel; }};
});
