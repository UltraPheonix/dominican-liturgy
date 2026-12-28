/* The Divine Office of the Dominican Rite (Breviarium S.O.P., 1962).
   The text of each day is generated ahead of time from Divinum Officium's
   "Ordo Praedicatorum - 1962" data (MIT licence) and checked against the
   1962 Breviary; this file only fetches and displays it. */
(function () {
  'use strict';
  // three Offices: the Breviary as in force in 1954 (data/office/), the Breviary of 1909 (Cormier: the medieval Dominican psalter, data/office1909/)
  // and that of 1962, by the rubrics of 1960 (data/office1962/, tools/office/o62; Joseph, 25 Dec 2026: "implement the 1962 office as an option")
  var BASES = {'1954': 'data/office/', '1909': 'data/office1909/', '1962': 'data/office1962/', bmv: 'data/officebmv/', bmv09: 'data/officebmv09/', dead: 'data/officedead/', dead09: 'data/officedead09/'}, BASE = BASES['1954'];
  // the Little Office of Our Lady (tools/office/bmv/build.py): 'bmv' the Officium parvum of 1924 "pro recitatione privata", 'bmv09' the daily Office of 1909.
  // One file for the whole year: the Hours by season, the season of each date; its psalms are those of the two Psalters
  var PSALT = {'data/officebmv/': 'data/office/', 'data/officebmv09/': 'data/office1909/', 'data/officedead/': 'data/office/', 'data/officedead09/': 'data/office1909/'};
  function isBmv(r) { return r === 'bmv' || r === 'bmv09'; }
  var BMVT = {a: 'Per annum', s: 'A Septuagesima ad Pascha', v: 'Per Adventum', n: 'A Nativitate Domini ad Purificationem', t: 'A Nativitate Domini ad Purificationem', p: 'Tempore Paschali', c: 'Tempore Ascensionis'};
  function bmvDay(J, key) {
    var c = J.days[key]; if (!c) throw new Error('no day');
    var h = {}; Object.keys(J.rows).forEach(function (x) { var z = x === 'Vespera' ? c[1] : x === 'Completorium' ? c[2] : c[0]; h[x] = J.rows[x].x || J.rows[x][x === 'Matutinum' ? z + c[3] : z]; });
    var nm = 'Officium ' + (J.when ? 'quotidianum' : 'parvum') + ' B. Mariæ V. ~ '; return {t: [nm + BMVT[c[0]]], tv: [nm + BMVT[c[1]]], src: 'b24a', bmv: 1, h: h, b: J.b, when: J.when};
  }
  // the Office of the Dead for any day (tools/office/dead/build.py; Joseph, 25 Dec 2026: "Have you added office for the dead"): 'dead' of 1924, 'dead09' of 1909.
  // Its three Hours in their order; the prayers by the one it is said for (Settings of this page: deadFor, deadAnn), as the book prints them by cases
  function isDead(r) { return r === 'dead' || r === 'dead09'; }
  var WHO = [['o', 'The brethren, family and benefactors'], ['m', 'A man'], ['f', 'A woman'], ['s', 'A priest'], ['e', 'A bishop'], ['a', 'An anniversary']];
  var WHOLA = {o: 'Pro defunctis Fratribus, Sororibus, Familiaribus et Benefactoribus', m: 'Pro uno Defuncto', f: 'Pro uno Defuncto', s: 'Pro uno Defuncto', e: 'Pro uno Defuncto', a: 'In omni Anniversario'};
  function deadFor() { var w = 'o', p = ''; try { w = localStorage.getItem('deadFor') || 'o'; p = localStorage.getItem('deadAnn') === '1' ? '+' : ''; } catch (e) {} if (!WHOLA[w]) w = 'o'; return {w: w, k: w + (/[mfse]/.test(w) ? p : ''), p: !!p}; }
  function deadDay(J) {
    var k = deadFor(), h = {}; Object.keys(J.rows).forEach(function (x) { h[x] = J.rows[x].map(function (r) { return r[0] === '@pray' ? J.pray[k.k][x] : r; }); });
    var t = 'Officium Defunctorum ~ ' + WHOLA[k.w]; return {t: [t], tv: [t], src: 'b24a', dead: 1, h: h, b: J.b};
  }
  function askDay(base, key) {
    if (/dead/.test(base)) return getJSON(base + 'dead.json').then(deadDay);
    return PSALT[base] ? getJSON(base + 'bmv.json').then(function (J) { return bmvDay(J, key); }) : getJSON(base + key.slice(0, 4) + '/' + key.slice(5) + '.json');
  }
  var HOURS = [
    ['Matutinum', 'Ad Matutinum', 'Matins'], ['Laudes', 'Ad Laudes', 'Lauds'], ['Prima', 'Ad Primam', 'Prime'],
    ['Tertia', 'Ad Tertiam', 'Terce'], ['Sexta', 'Ad Sextam', 'Sext'], ['Nona', 'Ad Nonam', 'None'],
    ['Vespera', 'Ad Vesperas', 'Vespers'], ['Completorium', 'Ad Completorium', 'Compline']
  ];
  // the Office of the Dead on the Anniversaries of the Order (4 Feb., 12 July, 6 Sept., 10 Nov., or the next free day): a section of its own after
  // Compline, only on the days whose text has it (DEAD_ON: set when the day is read)
  var DEAD = ['Defunctorum', 'Officium Defunctorum', 'Office of the Dead'], DEAD_ON = {};
  // the fifteen Gradual Psalms, which the books print before the Little Office: beside its Hours, not in their turn
  var GRAD = ['Graduales', 'Psalmi Graduales', 'Gradual Psalms'];
  function hoursOf(d) { return isDead(state.rite) ? [HOURS[6], HOURS[0], HOURS[1]] : isBmv(state.rite) ? HOURS.concat([GRAD]) : d && DEAD_ON[state.rite + iso(d)] ? HOURS.concat([DEAD]) : HOURS; }
  function inTurn() { var i = -1, L = hoursOf(state.date).filter(function (h) { return h !== GRAD; }); L.forEach(function (h, k) { if (h[0] === state.hour) i = k; }); return {L: L, i: i}; }
  var $ = function (s) { return document.querySelector(s); };
  var cache = {}, common = null, shards = {}, range = null;
  var state = {date: null, hour: null, lang: 'both', priest: false, chant: false, rite: '1954', alone: false, full: false, next: false};
  var chantMap = null;
  // the Office ranking engine for the 1954 Breviary (js/orank.js on js/mrank.js and data/kalendar39.js): pre-1955 ranks,
  // concurrence, preces, Te lucis. Used for the 1954 Office only; the 1909 Office is generated complete.
  var ORK = null, orkCache = {};
  function ork(d) {
    d = d || state.date;
    if (state.rite !== '1954' || !d || !window.OPOfficeRank || !window.OPMissalRank || !window.KAL39) return null;
    try {
      if (!ORK) ORK = OPOfficeRank(window.KAL39, window.OPMissalRank);
      var k = iso(d);
      return orkCache[k] || (orkCache[k] = ORK.day(d));
    } catch (e) { return null; }
  }
  // does the day's text (1962-based data) keep the same Office as the 1954 calendar? (significant words of the two titles)
  function sameOffice(day, r) {
    var t = (day.t && day.t[0]) || '', words = function (x) {
      return (x || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/æ/g, 'ae').replace(/j/g, 'i').replace(/~.*$/, '')
        .split(/[^a-z]+/).filter(function (w) { return w.length > 3 && !/^(sancti|sanctae|beati|beatae|conf|confessoris|virg|virginis|mart|martyris|episcopi|papae|ordinis|praedicatorum|classis|duplex|octava|octavam|infra|festum|commemoratio)$/.test(w); })
        .map(function (w) { return w.slice(0, 5); });
    };
    if (!r.title) return /^(Feria|Dominica|Sabbato|Hebdomada|Die |Diei |In )/.test(t);
    if (r.cls === 'BVM') return /Sanct(æ|ae) Mari(æ|ae) Sabbato/.test(t);
    var a = words(t), b = words(r.title);
    return a.some(function (w) { return b.indexOf(w) >= 0; });
  }

  function riteOf(r) { return BASES[r] ? r : '1954'; }
  function setRite(r) {
    r = riteOf(r); if (r === state.rite) return false;
    state.rite = r; BASE = BASES[r]; cache = {}; common = null; shards = {}; range = null; return true;
  }
  try {
    state.lang = 'both';
    state.priest = localStorage.getItem('officePriest') === '1';
    state.alone = localStorage.getItem('officeAlone') === '1';
    state.full = localStorage.getItem('officeFull') === '1';
    state.allHy = localStorage.getItem('officeAllHy') === '1';      // every strophe of the hymn, every verse of the psalms in notes
    state.allPs = localStorage.getItem('officeAllPs') === '1';
    state.next = localStorage.getItem('officeNext') === '1';
    state.pretL = localStorage.getItem('officePret') === '1';
    state.chant = localStorage.getItem('officeChant') === '1';
    state.rdEn = localStorage.getItem('officeReadEn') === '1';
    state.rite = riteOf(localStorage.getItem('officeRite'));
    BASE = BASES[state.rite];
  } catch (e) {}

  function pad(n) { return (n < 10 ? '0' : '') + n; }
  var WD = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'], MO = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  function shortDate(d) {
    var t = (window.OPPlace ? OPPlace.now() : new Date()); t.setHours(0, 0, 0, 0);
    return WD[d.getDay()] + ' ' + d.getDate() + ' ' + MO[d.getMonth()] + ' ' + d.getFullYear() + (+d === +t ? ' · Today' : '');
  }
  function iso(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function parseIso(s) { var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || ''); return m ? new Date(+m[1], +m[2] - 1, +m[3]) : null; }
  function addDays(d, n) { var x = new Date(d); x.setDate(x.getDate() + n); return x; }
  function esc(s) { return String(s).replace(/\[([^\[\]]{2,})\]/g, '$1').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  // a value that a script reads back from the page (the strophes of a hymn, a tone in GABC): kept whole. esc() takes away the square brackets that the text is
  // not to show, and a list of strophes without its brackets could not be read: the strophes in notes were then not drawn at all (26 to 27 Dec 2026)
  function att(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function bare(s) { return String(s).replace(/\[([^\[\]]{2,})\]/g, '$1'); }
  function getJSON(url) {
    if (!cache[url]) {
      var early = window.OPE && OPE[url]; if (early) delete OPE[url];      // asked for at the head of office.html
      var ask = function () { return fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }); };
      cache[url] = early ? early.catch(ask) : ask();
      cache[url].catch(function () { delete cache[url]; });
    }
    return cache[url];
  }

  // a sensible default hour for the time of day
  function hourNow() {
    var h = (window.OPPlace ? OPPlace.now() : new Date()).getHours();
    return h < 5 ? 'Matutinum' : h < 8 ? 'Laudes' : h < 9 ? 'Prima' : h < 11 ? 'Tertia' : h < 14 ? 'Sexta'
      : h < 16 ? 'Nona' : h < 20 ? 'Vespera' : 'Completorium';
  }

  // ---------- markup ----------
  var TAGS = {r: '<span class="r">', c: '<span class="r ini">', n: '<span class="r vn">', k: '<span class="k">', h: '<span class="r">'};
  function fmt(line) {
    line = line.replace(/^\u2060/, '').replace(/^<r>℟\.br\.<\/r>/, '<r>℟.</r>');   // (℟.br.: a short responsory, for the chant; written out in full, it is shown as any ℟.)
    if (window.OPNames && state.rite !== '1962') line = OPNames.en(OPNames.la(line));   // (1962 writes the names as its own calendar has them)
    // a psalm verse shows only its verse number, in the margin (the psalm's number is in its title above)
    line = line.replace(/^<n>\d+:(\d+[a-z]?)<\/n>\s*/, '<n>$1</n>').replace(/^<r>[℣℟]\.<\/r>\s*((?:Glória Patri|Sicut erat|Glory be|As it was)[^\n]* \* )/, '$1');
    var s = esc(line).replace(/&lt;(\/?)([rcnkh])&gt;/g, function (m, close, t) { return close ? '</span>' : TAGS[t]; }).replace(/&lt;br&gt; ?/g, '<br>');   // (<br>: the verses of a strophe, finish24.py)
    s = s.replace(/ ⟨(\d+)(\w*)⟩/g, ' <button type="button" class="rx-n" data-n="$1$2" aria-expanded="false" aria-label="Cæremoniale O.P., n. $1" title="Cæremoniale O.P., n. $1">ⓘ</button>');
    return s.replace(/([✠✙])/g, '<span class="r">$1</span>').replace(/ \* /g, ' <span class="r">*</span> ')
      .replace(/ † /g, ' <span class="r">†</span> ').replace(/ \+ /g, ' <span class="r">✠</span> ');
  }
  function blockText(id, day) { if (id === '@preces-la') return PRECES.la; if (id === '@preces-en') return PRECES.en; if (id === '@precesP-la') return PRECESP.la; if (id === '@precesP-en') return PRECESP.en;
    var mx = /^@x:([^:]+):(\w+)$/.exec(id); if (mx) return xform(blockText(mx[1], day), mx[2]); var raw = (day.b && day.b[id]) || (common && common[id]) || ''; if (state.rite !== '1954' || (day && day.src === 'b24a')) return raw;   // (the books' own text: no change by season)
   
    return complineSeason(maryText(lentText(teLucisText(raw, day), day), day)); }
  // Compline in Christmastide (Completorium O.P. 1949 pp. 38-39 and the Antiphonarium 1933): In manus with Alleluia daily
  // to the Octave of the Epiphany; at the Nunc dimittis 'Alleluia. Verbum caro' to the Epiphany, then 'Alleluia. Omnes de Saba'.
  // C49 pp. 20-21: the Hebdomadarius (a priest) says Dominus vobiscum before the prayer and the Benedicamus
  function dvPriest(t) {
    return t.replace(/Dómine, exáudi oratiónem meam\.\n<r>℟\.<\/r> Et clamor meus ad te véniat\.\n(?=<c>O<\/c>rémus\.\n<c>V<\/c>ísita|<r>℣\.<\/r> Benedicámus)/, 'Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\n')
            .replace(/Lord, hear my prayer\.\n<r>℟\.<\/r> And let my cry come unto thee\.\n(?=<c>L<\/c>et us pray\.\n<c>V<\/c>isit|<r>℣\.<\/r> Let us bless)/, 'The Lord be with you.\n<r>℟.</r> And with thy spirit.\n');
  }
  var DOX = {
    natus: ['Glória tibi, Dómine,\nQui natus es de Vírgine,\nCum Patre et Sancto Spíritu,\nIn sempitérna sǽcula.', 'Glory to thee, O Lord,\nWho wast born of the Virgin,\nWith the Father and the Holy Spirit,\nUnto everlasting ages.'],
    epi: ['Glória tibi, Dómine,\nQui apparuísti hódie,\nCum Patre et Sancto Spíritu,\nIn sempitérna sǽcula.', 'Glory to thee, O Lord,\nWho hast appeared this day,\nWith the Father and the Holy Spirit,\nUnto everlasting ages.'],
    hf: ['Jesu, tuis obédiens\nQui factus es paréntibus,\nCum Patre summo ac Spíritu\nSemper tibi sit glória.', 'O Jesu, who wast subject to\nThy parents, glory be to thee,\nWith the most high Father and the Spirit,\nFor evermore.'],
    scj: ['Glória tibi, Dómine,\nQui Corde fundis grátiam,\nCum Patre et Sancto Spíritu,\nIn sempitérna sǽcula.', 'Glory to thee, O Lord,\nWho pourest forth grace from thy Heart,\nWith the Father and the Holy Spirit,\nUnto everlasting ages.'],
    pii: ['Pii Maríæ sérvuli,\nChristi redémpti sánguine,\nTantum dolórem flébili\nRecogitáte lúmine.', 'Ye servants of Mary,\nRedeemed by the blood of Christ,\nWith tearful eyes call to mind\nSo great a sorrow.'],
    sit: ['Sit summa Christo glória,\nAmára cujus pássio\nÆtérna nobis gáudia\nMatrísque det compássio.', 'To Christ be highest glory,\nWhose bitter Passion\nAnd his Mother\'s compassion\nGive us joys eternal.'],
    sceptra: ['Glória tibi, Dómine,\nQui sceptra mundi témperas,\nCum Patre et Sancto Spíritu,\nIn sempitérna sǽcula.', 'Glory to thee, O Lord,\nWho rulest the sceptres of the world,\nWith the Father and the Holy Spirit,\nUnto everlasting ages.'],
    maria: ['María, Mater grátiæ,\nMater misericórdiæ,\nTu nos ab hoste prótege,\nEt hora mortis súscipe.', 'Mary, Mother of grace,\nMother of mercy,\nShield us from the enemy,\nAnd receive us at the hour of death.']
  };
  var DOXOF = {domtr: ['epi'], mdol: ['pii', 'sit'], ros: ['maria', 'natus'], ck: ['sceptra'], nat: ['natus'], hn: ['natus'], hn2: ['natus'], cc: ['natus'], epi: ['epi'], hf: ['hf'], scj: ['scj'], bvma: ['maria', 'natus'], bvmb: ['maria', 'natus']};
  // Te lucis: the doxology of the feast or season in place of Praesta, Pater (C49 pp. 38-45, 70-79)
  function teLucisText(t, day) {
    if (!/e lucis ante términum|efore the ending of the day/.test(t) || !day) return t;
    var k = teLucisTune(makeToneCtx(day, 'Completorium'), state.date), ds = k && DOXOF[k];
    if (!ds) return t;
    var en = /efore the ending/.test(t) ? 1 : 0;
    var rep = ds.map(function (d) { var x = DOX[d][en]; return '<h>' + x.charAt(0) + '</h>' + x.slice(1); }).join('\n\n') + '\nAmen.';
    return t.replace(/<h>P<\/h>ræsta, Pater omnípotens,[\s\S]*?Amen\./, rep).replace(/<h>O<\/h> Father, that we ask be done,[\s\S]*?Amen\./, rep);
  }
  // Lent and Passiontide (C49 pp. 46-48): from the Saturday after Ash Wednesday to the Saturday before Passion Sunday,
  // R. In pace on Saturdays, Sundays and feasts, R. In manus on other days; from then to Wednesday in Holy Week,
  // R. In manus without Gloria Patri when of the season, with it on saints' feasts
  function lentResp(day) {
    var d = state.date; if (!d) return null;
    var E = easterOf(d.getFullYear()), f = Math.round((new Date(d.getFullYear(), d.getMonth(), d.getDate()) - E) / 864e5);
    if (f < -43 || f > -4) return null;
    var title = makeToneCtx(day, 'Completorium').title, feast = !/^(Feria|Dominica|Sabbato|Hebdomada)/.test(title), rk = ork();
    if (rk) feast = !/^(FER|FERM|FERP|VIG|SUN|SUN1|SUN2|INOCT)$/.test(rk.cls);   // the pre-1955 Office (js/orank.js)
    if (f <= -16) return (d.getDay() === 6 || d.getDay() === 0 || feast) ? 'pace' : 'manus';
    return feast ? 'manus' : 'manusPass';
  }
  var RESP = {
    head: ['\n\n<h>Responsorium</h>\n<n>On a Double or Totum Duplex it is sung by two Friars standing in the middle of the choir; otherwise by the Friar appointed, in his stall.</n>\n', '\n\n<h>Responsory</h>\n'],
    pace: ['<n>It is begun by the Friar who sings its verse; the choir sits for the verse.</n>\n<r>℟.br.</r> In pace in idípsum * Dórmiam et requiéscam.\n<r>℣.</r> Si dédero somnum óculis meis, et pálpebris meis dormitatiónem. * Dórmiam.\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto.\n<r>℟.</r> In pace in idípsum dórmiam et requiéscam.',
           '<r>℟.</r> In peace in the selfsame * I will sleep and I will rest.\n<r>℣.</r> If I shall give sleep to mine eyes, or slumber to mine eyelids. * I will sleep.\n<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost.\n<r>℟.</r> In peace in the selfsame I will sleep and I will rest.'],
    manus: ['<r>℟.br.</r> In manus tuas, Dómine, * Comméndo spíritum meum.\nIn manus.\n<r>℣.</r> Redemísti me, Dómine, Deus veritátis. * Comméndo.\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. In manus.',
            '<r>℟.</r> Into thy hands, O Lord, * I commend my spirit. Into thy hands.\n<r>℣.</r> Thou hast redeemed us, O Lord, God of truth. * I commend.\n<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost. Into thy hands.'],
    manusPass: ['<r>℟.br.</r> In manus tuas, Dómine, * Comméndo spíritum meum.\nIn manus.\n<r>℣.</r> Redemísti me, Dómine, Deus veritátis. * Comméndo spíritum meum.\n<r>℟.</r> In manus tuas, Dómine, comméndo spíritum meum.',
                '<r>℟.</r> Into thy hands, O Lord, * I commend my spirit. Into thy hands.\n<r>℣.</r> Thou hast redeemed us, O Lord, God of truth. * I commend my spirit.\n<r>℟.</r> Into thy hands, O Lord, I commend my spirit.']
  };
  function lentText(t, day) {
    if (!/(Capitulum|Chapter)<\/h>\n<r>Jer(em)?\. 14<\/r>/.test(t) || /Responsor/.test(t)) return t;
    var k = lentResp(day); if (!k) return t;
    var en = /Chapter/.test(t) ? 1 : 0;
    return t + RESP.head[en] + RESP[k][en];
  }
  // feasts of Our Lady (C49 pp. 74-80, 81, 86-94, 101-105): the psalms of Sunday under Virgo Maria (or a proper antiphon),
  // at the Nunc dimittis Corde et animo, or Sub tuum on the feasts that the book names
  var MARY = {
    vm: ['Virgo María, non est tibi símilis nata in mundo inter mulíeres, florens ut rosa, fragrans sicut lílium: ora pro nobis, sancta Dei Génitrix.',
         'O Virgin Mary, none like thee hath been born in the world among women, blooming as the rose, fragrant as the lily: pray for us, holy Mother of God.'],
    sdg: ['Sancta Dei Génitrix, Virgo semper María, intercéde pro nobis ad Dóminum Deum nostrum.', 'Holy Mother of God, Mary ever Virgin, intercede for us with the Lord our God.'],
    ev: ['Ecce Virgo concípiet, et páriet Fílium, et vocábitur nomen ejus Emmánuel.', 'Behold, a Virgin shall conceive, and bear a Son, and his name shall be called Emmanuel.'],
    st: ['Sub tuum præsídium confúgimus, sancta Dei Génitrix: nostras deprecatiónes ne despícias in necessitátibus, sed a perículis cunctis líbera nos semper, Virgo benedícta.',
         'We fly to thy patronage, O holy Mother of God: despise not our petitions in our necessities, but deliver us always from all dangers, O blessed Virgin.'],
    ea: ['Ecce ancílla Dómini: fiat mihi secúndum verbum tuum.', 'Behold the handmaid of the Lord: be it done unto me according to thy word.']
  };
  function maryAnts(day) {
    var d = state.date; if (!d || !day || state.rite !== '1954') return null;      // (the texts of 1909 have their own antiphons already)
    var title = makeToneCtx(day, 'Completorium').title; if (!isMary(title)) return null;
    var md = (d.getMonth() + 1) * 100 + d.getDate(), f = Math.round((new Date(d.getFullYear(), d.getMonth(), d.getDate()) - easterOf(d.getFullYear())) / 864e5);
    if (/Purificatio/.test(title) || md === 202 || md === 201) return {ps: 'sdg'};
    if (/Annuntiatio/.test(title) || md === 325 || md === 324) return {ps: 'ev', nd: 'ea'};
    var sub = /Assumpt|Nominis Mari|Septem Dolor|Mediatric/.test(title) || [814, 815, 911, 912, 914, 915, 530, 531].indexOf(md) >= 0 || f === -10 || f === -9;
    return {ps: 'vm', nd: sub ? 'st' : null};
  }
  function maryText(t, day) {
    if (!/<r>Ant\.<\/r> (Miserére|Have mercy)|<r>Ant\.<\/r> (Corde et ánimo|With heart and soul)/.test(t)) return t;
    var m = maryAnts(day); if (!m) return t;
    var en = /Have mercy|With heart and soul|<h>Psalms|Psalm \d/.test(t) ? 1 : 0;
    var nw = {vm: 2, sdg: 1, ev: 2, st: 2, ea: 1}[m.ps], star = function (x) { var w = x.split(' '); return w.slice(0, nw).join(' ') + ' * ' + w.slice(nw).join(' '); };
    t = t.replace(/<r>Ant\.<\/r> (Miserére \* mihi|Have mercy \* on me)[^\n]*/, '<r>Ant.</r> ' + star(MARY[m.ps][en]))
         .replace(/<r>Ant\.<\/r> (Miserére mihi|Have mercy on me)[^\n]*/, '<r>Ant.</r> ' + MARY[m.ps][en]);
    if (m.nd) t = t.replace(/<r>Ant\.<\/r> (Corde et ánimo|With heart and soul)[^\n]*/g, '<r>Ant.</r> ' + MARY[m.nd][en]);
    return t;
  }
  function complineSeason(t) {
    t = dvPriest(t).replace('florens un rosa', 'florens ut rosa');
    var d = state.date; if (!d || !t || !/In manus tuas|Into thy hands|Salva nos, \*|Protect us, \*/.test(t)) return t;
    var md = (d.getMonth() + 1) * 100 + d.getDate(); if (!(md >= 1225 || md <= 113)) return t;
    t = t.replace('In manus tuas, Dómine, * Comméndo spíritum meum.\nIn manus.\n<r>℣.</r> Redemísti me, Dómine, Deus veritátis. * Comméndo.',
                  'In manus tuas, Dómine, comméndo spíritum meum, * Allelúia, allelúia.\nIn manus.\n<r>℣.</r> Redemísti me, Dómine, Deus veritátis. * Allelúia, allelúia.')
      .replace('Into thy hands, O Lord, * I commend my spirit. Into thy hands.\n<r>℣.</r> Thou hast redeemed us, O Lord, God of truth. * I commend.',
               'Into thy hands, O Lord, I commend my spirit, * Alleluia, alleluia. Into thy hands.\n<r>℣.</r> Thou hast redeemed us, O Lord, God of truth. * Alleluia, alleluia.');
    var epi = md >= 106 && md <= 113;
    var la = epi ? ['Allelúia. Omnes de Saba vénient, * allelúia: aurum et thus deferéntes, allelúia, allelúia.', 'Allelúia. Omnes de Saba vénient, allelúia: aurum et thus deferéntes, allelúia, allelúia.']
                 : ['Allelúia. * Verbum caro factum est, allelúia: et habitávit in nobis, allelúia, allelúia.', 'Allelúia. Verbum caro factum est, allelúia: et habitávit in nobis, allelúia, allelúia.'];
    var en = epi ? ['Alleluia. All they from Saba shall come, * alleluia, bringing gold and frankincense, alleluia, alleluia.', 'Alleluia. All they from Saba shall come, alleluia, bringing gold and frankincense, alleluia, alleluia.']
                 : ['Alleluia. * The Word was made flesh, alleluia, and dwelt among us, alleluia, alleluia.', 'Alleluia. The Word was made flesh, alleluia, and dwelt among us, alleluia, alleluia.'];
    return t.replace(/(<r>Ant\.<\/r> )Salva nos, \* Dómine[^\n]*/, '$1' + la[0]).replace(/(<r>Ant\.<\/r> )Salva nos, Dómine[^\n]*/, '$1' + la[1])
      .replace(/(<r>Ant\.<\/r> )Protect us, \* Lord[^\n]*/, '$1' + en[0]).replace(/(<r>Ant\.<\/r> )Protect us, Lord[^\n]*/, '$1' + en[1]);
  }
  function expand(text) {
    return text.split('\n').map(function (l) {
      if (l.charAt(0) !== '§') return l;
      var k = l.slice(1), sh = shards[k.slice(0, 2)] || {};
      // the verses of a canticle of the 1924 Psalter carry no number: marked (U+2060, unseen), so that they stand and are pointed as verses
      return (sh[k] || '').split('\n').map(function (v) { return v && !/^[<§]/.test(v) ? '\u2060' + v : v; }).join('\n');
    }).join('\n').split('\n');
  }
  // the hour's rows, said with or without a priest
  // Holy Saturday (C49 pp. 58-60): Compline as usual to the psalms, under the one antiphon Allelúia; after Ecce nunc the
  // Nunc dimittis at once with its antiphon of four Alleluias; Dominus vobiscum and the prayer Spiritum nobis
  var HOLYSAT = [['36189bfff7', 'bd62e26baf'], ['15ad8f25a1', 'a0e021ed94'], ['d4cc46ba42', '90fd4abbec'], ['35d01ad901', 'c9e02f1e9a'],
                 ['@x:e83ddd5568:hs', '@x:c1162e3e14:hs'], ['96b66025d7', 'e6f33d5910'], ['@x:ce328a6ba1:hs', '@x:7f9d6b930f:hs'],
                 ['@x:dff7e0c6b0:hs', '@x:0a624972d8:hs'], ['@x:690c2baea0:sn', '@x:c55577a1eb:sn'], ['e5045c9ece', '7f9023f752'], ['dd930c0583', '8065596881']];
  var SPIRITUM = ['<c>S</c>píritum nobis, Dómine, tuæ caritátis infúnde: ut quos sacraméntis Paschálibus satiásti, tua fácias pietáte concórdes.\nPer Dóminum nostrum Jesum Christum Fílium tuum, qui tecum vivit et regnat in unitáte ejúsdem Spíritus Sancti Deus: per ómnia sǽcula sæculórum.',
                  '<c>P</c>our forth upon us, O Lord, the Spirit of thy love: that those whom thou hast fed with the paschal sacraments may by thy loving-kindness be made of one mind.\n<h>T</h>hrough Jesus Christ, thy Son our Lord, Who liveth and reigneth with thee, in the unity of the same Holy Ghost, God, world without end.'];
  var AL4 = ['Allelúia, allelúia, allelúia, allelúia.', 'Alleluia, alleluia, alleluia, alleluia.'];
  function xform(t, how) {
    if (how === 'hs') {
      t = t.replace(/<r>Ant\.<\/r> Allelúia, \* allelúia, allelúia\./, '<r>Ant.</r> Allelúia.').replace(/<r>Ant\.<\/r> Alleluia, \* alleluia, alleluia\./, '<r>Ant.</r> Alleluia.')
           .replace(/\n<r>Ant\.<\/r> Allel[uú]ia, allel[uú]ia, allel[uú]ia\.$/, '');
      if (/Nunc dimittis/.test(t)) {
        var en = /Canticle/.test(t) ? 1 : 0;
        t = t.replace(/\n<r>Ant\.<\/r> [^\n]*\n(<r>Cantic)/, en ? '\n<n>After the last psalm the Nunc dimittis follows at once.</n>\n$1' : '\n<n>Post Psalmum Ecce nunc sequitur immediate Canticum.</n>\n$1').replace(/<r>Ant\.<\/r> [^\n]*$/, '<r>Ant.</r> ' + AL4[en]);
      }
    }
    if (how === 'al4') t = t.replace(/(<r>Ant\.<\/r> )Allelúia, (\* )?allelúia, allelúia\./g, function (m, a, st) { return a + 'Allelúia, ' + (st || '') + 'allelúia, allelúia, allelúia.'; })
                            .replace(/(<r>Ant\.<\/r> )Alleluia, (\* )?alleluia, alleluia\./g, function (m, a, st) { return a + 'Alleluia, ' + (st || '') + 'alleluia, alleluia, alleluia.'; });
    if (how === 'tri133' || how === 'tri133en') t = t.replace(/\n<r>Ant\.<\/r> Christus[^\n]*$/, how === 'tri133en' ? '\n<n>After Ecce nunc the Nunc dimittis follows at once.</n>' : '\n<n>Finito Psalmo Ecce nunc, immediate sequitur Canticum.</n>');
    if (how === 'tri1' || how === 'tri1en') t = t.replace(/<r>Special Completorium<\/r>\n\n/, how === 'tri1en' ?
        '<h>Psalms</h>\n<n>Jube domne, the blessing, the lesson, Adjutorium, Confiteor, Converte nos and Deus in adjutorium are omitted. When the Friars, bowing profoundly, have said the Pater noster silently, at a sign from the Prior all stand, turn to the altar and sign themselves; the antiphon is begun at once, and the psalms of Sunday are said in a moderate voice, without Gloria Patri.</n>\n' :
        '<h>Psalmi</h>\n<n>Non dicitur Jube, domne, neque Lectio, Adjutorium, Confiteor, Convérte nos aut Deus, in adjutorium. Fratribus profunde inclinatis et Pater noster submissa voce dicto, ad signum Prioris omnes erecti versis vultibus ad altare se signant; statim inchoatur Antiphona, et dicuntur Psalmi de Dominica voce mediocri, sine Glória Patri.</n>\n');
    if (/^tri(Thu|Fri)(en)?$/.test(how)) {
      var fri = /Fri/.test(how), E2 = /en$/.test(how);
      var before = (fri ? (E2 ? '<n>All prostrate again and say the Pater noster silently; then both choirs say alternately, without chant:</n>\n<r>Psalm 50</r>\n§05.78bd93ec68\n' : '<n>Iterum prosternunt se et dicunt secreto Pater noster; deinde ab utroque Choro alternatim sine cantu:</n>\n<r>Psalmus 50</r>\n§05.53ee802b60\n') : '') +
                   (E2 ? '<n>At once, with nothing before it, the Hebdomadarian says the prayer:</n>\n' : '<n>Sine intervallo, absque Dóminus vobíscum et absque Orémus, dicit Hebdomadarius Orationem:</n>\n');
      var after = E2 ? '<n>Amen is not answered; Dominus vobiscum, Benedicamus Domino and the blessing are omitted; the Salve Regina is not sung and there is no sprinkling with holy water. Bowing profoundly, the Friars say the Pater noster and the Credo silently, and at a sign from the Prior all rise.</n>'
                     : '<n>Non respondetur Amen, nec dicitur Dóminus vobíscum, neque Benedicámus Dómino; benedictio non datur, omittitur Antiphona Salve, Regína, nec fit aquæ benedictæ aspersio; sed Fratres profunde inclinati dicunt Pater noster et Credo in Deum, factoque signo a Priore surgunt omnes.</n>';
      t = t.replace(/\n(<c>[RL]<\/c>)/, '\n' + before + '$1').replace(/torméntum:/, 'torméntum.').replace(/\n<n>Non dicitur <k>Qui tecum[\s\S]*$/, '\n' + after);
      if (E2) t = t.replace(/(\n<c>L<\/c>ook down[^\n]*)(\n<n>[\s\S]*)?$/, '$1\n' + after);
    }
    if (how === 'fer4' || how === 'fer4en') t = how === 'fer4en'
      ? '<n>Wednesday in Holy Week (C49 p. 55): there are no prostrations and no preces; holy water is sprinkled during the psalms or the Nunc dimittis. The blessing is given, but the Salve Regina is not sung: at once Fidelium animae is said, and the Friars, bowing profoundly, say the Pater noster and the Credo.</n>'
      : '<n>Feria IV Majoris Hebdomadæ (C49 p. 55): absque prostrationibus et absque Precibus; dum cantantur Psalmi vel Canticum, aqua benedicta aspergitur. Benedictio datur; non cantatur Antiphona Salve, Regína, sed statim subditur Fidélium ánimæ; quo dicto Fratres profunde inclinati dicunt Pater noster et Credo in Deum.</n>';
    if (how === 'sn') {
      var e = /Prayer/.test(t) ? 1 : 0;
      t = t.replace(/<r>℣\.<\/r> [^\n]*\n<r>℟\.<\/r> [^\n]*\n/, e ? '<r>℣.</r> The Lord be with you.\n<r>℟.</r> And with thy spirit.\n' : '<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\n')
           .replace(/(<c>[OL]<\/c>(rémus|et us pray)\.\n)[\s\S]*(\n<r>℟\.<\/r> Amen\.)/, '$1' + SPIRITUM[e] + '$3');
    }
    return t;
  }
  // The Martyrology and the Pretiosa after Lauds (Settings; Joseph, 10 Dec 2026: "offer both places by a setting"). Cæremoniale 1869, n. 292: "Post Benedicamus Laudum ... vel
  // similiter post Primam, si Laudes ante mediam noctem absolvantur"; n. 291: Fidelium, Pater noster and the rest "dicuntur post Pretiosa". The data have them at Prime. At
  // Lauds they are set after the Benedicamus, and the ending of Lauds after them, without its Fidelium, which the Pretiosa has; Prime then ends as Terce does. On the days
  // whose Lauds have no Benedicamus (the three days before Easter, All Souls) they stay at Prime.
  var BENED = /^(?:⟦[^⟧]*⟧)?<r>℣\.<\/r> Benedicámus Dómino/;
  function cutEnd(row, day) {       // the last row of an Hour in two: up to the answer to the Benedicamus, and after it
    var la = blockText(row[0], day).split('\n'), en = blockText(row[1], day).split('\n'), i = -1;
    la.forEach(function (l, k) { if (BENED.test(l)) i = k; });
    while (i >= 0 && i < la.length && !/℟\.<\/r>/.test(la[i])) i++;
    if (i < 0 || i >= la.length || la.length !== en.length) return null;
    return [[la.slice(0, i + 1), en.slice(0, i + 1)], [la.slice(i + 1), en.slice(i + 1)]];
  }
  function mkRow(day, name, la, en) { day.b = day.b || {}; day.b['pt:' + name + ':la'] = la.join('\n'); day.b['pt:' + name + ':en'] = en.join('\n'); return ['pt:' + name + ':la', 'pt:' + name + ':en']; }
  function pretAt(day, hour, rows) {
    if (!state.pretL || (hour !== 'Laudes' && hour !== 'Prima') || !day.h.Laudes || !day.h.Prima) return rows;
    var P = day.h.Prima, L = day.h.Laudes, T = day.h.Tertia || [], k = -1, q = -1;
    P.forEach(function (r, i) { if (k < 0 && /^<h>Martyrolog/.test(blockText(r[0], day))) k = i; });
    L.forEach(function (r, i) { if (blockText(r[0], day).split('\n').some(function (l) { return BENED.test(l); })) q = i; });
    if (k < 1 || q < 0) return rows;
    if (hour === 'Laudes') {
      var c = q === L.length - 1 ? cutEnd(L[q], day) : null;
      if (!c) return L.concat(P.slice(k));      // (Christmas Day, Easter: Lauds end with the Mass)
      var tl = c[1][0], te = c[1][1], f = -1, hd = [[], []], tail = [[], []]; tl.forEach(function (l, i) { if (f < 0 && /<r>℣\.<\/r> Fidélium ánimæ/.test(l)) f = i; });
      tl.forEach(function (l, i) {       // its Fidelium (who says it, the Amen, the bow) is that of the Pretiosa; what the book adds to the Benedicamus stays with it
        if (f >= 0 && (i === f || i === f + 1 || (i === f + 2 && /profunde inclinant/.test(l)) || (i < f && /Fidélium dicit/.test(l)))) return;
        var to = i < f && !/subditur|non sequ[ai]tur/.test(l) ? hd : tail; to[0].push(l); to[1].push(te[i]);
      });
      return L.slice(0, q).concat([mkRow(day, 'l1', c[0][0].concat(hd[0]), c[0][1].concat(hd[1]))], P.slice(k), tail[0].length ? [mkRow(day, 'l2', tail[0], tail[1])] : []);
    }
    var last = P[k - 1], pl = blockText(last[0], day).split('\n'), pe = blockText(last[1], day).split('\n'), t = T.length ? cutEnd(T[T.length - 1], day) : null;
    if (pl.length === pe.length && /Calendas legit/.test(pl[pl.length - 1])) { pl.pop(); pe.pop(); }
    if (t && pl.length === pe.length) { pl = pl.concat(t[1][0]); pe = pe.concat(t[1][1]); }
    return P.slice(0, k - 1).concat([mkRow(day, 'p', pl, pe)]);
  }
  function rowsOf(day, hour) {
    if (isBmv(state.rite) || isDead(state.rite)) return day.h[hour] || [];
    if (state.rite === '1909') return pretAt(day, hour, day.h[hour] || []);   // the 1909 Office is generated complete
    // the 1954 Office rebuilt entirely from the Breviarium S.O.P. 1924 (tools/office/b24/assemble24.py): complete as it is,
    // its Preces and ending of the Hours included
    if (day.src === 'b24a' || day.src === 'o62') return pretAt(day, hour, day.h[hour] || []);
    var fE = state.date ? Math.round((new Date(state.date.getFullYear(), state.date.getMonth(), state.date.getDate()) - easterOf(state.date.getFullYear())) / 864e5) : 99;
    if (hour === 'Completorium' && fE === -1 && common) return HOLYSAT;
    var rows = day.h[hour] || [], p = state.priest && day.p && day.p[hour];
    // the last days of Holy Week (pp. 55-58)
    if (hour === 'Completorium' && (fE === -3 || fE === -2)) rows = rows.map(function (r, i) {
      var t = blockText(r[0], day), d = fE === -2 ? 'Fri' : 'Thu';
      if (/Special Completorium/.test(t)) return ['@x:' + r[0] + ':tri1', '@x:' + r[1] + ':tri1en'];
      if (/Psalmus 133/.test(t)) return ['@x:' + r[0] + ':tri133', '@x:' + r[1] + ':tri133en'];
      if (/Canticum Simeonis/.test(t)) return ['@x:' + r[0] + ':tri' + d, '@x:' + r[1] + ':tri' + d + 'en'];
      if (/Hodie post Completorium/.test(t)) return null;
      return r;
    }).filter(Boolean);
    if (hour === 'Completorium' && fE === -4) rows = rows.map(function (r) {
      return /^<h>Ad processionem/.test(blockText(r[0], day)) ? ['@x:' + r[0] + ':fer4', '@x:' + r[1] + ':fer4en'] : r;
    });
    // Easter Sunday to Friday (pp. 61-62): the psalms under four Alleluias; to Tuesday, the prayer Spiritum nobis
    if (hour === 'Completorium' && fE >= 0 && fE <= 5) rows = rows.map(function (r) {
      var t = blockText(r[0], day);
      if (/<r>Ant\.<\/r> Allelúia, (\* )?allelúia, allelúia\./.test(t)) return ['@x:' + r[0] + ':al4', '@x:' + r[1] + ':al4'];
      if (fE <= 2 && /<h>Oratio<\/h>/.test(t) && /ísita, quǽsumus/.test(t)) return ['@x:' + r[0] + ':sn', '@x:' + r[1] + ':sn'];
      return r;
    });
    if (p) rows = p.all ? p.all : rows.map(function (row, i) { return p.i[i] || row; });
    // Preces at Prime (Antiphonarium O.P. 1933 p. 147): on the same days as at Compline, before the prayer
    if (hour === 'Prima' && precesAt(day, 'Prima')) {
      var atP = -1;
      rows.forEach(function (r, i) { if (atP < 0 && /^<h>Oratio/.test(blockText(r[0], day))) atP = i; });
      if (atP > 0) rows = rows.slice(0, atP).concat([['@precesP-la', '@precesP-en']], rows.slice(atP));
    }
    if (hour === 'Completorium' && precesAt(day, 'Completorium')) {
      var at = -1;
      rows.forEach(function (r, i) { if (at < 0 && /^<h>Oratio/.test(blockText(r[0], day))) at = i; });
      if (at > 0) rows = rows.slice(0, at).concat([['@preces-la', '@preces-en']], rows.slice(at));
    }
    return rows;
  }
  // Preces at Compline (Completorium O.P. 1949 pp. 19-20): on ferias and simple days, not on Sundays, feasts or within the
  // octaves of Christmas, Easter and Pentecost. Until the pre-1955 calendar is in, "simple" = a feria or a day of the IV class.
  // the 1954 Office: Brev. S.O.P. 1924, Rubr. gen. § XLII (pp. [47]-[48]), by js/orank.js (Prime of the day; Compline of the Office
  // of Vespers); the rule below stays as the fallback
  function precesAt(day, hour) {
    var rk = ork();
    if (rk) return hour === 'Prima' ? rk.preces.prima : rk.preces.completorium;
    return complinePreces(day);
  }
  function complinePreces(day) {
    var t = titleOf(day, 'Completorium'), d = state.date; if (!d) return false;
    var md = (d.getMonth() + 1) * 100 + d.getDate(), f = Math.round((d - easterOf(d.getFullYear())) / 864e5);
    if (md >= 1224 || md <= 101 || (f >= -1 && f <= 7) || (f >= 48 && f <= 56) || (f >= -4 && f <= -2)) return false;
    if (/^Dominica/.test(t) || /Sabbato/.test(t) && d.getDay() === 6 && /Dominica/.test(t)) return false;
    return (/^(Feria|Sabbato)/.test(t) && !/Sanct(æ|ae) Mari(æ|ae)/.test(t)) || /(^|[^I])IV\. classis/.test(t);
  }
  var CONF = {
    la: '<n>All bow profoundly, or prostrate as the season requires, and the Confession is made, the Prelate beginning:</n>\n<c>C</c>onfíteor Deo omnipoténti, et beátæ Maríæ semper Vírgini, et beáto Domínico Patri nostro, et ómnibus Sanctis, et vobis, fratres: quia peccávi nimis cogitatióne, locutióne, ópere et omissióne, mea culpa: precor vos oráre pro me.\n<n>Chorus:</n>\n<c>M</c>isereátur tui omnípotens Deus, et dimíttat tibi ómnia peccáta tua: líberet te ab omni malo, salvet, et confírmet in omni ópere bono, et perdúcat te ad vitam ætérnam.\n<r>℟.</r> Amen.\n<n>Chorus:</n>\n<c>C</c>onfíteor Deo omnipoténti, et beátæ Maríæ semper Vírgini, et beáto Domínico Patri nostro, et ómnibus Sanctis, et tibi, Pater: quia peccávi nimis cogitatióne, locutióne, ópere et omissióne, mea culpa: precor te oráre pro me.\n<n>Prælatus:</n>\n<c>M</c>isereátur vestri omnípotens Deus, et dimíttat vobis ómnia peccáta vestra: líberet vos ab omni malo, salvet, et confírmet in omni ópere bono, et perdúcat vos ad vitam ætérnam.\n<r>℟.</r> Amen.\n',
    en: '<n>All bow profoundly, or prostrate as the season requires, and the Confession is made, the Prelate beginning:</n>\n<c>I</c> confess to almighty God, to blessed Mary ever Virgin, to blessed Dominic our Father, to all the Saints, and to you, brethren, that I have sinned exceedingly in thought, word, deed and omission, through my fault: I beseech you to pray for me.\n<n>Choir:</n>\n<c>M</c>ay almighty God have mercy upon thee, forgive thee all thy sins, deliver thee from all evil, save and confirm thee in every good work, and bring thee to life everlasting.\n<r>℟.</r> Amen.\n<n>Choir:</n>\n<c>I</c> confess to almighty God, to blessed Mary ever Virgin, to blessed Dominic our Father, to all the Saints, and to thee, Father, that I have sinned exceedingly in thought, word, deed and omission, through my fault: I beseech thee to pray for me.\n<n>Prelate:</n>\n<c>M</c>ay almighty God have mercy upon you, forgive you all your sins, deliver you from all evil, save and confirm you in every good work, and bring you to life everlasting.\n<r>℟.</r> Amen.\n'
  };
  var PRECESP = {
    la: '<h>Preces</h>\n<n>Antiphonarium O.P. 1933 p. 147: as at Compline, with these versicles after Sed libera nos, and the Confession after the Credo.</n>\n<r>Cantor:</r> Kýrie, eléison. <r>Chorus:</r> Christe, eléison. Kýrie, eléison.\n' +
      '<n>All bow, or prostrate according to the season; the Pater noster is said silently; then the Hebdomadarian, rising a little, aloud:</n>\n' +
      '<r>℣.</r> Et ne nos indúcas in tentatiónem.\n<r>℟.</r> Sed líbera nos a malo.\n<r>℣.</r> Vivet ánima mea, et laudábit te.\n<r>℟.</r> Et judícia tua adjuvábunt me.\n' +
      '<r>℣.</r> Errávi sicut ovis quæ périit.\n<r>℟.</r> Quære servum tuum, Dómine, quia mandáta tua non sum oblítus.\n' +
      '<n>Then the Credo is said silently; the Hebdomadarian, standing upright and turned to the altar, aloud:</n>\n<r>℣.</r> Carnis resurrectiónem.\n<r>℟.</r> Vitam ætérnam. Amen.\n' + 'CONF' +
      '<r>℣.</r> Dignáre, Dómine, die isto.\n<r>℟.</r> Sine peccáto nos custodíre.',
    en: '<h>Preces</h>\n<n>As at Compline, with these versicles after But deliver us from evil, and the Confession after the Creed.</n>\n<r>Cantor:</r> Lord, have mercy. <r>Choir:</r> Christ, have mercy. Lord, have mercy.\n' +
      '<n>All bow, or prostrate according to the season; the Our Father is said silently; then the Hebdomadarian, rising a little, aloud:</n>\n' +
      '<r>℣.</r> And lead us not into temptation.\n<r>℟.</r> But deliver us from evil.\n<r>℣.</r> My soul shall live and shall praise thee.\n<r>℟.</r> And thy judgments shall help me.\n' +
      '<r>℣.</r> I have gone astray like a sheep that is lost.\n<r>℟.</r> Seek thy servant, O Lord, for I have not forgotten thy commandments.\n' +
      '<n>Then the Creed is said silently; the Hebdomadarian, standing upright and turned to the altar, aloud:</n>\n<r>℣.</r> The resurrection of the body.\n<r>℟.</r> And life everlasting. Amen.\n' + 'CONF' +
      '<r>℣.</r> Vouchsafe, O Lord, this day.\n<r>℟.</r> To keep us without sin.'
  };
  PRECESP.la = PRECESP.la.replace('CONF', CONF.la); PRECESP.en = PRECESP.en.replace('CONF', CONF.en);
  var PRECES = {
    la: '<h>Preces</h>\n<n>After the antiphon of the Nunc dimittis:</n>\n<r>Cantor:</r> Kýrie, eléison. <r>Chorus:</r> Christe, eléison. Kýrie, eléison.\n' +
      '<n>All bow, or prostrate according to the season; the Pater noster is said silently; then the Hebdomadarian, rising a little, aloud:</n>\n' +
      '<r>℣.</r> Et ne nos indúcas in tentatiónem.\n<r>℟.</r> Sed líbera nos a malo.\n<r>℣.</r> In pace in idípsum.\n<r>℟.</r> Dórmiam et requiéscam.\n' +
      '<n>Then the Credo is said silently; the Hebdomadarian, standing upright and turned to the altar, aloud:</n>\n' +
      '<r>℣.</r> Carnis resurrectiónem.\n<r>℟.</r> Vitam ætérnam. Amen.\n<r>℣.</r> Dignáre, Dómine, nocte ista.\n<r>℟.</r> Sine peccáto nos custodíre.',
    en: '<h>Preces</h>\n<n>After the antiphon of the Nunc dimittis:</n>\n<r>Cantor:</r> Lord, have mercy. <r>Choir:</r> Christ, have mercy. Lord, have mercy.\n' +
      '<n>All bow, or prostrate according to the season; the Our Father is said silently; then the Hebdomadarian, rising a little, aloud:</n>\n' +
      '<r>℣.</r> And lead us not into temptation.\n<r>℟.</r> But deliver us from evil.\n<r>℣.</r> In peace, in the selfsame.\n<r>℟.</r> I will sleep and I will rest.\n' +
      '<n>Then the Creed is said silently; the Hebdomadarian, standing upright and turned to the altar, aloud:</n>\n' +
      '<r>℣.</r> The resurrection of the body.\n<r>℟.</r> And life everlasting. Amen.\n<r>℣.</r> Vouchsafe, O Lord, this night.\n<r>℟.</r> To keep us without sin.'
  };
  function neededShards(day, hour) {      // of one Hour, or of the whole day
    var need = {};
    (hour && day.h[hour] ? [hour] : Object.keys(day.h)).forEach(function (h) {
      rowsOf(day, h).forEach(function (row) {
        row.forEach(function (id) {
          blockText(id, day).replace(/^§(\d\d)\./gm, function (m, s) { need[s] = 1; return m; });
        });
      });
    });
    return Object.keys(need);
  }

  // a cell: its heading (the first <h> line) and its body lines
  // the 1909 Ordinarium (tools/b09/fix/ordinarium1909.json): a line may begin with role flags ⟦…⟧ — c in choir, a alone,
  // s said by a priest or deacon, l not in sacred orders, f only with Full rubrics, n when no other Hour follows at once; the
  // line shows when every flag holds. Both Offices carry them (1954: tools/office/b24/finish24.py, 17 Dec 2026)
  function roleOk(f) {
    for (var i = 0; i < f.length; i++) {
      var c = f.charAt(i);
      if ((c === 'c' && state.alone) || (c === 'a' && !state.alone) || (c === 's' && !state.priest) || (c === 'l' && state.priest) || (c === 'f' && !state.full) || (c === 'n' && state.next)) return false;
    }
    return true;
  }
  function roles(lines) {
    if (!lines.some(function (l) { return l.charAt(0) === '⟦'; })) return lines;
    // a rubric of bearing ends with its paragraph of the Cæremoniale, ⟨642⟩ (tools/office/posture.py): Basic leaves the number out, Full
    // makes it a button that opens the whole paragraph (fmt, openCaer), as a direction on the Mass page
    return lines.filter(function (l) { var m = /^⟦(\w*)⟧/.exec(l); return !m || roleOk(m[1]); }).map(function (l) { l = l.replace(/^⟦\w*⟧/, ''); return state.full ? l : l.replace(/ ⟨\w+⟩/, ''); });
  }
  function cell(id, day) {
    var lines = id ? roles(expand(blockText(id, day))) : [], head = '';
    if (lines.length && /^<h>/.test(lines[0])) head = lines.shift().replace(/<\/?h>/g, '').trim();
    while (lines.length && !lines[0].trim()) lines.shift();
    while (lines.length && !lines[lines.length - 1].trim()) lines.pop();
    return {head: head, lines: lines};
  }

  // ---- the antiphon before its psalm is only begun (Joseph, 27 Dec 2026: "Do whatever the rubrics say please, even if it contradicts me, make sure
  // the chant is in line with it"; before, whole both times). "De principio autem Antiphonæ ... inchoari tantum debet usque ad duas primas virgulas
  // simul junctas" (Cæremoniale 1869, n. 895): to the first double bar of its chant, which data/chant/inton.json has for each antiphon (tools/office/inton.py,
  // read from the scores); one without a mark in our books stays whole. After the psalm it is always whole. Whole before as well: at the Magnificat and the
  // Benedictus of a Totum Duplex ("Antiphona integra dicitur ante et post Cantica Magnificat et Benedictus", 1909 § XVI n. 1, 1924 § XIX n. 1; "cæteris vero
  // diebus semel tantum post ipsum", Cær. n. 198), and at Vespers of Holy Saturday ("ante Psalmum tota sequens Antiphona", 1924 pp. 590-591).
  // The Office of 1962 has other rubrics and stays as its book has it.
  var INTON = null, KEYOF = function (s) { return String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/æ/g, 'ae').replace(/œ/g, 'oe').replace(/j/g, 'i').replace(/[^a-z]/g, ''); };   // (js/chant.js key)
  function getInton() { return INTON ? Promise.resolve() : getJSON('data/chant/inton.json').then(function (m) { INTON = m; }).catch(function () {}); }
  function getCommon(base) { return Promise.all([getJSON(base + 'common.json'), getInton()]).then(function (r) { return r[0]; }); }
  function fnv(k) { var h = 0x811c9dc5; for (var i = 0; i < k.length; i++) h = Math.imul(h ^ k.charCodeAt(i), 0x01000193) >>> 0; return h.toString(36); }
  function sinceEaster() { var d = state.date; return d ? Math.round((new Date(d.getFullYear(), d.getMonth(), d.getDate()) - easterOf(d.getFullYear())) / 864e5) : 99; }
  // Totum Duplex: by the title of the Office of the Hour; the two days after Easter and Pentecost (1909 § XI n. 2, 1924 p. [32]); in the Breviary of 1924 the
  // octave days of the Epiphany and Corpus Christi and the solemn ones (p. [34], "Tota Duplicia communia"), which in 1909 are kept as the simple octaves (§§ XXI-XXIII)
  function totumDuplex(day, hour) {
    if (isBmv(state.rite) || isDead(state.rite)) return false;
    var t = titleOf(day, hour), f = sinceEaster();
    return /Totum Duplex/i.test(t) || [0, 1, 2, 49, 50, 51].indexOf(f) >= 0 || (state.rite === '1954' && (/Dies Octava \(solemn/.test(t) || (/Dies Octava/.test(t) && /Epiphania/.test(t))));
  }
  var ENSTOP = /^(?:the|a|an|of|and|or|to|in|on|at|by|for|from|with|my|thy|his|her|our|your|their|its|that|which|who|whom|is|are|was|were|be|shall|will|hath|has|have|had|i|thou|he|she|it|we|ye|they|as|but|not|o|unto|upon|into|this|these|when|so|am|art|hast|let|all)$/i;
  function begunEn(l, part) {      // the English of what is begun: as much of it, to the end of a phrase or at least not at a little word
    var m = /^(<r>[^<]*<\/r>\s*)([\s\S]*)$/.exec(l); if (!m || /[<⟦]/.test(m[2])) return l;
    var w = m[2].replace(/ \*(?= )/g, '').split(' '), tot = KEYOF(m[2]).length, n = 0, got = 0;
    do { got += KEYOF(w[n++]).length; } while (n < w.length && got < part * tot - 1);
    if (!/[,;:.!?]$/.test(w[n - 1] || '')) { if (/[,;:]$/.test(w[n] || '')) n++; while (n < w.length && ENSTOP.test(w[n - 1].replace(/[^A-Za-z]/g, ''))) n++; }
    return n >= w.length - 1 ? l : m[1] + w.slice(0, n).join(' ').replace(/[\s,;:.]+$/, '') + '…';
  }
  // the Office of the Dead of 1909 has its antiphons after the psalms alone, though they are begun before them ("Primam antiphonam inchoat, si Officium cantatur, qui
  // ℟℟. Horarum dicit ... ceteras antiphonas Fratres in utroque choro", Cær. n. 1976): the antiphon that closes a psalm is set before it, for begin() to shorten
  function leads(rows, day) {
    if (!/^(1909|dead09)$/.test(state.rite) || !rows.some(function (r) { return /<r>Ant\.<\/r>/.test(blockText(r[0], day)); })) return rows;
    var was = '', T = rows.map(function (r) { return r[0] === '@pray' ? '' : blockText(r[0], day) || ''; }), isP = function (t) { return /(?:^|\n)<r>(?:Psalmus|Canticum)\b/.test(t); }, isA = function (t) { return /(?:^|\n)<r>Ant\.<\/r>/.test(t); };
    return rows.map(function (r, i) {
      var p = isP(T[i]), a = isA(T[i]), j = i, req = false, out = r;
      if (p && !a && was !== 'P') {
        do { req = req || /Réquiem ætérnam dona eis Dómine/.test(T[j]); j++; } while (j < rows.length && !isP(T[j]) && !isA(T[j]));
        if (req && j < rows.length && isA(T[j]) && !isP(T[j])) { out = r.slice(); out.lead = rows[j]; }
      }
      if (a) was = 'A'; else if (p) was = 'P';
      return out;
    });
  }
  function begin(la, en, day, hour, lead) {      // la.beg: line -> {key, n}: the antiphon and the letters of its score that are sung (chantSegs)
    if (!INTON || state.rite === '1962' || !la.lines.length || /^Invitatorium/.test(la.head || '')) return la;
    var eq = la.lines.length === en.lines.length, L = la.lines, E = en.lines, put = [];
    la.lines = L = L.slice(); en.lines = E = E.slice();
    if (lead) {
      var is = function (x) { return /^<r>Ant\.<\/r>/.test(x); }, at = L.findIndex(function (x) { return /^<r>(?:Psalmus|Canticum)\b/.test(x); }), a1 = cell(lead[0], day).lines.filter(is)[0], a2 = cell(lead[1], day).lines.filter(is)[0];
      if (at >= 0 && a1) { L.splice(at, 0, a1); if (eq) E.splice(at, 0, a2 || ''); }
    }
    L.forEach(function (l, i) {
      var m = /^(<r>Ant\.<\/r>\s*)([^<⟦]+)$/.exec(l), q = i + 1; if (!m) return;
      while (q < L.length && (!L[q].trim() || /^<n>(?!\d+:\d+)/.test(L[q]))) q++;
      if (!/^<r>(?:Psalmus|Canticum)\b/.test(L[q] || '')) return;
      var to = (la.head || '') + ' ' + plain(L[q]), big = /Magnificat|Mariæ V|Benedictus|Zachariæ/.test(to);
      if ((big && !lead && !/Réquiem ætérnam dona eis/.test(L.slice(q).join(' ')) && totumDuplex(day, hour)) || (hour === 'Vespera' && sinceEaster() === -1 && /^(1909|1954)$/.test(state.rite))) return;
      var k = KEYOF(m[2]), x = INTON[fnv(k)]; if (!x) return;
      var n = x[0] || x, w = m[2].trim().split(/\s+/), got = 0, c = 0; while (c < w.length && got < n) got += KEYOF(w[c++]).length;
      if (got !== n) return;
      L[i] = m[1] + w.slice(0, c).filter(function (y) { return y !== '*'; }).join(' ').replace(/[\s,;:.]+$/, '') + '.';
      (la.beg = la.beg || {})[i] = {key: k, n: x[1] || x};
      if (E.length && (eq || /^<r>Ant\.<\/r>/.test(E[i] || ''))) E[i] = begunEn(E[i], n / k.length);
      // "Cantor ipsum Psalmum prosequatur hoc modo: Dominus Deus meus: et sic semper fiat ubicumque Antiphona et suus Psalmus unum habent initium in
      // plena dictione dyssillaba et supra" (n. 895): where the psalm begins with the words just sung, the cantor goes on from there
      var v = q + 1; while (v < L.length && !isVerse(L[v])) v++;
      if (!eq || v >= L.length || (state.alone && !state.full)) return;
      var vs = plain(L[v].replace(/^<n>[^<]*<\/n>\s*/, '')).replace(/^\u2060?\s*(?:\([A-Z][a-z]+\)\s*)?/, '').split(/\s+/), a = w.slice(0, c).filter(KEYOF), b = vs.filter(KEYOF);
      if (b.length > a.length && a.every(function (y, z) { return KEYOF(y) === KEYOF(b[z]); }) && a.some(function (y) { return (KEYOF(y).replace(/qu/g, 'q').match(/ae|oe|au|[aeiouy]/g) || []).length > 1; }))
        put.push([q, b.slice(a.length, a.length + 3).join(' ').replace(/[,;:.]+$/, '')]);
    });
    put.reverse().forEach(function (p) {
      var r = '<n>The psalm goes on from the antiphon, at “' + p[1] + '”.' + (state.full ? ' ⟨895⟩' : '') + '</n>';
      L.splice(p[0], 0, r); E.splice(p[0], 0, r);
      if (la.beg) { var o = {}; Object.keys(la.beg).forEach(function (i) { o[+i >= p[0] ? +i + 1 : i] = la.beg[i]; }); la.beg = o; }
    });
    return la;
  }
  // the ground of it, once, at the foot of the Hour
  function begunSrc() {
    var n9 = /^1909|09$/.test(state.rite);
    srcs.push(['The antiphons', 'Before a psalm the antiphon is only begun, as far as the first double bar of its chant, and after it said whole (Cæremoniale O.P. 1869, n. 895, p. 261). Whole before as well: at the Magnificat and the Benedictus of a Totum Duplex (Breviary of ' + (n9 ? '1909, § XVI n. 1' : '1924, § XIX n. 1, p. [27]') + '; Cæremoniale n. 198, p. 52). Where the psalm begins with the words just sung, the cantor goes on from there (n. 895), and the notes of its first verse start at that word. An antiphon whose chant marks no beginning in the books we have is printed whole.']);
  }

  // Joseph, 17 Dec 2026: "All rubrics should be in english", as on the Mass page: a line that is all rubric stands in English in the
  // Latin column too, once, with no second line under it; a rubric that has no English yet stays in Latin
  function rubEn(la, en) {
    if (la.lines.length === en.lines.length) la.lines = la.lines.map(function (l, i) { return /^<n>(?!\d+:\d+)[^<]*<\/n>$/.test(l.trim()) && /^<n>/.test(en.lines[i].trim()) && hasEn(l, en.lines[i]) ? en.lines[i] : l; });
    return la;
  }

  // a psalm's Glória Patri (with its mediant *): printed as two more verses of the psalm, not as ℣. / ℟. (Joseph, 11 Dec 2026:
  // the psalms looked cluttered); a responsory's Glória Patri has no * and keeps its ℣.
  // (17 Dec 2026, Joseph: "the glory be on all the psalms should be indented like the psalms": with or without its sign, in both Offices)
  var GP = /^(?:<r>[℣℟]\.<\/r>\s*)?((?:Glória Patri(?!, genit)|Sicut erat|Glory be|As it was)[^\n]* \* .*)$/;
  function lineClass(l) {
    if (/^<n>\d+:\d+/.test(l)) return 'o-l vs';
    if (l.charAt(0) === '\u2060') return 'o-l vs';
    if (GP.test(l)) return 'o-l vs gp';
    if (/^<r>(?:Ant\.|Aña\.)<\/r>/.test(l)) return 'o-l ant';
    if (/^<r>[℣℟]\.(?:br\.)?<\/r>/.test(l)) return 'o-l vr';   // a versicle or response: its sign in the margin, as Ant. (11 Dec 2026)
    if (/^<n>[^<]*<\/n>$/.test(l.trim())) return 'o-l rubl';   // a line that is all rubric: set as a direction on the Mass page (17 Dec 2026)
    if (/^<r>(?:Psalmus|Canticum)\b[^<]*<\/r>$/.test(l)) return 'o-l rub pst';
    if (/^<r>[^<]*<\/r>$/.test(l)) return 'o-l rub';
    return 'o-l';
  }
  // a Latin line with its English under it (11 Dec 2026): the sign in the margin (Ant., ℣., ℟.) without the space after it, as
  // drawLine; the English begins at the text's edge (its verse number is the Latin's); an English line that is only the Latin
  // again, as some antiphons still are, is left out
  function pairRow(l, e2, va, sw) {
    var lc = lineClass(l), lh = fmt(l), eh = fmt(e2 || '');
    var sp = /^(<span class="r[^"]*">[^<]*<\/span>) /;
    if (/ (?:ant|vr)$/.test(lc)) { lh = lh.replace(sp, '$1'); eh = eh.replace(sp, '$1'); }
    eh = eh.replace(/^(<span class="r vn">[^<]*<\/span>)?\s*/, '$1');
    var showEn = hasEn(l, e2);
    // read in English (enMarks): the English in the Latin's place, the Latin a tap away under it, without its verse number
    if (sw && showEn) return '<div class="o-lp ' + lc + ' o-sw"><div class="o-la' + (va ? ' o-pv"' + va : '"') + '>' + eh + '</div><div class="o-en">' + lh.replace(/^<span class="r vn">[^<]*<\/span>\s*/, '') + '</div></div>';
    return '<div class="o-lp ' + lc + (showEn ? '' : ' no-en') + '"><div class="o-la' + (va ? ' o-pv"' + va : '"') + '>' + lh + '</div>' + (showEn ? '<div class="o-en">' + eh + '</div>' : '') + '</div>';
  }
  function bare(x) { return plain(x || '').replace(/^\s*(?:\d+:\d+[a-z]?|Ant\.|Aña\.|℣\.|℟\.)\s*/, '').replace(/\s+/g, ' ').trim(); }
  // a line has its own English: not empty, not the Latin again, not "English in preparation"
  function hasEn(l, e2) { return !!(e2 || '').trim() && bare(l) !== bare(e2) && !/English in preparation/i.test(e2); }

  // ---------- readings and psalms in English ----------
  // Joseph, 17 Dec 2026: "Add a setting when you pray the office to have the readings, and psalms in English, that includes the
  // maryterology and stuff like that. Antiphons and ordinary and hymns should stay in Latin". Office > Settings > Show,
  // localStorage officeReadEn = '1'. It works on the Latin view (Settings > Language: Latin): the verses of the psalms and
  // canticles (the Invitatory psalm too) with their Glória Patri, the text of the chapters, lessons, Gospels and the Rule at
  // Prime, and the Martyrology are read in English, the Latin a tap away. Antiphons, hymns, responsories, versicles, blessings,
  // prayers and the Ordinary stay in Latin. A line that has no English yet stays in Latin.
  function readEnOn() { return state.rdEn && (window.OPLang ? OPLang.get() : 'tap') === 'tap'; }
  var READ_H = /^(?:Capitulum|Lectio|Martyrologium|Regula|Evangelium|Homil)/i;
  var VR = /^<r>[℣℟]|^Tu autem\b/, ANT = /^<r>(?:Ant\.|Aña\.)<\/r>/, PS_START = /^<r>(?:Psalmus|Canticum)\b/, SICUT = /^(?:<r>[℣℟]\.<\/r>\s*)?Sicut erat/;
  // which lines of a Latin cell are read in English (true), by the section's heading and the lines themselves
  // a chapter or the Martyrology whose English has more or fewer lines than its Latin (the Martyrology's English often gives
  // the day's first entry in two lines): the reading read in English as one block, the Latin block a tap away; what follows
  // (Deo grátias, the short responsory …) as usual
  function splitSwap(la, en) {
    if (!READ_H.test(la.head || '')) return '';
    var block = function (lines) {
      var m = enMarks(la.head, lines), a = m.indexOf(true), b = m.lastIndexOf(true);
      if (a < 0) return null;
      for (var i = a; i <= b; i++) if (!m[i] && lines[i].trim()) return null;   // (a gap inside the block is kept)
      return [a, b + 1];
    };
    var bl = block(la.lines), be = block(en.lines);
    if (!bl || !be || bl[0] !== be[0] || bl[0] !== 0) return '';
    var eb = en.lines.slice(be[0], be[1]), lb = la.lines.slice(bl[0], bl[1]);
    if (eb.some(function (x) { return /English in preparation/i.test(x); }) || bare(eb.join(' ')) === bare(lb.join(' '))) return '';
    var lr = la.lines.slice(bl[1]), er = en.lines.slice(be[1]), rest;
    if (lr.length === er.length) rest = '<div class="o-lines">' + lr.map(function (l, i) { return (!l.trim() && !er[i].trim()) ? '<div class="o-gap"></div>' : pairRow(l, er[i], ''); }).join('') + '</div>';
    else rest = '<div class="o-pair"><div class="o-la">' + lr.map(drawLine).join('') + '</div><div class="o-en">' + er.map(drawLine).join('') + '</div></div>';
    return '<div class="o-pair o-sw"><div class="o-la">' + eb.map(drawLine).join('') + '</div><div class="o-en">' + lb.map(drawLine).join('') + '</div></div>' + (lr.length ? rest : '');
  }
  function enMarks(head, la) {
    var out = la.map(function () { return false; }), ps = /^Invitatorium/.test(head || ''), rd = false, mart = /^Martyrolog/.test(head || '');
    var text = function (l) { return !!l.trim() && !/^<n>(?!\d+:\d+)/.test(l) && !ANT.test(l); };
    for (var i = 0; i < la.length; i++) {
      var l = la[i];
      if (mart) { out[i] = text(l) && !/^<r>℟/.test(l); continue; }
      // psalms and canticles: from the Psalmus / Canticum line to the Sicut erat, the next antiphon or a gap
      if (PS_START.test(l)) { ps = !/^Te Deum/.test(head || ''); rd = false; continue; }   // (the Te Deum, a hymn, stays Latin)
      if (ps) {
        if (!l.trim() || ANT.test(l)) { if (!/^Invitatorium/.test(head || '')) ps = false; continue; }
        if (isVerse(l) || l.charAt(0) === '\u2060' || GP.test(l) || /^(?:<c>|[^<])/.test(l)) out[i] = true;
        if (SICUT.test(l) && !/^Invitatorium/.test(head || '')) ps = false;
        continue;
      }
      // a lesson inside a longer cell (the Nocturns with their lessons)
      if (/^<r>Lectio\b/.test(l)) { rd = true; continue; }
      if (rd) {
        if (!l.trim() || VR.test(l) || /^<r>(?:Hymnus|Responsorium)\b/.test(l)) { rd = false; continue; }
        out[i] = text(l);
      }
    }
    // a chapter, lesson, Gospel or the Rule at Prime: from the top (after its blessing) to the Tu autem, Deo grátias, the short
    // responsory, the hymn or a gap
    if (READ_H.test(head || '') && !mart) {
      var s = 0;
      for (var j = 0; j < Math.min(la.length, 5); j++) if (/^<r>℣\.<\/r>\s*Jube/.test(la[j])) {
        for (var k = j + 1; k < Math.min(la.length, j + 4); k++) if (/^<r>℟\.<\/r>\s*Amen/.test(la[k])) { s = k + 1; break; }
        break;
      }
      for (var m = s; m < la.length; m++) {
        var x = la[m];
        if (!x.trim() || VR.test(x) || PS_START.test(x) || /^<r>(?:Hymnus|℟\.br)/.test(x)) break;
        if (text(x)) out[m] = true;
      }
    }
    return out;
  }
  // Settings: Rubrics, Basic | Full (as on the Mass page)
  function markRub() {
    var sr = $('#oRub'); if (!sr) return;
    Array.prototype.forEach.call(sr.children, function (b) { var on = (b.getAttribute('data-v') === 'full') === !!state.full; b.classList.toggle('on', on); b.setAttribute('aria-checked', on); });
  }
  // the number of a rubric of bearing, tapped: the whole paragraph of the Cæremoniale under the line, and the way
  // to its page, where the Latin stands beside it
  function openCaer(e) {
    var w = e.target.closest ? e.target.closest('.rubl') : null, b = w && w.querySelector('.rx-n'); if (!b) return;
    e.stopPropagation();
    var line = b.closest('.o-lp, .o-l') || b.parentNode, n = b.getAttribute('data-n'), next = line.nextElementSibling;
    if (next && next.classList.contains('rx-full')) { next.parentNode.removeChild(next); b.setAttribute('aria-expanded', 'false'); return; }
    var box = document.createElement('div'), go = '<a class="rx-go" href="caeremoniale.html#caer-' + n + '">In the Cæremoniale, Latin and English ›</a>'; box.className = 'rx-full';
    box.innerHTML = '<p class="rx-wait">Opening the Cæremoniale…</p>'; line.parentNode.insertBefore(box, line.nextSibling); b.setAttribute('aria-expanded', 'true');
    var show = function (T) { var x = (T || {})['caer-' + n]; box.innerHTML = (x ? '<p class="rx-p"><span class="rx-h">' + x[0] + '</span> ' + x[1] + '</p><p class="rx-ai">AI translation from the Latin of the Cæremoniale; not yet checked by a human translator.</p>' : '') + go; };
    // the paragraphs by hundreds (tools/rubrics/build_rubrics.py): n. 642 in data/caer/6.json
    fetch('data/caer/' + Math.floor(parseInt(n, 10) / 100) + '.json').then(function (r) { return r.json(); }).then(show, function () { show(); });
  }
  function drawLine(l) {
    if (!l.trim()) return '<div class="o-gap"></div>';
    var c = lineClass(l), h = fmt(l);
    // the sign in the margin (Ant., ℣., ℟.) has its own width there: the space after it would push the first line in
    if (/ (?:ant|vr)$/.test(c)) h = h.replace(/^(<span class="r[^"]*">[^<]*<\/span>) /, '$1');
    return '<div class="' + c + '">' + h + '</div>';
  }

  // ---------- chant ----------
  function plain(l) { return l.replace(/<[^>]+>|\u2060/g, ''); }
  // the letters of a text, the spellings of the books made one (SPELL in tools/chant/match_offices.py)
  function spell(k) {
    return k.replace(/y/g, 'i').replace(/ph/g, 'f').replace(/michi/g, 'mihi').replace(/nichil/g, 'nihil').replace(/ae|oe/g, 'e').replace(/h/g, '')
      .replace(/xs/g, 'x').replace(/xc/g, 'xs').replace(/nqu/g, 'mqu').replace(/np/g, 'mp').replace(/mpt/g, 'nt').replace(/commist/g, 'commixt').replace(/(.)\1/g, '$1');
  }
  function near(a, b) {                                  // the same words, but for a letter here and there
    var n = Math.min(a.length, b.length, 60), p = [], q, i, j;
    if (n < 6) return false;
    for (j = 0; j <= n; j++) p[j] = j;
    for (i = 1; i <= n; i++) { q = [i]; for (j = 1; j <= n; j++) q[j] = Math.min(p[j] + 1, q[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); p = q; }
    return p[n] <= n * 0.2;
  }
  // a responsory with its verse, its repetitions and its Glória Patri. The score must have the verse this day has (entry[7] of
  // data/chant/office.json is the verse of the score, "|G" after it when it has the Glória Patri): if it has another verse or none,
  // only the responsory is drawn and the verse stays in letters. Returns the line after the responsory.
  function respSeg(lines, i, kind, key, segs, bans) {
    var K = OPChant.key, V = /^<r>℣\.<\/r>/, GL = /^<r>℣\.<\/r>\s*Glória Patri/, RL = /^<r>℟\.(?:br\.)?<\/r>/, e = i + 1, v = -1, gl = -1;
    while (e < lines.length && lines[e].trim() && RL.test(lines[e]) && / \* /.test(lines[e])) e++;
    if (e < lines.length && V.test(lines[e]) && !GL.test(lines[e])) { v = e++; while (e < lines.length && RL.test(lines[e])) e++; }
    if (e < lines.length && GL.test(lines[e])) { gl = e++; while (e < lines.length && RL.test(lines[e])) e++; }
    // a responsory printed with two endings ("Veni sponsa Christi": sánguinem tuum fudísti, or sǽculum contempsísti): by its words after the star
    var st = key + '*' + K(plain(lines[i]).split('*')[1] || '').slice(0, 24);
    if (chantMap[st]) key = st;
    var vk = v < 0 ? '' : K(plain(lines[v]).slice(2)), own = key + '_' + vk.slice(0, 24);
    if (vk && chantMap[own]) key = own;
    var m = chantMap[key];
    if (!m) { bans.push([i, e]); return e; }                 // no melody yet: words alone (its verse is not sung as a versicle)
    if (m.length < 8) { segs.push({s: i, e: e, kind: kind, key: key}); return e; }
    var sv = String(m[7] || '').split('|'), ok = v >= 0 && near(sv[0], spell(vk)), id = m[0];
    // the Glória Patri, where the score prints only its first word: the common tone of the responsories (Antiph. 1933 pp. 2-4;
    // Processionarium 1913 pp. 390-392, 397-398), entry[8], chosen by tools/chant/gloria33.py; the last repetition stays in letters
    var glo = function () { if (gl >= 0 && m[8]) { segs.push({s: gl, e: gl + 1, kind: 'ln', key: 'gl' + m[8], file: 'A33-gloria-' + m[8], mode: String(m[8]).replace(/\D/g, '')}); bans.push([gl + 1, e]); } else if (gl >= 0) bans.push([gl, e]); };
    if (!ok) { segs.push({s: i, e: i + 1, kind: kind, key: key, file: id + '!R', mode: m[1], tp: m[2]}); if (sv[1] === 'G' || gl < 0) bans.push([i + 1, e]); else { bans.push([i + 1, gl]); glo(); } }
    else if (gl >= 0 && sv[1] !== 'G') { segs.push({s: i, e: gl, kind: kind, key: key, file: id + '!q', mode: m[1], tp: m[2]}); glo(); }
    else if (gl < 0 && sv[1] !== 'G') segs.push({s: i, e: e, kind: kind, key: key, file: id + '!q', mode: m[1], tp: m[2]});
    else if (gl < 0 && sv[1] === 'G') segs.push({s: i, e: e, kind: kind, key: key, file: id + '!g', mode: m[1], tp: m[2]});
    else segs.push({s: i, e: e, kind: kind, key: key});
    return e;
  }
  // Psalm 94 at the invitatory is sung in the tone of the invitatory: the Matutinum O.P. of 1936 and the Antiphonary of 1862 print
  // the page of the tone after each one ("Ps. Veníte, pag. 9"). IV B is for Christmas and the Sunday in the octave of the Epiphany
  // (1936 p. 21; 1862 t. I p. 11), VI B for "Exsúltent in Dómino Sancti" (1862 t. II p. *117), VI A for the ferias and the rest of mode VI, III for the Evangelists (1862 t. I p. *26).
  var VENITE = 'Veníte, exsultémus Dómino, jubilémus Deo, salutári nostro: præoccupémus fáciem ejus in confessióne, et in psalmis jubilémus ei. Quóniam Deus magnus Dóminus, et Rex magnus super omnes Deos: quóniam non repéllet Dóminus plebem suam: quia in manu ejus sunt omnes fines terræ, et altitúdines móntium ipse cónspicit. Quóniam ipsíus est mare, et ipse fecit illud, et áridam fundavérunt manus ejus: Veníte, adorémus, et procidámus ante Deum: plorémus coram Dómino, qui fecit nos, quia ipse est Dóminus Deus noster; nos autem pópulus ejus, et oves páscuæ ejus. Hódie si vocem ejus audiéritis, nolíte obduráre corda vestra, sicut in exacerbatióne, secúndum diem tentatiónis in desérto: ubi tentavérunt me patres vestri, probavérunt et vidérunt ópera mea. Quadragínta annis próximus fui generatióni huic, et dixi: Semper hi errant corde; ipsi vero non cognovérunt vias meas: quibus jurávi in ira mea: Si introíbunt in réquiem meam. Glória Patri, et Fílio, et Spirítui Sancto. Sicut erat in princípio, et nunc, et semper, et in sǽcula sæculórum. Amen.';
  function veniteTone(inv) {
    if (inv[0] === 'Nc40b') return '3';
    if (inv[0] === 'Nc160a') return '6b';
    return {'1': '1', '2': '2', '3': '3', '4': '4a', '5': '5', '6': '6a', '7': '7'}[inv[1]] || null;
  }
  // the chantable pieces of a Latin cell: antiphons, the hymn, the short responsory (as build/gb/build_chant.py)
  function chantSegs(lines, head, beg) {
    var segs = [], bans = [], K = window.OPChant ? OPChant.key : null;
    if (!K || !chantMap) return segs;
    var hymnAt = -1;
    for (var i = 0; i < lines.length; i++) {
      var l = lines[i];
      if (/^<r>Ant\.<\/r>/.test(l)) segs.push(beg && beg[i] ? {s: i, e: i + 1, kind: 'an', key: beg[i].key, cut: beg[i].n} : {s: i, e: i + 1, kind: 'an', key: K(plain(l).slice(4))});
      else if (/^<[rh]>Hymnus<\/[rh]>$/.test(l.trim())) hymnAt = i + 1;
      else if (/^<r>℟\.<\/r>/.test(l) && /^\* /.test(lines[i + 1] || '')) {
        var e3 = i + 1;
        while (e3 < lines.length && lines[e3].trim()) e3++;
        segs.push({s: i, e: e3, kind: 're', key: 're' + K(plain(l).slice(2))});
        i = e3 - 1;
      }
      // a responsory written on one line, its repetition after the * : in notes where the Dominican melody is known
      else if (/^<r>℟\.<\/r>.* \* /.test(l) && /^<r>[℣℟]\.<\/r>/.test(lines[i + 1] || '')) {
        i = respSeg(lines, i, 're', 're' + K(plain(l).slice(2).split('*')[0]), segs, bans) - 1;
      }
      else if (/^<r>℟\.br\.<\/r>/.test(l)) {
        i = respSeg(lines, i, 'rb', 'rb' + K(plain(l).slice(5)), segs, bans) - 1;
      }
      if (hymnAt < 0 && i === 0 && /Hymnus$/.test(head || '')) hymnAt = 0;
      if (hymnAt >= 0 && i >= hymnAt - 1) {
        var j = hymnAt;
        while (j < lines.length && (!lines[j].trim() || /^<n>[\s\S]*<\/n>$/.test(lines[j].trim()))) j++;   // a rubric before the hymn stays as text
        if (j < lines.length) {
          var end = j, hk = 'hy' + K(plain(lines[j])), whole = chantMap[hk] && chantMap[hk][3], ht = hymnTune(lines, j, hk);
          if (ht) { segs.push(ht); i = ht.e - 1; hymnAt = -1; continue; }
          // a score with every strophe, and "Hymn in notes: first verse" (Joseph, 24 Dec 2026: every hymn in notes has the two choices): its first strophe, the others in letters; with every verse, the strophes that the page has
          var S1 = whole && window.OPPsalm ? strophes(lines, j) : null, all = state.allHy;
          if (S1 && S1.ws.length > 1) {
            segs.push({s: j, e: all ? S1.k : S1.ends[0], kind: 'hy', key: hk, file: chantMap[hk][0], mode: chantMap[hk][1], tp: chantMap[hk][2], words: all ? S1.ws : S1.ws.slice(0, 1), own: 'dup', noAmen: !all, whole: all, amen: all && S1.amen, ends: S1.ends});
            i = (all ? S1.k : S1.ends[0]) - 1; hymnAt = -1; continue;
          }
          if (whole) {
            while (end < lines.length && !/^Amen\.?$/.test(plain(lines[end]).trim()) && !/^<r>℣\.<\/r>/.test(lines[end])) end++;
            if (end < lines.length && /^Amen/.test(plain(lines[end]).trim())) end++;
          } else {
            // only the first stanza is notated: the others are sung to it and stay as text. Where the text has no empty line
            // between the stanzas (the Breviary of 1924) the first ends with the letters of the score (m[5], match_offices.py)
            var need = chantMap[hk] && typeof chantMap[hk][5] === 'number' ? Math.max(0, chantMap[hk][5] - 3) : 0, got = '';
            while (end < lines.length && lines[end].trim() && !(need && got.length >= need)) { got += K(plain(lines[end])); end++; }
          }
          segs.push({s: j, e: end, kind: 'hy', key: hk});
          // the other strophes to the same notes (Settings: every strophe of the hymn in notes), each on its own line
          if (state.allHy && !whole && chantMap[hk] && end === j + 1) {
            for (var st = end; st < lines.length && !/^<[rh]>/.test(lines[st]); st++)
              if (plain(lines[st]).trim() && !/^<n>/.test(lines[st])) segs.push({s: st, e: st + 1, kind: 'st', key: hk, st: lines[st], st1: lines[j]});
            end = st;
          }
          i = end - 1;
        }
        hymnAt = -1;
      }
    }
    // a single sung line (tools/chant/hw_office_chant.py, kind ln): the Kyrie litany after the Benedictus of the Triduum,
    // in notes only when every line of it has its melody (Friday's verses have none yet: the litany then stays as text),
    // and the ℟. Hæc dies said in place of the Chapter in Easter week (a cell of that one line)
    var sung = lines.filter(function (l) { return l.trim() && !/^<[hnc]>/.test(l); });
    var lit = lines.some(function (l) { return /Mortem autem crucis/.test(plain(l)); });
    if (lit || (sung.length === 1 && /^<r>℟\.<\/r>/.test(sung[0]))) {
      var ln = [];
      lines.forEach(function (l, i) {
        if (!l.trim() || /^<[hnc]>/.test(l) || segs.some(function (g) { return i >= g.s && i < Math.max(g.e, g.s + 1); })) return;
        ln.push({s: i, e: i + 1, kind: 'ln', key: 'ln' + K(plain(l).replace(/^\s*[℣℟]\.\s*/, ''))});
      });
      if (ln.length && ln.every(function (g) { return chantMap[g.key]; })) segs = segs.concat(ln).sort(function (a, b) { return a.s - b.s; });
    }
    // the invitatory: after the verses of Veníte its second half alone is repeated, to the same melody
    if (/^Invitatorium/.test(head || '')) {
      var inv = segs[0] && chantMap['iv' + segs[0].key];
      segs.forEach(function (g) {
        var f = segs[0].key, k = g.key;
        if (!inv) { g.no = true; return; }
        g.mode = inv[1]; g.tp = inv[2];
        if (k === f) g.file = inv[0] + '!1';
        else if (f.slice(-k.length) === k) g.file = inv[0] + '!2.' + (f.length - k.length);
        else g.no = true;
      });
      // the verses of Veníte, in the tone which the books give with this invitatory (VENITE_TONE)
      var vt = inv && veniteTone(inv), vk = vt && K(VENITE);
      if (vt) {
        lines.forEach(function (l, i) {
          if (!l.trim() || /<n>/.test(l) && !plain(l.replace(/<n>[\s\S]*?<\/n>/g, '')).trim() || /^<[rh]>(Ant|Invit)/.test(l) || segs.some(function (g) { return i >= g.s && i < g.e; })) return;
          var k = K(plain(l.replace(/<n>[\s\S]*?<\/n>/g, '')).replace(/^\s*[℣℟]\.\s*/, '')), at = k.length > 20 ? vk.indexOf(k) : -1;
          if (at >= 0) segs.push({s: i, e: i + 1, kind: 'ln', key: 've' + k, file: 'Venite-' + vt + '!k.' + at + '.' + k.length, mode: inv[1]});
        });
        segs.sort(function (a, b) { return a.s - b.s; });
      }
    }
    segs = segs.filter(function (g) { return !g.no && (chantMap[g.key] || g.file); });
    if (toneCtx && toneCtx.hour === 'Completorium') segs.forEach(function (g) {
      var tl = /^hytelucisanteterminum/.test(g.key) && teLucisTune(toneCtx, state.date);   // the key is the whole first strophe where the text has it on one line
      if (tl) {
        g.file = (/^(pas|pmt)$/.test(tl) ? 'C11' : 'C49') + '-telucis-' + tl; g.mode = TLMODE[tl] || '';
        // the page's own words, strophe by strophe (the last strophes change with the feast), to the notes of the first
        var ws = [[]];
        lines.slice(g.s, g.e).forEach(function (l) {
          var p = plain(l).trim();
          if (!p) ws.push([]); else if (!/^<[rhn]>/.test(l.trim()) && !/^Amen\.?$/.test(p)) ws[ws.length - 1].push(l.trim());
        });
        ws = ws.filter(function (w) { return w.length; }).map(function (w) { return w.join('<br>'); });
        if (ws.length > 2) { g.words = ws; g.own = tl === 'cc' && state.rite === '1909' ? 'next' : 'dup'; }
      }
      if (g.key === 'rbinmanustuasdominecommendospiritummeum' && lentResp(curDay) === 'manusPass') { g.file = 'C49-inmanus-pass'; g.mode = '4'; g.kind = 'rb'; }
      if (g.kind === 'an' && g.key === 'alleluiaalleluiaalleluia') { g.file = '6913'; g.mode = '8'; }   // C49 p. 63 (Antiphonarium 1933)
      if (/^hyiesunostraredemptio/.test(g.key)) {   // Paschaltide hymn: stanzas 5-6 by period (C49 pp. 64-66)
        var E = easterOf(state.date.getFullYear()), f = Math.round((state.date - E) / 864e5);
        g.file = '5793-' + (f < 39 ? 'res' : f < 49 ? 'asc' : 'pent'); g.mode = '4';
      }
    });
    // an antiphon only begun: its score up to the first double bar (js/chant.js part)
    segs.forEach(function (g) { var m = chantMap[g.key]; if (!g.cut) return; if (!g.file) { g.file = m[0]; g.mode = m[1]; g.tp = m[2]; } g.file += '!k.0.' + g.cut; });
    if (window.OPTones && toneCtx) {
      OPTones.segments(lines, head, toneCtx).forEach(function (t) {
        if (!segs.some(function (g) { return t.s < g.e && g.s < t.e; }) && !bans.some(function (b) { return t.s < b[1] && b[0] < t.e; })) segs.push(t);
      });
      segs.sort(function (a, b) { return a.s - b.s; });
    }
    return segs;
  }
  // The tune of the hymn by the Hour, the season, the rank and the octave (Antiphonarium O.P. 1933, pp. 14-15): the day's file
  // names it ("ht", tools/office/hymntones54.js) and the page's own strophes are set under it; the first alone, or every one
  // where the setting asks it or the book writes the hymn out in full.
  function hymnTune(lines, j, hk) {
    var t = toneCtx && curDay && curDay.ht && curDay.ht[toneCtx.hour];   // (tools/office/hymntones54.js, hymntones09.py)
    if (!t || hk.slice(2).indexOf(t[3]) !== 0 || !window.OPPsalm) return null;
    var S = strophes(lines, j), ws = S.ws, ends = S.ends, k = S.k;
    if (!ws.length) return null;
    var full = state.allHy;
    return {s: j, e: full ? k : ends[0], kind: 'hy', key: hk, file: t[0], mode: t[1], words: full ? ws : ws.slice(0, 1), own: 'dup', noAmen: !full, amen: full && S.amen, ends: ends};
  }
  // the strophes of the hymn that begins at line j: their words, the line where each ends, and the line after the hymn with its Amen (which stays in letters where the score has none: the book of 1862, and others)
  function strophes(lines, j) {
    var ws = [], cur = [], ends = [], k = j, amen = false, flush = function (e) { if (cur.length) { ws.push(cur.join('<br>')); ends.push(e); cur = []; } };
    for (; k < lines.length; k++) {
      var p = plain(lines[k]).trim(), l = lines[k].trim();
      if (!p) { flush(k); continue; }
      if (/^Amen\.?$/.test(p)) { flush(k); k++; amen = true; break; }
      if (/^<h>(?!.<\/h>)/.test(l) || /^<r>/.test(l)) break;
      if (/^<n>[\s\S]*<\/n>$/.test(l)) continue;
      if (/<br>/.test(l)) flush(k);
      cur.push(l); if (/<br>/.test(l)) flush(k + 1);
    }
    flush(k);
    return {ws: ws, ends: ends, k: k, amen: amen};
  }
  var toneCtx = null, curDay = null;
  function makeToneCtx(day, hour) {
    var title = titleOf(day, hour), m = /\b(I{1,3}|IV)\.? classis/.exec(title);
    var rank = m ? {I: 1, II: 2, III: 3, IV: 4}[m[1]] : 4;
    return {hour: hour, title: title, solemn: hour === 'Laudes' || hour === 'Vespera', priest: state.priest, rank: rank,
            sunday: /^Dominica/.test(title), bvm: isMary(title),
            bvmSat: /Sancta Maria Sabbato|Sanctæ Mariæ in Sabbato/i.test(title),
            // for the melody of Benedicámus Dómino (js/tones.js benId)
            rite: state.rite, md: state.date ? (state.date.getMonth() + 1) * 100 + state.date.getDate() : 0, wd: state.date ? state.date.getDay() : -1,
            inSol: (function () { var r = ork(); return !!(r && r.inSolemnOctave); })()};
  }

  // Te lucis at Compline: the tune by rank and season (Completorium O.P. 1949, pp. 9-17). The old ranks are read from the title
  // when it gives them (Totum Duplex...); until the pre-1955 calendar is in, the 1960 class stands in for them.
  // Seasons with a tune of their own (Christmastide, Lent to the Octave of the Sacred Heart) keep the default melody for now.
  function easterOf(y) {
    var a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25),
      g = Math.floor((b - f + 1) / 3), h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7,
      m = Math.floor((a + 11 * h + 22 * l) / 451), mo = Math.floor((h + l - 7 * m + 114) / 31), da = ((h + l - 7 * m + 114) % 31) + 1;
    return new Date(y, mo - 1, da, 12);
  }
  // a feast of Our Lady: not St Joseph ("Sponsi B. Mariæ V."), her parents, the Servites, nor a Blessed Mary of the Order
  function isMary(t) {
    var n = String(t || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/æ/g, 'ae');
    return /B(eatae|\.) ?(M\. ?V\.|Mariae (V\.|Virg|~|$))|Mariae Virgin|Sanctae Mariae (in )?Sabbato|Immaculat|Septem Dolor|Rosarii|Nominis Mariae|Mariae ad Nives|Domus Lauretan/.test(n) && !/(Matris|Patris|Sponsi|Servorum) B\./.test(n);
  }
  var TLMODE = {aug: '8', ber: '6', med: '8', pas: '1', pmt: '1', crc: '6', tom: '1', pb: '8', mm: '2', spd: '7', domtr: '7', mdol: '2', ros: '6', ang: '8', fra: '5', ter: '2', ck: '1', os: '1', alb: '8', adv: '4', sab: '8', dom: '8', fer: '8', i: '7', tdii: '4', td: '7', d: '3', sd: '8', nat: '4', epi: '4', hn: '4', hf: '2', tri: '1', cc: '8', scj: '1', bvma: '1', bvmb: '2'};
  function teLucisTune(ctx, date) {
    // 1909: the tune is chosen by the Completorium of 1911 and stands in the day's file (tools/office/telucis09.py)
    if (state.rite === '1909') return curDay && curDay.tl ? curDay.tl[0] : null;
    var t = ctx.title || '', y = date.getFullYear(), md = (date.getMonth() + 1) * 100 + date.getDate(), wd = date.getDay();
    var E = (function () { var a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25),
      g = Math.floor((b - f + 1) / 3), h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7,
      m = Math.floor((a + 11 * h + 22 * l) / 451), mo = Math.floor((h + l - 7 * m + 114) / 31), da = ((h + l - 7 * m + 114) % 31) + 1;
      return new Date(y, mo - 1, da); })();
    var dd = function (n) { var x = new Date(E); x.setDate(x.getDate() + n); return x; }, ash = dd(-46), scjOct = dd(68 + 8);
    var dec25 = new Date(y, 11, 25), adv1 = new Date(dec25); adv1.setDate(25 - (dec25.getDay() || 7) - 21);
    var advent = /Advent/.test(t) || (date >= adv1 && md < 1225), perAnnum = (md >= 113 && date < ash) || (date >= scjOct && date < adv1);
    var tempore = /^(Dominica|Feria|Sabbato|Hebdomada)/.test(t) && !/Sanct(æ|ae) Mari(æ|ae) Sabbato/.test(t);
    var old = /Totum Duplex|Duplex|Semiduplex|Simplex/.exec(t);
    // feasts with a tune of their own (C49 pp. 40-45, 70-76): the melody of the feast's hymn, with its doxology
    var f = Math.round((new Date(y, date.getMonth(), date.getDate()) - E) / 864e5);
    var hn = (function () { for (var k = 2; k <= 5; k++) if (new Date(y, 0, k).getDay() === 0) return k; return 2; })();
    var hf = (function () { for (var k = 7; k <= 12; k++) if (new Date(y, 0, k).getDay() === 0) return k; return 12; })();
    if (/Nominis Jesu/.test(t) || md === 100 + hn || md === 100 + hn - 1) return 'hn';
    if (/Famili(æ|ae)/.test(t) || md === 100 + hf || md === 100 + hf - 1) return 'hf';
    // within the Octaves: 'si proprium ejusdem metri cantum habuerit, ipse quotidie cantetur, etiam in festis Sanctorum quae tono proprio
    // caruerint, nisi I classis fuerint, aut nisi aliter notetur' (p. 17)
    var first = /(^|[^I])I\.? classis/.test(t), upper = first || /(^|[^I])II\.? classis/.test(t), sunday = /^Dominica/.test(t);
    // the saints (pp. 83-117): the tune of the feast's own hymn
    var SAINTS = [[/Margarit(æ|ae) ab Hung/, 'aug'], [/Catharin(æ|ae) de Ric/, 'crc'], [/Thom(æ|ae) (de )?Aq/, 'tom'], [/Pretiosissimi Sanguinis/, 'pb'], [/Mari(æ|ae) Magdalen/, 'mm'],
                  [/Transfiguratio/, 'domtr'], [/(S\. P\. N\.|Sancti Patris Nostri) Dominici|S\. Dominici Confessoris/, 'spd'],
                  [/S\. P\. N?\.? ?Francisci/, 'fra'], [/Teresi(æ|ae) Virg/, 'ter'], [/^S\. Augustini Ep|Ros(æ|ae) a Lima/, 'aug'], [/Ludovici Bertrand/, 'ber'],
                  [/Mediatric/, 'med'], [/Septem Dolor|Compassione/, 'mdol'], [/Rosarii/, 'ros'], [/Angelorum Custodum/, 'ang'], [/Christi Regis/, 'ck'],
                  [/Omnium Sanctorum/, 'os'], [/Alberti Magni|Septem .*Fundator/, 'alb']];
    for (var si = 0; si < SAINTS.length; si++) if (SAINTS[si][0].test(t)) return SAINTS[si][1];
    if (first && f >= 59 && f <= 75 && /Joannis Bapt|Petri et Pauli/.test(t)) return 'i';      // pp. 94-95: their own tone, with the Octave's last strophe
    if (f >= 55 && f <= 58) return 'tri';                      // both Compline of Trinity Sunday, and Monday and Tuesday after (p. 70)
    if (f >= 59 && f <= 66) return 'cc';                       // Corpus Christi and its octave (p. 71)
    if (f >= 67 && f <= 75 && !isMary(t)) return 'scj';        // the Sacred Heart and its octave (p. 72)
    if (md >= 1101 && md <= 1108) return 'os';                 // through the octave of All Saints, saints' feasts included (p. 115)
    if (md >= 803 && md <= 811 && !first) return 'spd';        // 'per totam Octavam S. P. N. Dominici, etiam in festis Sanctorum' (p. 98)
    var ro = (function () { for (var k = 1; k <= 7; k++) if (new Date(y, 9, k).getDay() === 0) return k; return 7; })();
    if (md >= 1000 + ro && md <= 1007 + ro && !first) return 'ros';
    // the octaves of the Assumption and of the Immaculate Conception: 'Hymnus cantetur pro qualitate festi vel diei' (pp. 74-76), I and II
    // class and the octave day one tone, the rest the other; 'nisi Vesperae praecedentes de Tempore fuerint in Sabbato vel in Dominica'
    if ((md >= 815 && md <= 822 || md >= 1208 && md <= 1215) && !sunday) return upper || /Dies Octava/.test(t) ? 'bvma' : 'bvmb';
    if (sunday && md >= 1208 && md <= 1215) return 'adv';
    if (sunday && md >= 815 && md <= 822) return wd === 6 ? 'sab' : 'dom';
    // Christmastide (pp. 36-39: the Christmas tune with 'Gloria tibi, Domine, qui natus es de Virgine') from the eve;
    // Epiphany and its octave (pp. 42-44: the same tune, 'qui apparuisti hodie'), from the eve
    if (md >= 1224 || md <= 104) return 'nat';
    if (md >= 105 && md <= 113) return 'epi';
    // feasts of Our Lady (pp. 74-80): I and II class and an octave day, one tune; Totum Duplex, within an octave
    // and her Saturday office, the other; both with the stanza 'Maria, Mater gratiae'
    if (isMary(t)) return /(^|[^I])I{1,2}\.? classis|Dies Octava/.test(t) ? 'bvma' : 'bvmb';
    // the 1954 Office: the tune by the pre-1955 rank of the Office whose Vespers precede Compline (C49 pp. 13-18; js/orank.js)
    var rk = ork(date);
    if (rk && rk.completorium.teLucis) return rk.completorium.teLucis;
    if (rk && /^(SUN|SUN1|SUN2|FER|FERM)$/.test(rk.cls)) tempore = true, old = null;
    if (tempore && !old) return advent ? (wd === 6 || wd === 0 ? 'adv' : 'fer') : perAnnum ? (wd === 6 ? 'sab' : wd === 0 ? 'dom' : 'fer') : null;
    if (/(^|[^I])I\.? classis/.test(t)) return 'i';
    {
      if (old) return old[0] === 'Totum Duplex' ? (/II\.? classis|Apostol/.test(t) ? 'tdii' : 'td') : old[0] === 'Duplex' ? 'd' : 'sd';
      return ctx.rank === 2 ? 'tdii' : ctx.rank === 3 ? 'd' : 'sd';
    }
  }
  var LABEL = {an: 'Ant.', hy: 'Hymn.', rb: 'R. br.', re: 'R.'};
  function chantDiv(g) {
    if (g.file) return '<div class="chant o-chant" data-id="' + esc(g.file) + '" data-mode="' + esc(g.mode || '') + '" data-tp="' + (g.tp === undefined ? 1 : g.tp) + '" data-kind="' + (g.kind || 'hy') + '"' + (g.words ? (g.noAmen ? ' data-noamen="1"' : '') + (g.whole ? ' data-whole="1"' : '') + (g.amen ? ' data-amen="1"' : '') + ' data-own="' + g.own + '" data-words="' + att(JSON.stringify(g.words.map(bare))) + '"' : '') + '></div>' +
      (chantMap[g.key] && chantMap[g.key][6] && (/^r[eb]$/.test(g.kind) || g.file === chantMap[g.key][0]) ? '<p class="o-note">' + esc(chantMap[g.key][6]) + '</p>' : '');
    if (g.gabc || g.ben) {
      if (g.ben === null) return '';
      if (g.ben && g.ben.id) return '<div class="chant o-chant" data-id="' + g.ben.id + '" data-mode="" data-tp="0" data-kind="ben"></div>';
      return '<div class="chant o-chant" data-g="' + att((g.ben && g.ben.gabc) || g.gabc) + '" data-kind="' + g.kind + '"></div>';
    }
    var m = chantMap[g.key];
    if (g.kind === 'st') return '<div class="chant o-chant" data-id="' + esc(m[0]) + '" data-mode="" data-tp="0" data-kind="st" data-st="' + esc(g.st) + '" data-st1="' + esc(g.st1) + '"></div>';
    return '<div class="chant o-chant" data-id="' + esc(m[0]) + '" data-mode="' + esc(m[1]) + '" data-tp="' + m[2] + '" data-kind="' + g.kind + '"></div>' +
      (m[5] === 'R' ? '<p class="o-note">Roman melody (Antiphonale Romanum, 1912): the Dominican one is not yet transcribed here.</p>' : '') +
      (m[6] ? '<p class="o-note">' + esc(m[6]) + '</p>' : '');   // a word of the Antiphonary that differs from the Breviary's (tools/chant/variants.json)
  }
  function drawChants(main) {
    Array.prototype.forEach.call(main.querySelectorAll('.o-chant[data-g]'), function (box) {
      OPChant.render(box, box.getAttribute('data-g'), {dropCap: false, keepTP: true});
    });
    Array.prototype.forEach.call(main.querySelectorAll('.o-chant[data-id]'), function (box) {
      OPChant.score(box.getAttribute('data-id'), getText).then(function (g) {
        var kind = box.getAttribute('data-kind'), tp = box.getAttribute('data-tp') === '1', ws = box.getAttribute('data-words');
        if (window.Jandel && Jandel.marked(g) && (ws || kind === 'st')) g = Jandel.clean(g);
        if (ws && window.OPPsalm) {
          var W = JSON.parse(ws), own = box.getAttribute('data-own'), g0 = g, na = box.getAttribute('data-noamen');
          g = box.getAttribute('data-whole') && OPChant.same(g0, W) ? g0 : OPChant.hymn(g0, W, own, na);      // (a score with every strophe of the page: as the book has it)
          if (!g && box.getAttribute('data-whole') && OPChant.same(g0, W, true)) g = g0;      // (as many strophes, a word of them spelled otherwise)
          if (!g) {                 // a strophe whose syllables do not fit the notes stays in letters, with those after it; never the words of another hymn, and none left out
            for (var fit = 0; fit < W.length && OPChant.hymn(g0, W.slice(0, fit + 1), own, true); ) fit++;
            g = fit ? OPChant.hymn(g0, W.slice(0, fit), own, true) : OPChant.first(g0);
            if (W.length > 1) box.insertAdjacentHTML('afterend', W.slice(fit || 1).map(drawLine).join('') + (box.getAttribute('data-amen') ? drawLine('Amen.') : ''));
          }
          else if (box.getAttribute('data-amen') && !OPChant.amen(g)) box.insertAdjacentHTML('afterend', drawLine('Amen.'));
        }
        if (kind === 'st') {
          var sg = window.OPPsalm && OPChant.strophe(g, box.getAttribute('data-st1'), box.getAttribute('data-st'));
          if (sg) OPChant.render(box, sg, {dropCap: false, keepTP: true, mel: true, quiet: true});
          else box.outerHTML = drawLine(box.getAttribute('data-st'));          // a strophe whose syllables do not fit the notes stays in letters
          return;
        }
        var ro = {mode: box.getAttribute('data-mode'), label: LABEL[kind], keepTP: tp, dropCap: kind !== 'rb' && kind !== 'ben' && kind !== 'ln'};
        ro.mel = kind !== 'ln' && kind !== 'ben'; OPChant.render(box, g, ro);      // (a melody, not a common tone: js/jandel.js)
      }).catch(function () { box.textContent = ''; });
    });
  }
  // psalms: the tone of the antiphon, its first verse notated, the others pointed
  function drawPsalms(main) {
    if (!window.OPPsalm) return;
    var groups = {};
    Array.prototype.forEach.call(main.querySelectorAll('.o-pv[data-ps]'), function (el) {
      (groups[el.getAttribute('data-ps')] = groups[el.getAttribute('data-ps')] || []).push(el);
    });
    Object.keys(groups).forEach(function (k) {
      var m = chantMap[k];
      if (!m) return;
      OPChant.score(m[0], getText).then(function (g) {
        var mode = parseInt(m[1], 10);
        if (!(mode >= 1 && mode <= 8)) return;
        var tone = OPPsalm.toneOf(mode, m[4] || OPPsalm.chooseDiff(mode, g));
        if (!tone) return;
        groups[k].forEach(function (el) {
          var cant = el.getAttribute('data-cant') === '1', first = el.getAttribute('data-first') === '1';
          var pv = OPPsalm.pointVerse(el.getAttribute('data-t'), tone, {inton: first || cant, solemn: cant, en: el.getAttribute('data-en') === '1' && !!window.OPEnglish}), go = el.getAttribute('data-go');
          if (go) pv = OPPsalm.goesOn(pv, go);
          var num = el.getAttribute('data-num') || '';
          if (first || state.allPs) {
            // the first verse is sung from the notes, its translation beneath, as with the antiphon
            var row = el.classList.contains('o-la') ? el.parentNode : el;
            var tname = 'Tonus ' + tone.name.replace('IVA', 'IV') + (tone.diff ? ' ' + tone.diff : '');
            var prev = row.previousElementSibling, ph = prev && (prev.querySelector('.o-la') || prev);
            if (!first) {
              var nl = document.createElement('div'), nx = /(\d+[a-z]?)<\/n>/.exec(num);
              nl.className = 'o-vn'; nl.textContent = nx ? nx[1] : '';
              if (nx) row.parentNode.insertBefore(nl, row);
            } else if (ph && /^(Psalmus|Canticum)/.test(ph.textContent.trim()) && !ph.querySelector('.o-tone')) {
              ph.insertAdjacentHTML('beforeend', ' <span class="o-tone">' + tname + '</span>');
            } else {
              var lab = document.createElement('div');
              lab.className = 'o-tone o-tone-b';
              lab.textContent = tname;
              row.parentNode.insertBefore(lab, row);
            }
            var box = document.createElement('div');
            box.className = 'chant o-chant';
            row.parentNode.insertBefore(box, row);
            var en = row.querySelector('.o-en');
            if (en && en !== el) {
              var tr = document.createElement('div');
              tr.className = 'o-tr';
              tr.innerHTML = en.innerHTML;
              row.parentNode.insertBefore(tr, row);
            }
            row.style.display = 'none';
            OPChant.render(box, OPPsalm.verseGabc(pv, tone), {dropCap: false, keepTP: true});
            return;
          }
          el.innerHTML = (num ? fmt(num) + ' ' : '') + OPPsalm.verseHtml(pv, esc);
          el.classList.add('o-pointed');
        });
      }).catch(function () {});
    });
  }
  var textCache = {};
  function getText(url) {
    if (!textCache[url]) {
      textCache[url] = fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); });
      textCache[url].catch(function () { delete textCache[url]; });
    }
    return textCache[url];
  }

  // a psalm or canticle verse (or its doxology)
  // ("℣. Glória Patri" without the star is the verse of a responsory: it has its own tones, never the psalm's)
  function isVerse(l) { return /^<n>\d+:\d+[a-z]?<\/n>/.test(l) || l.charAt(0) === '\u2060' || GP.test(l); }
  function goesAt(l) { return (/^<n>The psalm goes on from the antiphon, at “([^”]+)”/.exec(l) || ['', ''])[1]; }      // begin()'s line
  function verseAttrs(l, ps, la) {
    var t = plain(l.replace(/^<n>[^<]*<\/n>\s*/, '').replace(/^<r>[℣℟]\.<\/r>\s*/, '')).trim();
    var num = (/^(<n>[^<]*<\/n>|<r>[℣℟]\.<\/r>)\s*/.exec(l) || ['', ''])[1];
    var a = ' data-ps="' + esc(ps.ant) + '" data-t="' + esc(t) + '" data-num="' + esc(num) + '"';
    if (ps.first) { a += ' data-first="1"' + (ps.go && la !== true ? ' data-go="' + esc(ps.go) + '"' : ''); ps.first = false; }
    ps.go = '';
    if (ps.cant) a += ' data-cant="1"';
    if (la === true) a += ' data-en="1"';                    // the verse in English (js/entones.js)
    return a;
  }

  // the pages of the book each piece of the Hour stands on, in one quiet list at the foot of the Hour
  var srcs = [];
  // a citation of the general rubrics of the Breviary ("§ XII.6", "§ XII n. 3", "§ VI, num. 2", "§ xxiij. 1") opens that paragraph
  // in the Library's Rubrics of the Breviary (breviary-rubrics.html, tools/office/rubrics/brevrub_page.py); the words stay as they are
  function rubLinks(h, ed) {
    return h.replace(/§\s?([XVILxvijl]+)\b(?:(?:\s?n\.|,?\s?num\.)\s?(\d+)|\.\s?(\d+))?/g, function (m, r, a, b) {
      var sec = r.toUpperCase().replace(/J/g, 'I'), n = a || b;
      if (!/^[IVXL]+$/.test(sec)) return m;
      return '<a class="o-rubl" style="color:inherit;text-decoration:underline;text-decoration-style:dotted;text-underline-offset:2px" href="breviary-rubrics.html#' + ed + '-' + sec + (n ? '-' + n : '') + '">' + m + '</a>';
    });
  }
  function sources() {
    if (!srcs.length) return '';
    return '<details class="o-srcs hide-print"><summary>Pages of the book, and what was corrected</summary><dl>' + srcs.map(function (x) {
      return '<div><dt>' + esc(plain(x[0]).slice(0, 60)) + '</dt><dd>' + rubLinks(esc(x[1].replace(/ — machine reading, not yet checked against the book/g, '')), /^1909|bmv09|dead09/.test(state.rite) ? '1909' : '1924') + '</dd></div>';
    }).join('') + '</dl></details>';
  }
  var enSung = false;
  // the rubrics that stand between the lines of the opening of an Hour (bowing at the Glória Patri; from Septuagesima): over its score
  function hasNote(g, L) { return L.slice(g.s, g.e).some(function (x) { return /^<n>/.test(x); }); }
  function inNotes(g, L) { return g.kind === 'inc' || g.kind === 'or' ? L.slice(g.s, g.e).filter(function (x) { return /^<n>(?!\d+:\d+)/.test(x); }).map(drawLine).join('') : ''; }
  function enTone(g, la, en) { try { return OPEnTones.gabc(g, la, en, toneCtx || {}); } catch (e) { return null; } }
  // the English on the tones: the syllables and stresses, loaded only when the Office is sung in English
  var enLoading = null;
  // the scripts that draw and play the chant, only where the chant is shown
  var libs = null;
  function chantLibs() {
    if (window.exsurge && window.OPChant && window.OPTones) return exsurge.opReady;
    if (!libs) {
      libs = Promise.all(['js/exsurge.min.js', 'js/flats.js', 'js/play.js', 'js/chant.js', 'js/psalm.js', 'data/pointing.js', 'js/mtones.js', 'js/tones.js'].map(function (u) {
        return new Promise(function (ok, no) { var x = document.createElement('script'); x.src = u; x.async = false; x.onload = ok; x.onerror = no; document.body.appendChild(x); });
      })).then(function () { return exsurge.opReady; });
      libs.catch(function () { libs = null; });
    }
    return libs;
  }
  function enLoad() {
    if (enLoading) return enLoading;
    var add = function (src) { return new Promise(function (ok, no) { var x = document.createElement('script'); x.src = src; x.onload = ok; x.onerror = no; document.head.appendChild(x); }); };
    enLoading = Promise.all([add('js/entone.js'), add('data/en_stress.js')]).then(function () { return add('data/en_stress_ps.js'); }).then(function () { return add('data/en_stress_of.js'); })
      .then(function () { return add('js/entones.js'); }).catch(function () { enLoading = null; });
    return enLoading;
  }
  function drawRow(row, day, ps) {
    ps = ps || {};
    curDay = day;
    var en = cell(row[1], day), la = begin(rubEn(cell(row[0], day), en), en, day, state.hour, row.lead), lang = state.lang, html = '';
    if (la.beg && !srcs.some(function (x) { return x[0] === 'The antiphons'; })) begunSrc();
    var same = en.lines.join('\n') === la.lines.join('\n');
    if (!la.lines.length && /⟦/.test(blockText(row[0], day))) return '';   // every line of it is for another way of praying
    if (la.head || en.head) {
      html += '<h3 class="o-h">' + esc(lang === 'en' ? (en.head || la.head) : (la.head || en.head)) +
        (lang === 'both' && en.head && la.head && en.head !== la.head ? ' <span class="o-h-en">' + esc(en.head) + '</span>' : '') + '</h3>';
      if (/o-h-en/.test(html)) html = html.replace('<h3 class="o-h">' + esc(la.head), '<h3 class="o-h"><span class="o-h-la">' + esc(la.head) + '</span>');   // (its own box, for English on top)
    }
    // readings and psalms in English (enMarks): only where each Latin line has its English line; a chant over such lines
    // (a lesson or chapter tone) gives way to the English
    var sw = readEnOn() && lang === 'both' && !same && la.lines.length === en.lines.length ? enMarks(la.head, la.lines) : null;
    var enS = state.chant && window.OPEnTones && window.OPEnglish && chantMap && la.lines.length === en.lines.length && !same;   // sung in English
    var segs = state.chant && (lang !== 'en' || enS) ? chantSegs(la.lines, la.head, la.beg) : [];
    if (sw) segs = segs.filter(function (g) {
      for (var q = g.s, any = false; q < g.e; q++) if (sw[q] && hasEn(la.lines[q], en.lines[q])) any = true;
      if (any && enS && g.gabc && (g.eng = enTone(g, la.lines, en.lines))) { enSung = true; return true; }
      return !any;
    });
    if (lang === 'en' && enS) {
      // the whole Hour in English: the psalms, lessons, chapters, prayers and versicles on the tones; what has its own melody in letters
      var eo = '', eat = {}, sung = false;
      segs.forEach(function (g) { eat[g.s] = g; });
      ps.cant = /Benedictus|Magnificat/.test(la.head || '');
      for (var z = 0; z < en.lines.length; z++) {
        var eg = eat[z], ll = la.lines[z], el = en.lines[z];
        if (eg) {
          if (eg.kind === 'an') { ps.ant = /^Invitatorium/.test(la.head || '') ? null : eg.key; ps.first = true; }
          var ec = eg.gabc && enTone(eg, la.lines, en.lines);
          if (ec) { eo += inNotes(eg, en.lines) + chantDiv({gabc: ec, kind: eg.kind}); z = eg.e - 1; sung = true; continue; }
          for (; z < eg.e - 1; z++) eo += drawLine(en.lines[z]);
          eo += drawLine(en.lines[z]); continue;
        }
        if (/^<r>Ant\.<\/r>|^<r>℟\.(?:br\.)?<\/r>.* \* /.test(ll)) ps.ant = null;
        if (ps.ant && isVerse(ll) && hasEn(ll, el)) { eo += '<div class="' + lineClass(el) + ' o-pv"' + verseAttrs(el, ps, true) + '>' + fmt(el) + '</div>'; sung = true; }
        else eo += drawLine(el);
      }
      var kq = state.rite === '1954' && day.k && day.k[row[0]];
      if (kq) srcs.push([la.head || (la.lines.find(function (x) { return /^<r>(?:Psalmus|Canticum)/.test(x); }) || la.lines[0] || ''), kq]);
      if (sung) enSung = true;
      return '<section class="o-sec">' + html + '<div class="o-col">' + eo + '</div></section>';
    }
    ps.cant = /Benedictus|Magnificat/.test(la.head || '');
    var psalmCell = state.chant && lang !== 'en' && chantMap && (segs.length || ps.ant) && la.lines.some(isVerse);
    var at = {};
    segs.forEach(function (g) { at[g.s] = g; });
    var paired = lang === 'both' && !same && en.lines.length && la.lines.length === en.lines.length;
    if ((segs.length || psalmCell) && (lang === 'la' || paired || !en.lines.length || same)) {
      // chant in place of the Latin text; in "both", the English follows each chant as a translation
      var out = '';
      for (var i = 0; i < la.lines.length; i++) {
        var g = at[i];
        if (g) {
          if (g.kind === 'an') { ps.ant = /^Invitatorium/.test(la.head || '') ? null : g.key; ps.first = true; ps.go = ''; }
          out += inNotes(g, paired && hasNote(g, en.lines) ? en.lines : la.lines) + chantDiv(g.eng ? {gabc: g.eng, kind: g.kind} : g);
          if (paired) out += '<div class="o-tr">' + (g.eng ? la : en).lines.slice(g.s, g.e).filter(function (x) { return x.trim() && !((g.kind === 'inc' || g.kind === 'or') && /^<n>(?!\d+:\d+)/.test(x)); }).map(fmt).join('<br>') + '</div>';
          i = Math.max(i, g.e - 1);   // (a piece without a length must never hold the page: 25 Dec 2026)
          continue;
        }
        var l = la.lines[i];
        ps.go = goesAt(l) || ps.go;
        if (/^<r>Ant\.<\/r>|^<r>℟\.(?:br\.)?<\/r>.* \* /.test(l)) ps.ant = null;      // an antiphon without its chant: its psalm stays read
        var e2 = paired ? en.lines[i] : '', swl = sw && sw[i] && hasEn(l, e2);
        var va = ps.ant && isVerse(l) ? (!swl ? verseAttrs(l, ps, la) : enS ? verseAttrs(e2, ps, true) : '') : '';
        if (paired) {
          out += (!l.trim() && !e2.trim()) ? '<div class="o-gap"></div>' : pairRow(l, e2, va, swl);
        } else if (va) out += '<div class="' + lineClass(l) + ' o-pv"' + va + '>' + fmt(l) + '</div>';
        else out += drawLine(l);
      }
      html += '<div class="' + (paired ? 'o-lines' : 'o-col') + '">' + out + '</div>';
    } else if (segs.length) {
      // Latin and English of different lengths: chant in the Latin column
      var col = '';
      for (var k = 0; k < la.lines.length; k++) {
        if (at[k]) { col += chantDiv(at[k]); k = at[k].e - 1; } else col += drawLine(la.lines[k]);
      }
      html += '<div class="o-pair"><div class="o-la">' + col + '</div><div class="o-en">' + en.lines.map(drawLine).join('') + '</div></div>';
    } else if (lang === 'la' || !en.lines.length || same) {
      html += '<div class="o-col">' + la.lines.map(drawLine).join('') + '</div>';
    } else if (lang === 'en') {
      html += '<div class="o-col">' + en.lines.map(drawLine).join('') + '</div>';
    } else if (la.lines.length === en.lines.length) {
      // line by line, so that each verse sits beside its translation
      html += '<div class="o-lines">' + la.lines.map(function (l, i) {
        var e = en.lines[i];
        if (!l.trim() && !e.trim()) return '<div class="o-gap"></div>';
        return pairRow(l, e, '', sw && sw[i]);
      }).join('') + '</div>';
    } else if (readEnOn() && lang === 'both' && (sw = splitSwap(la, en))) {
      html += sw;
    } else {
      html += '<div class="o-pair"><div class="o-la">' + la.lines.map(drawLine).join('') +
        '</div><div class="o-en">' + en.lines.map(drawLine).join('') + '</div></div>';
    }
    // the 1954 Office rebuilt from the Breviarium S.O.P. 1924 (tools/office/b24/build54.py): a piece read on the 1924 page
    // carries its page (day.k: Latin block id -> citation)
    // (17 Dec 2026, Joseph: "things should look really nice, not sloppy": the pages stand together at the foot of the Hour, sources())
    var kc = state.rite === '1954' && day.k && day.k[row[0]];
    if (kc) srcs.push([la.head || (la.lines.find(function (x) { return /^<r>(?:Psalmus|Canticum)/.test(x); }) || la.lines[0] || ''), kc]);
    return '<section class="o-sec">' + html + '</section>';
  }

  function titleOf(day, hour) {
    var t = (hour === 'Vespera' || hour === 'Completorium') && day.tv && day.tv.length ? day.tv : day.t;
    t = ((t && t[0]) || '').replace(/\[([^\[\]]+)\]/g, '$1');
    return window.OPNames && state.rite !== '1962' ? OPNames.la(t) : t;
  }

  // while an Hour is on its way, the room of its title and of the page is held (shell.css .o-loading), so that what is
  // below does not move when it comes (speed-qol E)
  function loading(on) { var box = $('#office') && $('#office').parentNode; if (box) box.classList.toggle('o-loading', on); }

  function draw() {
    var main = $('#office'), d = state.date, key = iso(d);
    // Settings > Language: English, with the chant: the Hour is sung in English (js/entones.js); without it the pairs are shown by the style sheet
    state.lang = state.chant && window.OPLang && OPLang.get() === 'en' ? 'en' : 'both';
    if (state.cal) state.cal.set(d);
    $('#date').value = key;
    drawHours();
    $('#dayMeta').textContent = shortDate(d);   // the day at once, as office.html writes it before the scripts
    if (range && (key < range.from || key > range.to)) {
      loading(false);
      if (state.rite === '1962') {   // the Breviary of 1962 comes a few weeks at a time (tools/office/o62/done62.txt)
        var f0 = parseIso(range.from), t0 = parseIso(range.to), dm = function (x) { return x.getDate() + ' ' + MO[x.getMonth()]; };
        main.innerHTML = '<div class="o-soon"><p><b>This day is not in the 1962 Office yet.</b></p><p>It is being taken from the Breviary of 1962 a few weeks at a time, each day compared with the book first. Ready now: ' + dm(f0) + ' ' + f0.getFullYear() + ' to ' + dm(t0) + ' ' + t0.getFullYear() + '.</p>' +
          '<p class="o-soonb"><button type="button" data-a="go">Open ' + dm(f0) + '</button><button type="button" data-a="54">Pray this day from the 1954 Office</button></p></div>';
        main.querySelector('[data-a="go"]').onclick = function () { state.date = f0; go(); };
        main.querySelector('[data-a="54"]').onclick = function () { var q = $('#rite'); if (q) { q.value = '1954'; q.onchange(); } };
      } else main.innerHTML = '<p class="o-msg">The Office is ready for every day from ' + range.from + ' to ' + range.to + '. This date is outside that range for now.</p>';
      $('#dayTitle').textContent = ''; $('#dayRank').textContent = ''; $('#dayMeta').textContent = shortDate(d);
      return;
    }
    // while it comes: soft lines in the shape of the text, not "…" (11 Dec 2026)
    main.innerHTML = '<div class="o-skel" aria-label="Loading"><i class="h"></i><i></i><i></i><i class="s"></i><i class="h"></i><i></i><i></i><i></i><i class="s"></i></div>';
    loading(true);
    Promise.all([askDay(BASE, key), common ? null : PSALT[BASE] ? getInton().then(function () { return {}; }) : getCommon(BASE),
      state.chant ? chantLibs() : null,
      state.chant && !chantMap ? getJSON('data/chant/office.json').then(function (m) { chantMap = m; }).catch(function () {}) : null,
      state.chant && (state.lang === 'en' || readEnOn()) ? enLoad() : null])
      .then(function (r) {
        var day = r[0];
        if (r[1]) common = r[1];
        var base = BASE, get = function (hour) { return Promise.all(neededShards(day, hour).filter(function (s) { return !shards[s]; }).map(function (s) {
          return getJSON((PSALT[base] || base) + 'psalter/' + s + '.json').then(function (j) { if (base === BASE) shards[s] = j; });
        })); };
        // the psalms of the other Hours, once this one stands
        setTimeout(function () { if (base === BASE && common && iso(state.date) === key) get().catch(function () {}); }, 2500);
        return get(day.h[state.hour] ? state.hour : 'Vespera').then(function () { return day; });
      })
      .then(function (day) {
        if (iso(state.date) !== key) return;
        loading(false);
        var dk = state.rite + key, dn = !!(day.h && day.h.Defunctorum), dw = !!DEAD_ON[dk]; DEAD_ON[dk] = dn; if (dn !== dw || document.querySelectorAll('#hours button').length !== hoursOf(state.date).length) drawHours();
        if (state.hour === 'Defunctorum' && !dn) { state.hour = 'Vespera'; drawHours(); }
        if (state.hour === 'Graduales' && !isBmv(state.rite)) { state.hour = 'Matutinum'; drawHours(); }
        if (day.dead && !day.h[state.hour]) { state.hour = 'Vespera'; drawHours(); setHash(); }
        deadPill(!!day.dead);
        var hour = state.hour, h = hoursOf(state.date).filter(function (x) { return x[0] === hour; })[0];
        var full = titleOf(day, hour), t = full.split(' ~ ');
        $('#dayTitle').textContent = t[0];
        if (state.rite === '1909' && /§/.test(t[1] || '')) $('#dayRank').innerHTML = rubLinks(esc(t[1]), '1909'); else $('#dayRank').textContent = (t[1] || '') + (state.rite === '1909' && /^(Vespera|Completorium)$/.test(hour) && day.tv && day.tv.length && day.tv[0] !== day.t[0] ? ' · I Vespers' : '');
        // the 1954 Office: the pre-1955 rank (js/orank.js); where the day's text still keeps another Office (the data were built on
        // the 1962 calendar), say so above the Hour
        var rk = ork(), note = '';
        if (rk) {
          var vesp = (hour === 'Vespera' || hour === 'Completorium') && rk.vesperae.of === 'next', rk2 = vesp ? ork(addDays(d, 1)) : rk;
          if (rk2 && (day.src === 'b24a' || sameOffice(vesp ? {t: day.tv && day.tv.length ? day.tv : day.t} : day, rk2))) $('#dayRank').textContent = rk2.rank + (vesp ? ' · I Vespers' : '');
          // one short line (Joseph, 12 Dec 2026: declutter; was a paragraph)
          else if (rk2) note = '<p class="o-note o-1954">1954: ' + (vesp ? 'I Vespers of ' : '') + esc(rk2.title || 'the day of the Time') + '. Text below: the 1962 calendar, for now.</p>';
        }
        $('#dayMeta').textContent = shortDate(d);
        // the title and rank kept for the next visit to this Hour, which office.html writes before the scripts have run
        try { localStorage.setItem('officeHead', JSON.stringify({k: state.rite + '|' + key + '|' + hour, t: $('#dayTitle').textContent, r: $('#dayRank').textContent})); } catch (er) {}
        var rows = leads(rowsOf(day, hour), day); srcs = []; enSung = false;
        var gate = isBmv(state.rite) ? bmvGate(day.when, key, hour) : null; if (gate && gate.shut) rows = [];
        // AI English is marked as such (RULES.md § 2): at the foot of every Hour, and under its head when the English is shown
        var AIEN = ' <b>English:</b> much of it is an unofficial AI translation, not yet checked by a Dominican; the rest is the Douay-Rheims, the St Dominic Missal of 1959 and Divinum Officium.';
        main.innerHTML = '<header class="o-head"><h1>' + esc(h[1]) + '</h1><p class="o-sub">' + esc(h[2]) + '</p></header>' + '<p class="o-ai">The English is partly an unofficial AI translation, not yet checked by a Dominican.</p>' + note + (gate ? gate.html : '') +
          (function () { var ps = {}; toneCtx = state.chant ? makeToneCtx(day, hour) : null; return rows.map(function (row) { return drawRow(row, day, ps); }).join(''); })() +
          (day.dead ? deadFoot(AIEN) + sources() : isBmv(state.rite) ? (gate && gate.shut ? '<p class="o-src" hidden></p>' : bmvFoot(AIEN) + sources()) : state.rite === '1962' ? '<p class="o-src">' + SRC['1962'] + AIEN + '</p>' : state.rite === '1909' ? '<p class="o-src">Text from the Breviarium juxta ritum S. Ordinis Prædicatorum (Cormier, 1909).' + AIEN + '</p>' + sources() : day.src === 'b24a' ? '<p class="o-src">Text from the Breviarium juxta ritum S. Ordinis Prædicatorum (Rome, 1924), read by machine and compared with the books of 1909 and 1962; the feasts added later from the Missal of 1939, the Antiphonary of 1933 and the Breviary of 1962. A line without English is still being translated.' + AIEN + '</p>' + sources() : (day.src === 'b24' || (day.vsrc === 'b24' && (state.hour === 'Vespera'))) ? '<p class="o-src">This ' + (day.src === 'b24' ? 'day' : 'Hour') + ' is rebuilt from the Breviarium juxta ritum S. Ordinis Prædicatorum (Theissling, Rome 1924), with the feasts added up to 1954 from the Missale O.P. 1939: each piece read on the page of that Breviary gives its page. The psalter of the feria, the Scripture lessons and the ordinary are still those of Divinum Officium, <i>Ordo Praedicatorum – 1962</i> (MIT licence), until they are read too; parts not yet read are marked “in præparatione”. ' + AIEN + '</p>' : '<p class="o-src">Text from Divinum Officium, <i>Ordo Praedicatorum – 1962</i> (MIT licence), adapted to the Dominican books of 1933–1954. Where a Dominican text has no English yet, the Latin stands alone.' + AIEN + '</p>');
        document.title = h[2] + ' — ' + t[0];
        bmvDue(key, hour, day.t[0] || '');
        if (gate && gate.alone) { var ga = main.querySelector('.o-gate-go'); if (ga) ga.addEventListener('click', function () { bmvAlone = key; try { sessionStorage.setItem('bmvAlone', key); } catch (er) {} draw(); window.scrollTo(0, 0); }); }
        if (state.rite === 'bmv09') { var bk = document.createElement('a'), gr = hour === 'Graduales'; bk.className = 'o-bmv hide-print'; bk.href = '#' + (gr ? 'Matutinum' : hour) + '&d=' + key; bk.innerHTML = '<span><b>' + (hour === 'Completorium' ? 'Back to Compline of the day' : 'Then ' + (gr ? 'Matins' : h[2]) + ' of the day') + '</b></span><i aria-hidden="true">›</i>'; main.insertBefore(bk, main.querySelector('.o-src')); }
        if (enSung) { var es = document.createElement('p'); es.className = 'o-note o-ensing hide-print'; es.textContent = 'Sung in English: our own adaptation of the Order’s tones, for practice. The books give the tones for the Latin only; antiphons, hymns and responsories have their melodies in Latin.'; var ai0 = main.querySelector('.o-ai'); if (ai0) ai0.parentNode.insertBefore(es, ai0.nextSibling); }
        // at the foot of the Hour, the next one, so the Office reads on like a book (11 Dec 2026)
        (function () {
          var it = inTurn(), hs = it.L, i = it.i;
          var nx = hs[(i + 1) % hs.length], nd = i + 1 >= hs.length;
          var a = document.createElement('button'); a.type = 'button'; a.className = 'o-next hide-print';
          a.innerHTML = '<small>' + (nd ? 'Tomorrow' : 'Next') + '</small><b>' + nx[2] + '</b><span aria-hidden="true">›</span>';
          if (/^(Matutinum|Laudes|Prima|Tertia|Sexta|Nona|Vespera|Completorium)$/.test(nx[0])) { a.classList.add('o-sky'); a.style.setProperty('--sky', 'url("' + new URL('art/sky/' + nx[0] + '-s.webp', document.baseURI).href + '")'); a.style.setProperty('--sp', {Matutinum: 30, Laudes: 58, Prima: 40, Tertia: 26, Sexta: 14, Nona: 26, Vespera: 60, Completorium: 40}[nx[0]] + '%'); if (window.OPSky && OPSky.mini) { var kd = key.split('-'); OPSky.mini(a, nx[0], new Date(+kd[0], kd[1] - 1, +kd[2] + (nd ? 1 : 0))); } }   // (the next Hour under its own sky, with the moon of that night: 25 Dec 2026)
          a.addEventListener('click', function () { step(1); });
          main.insertBefore(a, main.querySelector('.o-src'));   // (before the sources: 24 Dec 2026)
        })();
        // Ash Wednesday and Maundy Thursday: after None the seven Penitential Psalms, in choir (Breviary 1909, pp. 355, 444; 1924, pp. 458, 555)
        var pen = hour === 'Nona' && /^(1909|1954)$/.test(state.rite) && /^Feria (IV|Quarta) (post )?Ciner|^Feria V\.? in Cena Domini/.exec(day.t[0] || '');
        if (pen) bmvCard(main, 'rites.html#penitential-' + (/Cena/.test(pen[0]) ? 'cena' : 'cin') + '-' + (state.rite === '1909' ? '1909' : '1924'), 'The seven Penitential Psalms', 'Today they are said in choir after None.', main.querySelector('.o-next'));
        foldSources(main);
        // the long rubric on when the Office of the Dead is said, folded under its own name
        if ((day.dead && hour === 'Vespera') || hour === 'Defunctorum') { var ds = main.querySelector('.o-sec'), dh = ds && ds.querySelector('.o-h'); if (dh && /Defunctorum/.test(dh.textContent)) { var df = document.createElement('details'); df.className = 'o-ab o-dead-w'; df.innerHTML = '<summary>When it is said, and how the choir stands</summary>'; ds.parentNode.insertBefore(df, ds); df.appendChild(ds); dh.remove(); } }
        if (!swipeDir && drawn++) { main.classList.remove('calm-in'); void main.offsetWidth; main.classList.add('calm-in'); }
        // the first time on a phone: a quiet word that a swipe turns the page
        try { if (matchMedia('(pointer: coarse)').matches && !localStorage.getItem('swipeTip')) { localStorage.setItem('swipeTip', '1');
          var tip = document.createElement('div'); tip.className = 'o-tip hide-print'; tip.textContent = 'Swipe across the text for the next Hour';
          document.body.appendChild(tip); setTimeout(function () { tip.classList.add('on'); }, 900); setTimeout(function () { tip.classList.remove('on'); setTimeout(function () { tip.remove(); }, 500); }, 5200); } } catch (er) {}
        if (swipeDir) { main.classList.remove('sw-next', 'sw-prev'); void main.offsetWidth; main.classList.add(swipeDir > 0 ? 'sw-next' : 'sw-prev'); swipeDir = 0; }
        // a verse of the Bible set on two lines (Ps. 99: "Jubiláte Deo..." and "Introíte in conspéctu ejus...", both v. 2) shows
        // its number once, on its first line (11 Dec 2026)
        // (the Latin and the English counted apart: the English's own number is for English only)
        [false, true].forEach(function (enSide) { var pv = null; Array.prototype.forEach.call(main.querySelectorAll('.r.vn, .o-l.ant, .o-h'), function (x) {
          if (!x.classList.contains('vn')) { pv = null; return; }
          if (!!x.closest('.o-en') !== enSide) return;
          var n = (x.textContent.match(/^\d+/) || [''])[0]; if (n && n === pv) x.classList.add('vn-rep'); pv = n || pv; }); });
        if (state.chant) { drawChants(main); drawPsalms(main); }
      })
      .catch(function () {
        loading(false);
        main.innerHTML = '<p class="o-msg">The Office for this day could not be loaded. If you are offline, open the day once while online to keep it.</p>';
      });
  }

  // the sources of the Little Office, and what its book says of it
  // the end of an Hour is quiet: where the text is from, and the pages of the book, stand folded in one line; that the English is partly AI stays in sight
  // (RULES.md § 2); on paper the source is printed as before (25 Dec 2026, Joseph: "I want people to feel relaxed after they use it")
  var drawn = 0;
  function foldSources(main) {
    var p = main.querySelector('.o-src'), dl = main.querySelector('.o-srcs'); if (!p) return;
    var f = document.createElement('details'), s = document.createElement('summary'), q = p.cloneNode(true), ai = document.createElement('p');
    f.className = 'o-ab hide-print'; s.textContent = 'About this text'; f.appendChild(s); q.className = 'o-ab-p'; f.appendChild(q);
    if (dl) { var h = document.createElement('h4'); h.textContent = dl.querySelector('summary').textContent; f.appendChild(h); f.appendChild(dl.querySelector('dl')); dl.remove(); }
    ai.className = 'o-aif hide-print'; ai.textContent = 'The English is partly an unofficial AI translation, not yet checked by a Dominican.';
    p.classList.add('o-src-paper'); p.parentNode.insertBefore(f, p); p.parentNode.insertBefore(ai, f);
  }
  function deadFoot(ai) {
    return state.rite === 'dead09'
      ? '<p class="o-src">The Office of the Dead from the Breviarium juxta ritum S. Ordinis Prædicatorum (Cormier, 1909), vol. 1, pp. 174*–193*.' + ai + '</p>'
      : '<p class="o-src">The Office of the Dead from the Breviarium juxta ritum S. Ordinis Prædicatorum (Rome, 1924), pp. 146*–165*.' + ai + '</p>';
  }
  // for whom it is said: one choice on the head of the page (it changes the prayers), with the case of an anniversary on the same day
  function deadPill(on) {
    var box = $('#deadFor'); if (!on) { if (box) box.remove(); return; }
    if (box || !window.OPLang || !OPLang.pill) return;
    var k = deadFor(), save = function (n, v) { try { localStorage.setItem(n, v); } catch (e) {} cache = {}; draw(); };
    box = document.createElement('div'); box.id = 'deadFor'; box.className = 'o-dead hide-print';
    var p = OPLang.pill(WHO, k.w, 'For whom', function (v) { save('deadFor', v); an(v); }); p.querySelector('svg').outerHTML = '<span class="o-dead-k">For</span>';
    var l = document.createElement('label'); l.className = 'o-dead-a'; l.innerHTML = '<input type="checkbox"><span>An anniversary falls on this day</span>';
    var c = l.firstChild; c.checked = k.p; c.addEventListener('change', function () { save('deadAnn', c.checked ? '1' : '0'); });
    function an(v) { l.hidden = !/[mfse]/.test(v); } an(k.w); box.appendChild(p); p.querySelector('.who-list').appendChild(l);
    var h = document.querySelector('.ph-oday'); if (h) h.parentNode.insertBefore(box, h.nextSibling); else { var o = document.querySelector('#office'); o.parentNode.insertBefore(box, o); }
  }
  function bmvFoot(ai) {
    if (state.hour === 'Graduales') return '<p class="o-src">The Gradual Psalms from the Breviarium juxta ritum S. Ordinis Prædicatorum (' + (state.rite === 'bmv09' ? 'Cormier, 1909), vol. 1, pp. 158*–159*; when they are said: Cæremoniale O.P., 1869, nn. 333–334.' : 'Rome, 1924), pp. 139*–140*.') + ai + '</p>';
    return state.rite === 'bmv09'
      ? '<p class="o-src">The daily Office of Our Lady (Officium quotidianum B. Mariæ V.) from the Breviarium juxta ritum S. Ordinis Prædicatorum (Cormier, 1909), vol. 1, pp. 159*–174*. It is said before each Hour of the day, Compline after Compline (§ XXXVII).' + ai + '</p>'
      : '<p class="o-src">The Little Office of Our Lady (Officium parvum B. Mariæ Virginis) from the Breviarium juxta ritum S. Ordinis Prædicatorum (Rome, 1924), pp. 140*–146*, there “for private recitation”: “the obligation of saying the daily Office of the B. V. M. has been removed, but its private recitation is warmly commended to the Brethren’s devotion” (General rubrics, § XL).' + ai + '</p>';
  }
  // Is the Little Office said now? (Joseph, 25 Dec 2026: "I should only be allowed to pray the little offices when I would be, and when the rubrics allow it, follow every rubric".)
  // 1909: the table of tools/office/bmv/text.py when(), by § XXXVII of the General rubrics and the Cæremoniale of 1869, nn. 316-317, 333. On a day it is left out the page says why, with the rubric, and when it is
  // next said; the text opens only where n. 317 gives leave ("Si qui tamen in supradictis diebus illud dicere ex devotione voluerint, per se submisse illud dicant"). 1924: § XL, private, any day.
  var bmvAlone = ''; try { bmvAlone = sessionStorage.getItem('bmvAlone') || ''; } catch (er) {}
  var BMVW = {
    s: ['It is Sunday: the Little Office is left out from Matins to Compline.', '§\u00a0XXXVII, n.\u00a02'],
    o: ['The day stands within a solemn octave, in which the Little Office is left out.', '§\u00a0XXXVII, n.\u00a02'],
    u: ['The Office of the day is of Duplex rite or above: the Little Office is left out, from the first Vespers of the feast to its Compline.', '§\u00a0XXXVII, n.\u00a02'],
    t: ['It is an octave day of three lessons, on which the Little Office is left out.', ''],
    m: ['The Office of the day is itself of Our Lady, so the Little Office is left out.', '§\u00a0XXXVII, n.\u00a02'],
    M: ['The Office of the day is itself of Our Lady, so the Little Office is left out.', '§\u00a0XXXVII, n.\u00a02'],
    n: ['From the Vigil of Christmas to the morrow of the octave of the Epiphany the Little Office is left out.', '§\u00a0XXXVII, n.\u00a02'],
    p: ['From Vespers of the Wednesday in Holy Week to Low Sunday the Little Office is left out.', '§\u00a0XXXVII, n.\u00a02'],
    v: ['On the Vigils of Christmas and of the Epiphany the Little Office is not said.', '§\u00a0XXXVII, n.\u00a02; Cæremoniale 1869, n.\u00a0316'],
    h: ['From Vespers of the Wednesday in Holy Week the Little Office is not said.', '§\u00a0XXXVII, n.\u00a02; Cæremoniale 1869, n.\u00a0316'],
    g: ['The Office is the Saturday Office of Our Lady: the Little Office is left out, and the Gradual Psalms are said, before Matins.', '§\u00a0XXXVII, n.\u00a02; Cæremoniale 1869, nn.\u00a0316, 333']};
  function bmvGate(W, key, hour) {
    if (!W) return {html: '<p class="o-note o-when">Private prayer, for any day: the obligation has ended, “but its private recitation is warmly commended to the Brethren’s devotion” (General rubrics of 1924, §\u00a0XL).</p>'};
    var eve = /^(Vespera|Completorium)$/.test(hour), c = (W[key] || '').charAt(eve ? 1 : 0), ds = Object.keys(W).sort(), i, wd = function (k) { return shortDate(new Date(+k.slice(0, 4), +k.slice(5, 7) - 1, +k.slice(8))); };
    var link = function (k, h, t) { return '<a href="#' + h + '&d=' + k + '&o=bmv09">' + t + '</a>'; };
    if (hour === 'Graduales') {
      var g = ds.filter(function (k) { return k >= key && W[k].charAt(0) === 'g'; })[0];
      return {html: '<p class="o-note o-when">' + (g === key ? 'Said today, before Matins: the Office is the Saturday Office of Our Lady (Cæremoniale 1869, n.\u00a0333).' : 'In choir on the Saturdays when the Office is of Our Lady, before Matins (Cæremoniale 1869, n.\u00a0333)' + (g ? '; next on ' + link(g, 'Graduales', wd(g)) : '') + '; also while Viaticum is carried to the sick, and at the burial of a friar (n.\u00a0335).') + '</p>'};
    }
    if (c === 'D') return {html: '<p class="o-note o-when">Said today, ' + (hour === 'Completorium' ? 'after Compline, before the Salve Regina' : 'before the same Hour of the day') + ' (General rubrics, §\u00a0XXXVII).</p>'};
    var w = BMVW[c]; if (!w) return null;
    var may = 'souptmnp'.indexOf(c) >= 0, on = may && bmvAlone === key, nx = '';
    for (i = 0; i < ds.length && !nx; i++) {
      if (ds[i] < key) continue;
      var a = W[ds[i]].charAt(0) === 'D' && !(ds[i] === key && eve), b = W[ds[i]].charAt(1) === 'D';
      if (ds[i] === key && (eve ? b : false)) b = false;
      if (a || b) nx = 'It is next said ' + (ds[i] === key ? 'today' : 'on ' + wd(ds[i])) + ', ' + (a && b ? 'at every Hour' : a ? 'from Matins to None' : 'at Vespers and Compline') + '. ' + link(ds[i], a ? 'Matutinum' : 'Vespera', ds[i] === key ? 'Open Vespers' : 'Open that day');
    }
    var ref = w[1] ? 'General rubrics, ' + w[1] + '.' : 'Cæremoniale 1869, n.\u00a0317.';
    if (on) return {html: '<p class="o-note o-when">Left out today by the rubric; whoever wishes may say it alone and in a low voice (Cæremoniale 1869, n.\u00a0317).</p>'};
    return {shut: 1, alone: may, html: '<section class="o-gate"><h2>' + (/^[vhM]$|^g$/.test(c) || may ? 'Left out today' : '') + '</h2><p>' + w[0] + '</p><p class="o-gate-r">' + ref + '</p>' + (nx ? '<p>' + nx + '</p>' : '') +
      (c === 'g' && !eve ? '<p>' + link(key, 'Graduales', 'The Gradual Psalms') + '</p>' : '') +
      (may ? '<div class="o-gate-a"><p>“If any, however, wish to say it out of devotion on the said days, they are to say it by themselves, in a low voice.” Cæremoniale 1869, n.\u00a0317.</p><button type="button" class="o-gate-go">Say it alone, out of devotion</button></div>' : '') + '</section>'};
  }
  // 1909: the daily Office of Our Lady before each Hour (Compline: after it) on the days the General rubrics name (§ XXXVII; tools/office/bmv/text.py when)
  function bmvCard(main, href, t, x, before) {
    var a = document.createElement('a'); a.className = 'o-bmv hide-print'; a.href = href; a.innerHTML = '<span><b>' + t + '</b><small>' + x + '</small></span><i aria-hidden="true">›</i>';
    var hd = main.querySelector('.o-head'); if (before) main.insertBefore(a, before); else if (hd) hd.parentNode.insertBefore(a, hd.nextSibling);
  }
  function bmvDue(key, hour, title) {
    if (state.rite !== '1909') return;
    // the Saturdays of Our Lady's Office: the Gradual Psalms before Matins (Cæremoniale 1869, n. 333)
    if (hour === 'Matutinum' && /^Officium B\. Mariæ Virginis in Sabbato/.test(title)) bmvCard($('#office'), '#Graduales&d=' + key + '&o=bmv09', 'The Gradual Psalms', 'Today they are said before Matins. Cæremoniale 1869, n.\u00a0333.');
    getJSON('data/officebmv09/when.json').then(function (J) {
      if (state.rite !== '1909' || iso(state.date) !== key || state.hour !== hour) return;
      var L = {Matutinum: 'M', Laudes: 'L', Prima: 'P', Tertia: 'T', Sexta: 'S', Nona: 'N', Vespera: 'V', Completorium: 'C'}[hour], main = $('#office');
      if (!L || (J[key] || '').charAt(/[VC]/.test(L) ? 1 : 0) !== 'D' || main.querySelector('.o-bmv[href*="#' + hour + '&"]')) return;
      var nm = hoursOf(state.date).filter(function (x) { return x[0] === hour; })[0][2];
      bmvCard(main, '#' + hour + '&d=' + key + '&o=bmv09', 'Little Office of Our Lady', (L === 'C' ? 'Today it is said after Compline, before the Salve Regina.' : 'Today it is said before ' + nm + '.') + ' General rubrics, §\u00a0XXXVII.', L === 'C' && main.querySelector('.o-next'));
    }).catch(function () {});
  }
  function drawHours() {
    $('#hours').innerHTML = hoursOf(state.date).map(function (h) {
      var on = h[0] === state.hour;
      return '<button type="button" role="tab" data-h="' + h[0] + '" aria-selected="' + on + '" class="sbtn' + (on ? ' on' : '') + '">' + h[2] + '</button>';
    }).join('');
    // on a phone the bar scrolls sideways: bring the chosen Hour into view (Vespers and Compline were hidden past the edge)
    var hb = $('#hours'), cur = hb && hb.querySelector('.sbtn.on');
    if (hb && cur && hb.scrollWidth > hb.clientWidth) hb.scrollLeft = Math.max(0, cur.offsetLeft - (hb.clientWidth - cur.offsetWidth) / 2);
    if (hb) {
      var edges = function () { var x = hb.scrollLeft, more = hb.scrollWidth - hb.clientWidth; hb.classList.toggle('fl', x > 2); hb.classList.toggle('fr', more - x > 2); };
      if (!hb.__edges) { hb.addEventListener('scroll', function () { hb.__edges(); }, {passive: true}); window.addEventListener('resize', function () { hb.__edges(); }); }
      hb.__edges = edges; edges();
    }
    var lb = $('#langs');
    if (lb) Array.prototype.forEach.call(lb.querySelectorAll('button'), function (b) {
      var on = b.getAttribute('data-l') === (window.OPLang ? OPLang.get() : 'tap');
      b.classList.toggle('on', on); b.setAttribute('aria-pressed', on);
    });
    var rt = $('#rite');
    if (rt) {
      rt.value = state.rite;
      rt.onchange = function () {
        setRite(this.value); linkRite = isDead(state.rite) ? state.rite : '';      // (the Office of the Dead is opened when it is wanted; it is no one's Office of every day)
        if (!linkRite) try { localStorage.setItem('officeRite', state.rite); } catch (er) {}
        setHash();
        getJSON(BASE + 'range.json').then(function (r) { range = r; }).catch(function () {}).then(draw);
      };
    }
    var pr = $('#priest');
    if (pr) pr.checked = state.priest;
    var al = $('#alone');
    if (al) al.checked = state.alone;
    markRub();
    [['#nextHr', 'next'], ['#pretL', 'pretL'], ['#allHy', 'allHy'], ['#allPs', 'allPs']].forEach(function (x) { if ($(x[0])) $(x[0]).checked = state[x[1]]; });
    var ch = $('#chant');
    if (ch) ch.checked = state.chant;
  }

  function setHash() {
    var h = '#' + state.hour + '&d=' + iso(state.date) + (isBmv(state.rite) || isDead(state.rite) ? '&o=' + state.rite : '');
    if (location.hash !== h) history.replaceState(null, '', h);
  }
  function go() { setHash(); draw(); window.scrollTo(0, 0); }
  // a swipe across the text goes to the next Hour (to the left) or the one before (to the right), past Compline to the next
  // day's Matins; the new Hour slides in from that side (Joseph, 11 Dec 2026). Not from a chant, a field or a bar that
  // scrolls sideways, nor from the screen's edges (Safari's own back and forward), nor while text is being selected.
  var swipeDir = 0;
  function step(dir) {
    var it = inTurn(), hs = it.L, j = it.i + dir;
    if (j >= hs.length) { j = 0; state.date = addDays(state.date, 1); } else if (j < 0) { j = HOURS.length - 1; state.date = addDays(state.date, -1); }
    state.hour = (hs[j] || HOURS[j])[0]; swipeDir = dir; go();
  }
  function swipes(box) {
    var x0 = 0, y0 = 0, t0 = 0, on = false;
    box.addEventListener('touchstart', function (e) {
      on = false; if (e.touches.length !== 1) return;
      var t = e.touches[0];
      if (t.clientX < 24 || t.clientX > window.innerWidth - 24) return;
      if (e.target.closest && e.target.closest('input, select, textarea, button, .o-chant, .chant, .pl, [data-noswipe]')) return;
      x0 = t.clientX; y0 = t.clientY; t0 = Date.now(); on = true;
    }, {passive: true});
    box.addEventListener('touchend', function (e) {
      if (!on) return; on = false;
      var t = e.changedTouches[0], dx = t.clientX - x0, dy = t.clientY - y0;
      if (Math.abs(dx) < 70 || Math.abs(dx) < Math.abs(dy) * 2.2 || Date.now() - t0 > 650) return;
      try { if (String(window.getSelection())) return; } catch (er) {}
      step(dx < 0 ? 1 : -1);
    }, {passive: true});
  }

  // a link may name the Office (&o=bmv): it holds for that page only; the choice of the Settings is kept
  var linkRite = '';
  function readHash() {
    var m = /^#(\w+)(?:&d=(\d{4}-\d\d-\d\d))?/.exec(location.hash), o = (/&o=(\w+)/.exec(location.hash) || [])[1], kept = '1954';
    try { kept = riteOf(localStorage.getItem('officeRite')); } catch (e) {}
    if (o && BASES[o]) { linkRite = o; setRite(o); } else if (linkRite) { linkRite = ''; setRite(kept); }
    state.hour = m && HOURS.concat([DEAD, GRAD]).some(function (h) { return h[0] === m[1]; }) ? m[1] : hourNow();
    state.date = (m && parseIso(m[2])) || new Date((window.OPPlace ? OPPlace.now() : new Date()).setHours(0, 0, 0, 0));
  }

  function start() {
    if (!$('#office')) return;
    readHash();
    swipes($('#office'));
    $('#hours').addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      state.hour = b.getAttribute('data-h'); go();
    });
    var lb = $('#langs');
    if (lb) lb.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      var m = b.getAttribute('data-l');
      if (window.OPLang) OPLang.set(m);
      draw();
    });
    var pr = $('#priest');
    var ch = $('#chant');
    if (ch) ch.addEventListener('change', function () {
      state.chant = this.checked;
      try { localStorage.setItem('officeChant', state.chant ? '1' : '0'); } catch (er) {}
      draw();
    });
    if (pr) pr.addEventListener('change', function () {
      state.priest = this.checked;
      try { localStorage.setItem('officePriest', state.priest ? '1' : '0'); } catch (er) {}
      draw();
    });
    // readings and psalms in English (enMarks): the switch, and its line saying it works with Language: Latin
    var re = $('#rdEn');
    var reMark = function () {
      var reNote = $('#rdEnNote');   // (js/pages.js moves the note into the switch row of the sheet)
      if (re) re.checked = state.rdEn;
      if (reNote) reNote.textContent = (window.OPLang ? OPLang.get() : 'tap') === 'tap' ? 'Antiphons, hymns, prayers and the Ordinary stay in Latin. Tap a line for its Latin.'
        : 'Works when the language is Latin. Antiphons, hymns, prayers and the Ordinary stay in Latin.';
    };
    reMark();
    if (re) re.addEventListener('change', function () {
      state.rdEn = this.checked;
      try { localStorage.setItem('officeReadEn', state.rdEn ? '1' : '0'); } catch (er) {}
      reMark(); draw();
    });
    document.addEventListener('oplang', function () { reMark(); if (state.rdEn || state.chant) draw(); });
    // Full rubrics; another Hour follows at once (the Fidélium, the Salve Regína and the rest are then said after the last one)
    var sr = $('#oRub');
    if (sr) sr.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      state.full = b.getAttribute('data-v') === 'full';
      try { localStorage.setItem('officeFull', state.full ? '1' : '0'); } catch (er) {}
      markRub(); draw();
    });
    $('#office').addEventListener('click', openCaer);
    [['#nextHr', 'next', 'officeNext'], ['#pretL', 'pretL', 'officePret'], ['#allHy', 'allHy', 'officeAllHy'], ['#allPs', 'allPs', 'officeAllPs']].forEach(function (x) {
      var el = $(x[0]);
      if (el) el.addEventListener('change', function () {
        state[x[1]] = this.checked;
        try { localStorage.setItem(x[2], this.checked ? '1' : '0'); } catch (er) {}
        draw();
      });
    });
    // the Office said alone (extra Chorum, "Quando autem frater solus dicit …"): js/office.js roleOk, flags c / a
    var al = $('#alone');
    if (al) al.addEventListener('change', function () {
      state.alone = this.checked;
      try { localStorage.setItem('officeAlone', state.alone ? '1' : '0'); } catch (er) {}
      draw();
    });
    if (window.matchMedia && matchMedia('(max-width: 960px)').matches) Array.prototype.forEach.call(document.querySelectorAll('.side .collapse'), function (x) { x.removeAttribute('open'); });
    if (window.OPCal && $('#cal')) state.cal = OPCal($('#cal'), {date: state.date, lazy: true, onPick: function (d) { state.date = d; go(); }});
    // the new date stands at once, the Hour of it is drawn a moment after; several presses in a row are one drawing (24 Dec 2026)
    var stepT = 0, stepDay = function (n) {
      state.date = addDays(state.date, n); $('#dayMeta').textContent = shortDate(state.date);
      if (stepT) return;
      stepT = 1; requestAnimationFrame(function () { setTimeout(function () { stepT = 0; go(); }, 0); });
    };
    $('#prevDay').addEventListener('click', function () { stepDay(-1); });
    $('#nextDay').addEventListener('click', function () { stepDay(1); });
    $('#date').addEventListener('change', function () { var d = parseIso(this.value); if (d) { state.date = d; go(); } });
    window.addEventListener('hashchange', function () { readHash(); if (range) draw(); else getJSON(BASE + 'range.json').then(function (r) { range = r; }).catch(function () {}).then(draw); });
    getJSON(BASE + 'range.json').then(function (r) { range = r; }).catch(function () {}).then(function () { setHash(); draw(); });
  }

  // one Hour as data, for the printed booklets (js/booklet.js, the Holy Week set): the rows this page draws, with the chants
  // found in them. The day is read from the Office chosen (1909 or 1954) and given as it stands there, so that a day still
  // "in præparatione" prints as such and fills in by itself once its Office is published.
  var SRC = {
    '1962': 'Text from the Breviarium juxta ritum Ordinis Prædicatorum (Rome, 1962), by its rubrics of 1960, prepared with Divinum Officium (Ordo Praedicatorum – 1962, MIT licence) and compared line by line with the pages; the Martyrology from the Martyrologium O.P. of 1925.',
    '1909': 'Text from the Breviarium juxta ritum S. Ordinis Prædicatorum (Cormier, 1909); English from Divinum Officium where the texts agree.',
    b24a: 'Text from the Breviarium juxta ritum S. Ordinis Prædicatorum (Theissling, Rome 1924), with the feasts added up to 1954 from the Missale O.P. 1939, the Antiphonarium 1933 and the Breviarium 1962, each marked; the pages missing in our copy from the Breviarium of 1909.',
    b24: 'Rebuilt from the Breviarium juxta ritum S. Ordinis Prædicatorum (Theissling, Rome 1924), with the feasts added up to 1954 from the Missale O.P. 1939; the psalter of the feria, the Scripture lessons and the ordinary are still those of Divinum Officium, Ordo Praedicatorum – 1962 (MIT licence), until they are read too. English is Divinum Officium’s, and the Missal’s for the prayer.',
    '1954': 'Text from Divinum Officium, Ordo Praedicatorum – 1962 (MIT licence), adapted to the Dominican books of 1933–1954. English is Divinum Officium’s.'
  };
  function hourData(key, hour, o) {
    o = o || {};
    var rite = /^(1909|1962)$/.test(o.rite) ? o.rite : '1954', h = HOURS.concat([DEAD]).filter(function (x) { return x[0] === hour; })[0];
    if (!h) return Promise.reject(new Error('no Hour ' + hour));
    if (state.rite !== rite) { state.rite = rite; BASE = BASES[rite]; cache = {}; common = null; shards = {}; range = null; }
    var base = BASE, set = function () { state.date = parseIso(key); state.priest = !!o.priest; state.chant = !!o.chant; state.lang = 'both'; if (o.full != null) state.full = !!o.full; };
    return Promise.all([getJSON(base + 'range.json').catch(function () { return null; }), getJSON(base + key.slice(0, 4) + '/' + key.slice(5) + '.json'),
      common ? null : getCommon(base), o.chant && !chantMap ? getJSON('data/chant/office.json').then(function (m) { chantMap = m; }).catch(function () {}) : null])
      .then(function (r) {
        var day = r[1];
        if (r[2]) common = r[2];
        set();
        return Promise.all(neededShards(day).filter(function (s) { return !shards[s]; }).map(function (s) {
          return getJSON(base + 'psalter/' + s + '.json').then(function (j) { shards[s] = j; });
        })).then(function () { return [day, r[0]]; });
      })
      .then(function (r) {
        var day = r[0];
        set(); curDay = day;
        toneCtx = o.chant ? makeToneCtx(day, hour) : null;   // (the tunes chosen by day at Compline; the recited tones only where js/tones.js is loaded)
        var t = titleOf(day, hour).split(' ~ ');
        var rows = leads(rowsOf(day, hour), day).map(function (row) {
          var en = cell(row[1], day), la = begin(rubEn(cell(row[0], day), en), en, day, hour, row.lead);
          // in print the strophes of a hymn are given verse by verse
          if (la.lines.length === en.lines.length && la.lines.some(function (x) { return /<br>/.test(x); })) {
            var L2 = [], E2 = [];
            la.lines.forEach(function (x, i) {
              var v = x.split(/<br> ?/), w = en.lines[i].split(/<br> ?/);
              v.forEach(function (y, j) { L2.push(y); E2.push(w.length === v.length ? w[j] : j ? '' : en.lines[i].replace(/<br> ?/g, ' ')); });
            });
            la.lines = L2; en.lines = E2;
          }
          var keepHy = state.allHy; state.allHy = true;      // ("Hymns should be completely set to music": Joseph, 5 Dec 2026)
          var segs = o.chant ? chantSegs(la.lines, la.head, la.beg).map(function (g) {
            var m = chantMap && chantMap[g.key];
            return {s: g.s, e: g.e, kind: g.kind, key: g.key, file: g.file || (g.ben && g.ben.id) || (m && m[0]) || null, full: g.kind === 'an' && /!k\.0\./.test(g.file || '') ? g.file.replace(/!.*$/, '') : null, words: g.words || null, own: g.own || null, ends: g.ends || null, amen: !!g.amen, mode: g.mode || (m && m[1]) || '', diff: (m && m[4]) || '', tp: g.file ? (g.tp === undefined ? true : !!g.tp) : !!(m && m[2]), gabc: g.gabc || (g.ben && !g.ben.id && g.ben.gabc) || null, roman: !!(m && m[5] === 'R'), whole: !!(m && m[3])};
          }).filter(function (g) { return (g.file || g.gabc) && g.kind !== 'st'; }) : [];
          state.allHy = keepHy;
          var kc = rite === '1954' && day.k && day.k[row[0]];
          return {head: la.head, headEn: en.head, la: la.lines, en: en.lines, segs: segs, cite: kc || ''};
        });
        return {hour: hour, la: h[1], en: h[2], title: t[0], rank: t[1] || '', rows: rows, rite: rite, range: r[1],
          src: rite !== '1954' ? SRC[rite] : day.src === 'b24a' ? SRC.b24a : (day.src === 'b24' || (day.vsrc === 'b24' && hour === 'Vespera')) ? SRC.b24 : SRC['1954']};
      });
  }
  // Hours of the Office drawn inside another page, as this page draws them (Holy Week: Tenebræ of the Triduum, js/app.js)
  function into(box, key, hours, o) {
    o = o || {};
    var rite = /^(1909|1962)$/.test(o.rite) ? o.rite : '1954';
    if (state.rite !== rite) { state.rite = rite; BASE = BASES[rite]; cache = {}; common = null; shards = {}; range = null; }
    var base = BASE;
    return Promise.all([o.day ? getJSON(o.day) : getJSON(base + key.slice(0, 4) + '/' + key.slice(5) + '.json'), common ? null : getCommon(base),
      chantMap ? null : getJSON('data/chant/office.json').then(function (m) { chantMap = m; }), chantLibs()])
      .then(function (r) {
        if (r[1]) common = r[1];
        var need = []; hours.forEach(function (h) { neededShards(r[0], h).forEach(function (s) { if (!shards[s] && need.indexOf(s) < 0) need.push(s); }); });
        return Promise.all(need.map(function (s) { return getJSON(base + 'psalter/' + s + '.json').then(function (j) { shards[s] = j; }); })).then(function () { return r[0]; });
      })
      .then(function (day) {
        state.date = parseIso(key); state.chant = true; state.priest = false; state.full = false; srcs = []; enSung = false;
        state.lang = window.OPLang && OPLang.get() === 'en' ? 'en' : 'both';
        return (state.lang === 'en' ? enLoad() : Promise.resolve()).then(function () {
          box.innerHTML = hours.map(function (hour) {
            state.hour = hour; toneCtx = makeToneCtx(day, hour);
            var ps = {}, h = HOURS.filter(function (x) { return x[0] === hour; })[0];
            return '<section class="o-in" data-hour="' + hour + '"><header class="o-in-h"><h2>' + esc(h[1]) + '</h2><p>' + esc(h[2]) + '</p></header>' + leads(rowsOf(day, hour), day).map(function (row) { return drawRow(row, day, ps); }).join('') + '</section>';
          }).join('');
          drawChants(box); drawPsalms(box);
          box.addEventListener('click', openCaer);
          return day;
        });
      });
  }
  function plainLine(l) { return fmt(l.replace(/ ⟨(\d+)\w*⟩/g, ' (Cær. O.P. n. $1)')).replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&'); }

  window.OfficeOP = {iso: iso, state: function () { return state; }, cell: cell, rubEn: rubEn, hour: hourData, into: into, HOURS: HOURS, plain: plainLine};
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
