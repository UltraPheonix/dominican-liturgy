// node tools/check/orank_rules54.js [FROM TO] [--list]
// Rule probes of the 1954 Office engine (js/orank.js on js/mrank.js) against the Rubricae generales of the Breviarium S.O.P.
// 1924 (tools/office/b24/rubricae_generales.txt; "§ n.m, p. [x]"), Tabella II (p. [50]) and the Ordo O.P. 1944. Each rule
// prints the number of days that break it; --list prints the days. Written for the rubric audit of 16 Dec 2026
// (tools/check/office_rubric_audit_1954.md).
global.window = {};
require('../../data/kalendar39.js');
var O = require('../../js/orank.js')(window.KAL39, require('../../js/mrank.js'));
var args = process.argv.slice(2), LIST = args.indexOf('--list') >= 0; args = args.filter(function (a) { return a[0] !== '-'; });
var A = (args[0] || '2026-11-01').split('-').map(Number), B = (args[1] || '2027-12-31').split('-').map(Number);
function add(d, n) { var r = new Date(d); r.setDate(r.getDate() + n); return r; }
function md(d) { return String(d.getMonth() + 1).padStart(2, '0') + String(d.getDate()).padStart(2, '0'); }
var fails = {}, cites = {};
function rule(id, cite, ok, date, msg) { cites[id] = cite; fails[id] = fails[id] || []; if (!ok) fails[id].push(date + (msg ? ' ' + msg : '')); }
// Tabella II (p. [50]): preceding (rows) x following (columns); 1 totum de seq. nihil de praec.; 2 totum de praec. nihil de seq.;
// 3 totum de seq., Mem. de praec.; 4 totum de praec., Mem. de seq.; 5/6 parity (left to the engine)
var P = ['Dom', 'TD1', 'TD2', 'OctPriv', 'OctSol', 'TDc', 'D', 'SD', 'S', 'InPriv', 'InSol', 'InSimp'];
var T = {Dom: [0, 4, 4, 4, 3, 3, 3, 3, 3, 3, 3, 3], TD1: [3, 6, 3, 3, 1, 1, 1, 1, 1, 3, 1, 1], TD2: [3, 4, 6, 3, 3, 3, 3, 1, 1, 3, 1, 1],
  OctSol: [4, 4, 4, 4, 5, 3, 3, 3, 3, 3, 3, 3], TDc: [4, 4, 4, 4, 4, 6, 3, 3, 3, 3, 3, 3], D: [4, 4, 4, 4, 4, 4, 5, 3, 3, 3, 3, 3],
  SD: [4, 4, 4, 4, 4, 4, 4, 5, 3, 3, 3, 3], S: [4, 4, 4, 4, 4, 4, 4, 4, 5, 3, 3, 3], InPriv: [4, 4, 4, 4, 4, 4, 4, 4, 4, 0, 0, 0],
  InSol: [4, 2, 2, 4, 4, 4, 4, 4, 4, 0, 0, 0], InSimp: [4, 2, 2, 4, 4, 4, 4, 4, 4, 0, 0, 0], BVM: [0, 2, 2, 2, 2, 2, 2, 4, 4, 0, 0, 0],
  L3: [4, 2, 2, 2, 2, 2, 2, 4, 4, 0, 0, 0]};
