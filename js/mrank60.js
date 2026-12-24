/* Missal ranking engine for the 1960 calendar of the Order: which Mass is said on a date, with which Memoriae.
 *
 * Joseph's rulings (29 Nov 2026): the Kalendarium of 1960 with the Ordo for all it says (data/kalendar60.js, read from the
 * yearly Ordos C11, C18-C27); other years computed by the same rules; the Gloria, Creed, Preface, colour and the number
 * of prayers by the Dominican rubrics of 1960; Holy Week in the 1939 rite, with a note.
 *
 * The rules are the Rubricae generales Breviarii et Missalis O.P. printed in the Missale O.P. 1965 (M65), pp. viii-xxiii
 * (tools/cal60/m65_rubricae_ocr.txt). They are cited as "R. n" with the O.P. number (the Roman Codex number follows it in
 * the book). The table of precedence is R. 84.
 *
 * Usage: OPMissalRank60(KAL60, masses, {province}).day(date) -> the shape of OPMissalRank(...).day(date) (js/mrank.js):
 *   {date, temporal, office, masses, win, commems, notes, twoMasses, resumed, ordo}
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory;
  else root.OPMissalRank60 = factory;
})(typeof window !== 'undefined' ? window : this, function factorySelf(K60, MASSES, OPTS) {
  'use strict';
  MASSES = MASSES || {}; OPTS = OPTS || {};
  var DAYS = (K60 && K60.days) || {}, ORDO = (K60 && K60.ordo) || {};
  // the province: '' (the whole Order), one of the four of the United States ('US-SN' Holy Name, 'US-SI' St Joseph, 'US-SA' St
  // Albert the Great, 'US-SM' St Martin de Porres), which keep the calendar of the United States (the Ordo's "S.F.A.S.", the
  // bracketed feasts) with their own feasts and dioceses, or the number of a province of the Ordo's Elencus Beatorum
  var PROV = OPTS.province === 'SFAS' ? 'US-SN' : (OPTS.province || '');
  var US = /^US-/.test(PROV), USP = US && K60.usprov ? K60.usprov[PROV.slice(3)] || {} : {};
  // the diocese's and the province's own days, and those of the house chosen ("[In conventu ...]": its Title, Dedication, patrons)
  var DIOC = ((USP.dioceses || {})[OPTS.diocese] || []).concat(USP.ubique || []).filter(function (r) { return !r[4].conv || r[4].conv === OPTS.convent; });
  function placeLabel(t) {
    return /DEDICATIO/i.test(t) ? 'Dedication of the church' : /CO-TIT/i.test(t) ? 'Co-title of the church' : /TIT\.? ECCL/i.test(t) ? 'Title of the church'
      : /CO-PATRON/i.test(t) && /CANAD|CONF|HELVET/i.test(t) ? 'Co-patron of the country' : /PATR\.? (CANAD|AMERIC)|PATRON\.? (CANAD|AMERIC)/i.test(t) ? 'Patron of the ' + (/AMERIC/i.test(t) ? 'Americas' : 'country')
      : /CO-PATRON/i.test(t) ? 'Co-patron of the diocese' : /Second/i.test(t) ? 'Secondary patron' : /PATRON\.? (ARCHI)?DI/i.test(t) ? 'Patron of the ' + (/ARCHI/i.test(t) ? 'archdiocese' : 'diocese')
      : /PATRON/i.test(t) ? 'Patron' : '';
  }
  // the points where the Ordos disagree with each other or with the rubrics, with no clear answer (Joseph, 29 Nov. 2026: "give
  // the user the option to switch between them"): the default first
  var DISPUTES = {
    source: {label: 'This year\'s Ordo or the rubrics', options: [['ordo', 'As the Ordo prints'], ['rubrics', 'As the rubrics give (M65)']]},
    purif: {label: 'The Purification on a Sunday', options: [['2020', 'The feast, with a Memoria of the Sunday (Ordo 2020)'], ['2025', 'The Sunday, with a Memoria of the feast (Ordo 2025)']]},
    vigsun: {label: 'A vigil on a Sunday', options: [['ordo', 'Commemorated (Ordos 2024, 2026)'], ['rubric', 'Omitted (R. 33)']]},
    ember: {label: 'Memoriae on Ember days', options: [['ordo', 'None (the Ordos)'], ['rubric', 'One ordinary Memoria (R. 103 c)']]}
  };
  var PRACT = {source: 'ordo', purif: '2020', vigsun: 'ordo', ember: 'ordo'};
  for (var pk in (OPTS.practice || {})) if (DISPUTES[pk] && OPTS.practice[pk]) PRACT[pk] = OPTS.practice[pk];            // '' (the Order), 'SFAS' (Province of the Holy Name, USA) or a number (R. 41 d)
  function addDays(d, n) { var r = new Date(d.getFullYear(), d.getMonth(), d.getDate()); r.setDate(r.getDate() + n); return r; }
  function diffDays(a, b) { return Math.round((Date.UTC(a.getFullYear(), a.getMonth(), a.getDate()) - Date.UTC(b.getFullYear(), b.getMonth(), b.getDate())) / 864e5); }
  function iso(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function mmdd(d) { return String(d.getMonth() + 1).padStart(2, '0') + String(d.getDate()).padStart(2, '0'); }
  function easter(y) {
    var a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25),
        g = Math.floor((b - f + 1) / 3), h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4,
        l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451),
        month = Math.floor((h + l - 7 * m + 114) / 31), day = ((h + l - 7 * m + 114) % 31) + 1;
    return new Date(y, month - 1, day);
  }
  // R. 20: the First Sunday of Advent is the Sunday on 30 November or nearest to it
  function adv1(y) { var n = new Date(y, 10, 30), w = n.getDay(); return addDays(n, w <= 3 ? -w : 7 - w); }
  var WD = ['', 'm', 't', 'w', 'h', 'f', 's'];
  function has(k) { return !!(k && MASSES[k]); }
  var PASCH_COMMON = {C7s: ['C15s', '8*'], C11s: ['C15s', '8*'], C21s: ['C28s', '15*'], C25s: ['C28s', '15*'], C18s: null};

  // names compared by their words (the Ordos spell the same saint in several ways)
  var STOPW = {}; ('in et de memoria sancti sanctae ss s b bb virg virginis mariae beatae ep e c d m mm v vv p op o abb conf martyrum ' +
    'martyris sociorum soc sfas cl classis pro ord iii ii iv i ap apostoli apostolorum ev evangelistae vid presb doct').split(' ').forEach(function (w) { STOPW[w] = 1; });
  function words(s) {
    s = String(s || '').replace(/\(.*?\)|\[|\]|\bin SFAS\b/g, ' ').replace(/æ/g, 'ae').replace(/Æ/g, 'AE').replace(/œ/g, 'oe').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
    return (s.match(/[a-z]{3,}/g) || []).filter(function (w) { return !STOPW[w]; }).map(function (w) { return w.slice(0, 5); });
  }
  function sameName(a, b) {
    var A = words(a), B = words(b); if (!A.length || !B.length) return false;
    var n = A.filter(function (w) { return B.indexOf(w) >= 0; }).length;
    return n >= Math.min(2, A.length, B.length);
  }

  // ------------------------------------------------------------------ R. 84, Tabella dierum liturgicorum (lower wins)
  var P = {
    nat: 1, triduum: 2, lordI: 3, bvmI: 4, natVig: 5, sundayI: 6, feriaI: 7, allSouls: 8, pentVig: 9, octI: 10,
    feastI: 11, feastIprop: 12, lordII: 14, sundayII: 15, feastII: 16, natOct: 17, feriaII: 18, feastIIprop: 19,
    vigII: 21, annivFr: 21.5, feriaLent: 22, feastIIIprop: 23, feastIII: 24, feriaAdv: 25, vigIII: 26, bvmSat: 27, feriaIV: 28
  };
  var CLS = {I: 1, II: 2, III: 3, IV: 4};

  // ------------------------------------------------------------------ the Proper of the Time
  function temporal(d) {
    var y = d.getFullYear(), dow = d.getDay(), E = easter(y), f = diffDays(d, E), md = mmdd(d);
    var a1 = adv1(y), nat = new Date(y, 11, 25), sept = addDays(E, -63), ash = addDays(E, -46);
    var t = {dow: dow, fromE: f, key: null, keys: [], title: '', cls: 'IV', prec: P.feriaIV, kind: 'feria', season: 'pa',
             priv: false, massOnly: false, label: ''};
    var set = function (key, title, cls, prec, kind, priv) { t.key = key; t.keys = [key]; t.title = title; t.cls = cls; t.prec = prec; t.kind = kind || t.kind; t.priv = !!priv; };
    if (d >= a1 && d < nat) {
      t.season = 'adv';
      var w = Math.floor(diffDays(d, a1) / 7) + 1, n = d.getDate();
      if (dow === 0) set('Adv' + w, 'Dominica ' + ['I', 'II', 'III', 'IV'][w - 1] + ' Adventus', 'I', P.sundayI, 'sunday', true);   // R. 11 a
      else if (md === '1224') set('Dec24', 'Vigilia Nativitatis Domini', 'I', P.natVig, 'vigil', true);                          // R. 30 a
      else {
        var key = 'Adv' + w; if (w === 3 && dow === 3) key = 'Adv3w'; if (w === 3 && dow === 5) key = 'Adv3f'; if (w === 3 && dow === 6) key = 'Adv3s';
        var ember = w === 3 && (dow === 3 || dow === 5 || dow === 6);
        // R. 24-25: the ferias of 17-23 December and the Ember days are of the II class, the rest of the III class; all are
        // commemorated when impeded, and their Memoria is privileged (R. 102 e)
        if (ember || (d.getMonth() === 11 && n >= 17)) set(key, ember ? ['', '', '', 'Feria IV', '', 'Feria VI', 'Sabbatum'][dow] + ' Quatuor Temporum Adventus' : 'Feria Adventus', 'II', P.feriaII, 'feria', true);
        else set(key, 'Feria Adventus', 'III', P.feriaAdv, 'feria', true);
        t.ember = ember;
      }
      return t;
    }
    if (md === '1225') { t.season = 'nat'; set('Dec25_3', 'Nativitas Domini', 'I', P.nat, 'feast'); t.keys = ['Dec25_3', 'Dec25_1', 'Dec25_2']; return t; }
    if (md > '1225') {
      // R. 60-62: the days within the octave of Christmas are of the II class; the Sunday within it is kept with a Memoria of
      // the feast (II class: SS. Stephen, John, the Innocents), unless the feast is of the I class
      t.season = 'nat';
      if (dow === 0) set('Nat1', 'Dominica infra octavam Nativitatis', 'II', P.sundayII, 'sunday', true);
      else set('Dec25_3', 'Dies infra octavam Nativitatis', 'II', P.natOct, 'octave', true);
      return t;
    }
    if (md === '0101') { t.season = 'nat'; set('Jan1', 'Octava Nativitatis Domini', 'I', P.natVig, 'feast'); return t; }   // R. 60, 84 n. 5
    if (md >= '0102' && md <= '0105') {
      // R. 17 a: the Holy Name on the Sunday from 2 to 5 January, else on 2 January (a feast of the Lord, II class: n. 84, 14)
      var sunIn = [2, 3, 4, 5].some(function (dd) { return new Date(y, 0, dd).getDay() === 0; });
      t.season = 'nat';
      if (dow === 0 || (md === '0102' && !sunIn)) {
        // in the Province of the Holy Name its title, of the I class (Ordo: "in Prov. Ss. Nominis I cl."; R. 84 n. 12)
        if (PROV === 'US-SN') set('Nat2', 'Ss.mi Nominis Iesu (title of the Province)', 'I', P.feastIprop, 'feast');
        else set('Nat2', 'Ss.mi Nominis Iesu', 'II', P.lordII, 'feast');
        t.holyName = true; return t;
      }
      // the ferias take the Mass of the octave day (Ordo: "Feria, cl. IV (Missa diei in Octava Nativitatis)")
      set('Jan1', 'Feria', 'IV', P.feriaIV, 'feria'); t.label = 'Missa diei in Octava Nativitatis'; return t;
    }
    if (md === '0106') { t.season = 'epi'; set('Epi', 'Epiphania Domini', 'I', P.lordI, 'feast'); return t; }   // R. 84 n. 3
    var epi = new Date(y, 0, 6), sun1 = addDays(epi, 7 - epi.getDay());          // the Sunday after the Epiphany
    if (md >= '0107' && md <= '0113') {
      t.season = 'epi';
      // R. 17 b: the Holy Family on the first Sunday after the Epiphany (feast of the Lord, II class)
      if (dow === 0) { set('Epi1', 'S. Familiae Iesu, Mariae, Ioseph', 'II', P.lordII, 'feast'); t.holyFamily = true; return t; }
      // 13 January: the Commemoration of the Baptism (Kalendarium; Ordo "II cl."); a feast of the Lord
      if (md === '0113') { set('S0113', 'Commemoratio Baptismatis D. N. I. C.', 'II', P.lordII, 'feast'); return t; }
      // the ferias: the Mass of the Epiphany before the Sunday, of the Sunday after (Ordo: "Missa Epiphaniae", "Missa de
      // Dominica I post Epiphaniam")
      if (d < sun1) { set('Epi', 'Feria', 'IV', P.feriaIV, 'feria'); t.label = 'Missa Epiphaniae'; }
      else { set('EpiDom1', 'Feria', 'IV', P.feriaIV, 'feria'); t.label = 'Missa de Dominica I post Epiphaniam'; }
      return t;
    }
    if (d < sept) {
      t.season = 'epi';
      var wk = Math.floor(diffDays(d, sun1) / 7) + 1;      // Sunday II after the Epiphany = the second Sunday from sun1
      var sk = wk <= 1 ? 'EpiDom1' : 'Epi' + Math.min(wk, 6);
      if (dow === 0) set(sk, 'Dominica ' + ['', 'I', 'II', 'III', 'IV', 'V', 'VI'][Math.min(wk, 6)] + ' post Epiphaniam', 'II', P.sundayII, 'sunday', true);
      else { set(sk, 'Feria', 'IV', P.feriaIV, 'feria'); t.label = 'Missa dominicae praecedentis'; }
      return t;
    }
    if (d < ash) {
      t.season = 'sept';
      var sx = ['7a', '6a', '5a'][Math.floor(diffDays(d, sept) / 7)];
      if (dow === 0) set(sx, {'7a': 'Dominica in Septuagesima', '6a': 'Dominica in Sexagesima', '5a': 'Dominica in Quinquagesima'}[sx], 'II', P.sundayII, 'sunday', true);
      else { set(sx, 'Feria', 'IV', P.feriaIV, 'feria'); t.label = 'Missa dominicae praecedentis'; }
      return t;
    }
    if (f < 0) {
      t.season = f < -14 ? 'quad' : 'pass';
      if (f === -46) { set('5aw', 'Feria IV Cinerum', 'I', P.feriaI, 'feria', true); return t; }   // R. 23 a
      if (f < -42) { set('5a' + WD[dow], 'Feria post Cineres', 'III', P.feriaLent, 'feria', true); return t; }
      var q = Math.floor((f + 42) / 7) + 1, k = 'Quad' + q + WD[dow];
      if (q === 5 && dow === 5 && MASSES.Quad5fe) k = 'Quad5fe';
      if (dow === 0) { set('Quad' + q, q === 6 ? 'Dominica II Passionis seu in Palmis' : q === 5 ? 'Dominica I Passionis' : 'Dominica ' + ['I', 'II', 'III', 'IV'][q - 1] + ' in Quadragesima', 'I', P.sundayI, 'sunday', true); return t; }
      if (q === 6) {
        if (dow >= 4) { set(k, ['', '', '', '', 'Feria V in Cena Domini', 'Feria VI in Passione et Morte Domini', 'Sabbatum sanctum'][dow], 'I', P.triduum, 'feria'); t.holyWeek = true; t.triduum = true; return t; }
        set(k, 'Feria ' + ['', 'II', 'III', 'IV'][dow] + ' Hebdomadae sanctae', 'I', P.feriaI, 'feria', true); t.holyWeek = true; return t;   // R. 23 b
      }
      // R. 24 b: the Lenten Ember days are of the II class; R. 25 a: the other ferias of Lent and Passiontide of the III class
      var emb = q === 1 && (dow === 3 || dow === 5 || dow === 6);
      set(k, emb ? ['', '', '', 'Feria IV', '', 'Feria VI', 'Sabbatum'][dow] + ' Quatuor Temporum Quadragesimae' : (q === 5 ? 'Feria Temporis Passionis' : 'Feria Quadragesimae'), emb ? 'II' : 'III', emb ? P.feriaII : P.feriaLent, 'feria', true);
      t.ember = emb; t.compassion = q === 5 && dow === 5;
      return t;
    }
    t.season = 'pasch';
    if (f === 0) { set('Pasc0', 'Dominica Resurrectionis', 'I', P.nat, 'feast'); return t; }
    if (f < 7) { set('Pasc0' + WD[dow], 'Dies infra octavam Paschatis', 'I', P.octI, 'octave', true); return t; }   // R. 59
    if (f === 7) { set('Pasc1', 'Dominica in albis', 'I', P.sundayI, 'sunday', true); return t; }
    if (f === 39) { set('Asc', 'Ascensio Domini', 'I', P.lordI, 'feast'); return t; }
    if (f === 38) { set('AscVig', 'Vigilia Ascensionis', 'II', P.vigII, 'vigil'); t.rogation = true; return t; }    // R. 31 a
    if (f === 48) { set('Pasc6s', 'Vigilia Pentecostes', 'I', P.pentVig, 'vigil', true); return t; }                // R. 30 b
    if (f > 7 && f < 49) {
      var pw = Math.floor(f / 7), pk = f > 39 ? 'Pasc6' : 'Pasc' + pw;
      if (dow === 0) set(pk, f > 39 ? 'Dominica post Ascensionem' : 'Dominica ' + ['', '', 'II', 'III', 'IV', 'V'][pw] + ' post Pascha', 'II', P.sundayII, 'sunday', true);
      else {
        // the ferias after the Ascension take its Mass (Ordo: "Feria paschalis, IV cl."; M65 Proprium)
        set(f > 39 ? 'Asc' : pk, 'Feria paschalis', 'IV', P.feriaIV, 'feria'); t.label = f > 39 ? 'Missa Ascensionis' : 'Missa dominicae praecedentis';
        if (pw === 2 && dow === 3 && MASSES.Pasc2w) t.keys.push('Pasc2w');
      }
      t.rogation = f === 36 || f === 37;           // R. 80: the Monday and Tuesday before the Ascension (Wednesday is its vigil)
      return t;
    }
    if (f === 49) { set('Pent0', 'Dominica Pentecostes', 'I', P.nat, 'feast'); return t; }
    if (f < 56) {
      // R. 59: the days within the octave of Pentecost are of the I class; the Ember days fall within it
      set('Pent0' + WD[dow], 'Dies infra octavam Pentecostes', 'I', P.octI, 'octave', true);
      t.ember = dow === 3 || dow === 5 || dow === 6;
      return t;
    }
    t.season = 'pa';
    if (f === 56) { set('Pent1', 'Ss.mae Trinitatis', 'I', P.lordI, 'feast'); return t; }          // R. 17 c
    if (f === 60) { set('CorpusChristi', 'Ss.mi Corporis Christi', 'I', P.lordI, 'feast'); return t; }
    if (f === 68) { set('SCJ', 'Ss.mi Cordis Iesu', 'I', P.lordI, 'feast'); return t; }
    var n = Math.floor((f - 49) / 7), a1n = adv1(y);
    // R. 17 d: Christ the King on the last Sunday of October
    if (dow === 0 && d.getMonth() === 9 && d.getDate() > 24) { set('ChristusRex', 'D. N. Iesu Christi Regis', 'I', P.lordI, 'feast'); return t; }
    // the Sunday Masses after Pentecost (R. 18; R. 266: those of the Epiphany resumed between the XXIII and the XXIV)
    var dS = diffDays(a1n, d) + dow, skey;
    if (n === 1) skey = 'PentDom1';
    else if (dS <= 7) skey = 'Pent24';
    else if (n >= 24) skey = 'Epi' + Math.max(3, Math.min(6, 8 - Math.round(dS / 7))) + 'r';
    else skey = 'Pent' + Math.min(n, 23);
    if (dow === 0) set(skey, 'Dominica ' + (['', 'X', 'XX'][Math.floor(n / 10)] + ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX'][n % 10]) + ' post Pentecosten', 'II', P.sundayII, 'sunday', true);
    else { set(skey, 'Feria', 'IV', P.feriaIV, 'feria'); t.label = n === 1 ? 'Missa de Dominica I post Pentecosten' : 'Missa dominicae praecedentis'; }
    // R. 24 b: the September Ember days, II class, commemorated only in the Mass (R. 102 d); Wednesday, Friday and Saturday
    // after the third Sunday of September (Ordo 2026: 23, 25, 26 Sept.)
    var s1 = new Date(y, 8, 1); s1 = addDays(s1, (7 - s1.getDay()) % 7); var s3 = addDays(s1, 14), ed = diffDays(d, s3);
    if (ed === 3 || ed === 5 || ed === 6) {
      set({3: 'EmbWedSept', 5: 'EmbFriSept', 6: 'EmbSatSept'}[ed], ['', '', '', 'Feria IV', '', 'Feria VI', 'Sabbatum'][dow] + ' Quatuor Temporum Septembris', 'II', P.feriaII, 'feria', true);
      t.ember = true; t.massOnly = true;
    }
    return t;
  }

  // ------------------------------------------------------------------ the Proper of the Saints (Kalendarium of 1960)
  function inProvince(f) {
    if (f.notIn === 'SFAS' && US) return false;
    return !f.p || (f.p === 'SFAS' && US);
  }
  function sanctoral(d) {
    var md = mmdd(d), out = [];
    // R. 54 (repositio): in a leap year the feasts of 24-28 February are kept a day later (Ordo: "Locus bissextilis")
    var y = d.getFullYear(), leap = (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0;
    if (leap && d.getMonth() === 1) {
      if (d.getDate() === 24) md = 'bis'; else if (d.getDate() >= 25) md = '02' + String(d.getDate() - 1).padStart(2, '0');
    }
    (DAYS[md] || []).forEach(function (r) {
      var f = r[3] || {};
      if (!inProvince(f)) return;
      out.push(entry(r, md));
    });
    // the feasts of the diocese (R. 50: kept by the religious with the diocesan clergy): a patron raises the saint of the day
    DIOC.forEach(function (r) {
      if (r[0] !== md || r[4].proEp || r[4].mov) return;
      var e = entry([r[1], r[2], r[3], r[4]], md), same = out.filter(function (o) { return o.key && o.key === r[3]; })[0];
      e.diocesan = true;
      if (same) { same.diocesan = true; if (!same.patron) same.patron = placeLabel(r[1]); }
      if (same) { if ((CLS[e.cls] || 5) < (CLS[same.cls] || 5) || !same.cls) out[out.indexOf(same)] = Object.assign(e, {title: same.title, patron: placeLabel(r[1])}); }
      else { e.patron = placeLabel(r[1]); out.push(e); }
    });
    // the Blesseds of the selected province (Ordo, "Elencus Beatorum O.P. quorum festa alicubi celebrantur": "in provincia
    // sua exclusive celebrantur, sicut memoriae")
    if (typeof PROV === 'number' && K60.beati) K60.beati.forEach(function (b) {
      // b[3]: the Blessed's Mass in the Missal of 1939 (site key); b[4]: the Common the Ordo cites for one added later
      // (tools/cal60/build_js.py; R. 270 b, 272 b: the Mass of the Memoria on a day of the IV class)
      if (b[0] === md && b[2].indexOf(PROV) >= 0) out.push({title: b[1], cls: '', key: b[3] && has(b[3]) ? b[3] : null, common: b[4] || null, kind: 'memoria', prec: 99, f: {beatus: 1}});
    });
    return out;
  }
  function entry(r, md) {
    var f = r[3] || {}, cls = r[1], e = {title: r[0], cls: cls, key: r[2], f: f, md: md, x: f.x || null, common: f.c || null};
    if (!cls) { e.kind = 'memoria'; e.prec = 99; return e; }
    e.kind = f.vig ? 'vigil' : 'feast';
    var prop = !!(f.op || f.p);     // R. 40-41: the feasts of the Order and of the province are particular
    if (f.vig) e.prec = cls === 'III' ? P.vigIII : P.vigII;
    else if (cls === 'I') e.prec = /IMMACULATA|ASSUMPTIO/i.test(r[0]) ? P.bvmI : (f.lord ? P.lordI : (prop ? P.feastIprop : P.feastI));
    else if (cls === 'II') e.prec = f.lord || (f.overSunday && PRACT.purif === '2020') ? P.lordII : (prop ? P.feastIIprop : P.feastII);
    else e.prec = prop ? P.feastIIIprop : P.feastIII;
    if (/Commemoratio(ne)? Omnium Fidelium/i.test(r[0])) e.prec = P.allSouls;
    if (/Anniversarium Omnium Fratrum/i.test(r[0])) e.prec = P.annivFr;
    return e;
  }

  // ------------------------------------------------------------------ the year: occurrence and transfer (R. 85-95)
  var cache = {};
  function yearPlan(y) {
    if (cache[y]) return cache[y];
    var plan = {}, queue = [];
    for (var d = new Date(y, 0, 1); d.getFullYear() === y; d = addDays(d, 1)) {
      var t = temporal(d), sc = sanctoral(d), md = mmdd(d), dow = d.getDay();
      var cands = [{title: t.title, cls: t.cls, key: t.key, prec: t.prec, kind: 'temporal', t: t}].concat(sc.filter(function (e) { return e.kind !== 'memoria'; }));
      // R. 33: a vigil of the II or III class is left out on a Sunday or a feast of the I class
      var hasI = cands.some(function (c) { return c.cls === 'I' && c.kind !== 'vigil'; });
      // (the Ordos of 2024 and 2026 commemorate a vigil falling on a Sunday: 23 Jun. 2024, 28 Jun. 2026; we follow them)
      cands = cands.filter(function (c) { return !(c.kind === 'vigil' && (hasI || (dow === 0 && PRACT.vigsun === 'rubric'))); });
      // a feast of the Lord of the I or II class on a Sunday of the II class takes its place: no Memoria of the Sunday (R. 16 a)
      cands.sort(function (a, b) { return a.prec - b.prec; });
      var win = cands[0];
      // R. 89 b: All Souls on a Sunday is moved to the Monday
      if (win.prec === P.allSouls && dow === 0) {     // R. 84 n. 8 "locum cedit dominicae"; R. 89 b: to the Monday
        cands.splice(cands.indexOf(win), 1); cands.unshift(cands.splice(cands.findIndex(function (c) { return c.kind === 'temporal'; }), 1)[0]);
        cands.push(win); win = cands[0];
      }
      var losers = cands.slice(1);
      // R. 88-91: a feast of the I class impeded is transferred to the next day not of the I or II class; All Souls too (R. 89 b)
      losers.forEach(function (c) {
        if ((c.cls === 'I' && c.kind === 'feast') || c.prec === P.allSouls) { c.transferring = true; queue.push(c); }
      });
      // the transferred feasts take the first free day (R. 89): not of the I or II class
      if (queue.length && !(win.cls === 'I' || win.cls === 'II') && queue[0] !== win) {
        queue.sort(function (a, b) { return a.prec - b.prec; });
        var tr = queue.shift(); tr = Object.assign({}, tr, {transferredFrom: tr.md});
        losers.unshift(win); win = tr;
      }
      // R. 89 a: the Annunciation impeded in Holy Week or Easter week goes to the Monday after Low Sunday
      queue = queue.filter(function (c) {
        if (/ANNUNTIATIO/i.test(c.title) && t.fromE === 8) { losers.unshift(win); win = Object.assign({}, c, {transferredFrom: c.md}); return false; }
        return true;
      });
      plan[iso(d)] = {t: t, win: win, losers: losers.filter(function (c) { return !c.transferring; }), memoriae: sc.filter(function (e) { return e.kind === 'memoria'; })};
    }
    cache[y] = plan;
    return plan;
  }

  // ------------------------------------------------------------------ the day
  function compute(d) {
    d = new Date(d.getFullYear(), d.getMonth(), d.getDate());
    var p = yearPlan(d.getFullYear())[iso(d)], t = p.t, win = p.win, dow = d.getDay();
    var office = {patron: win.patron || '', kind: win.kind === 'temporal' ? 'temporal' : win.kind, key: win.key || (win.common && win.common[0]) || null, title: win.title,
                  rank: win.cls ? win.cls + ' classis' : '', cls: win.cls, prec: win.prec, transferredFrom: win.transferredFrom || null};
    // R. 71: on a Saturday whose Office would be of a feria of the IV class, the Office of Our Lady on Saturday
    // a feast of the place kept on a day of the Time (the Title of a church of the Holy Family, the Sacred Heart, Corpus Christi ...)
    if (win.kind === 'temporal') DIOC.forEach(function (r) {
      if (r[4].mov && (t.keys || [t.key]).indexOf(r[4].mov) >= 0) {
        office.patron = placeLabel(r[1]) || office.patron;
        if (CLS[r[2]] && CLS[r[2]] < (CLS[office.cls] || 5)) { office.cls = r[2]; office.rank = r[2] + ' classis'; }
      }
    });
    var bvm = dow === 6 && win.kind === 'temporal' && t.cls === 'IV';
    if (bvm) office = {kind: 'bvmSat', key: 'C79s', title: 'B. Maria Virg. in Sabbato', rank: 'IV classis', cls: 'IV', prec: P.bvmSat};
    var cls = office.cls || 'IV', followed = false;

    // ---- the Memoriae (R. 99-106)
    var cs = [];
    // the day of the Time impeded (R. 102: the Sunday, the ferias of Advent, Lent and Passiontide, the September Ember days in
    // the Mass, the days within the octave of Christmas are privileged; IV class ferias are never commemorated, R. 26)
    if (win.kind !== 'temporal') {
      var tc = t.kind === 'sunday' ? 'sunday' : t.kind === 'octave' ? 'octave' : t.kind === 'vigil' ? 'vigil' : 'feria';
      var lordOnSunday = t.kind === 'sunday' && t.cls === 'II' && win.prec <= P.lordII && win.f && win.f.lord;
      if (t.cls !== 'IV' && !lordOnSunday && !t.triduum) cs.push({key: t.key, title: t.title, kind: tc, priv: t.priv, prec: t.prec, tempore: true});
    }
    if (bvm) cs.push({key: null, title: win.title, kind: 'feria', priv: false, prec: P.feriaIV, tempore: true, none: true});   // (not said)
    // the feasts and vigils impeded (R. 88: "aut commemorantur aut ... omittuntur, iuxta rubricas")
    p.losers.forEach(function (c) {
      if (c.kind === 'temporal') return;
      cs.push({key: c.key, title: c.title, kind: c.kind === 'vigil' ? 'vigil' : 'feast', priv: c.cls === 'I', prec: c.prec, cls: c.cls, x: c.x, common: c.common, f: c.f});
    });
    // the Major Litanies, 25 April (R. 73-74: in the Mass only, a privileged Memoria, R. 102 f; not "de Tempore")
    if (mmdd(d) === '0425' || (mmdd(d) === '0426' && t.fromE === 1 + 0 && false)) cs.push({key: 'Litaniis', title: 'Litaniae maiores', kind: 'litany', priv: true, prec: 30, massOnly: true});
    // the Rogations, Monday and Tuesday before the Ascension (Ordo: "Memoria Litaniae Minores"; R. 81: in the Mass joined to
    // the procession)
    if (t.rogation && cls !== 'I') cs.push({key: 'Litaniis', title: 'Litaniae minores', kind: 'litany', priv: false, prec: 30, massOnly: true});
    // the Memoriae of the Kalendarium
    p.memoriae.forEach(function (m) { if (m.f && m.f.anniv) return; cs.push({key: m.key, title: m.title, kind: 'memoria', priv: false, prec: 99, x: m.x, f: m.f, common: m.common}); });
    // the Compassion of Our Lady, Friday in Passion Week (Ordo: "Memoria In Compassione B. Mariae Virg.")
    if (t.compassion && MASSES.Quad5f) cs.push({key: 'Quad5f', title: 'In Compassione B. Mariae Virg.', kind: 'memoria', priv: false, prec: 98});
    // R. 105: the Memoria of the Time first, then in the order of the table
    cs.sort(function (a, b) { return (b.tempore ? 1 : 0) - (a.tempore ? 1 : 0) || a.prec - b.prec; });
    cs = cs.filter(function (c) { return !c.none; });
    // R. 103: how many. I class days and sung Masses not conventual: one privileged only; II class Sundays: one, of a feast of
    // the II class, left out if a privileged one is due; other II class days: one; III and IV class: two
    var out = [], privN = cs.filter(function (c) { return c.priv && c.kind !== 'litany'; }).length;
    // (a feast of the Lord in the place of a Sunday has its rights, R. 16 a, 17: the Holy Name, the Holy Family, 4 Jan. 2026)
    var isSundayII = dow === 0 && (t.kind === 'sunday' || t.holyName || t.holyFamily) && (t.cls === 'II') && (win.kind === 'temporal' || (win.f && win.f.lord));
    cs.forEach(function (c) {
      var ok;
      if (cls === 'I') ok = c.priv && !out.some(function (o) { return !o.privateOnly; });
      else if (isSundayII) ok = !out.some(function (o) { return !o.privateOnly; }) && (privN ? c.priv : c.cls === 'II');
      else if (cls === 'II') ok = !out.some(function (o) { return !o.privateOnly; }) && (!privN || c.priv);
      else ok = out.filter(function (o) { return !o.privateOnly; }).length < 2;
      // the Ember days of Advent, Lent and September: the Ordos make no Memoria on them (2023, 2025, 2027: 12 Mar., 20 and 22
      // Sept., 20 and 22 Dec.), save the privileged (none occurs); the Mass for the dead admits no other prayer (R. 403)
      if (ok && PRACT.ember === 'ordo' && win.kind === 'temporal' && t.ember && t.cls === 'II' && !c.priv) ok = false;
      if (ok && win.f && win.f.anniv) ok = false;
      // R. 104: a Mass of Our Lady excludes a Memoria of her (the Saturday of Our Lady with a Marian Memoria is kept: n. 104 d
      // bars only a second prayer of the same intercession, and the Saturday Mass is hers)
      if (ok && bvm && /B\. ?Mari/i.test(c.title)) ok = false;
      out.push({key: c.key && has(c.key) ? c.key : null, common: c.common || null, title: c.title, kind: c.kind, rank: c.cls ? c.cls + ' classis' : '', pv: c.prec,
                priv: c.priv, x: c.x || null, privateOnly: !ok, massOnly: !!c.massOnly, okind: c.kind});
    });
    // (kept: those allowed; the rest are listed as "privateOnly" so the page can say they are not said)
    var commems = out;
    // ---- the printed Ordo of the year, where we have it, decides the Office and the Memoriae (Joseph, 29 Nov. 2026: "Ordo for
    // all it says"); the engine's reckoning stays where the Ordo is silent or names nothing we can find
    var od0 = ORDO[String(d.getFullYear())], ln = od0 ? od0[mmdd(d)] : null, followed = false;
    if (ln && ln[0] && PRACT.source === 'ordo') {
      var ot = ln[0].replace(/^\[|\]$/g, ''), all = [win].concat(p.losers, p.memoriae);
      var temporalTitle = /^(Feria|FERIA|Missa|Dominica|DOMINICA|DIES|SABBAT|Sabbat|VIGILIA PENT|PENTECOSTES|Litani)/.test(ot) && !/CINERUM/.test(ot) || /Sabbato IV|Votiva B/.test(ot);
      var pick = null;
      if (/in Sabbato|Votiva B/.test(ot)) pick = 'bvm';
      else if (!temporalTitle) all.forEach(function (c) { if (!pick && c.kind !== 'temporal' && sameName(ot, c.title)) pick = c; });
      else pick = 'tempore';
      // the Ordo is that of the whole country: a feast of the province or the diocese chosen keeps its day (R. 50, 84 n. 12)
      if (win.diocesan) pick = null;
      if (pick === 'bvm' && !bvm && t.cls === 'IV') { bvm = true; office = {kind: 'bvmSat', key: 'C79s', title: 'B. Maria Virg. in Sabbato', rank: 'IV classis', cls: 'IV', prec: P.bvmSat}; followed = true; }
      else if (pick === 'tempore' && (win.kind !== 'temporal' || bvm)) {
        var was = win; win = {title: t.title, cls: t.cls, key: t.key, prec: t.prec, kind: 'temporal', t: t}; bvm = false;
        office = {kind: 'temporal', key: t.key, title: t.title, rank: t.cls + ' classis', cls: t.cls, prec: t.prec};
        if (was.kind !== 'temporal') commems.unshift({key: was.key && has(was.key) ? was.key : null, title: was.title, kind: 'feast', rank: was.cls ? was.cls + ' classis' : '', pv: was.prec, x: was.x || null, privateOnly: false, okind: 'feast'});
        followed = true;
      } else if (pick && typeof pick === 'object' && pick !== win) {
        if (win.kind === 'temporal' && t.cls !== 'IV') commems.unshift({key: t.key, title: t.title, kind: t.kind === 'sunday' ? 'sunday' : 'feria', priv: t.priv, pv: t.prec, privateOnly: false, okind: 'feria'});
        else if (win.kind !== 'temporal') commems.unshift({key: win.key && has(win.key) ? win.key : null, title: win.title, kind: 'feast', pv: win.prec, x: win.x || null, privateOnly: false, okind: 'feast'});
        win = pick; bvm = false;
        office = {kind: pick.kind, key: pick.key || (pick.common && pick.common[0]) || null, title: pick.title, rank: pick.cls ? pick.cls + ' classis' : '', cls: pick.cls, prec: pick.prec};
        commems = commems.filter(function (c) { return !sameName(c.title, pick.title); });
        followed = true;
      }
      // the Memoriae printed: those said; ours not printed are not said (not on a feast of the province or the diocese, whose
      // Office the national Ordo does not print)
      // (a line "in SFAS" is of the provinces of the United States only)
      var printed = win.diocesan ? [] :  ln[2].filter(function (m) { return !/^\[?\s*Anniversarium|non cele|si est memoria/.test(m) && (US || !/\bin SFAS\b/.test(m)); }).map(function (m) { return m.replace(/^\[?\s*(Memoria|Mem\.)\s*/, '').replace(/\]$/, ''); });
      var isT = function (m) { return /^(feri|Feri|Dominic|Vigili|Sabbati|Litani|Dies|diei)/i.test(m); };
      if (!win.diocesan) commems.forEach(function (c) {
        var said = printed.some(function (m) { return sameName(m, c.title) || (isT(m) && (c.kind === 'feria' || c.kind === 'sunday' || c.kind === 'vigil' || c.kind === 'litany' || c.kind === 'octave') && (/Litani/i.test(m) === (c.kind === 'litany'))); });
        if (c.privateOnly === !said) return;
        c.privateOnly = !said; followed = true;
      });
      printed.forEach(function (m) {
        if (commems.some(function (c) { return sameName(m, c.title) || (isT(m) && c.kind !== 'memoria' && c.kind !== 'feast'); })) return;
        var src = null; all.concat(sanctoral(d)).forEach(function (c) { if (!src && c.kind !== 'temporal' && sameName(m, c.title)) src = c; });
        if (src) { commems.push({key: src.key && has(src.key) ? src.key : null, common: src.common || null, title: src.title, kind: src.kind === 'memoria' ? 'memoria' : 'feast', pv: src.prec, x: src.x || null, privateOnly: false, okind: src.kind}); followed = true; }
        else if (!isT(m) && !/^In Compassione/.test(m)) { commems.push({key: null, title: m, kind: 'memoria', pv: 99, x: null, privateOnly: false, okind: 'memoria', fromOrdo: true}); followed = true; }
        else if (isT(m) && win.kind !== 'temporal') { commems.unshift({key: t.key, title: t.title, kind: t.kind === 'sunday' ? 'sunday' : /Vigil/i.test(m) ? 'vigil' : 'feria', pv: t.prec, privateOnly: false, okind: 'feria'}); followed = true; }
      });
      cls = office.cls || 'IV';
    }

    // ---- the Masses that may be said
    var masses = [], notes = [];
    var add = function (key, lab, extra) {
      if (key && masses.some(function (m) { return m.key === key; })) return;
      var m = {key: key || null, label: lab, missing: !has(key)};
      for (var k in extra || {}) m[k] = extra[k];
      masses.push(m);
    };
    // R. 270 b (M65 p. xv): "Missa de memoria in Officio diei occurrente ... dici potest tantum si occurrit dies liturgicus IV
    // classis"; R. 272 b: "pro festis quae in Proprio Sanctorum non habentur, sumitur Missa de Communi": a Memoria with no Mass of
    // its own (the saints and Blesseds added after the Missal, key null) takes the Common the Ordo cites (kalendar60 f.c)
    var memMass = function (c) {
      if (c.kind !== 'memoria') return;
      if (c.key) add(c.key, 'Or (R. 270 b): the Mass of the Memoria');
      else if (c.common) {
        // in Paschaltide the Common's own Mass "tempore Paschali" (M39 p. 442, Index Missarum Communis Sanctorum: "In eodem
        // festo alia Missa tempore Paschali" 8*, 11*, 15*): one Martyr Bishop C15s (8*), several Martyrs C28s (15*); that of
        // one Martyr not a Bishop (11*) is not on the site, so none is offered then
        var ck = c.common[0], cp = c.common[2];
        if (t.season === 'pasch' && PASCH_COMMON.hasOwnProperty(ck)) { cp = PASCH_COMMON[ck] ? PASCH_COMMON[ck][1] : ''; ck = PASCH_COMMON[ck] ? PASCH_COMMON[ck][0] : null; }
        if (has(ck)) add(ck, 'Or (R. 270 b, 272 b): the Mass of the Memoria of ' + c.title + ', from the ' + (ck === c.common[0] ? c.common[1] : MASSES[ck].title) +
          (c.common[3] === 'cat' ? ' (the 1939 Missal\'s Common for the category, M39 p. ' + cp + '; Joseph, 3 Dec. 2026)' : ' (as the Ordo cites, M39 p. ' + cp + ')'), {title: c.title, common: true});
      }
    };
    if (bvm) {
      add('C79s', 'Saturday of Our Lady');
      // R. 270 b: on a day of the IV class the Mass of a Memoria of the day may be said
      commems.forEach(memMass);
      add(t.key, 'Or: the Mass of the feria (' + (t.label || 'Sunday') + ')', {title: t.label});
    } else if (win.kind === 'temporal') {
      add(t.key, t.label ? t.label : '', {title: t.label || ''});
      // an option beyond the rubrics (Joseph, 5 Dec. 2026: "Add an option for Saturday of our lady masses in advent in 1960"):
      // on a Saturday of Advent that is a feria of the III class, the Saturday Mass of Our Lady in its Advent form (Rorate,
      // M39 pp. 54*-56*), as the 1939 calendar has it; the 1960 rubrics alone give the feria (R. 71, 351: IV class only)
      if (dow === 6 && t.season === 'adv' && t.cls === 'III' && has('C79s')) add('C79s', 'Or (option, as in 1939): the Saturday Mass of Our Lady in Advent (Rorate); the 1960 rubrics give only the feria (R. 71, 351)', {title: 'Missa votiva de B. Maria Virgine (Rorate)'});
      if (t.keys.length > 1 && /^Dec25/.test(t.key)) { add('Dec25_1', 'At midnight'); add('Dec25_2', 'At dawn'); }
      if (t.cls === 'IV') commems.forEach(memMass);
    } else {
      var k = win.key || null;
      if (!k && win.common) add(win.common[0], 'Common: ' + win.common[1] + ' (as the Ordo cites, M39 p. ' + win.common[2] + ')', {title: win.title, common: true});
      else add(k, win.transferredFrom ? 'Transferred from ' + win.transferredFrom.slice(2) + '/' + win.transferredFrom.slice(0, 2) + ' (R. 89)' : '', {title: win.title});
      // R. 270 a: a III class feast impeded by another of the III class may have its Mass on its day
      if (cls === 'III') p.losers.forEach(function (c) {
        if (c.cls !== 'III') return;
        if (c.key) add(c.key, 'Or (R. 270 a): the Mass of the feast commemorated');
        else if (c.common && has(c.common[0])) add(c.common[0], 'Or (R. 270 a, 272 b): the Mass of the feast commemorated, ' + c.title + ', from the ' + c.common[1] + ' (as the Ordo cites, M39 p. ' + c.common[2] + ')', {title: c.title, common: true});
      });
      if (/Commemoratio(ne)? Omnium Fidelium/i.test(win.title)) { add('S1102_2', 'Second Mass'); add('S1102_3', 'Third Mass'); }
    }
    // the Major Litanies and the Rogations: where there is a procession, the Mass of the Rogations, as a votive Mass of the II
    // class, with a Memoria of the day (R. 313-314)
    if (commems.some(function (c) { return c.kind === 'litany'; })) add('Litaniis', 'With the procession: the Mass of the Rogations (R. 313)');
    // the Order's Anniversaries (R. 262): the conventual Mass of the Anniversary
    p.memoriae.concat([]).forEach(function () {});
    var od = ORDO[String(d.getFullYear())], line = od ? od[mmdd(d)] : null;
    // the three Anniversaries of the Order (6 Feb., 6 Jul., 5 Sept.) are Masses for the dead of the III class (R. 382), barred on
    // days of the I and II class and then moved to the nearest day not so barred (R. 380, 383); in a year we have the Ordo of,
    // it says where they fall
    var ann = [];
    if (line) line[2].forEach(function (m) { if (/^\[?\s*Anniversarium/.test(m)) ann.push([m.replace(/^\[?\s*/, '').replace(/\]$/, '')]); });
    else ['0206', '0706', '0905'].forEach(function (a) {
      var on = new Date(d.getFullYear(), +a.slice(0, 2) - 1, +a.slice(2)), k = 0;
      while (k < 21 && CLS[compute0(on).cls] <= 2) { on = addDays(on, 1); k++; }
      if (iso(on) !== iso(d)) return;
      (DAYS[a] || []).forEach(function (r) { if (/^Anniversarium/.test(r[0]) && r[1] === '') ann.push([r[0] + (a !== mmdd(d) ? ' (from ' + a.slice(2) + '/' + a.slice(0, 2) + ', R. 383)' : '')]); });
    });
    ann.forEach(function (r) { if (has('S1113')) add('S1113', 'The conventual Mass of the Anniversary (R. 262)', {anniv: true, title: r[0]}); });
    // the weekly conventual Mass for the dead (R. 260): on the first IV class feria of the week, outside Christmastide and
    // Paschaltide (in a week without one, the conventual Mass of a day the Superior chooses is applied for the dead)
    if (!ann.length && has('C114s') && win.kind === 'temporal' && t.cls === 'IV' && !bvm && iso(d) === weekRequiem(d))
      add('C114s', 'The conventual Mass for the dead (R. 260: the first IV class feria of the week)');
    // ---- prayers said under one conclusion with the prayer of the Mass (R. 406-408): for the Pope on the anniversary of his
    // inauguration (R. 411; Leo XIV, 18 May 2025), for the Bishop on the anniversary of his installation (R. 411, the diocese's
    // calendar), "Pro Fidei propagatione" on the penultimate Sunday of October (R. 415); not on the days nn. 1, 2, 3 and 8 of the
    // table, from which the prayer for the Pope or the Bishop passes to the next day not of the I class (R. 412)
    var unica = [], y0 = d.getFullYear();
    var barred = function (dd) { var o = compute0(dd); return o.prec <= P.lordI || o.prec === P.allSouls; };
    var cls1 = function (dd) { return compute0(dd).cls === 'I'; };
    var onAnniv = function (mmdd0) {
      var a = new Date(y0, +mmdd0.slice(0, 2) - 1, +mmdd0.slice(2));
      if (barred(a)) { a = addDays(a, 1); for (var k = 0; k < 14 && cls1(a); k++) a = addDays(a, 1); }
      return iso(a) === iso(d);
    };
    if (!barred(d)) {
      if (line) {
        if (line[3].some(function (n) { return /pro papa/i.test(n); })) unica.push({id: 'd6', label: 'For the Pope (the Ordo; R. 411)'});
        if (line[3].some(function (n) { return /Fidei Propagatione/i.test(n); })) unica.push({id: 'm:C93s', label: 'Pro Fidei propagatione (the Ordo; R. 415)'});
      } else {
        if (y0 >= 2026 && onAnniv('0518')) unica.push({id: 'd6', label: 'For the Pope, Leo XIV (anniversary of his inauguration; R. 411)'});
        var o31 = new Date(y0, 9, 31), lastSun = addDays(o31, -o31.getDay());
        if (iso(addDays(lastSun, -7)) === iso(d)) unica.push({id: 'm:C93s', label: 'Pro Fidei propagatione (R. 415)'});
      }
    }
    DIOC.forEach(function (r) { if (r[4].proEp && onAnniv(r[0]) && !unica.some(function (u) { return u.id === 'd6'; })) unica.push({id: 'd6', label: 'For the Bishop, on the anniversary of his installation (' + r[1].replace(/\s*Oratio pro episcopo.*$/, '').replace(/^Die installationis\s*/, '').replace(/,?\s*Arch?i?e?p\.?$/, '') + ')'}); });
    if (unica.length > 1) unica = unica.slice(0, 1);        // R. 407: one only, in the order of R. 406
    if (t.triduum) notes.push('Holy Week follows the rite of the 1939 Missal; the restored rite (St Dominic Missal, 1959) can be chosen on the Holy Week page.');

    // ---- the Ordo of the year, where we have it: it is followed for the Office and its Memoriae (Joseph, 29 Nov)
    var ordo = line ? {title: line[0], cls: line[1], memoriae: line[2], notes: line[3], refs: line[4] || ''} : null;
    var winKey = masses.length ? masses[0].key : t.key;
    var requiem = requiemRules(d, office, t, win), votive = votiveRules(d, office);
    return {date: iso(d), temporal: {key: t.key, keys: t.keys, kind: t.kind, season: t.season, pv: t.prec, cls: t.cls, label: t.label},
            office: office, masses: masses, win: winKey, commems: commems, notes: notes, twoMasses: false, resumed: null, ordo: ordo,
            calendar: 1960, followedOrdo: followed, unica: unica, requiem: requiem, votive: votive};
  }
  // ---- which votive Masses may be said today (Rubricae Missalis O.P. 1965, cap. VI, nn. 273-353)
  function votiveRules(d, office) {
    var c = CLS[office.cls] || 4, pr = office.prec || 99, sun = d.getDay() === 0, md = mmdd(d);
    return {
      first: pr > 8 ? {ok: true, why: 'R. 295'} : {ok: false, why: 'a day of nn. 1-8 of the table of precedence (R. 295)'},
      second: c >= 2 ? {ok: true, why: 'R. 308', sponsis: !sun} : {ok: false, why: 'a day of the I class (R. 308)'},
      third: c >= 3 ? {ok: true, why: 'R. 348'} : {ok: false, why: 'a day of the ' + (c === 1 ? 'I' : 'II') + ' class (R. 348)'},
      fourth: c === 4 ? {ok: true, why: 'R. 351'} : {ok: false, why: 'only on days of the IV class (R. 351)'},
      // R. 259: on IV class ferias the conventual Mass may be of the Memoria, of a Saint in the Martyrology, the votive Mass of the
      // week, or another Mass allowed as votive (not on Our Lady's Saturday, R. 71, nor the weekly Requiem day, R. 260)
      conventual: c === 4 && office.kind === 'temporal',
      oneMass: md === '0202' ? 'the Purification, if the candles are blessed' : ''
    };
  }
  // ---- which Masses for the dead may be said today (Rubricae Missalis O.P. 1965, cap. VII, nn. 354-387)
  // the holy days of obligation of the whole Church among the I class feasts of n. 11 of the table (R. 370 b; CIC 1917 can. 1247):
  // St Joseph, SS. Peter and Paul, All Saints (the others are feasts of the Lord or of Our Lady, nn. 3-4, barred anyway)
  // by the country chosen (Joseph, 2 Dec. 2026): in the United States St Joseph and SS. Peter and Paul are not of obligation
  var PRAECEPTI = US ? {S1101: 1} : {S0319: 1, S0629: 1, S1101: 1};
  function requiemRules(d, office, t, win) {
    var c = CLS[office.cls] || 4, pr = office.prec || 99, md = mmdd(d), sun = d.getDay() === 0;
    var natal = md >= '1225' || md <= '0113';
    var soulsOct = md >= '1102' && md <= '1109';
    var r = {};
    // the funeral Mass, I class (R. 370)
    r.funeral = pr <= 6 ? {ok: false, why: 'a day of nn. 1-6 of the table of precedence (R. 370 a)'}
      : PRAECEPTI[office.key] ? {ok: false, why: 'a holy day of obligation' + (US ? ' in the United States' : '') + ' (R. 370 b)'}
      : office.key === 'S0804' ? {ok: false, why: 'the feast of St Dominic (R. 370 e)'}
      : /Dedication|title of the church/i.test(office.patron || '') ? {ok: false, why: 'the ' + office.patron.toLowerCase() + ' (R. 370 c)'}
      : {ok: true, why: 'R. 370; not on the Dedication or Title of the church, nor on the feast of the town\'s principal patron (R. 370 c-d)'};
    if (!r.funeral.ok) r.funeral.why += '; it may be moved to the nearest day not barred (R. 372)';
    // II class: the day of death until burial, after news of the death, the final burial (R. 374-375)
    r.second = c === 1 || sun ? {ok: false, why: sun ? 'a Sunday (R. 375 b)' : 'a day of the I class (R. 375 b)'} : {ok: true, why: 'R. 375'};
    // III class: the 3rd, 7th and 30th day, anniversaries, cemetery churches, the octave of All Souls (R. 379-380)
    r.third = c <= 2 ? {ok: false, why: 'a day of the ' + (c === 1 ? 'I' : 'II') + ' class (R. 380); the 3rd, 7th and 30th day and the anniversary may be moved to the nearest day not barred (R. 381, 383)'} : {ok: true, why: 'R. 380'};
    // IV class, "quotidiana": on IV class ferias only, outside Christmastide (R. 387); within the octave of All Souls any Mass
    // applied for the dead may be of requiem, with the Missa quotidiana (R. 386, a Mass of the III class)
    var feriaIV = win.kind === 'temporal' && t.cls === 'IV' && office.kind !== 'bvmSat';
    r.daily = feriaIV && !natal ? {ok: true, why: 'a IV class feria (R. 387)'}
      : soulsOct && c >= 3 ? {ok: true, why: 'within the octave of All Souls (R. 386)'}
      : {ok: false, why: natal ? 'Christmastide (R. 387)' : 'only on IV class ferias (R. 387)'};
    // R. 357 c: in a church with one Mass only
    r.oneMass = md === '0202' ? 'the Purification, if the candles are blessed'
      : t.key === '5aw' ? 'Ash Wednesday, if the ashes are blessed'
      : (md === '0425' || /^Rogation|Litaniae minores/.test(t.label || '') || (t.keys || []).some(function (k) { return /Rogat/.test(k); })) ? 'the Litanies, if the Mass of the Rogations is said' : '';
    return r;
  }
  // the first IV class feria of the week (Sunday to Saturday), outside Christmastide (25 Dec.-13 Jan.) and Paschaltide
  function weekRequiem(d) {
    var ws = addDays(d, -d.getDay()), E;
    for (var j = 1; j < 7; j++) {
      var z = addDays(ws, j), md = mmdd(z), f = diffDays(z, easter(z.getFullYear()));
      if (md >= '1225' || md <= '0113' || (f >= 0 && f <= 56)) continue;
      var p = yearPlan(z.getFullYear())[iso(z)];
      if (p.win.kind === 'temporal' && p.t.cls === 'IV' && !(z.getDay() === 6)) return iso(z);
    }
    return null;
  }
  function compute0(dd) { var p = yearPlan(dd.getFullYear())[iso(dd)]; return {prec: p.win.prec, cls: p.win.cls}; }
  // the day as reckoned, and the switches that change it: each disputed point is tried the other way, and offered only if it
  // changes the Office or the Memoriae said
  function sig(r) { return r.office.title + '|' + r.commems.filter(function (c) { return !c.privateOnly; }).map(function (c) { return c.title; }).join(';'); }
  var others = {};
  function variant(k, v) {
    var key = k + '=' + v;
    if (!others[key]) { var o = {}; for (var x in PRACT) o[x] = PRACT[x]; o[k] = v; others[key] = factorySelf(K60, MASSES, {province: PROV, diocese: OPTS.diocese, convent: OPTS.convent, practice: o, noDisputes: true}); }
    return others[key];
  }
  function day(d) {
    var r = compute(d);
    if (OPTS.noDisputes) return r;
    var s0 = sig(r), disp = [];
    Object.keys(DISPUTES).forEach(function (k) {
      if (k === 'source' && !(ORDO[String(d.getFullYear())] || {})[mmdd(d)]) return;
      var alts = DISPUTES[k].options.filter(function (o) { return o[0] !== PRACT[k]; });
      var differs = alts.some(function (o) { return sig(variant(k, o[0]).day(d)) !== s0; });
      if (differs) disp.push({id: k, label: DISPUTES[k].label, options: DISPUTES[k].options, value: PRACT[k]});
    });
    r.disputes = disp;
    return r;
  }
  function temporaleKey(d) { return temporal(d).keys; }
  function rankShort(r) { return r; }
  return {day: day, practice: PRACT, disputes: DISPUTES, temporal: temporal, temporaleKey: temporaleKey, easter: easter, rankShort: rankShort, yearPlan: yearPlan,
          omnipotensDay: function () { return null; }, calendar: 1960};
});
