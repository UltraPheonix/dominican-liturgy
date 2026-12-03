/* The search box understands requests and questions ("booklets for Sunday", "Vespers tonight", "when is Ash Wednesday",
   "is there a Credo on Sunday", "choir booklet Christmas midnight 1939") and puts an answer and the right page first.
   Everything runs here in the browser: words and dates are read by the lists below; every fact comes from the site's
   own engine (window.ProprOP: dayInfo, massesOf, rubricsOf; on the pages that load js/app.js), never from this file.
   OPAsk.parse(text, now, index) -> [[kind, title, sub, href, extra]]: kind 'Answer' or 'Do' (js/shell.js shows them first).
   tools/check/ask_test.js tests it in node. */
(function () {
  'use strict';
  var root = typeof self !== 'undefined' ? self : globalThis;

  // ---------------------------------------------------------------- words
  function norm(s) {
    return String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/æ/g, 'ae').replace(/œ/g, 'oe')
      .replace(/[’']/g, '').replace(/[^a-z0-9\s-]/g, ' ').replace(/\s+/g, ' ').trim();
  }
  // phrases first (longest), then single words: each gives a slot
  var PHRASES = [
    ['evening prayer', 'hour:Vespera'], ['night prayer', 'hour:Completorium'], ['morning prayer', 'hour:Laudes'],
    ['midday prayer', 'hour:Sexta'], ['night office', 'hour:Matutinum'], ['the office of readings', 'hour:Matutinum'],
    ['worship aid', 'what:book'], ['mass booklet', 'what:book'], ['priests missal', 'view:priest'], ['priest s missal', 'view:priest'],
    ['peoples booklet', 'view:cong'], ['priest missal', 'view:priest'], ['priests missal', 'view:priest'], ['choir book', 'view:choir'], ['holy week', 'what:hw'], ['high mass', 'ordo:sung'],
    ['solemn mass', 'ordo:solemn'], ['said mass', 'ordo:low'], ['low mass', 'ordo:low'], ['sung mass', 'ordo:sung'],
    ['missa cantata', 'ordo:sung'], ['conventual mass', 'ordo:conv'], ['mass for the dead', 'feast:requiem'],
    ['day after tomorrow', 'when:+2'], ['the day after tomorrow', 'when:+2'], ['right now', 'when:now'],
    ['this evening', 'when:tonight'], ['this morning', 'when:today'], ['next year', 'year:+1'], ['last year', 'year:-1'],
    ['what should i pray', 'q:pray'], ['what do i pray', 'q:pray'], ['which hour', 'q:pray'], ['what hour', 'q:pray']
  ];
  var WORDS = {
    // what
    booklet: 'what:book', booklets: 'what:book', leaflet: 'what:book', leaflets: 'what:book', program: 'what:book', programme: 'what:book',
    print: 'what:book', printable: 'what:book', pdf: 'what:book', libretto: 'what:book', booklt: 'what:book',
    mass: 'what:mass', masses: 'what:mass', propers: 'what:mass', proper: 'what:mass', missal: 'what:mass', liturgy: 'what:mass',
    office: 'what:office', breviary: 'what:office', hours: 'what:office', pray: 'what:office',
    matins: 'hour:Matutinum', vigils: 'hour:Matutinum', lauds: 'hour:Laudes', prime: 'hour:Prima', terce: 'hour:Tertia', tierce: 'hour:Tertia',
    sext: 'hour:Sexta', nones: 'hour:Nona', vespers: 'hour:Vespera', evensong: 'hour:Vespera', compline: 'hour:Completorium',
    procession: 'what:proc', processions: 'what:proc', rubrics: 'what:rub', rubric: 'what:rub', caeremoniale: 'what:rub', ceremonial: 'what:rub',
    // who it is for
    choir: 'view:choir', schola: 'view:choir', cantors: 'view:choir', priest: 'view:priest', celebrant: 'view:priest',
    people: 'view:cong', pews: 'view:cong', pew: 'view:cong', congregation: 'view:cong', faithful: 'view:cong', laity: 'view:cong',
    readings: 'view:read', lector: 'view:read', deacon: 'view:read', subdeacon: 'view:read',
    // the form
    low: 'ordo:low', said: 'ordo:low', read: 'ordo:low', sung: 'ordo:sung', cantata: 'ordo:sung', solemn: 'ordo:solemn', conventual: 'ordo:conv',
    // when
    today: 'when:today', tonight: 'when:tonight', now: 'when:now', tomorrow: 'when:+1', yesterday: 'when:-1',
    // the questions
    when: 'q:when', colour: 'q:colour', color: 'q:colour', colours: 'q:colour', vestments: 'q:colour',
    gloria: 'q:gloria', credo: 'q:credo', creed: 'q:credo', feast: 'q:what', saint: 'q:what',
    // the chant library (library.html), by usage
    chants: 'lib:', library: 'lib:', gregobase: 'lib:', scores: 'lib:', hymns: 'lib:Hymnus', antiphons: 'lib:Antiphona', introits: 'lib:Introitus',
    graduals: 'lib:Graduale (Responsorium)', alleluias: 'lib:Alleluia', tracts: 'lib:Tractus', sequences: 'lib:Sequentia', offertories: 'lib:Offertorium',
    communions: 'lib:Communio', responsories: 'lib:Responsorium', prefaces: 'lib:Praefatio', kyries: 'lib:Kyrie', litanies: 'lib:Litaniae',
    // the dead
    requiem: 'feast:requiem', dead: 'feast:requiem', funeral: 'feast:requiem'
  };
  // words with no meaning of their own here
  var FILLER = /^(a|an|the|for|of|on|in|at|to|me|my|i|we|us|our|is|it|its|are|be|do|does|did|can|could|would|you|please|show|open|find|get|give|build|make|create|need|want|set|some|any|what|whats|which|there|this|that|these|those|with|and|or|day|date|set|today s|todays|mass s|feast s|celebrate|celebrated|celebrating|kept|keep|say|sing|sung|use|go|see|how|where|up|by|from|next|coming|upcoming|following|after|week|weeks|days|in|on|the|patron|lord|our|dominican|rite|o|p)$/;
  var WD = ['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday'];
  var WD_SHORT = {sun: 0, mon: 1, tue: 2, tues: 2, wed: 3, thu: 4, thur: 4, thurs: 4, fri: 5, sat: 6};
  var MONTHS = ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'october', 'november', 'december'];
  var NUMW = {one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, a: 1};
  // known words for the typo check (never dates or numbers)
  var VOCAB = Object.keys(WORDS).concat(WD, MONTHS, ['christmas', 'easter', 'pentecost', 'epiphany', 'candlemas', 'ascension', 'advent', 'lent',
    'ash', 'wednesday', 'palm', 'corpus', 'christi', 'dominic', 'assumption', 'immaculate', 'conception', 'midnight', 'dawn', 'trinity']);
  function lev(a, b) {
    if (Math.abs(a.length - b.length) > 2) return 9;
    var d = [], i, j;
    for (i = 0; i <= a.length; i++) { d[i] = [i]; }
    for (j = 1; j <= b.length; j++) d[0][j] = j;
    for (i = 1; i <= a.length; i++) for (j = 1; j <= b.length; j++)
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1),
        i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1] ? d[i - 2][j - 2] + 1 : 99);
    return d[a.length][b.length];
  }
  var IXW = null;
  function ixWords(ix) {
    if (IXW || !ix) return IXW;
    IXW = {};
    ix.forEach(function (r) { (norm(r[1]) + ' ' + norm(r[2])).split(' ').forEach(function (w) { IXW[w] = 1; }); });
    return IXW;
  }
  function fix(w) {
    if (w.length < 5 || /\d/.test(w) || WORDS[w] || FILLER.test(w) || (IXW && IXW[w])) return w;
    var best = w, bd = w.length >= 8 ? 2 : 1;
    VOCAB.forEach(function (v) { var d = lev(w, v); if (d <= bd && d > 0 && v.length >= 4) { bd = d - 0.5; best = v; } });
    return best;
  }

  // ---------------------------------------------------------------- dates
  function day0(d) { return new Date(d.getFullYear(), d.getMonth(), d.getDate()); }
  function add(d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); }
  function iso(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function nice(d, withYear) {
    return WD[d.getDay()].replace(/^./, function (c) { return c.toUpperCase(); }) + ' ' + d.getDate() + ' ' +
      MONTHS[d.getMonth()].replace(/^./, function (c) { return c.toUpperCase(); }) + (withYear ? ' ' + d.getFullYear() : '');
  }
  function hourNow(now) {
    var h = now.getHours();
    return h < 5 ? 'Matutinum' : h < 8 ? 'Laudes' : h < 9 ? 'Prima' : h < 11 ? 'Tertia' : h < 14 ? 'Sexta' : h < 16 ? 'Nona' : h < 20 ? 'Vespera' : 'Completorium';
  }
  var HOUR_EN = {Matutinum: 'Matins', Laudes: 'Lauds', Prima: 'Prime', Tertia: 'Terce', Sexta: 'Sext', Nona: 'None', Vespera: 'Vespers', Completorium: 'Compline'};
  var VIEW_EN = {choir: 'the choir booklet', priest: 'the priest’s missal', cong: 'the people’s booklet', read: 'the readings'};
  var ORDO_EN = {low: 'Low Mass', sung: 'Sung Mass', solemn: 'Solemn Mass', conv: 'Conventual Mass'};

  // the words that name a day: returns {date, text, used: [token indexes]} or null
  function readWhen(t, now) {
    var today = day0(now), used = [], d = null, txt = '', i, m;
    var j = t.join(' ');
    // 2027-02-02
    if ((m = /\b(\d{4})-(\d\d)-(\d\d)\b/.exec(j))) { d = new Date(+m[1], +m[2] - 1, +m[3]); txt = m[0]; }
    // 3 dec / dec 3 / december 3rd / 3rd of december [2027]
    if (!d) {
      for (i = 0; i < t.length; i++) {
        var mo = monthOf(t[i]);
        if (mo < 0) continue;
        var dn = null, yr = null;
        if (i > 0 && /^\d{1,2}(st|nd|rd|th)?$/.test(t[i - 1])) { dn = parseInt(t[i - 1], 10); used.push(i - 1); }
        else if (i > 1 && t[i - 1] === 'of' && /^\d{1,2}(st|nd|rd|th)?$/.test(t[i - 2])) { dn = parseInt(t[i - 2], 10); used.push(i - 2, i - 1); }
        else if (i + 1 < t.length && /^\d{1,2}(st|nd|rd|th)?$/.test(t[i + 1])) { dn = parseInt(t[i + 1], 10); used.push(i + 1); }
        if (dn) {
          used.push(i);
          var yk = used.indexOf(i + 1) >= 0 ? i + 2 : i + 1;
          if (yk < t.length && /^\d{4}$/.test(t[yk]) && !/^(1939|1960)$/.test(t[yk])) { yr = +t[yk]; used.push(yk); }
          d = new Date(yr || today.getFullYear(), mo, dn);
          if (!yr && d < today) d = new Date(today.getFullYear() + 1, mo, dn);
          break;
        }
        used = [];
      }
    }
    if (d) return {date: d, used: used};
    // relative words
    for (i = 0; i < t.length; i++) {
      var w = t[i], slot = WORDS[w];
      if (slot === 'when:today' || slot === 'when:now' || slot === 'when:tonight') return {date: today, used: [i], part: slot.slice(5)};
      if (slot === 'when:+1') return {date: add(today, 1), used: [i]};
      if (slot === 'when:-1') return {date: add(today, -1), used: [i]};
      // in 3 days / in two weeks / 3 days from now
      if ((w === 'in' || i === 0) && i + 2 < t.length + 1) {
        var k = w === 'in' ? i + 1 : i, n = /^\d+$/.test(t[k]) ? +t[k] : NUMW[t[k]];
        if (n && /^(day|days|week|weeks)$/.test(t[k + 1] || '')) return {date: add(today, n * (/^week/.test(t[k + 1]) ? 7 : 1)), used: [i, k, k + 1]};
      }
      // (this|next|coming|on) sunday; the sunday after next
      var wd = WD.indexOf(w); if (wd < 0 && WD_SHORT[w] !== undefined && i > 0 && /^(next|this|on|coming)$/.test(t[i - 1])) wd = WD_SHORT[w];
      if (wd >= 0) {
        var diff = (wd - today.getDay() + 7) % 7, prev = t[i - 1], u = [i];
        if (prev === 'next') { if (diff === 0) diff = 7; u.push(i - 1); }
        else if (prev === 'this' || prev === 'coming' || prev === 'on') u.push(i - 1);
        if (t[i + 1] === 'after' && t[i + 2] === 'next') { diff += diff === 0 ? 14 : 7; u.push(i + 1, i + 2); }
        if (/^(evening|night)$/.test(t[i + 1] || '')) { u.push(i + 1); return {date: add(today, diff), used: u, part: 'tonight'}; }
        return {date: add(today, diff), used: u};
      }
      if (w === 'week' && /^(this|next)$/.test(t[i - 1] || '')) return {date: add(today, t[i - 1] === 'next' ? 7 : 0), used: [i - 1, i], week: true};
    }
    return null;
  }
  function monthOf(w) {
    if (!/^[a-z]{3,9}$/.test(w)) return -1;
    for (var k = 0; k < 12; k++) if (MONTHS[k] === w || (w.length >= 3 && MONTHS[k].indexOf(w) === 0 && (w.length >= 4 || w !== 'mar' || true))) return k;
    return -1;
  }

  // ---------------------------------------------------------------- the feast named in the words
  var FEASTS = [   // common English names the index may not carry, resolved through the index (by the Latin key)
    [/\bash wednesday\b/, '5aw', 'Ash Wednesday'], [/\bpalm sunday\b/, 'Quad6', 'Palm Sunday'], [/\bholy thursday|maundy thursday\b/, 'Quad6h', 'Maundy Thursday'],
    [/\bgood friday\b/, 'Quad6f', 'Good Friday'], [/\bholy saturday|easter vigil\b/, 'Quad6s', 'Holy Saturday'], [/\beaster( sunday)?\b/, 'Pasc0', 'Easter Sunday'],
    [/\bpentecost|whitsunday|whit sunday\b/, 'Pent0', 'Pentecost'], [/\btrinity( sunday)?\b/, 'Pent1', 'Trinity Sunday'],
    [/\bcorpus christi\b/, 'CorpusChristi', 'Corpus Christi'], [/\bsacred heart\b/, 'SCJ', 'the Sacred Heart'], [/\bascension\b/, 'Asc', 'the Ascension'],
    [/\bchrist the king|christ king\b/, 'ChristusRex', 'Christ the King'], [/\bchristmas (eve|vigil)\b/, 'Dec24', 'Christmas Eve'],
    [/\bchristmas( day)?( mass)? (at )?midnight|midnight mass\b/, 'Dec25_1', 'Christmas, the Mass at midnight'],
    [/\bchristmas( mass)? (at )?dawn\b/, 'Dec25_2', 'Christmas, the Mass at dawn'], [/\bchristmas\b/, 'Dec25_3', 'Christmas Day'],
    [/\bepiphany\b/, 'Epi', 'the Epiphany'], [/\bcandlemas|purification|presentation of the lord\b/, 'S0202', 'Candlemas'],
    [/\ball souls\b/, 'S1102', 'All Souls'], [/\ball saints\b/, 'S1101', 'All Saints'], [/\bst dominic|saint dominic|holy father dominic\b/, 'S0804', 'St Dominic'],
    [/\bimmaculate conception\b/, 'S1208', 'the Immaculate Conception'], [/\bassumption\b/, 'S0815', 'the Assumption'],
    [/\bst joseph|saint joseph\b/, 'S0319', 'St Joseph'], [/\bnew year|circumcision\b/, 'Jan1', 'the Circumcision (1 January)'],
    [/\b(first|1st) sunday of advent|advent sunday\b/, 'Adv1', 'the First Sunday of Advent'], [/\bseptuagesima\b/, '7a', 'Septuagesima'],
    [/\bsexagesima\b/, '6a', 'Sexagesima'], [/\bquinquagesima\b/, '5a', 'Quinquagesima'], [/\bgaudete\b/, 'Adv3', 'Gaudete Sunday'],
    [/\blaetare\b/, 'Quad4', 'Laetare Sunday'], [/\blow sunday|quasimodo|divine mercy\b/, 'Pasc1', 'Low Sunday']
  ];
  // the Mass in the search index whose title or alias holds every remaining word
  function feastFromIndex(words, ix) {
    if (!words.length || !ix) return null;
    var best = null, bs = 1e9;
    ix.forEach(function (r) {
      if (r[0] !== 'Mass') return;
      var t = norm(r[1]), s = norm(r[2]), all = t + ' ' + s;
      if (!words.every(function (w) { return new RegExp('\\b' + w).test(all); })) return;
      var sc = (words.every(function (w) { return new RegExp('\\b' + w).test(s); }) ? 0 : 5) + all.length / 40;
      if (sc < bs) { bs = sc; best = r; }
    });
    return best ? {key: best[3].split('#')[1], name: (best[2] || best[1]).split(' · ').pop()} : null;
  }

  // ---------------------------------------------------------------- the engine (js/app.js), when the page has it
  function P() { var p = root.ProprOP; return p && p.dayInfo ? p : null; }
  function info(d) { try { return P() ? P().dayInfo(d) : null; } catch (e) { return null; } }
  // the next day (from today, within 14 months) on which this Mass is said, by the reader's calendar
  var dateCache = {};
  function dateOf(key, from, yearShift) {
    var y0 = from.getFullYear() + (yearShift || 0), ck = key + '|' + iso(from) + '|' + (yearShift || 0);
    if (dateCache[ck] !== undefined) return dateCache[ck];
    var res = null, m = /^S(\d\d)(\d\d)/.exec(key);
    var start = yearShift ? new Date(y0, 0, 1) : day0(from);
    if (P()) {
      for (var i = 0; i < 430 && !res; i++) {
        var d = add(start, i);
        try {
          var r = P().massesOf(d);
          if (r.win === key || (r.alts || []).some(function (a) { return a.key === key; })) res = d;
        } catch (e) { break; }
      }
    }
    var FIX = {Dec24: [11, 24], Dec25_1: [11, 25], Dec25_2: [11, 25], Dec25_3: [11, 25], Jan1: [0, 1], Epi: [0, 6]}[key];
    if (!res && FIX) { res = new Date(y0, FIX[0], FIX[1]); if (!yearShift && res < day0(from)) res = new Date(y0 + 1, FIX[0], FIX[1]); }
    if (!res && m) { res = new Date(y0, +m[1] - 1, +m[2]); if (!yearShift && res < day0(from)) res = new Date(y0 + 1, +m[1] - 1, +m[2]); }
    dateCache[ck] = res;
    return res;
  }

  // ---------------------------------------------------------------- links the pages already read
  function massHref(key, d, o) {
    return 'index.html#' + (key || '') + (d ? '&d=' + iso(d) : '') + (o.ordo ? '&ordo=' + o.ordo : '') + (o.cal ? '&cal=' + o.cal : '');
  }
  function bookHref(key, d, o) {
    return 'booklet.html#' + (key || '') + (d ? '&d=' + iso(d) : '') + '&ordo=' + (o.ordo || 'sung') + (o.view ? '&view=' + o.view : '') + (o.cal ? '&cal=' + o.cal : '');
  }
  function officeHref(hour, d) { return 'office.html#' + hour + (d ? '&d=' + iso(d) : ''); }
  var HW = /^Quad6[mtwhfs]?$/;

  // ---------------------------------------------------------------- the reading of a request
  function parse(text, now, ix) {
    now = now || new Date();
    var n = norm(text);
    if (!n || n.length < 3) return [];
    var o = {}, qs = {}, feast = null, fname = '';
    ixWords(ix);
    if (/\bmass\b/.test(n)) o.what = 'mass';
    // phrases
    var nn = ' ' + n + ' ';
    PHRASES.forEach(function (p) {
      var re = new RegExp(' ' + p[0] + ' ');
      if (re.test(nn)) { nn = nn.replace(re, ' '); set(p[1]); }
    });
    // the feast by its common name
    FEASTS.forEach(function (f) { if (!feast && f[0].test(nn)) { feast = f[1]; fname = f[2]; nn = nn.replace(f[0], ' '); } });
    if (/^\s*(st|saint|s)\s/.test(nn) === false && /\bst\b|\bsaint\b/.test(nn)) nn = nn.replace(/\bsaint\b/g, 'st');
    var t = nn.trim().split(/\s+/).filter(Boolean);
    // a typo is fixed only where the other words are all understood ("vespres tonight", not "lauda sion")
    var known = function (w) { return !!WORDS[w] || FILLER.test(w) || /^\d/.test(w) || WD.indexOf(w) >= 0 || monthOf(w) >= 0 || WD_SHORT[w] !== undefined || NUMW[w]; };
    t = t.map(function (w, i) { var f = fix(w); return f !== w && t.every(function (x, j) { return j === i || known(x); }) ? f : w; });
    // dates
    var wh = readWhen(t, now);
    if (wh) { o.date = wh.date; if (wh.part) o.part = wh.part; if (wh.week) o.week = true; t = t.filter(function (x, i) { return wh.used.indexOf(i) < 0; }); }
    // years
    t = t.filter(function (w) {
      if (/^(1939|1960)$/.test(w)) { o.cal = w; return false; }
      if (/^\d{4}$/.test(w)) { o.year = +w; return false; }
      return true;
    });
    // single words
    var rest = [];
    t.forEach(function (w) { var s = WORDS[w]; if (s) set(s); else if (!FILLER.test(w) && !/^\d+$/.test(w)) rest.push(w); });
    function set(s) {
      var kv = s.split(':');
      if (kv[0] === 'q') qs[kv[1]] = true;
      else if (kv[0] === 'when') o.when = kv[1];
      else if (kv[0] === 'year') o.yshift = +kv[1];
      else if (kv[0] === 'lib') { o.lib = true; o.libType = kv[1] || o.libType || ''; }
      else if (kv[0] === 'feast') { if (!feast) { feast = 'C114s'; fname = 'a Mass for the dead'; } o.requiem = true; }
      else o[kv[0]] = kv[1];
    }
    // the chant library: "hymns", "chant library", "antiphons in mode 7"
    if (o.lib) {
      var mo = /\bmode ([1-8])\b/.exec(n);
      var LIBEN = {'Hymnus': 'hymns', 'Antiphona': 'antiphons', 'Introitus': 'Introits', 'Graduale (Responsorium)': 'Graduals', 'Alleluia': 'Alleluias', 'Tractus': 'Tracts',
        'Sequentia': 'Sequences', 'Offertorium': 'Offertories', 'Communio': 'Communions', 'Responsorium': 'responsories', 'Praefatio': 'Prefaces', 'Kyrie': 'Kyries', 'Litaniae': 'litanies'};
      return [['Do', o.libType ? 'The ' + (LIBEN[o.libType] || o.libType) + ' in the chant library' : 'The chant library',
        'every chant on the site, organized as GregoBase is' + (mo ? ' · mode ' + mo[1] : ''), 'library.html' + (o.libType || mo ? '#' : '') + [o.libType ? 'type=' + encodeURIComponent(o.libType) : '', mo ? 'mode=' + ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'][+mo[1]] : ''].filter(Boolean).join('&')]];
    }
    // "none" is an hour only beside words of the Office
    if (!o.hour && /\bnone\b/.test(n) && (o.what === 'office' || /\b(pray|hour|office)\b/.test(n))) o.hour = 'Nona';
    if (o.hour) o.what = o.what === 'book' ? 'book' : 'office';
    if (o.view && (!o.what || o.what === 'mass')) o.what = 'book';
    // the rest of the words may name a feast or a saint (the index)
    var fx = null;
    if (!feast && rest.length && ix) fx = feastFromIndex(rest, ix);
    if (fx) { feast = fx.key; fname = fx.name; rest = []; }
    // nothing understood beyond a feast: let the ordinary search answer
    var understood = o.what || o.hour || o.date || o.view || o.ordo || qs.when || qs.colour || qs.gloria || qs.credo || qs.what || qs.pray || o.when;
    if (!understood && !feast) return [];
    if (!understood && feast && !o.cal) return [];          // a bare name: the index already lists it
    if (rest.length > 2 && !feast) return [];                 // too many unknown words: no guess
    var today = day0(now), out = [], d = o.date || null;
    if (o.week && !feast && !o.what && !o.hour) return [['Do', 'The week', 'the seven days on the Today page', 'today.html']];
    if (feast && !o.date) d = dateOf(feast, now, o.yshift || (o.year ? o.year - now.getFullYear() : 0));
    if (!d && (o.when === 'now' || o.when === 'tonight' || qs.pray)) d = today;
    var withYear = d && d.getFullYear() !== today.getFullYear();
    var I = d ? info(d) : null, key = feast || '';
    // the Mass of that day by the calendar (the feast's own key when one was named)
    var title = feast ? fname : (I && !I.lack ? (I.en || I.la) : '');
    var dtxt = d ? nice(d, withYear) : '';
    function opts() { return {ordo: o.ordo, view: o.view, cal: o.cal}; }

    // ---- questions: answers from the engine; a page without it (the Office, the Library) hands the question to Today
    var askQ = (qs.when && feast) || ((qs.what || qs.colour || qs.gloria || qs.credo) && (o.date || o.when || feast));
    if (askQ && !P()) {
      out.push(['Answer', cap(String(text).trim().replace(/\?*$/, '?')), 'tap for the answer from the calendar (on the Today page)', 'today.html?ask=' + encodeURIComponent(String(text).trim())]);
      askQ = false; qs = {pray: qs.pray};
    }
    if (qs.when && feast) {
      out.push(['Answer', d ? cap(fname) + ' is on ' + dtxt + (d.getFullYear() !== today.getFullYear() || o.yshift || o.year ? '' : '') : 'I could not find ' + fname + ' in the coming year',
        d && o.cal ? 'by the ' + o.cal + ' calendar' : 'by your calendar', massHref(key, d, opts())]);
    }
    if ((qs.what || qs.colour || qs.gloria || qs.credo) && d && I) {
      var k2 = key || I.key, bits = [];
      if (qs.what || (!qs.colour && !qs.gloria && !qs.credo)) bits.push((I.en || I.la) + (I.rank ? ', ' + I.rank : ''));
      if (qs.colour) bits.push(cap((I.color || '—') + ' vestments'));
      var R = null; try { R = P().rubricsOf(k2, d); } catch (e) {}
      if (qs.gloria && R) bits.push(R.gloria ? 'Gloria: yes' : 'Gloria: no');
      if (qs.credo && R) bits.push(R.credo ? 'Credo: yes' : 'Credo: no');
      out.push(['Answer', bits.join(' · '), dtxt + (qs.colour && I.colorLa ? ' · ' + I.colorLa : '') + ' · open the Mass', massHref(k2 === I.key ? '' : k2, d, opts())]);
    }
    if (qs.pray && !o.hour) {
      var h = hourNow(now);
      out.push(['Answer', 'Now: ' + HOUR_EN[h] + (I && !I.lack ? ' of ' + (I.en || I.la) : ''), 'by the clock of this device · open the Office', officeHref(h, today)]);
    }

    // ---- actions
    var hw = HW.test(key || (I && I.key) || '');
    if (o.what === 'book') {
      var vt = o.view ? VIEW_EN[o.view] : 'the booklets';
      out.push(['Do', cap(vt) + (d ? ' for ' + dtxt : '') + (title ? ', ' + title : ''),
        [ORDO_EN[o.ordo || 'sung'], o.view ? 'opens ' + VIEW_EN[o.view] : 'choir, priest, people, readings', o.cal ? o.cal + ' calendar' : ''].filter(Boolean).join(' · '),
        bookHref(key, d, opts())]);
      if (!o.view) ['choir', 'priest', 'cong'].forEach(function (v) { out.push(['Do', cap(VIEW_EN[v]) + (d ? ', ' + dtxt : ''), ORDO_EN[o.ordo || 'sung'], bookHref(key, d, {ordo: o.ordo, view: v, cal: o.cal})]); });
    } else if (o.what === 'office' || o.hour) {
      var hr = o.hour || (o.part === 'tonight' ? (now.getHours() >= 20 ? 'Completorium' : 'Vespera') : (o.when === 'now' || !d || +d === +today ? hourNow(now) : 'Vespera'));
      if (!(qs.pray && !o.hour)) out.push(['Do', HOUR_EN[hr] + (d ? ', ' + dtxt : '') + (I && !I.lack && !feast ? ' · ' + (I.en || I.la) : (title ? ' · ' + title : '')), 'the Office', officeHref(hr, d || today)]);
      if (!o.hour && !(qs.pray)) ['Laudes', 'Vespera', 'Completorium'].filter(function (x) { return x !== hr; }).forEach(function (x) { out.push(['Do', HOUR_EN[x] + (d ? ', ' + dtxt : ''), 'the Office', officeHref(x, d || today)]); });
    } else if (o.what === 'hw' || (hw && !o.what)) {
      out.push(['Do', 'Holy Week' + (title ? ': ' + title : ''), 'the ceremonies and chants of the day', 'holyweek.html#' + (hw ? (key || I.key) : 'Quad6')]);
      if (o.what !== 'hw' && d) out.push(['Do', 'The Mass' + (d ? ' of ' + dtxt : ''), title || '', massHref(key, d, opts())]);
    } else if (o.what === 'proc') {
      out.push(['Do', 'The processions', 'Processionarium O.P.: every procession with its chants', 'processions.html']);
    } else if (o.what === 'rub') {
      return out;                                           // the ordinary search lists the rubrics by their words
    } else if (d || feast || o.what === 'mass' || o.ordo || o.cal) {
      if (!(qs.what || qs.colour || qs.gloria || qs.credo || qs.when) || out.length === 0) {
        out.push(['Do', 'The Mass' + (d ? ' of ' + dtxt : '') + (title ? ', ' + title : ''),
          [o.ordo ? ORDO_EN[o.ordo] : '', o.cal ? o.cal + ' calendar' : ''].filter(Boolean).join(' · ') || 'the propers and the Order of Mass', massHref(key, d, opts())]);
      }
      if (hw) out.push(['Do', 'Holy Week: ' + (title || 'the day'), 'the ceremonies and chants of the day', 'holyweek.html#' + (key || I.key)]);
      if (d && !o.what && !qs.when) out.push(['Do', 'Booklets' + (d ? ' for ' + dtxt : ''), 'choir, priest, people, readings', bookHref(key, d, opts())]);
    }
    if (o.week && !out.length) out.push(['Do', 'This week', 'the week on the Today page', 'today.html']);
    return out.slice(0, 5);
  }
  function cap(s) { return String(s).replace(/^./, function (c) { return c.toUpperCase(); }); }

  root.OPAsk = {parse: parse, _: {norm: norm, readWhen: readWhen, fix: fix, iso: iso}};
})();
