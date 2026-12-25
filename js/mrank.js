/* Missal ranking engine: which Mass is said on a date, by the Dominican rite before 1955.
 * Missal only (the Breviary has its own engine, kept by the Office pages).
 *
 * Sources: Missale O.P. 1939 (M39), Rubricae generales I-VIII (tools/orat39/m39lin.txt 6300-6955), its Kalendarium with
 * the supplements approved before 1955 (data/kalendar39.js), and the rubrics printed in the Proper. The Missal refers the
 * table of occurrence to the Breviary, which we do not have for 1923-1954; the order of precedence below was therefore
 * read from the Ordo O.P. of 1944 (Prov. Poloniae, tools/ordo44), day by day. Each rule cites what it rests on.
 *
 * Usage: OPMissalRank(KAL39, masses).day(date) -> {office, masses, win, commems, ...}; in node:
 *   require('./js/mrank.js')(KAL39, masses)
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory;
  else root.OPMissalRank = factory;
})(typeof window !== 'undefined' ? window : this, function (KAL, MASSES, OPTS) {
  'use strict';
  MASSES = MASSES || {};
  // OPTS.places: the days of the diocese chosen in Options (data/kalendar60.js usprov rows [md, title, class, key, flags]);
  // OPTS.convent: the house chosen (its rows carry flags.conv)
  OPTS = OPTS || {};
  var DAY = 864e5;
  function addDays(d, n) { var r = new Date(d.getFullYear(), d.getMonth(), d.getDate()); r.setDate(r.getDate() + n); return r; }
  function diffDays(a, b) { return Math.round((Date.UTC(a.getFullYear(), a.getMonth(), a.getDate()) - Date.UTC(b.getFullYear(), b.getMonth(), b.getDate())) / DAY); }
  function iso(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function mmdd(d) { return String(d.getMonth() + 1).padStart(2, '0') + String(d.getDate()).padStart(2, '0'); }
  function easter(y) { // Anonymous Gregorian algorithm
    var a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25),
        g = Math.floor((b - f + 1) / 3), h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4,
        l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451),
        month = Math.floor((h + l - 7 * m + 114) / 31), day = ((h + l - 7 * m + 114) % 31) + 1;
    return new Date(y, month - 1, day);
  }
  function adv1(y) { var n = new Date(y, 11, 25); return addDays(n, -((n.getDay() || 7) + 21)); }
  function leap(y) { return (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0; }
  var WD = ['', 'm', 't', 'w', 'h', 'f', 's'];
  function has(k) { return !!(k && MASSES[k]); }

  // ------------------------------------------------------------------ precedence values (higher wins)
  // From the Ordo O.P. 1944: minor Sundays yield to Totum Duplex I and II classis (Raymund 23 Jan, Visitation 2 Jul,
  // Gorcum 9 Jul, Transfiguration 6 Aug, Rosary 1 Oct) and beat the rest (Carmel 16 Jul commemorated); Sundays of the
  // II class yield to the I class only (Catherine de' Ricci, Totum Duplex II classis, moved from Sexagesima to 14 Feb);
  // Sundays of the I class to nothing (St Joseph moved from Laetare to 20 Mar). Major ferias (Advent, Lent, Ember days,
  // Rogations) and common vigils yield in the Office to Simplex and above (B. Constantius, Semiduplex, 26 Feb; Damasus,
  // Simplex, 11 Dec), not to Tres Lectiones (Rubr. IV.2 lists Totum Duplex, Duplex, Semiduplex, Simplex). Days within
  // the octaves of the Epiphany and Corpus Christi yield to the I class only (St Antony, Duplex, 13 Jun 1944:
  // De oct. 4-o; Rubr. IV.2 "Octavas privilegiatas Epiphaniae et SS. Corporis Christi"); days within the octaves of
  // Christmas, the Ascension and the Sacred Heart yield to Semiduplex and above (Thomas of Canterbury 29 Dec, Peter
  // Celestine 19 May, B. Columba 20 May, B. Hosanna 20 Jun), and beat Tres Lectiones (Gervase and Protase, 19 Jun);
  // days within solemn octaves yield even to Simplex (Damasus within the octave of the Immaculate Conception).
  var RANK_PV = {'Totum Duplex I classis': 90, 'Totum Duplex II classis': 80, 'Totum Duplex': 60, 'Duplex': 50,
    'Semiduplex': 40, 'Simplex': 30, 'Tres Lectiones': 20, 'Octava solemnissima': 79, 'Octava solemnis': 79, 'Memoria': 5};
  // Breviarium S.O.P. 1924 (Theissling), Rubricae generales (tools/b24): § II (Sundays of the I class yield to no feast, of
  // the II class to Totum Duplex I classis only; privileged ferias to none, the others only beat Tres Lectiones; the Vigils of
  // Christmas and Pentecost to none, of the Epiphany to the I and II class and feasts of the Lord); § XXIX.3 (minor Sundays
  // yield to the I and II class and to feasts of the Lord of nine lessons, not to octave days); § XXIX.10 (the octaves of
  // Easter and Pentecost beat every feast; within those of the Epiphany and Corpus Christi only the I class wins, and on their
  // octave day only the I class of the universal Church; within the octave of Christmas, the Ascension and all solemn
  // octaves only Tres Lectiones and days within simple octaves lose, on their octave day every feast below the II class)
  var PV = {feriaMajor: 21.6, feriaAdv: 21, vigil: 21.5, bvmSat: 22, inOctSimplex: 22, inOctSolemn: 25, inOctPrivLow: 25, inOctPriv: 87,
    sundayMinor: 79.5, sundayII: 88, sundayI: 96, octDay: 79, octDayPriv: 89.5, orderI: 89, lordOnSunday: 79.7, vigEpi: 78};
  // Offices of the Saints with a proper Homily or proper Responsories (Breviarium S.O.P. 1924, Proprium Sanctorum, read by
  // tools/b24/homily.py): on these days the Homily of an impeded Sunday is not read, nor its Mass resumed (§ VII.2)
  var NOT_VACANT = {}; '0102 0103 0104 0115 0117 0118 0121 0122 0123 0125 0126 0130 0201 0202 0205 0211 0212 0213 0222 0223 0307 0308 0312 0318 0319 0322 0324 0325 0327 0401 0404 0405 0411 0414 0425 0429 0503 0510 0520 0601 0611 0614 0618 0624 0628 0629 0630 0701 0702 0705 0706 0709 0710 0712 0722 0725 0729 0801 0804 0806 0807 0808 0810 0811 0815 0816 0817 0822 0824 0825 0827 0828 0829 0830 0902 0908 0912 0914 0915 0917 0919 0921 0924 0925 0929 0930 1002 1004 1006 1010 1014 1015 1018 1024 1028 1101 1102 1106 1108 1109 1111 1112 1117 1118 1119 1121 1122 1123 1125 1130 1203 1206 1207 1208 1210 1215 1221 1226 1227 1228 1229 1231'.split(' ').forEach(function (k) { NOT_VACANT[k] = 1; });
  function rankShort(r) {
    return {'Totum Duplex I classis': 'Totum Duplex, I class', 'Totum Duplex II classis': 'Totum Duplex, II class'}[r] || r;
  }

  // ------------------------------------------------------------------ the Proper of the Time
  // the site key of the Mass of the Time for a date (the Mass of the day, or of the preceding Sunday on a free feria)
  function temporaleKey(d) {
    var y = d.getFullYear(), dow = d.getDay();
    var E = easter(y), fromE = diffDays(d, E);
    var nat = new Date(y, 11, 25), a1 = adv1(y);
    var c = [];
    if (d >= a1 && d < nat) {
      var w = Math.floor(diffDays(d, a1) / 7) + 1;
      if (w === 3 && dow === 3) c.push('Adv3w');
      if (w === 3 && dow === 5) c.push('Adv3f');
      if (w === 3 && dow === 6) c.push('Adv3s');
      if (d.getMonth() === 11 && d.getDate() === 24) c.push('Dec24');
      c.push('Adv' + Math.min(w, 4));
      return c;
    }
    var md = (d.getMonth() + 1) * 100 + d.getDate();
    if (md === 1225) return ['Dec25_3', 'Dec25_1', 'Dec25_2'];
    if (md > 1225) return dow === 0 ? ['Nat1'] : ['Dec25_3'];
    if (md === 101) return ['Jan1'];
    if (md >= 102 && md <= 105) {
      var sunIn = [2, 3, 4, 5].some(function (dd) { return new Date(y, 0, dd).getDay() === 0; });
      if (dow === 0 || (md === 102 && !sunIn)) return ['Nat2'];
      return md === 105 ? ['Jan5a', 'Jan1'] : ['Jan1', 'Nat2'];
    }
    if (md === 106) return ['Epi'];
    var sept = addDays(E, -63);
    if (md > 106 && d < sept) {
      var epi = new Date(y, 0, 6), epi1 = addDays(epi, 7 - epi.getDay());
      if (d < epi1) return ['Epi'];
      return ['Epi' + Math.min(Math.floor(diffDays(d, epi1) / 7) + 1, 6)];
    }
    if (fromE >= -63 && fromE < -46) return [['7a', '6a', '5a'][Math.floor((fromE + 63) / 7)]];
    if (fromE >= -46 && fromE < -42) return ['5a' + WD[dow]];
    if (fromE >= -42 && fromE < 0) {
      var q = Math.floor((fromE + 42) / 7) + 1;
      // Friday in Passion Week: the feria (Quad5fe); its feast, the Compassion of Our Lady, is Quad5f
      if (q === 5 && dow === 5 && MASSES.Quad5fe) return ['Quad5fe'];
      return MASSES['Quad' + q + WD[dow]] || !Object.keys(MASSES).length ? ['Quad' + q + WD[dow]] : ['Quad' + q];
    }
    if (fromE >= 0 && fromE < 7) return ['Pasc0' + WD[dow]];
    if (fromE === 39) return ['Asc'];
    if (fromE === 48) return ['Pasc6s'];
    if (fromE >= 7 && fromE < 49) {
      var p = Math.floor(fromE / 7);
      if (fromE === 36 || fromE === 37) return ['Pasc5', 'Litaniis'];
      if (fromE === 38) return ['AscVig', 'Litaniis'];
      if (fromE > 39) return dow === 0 || fromE > 46 ? ['Pasc6'] : ['Asc'];
      if (p === 2 && dow === 3) return ['Pasc2', 'Pasc2w'];
      return [dow === 0 ? 'Pasc' + p : 'Pasc' + p];
    }
    if (fromE >= 49 && fromE < 56) return ['Pent0' + WD[dow]];
    if (fromE === 56) return ['Pent1'];
    if (fromE === 60) return ['CorpusChristi'];
    if (fromE === 68) return ['SCJ'];
    if (fromE >= 56) {
      var a1n = adv1(y), n = Math.floor((fromE - 49) / 7), keys = [];
      // the September Ember days: Wednesday, Friday and Saturday after the Exaltation of the Holy Cross (Missale O.P. 1939,
      // Quatuor Tempora, p. [8]; Brev. 1924 likewise)
      var x14 = new Date(y, 8, 14), ew = addDays(x14, ((3 - x14.getDay() + 7) % 7) || 7), ed = diffDays(d, ew);
      if (ed === 0) keys.push('EmbWedSept'); if (ed === 2) keys.push('EmbFriSept'); if (ed === 3) keys.push('EmbSatSept');
      // the last Sunday has its own Mass; the Sundays between the twenty-first after the Octave of Trinity and the last
      // take the prayers and lessons of the Sundays left over after the Epiphany (Missale O.P. 1939)
      var dS = diffDays(a1n, d) + dow;
      if (n === 1 || fromE < 63) keys.push(fromE < 60 ? 'Pent1' : 'CorpusChristi');
      else if (dS <= 7) keys.push('Pent24');
      else if (n >= 24) keys.push('Epi' + Math.max(3, Math.min(6, 8 - Math.round(dS / 7))) + 'r');
      else keys.push('Pent' + Math.min(n, 23));
      return keys;
    }
    return [];
  }

  // the day of the Proper of the Time: what it is and how it stands in occurrence
  function temporal(d) {
    var y = d.getFullYear(), dow = d.getDay(), E = easter(y), fromE = diffDays(d, E), md = mmdd(d);
    var keys = temporaleKey(d), key = keys[0], t = {keys: keys, key: key, dow: dow, pv: 0, kind: 'feria', ownMass: false,
      major: false, season: '', fromE: fromE};
    var a1 = adv1(y), nat = new Date(y, 11, 25), sept = addDays(E, -63), ash = addDays(E, -46);
    if (d >= a1 && d < nat) t.season = 'adv';
    else if (md >= '1225' || md <= '0113') t.season = 'nat';
    else if (d < sept) t.season = 'epi';
    else if (d < ash) t.season = 'sept';
    else if (fromE < -14) t.season = 'quad';
    else if (fromE < 0) t.season = 'pass';
    else if (fromE < 56) t.season = 'pasch';
    else t.season = 'pent';
    var sunday = dow === 0;
    if (sunday) {
      t.kind = 'sunday'; t.pv = PV.sundayMinor;
      // Sundays of the I and II class (Ordo 1944: Dom. I Adventus, I-IV Quadragesimae, in Passione, in Ramis,
      // in Albis "1. cl."; II-IV Adventus, Septuagesima, Sexagesima, Quinquagesima "2. cl.")
      if (/^(Adv1|Quad[1-6]|Pasc1)$/.test(key)) t.pv = PV.sundayI;
      else if (/^(Adv[2-4]|7a|6a|5a)$/.test(key)) t.pv = PV.sundayII;
      if (/^(Pasc0|Pent0)/.test(key)) { t.pv = 100; t.kind = 'feast'; }
      if (key === 'Pasc1') t.octday = 'Pasc0';
    }
    // privileged days of the Time
    if (/^(Pasc0|Pent0)$/.test(key) || /^(Quad6[hfs]|Epi)$/.test(key) && !(key === 'Epi' && md !== '0106') || /^Dec25/.test(key) && md === '1225') { t.pv = 100; t.kind = 'feast'; }
    if (/^(Pasc0|Pent0)[mt]$/.test(key)) { t.pv = 98; t.kind = 'octave'; }
    if (/^(Pasc0|Pent0)[whfs]$/.test(key)) { t.pv = 97; t.kind = 'octave'; }
    if (key === '5aw' || /^Quad6[mtw]$/.test(key)) { t.pv = 99; t.ownMass = true; }
    if (key === 'Dec24') { t.pv = 95; t.kind = 'vigil'; t.ownMass = true; }
    if (key === 'Pasc6s') { t.pv = 95; t.kind = 'vigil'; t.ownMass = true; }
    if (key === 'Jan5a') { t.pv = PV.vigEpi; t.kind = 'vigil'; t.ownMass = true; }
    // Lent ferias from Thursday after Ash Wednesday, Passiontide ferias before Palm Sunday, Ember days, Rogations,
    // the Vigil of the Ascension ("feria major", Rubr. IV.2): major ferias with a Mass of their own
    if (!sunday && (t.season === 'quad' || t.season === 'pass') && fromE > -46 && fromE < -7) { t.pv = PV.feriaMajor; t.major = true; t.ownMass = true; t.lent = true; }
    if (/^(Adv3[wfs]|Quad1[wfs]|EmbWedSept|EmbFriSept|EmbSatSept)$/.test(key)) { t.pv = PV.feriaMajor; t.major = true; t.ownMass = true; t.ember = true; }
    if (keys.indexOf('Litaniis') >= 0) { t.pv = PV.feriaMajor; t.major = true; t.ownMass = true; t.rogation = true; }
    if (key === 'AscVig') { t.vigil = true; }
    // 25 April, the Greater Litanies (Rubr. IV.4: if it is Easter Sunday, on the Tuesday after Easter)
    if ((md === '0425' && fromE !== 0) || (fromE === 2 && mmdd(E) === '0425')) { t.rogation = true; t.litMaj = true; if (t.pv < PV.feriaMajor) t.pv = PV.feriaMajor; }
    // Advent ferias: major, but the Mass is that of the Sunday (Ordo 1944, 19 Dec.: Missa de Dom. praec.)
    if (!sunday && t.season === 'adv' && !t.ember && key !== 'Dec24') { t.pv = PV.feriaAdv; t.major = true; }
    // the temporal feasts and their octaves
    var tf = null;
    // the Circumcision beats every feast, even of the I class (§ XXIX.10)
    if (md === '0101') tf = {key: 'Jan1', rank: 'Totum Duplex II classis', title: 'Circumcisio Domini', pv: 100};
    if (key === 'Nat2' && (sunday || md === '0102')) tf = {key: 'Nat2', rank: 'Totum Duplex I classis', title: 'SS. Nominis Jesu'};
    if (md === '0106') tf = {key: 'Epi', rank: 'Totum Duplex I classis', title: 'Epiphania Domini', pv: 100};
    if (fromE === 39) tf = {key: 'Asc', rank: 'Totum Duplex I classis', title: 'Ascensio Domini', pv: 92};
    if (fromE === 56) tf = {key: 'Pent1', rank: 'Totum Duplex I classis', title: 'Festum SS. Trinitatis', pv: 91};
    if (fromE === 60) tf = {key: 'CorpusChristi', rank: 'Totum Duplex I classis', title: 'Festum SS. Corporis Christi', pv: 92};
    if (fromE === 68) tf = {key: 'SCJ', rank: 'Totum Duplex I classis', title: 'Festum SS. Cordis Jesu', pv: 92};
    // Missale O.P. 1939, Festa mobilia (p. 14)
    if (fromE === -52) tf = {key: 'S0430', rank: 'Totum Duplex', title: 'Translatio S. Catharinae Senensis Virg. O. P.', note: 'Mass as on 30 April, with Credo (Missal p. [Translatio])'};
    if (fromE === -9) tf = {key: MASSES.Quad5fe ? 'Quad5f' : 'S0915', rank: 'Totum Duplex', title: 'Compassio B. Mariae V.'};
    if (fromE === 17) tf = {key: 'Pasc2w', rank: 'Totum Duplex I classis', title: 'Solemnitas S. Joseph Sponsi B. Mariae V.'};
    if (fromE === 69) tf = {key: 'PurCordisBMV', rank: 'Totum Duplex', title: 'Purissimi Cordis B. Mariae V.', missing: 'Missal pp. 316-317'};
    var oct31 = new Date(y, 9, 31), ck = addDays(oct31, -oct31.getDay());
    if (diffDays(d, ck) === 0) tf = {key: 'ChristusRex', rank: 'Totum Duplex I classis', title: 'D. N. Jesu Christi Regis'};
    var o1 = new Date(y, 9, 1), ros = addDays(o1, (7 - o1.getDay()) % 7);
    if (diffDays(d, ros) === 0) tf = {key: 'S1007', rank: 'Totum Duplex I classis', title: 'SS. Rosarii B. Mariae V.'};
    // the Holy Family: the Sunday within the octave of the Epiphany, or the Saturday within it when the Epiphany is a
    // Sunday (Missal p. 39: "Si Epiphania in Dominica evenerit, sequens Missa dicatur Sabbato infra Octavam")
    var ep = new Date(y, 0, 6), hf = ep.getDay() === 0 ? new Date(y, 0, 12) : addDays(ep, 7 - ep.getDay());
    if (diffDays(d, hf) === 0) tf = {key: 'Epi1', rank: 'Totum Duplex', title: 'Sanctae Familiae Jesu, Mariae, Joseph', pv: 89};
    if (tf) { t.feast = tf; }
    return t;
  }

  // the octaves of the Time and their grades
  function temporalOctaves(d) {
    var y = d.getFullYear(), E = easter(y), out = [];
    // the octave day has a Mass of its own where the Missal prints one (In Octava Epiphaniae, pp. 38-39)
    var OWN = {Epi: 'EpiOct'};
    var add = function (start, key, title, within, octday) {
      var n = diffDays(d, start);
      if (n >= 1 && n <= 6) out.push({key: key, title: title, day: n, pv: within, of: key});
      if (n === 7 && octday) out.push({key: OWN[key] && MASSES[OWN[key]] ? OWN[key] : key, title: 'Dies octava: ' + title, day: 7, pv: octday, of: key, octday: true});
    };
    add(new Date(y - (d.getMonth() === 0 ? 1 : 0), 11, 25), 'Dec25_3', 'Nativitas Domini', PV.inOctPrivLow, 0);
    add(new Date(y, 0, 6), 'Epi', 'Epiphania Domini', PV.inOctPriv, PV.octDayPriv);
    add(addDays(E, 39), 'Asc', 'Ascensio Domini', PV.inOctPrivLow, PV.octDay);
    add(addDays(E, 56), 'Pent1', 'SS. Trinitas', PV.inOctSolemn, PV.octDay);
    add(addDays(E, 60), 'CorpusChristi', 'SS. Corpus Christi', PV.inOctPriv, PV.octDayPriv);
    add(addDays(E, 68), 'SCJ', 'SS. Cor Jesu', PV.inOctPrivLow, PV.octDay);
    add(addDays(E, 17), 'Pasc2w', 'Solemnitas S. Joseph', PV.inOctSolemn, PV.octDay);
    var o1 = new Date(y, 9, 1), ros = addDays(o1, (7 - o1.getDay()) % 7);
    add(ros, 'S1007', 'SS. Rosarium B. M. V.', PV.inOctSolemn, PV.octDay);
    return out;
  }

  // ------------------------------------------------------------------ the Proper of the Saints
  // entries of the Kalendarium for a date; in a leap year the feasts of 24-28 February are kept a day later and the
  // Vigil of St Matthias on the 24th (the bissextile day)
  function kalOf(d) {
    var y = d.getFullYear(), m = d.getMonth(), dd = d.getDate(), md = mmdd(d);
    if (leap(y) && m === 1) {
      if (dd === 24) return (KAL['0223'] || []).filter(function (e) { return /Vigilia/.test(e[1]); });
      if (dd === 23) return (KAL['0223'] || []).filter(function (e) { return !/Vigilia/.test(e[1]); });
      if (dd >= 25) md = '02' + String(dd - 1);
    }
    return (KAL[md] || []).filter(function (e) { return !/^Pro Italia/.test(e[0]); });
  }
  // the date of a fixed feast's octave start, for 'Octava ...' entries
  function octaveBase(d, title) {
    for (var k = 7; k >= 7; k--) {
      var b = addDays(d, -k), es = kalOf(b);
      for (var i = 0; i < es.length; i++) if (/oct=/.test(es[i][3] || '')) return {date: b, e: es[i]};
    }
    return null;
  }
  // sanctoral octaves running on d (days 1-6)
  function sanctoralOctaves(d) {
    var out = [];
    for (var n = 1; n <= 6; n++) {
      var b = addDays(d, -n);
      kalOf(b).forEach(function (e) {
        var m = /oct=(solemnis|simplex)\b/.exec(e[3] || '');
        if (m) out.push({key: e[2], title: e[0], day: n, pv: m[1] === 'solemnis' ? PV.inOctSolemn : PV.inOctSimplex, of: e[2], grade: m[1]});
      });
    }
    return out;
  }

  function cand(o) { return o; }
  // the common vigils with a Mass in the Missale O.P. 1939 (by the date of the Kalendarium)
  var VIGIL_MASS = {'1129': 1, '1207': 1, '0623': 1, '0628': 1, '0809': 1, '0814': 1, '0920': 1, '1027': 1, '1031': 1};
  var LORD = /\bDomini\b|D\. ?N\. ?J\. ?C|Salvatoris|S\. Crucis|Sanguinis|Jesu\b/;
  // the candidates of a date before transfers: {kind, key, title, rank, pv, ...}
  function candidates(d) {
    var t = temporal(d), out = [];
    // the Sunday within a privileged octave of the second order is of the Sunday, with a commemoration of the octave
    // (Ordo 1944, 11 Jun.: Dom. infra oct. Corp. Christi. De ea. m. oct.)
    if (t.kind === 'sunday' && temporalOctaves(d).some(function (o) { return o.pv === PV.inOctPriv; })) t.pv = PV.inOctPriv + 1;
    out.push(cand({kind: 'temporal', key: t.key, title: '', rank: '', pv: t.pv, t: t}));
    if (t.feast) out.push(cand({kind: 'tfeast', key: t.feast.key, title: t.feast.title, rank: t.feast.rank,
      pv: t.feast.pv || RANK_PV[t.feast.rank], note: t.feast.note, missing: t.feast.missing}));
    temporalOctaves(d).forEach(function (o) { out.push(cand({kind: o.octday ? 'octday' : 'octave', key: o.key, title: o.title, rank: o.octday ? 'Octava' : '', pv: o.pv, day: o.day, of: o.of})); });
    sanctoralOctaves(d).forEach(function (o) { out.push(cand({kind: 'octave', key: o.key, title: o.title, rank: '', pv: o.pv, day: o.day, of: o.of, grade: o.grade})); });
    var tkeys = t.keys.concat(t.feast ? [t.feast.key] : []);
    kalOf(d).forEach(function (e, i) {
      // the feasts of the Time listed in the Kalendarium (Christmas, Circumcision, Epiphany) come from the Time
      if (e[2] && (tkeys.indexOf(e[2]) >= 0 || /^Dec25/.test(e[2]))) return;
      if (/^Octava /.test(e[0]) && out.some(function (c) { return c.kind === 'octday'; })) return;
      var rank = e[1], c = {kind: 'feast', key: e[2], title: e[0], rank: rank, pv: RANK_PV[rank] || 0, md: mmdd(d), order: i, note: e[3]};
      // the Kalendarium marks as Vigils also fast days that have no Mass of their own (St Matthias, St James, St Bartholomew,
      // St Thomas: the Missal prints none, and the Ordo 1944 says nothing of them in the Mass on 24 Jul., 23 Aug., 20 Dec.);
      // only the vigils with a Mass in the Missal enter the occurrence (Rubr. IV.2 "Vigiliis communibus quae propriam Missam habent")
      if (rank === 'Vigilia') { if (!VIGIL_MASS[mmdd(d)]) return; c.kind = 'vigil'; c.pv = PV.vigil; }
      else if (rank === 'Novem Lectiones') { c.kind = 'anniv'; c.pv = -1; }
      else if (rank === 'Memoria') { c.kind = 'memoria'; c.pv = -1; }
      else if (/^Octava/.test(rank) || /^Octava /.test(e[0])) {
        var b = octaveBase(d); c.kind = 'octday'; c.key = c.key || (b && b.e[2]); c.of = b && b.e[2];
      }
      // All Souls excludes every feast (§ XXIX.8)
      if (/^Commemoratio Omnium Fidelium/.test(e[0])) { c.kind = 'feast'; c.pv = 94; c.allSouls = true; }
      // the Order's feasts of the I class yield to those of the universal Church (§ XXVIII.1) and to the octave day of
      // the Epiphany and of Corpus Christi (§ XXIX.10)
      if (rank === 'Totum Duplex I classis' && /O\. ?P\.|S\. P\. N\.|Ordinis|Patrocinium S\. Thom/.test(e[0])) c.pv = PV.orderI;
      // a feast of the Lord of nine lessons takes a minor Sunday (§ XXIX.3), except within the privileged octaves
      if (t.kind === 'sunday' && t.pv === PV.sundayMinor && c.kind === 'feast' && c.pv >= 30 && c.pv < 80 && LORD.test(e[0])) c.pv = PV.lordOnSunday;
      out.push(c);
    });
    // the feasts of the place chosen in Options (Joseph, 2 Dec. 2026: "both calendars, same features"), as the Kalendarium
    // perpetuum orders them (M39 p. 14): "Festum Dedicationis Ecclesiae Cathedralis sub ritu Totius Duplicis I classis sine
    // octava secundum ordinationem Dioecesis celebrandum est. Item Festum Tituli Ecclesiae Cathedralis, et Festa solemnia
    // Patronorum principalium (et aeque principalium) Oppidi vel Civitatis, Dioecesis, Provinciae et Nationis". The days are
    // those of the yearly Ordo (data/kalendar60.js); its secondary patrons are not in the Missal's list and are not kept.
    placeFeasts(d, t).forEach(function (p) {
      // the same feast: by its Mass, or (where the Ordo names no Mass) by the Saint's name in the Kalendarium's title
      var nm = function (s) { return (s || '').toUpperCase().replace(/Æ/g, 'AE').replace(/[^A-Z ]/g, ' ').split(/\s+/).filter(function (w) { return w.length > 3 && !/^(PATRON|DIOE|ARCHI|BEATAE|SANCT|APOSTOL|VIRG|CONF)/.test(w); }); };
      var same = out.filter(function (c) { return (c.kind === 'feast' || c.kind === 'tfeast') && c.key && c.key === p.key; })[0] ||
        (!p.key ? out.filter(function (c) { return (c.kind === 'feast' || c.kind === 'tfeast') && c.key && nm(p.title).some(function (w) { return nm(c.title).indexOf(w) >= 0; }); })[0] : null);
      if (same) {
        if (!(same.pv >= PV.orderI)) { same.rank = 'Totum Duplex I classis'; same.pv = PV.orderI; }
        same.patron = same.patron || p.patron;
      } else out.push({kind: 'feast', key: p.key, title: p.title, rank: 'Totum Duplex I classis', pv: PV.orderI, md: mmdd(d), order: 99, note: '', patron: p.patron, place: true});
    });
    // the Title of the church of the house chosen: a Totum Duplex of the I class in that church, which takes its place in the
    // precedence of the day like the patrons above (Joseph, 2 Dec. 2026 evening: "Title of a House's own church: Totum Duplex
    // I class"; before, only an extra Mass of the day, Rubr. VII.1)
    var ht0 = houseTitle(d, t);
    if (ht0 && ht0.key) {
      var sameT = out.filter(function (c) { return (c.kind === 'feast' || c.kind === 'tfeast') && c.key === ht0.key; })[0];
      if (sameT) { if (!(sameT.pv >= PV.orderI)) { sameT.rank = 'Totum Duplex I classis'; sameT.pv = PV.orderI; } sameT.patron = sameT.patron || 'Title of the church'; }
      else out.push({kind: 'feast', key: ht0.key, title: ht0.title, rank: 'Totum Duplex I classis', pv: PV.orderI, md: mmdd(d), order: 99, note: '', patron: 'Title of the church', place: true});
    }
    return out;
  }
  // the place's days: the Dedication of the cathedral and the principal patrons (I class in the Ordo; "Patron. Second." and the
  // patrons of a continent are not in the Missal's list); a movable one (e.g. the Holy Family) by the key of the day
  var PLACE = OPTS.places || [];
  function placeLabel(s) {
    return /DEDICATIO/i.test(s) ? 'Dedication of the cathedral' : /CIVITAT/i.test(s) ? 'Patron of the city' : /CANAD|HELVET|CONF(Œ|OE)DERAT|NATION/i.test(s) ? 'Patron of the country'
      : /ARCHID|ARCHIDI/i.test(s) ? 'Patron of the archdiocese' : 'Patron of the diocese';
  }
  function placeFeasts(d, t) {
    var md = mmdd(d), out = [];
    PLACE.forEach(function (r) {
      var f = r[4] || {}, ti = r[1] || '';
      if (f.proEp || f.conv) return;
      var ded = /DEDICATIO ECCL\. (CO-)?CATHEDRAL/i.test(ti);
      var pat = r[2] === 'I' && /PATR/i.test(ti) && !/ECCL|UNIVERSITAT|PRIOR|Second|Sec\.|AMERIC/i.test(ti);
      if (!ded && !pat) return;
      if (r[0] === 'mov' ? !(f.mov && ((t.keys || []).indexOf(f.mov) >= 0 || (t.feast && t.feast.key === f.mov))) : r[0] !== md) return;
      out.push({key: ded ? 'Dedicatio' : (r[3] || (f.c && f.c[0]) || null), title: ded ? 'Dedicatio Ecclesiae Cathedralis' : ti, patron: placeLabel(ti)});
    });
    return out;
  }
  // the house chosen: the Title(s) of its church ("TIT. ECCL.", "CO-TIT. ECCL." in the Ordo). The Missal names the Title of
  // the church (Rubr. VI.3, VII.1-3, XIV) but gives it no rank, and keeps the Dedication of the Order's consecrated churches on
  // 22 October (Kalendarium, M39 p. 20: "In Ecclesiis consecratis: Dedicatio propriae Ecclesiae"): the Title is offered as a
  // Mass of the day (VII.1: "de eo in sua die permittitur una Missa in cantu"). Joseph, 2 Dec. evening: the Title is a Totum
  // Duplex of the I class (candidates() ranks it so); this offered Mass remains only when it is impeded
  function houseTitle(d, t) {
    var md = mmdd(d), out = null;
    if (!OPTS.convent) return null;
    PLACE.forEach(function (r) {
      var f = r[4] || {};
      if (f.conv !== OPTS.convent || !/TIT\.? ?ECCL|PATRON\. ECCL/i.test(r[1] || '')) return;
      if (r[0] === 'mov' ? !(f.mov && ((t.keys || []).indexOf(f.mov) >= 0 || (t.feast && t.feast.key === f.mov))) : r[0] !== md) return;
      out = {key: r[3] || (f.c && f.c[0]) || null, title: r[1]};
    });
    return out;
  }

  // ------------------------------------------------------------------ the year, with transfers
  var cache = {};
  function isSunday(d) { return d.getDay() === 0; }
  function computeRange(y) {
    if (cache[y]) return cache[y];
    var start = new Date(y - 1, 10, 15), end = new Date(y, 11, 31), res = {}, queue = [];
    for (var d = start; d <= end; d = addDays(d, 1)) {
      var cs = candidates(d), t = cs[0].t;
      // vigils falling on a Sunday are anticipated on the Saturday (Missal, 27 Jun.: "Si hodie sit Sabbatum, Missa dicitur
      // de Vigilia anticipata"; 14 Aug.: "Si sequens Vigilia Assumptionis anticipetur Sabbato")
      cs = cs.filter(function (c) { return !(c.kind === 'vigil' && isSunday(d)); });
      if (d.getDay() === 6) candidates(addDays(d, 1)).forEach(function (c) { if (c.kind === 'vigil') { c.anticipated = true; cs.push(c); } });
      // All Souls on a Sunday goes to the Monday
      cs = cs.filter(function (c) { if (c.allSouls && isSunday(d)) { queue.push({c: c, from: iso(d), keepPv: true}); return false; } return true; });
      // the Mass of the Sunday within the octave of Christmas, when the Sunday is 25-28 December, is said on the 30th
      // (Missal p. 28: "ejus Officium transferatur in diem 30 Decembris")
      if (mmdd(d) === '1230') {
        var y0 = d.getFullYear(), s = [25, 26, 27, 28].filter(function (x) { return new Date(y0, 11, x).getDay() === 0; });
        if (s.length) cs.push({kind: 'temporal', key: 'Nat1', title: 'Dominica infra Octavam Nativitatis', rank: '', pv: 71, t: t, resumed: true});
      }
      // transferred feasts waiting for a free day: a day without a feast of the I or II class or a privileged day, and
      // not a Sunday (St Joseph to Monday 20 Mar. 1944; St Vincent Ferrer from Holy Wednesday to 17 Apr.; Catherine de'
      // Ricci from Sexagesima to 14 Feb.)
      var top = Math.max.apply(null, cs.map(function (c) { return c.pv; }));
      // "in proximiorem insequentem diem, quae libera sit ab alio Festo Toto Duplici I et II classis, a Dominica occurrenti,
      // a Vigilia privilegiata, et ab aliis Officiis, quae hujusmodi Festa respective excludant" (Brev. 1924, § XXIX.4)
      queue.sort(function (a, b) { return b.c.pv - a.c.pv; });
      if (queue.length && !isSunday(d) && top < 80 && !(t.kind === 'vigil') && queue[0].c.pv > top) {
        var q = queue.shift(); q.c.transferredFrom = q.from; cs.push(q.c);
      }
      cs.sort(function (a, b) { return b.pv - a.pv || (a.kind === 'temporal' ? -1 : 0) || (a.order || 0) - (b.order || 0); });
      var win = cs[0];
      // Totum Duplex I and II classis impeded: transferred (Rubr. VII.4 and the Ordo); lesser feasts commemorated
      cs.slice(1).forEach(function (c) {
        // a Totum Duplex I or II classis impeded is transferred, and is not commemorated on the day it leaves (Ordo 1944,
        // 13 Feb. Sexagesima, 19 Mar. Laetare, 5 Apr. Holy Wednesday: "2-a et 3-a Or. ut in Missali" / "Dom. I. Quadrag.")
        if ((c.kind === 'feast') && c.pv >= 80 && !c.transferredFrom) { c.transferring = true; queue.push({c: c, from: iso(d)}); }
        if (c.transferredFrom && c !== win) queue.unshift({c: c, from: c.transferredFrom});
      });
      res[iso(d)] = {date: new Date(d), cands: cs, win: win, t: t};
    }
    markResumptions(res);
    markAnticipated(res, y);
    cache[y] = res;
    return res;
  }
  // the Homily of an impeded Sunday is read within its week on the least solemn vacant day (the earlier, if equal): Tota
  // Duplicia communia and below without a proper Homily or Responsories, all octaves, and ferias without a Homily of their
  // own (Brev. 1924, § VII.2); on that day the Missal resumes the Sunday's Mass (Rubr. III.3-4). Not resumed: the Sunday
  // before the Ascension impeded by a feast of the I or II class or of the Lord (§ VII.6), the Vigil of Christmas on a
  // Sunday (§ VII.1), the Sundays of 25-28 December (30 Dec., p. 28) and of 1-6 January (§ XXIX.3).
  function solemnityForHomily(o, d) {
    var w = o.win, t = o.t;
    // a free Saturday has the Office of Our Lady, given up only when the Homily can be read on no other day (§ XXI.1)
    if (w.kind === 'temporal') return t.kind === 'feria' && !t.ownMass && !o.cands.some(function (c) { return c.kind === 'vigil'; }) && t.pv < 85 ? (d.getDay() === 6 && bvmSaturday(o, d) ? 10 : 0) : null;
    if (w.kind === 'octave') return 1;
    if (w.kind === 'octday') return w.pv >= 79 ? 6.5 : 2;
    if (w.kind === 'feast') {
      if (w.pv >= 80 || NOT_VACANT[w.md]) return null;   // a vigil under a feast does not prevent it (Ordo 1944, 9 Aug.)
      return {'Tres Lectiones': 2, 'Simplex': 3, 'Semiduplex': 4, 'Duplex': 5, 'Totum Duplex': 6}[w.rank];
    }
    return null;
  }
  function markResumptions(res) {
    Object.keys(res).forEach(function (k) {
      var o = res[k], d = o.date, t = o.t;
      if (!isSunday(d) || t.kind !== 'sunday' || o.win.kind === 'temporal' || t.pv >= PV.sundayI) return;
      var md = mmdd(d);
      // Rubr. III.4 (p. 47): "Item Missa Dominicae IV post Oct. Paschae impeditae ipsa die Dominica dicitur extra Chorum";
      // "Similiter Missa Dominicae, cujus Homilia infra hebdomadam legi nequit, dicitur ipsa die Dominica extra Chorum" (below,
      // when no day of the week is vacant). day() adds that Mass (and Advent IV under the Vigil of Christmas).
      if (/^(Nat1|Nat2|Epi1|Pent1|Dec24|Adv4)$/.test(t.key) && (md === '1224' || t.key !== 'Adv4')) return;
      if ((md >= '1225' && md <= '1228') || (md >= '0101' && md <= '0106')) return;
      if (t.key === 'Pasc5') { o.extraChorum = true; return; }
      if (o.win.kind === 'tfeast' && o.win.key === t.key) return;
      var best = null;
      for (var j = 1; j < 7; j++) {
        var z = res[iso(addDays(d, j))];
        if (!z) break;
        var sc = solemnityForHomily(z, z.date);
        // Saturday only when no other day of the week is vacant (§ XXI.1: then no Office of Our Lady)
        if (sc != null && (best == null || sc < best.sc)) best = {o: z, sc: sc};
      }
      if (best) best.o.resume = {key: t.key, from: k};
      else o.extraChorum = true;
    });
  }
  // A Sunday after the Octave of the Epiphany that has no Sunday of its own in January and cannot be resumed after the
  // Octave of Trinity is anticipated. Missale O.P. 1939, p. 39 (before Dominica I post Oct. Epiphaniae): "Si vero Dominica
  // Septuagesimae venerit Dominica prima, aut ij. aut iij. post Octavam Epiphaniae; nec tot supersint Dominicae eodem anno a
  // Dominica xxj. post Octav. Trinit. ad ultimam exclusive, ut illis earum omnium, quae post Octav. Epiphaniae omissae fuerant
  // ... Officia resumantur: tunc Missa Dominicae primae, aut ij. et iij. post Octav. Epiphaniae dicatur prima vacante die earum,
  // quae erunt inter diem Octavam Epiphaniae, et Dominicam Septuagesimae illo anno." Rubr. gen. III.4 (p. 47): "Idem fiat
  // (etiam omissa Homilia) de Missa alicujus Dominicae, quae post Oct. Epiphaniae vel Trinitatis resumi nequit, cujus tamen
  // Evangelium legitur in fine omnium Missarum, in quibus de tali Dominica facta fuerit Memoria": that day is kept as a day of
  // resumption (one or two conventual Masses, private Masses of the day with a Memoria of the Sunday or of the Sunday with a
  // Memoria of the day), and the Sunday's Gospel ends every Mass that commemorates it (XVI.2, p. 55, "Dominicae anticipatae").
  // (The Trinity side never arises: the Missal always has at least 22 Sundays after the Octave of Trinity, and the 22nd is
  // always said last, p. 305.) A vacant day is one on which an impeded Sunday's Mass could be resumed (solemnityForHomily),
  // not already taken by a resumption; Our Lady's Saturday only if no other day is vacant. Keys: the Roman count (Epi2 = the
  // Missal's "Dominica prima post Oct. Epiphaniae").
  function markAnticipated(res, y) {
    var had = {}, E = easter(y), sept = addDays(E, -63);
    Object.keys(res).forEach(function (k) {
      var o = res[k];
      if (o.date.getFullYear() !== y || !isSunday(o.date)) return;
      (o.t.keys || []).forEach(function (x) { var m = /^Epi([2-6])r?$/.exec(x); if (m) had[m[1]] = 1; });
    });
    [2, 3, 4, 5, 6].filter(function (n) { return !had[n] && MASSES['Epi' + n]; }).forEach(function (n) {
      var first = null, sat = null;
      for (var d = new Date(y, 0, 14); d < sept && !first; d = addDays(d, 1)) {
        var z = res[iso(d)];
        if (!z || isSunday(d) || z.resume) continue;
        var sc = solemnityForHomily(z, d);
        if (sc == null) continue;
        if (sc === 10) { if (!sat) sat = z; continue; }
        first = z;
      }
      var at = first || sat;
      if (at) at.resume = {key: 'Epi' + n, from: null, anticipated: true};
    });
  }

  // ------------------------------------------------------------------ the day
  function officeOf(d) { var r = computeRange(d.getFullYear()); return r[iso(d)]; }

  function weekStart(d) { return addDays(d, -d.getDay()); }
  // is d a free feria (no feast of three lessons or above, no octave, no feria or vigil with its own Mass)?
  function freeFeria(o) {
    var w = o.win, t = o.t;
    if (o.resume) return false;
    if (w.kind !== 'temporal' || t.kind !== 'feria') return false;
    if (t.ownMass || t.pv > PV.feriaMajor || o.cands.some(function (c) { return c.kind === 'vigil'; })) return false;
    return !o.cands.some(function (c) { return c !== w && c.pv >= 20 && c.kind !== 'temporal'; });
  }
  function bvmSaturday(o, d) {
    // the Office of Our Lady on Saturday: on a free Saturday outside Advent and Lent, Ember days, vigils and octaves
    // (Ordo 1944, 9 Sept.: Offic. B.M.V. in Sabbato over St Gorgonius, Tres Lectiones; every Saturday with a Simplex
    // or higher feast has the feast with a commemoration of Our Lady)
    // (Brev. 1924, § XXI.1: every Saturday except in Lent, on Ember days, within octaves and on octave days, on Simplex feasts
    // and above, on vigils with a Mass of their own, and when the Sunday Homily can be read on no other day)
    if (d.getDay() !== 6 || o.resume) return false;
    var t = o.t;
    if (t.season === 'quad' || t.season === 'pass' || t.ember || /^(5a|Quad|Pasc0|Pent0)/.test(t.key) || t.key === 'Pasc6s' || t.key === 'Dec24') return false;
    if (o.cands.some(function (c) { return c.kind === 'vigil' || ((c.kind === 'octave' || c.kind === 'octday') && c.pv >= 20); })) return false;
    return o.win.pv < 30;
  }
  // the week's Mass for the dead (Rubr. VI.2): the first day of the week not impeded by a feast of three lessons or
  // above, an octave, a feria or vigil with its own Mass, or a resumed Sunday; not in the weeks of All Souls, Easter,
  // Pentecost, Holy Week, Christmas or of the Order's four Anniversaries
  var annivCache = {};
  function anniversaries(y) {
    if (annivCache[y]) return annivCache[y];
    var out = {}, r = computeRange(y);
    Object.keys(KAL).forEach(function (md) {
      KAL[md].forEach(function (e) {
        if (e[1] !== 'Novem Lectiones') return;
        // sung on their day unless it is a Sunday, a holy day, a privileged feria, vigil or octave, or a feast of the I
        // or II class; then on the next day not so impeded (Rubr. VI.2)
        var d = new Date(y, +md.slice(0, 2) - 1, +md.slice(2));
        for (var k = 0; k < 10; k++) {
          var o = r[iso(d)];
          if (!o) break;
          if (!isSunday(d) && o.win.pv < 80 && !(o.t.pv >= 85)) break;
          d = addDays(d, 1);
        }
        out[iso(d)] = {key: e[2], title: e[0], md: md};
      });
    });
    annivCache[y] = out;
    return out;
  }
  // the weeks without the Mass for the dead (Rubr. VI.2: All Souls, Easter, Pentecost, Holy Week, Christmas, the Anniversaries)
  function requiemExempt(ws) {
    for (var k = 0; k < 7; k++) {
      var x = addDays(ws, k), E = easter(x.getFullYear()), f = diffDays(x, E), md = mmdd(x);
      if (anniversaries(x.getFullYear())[iso(x)]) return true;
      if ((f >= -7 && f <= 6) || (f >= 49 && f <= 55) || md === '1102' || md === '1225') return true;
    }
    return false;
  }
  function requiemDay(d) {
    var ws = weekStart(d);
    if (requiemExempt(ws)) return null;
    for (var j = 1; j < 7; j++) {
      var z = addDays(ws, j), o = officeOf(z);
      if (o && freeFeria(o) && !bvmSaturday(o, z)) return iso(z);
    }
    return null;
  }
  // Rubr. VI.2: "Quod si Missa de Requiem ob continuas Festivitates vel dies supra relatos infra hebdomadam celebrari non
  // possit, tunc alia hebdomadae die, minus solemni, in Missa conventuali ... additur Oratio Omnipotens pro Vivis et
  // Defunctis post Orationes a Rubricis praescriptas": the least solemn weekday (the lowest rank; the first if equal)
  function omnipotensDay(d) {
    var ws = weekStart(d);
    if (requiemExempt(ws) || requiemDay(d)) return null;
    var best = null, bp = Infinity;
    for (var j = 1; j < 7; j++) {
      var z = addDays(ws, j), o = officeOf(z);
      if (o && o.win && o.win.pv < bp) { bp = o.win.pv; best = iso(z); }
    }
    return best;
  }

  // ------------------------------------------------------------------ the Masses for the dead and the votive Masses of the day
  // Missale O.P. 1939, Rubricae generales (printed pages): V De Missis votivis (pp. 48-49), VI De Missis Defunctorum (pp. 49-50),
  // IX.2 Gloria (p. 51), X.1 g (p. 52), XII De Oratione in Missis Defunctorum (pp. 52-53), XIII.9 Sequentia pro Mortuis (p. 53),
  // XIV Credo (pp. 53-54), XV.2 Praefatio (p. 54); Missae votivae (p. 39*); the votive Mass of the Sacred Heart (p. 44*).
  // Each rule: {ok, why, cite, q (the Missal's words), href (rubrics.html anchor)}; the panel is drawn by js/app.js.
  var PRIV_OCT39 = /^(Epi|CorpusChristi|Asc|SCJ|Dec25|Pasc0|Pent0)/;
  // the feasts of precept (CIC 1917 can. 1247 § 1; "licet suppressum": kept here even where the obligation is lifted)
  var PRAECEPTI39 = {'1225': 1, '0101': 1, '0106': 1, '0319': 1, '0629': 1, '0815': 1, '1101': 1, '1208': 1};
  // the primary feasts of the I class of the universal Church (Rubr. VI.3): the Missal gives no list; these are the I class
  // feasts of the Kalendarium (pp. 14-21) whose object is the mystery or the Saint's own day (question for Joseph)
  var PRIMARIA39 = /^(Dec25_[123]|Epi|Pasc0|Asc|Pent0|Pent1|CorpusChristi|SCJ|ChristusRex|S0319|S0325|S0624|S0629|S0701|S0815|S0929|S1101|S1208)$/;
  function dayFacts(d, o, office) {
    var t = o.t, cs = o.cands, win = o.win, md = mmdd(d), f = diffDays(d, easter(d.getFullYear()));
    var x = {md: md, f: f, sunday: d.getDay() === 0, resumed: !!(o.resume || win.resumed), triduum: /^Quad6[hfs]$/.test(t.key)};
    x.privFeria = t.key === '5aw' || /^Quad6[mtwhfs]$/.test(t.key);
    x.privVigil = /^(Dec24|Jan5a|Pasc6s)$/.test(t.key);
    x.privOct = /^(Pasc0|Pent0)[mtwhfs]$/.test(t.key) || cs.some(function (c) { return (c.kind === 'octave' || c.kind === 'octday') && PRIV_OCT39.test(c.key || ''); });
    x.vigil = x.privVigil || t.key === 'AscVig' || cs.some(function (c) { return c.kind === 'vigil'; });
    // an octave day "solemn, simple or of three lessons, even if only commemorated" (V.2, VI.8); not the octave day of an
    // octave "solius Memoriae" (St Laurence, St Augustine, St Andrew: Kalendarium "oct=solius Memoriae"), not in those lists
    var memOct = kalOf(addDays(d, -7)).some(function (e) { return /oct=solius/.test(e[3] || ''); });
    x.octday = cs.some(function (c) { return c.kind === 'octday' || (/^Octava /.test(c.title || '') && !memOct); });
    var rk = office.rank || '';
    // (the days of the Time of the I class: Christmas, Easter and Pentecost with their Monday and Tuesday; not the privileged
    // ferias, t.pv 99, nor the Triduum, counted with them)
    x.cls1 = /(^|[^I])I classis/.test(rk) || (office.kind === 'temporal' && (t.pv === 98 || t.pv === 100) && !x.triduum);
    x.cls2 = /II classis/.test(rk);
    x.duplex = /Duplex/.test(rk) && !/Semiduplex/.test(rk) || (office.kind === 'octday' && office.pv >= 79);
    x.praecepti = !!PRAECEPTI39[md] || f === 39 || f === 60;   // and the Ascension and Corpus Christi
    x.allSouls = !!win.allSouls;
    x.lent = t.season === 'quad' || t.season === 'pass';
    return x;
  }
  function hum(s) {
    var p = s.split('-'), z = new Date(+p[0], +p[1] - 1, +p[2]);
    return ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'][z.getDay()] + ' ' + (+p[2]) + ' ' + ['Jan.', 'Feb.', 'Mar.', 'Apr.', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.'][z.getMonth()];
  }
  function no(why, cite, q, href) { return {ok: false, why: why, cite: cite, q: q, href: href}; }
  function yes(why, cite, q, href) { return {ok: true, why: why, cite: cite, q: q, href: href}; }
  // the reason a day is "impeded" for the Masses of Rubr. VI.5-7 (p. 50): "dummodo non occurrat Dominica, aut Festum de
  // praecepto, licet suppressum, Commemoratio Omnium Fidelium Defunctorum, Totum Duplex I vel II classis, etiam translatum,
  // aut aliqua ex Feriis, Vigiliis vel Octavis privilegiatis"
  function impeded5(x, noAllSouls) {
    return x.sunday ? 'a Sunday' : x.praecepti ? 'a feast of precept (even where the obligation is lifted)'
      : (x.allSouls && !noAllSouls) ? 'All Souls' : x.cls1 ? 'a day of the I class' : x.cls2 ? 'a feast of the II class'
      : x.privFeria ? 'a privileged feria' : x.privVigil ? 'a privileged vigil' : x.privOct ? 'within a privileged octave' : '';
  }
  function requiemRules39(d, o, office, place) {
    var x = dayFacts(d, o, office), r = {calendar: 1939}, t = o.t;
    // VI.3 (p. 49): the funeral Mass
    var funeralBar = x.triduum ? (t.key === 'Quad6f' ? 'Good Friday: no Mass but that of the Presanctified' : t.key === 'Quad6h' ? 'Maundy Thursday: "Fratres privatas Missas non celebrent" (p. 160)' : 'Holy Saturday: only the Mass of the Vigil')
      : PRIMARIA39.test(office.key || '') && office.kind !== 'octave' && office.kind !== 'octday' && !(office.kind === 'temporal' && t.kind === 'feria') ? 'a primary feast of the I class of the universal Church'
      : office.key === 'S0804' ? 'the feast of the holy Founder of the Order'
      : office.patron && /^Patron/.test(office.patron) ? 'the feast of the principal patron of the place'
      : place && place.title ? 'the Title of the church (in this church)' : '';
    r.funeral = funeralBar ? no(funeralBar + '; it may be moved to the nearest following day not so impeded', 'Rubr. gen. VI.3, p. 49',
        'Haec vero prohibetur in Totis Duplicibus I classis primariis universalis Ecclesiae, exceptis Feriis II et III post Pascha et Pentecostes ..., in Festis Dedicationis ac Tituli Ecclesiae ipsius in qua funus agi deberet, necnon Patroni principalis loci, et pro Religiosis Institutis, in Festis Tituli aut Sancti Fundatoris', 'tit-vi-3')
      : yes(x.allSouls ? 'today the first Mass of All Souls, with the prayer for this dead person added under one conclusion (VI.3; XII.9)'
          : 'sung, or for the poor read' + (office.key === 'Dedicatio' && mmdd(d) === '1022' ? '; not in a consecrated church, which keeps its Dedication today' : '') + '; not on the Dedication or Title of the church, nor the feast of the principal patron of the place',
        'Rubr. gen. VI.3, p. 49', 'permittitur unica Missa cantata vel etiam, pro pauperibus, lecta pro die obitus', 'tit-vi-3');
    var bar5 = impeded5(x);
    // VI.4 (p. 49): the private Masses on the day of a solemn funeral
    r.funeralPriv = !r.funeral.ok || bar5 ? no(r.funeral.ok ? bar5 : 'no funeral Mass today', 'Rubr. gen. VI.4, p. 49', 'nisi occurrat Officium Missas Defunctorum sequenti numero indicatas impediens', 'tit-vi-4')
      : yes('where the funeral is held solemnly and the Mass is applied for the dead person', 'Rubr. gen. VI.4, p. 49', 'ipsa die dici possunt Missae privatae de Requiem pro die obitus', 'tit-vi-4');
    // VI.5 (p. 50): the 3rd, 7th, 30th day, the anniversary, after news of the death
    r.third = bar5 ? no(bar5 + '; it may be anticipated or moved to the nearest day not impeded, if sung', 'Rubr. gen. VI.5, p. 50',
        'dummodo non occurrat Dominica, aut Festum de praecepto, licet suppressum, Commemoratio Omnium Fidelium Defunctorum, Totum Duplex I vel II classis, etiam translatum, aut aliqua ex Feriis, Vigiliis vel Octavis privilegiatis', 'tit-vi-5')
      : yes('one Mass, sung or read', 'Rubr. gen. VI.5, p. 50', 'In die autem III, VII, XXX et anniversaria ab obitu vel depositione Defunctorum, et opportuniori die post acceptum mortis nuntium, in qualibet Ecclesia permittitur unica Missa pro Defuncto', 'tit-vi-5');
    // VI.6 (p. 50): founded anniversaries, the yearly Mass for the dead of a society; the octave of All Souls (sung)
    var as = d.getFullYear(), soulsDay = new Date(as, 10, 2); if (soulsDay.getDay() === 0) soulsDay = new Date(as, 10, 3);
    var oct = diffDays(d, soulsDay);
    r.founded = bar5 ? no(bar5, 'Rubr. gen. VI.6, p. 50', 'Idem servatur pro unica Missa cantata in Anniversariis quae extra diem obitus ex fundatione celebrentur', 'tit-vi-6')
      : yes('one sung Mass', 'Rubr. gen. VI.6, p. 50', 'Idem servatur pro unica Missa cantata in Anniversariis quae extra diem obitus ex fundatione celebrentur, vel quae pro omnibus Defunctis alicujus coetus semel quolibet anno habentur', 'tit-vi-6');
    if (oct >= 0 && oct <= 7) r.soulsOctave = bar5 && !x.allSouls ? no(bar5, 'Rubr. gen. VI.6, p. 50', 'quae tamen Missae extra octiduum ipsum anticipari et transferri nequeunt', 'tit-vi-6')
      : yes('sung, for the devotion of the faithful, within the eight days from All Souls', 'Rubr. gen. VI.6, p. 50', 'pro Missis quae per octiduum, a Commemoratione Omnium Fidelium Defunctorum inclusive computandum, pro fidelium pietate pariter in cantu peraguntur', 'tit-vi-6');
    // VI.7 (p. 50): the church or chapel of a cemetery (All Souls is not among its exceptions)
    var bar7 = impeded5(x, true);
    r.cemetery = bar7 ? no(bar7, 'Rubr. gen. VI.7, p. 50', 'dummodo non occurrat Dominica, aut Festum de praecepto, licet suppressum, Totum Duplex I vel II classis, etiam translatum, aut aliqua ex Feriis, Vigiliis vel Octavis privilegiatis', 'tit-vi-7')
      : yes('the Masses said there may be of Requiem', 'Rubr. gen. VI.7, p. 50', 'Missae quae inibi celebrari permittuntur, possunt esse de Requiem', 'tit-vi-7');
    // VI.8 (p. 50): the daily Masses for the dead ("quotidianae"), sung and read
    var sungBar = x.allSouls ? 'All Souls, which has its own three Masses (VI.1)' : x.duplex ? 'a feast Totum Duplex or Duplex' : (x.sunday || x.resumed) ? 'a Sunday (or its Mass resumed)' : x.privFeria ? 'a privileged feria' : x.privVigil ? 'a privileged vigil' : x.privOct ? 'within a privileged octave' : '';
    r.dailySung = sungBar ? no(sungBar, 'Rubr. gen. VI.8, p. 50', 'permittuntur singulis diebus in quibus non fiat Officium Totum Duplex vel Duplex, neque occurrat Dominica, licet resumpta vel quoad Missam translata, aut aliqua ex Feriis, Vigiliis vel Octavis privilegiatis', 'tit-vi-8')
      : yes('sung', 'Rubr. gen. VI.8, p. 50', 'Missae quotidianae Defunctorum quae celebrantur in cantu, permittuntur singulis diebus in quibus non fiat Officium Totum Duplex vel Duplex', 'tit-vi-8');
    // read: only on Semiduplex, Simplex, within solemn and simple octaves, the Friday after the octave of the Ascension, the
    // major ferias of Advent, Our Lady on Saturday, three lessons and the minor ferias; not on privileged octaves, Ember days,
    // Rogations, 17-23 Dec., vigils, octave days, a resumed Sunday; in Lent only the first free day of the week
    var rk = office.rank || '', kindOk = /^(Semiduplex|Simplex|Tres Lectiones)$/.test(rk) || office.kind === 'bvmSat' || office.kind === 'octave'
      || (office.kind === 'temporal' && t.kind === 'feria');
    var lowBar = x.allSouls ? 'All Souls, which has its own three Masses (VI.1)' : !kindOk ? (x.sunday ? 'a Sunday' : x.duplex ? 'a feast Totum Duplex or Duplex' : office.kind === 'vigil' ? 'a vigil' : 'not a Semiduplex, Simplex, feast of three lessons, day within an octave or feria')
      : x.privOct ? 'within a privileged octave' : t.ember ? 'an Ember day' : t.rogation ? 'a Rogation day' : (x.md >= '1217' && x.md <= '1223') ? 'a feria of the great Antiphons (17-23 Dec.)'
      : x.vigil ? 'a vigil' : x.octday ? 'an octave day' : x.resumed ? 'the Mass of an impeded Sunday is to be resumed' : x.privFeria ? 'a privileged feria' : '';
    if (!lowBar && x.lent) { var lf = lentFirstFree(d); if (lf !== iso(d)) lowBar = 'in Lent only on the first free day of the week' + (lf ? ' (this week ' + hum(lf) + ')' : ''); }
    r.dailyLow = lowBar ? no(lowBar, 'Rubr. gen. VI.8, p. 50', 'Missae vero quotidianae Defunctorum sine cantu, iis tantum permittuntur diebus in quibus fiat Festum Semiduplex, Simplex, de die infra Octavam solemnem et simplicem, de Feria VI post Octavam Ascensionis, de Feria majori Adventus, de sancta Maria in Sabbato, de Festo trium Lectionum et de Feria minori per annum', 'tit-vi-8')
      : yes('read', 'Rubr. gen. VI.8, p. 50', 'Missae vero quotidianae Defunctorum sine cantu, iis tantum permittuntur diebus in quibus fiat Festum Semiduplex, Simplex, de die infra Octavam solemnem et simplicem, ... de Feria majori Adventus, de sancta Maria in Sabbato, de Festo trium Lectionum et de Feria minori per annum', 'tit-vi-8');
    // VI.2 (p. 49): the week's conventual Mass for the dead, and the Order's four Anniversaries
    var rq = requiemDay(d), om = omnipotensDay(d), an = anniversaries(d.getFullYear())[iso(d)];
    r.weekly = rq === iso(d) ? yes('today, the first day of the week not impeded', 'Rubr. gen. VI.2, p. 49', 'Prima die cujusque hebdomadae non impedita ... semper loco Missae conventualis de die celebranda est Missa pro Defunctis', 'tit-vi-2')
      : no(rq ? 'this week on ' + hum(rq) : (requiemExempt(weekStart(d)) ? 'not this week (the week of All Souls, Easter, Pentecost, Holy Week, Christmas or an Anniversary of the Order)' : 'no free day this week') + (om ? '; the prayer Omnipotens is added on ' + hum(om) : ''),
        'Rubr. gen. VI.2, p. 49', 'Haec tamen Missa omittatur infra hebdomadam in qua Omnium Fidelium Defunctorum Commemorationem universa celebrat Ecclesia, et infra hebdomadam Paschae et Pentecostes, ac infra hebdomadam Sanctam et illam in qua incidit Nativitas D. N. J. C.', 'tit-vi-2');
    r.weekly.date = rq; r.omnipotens = om;
    if (an) r.anniversary = {key: an.key, title: an.title};
    r.allSouls = x.allSouls;
    // VI.9 (p. 50): in churches with one Mass only
    r.oneMass = x.md === '0202' ? 'the Purification, if the candles are blessed' : t.key === '5aw' ? 'Ash Wednesday, if the ashes are blessed'
      : t.key === 'Quad6' ? 'Palm Sunday, if the palms are blessed' : t.key === 'Pasc6s' ? 'the Vigil of Pentecost, if the font is blessed'
      : t.rogation ? 'the Litanies, if the procession is held' : '';
    return r;
  }
  // in Lent the read daily Mass for the dead only on "prima tantum die cujusque hebdomadae libera, in qua nempe, extra Quatuor
  // Tempora et Vigilias, fiat de Festo Semiduplici vel Simplici aut de Feria non privilegiata" (VI.8)
  function lentFirstFree(d) {
    var ws = weekStart(d);
    for (var j = 1; j < 7; j++) {
      var z = addDays(ws, j), o = officeOf(z);
      if (!o) continue;
      var w = o.win, t = o.t;
      if (t.ember || t.key === '5aw' || /^Quad6/.test(t.key) || o.cands.some(function (c) { return c.kind === 'vigil'; })) continue;
      if (/^(Semiduplex|Simplex)$/.test(w.rank || '') || (w.kind === 'temporal' && t.kind === 'feria')) return iso(z);
    }
    return null;
  }
  // the first Friday of the month: the votive Mass of the Sacred Heart (Missal p. 44*)
  function votiveRules39(d, o, office, res) {
    var x = dayFacts(d, o, office), t = o.t, v = {calendar: 1939}, dow = d.getDay(), rk = office.rank || '';
    // V.1 (p. 48) and the Missae votivae (p. 39*): the Order's votive Mass of the week, for the conventual Mass
    var weekOk = office.kind === 'temporal' && t.kind === 'feria' && !t.ownMass && t.season !== 'adv' && !x.lent && !t.ember && !t.rogation && !x.vigil && !x.resumed && requiemDay(d) !== iso(d) && !anniversaries(d.getFullYear())[iso(d)];
    var WK = {2: 'Tuesday: of our holy Father Dominic', 3: 'Wednesday: of St Thomas Aquinas (the Mass of 7 March)', 4: 'Thursday: of the Blessed Sacrament, or of Christ the High and Eternal Priest',
      5: 'Friday: of the Holy Cross, or for the brethren who died this year, or of St Vincent (once a month), or another by the custom of the Province, in the ferial rite',
      6: 'Saturday: of Our Lady, as the season requires, if her votive Office was said'};
    v.weekly = dow === 6 && office.kind === 'bvmSat' ? yes(WK[6], 'Rubr. gen. V.1, p. 48', 'Sabbato dicitur Missa votiva de B. Maria V. pro tempore, si Officium votivum de ipsa actum fuerit', 'tit-v-1')
      : !weekOk || !WK[dow] || dow === 6 ? no(!WK[dow] ? (dow === 0 ? 'a Sunday' : 'none is assigned to Monday') : dow === 6 ? 'Our Lady\'s Office is not said today' : 'today is not a lesser feria free of the Sunday\'s Mass and of the Mass for the dead (Advent, Lent, Ember days, Rogations and vigils excepted)',
        'Rubr. gen. V.1, p. 48; Missal p. 39*', 'Singulis per hebdomadam diebus, quando fit Officium de Feria (exceptis Feriis Adventus, Quadragesimae, Quatuor Temporum, Rogationum et Vigiliarum) et primo resumenda non sit Missa Dominicae impedita, neque dicenda Missa conventualis Defunctorum', 'tit-v-1')
      : yes(WK[dow], 'Rubr. gen. V.1, p. 48; Missal p. 39*', 'pro Missa conventuali dici potest una ex sequentibus: Feria III de S. P. N. Dominico ... Feria IV de S. Thoma Aquin., die 7 Martii. Feria V de SS. Sacramento, vel de D. N. Jesu Christo Summo et Aeterno Sacerdote', 'tit-v-1');
    v.weekly.dow = dow;
    // V.2 (p. 48): private votive Masses, read
    var pBar = x.duplex ? 'a feast Totum Duplex or Duplex' : (x.sunday || x.resumed) ? 'a Sunday (or its Mass resumed)' : x.privOct ? 'within a privileged octave'
      : t.ember ? 'an Ember day' : (x.md >= '1217' && x.md <= '1223') ? 'a feria of Advent from 17 to 23 December'
      : (x.f >= -46 && x.f <= -4) ? 'Lent, from Ash Wednesday to Wednesday of Holy Week' : x.triduum ? 'the Sacred Triduum'
      : (t.rogation || res.masses.some(function (m) { return m.key === 'Litaniis'; })) ? 'a Rogation day' : (x.vigil || office.kind === 'vigil') ? 'a vigil'
      : x.octday ? 'an octave day (even if only commemorated)' : x.cls1 || x.cls2 ? 'a feast of the I or II class' : office.kind === 'tfeast' ? 'a feast of the Lord' : '';
    v.privata = pBar ? no(pBar, 'Rubr. gen. V.2, p. 48', 'Missae votivae privatae sine cantu prohibentur in omnibus Officiis Totis Duplicibus, et Duplicibus, in Dominicis, licet resumptis vel quoad Missam translatis, per Octavas privilegiatas, in Feriis Quatuor Temporum, in Feriis Adventus a die 17 ad 23 Decembris inclusive occurrentibus, in Feriis Quadragesimae a die Cinerum et Passionis ad Feriam IV Majoris Hebdomadae inclusive, diebus Rogationum, in Vigiliis, et in diebus octavis', 'tit-v-2')
      : yes('read, for a reasonable cause', 'Rubr. gen. V.2, p. 48', 'legi tantum possunt, ex rationabili tamen causa, in Festis Semiduplicibus, Simplicibus, diebus infra Octavas non privilegiatas, Feria VI post Octavam Ascensionis, Festis trium Lectionum et Feriis superius non exceptis', 'tit-v-2');
    // V.8 (p. 49): sung votive Masses, not for a grave cause
    var sBar = x.duplex ? 'a feast Totum Duplex or Duplex' : (x.sunday || x.resumed) ? 'a Sunday (or its Mass resumed)' : x.privFeria ? 'a privileged feria' : x.privVigil ? 'a privileged vigil' : x.privOct ? 'within a privileged octave' : x.cls1 || x.cls2 ? 'a feast of the I or II class' : '';
    v.cantata = sBar ? no(sBar, 'Rubr. gen. V.8, p. 49', 'permittuntur singulis diebus liberis ab Officio Toto Duplici, Duplici, a Dominicis quibusvis licet resumptis vel quoad Missam translatis, et ab aliqua ex Feriis, Vigiliis aut Octavis privilegiatis', 'tit-v-8')
      : yes('sung', 'Rubr. gen. V.8, p. 49', 'Missae votivae in cantu, quamvis non sint pro re gravi et publica simul causa, permittuntur singulis diebus liberis ab Officio Toto Duplici, Duplici', 'tit-v-8');
    // its Gloria as a private votive Mass, by the rite of the day (IX.2: "Missae votivae privatae ... conformantur ritui diei";
    // Joseph, 2 Dec. evening)
    v.cantata.gloria = 'privata';
    // V.4 (p. 48): the solemn votive Mass "pro re gravi et publica simul causa"
    var sunI = x.sunday && (t.pv >= PV.sundayI);
    var gBar = sunI ? 'a Sunday of the I class' : /^(Dec24|Pasc6s)$/.test(t.key) ? 'the Vigil of ' + (t.key === 'Dec24' ? 'Christmas' : 'Pentecost') : x.privFeria ? 'a privileged feria'
      : x.cls1 ? 'a day Totum Duplex of the I class' : x.allSouls ? 'All Souls' : '';
    // its Memoria is forbidden on All Souls and on the primary I class feasts of the Lord of the universal Church, except
    // Easter and Whit Monday and Tuesday
    var lordI = /^(Dec25_[123]|Epi|Pasc0|Asc|Pent0|Pent1|CorpusChristi|SCJ|ChristusRex|S0701)$/.test(office.key || '');
    v.gravis = gBar ? no(gBar + (x.allSouls || lordI ? '' : '; its prayer is added under one conclusion to the sung Mass of the day'), 'Rubr. gen. V.4, p. 48',
        'permittitur singulis diebus, extra Dominicas I classis, Vigilias Nativitatis Domini et Pentecostes, Ferias privilegiatas, Tota Duplicia I classis et Commemorationem Omnium Fidelium Defunctorum', 'tit-v-4')
      : yes('by the mandate or consent of the Ordinary, sung, with the people', 'Rubr. gen. V.4, p. 48', 'Missa votiva solemnis pro re gravi et publica simul causa, quae scilicet de mandato vel consensu Ordinarii loci pro qualibet vice obtinendo in cantu celebratur cum concursu populi, permittitur singulis diebus', 'tit-v-4');
    // V.3 (p. 48): the Mass for the Bride and Bridegroom; the closed time (CIC 1917 can. 1108 § 2: from the I Sunday of Advent
    // to Christmas, from Ash Wednesday to Easter Sunday)
    var closed = t.season === 'adv' || x.md === '1225' || (x.f >= -46 && x.f <= 0);
    var nBar = x.allSouls ? 'All Souls: the Mass, the prayer and the blessing are all forbidden' : x.sunday ? 'a Sunday' : x.praecepti ? 'a feast of precept (even where the obligation is lifted)'
      : x.cls1 || x.cls2 ? 'a feast of the I or II class' : (x.privOct && !(/^(Dec25|Asc|SCJ)/.test(((o.cands.filter(function (c) { return (c.kind === 'octave' || c.kind === 'octday') && PRIV_OCT39.test(c.key || ''); })[0]) || {}).key || ''))) ? 'within a privileged octave'
      : x.privFeria ? 'a privileged feria' : x.privVigil ? 'a privileged vigil' : '';
    v.sponsis = nBar ? no(nBar + (x.allSouls ? '' : '; the Mass of the day is said, with the prayer for the Bride and Bridegroom under one conclusion with the first, and their blessing'), 'Rubr. gen. V.3, p. 48',
        'Excipiuntur Dominicae, Festa de praecepto, licet suppressa, Tota Duplicia I et II classis, Octavae privilegiatae (non tamen Nativitatis, Ascensionis Domini et SS. Cordis Jesu), Feriae ac Vigiliae privilegiatae', 'tit-v-3')
      : yes(closed ? 'in the closed time only with the leave of the Ordinary of the place' : 'with its own blessing', 'Rubr. gen. V.3, p. 48', 'Missa votiva pro Sponsis, cum propria benedictione, permittitur quotidie per annum extra tempus clausum; et etiam tempore clauso, quoties Ordinarius loci ex justa causa benedictionem nuptialem permiserit', 'tit-v-3');
    // the Sacred Heart on the first Friday (p. 44*): the Missal refers the days to the decrees of the S.R.C.
    var cBar = x.cls1 || x.cls2 ? 'a feast of the I or II class' : office.kind === 'tfeast' ? 'a feast of the Lord' : x.privFeria ? 'a privileged feria' : x.privVigil ? 'a privileged vigil' : x.privOct ? 'within a privileged octave' : '';
    if (dow === 5 && d.getDate() <= 7) v.cordis = {ok: !cBar, why: (cBar ? cBar + ' (' : '') + 'the days are set by the decrees of the Sacred Congregation of Rites, which the Missal does not print' + (cBar ? ')' : ''), cite: 'Missal p. 44*',
      q: 'Ubi (positis ponendis ad mentem Decretorum S. R. C.) cantatur aut etiam legitur Missa Votiva de SS. Corde Jesu, Feria sexta quae prima in unoquoque mense occurrit, dicatur cum Gloria in excelsis Deo, Credo, unica Oratione', href: ''};
    v.oneMass = x.md === '0202' ? 'the Purification, if the candles are blessed' : t.rogation ? 'the Litanies, if the procession is held' : '';
    v.septuagesima = /^(sept|quad|pass)$/.test(t.season);
    return v;
  }

  function label(c) {
    if (!c) return '';
    if (c.kind === 'temporal') return '';
    return c.title;
  }

  function day(d) {
    d = new Date(d.getFullYear(), d.getMonth(), d.getDate());
    var o = officeOf(d), t = o.t, win = o.win, cs = o.cands, masses = [], notes = [];
    var add = function (key, lab, extra) {
      if (key && masses.some(function (m) { return m.key === key; })) return;
      var m = {key: key || null, label: lab, missing: !has(key)};
      for (var k in extra || {}) m[k] = extra[k];
      masses.push(m);
    };
    var office = {kind: win.kind, key: win.key, title: win.title, rank: win.rank, pv: win.pv, transferredFrom: win.transferredFrom || null, patron: win.patron || ''};
    var feria = t; // the day of the Time
    var tKey = t.key;
    var bvm = bvmSaturday(o, d);
    if (bvm) office = {kind: 'bvmSat', key: 'C79s', title: 'Officium B. Mariae V. in Sabbato', rank: '', pv: PV.bvmSat};
    var vigil = cs.filter(function (c) { return c.kind === 'vigil'; })[0];
    var vigKey = vigil && (vigil.key || null);
    // two conventual Masses (Rubr. IV.2-4): Lent ferias, Ember days, common vigils with a Mass, Rogations
    var twoMass = (t.lent || t.ember || t.rogation || vigil) && (win.kind === 'feast' || win.kind === 'tfeast' || win.kind === 'octday');
    var onVigil = vigil && !t.lent && !t.ember && !t.rogation;
    var priv = win.kind === 'feast' || win.kind === 'tfeast' ? win.rank : '';
    var feriaKey = t.rogation ? (t.keys.indexOf('AscVig') >= 0 ? 'AscVig' : 'Litaniis') : (onVigil ? vigKey : tKey);
    var feriaLab = t.rogation ? 'the Rogations' : (onVigil ? 'the vigil' : 'the feria');
    if (office.kind === 'bvmSat') {
      add('C79s', 'Saturday of Our Lady');
      add(tKey, 'Mass of the Sunday (private Masses)');
    } else if (twoMass) {
      if (/I classis/.test(priv) && onVigil) {
        // "In Totis Duplicibus tamen I classis nihil umquam fit de Vigilia non privilegiata"
        add(win.key, 'Feast');
      } else if (/classis/.test(priv)) {
        add(win.key, 'In choir: the feast');
        // "Si tamen Officium occurrens sit Totum Duplex I aut II classis ... Missa privata de Feria vel Vigilia non permittitur"
        // (Rubr. IV.2, p. 47); the Rogations: "Missae privatae non permittuntur de Rogationibus" (IV.4, p. 48)
        add(feriaKey, 'Outside choir: ' + feriaLab + (feriaKey === 'Litaniis' ? ' (not as a private Mass, Rubr. IV.4)' : ' (not as a private Mass, Rubr. IV.2)'), {title: onVigil ? vigil.title : '', noPrivate: true});
      } else {
        // (IV.4, p. 48: "In omnibus Litaniarum diebus, dummodo Officium de Feria dictum non fuerit, Missae privatae non
        // permittuntur de Rogationibus"; the Vigil of the Ascension is not the Rogation Mass)
        add(feriaKey, 'In choir: ' + feriaLab + (feriaKey === 'Litaniis' ? ' (not as a private Mass, Rubr. IV.4)' : ''), {title: onVigil ? vigil.title : '', noPrivate: feriaKey === 'Litaniis'});
        add(win.key, 'Outside choir: the feast');
      }
    } else if (win.kind === 'octave' && (t.lent || t.ember || t.rogation || vigil)) {
      // "De die item infra Octavam non privilegiatam ... non dicitur Missa conventualis, sed fit tantum Memoria in
      // Missa de Feria vel Vigilia"
      add(feriaKey, 'Mass of ' + feriaLab + ', with a commemoration of the octave (Rubr. IV.2)', {title: onVigil ? vigil.title : ''});
    } else if (win.kind === 'vigil') {
      add(win.key, 'Vigil', {title: win.title});
    } else if (win.kind === 'temporal') {
      if (cs.some(function (c) { return c.resumed && c === win; })) add(win.key, 'Sunday within the octave');
      else if (t.kind === 'feria' && !t.ownMass) {
        var rq = requiemDay(d) === iso(d);
        if (rq && has('C114s')) add('C114s', 'Conventual Mass for the dead (the week\'s first free feria)');
        if (vigil) add(vigKey, 'Vigil', {title: vigil.title});
        add(tKey, t.season === 'adv' ? 'Mass of the Sunday' : 'Mass of the preceding Sunday');
        // the votive Masses of the ferias (Rubr. V.1)
        if (!rq && !vigil && t.season !== 'adv') {
          var wv = {weeklyVotive: true};
          if (d.getDay() === 4) { add('C62s', 'Votive: the Blessed Sacrament', wv); add('C64s', 'Votive: Christ the High Priest', wv); }
          // Feria III de S. P. N. Dominico (M39 pp. 64*-66*); Feria VI de sancta Cruce, feriali ritu (pp. 51*-53*)
          if (d.getDay() === 2) add('C64dom', 'Votive: St Dominic', wv);
          // Feria IV de S. Thoma Aquinate (V.1, p. 48; Missae votivae, p. 39*: "Feria IV de S. Thoma Aquin., die 7 Martii"):
          // the Mass of 7 March in its votive form (p. 393: "Et in Secreta, loco Solemnitate, dicatur Commemoratione")
          if (d.getDay() === 3) add('S0307', 'Votive: St Thomas Aquinas', {weeklyVotive: true, votivePA: true});
          if (d.getDay() === 5) add('C51cruc', 'Votive: the Holy Cross', wv);
        }
      } else {
        add(t.ember || t.rogation || t.lent ? feriaKey : tKey, '');
        if (vigil && t.major) notes.push('The vigil is commemorated (Rubr. IV.3)');
      }
    } else if (win.kind === 'octave') {
      add(win.key, 'Within the octave');
    } else {
      add(win.key, win.kind === 'octday' ? 'Octave day' : '');
    }
    // an impeded Sunday whose Mass is said outside choir on the day itself (Rubr. III.4, p. 47; markResumptions): Advent IV
    // under the Vigil of Christmas ("proprio ritu"), Dom. IV post Oct. Paschae, and a Sunday whose Homily cannot be read
    // within the week
    if (o.extraChorum && t.kind === 'sunday' && win.key !== t.key && has(t.key)) add(t.key, 'Outside choir: the Sunday (Rubr. III.4, p. 47)');
    // "Si in Dominica IV Adventus evenerit Vigilia Nativitatis Domini, in Choro dicitur Missa Vigiliae, extra Chorum Missa de
    // Dominica proprio ritu" (III.4, p. 47; p. 16); in the Vigil's Mass "Haec Oratio sola dicatur, nisi Vigilia venerit in
    // Dominica, quia tunc fiet Memoria Dominicae in Missis privatis" (p. 16): commemorated below, privateOnly
    var adv4 = tKey === 'Dec24' && d.getDay() === 0 && has('Adv4');
    if (adv4) add('Adv4', 'Outside choir: the Sunday (Rubr. III.4, p. 47)');
    // All Souls: three Masses (Rubr. VI.1)
    if (win.allSouls) { add('S1102_2', 'Second Mass'); add('S1102_3', 'Third Mass'); }
    // Christmas: three Masses
    if (win.kind === 'temporal' && /^Dec25/.test(tKey)) { add('Dec25_1', 'At midnight'); add('Dec25_2', 'At dawn'); }
    // Rogation days and 25 April with a feast of the I or II class: the Mass of the Rogations too (Rubr. IV.4)
    if (t.rogation && !twoMass && /classis/.test(priv)) add('Litaniis', 'Rogations (with the procession)');
    // the Order's four Anniversaries: sung besides the conventual Mass of the day, or alone on a free feria, where the one
    // conventual Mass for the dead suffices (Rubr. VI.2; Ordo 1944, 5 Sept.: Missa conv. unica de Anniversario)
    var a = anniversaries(d.getFullYear())[iso(d)];
    if (a && a.key) {
      // the label says which conventual Mass it is; the Anniversary's own title (Kalendarium) goes in title (qc_ui C10)
      // (and no weekly votive Mass: V.1, p. 48, "In Feriis minoribus, in quibus nec ... Missa pro defunctis celebranda est")
      if (freeFeria(o) && !bvm) masses = masses.filter(function (m) { return m.key !== 'C114s' && !m.weeklyVotive; }), masses.unshift({key: a.key, label: 'The one conventual Mass', title: a.title, anniv: true, missing: !has(a.key)});
      else add(a.key, 'Second conventual Mass (sung)', {anniv: true, title: a.title});
    }
    // the Mass of an impeded Sunday resumed on this day (Rubr. III.3-4): on ferias, within octaves and on feasts and octave
    // days of three lessons one conventual Mass, of the Sunday; on other feasts two, the Sunday's in choir
    if (o.resume && has(o.resume.key)) {
      var rk = o.resume.key, single = win.kind === 'temporal' || win.kind === 'octave' || win.rank === 'Tres Lectiones' || (win.kind === 'octday' && win.pv < 79);
      var rest = masses.filter(function (m) { return m.key !== rk && !m.anniv; }), an = masses.filter(function (m) { return m.anniv; });
      masses = [];
      if (single) {
        add(rk, o.resume.anticipated ? 'Mass of the Sunday that cannot be resumed (Missal p. 39; Rubr. III.4, p. 47)' : 'Mass of the Sunday (resumed, Rubr. III.3)');
        rest.forEach(function (m) { if (m.key !== 'C114s') add(m.key, 'Private Masses may be of the day', {title: m.title}); });
      } else {
        add(rk, o.resume.anticipated ? 'In choir: the Sunday that cannot be resumed (Missal p. 39; Rubr. III.4, p. 47)' : 'In choir: the Sunday (resumed, Rubr. III.4)');
        rest.forEach(function (m) { add(m.key, 'Outside choir: ' + (m.label ? m.label.replace(/^(In|Outside) choir: /, '') : 'the feast'), {title: m.title}); });
      }
      an.forEach(function (m) { masses.push(m); });
      twoMass = !single;
    }

    // what is commemorated (in the order of the Rubrics: Sunday, privileged feria, octave, feasts, memoriae)
    var commems = [];
    var pushC = function (c, kind) {
      if (!c || c === win || (c.transferring && c.kind === 'feast')) return;
      if (commems.some(function (x) { return x.title === c.title && x.key === c.key; })) return;
      commems.push({key: c.key || null, title: c.title || '', rank: c.rank || '', kind: kind || c.kind, pv: c.pv || 0, okind: c.kind});
    };
    if (win.kind !== 'temporal' && t.kind === 'sunday') pushC({key: t.key, title: 'Dominica', rank: ''}, 'sunday');
    if (adv4) commems.push({key: 'Adv4', title: 'Dominica IV Adventus', rank: '', kind: 'sunday', pv: 0, okind: 'temporal', privateOnly: true});
    // the Sunday after the Epiphany that cannot be resumed (markAnticipated): "Missae autem privatae dici possunt aut de Officio
    // diei cum Memoria Dominicae aut de ipsa Dominica cum Memoria Officii diei" (Rubr. III.4, p. 47); its Gospel ends every Mass
    // that commemorates it (XVI.2, p. 55; js/app.js lastGospelOf39)
    // Both this and a resumed Sunday are commemorated only in the private Masses of the day: the conventual Mass is the
    // Sunday's, or, on a day of two conventual Masses, that of the day is said "sine Memoria" of the Sunday (III.4 -> IV.2;
    // Ordo 1944, 24 Jan.: "2-a Missa conv. extra Chorum de festo cum 2-a Or. S. Timothei ... Missae privatae ad libitum: aut
    // de Dom. ... aut de festo cum 2-a Or. Dom., 3-a S. Timothei"; 14 Jul. likewise)
    if (o.resume && has(o.resume.key)) commems.push({key: o.resume.key, title: 'Dominica ' + ((MASSES[o.resume.key] || {}).title || ''), rank: '', kind: 'sunday', pv: 0, okind: 'temporal', anticipated: !!o.resume.anticipated, resumedSunday: !o.resume.anticipated, privateOnly: true});
    // in Advent a solemn octave (the Immaculate Conception) is commemorated before the feria (Ordo 1944, 11 Dec. "In Missa
    // mem. oct. et fer."; 13 Dec. "2-a Or. oct., 3-a fer.")
    if (t.season === 'adv') cs.forEach(function (c) { if (c.kind === 'octave' && c !== win && c.pv >= 25) pushC(c, 'octave'); });
    // an impeded Duplex (or above) goes before the major feria (VIII.1: "servetur ordo, ut in Officio diei"; Ordo 1944, 20 Mar.:
    // "m. B. Ambrosii Sans. C. O. N. (Dupl. imped.) et fer." and "Missa priv. de festo tantum cum 2-a Or. B. Ambrosii, 3-a fer.";
    // 16 May: "m. S. Joannis Nep. et Rog.")
    if (win.kind !== 'temporal' && t.major) cs.forEach(function (c) { if ((c.kind === 'feast' || c.kind === 'tfeast') && c !== win && c.pv >= RANK_PV.Duplex) pushC(c, 'feast'); });
    if (win.kind !== 'temporal' && t.major) pushC({key: tKey, title: 'Feria', rank: ''}, 'feria');
    if (vigil && win !== vigil && !(/I classis/.test(priv))) pushC(vigil, 'vigil');
    // the octaves: a privileged octave is commemorated before the impeded feast of the day, any other after it (Ordo 1944,
    // 11 Jun. "cum mem. oct. [Corp. Chr.] et S. Barnabae"; but 9 Jun. "mem. BB. Dianae ac Sod. et Trinit.", 20 Aug. "2-a S.
    // Bernardi, 3-a Assumpt.", 5 Nov. "2-a B. Martini, 3-a oct."). The octave day of the Trinity is not commemorated
    // (Ordo 11 Jun.: the Trinity on 9 and 10 Jun., not on its octave day)
    var PRIV_OCT = /^(Epi|CorpusChristi|Asc|SCJ|Dec25|Pasc0|Pent0)/;
    var octs = cs.filter(function (c) { return (c.kind === 'octave' || c.kind === 'octday') && c !== win && c.pv >= 20 && !(c.kind === 'octday' && c.key === 'Pent1'); });
    // (an octave DAY keeps its place before the feast: Ordo 1944, 8 Oct., the octave day of the Rosary before St Birgitta)
    octs.forEach(function (c) { if (PRIV_OCT.test(c.key || '') || c.kind === 'octday') pushC(c, 'octave'); });
    cs.forEach(function (c) { if ((c.kind === 'feast' || c.kind === 'tfeast') && c !== win && c.pv >= 20) pushC(c, 'feast'); });
    // the Office of Our Lady on Saturday: the feast of three lessons it displaces is commemorated (Ordo 1944, 9 Sept.:
    // "(Salve sancta Parens) ... 2-a Or. S. Gorgonii, 3-a ad libitum")
    if (bvm && win.kind === 'feast') pushC({key: win.key, title: win.title, rank: win.rank, pv: win.pv, kind: 'feast'}, 'feast');
    // the ferias between the octave day of the Ascension and the Vigil of Pentecost are commemorated with the prayer of
    // the preceding Sunday (Ordo 1944, 26 May, St Philip Neri: "In Missa m. fer. (Or. Dom. praec.)")
    var fE = diffDays(d, easter(d.getFullYear()));
    if (win.kind !== 'temporal' && fE >= 47 && fE <= 47 + 7 && t.kind === 'feria' && d.getDay() !== 6) pushC({key: tKey, title: 'Feria', rank: ''}, 'feria');
    octs.forEach(function (c) { if (!PRIV_OCT.test(c.key || '') && c.kind !== 'octday') pushC(c, 'octave'); });
    // Our Lady on a Saturday whose Office of her is impeded (Brev. 1924, § XXI.3): not on Doubles and above, within
    // solemnissima and solemn octaves and on their octave days, from 2 to 13 January, nor on All Souls; after the feasts,
    // before the Memoriae (Ordo 1944, 15 Jul.: "2-a Or. festi, 3-a Concede. (B.V.)"; 29 Jul.: "2-a Or. Concede. (B.M.V.),
    // 3-a SS. Felicis")
    var md = mmdd(d);
    if (d.getDay() === 6 && !bvm && win.pv < 50 && t.pv < 50 && !win.allSouls && !(md >= '0102' && md <= '0113') &&
        !cs.some(function (c) { return c.kind === 'octday' || (c.kind === 'octave' && c.pv >= PV.inOctSolemn); }))
      pushC({key: null, title: 'S. Maria in Sabbato', rank: ''}, 'bvm');
    cs.forEach(function (c) { if (c.kind === 'memoria') pushC(c, 'memoria'); });
    // the days within the octaves of three lessons of St Stephen, St John and the Holy Innocents (Kalendarium: "oct=Tres
    // Lectiones"; their octave days are in the Kalendarium) are commemorated as Memoriae (Ordo 1944, 3 Jan.: "In M. mem.
    // ut in L." = the octave day of St John, SS. Innocentium, B.M.V.)
    [['S1226', 'Octava S. Stephani Protomartyris', 26], ['S1227', 'Octava S. Joannis Ap. et Ev.', 27], ['S1228', 'Octava SS. Innocentium MM.', 28]].forEach(function (x) {
      var b0 = new Date(d.getMonth() === 0 ? d.getFullYear() - 1 : d.getFullYear(), 11, x[2]), n = diffDays(d, b0);
      if (n >= 1 && n <= 6 && win.key !== x[0] && !commems.some(function (c) { return c.title === x[1]; })) pushC({key: x[0], title: 'Infra Octavam: ' + x[1].replace(/^Octava /, ''), rank: 'Memoria', pv: -1, kind: 'memoria'}, 'memoria');
    });
    // within the octaves of the Ascension, Corpus Christi and the Sacred Heart and on their octave days "nihil fit" of a
    // Memoria or a feast of three lessons, in any Mass (Ordo 1944, 19 and 25 May, 9, 12, 15, 18 and 19 Jun.)
    var inSolOct = [win].concat(cs).some(function (c) { return (c.kind === 'octave' || c.kind === 'octday') && /^(Asc|CorpusChristi|SCJ)$/.test(c.key || ''); });
    if (inSolOct) commems = commems.filter(function (c) { return !(c.kind === 'memoria' || (c.kind === 'feast' && (RANK_PV[c.rank] || 0) <= (RANK_PV['Tres Lectiones'] || 20))); });
    // at the conventual and sung Mass of a feast of the I class nothing is made of common Totum Duplex feasts and below,
    // nor of non-privileged octaves; of the II class nothing of Tres Lectiones and below (Rubr. VIII.2)
    // VIII.2 speaks of feasts ("in Festis I classis ... in Festis II classis"): ferias, Sundays, vigils and days within
    // octaves are not restricted (Ordo 1944: Ash Wed. "2-a Orat. B. Petri Dam."; 12 Mar. "2-a Or. S. Gregorii"; 4 Apr.
    // "m. S. Isidori"; 13-14 Apr., 31 May-3 Jun. "m. B. ..."), save the feasts of the Lord of the Time and Easter and
    // Pentecost Monday and Tuesday ("nihil fit"). "I classis" must not match "II classis" (14 Feb., 17 Apr.).
    var winFeast = win.kind === 'feast' || win.kind === 'tfeast' ||
      (win.kind === 'temporal' && /^(Dec25(_\d)?|Jan1|Epi|Pasc0[mt]?|Asc|Pent0[mt]?|Pent1|CorpusChristi|SCJ|ChristusRex|Adv1|Quad1|Quad5|Pasc1)$/.test(win.key || ''));
    // (the Sundays of the I class likewise: Ordo 1944, 3 Dec., Advent I: no Memoria of St Francis Xavier in the Mass)
    var I = winFeast && (/(^|[^I])I classis/.test(win.rank || '') || win.pv >= 90), II = winFeast && /II classis/.test(win.rank || '');
    commems.forEach(function (c) {
      // an octave has no rank of its own in the data: its weight is its pv (the Christmas octave, 25, is kept on 26-28 Dec.:
      // Ordo 1944 "In Missa m. Nativ.")
      var pv = RANK_PV[c.rank] || (c.kind === 'memoria' ? 5 : (c.kind === 'octave' ? c.pv : 0));
      // the Sunday and a major feria are always commemorated, even on a feast of the I class (Missal, after the First Sunday of Advent, scan p. 34: "semper fit
      // Memoria de Feria majori Adventus, Quadragesimae, Quatuor Temporum et Rogationum"; Ordo 1944, 8 Dec.: "In Missa m. fer.")
      if (c.kind === 'feria' || c.kind === 'sunday') { if (twoMass && c.kind === 'feria') c.privateOnly = true; return; }
      if (I && ((c.kind === 'feast' && pv <= 60) || c.kind === 'memoria' || (c.kind === 'octave' && !/^(Epi|CorpusChristi|Asc|SCJ|Dec25)/.test(c.key || '')))) c.privateOnly = true;
      if (II && (pv <= 20 || c.kind === 'memoria')) c.privateOnly = true;
      // a feast of the II class makes no commemoration of a day within a non-privileged octave, but does of an octave day
      // (Ordo 1944: 29 Apr., 10 Aug., 17 Aug. "In Missa nulla mem."; 3 May "m. diei oct. S. Joseph"; 26-28 Dec. "m. Nativ.")
      if (II && c.kind === 'octave' && c.okind === 'octave' && !PRIV_OCT.test(c.key || '')) c.privateOnly = true;
      // within the octaves of Easter and Pentecost the Ordo makes no Memoria (Simplex) at the conventual Mass (Ordo 1944,
      // 14 Apr. "m. B. Petri" without SS. Tiburtius etc.; 2 Jun. "m. BB. Sadoc" without SS. Marcellinus and Peter)
      if (c.kind === 'memoria' && win.kind === 'temporal' && /^(Pasc0[whfs]|Pent0[whfs])$/.test(win.key || '')) c.privateOnly = true;
      // on the days of two conventual Masses the Mass of the feast is said without the feria or vigil, which private
      // Masses commemorate (Rubr. IV.2; Ordo 1944, 27 Mar.: "2-a Missa conv. extra Chorum de festo sine mem.")
      if (twoMass && (c.kind === 'feria' || c.kind === 'vigil')) c.privateOnly = true;
    });
    // What Lauds do not commemorate is not commemorated in any Mass, private ones included, and the order is that of Lauds: "tot
    // Orationes dicuntur, quot memoriae in Laudibus dictae fuerint, et eodem ordine" (Rubr. X, p. 51); "servetur ordo, ut in Officio
    // diei et in Rubricis Breviarii statuitur", and the private Masses of VIII.2 have the Offices "in Laudibus commemorata" (p. 51).
    // From the Rubrics of the Breviary (1924); compared with the Lauds of js/orank.js on every day of 2026-2036, 25 Dec 2026:
    //  - the last three days of Holy Week: no feast (§ XXIX.5, p. [36]; § XVI.4, p. [26])
    //  - a feast of three lessons and one "solius Memoriae": "si evenerit in Coena Domini, et deinceps usque ad Dominicam in Albis
    //    inclusive, aut in diebus Ascensionis, Pentecostes, Trinitatis, et Corporis Christi, usque ad eorum Octavas inclusive.
    //    Omittitur ejus Memoria etiam in ... Laudibus Totius Duplicis I classis" (§ XV.5, p. [25]; § XIV.2); so the octave of the
    //    Sacred Heart (Ordo 1944, 18-19 Jun.)
    //  - a day within a common octave in a Totum Duplex I or II classis (§ XXV.4, p. [29]; Ordo 1944, 29 Apr., 10 and 17 Aug.: "In
    //    Missa nulla mem.", 27 and 28 Dec.: "m. Nativ." only), nor on All Souls ("nulla fit Memoria", § XXXII.11, p. [43])
    //  - a feast on the primary feasts of the Lord of the I class (§ XXXII.1 b, p. [41]) and on Monday and Tuesday of Pentecost
    //    (Ordo 1944, 30 May: "De B. Andrea Franchi hoc anno nihil fit")
    //  - an octave of Our Lady on another feast of hers: "omissa, nisi agatur de mysteriis Domini diversis, Memoria alterius"
    //    (§ XXIX.9, p. [37]): 22 Aug.
    //  - the Sunday from 25 to 28 Dec. ("ipsa die de Dominica nihil fiat", Missal p. 25), on the Circumcision, the Holy Name, the
    //    Epiphany and its octave day, the Holy Family and the Trinity, which hold its place (§ VII.6, p. [20]; Notanda 9, p. [52])
    var OL = /B\. ?M\. ?V|B\. ?Mari[aæ]e? V|Beat[aæ]e? Mari/, notOL = /Matris B|Patris B|Sponsi B/,
      day1 = winFeast && !/^(Adv1|Quad1|Quad5|Pasc1)$/.test(win.key || '');   // (a feast, not a Sunday of the I class: 14 Feb. 2027, St Valentine at Lauds)
    var heard = commems.filter(function (c) {
      var pv = RANK_PV[c.rank] || (c.kind === 'memoria' ? 5 : 100), low = (c.kind === 'memoria' && !/Octava S\. Joannis Bapt/.test(c.title || '')) || (c.kind === 'feast' && pv <= 20),   // (the octave day of St John the Baptist is a simple one: 1 Jul., Ordo 1944)
        inOct = (c.kind === 'octave' && c.okind === 'octave' && !PRIV_OCT.test(c.key || '')) || /^Infra Octavam/.test(c.title || '');
      if (/^(feast|octave|memoria|bvm)$/.test(c.kind) && fE >= -3 && fE <= -1) return false;
      if (low && (fE >= -3 && fE <= 7 || fE >= 39 && fE <= 46 || fE >= 49 && fE <= 75)) return false;
      if (win.allSouls && c.kind !== 'sunday') return false;
      if (inOct && day1 && (I || II)) return false;
      if (low && day1 && I && win.key !== 'Nat2') return false;   // (the Holy Name is of the II class in the Breviary of 1924: its Lauds have them)
      if (c.kind === 'feast' && (fE === 50 || fE === 51 || (day1 && I && /^(Dec25|Epi$|Pasc0|Asc|Pent0|Pent1|CorpusChristi)/.test(win.key || '')))) return false;
      if (c.kind === 'octave' && day1 && OL.test(c.title || '') && OL.test(win.title || '') && !notOL.test(win.title || '')) return false;
      if (!bvm && c.key && c.key === win.key && (c.kind === 'feast' || c.kind === 'octave')) return false;
      if (c.kind === 'sunday' && !c.anticipated && !c.resumedSunday && c.key !== 'Adv4' && ((md >= '1225' && md <= '1228') || md === '0101' || md === '0106' || md === '0113' || /Nominis Jesu|Famili(ae|æ)/.test(win.title || '') || c.key === 'Pent1')) return false;
      return true;
    });
    // § XXXIII.1 (p. [43]): the Sunday; a privileged octave; a solemn octave day; Totum Duplex, Duplex, Semiduplex, Simplex; a simple octave
    // day; within a solemn, a simple octave; the major feria; Our Lady on Saturday; an octave day, a feast of three lessons; "solius Memoriae"
    var place = function (c) {
      if (c.kind === 'sunday' || /Vigilia Epiph/.test(c.title || '')) return 1;
      if (/^(Dies octava|Octava) ?/.test(c.title || '')) return c.kind === 'memoria' ? (/Joannis Bapt/.test(c.title) ? 8 : /Stephani|Joannis Ap|Innocent/.test(c.title) ? 13 : 15) : c.rank === 'Simplex' ? 8 : c.rank === 'Tres Lectiones' ? 13 : 3;
      if (c.kind === 'octave') return PRIV_OCT.test(c.key || '') ? 2 : c.key === 'Dedicatio' ? 10 : 9;
      if (c.kind === 'feast') return {'Totum Duplex': 4, 'Totum Duplex II classis': 4, 'Totum Duplex I classis': 4, 'Duplex': 5, 'Semiduplex': 6, 'Simplex': 7, 'Tres Lectiones': 14}[c.rank] || 16;
      return {feria: 11, bvm: 12, vigil: 18}[c.kind] || 16;   // the vigil last (Ordo 1944, 9 Aug.: "cum m. Dom., oct. et Vigil."; 31 Oct.: "cum mem. S. Quintini et Vigil."; 7 Dec.: "cum mem. fer., S. Andreae et Vigil.")
    };
    heard = heard.map(function (c, i) { return [place(c), i, c]; }).sort(function (x, y) { return x[0] - y[0] || x[1] - y[1]; }).map(function (x) { return x[2]; });
    // the Title of the church of the house chosen in Options: one sung Mass of it (Rubr. VII.1, p. 50), the Office unchanged
    var ht = houseTitle(d, t);
    if (ht && ht.key && ht.key !== (masses[0] || {}).key) add(ht.key, 'Title of the church (Rubr. VII.1)', {title: ht.title});
    // private Masses of an impeded feast or of what is commemorated (the 1939 counterpart of M65 R. 270 a-b; both calendars
    // offer them, RULINGS "Both calendars, same features"). Rubr. gen. VII.4 (p. 50): "De Festis Totis Duplicibus communibus,
    // Duplicibus aut Semiduplicibus et Simplicibus, quae perpetuo vel accidentaliter impediantur, dici possunt Missae etiam
    // privatae ad libitum Sacerdotis; dummodo Officium impediens non fuerit Totum Duplex I vel II classis, Dominica quaevis,
    // licet resumpta vel quoad Missam translata, Octava Epiphaniae, Paschae, Pentecostes et Corporis Christi, dies Octava
    // Nativitatis et Ascensionis Domini, vel aliqua ex Feriis aut Vigiliis privilegiatis." VII.5 (pp. 50-51): "Singulis diebus,
    // in quibus non occurrat Officium Totum Duplex, Duplex, Dominica quaevis, licet resumpta vel quoad Missam translata, Octava
    // privilegiata, Feria Quadragesimae a die Cinerum, Passionis, Quatuor Temporum et Rogationum, aut qualibet Vigilia, dici
    // possunt, ritu festivo, Missae etiam privatae de quovis Officio ad Laudes commemorato aut de Mysterio, Sancto vel Beato,
    // cujus mentio illa die fiat in Martyrologio"
    var x7 = dayFacts(d, o, office);
    var bar4 = x7.cls1 || x7.cls2 || x7.sunday || x7.resumed || x7.privFeria || x7.privVigil || /^(Pasc0|Pent0)[mtwhfs]?$/.test(tKey) ||
      [win].concat(cs).some(function (c) { return ((c.kind === 'octave' || c.kind === 'octday') && /^(Epi|CorpusChristi)/.test(c.key || '')) || (c.kind === 'octday' && /^(Dec25|Jan1|Asc)/.test(c.key || '')); });
    var bar5 = x7.duplex || x7.sunday || x7.resumed || x7.privOct || x7.lent || t.ember || t.rogation || x7.vigil || office.kind === 'vigil';
    commems.forEach(function (c) {
      if (!c.key || !has(c.key) || !/^(memoria|feast|octave)$/.test(c.kind)) return;
      if (!bar4 && c.kind === 'feast' && /^(Totum Duplex|Duplex|Semiduplex|Simplex)$/.test(c.rank || '')) add(c.key, 'Or (Rubr. VII.4, p. 50): a private Mass of the impeded feast', {title: c.title});
      else if (!bar5) add(c.key, 'Or (Rubr. VII.5, pp. 50-51): a private Mass of the commemoration', {title: c.title});
    });
    var winKey = masses.length ? masses[0].key : tKey;
    var res = {date: iso(d), temporal: {key: tKey, keys: t.keys, kind: t.kind, season: t.season, pv: t.pv}, office: office,
      masses: masses, win: winKey, commems: heard, commemsAll: commems, notes: notes, twoMasses: !!twoMass, resumed: o.resume ? o.resume.key : null,
      calendar: 1939, houseTitle: ht};
    // which Masses for the dead and which votive Masses the Rubrics allow today (Rubr. gen. V and VI)
    res.requiem = requiemRules39(d, o, office, ht);
    res.votive = votiveRules39(d, o, office, res);
    return res;
  }

  return {day: day, temporaleKey: temporaleKey, easter: easter, temporal: temporal, rankShort: rankShort, omnipotensDay: omnipotensDay,
    _office: officeOf, _cache: cache};
});