T.OctPriv = T.Dom;
var PRIVOCT = /^(Dec25|Epi|Pasc0|Asc|Pent0|CorpusChristi|SCJ)/;
function cat(c) {
  var k = c.key || '';
  if (/^SUN/.test(c.cls)) return 'Dom';
  if (/^(TD1|TD2|D|SD|S|BVM)$/.test(c.cls)) return c.cls;
  if (c.cls === 'TD') return 'TDc';
  if (c.cls === '3L') return 'L3';
  if (c.cls === 'OCTD') return /^(Epi|EpiOct|Asc|CorpusChristi)/.test(k) ? 'OctPriv' : /solemn/.test(c.grade) ? 'OctSol' : c.grade === 'simplex' ? 'S' : 'L3';
  if (c.cls === 'INOCT') return PRIVOCT.test(c.octOf || k) ? 'InPriv' : /solemn/.test(c.grade) ? 'InSol' : 'InSimp';
  return null;
}
function sameOct(a, b) { if (!(/^(INOCT|OCTD)$/.test(b.cls) || b.key === 'Pasc1') || !(/^(INOCT|OCTD|TD1|TD2)$/.test(a.cls))) return false; var x = a.octOf || a.key, y = b.octOf || b.key; return !!(x && y && (x === y || x.replace(/[mtwhfs]$/, '') === y.replace(/[mtwhfs]$/, ''))); }
function ninelessons(c) { return /^(TD1|TD2|TD|D|SD|S|SUN|SUN1|SUN2|DEF)$/.test(c.cls) || (c.cls === 'OCTD' && c.grade !== 'trium') || (c.lessons === 9 && c.cls !== 'FERP'); }
for (var d = new Date(A[0], A[1] - 1, A[2]); d <= new Date(B[0], B[1] - 1, B[2]); d = add(d, 1)) {
  var r = O.day(d), cur = O._celebration(d), nxt = O._celebration(add(d, 1)), prv = O._celebration(add(d, -1)), s = r.date, v = r.vesperae;
  var L = r.laudes.memoriae, VM = v.memoriae, dow = d.getDay(), m = md(d);
  var ttl = function (x) { return (x.title || '').slice(0, 22); };
  // Tabella II
  var pc = cat(cur), fc = cat(nxt);
  // (not within the octave of Christmas, whose Vespers have laws of their own, § XXXI.11; not the Saturday before a Sunday within a
  // privileged octave, § VI.1 and rule SAT-SUN; not Pentecost Saturday before the Trinity, Ordo 1944, 3 Jun. "Vesp. seq. ..., nulla
  // mem."; not the octave day of Corpus Christi before the Sacred Heart, Ordo 1944, 15 Jun. "Vesp. seq. ..., nulla mem.")
  var duplexMem = L.some(function (x) { return x.order === 4 || x.order === 5; });
  var tabSkip = (pc === 'Dom' && fc === 'L3' && duplexMem) || (/^(Dom|TDc|D)$/.test(fc === 'Dom' ? pc : 'x') && /\bDomini\b|Salvatoris|Dedicatio/.test(cur.title || '')) || (pc === 'Dom' && /\bDomini\b|D\. ?N\. ?J\. ?C|Salvatoris|Crucis|Sanguinis|Jesu\b|Corporis|Cordis Jesu|Transfigur|Dedicatio/.test(nxt.title || '')) || (/^Pasc0/.test(cur.key || '') && nxt.key === 'Pasc1') || (m >= '1225' && m <= '1231') || (dow === 6 && /^SUN/.test(nxt.cls) && nxt.inPrivOct) || (cur.cls === 'INOCT' && /^Pent0/.test(cur.key || '') && nxt.key === 'Pent1') || (cur.cls === 'OCTD' && /^CorpusChristi/.test(cur.key || '') && nxt.key === 'SCJ') || (/Petri et Pauli/.test(cur.title || '') && /Commemoratio S\. Pauli/.test(nxt.title || ''));
  if (pc && fc && T[fc] && !sameOct(cur, nxt) && !tabSkip) {
    var code = T[fc][P.indexOf(pc)], ex = {1: ['next', false], 2: ['cur', false], 3: ['next', true], 4: ['cur', true]}[code];
    if (ex) {
      var mem = ex[0] === 'next' ? VM.some(function (x) { return x.kind === 'praecedentis'; }) :
        VM.some(function (x) { return x.kind === 'sequentis' || (/^In/.test(fc) && x.title && (x.title === nxt.title || x.title === nxt.solOctTitle)); });
      rule('TAB2', 'Tabella II, p. [50]; § XXXI-XXXII', v.of === ex[0] && mem === ex[1], s, pc + '->' + fc + ' code ' + code + ': engine ' + v.of + (mem ? ' with' : ' without') + ' the Memoria');
    }
  }
  // same Person: no Memoria of the next day of the same octave (§ XXXI.12, p. [40])
  if (sameOct(cur, nxt) || (cur.key === 'Epi' && nxt.octOf === 'Epi')) rule('SAMEOCT', '§ XXXI.12, p. [40]', !VM.some(function (x) { return x.kind === 'sequentis' || x.kind === 'praecedentis'; }), s, VM.map(ttl).join('; '));
  // the I Vespers of the Circumcision: no Memoria of the Sunday nor of a Totum Duplex communis and below (§ XXXII.2 a; § XXIX.10)
  if (nxt.key === 'Jan1' && v.of === 'next') rule('CIRC-I', '§ XXXII.2 a, p. [41]; § XXIX.10, p. [37]', !VM.some(function (x) { return !/^(TD1|TD2)$/.test(x.cls || ''); }), s, VM.map(ttl).join('; '));
  // the II Vespers keep the Memoria of tomorrow's impeded Offices (§ XXXII.1 c, 2 c; Tabella II; Ordo 1944, 18 Nov., 13 Jan.)
  if (v.of === 'cur' && !(m >= '1224' && m <= '1231')) {
    var NL = O.day(add(d, 1)).laudes.memoriae;
    NL.filter(function (x) { return x.order >= 2 && x.order <= 8 && !x.laudsOnly && !(/^(TD1|TD2)$/.test(cur.cls) && x.order >= 9); }).forEach(function (x) {
      if (x.kind === 'octave' && (x.key === cur.octOf || x.key === cur.key)) return;
      rule('NEXT-IMPEDED', '§ XXXII.1 c, 2 c; Tabella II; Ordo 1944, 18 Nov.', VM.some(function (y) { return y.title === x.title; }) || x.title === cur.title, s, ttl(x));
    });
  }
  // no Memoria of a vigil in an Office of nine lessons (§ XXXVII.2, p. [46]; Ordo 1944, 7 Dec., 31 Oct.)
  if (r.lessons === 9 && r.cls !== 'FERP') rule('VIGIL-9L', '§ XXXVII.2, p. [46]; Ordo 1944, 7 Dec., 31 Oct.', !L.some(function (x) { return x.kind === 'vigil'; }), s);
  // Holy Wednesday: no Memoria of the day's feast at its Vespers (§ XVI.2, p. [26]; § XXIX.5)
  if (r.key === 'Quad6w') rule('HOLYWED', '§ XVI.2, p. [26]; § XXIX.5, p. [36]', !VM.some(function (x) { return x.kind !== 'sequentis' && x.kind !== 'feria'; }), s);
  // Paschaltide: three lessons (§ III, p. [18])
  if (r.season === 'pasch') rule('PASCH-3L', '§ III, p. [18]; § XII.1', r.lessons === 3, s, r.lessons + ' lessons');
  // a Memoria with an empty title (the renderer cannot say what it is)
  rule('EMPTY', 'engine output', !VM.concat(L).some(function (x) { return !x.title; }), s, VM.concat(L).filter(function (x) { return !x.title; }).map(function (x) { return x.kind; }).join(','));
  // one Memoria of the Advent/Lent feria (§ XXXII.4, p. [41]): not of the following feria besides today's
  rule('FERIA1', '§ XXXII.4, p. [41]', !VM.some(function (x) { return x.kind === 'sequentis' && /^FER/.test(x.cls); }), s);
  // Memoriae of three lessons, of an octave day "solius Memoriae" and of feasts "solius Memoriae" belong to the I Vespers and
  // Lauds only, never to the II Vespers (§ XIV.1, p. [24]; § XXIII.1, p. [28]; § XXIX.6, p. [37]; Ordo 1944, 14 and 28 Jan.)
  if (v.of === 'cur' && !(m >= '1224' && m <= '1231') && m !== '0101') rule('II-VESP-MEM', '§ XIV.1, § XXIII.1, § XXIX.6', !VM.some(function (x) { return x.order >= 14 && x.order <= 17 && x.kind !== 'sequentis' && !x.ofNext; }), s, VM.filter(function (x) { return x.order >= 14 && x.order <= 17 && !x.ofNext; }).map(ttl).join('; '));
  // Totum Duplex II classis: three lessons, octave days of three lessons and solius Memoriae, Memoriae at Lauds only (§ XV.4,
  // p. [25]; § XXXII.2 b, p. [41]; Notanda 5, p. [51]; Ordo 1944, 8-9 Nov.)
  if (cur.cls === 'TD2' && !(m >= '1226' && m <= '1231')) rule('TD2-LAUDS', '§ XV.4; § XXXII.2 b; Notanda 5', !VM.some(function (x) { return x.order >= 13 && x.order <= 17 && x.kind !== 'sequentis'; }), s, VM.filter(function (x) { return x.order >= 13; }).map(ttl).join('; '));
  if (nxt.cls === 'TD2' && v.of === 'next' && !(m >= '1225' && m <= '1230')) rule('TD2-LAUDS', '§ XV.4; § XXXII.2 b; Notanda 5', !VM.some(function (x) { return x.order >= 13 && x.order <= 17; }), s, 'I Vespers: ' + VM.filter(function (x) { return x.order >= 13; }).map(ttl).join('; '));
  // Totum Duplex I classis: octave days of nine lessons at Lauds only, of three lessons and solius Memoriae nothing (§ XXV.4,
  // p. [29]; § XV.5, p. [25]; Notanda 4, p. [51])
  if (cur.cls === 'TD1') rule('TD1-MEM', '§ XXV.4; § XV.5; § XXXII.1 b; Notanda 4', !L.some(function (x) { return x.order >= 13 && x.order <= 17 || ((x.order === 3 || x.order === 8) && !x.laudsOnly); }), s, L.map(function (x) { return x.order + ':' + ttl(x); }).join('; '));
  // octave days by their grade (§ XXII.4-6, p. [28]): St John Baptist and the Dedication simple (8), St Stephen, St John Ap.,
  // the Innocents three lessons (13), St Andrew, St Lawrence, the Nativity of Our Lady, St Augustine, St Martin solius (15)
  L.forEach(function (x) {
    var t = x.title || '', want = /Joannis Bapt|Dedicat/.test(t) ? 8 : /Stephani|Joannis Ap|Innocent/.test(t) ? 13 : /Andre|Laurent|Nativitat.*B\. ?M|Augustin|Martini/.test(t) ? 15 : 0;
    if (/^Octava /.test(t) && want) rule('OCTDAY-ORDER', '§ XXII.4-6, p. [28]; § XXXIII.1, p. [43]', x.order === want, s, t.slice(0, 30) + ' order ' + x.order + ' (want ' + want + ')');
  });
  // the Memoria of Our Lady from the octave day of St Stephen (2 Jan.) to the I Vespers of the octave day of the Epiphany,
  // not at Lauds of the Vigil of the Epiphany nor on the Holy Name, the Epiphany, the Holy Family (§ XXXII.9, p. [42]; Ordo
  // 1944: 29 and 31 Dec. none, 3 and 8 Jan. "m. B.M.V.")
  var bvm = L.some(function (x) { return /De B\. Maria/.test(x.title || '') && x.kind !== 'bvmSun'; });
  if (m >= '1226' || m <= '0112') rule('BVM-NAT', '§ XXXII.9, p. [42]', bvm === ((m >= '0102' && m <= '0112') && m !== '0105' && !/Nominis Jesu|^Epiphania|Familiæ|Familiae/.test(r.cls === 'INOCT' ? '' : r.title || '')), s, bvm ? 'has it' : 'lacks it');
  // the Cross in Paschaltide not within a solemn octave, even on a feast kept in it (§ XXXII.10, p. [43]; § XXVI.2, p. [30])
  // (corrected by the book itself, "Mutanda et corrigenda", pdf 2129, page image, 22 Dec 2026: "In Rubricis de Memoria B. Mariæ V. et S. Crucis, Dominicis diebus ad
  // utrasque Vesperas et Laudes facienda, deleas verba: exceptis Dominicis infra Octavas Solemnes": so on a Sunday within a solemn octave the Memoria is made)
  rule('CROSS', '§ XXXII.10, p. [43]; Mutanda, pdf 2129', !(L.some(function (x) { return x.kind === 'cross'; }) && r.inSolemnOctave && !/^SUN/.test(r.cls)), s);
  // the Triduum: nothing of any feast (§ XXIX.5, p. [36]; § XVI.4, p. [26])
  if (/^Quad6[hfs]$/.test(r.key || '') || (r.cls === 'FERP' && r.lessons === 9)) rule('TRIDUUM', '§ XXIX.5, p. [36]', !L.length, s, L.map(ttl).join('; '));
  // no Memoria of the Sunday at the Saturday Vespers within the octaves of Christmas, the Epiphany, the Ascension, Corpus
  // Christi (§ VI.1, p. [19]; § XXXII.3, p. [41]) and of the Sacred Heart (Ordo 1944, 17 Jun.: "nihil de Dominica")
  if (dow === 6 && /^SUN/.test(nxt.cls) && nxt.inPrivOct) rule('SAT-SUN', '§ VI.1, p. [19]; § XXXII.3, p. [41]; Ordo 1944, 20 May, 10 and 17 Jun.', !VM.some(function (x) { return x.kind === 'sequentis' || /^Dominica/.test(x.title || '') || x.cls && /^SUN/.test(x.cls); }), s);
  // the Saturday within the octave of Corpus Christi: the octave of the Trinity at Lauds only (§ XXVII, p. [31])
  if (dow === 6 && cur.octOf === 'CorpusChristi') rule('TRIN-SAT', '§ XXVII, p. [31]; Ordo 1944, 10 Jun.', !VM.some(function (x) { return /Trinit/.test(x.title || ''); }), s);
  // no Memoria of the Sunday in the Holy Name, the Epiphany, the Circumcision, Christmas and three days (Notanda 9, p. [52]);
  // the Holy Family holds the place of the Sunday (ibid.; Ordo 1944, 9 Jan.: "Dom. infra oct. Epiph. (de qua nihil)")
  if (/Nominis Jesu|^Epiphania|Circumcisio|Nativitas Domini|Familiæ|Familiae/.test(r.title || '') && r.cls !== 'INOCT') rule('NOSUNDAY', 'Notanda 9, p. [52]; Ordo 1944, 2 and 9 Jan.', !L.concat(VM).some(function (x) { return x.kind === 'sunday' || /^Dominica/.test(x.title || ''); }), s);
  // All Souls: no Memoria in its Office, none of it in the Vespers of All Saints (§ XXXII.11, p. [43]; Notanda 10, p. [52];
  // Ordo 1944, 1 Nov. "Vesp. nulla mem.")
  if (r.cls === 'DEF') rule('DEF', '§ XXXII.11; Notanda 10', !L.length, s, L.map(ttl).join('; '));
  if (nxt.cls === 'DEF') rule('DEF', '§ XXXII.11; Ordo 1944, 1 Nov.', !VM.some(function (x) { return /Defunct/.test(x.title || ''); }), s, 'Memoria of All Souls in the Vespers');
  // the I Vespers of the Office of Our Lady on Saturday (Officium B. M. V. in Sabbato, p. 129*: "Feria sexta praecedenti in
  // Vesperis Psalmi feriales ... Capitulum"); after a Duplex and above nothing (Notanda 12, p. [52])
  if (nxt.cls === 'BVM' && /^(FER|FERM)$/.test(cur.cls)) rule('BVM-I', 'Off. B.M.V. in Sabbato, p. 129*; § XII.7', v.of === 'next', s, 'Vespers ' + v.of);
  // the Memoria of a following feast of three lessons (Monday after the Sunday; after a Simplex, Semiduplex, simple octave day)
  // (§ XV.3, p. [25]; Tabella II)
  if (nxt.cls === '3L' && (/^(S|SD)$/.test(cur.cls) || (/^SUN/.test(cur.cls) && !L.some(function (x) { return x.order === 4 || x.order === 5; })) || (cur.cls === 'OCTD' && cur.grade === 'simplex'))) rule('3L-I', '§ XV.3, p. [25]; Tabella II', VM.some(function (x) { return x.kind === 'sequentis'; }), s);
  // the octave day of three lessons lasts the whole day (§ XXIV.1, p. [29]: "Earum Officium in die Octava durat per totum diem";
  // Ordo 1944, 4 Jan. "VF. (de die oct.)")
  if (r.cls === 'OCTD' && r.grade === 'trium') rule('OCT3-II', '§ XXIV.1, p. [29]', v.of !== 'none', s, 'Vespers ' + v.of);
  // a minor Sunday keeps its Vespers against an octave day not of the Lord's privileged octaves (§ XXXI.4, p. [39]; Tabella II)
  if ((/^SUN$/.test(cur.cls) && nxt.cls === 'OCTD' && !/^(Epi|EpiOct|Asc|CorpusChristi)/.test(nxt.key || '')) || (cur.cls === 'OCTD' && /^SUN$/.test(nxt.cls) && !/^(Epi|EpiOct|Asc|CorpusChristi)/.test(cur.key || '')))
    rule('SUN-OCTD', '§ XXXI.4, p. [39]; Tabella II', /^SUN/.test(cur.cls) ? v.of === 'cur' : v.of === 'next', s);
  // the I Vespers of an octave day begin at the chapter, without the responsory (§ XXV.2, p. [29]; § XXVI.1; Ordo 1944, 7 Nov.)
  // (not the octave days of the Lord: Ordo 1944, 12 Jan. "Vesp. (sine R.) seq.", the whole Vespers)
  if (v.of === 'next' && nxt.cls === 'OCTD' && !/^(Epi|EpiOct|Asc|CorpusChristi|SCJ)/.test(nxt.key || '')) rule('OCTD-CAP', '§ XXV.2, p. [29]; § XXVI.1, p. [30]', v.how === 'capitulo', s, v.how);
  // preces at None: not on Saturdays nor on the eve of a feast of nine lessons, save in Lent (§ XLII.3, p. [47]; § XLI.1;
  // Ordo 1944, 5 and 19 Dec. "usque ad Nonam exclus.")
  if (r.preces.nona) rule('NONA', '§ XLII.3, p. [47]; § XLI.1', !(dow === 6 || (v.of === 'next' && ninelessons(nxt))) || cur.quad, s, 'next: ' + (nxt.title || nxt.key));
  // no preces at Vespers from 17 Dec. (Brev. 1924 p. 238; Ordo 1944, 18 Dec. "exc. Vesp.")
  if (m >= '1217' && m <= '1223') rule('ADV17', 'Brev. 1924 p. 238; Ordo 1944, 18 Dec.', !r.preces.vesperae, s);
  // the Athanasian Creed: not when a Totum Duplex communis, a Duplex or the octave DAY of a solemn octave is commemorated (§ XXXIX.1, p. [46], with the
  // Mutanda, pdf 2129: "et in fine diei Octavæ Solemnis pro Octavæ Solemnis"; 22 Dec 2026)
  if (r.athanasian) rule('ATHAN', '§ XXXIX.1, p. [46]', !L.some(function (x) { return x.order === 3 || x.order === 4 || x.order === 5 || (x.order === 2 && /solemn/.test(x.grade || 'solemn')); }), s, L.map(function (x) { return x.order + ':' + ttl(x); }).join('; '));
  // the Advent and Lent feria is commemorated whenever a feast is kept (§ XXXII.4, p. [41]), the Office of Our Lady on Saturday
  // being a feast (§ XIII.1, p. [24]: "unum tandem Votivum, nempe B. Mariae V. in Sabbato")
  if (r.cls === 'BVM' && (r.season === 'adv')) rule('Q-BVM-FERIA', 'QUESTION, not a fix: § XXXII.4; § XIII.1', L.some(function (x) { return x.kind === 'feria'; }), s);
  // the Office of the Sunday within the octave of Christmas on 30 Dec. (§ XXIX.3, p. [36]): a Sunday, nine lessons, Te Deum, no preces
  if (m === '1230' && /Dominica infra Octavam Nativ/.test(r.title || '')) rule('NAT1', '§ XXIX.3, p. [36]; § I.3; § XXVI.2', /^SUN/.test(r.cls) && r.teDeum && !r.preces.laudes, s, r.cls + ' TeDeum ' + r.teDeum);
  // the I Vespers of the following Office keep the Memoria of today's impeded Office (§ XXXII.1 a, 2 a, p. [40]-[41]; Tabella II;
  // Ordo 1944, 23 Apr. "m. Dom. et S. Adalberti ttm.")
  if (v.of === 'next' && !(m >= '1224' && m <= '1231')) {
    L.filter(function (x) { return x.order >= 3 && x.order <= 8 && !x.laudsOnly && x.kind !== 'sunday'; }).forEach(function (x) {
      var allowed = nxt.cls === 'TD1' ? false : nxt.cls === 'TD2' ? !(x.order === 6 || x.order === 7) : true;
      if (allowed) rule('PREV-IMPEDED', '§ XXXII.1 a, 2 a; Tabella II; Ordo 1944, 23 Apr.', VM.some(function (y) { return y.title === x.title; }), s, ttl(x));
    });
  }
}
var tot = 0;
Object.keys(fails).forEach(function (k) {
  var f = fails[k]; tot += f.length;
  console.log((f.length ? 'FAIL ' : 'ok   ') + k + ' (' + cites[k] + '): ' + f.length + (f.length && !LIST ? '  e.g. ' + f.slice(0, 3).join(' | ') : ''));
  if (LIST) f.forEach(function (x) { console.log('     ' + x); });
});
console.log('total failures', tot);
