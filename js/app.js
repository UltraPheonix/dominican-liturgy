/* Propria Missae juxta ritum Ordinis Praedicatorum
 * A Dominican version of the Propers tool of bbloomf/jgabc (public domain), rendering the chants of
 * the Graduale O.P. (1950) with exsurge.  Data: data/masses.js (see /build).
 */
(function () {
  'use strict';
  var D = window.DOMINICAN;
  // Ordinarium X (Grad. O.P. pp. 152*-158*): its Gloria, Sanctus and Agnus are the Vatican Mass VIII melodies
  (function () {
    var add = [['opX-gloria', 'Gloria X', '153*'], ['opX-sanctus', 'Sanctus X', '157*'], ['opX-agnus', 'Agnus X', '158*']];
    if (!D || !D.kyriale) return;
    add.forEach(function (a) { if (!D.chants[a[0]]) { D.chants[a[0]] = {p: 'ky', i: a[1], pg: a[2]}; var at = D.kyriale.indexOf(8039); D.kyriale.splice(at < 0 ? D.kyriale.length : at, 0, a[0]); } });
  })();
  // The Kyriale read from the Graduale O.P. 1928 (pp. 117*-160*), replacing the GregoBase 1950 copies of the same name
  // (Joseph, 2 Dec 2026: "Do whatever the missal says, transcribe everything"). The list is written by
  // tools/g28/kyriale/wire.py from the transcribers' manifests: [file, name, page, names it replaces].
  (function () {
    var KY28 = [
      // KY28-BEGIN
      ["op-g28-ky-I-kyrie", "Kyrie I", "117*", []],
      ["op-g28-ky-I-gloria", "Gloria I", "117*-119*", []],
      ["op-g28-ky-I-sanctus", "Sanctus I", "121*-122*", []],
      ["op-g28-ky-I-agnus", "Agnus I", "122*", []],
      ["op-g28-ky-I-ite", "Ite I", "122*", []],
      ["op-g28-ky-II-kyrie", "Kyrie II", "123*", []],
      ["op-g28-ky-II-gloria", "Gloria II", "123*-125*", []],
      ["op-g28-ky-II-sanctus", "Sanctus II", "125*", []],
      ["op-g28-ky-II-agnus", "Agnus II", "125*-126*", []],
      ["op-g28-ky-II-ite", "Ite II", "126*", []],
      ["op-g28-ky-II-benedicamus", "Benedicamus II", "126*", []],
      ["op-g28-ky-III-kyrie", "Kyrie III", "126*", []],
      ["op-g28-ky-III-gloria", "Gloria III", "127*-128*", []],
      ["op-g28-ky-III-sanctus", "Sanctus III", "128*", []],
      ["op-g28-ky-III-agnus", "Agnus III", "129*", []],
      ["op-g28-ky-III-ite", "Ite III", "129*", []],
      ["op-g28-ky-III-benedicamus", "Benedicamus III", "129*", []],
      ["op-g28-ky-IV-kyrie", "Kyrie IV", "129*-130*", []],
      ["op-g28-ky-IV-ite", "Ite IV", "130*", []],
      ["op-g28-ky-V-kyrie", "Kyrie V", "130*-131*", []],
      ["op-g28-ky-V-gloria", "Gloria V", "131*-132*", []],
      ["op-g28-ky-V-sanctus", "Sanctus V", "133*", []],
      ["op-g28-ky-V-agnus", "Agnus V", "133*-134*", []],
      ["op-g28-ky-V-ite", "Ite V", "134*", []],
      ["op-g28-ky-VI-kyrie", "Kyrie VI", "134*", []],
      ["op-g28-ky-VI-gloria", "Gloria VI", "134*-136*", []],
      ["op-g28-ky-VI-ite", "Ite VI", "136*", []],
      ["op-g28-ky-VIII-kyrie", "Kyrie VIII", "136*", ["Kyrie VIII - Profestis diebus"]],
      ["op-g28-ky-VIII-sanctus", "Sanctus VIII", "136*-137*", []],
      ["op-g28-ky-VIII-agnus", "Agnus VIII", "137*", []],
      ["op-g28-ky-VIII-benedicamus", "Benedicamus VIII", "137*", []],
      ["op-g28-resp-orationes-1", "Ad Orationes I", "137*", ["Ad Orationes I"]],
      ["op-g28-resp-orationes-2", "Ad Orationes II", "137*", ["Ad Orationes II"]],
      ["op-g28-resp-in-fine", "In fine (R. Amen)", "137*", []],
      ["op-g28-resp-evangelium", "Ad Evangelium", "138*", ["Ad Evangelium"]],
      ["op-g28-resp-praefatio-solemnis", "Ad Praefationem in tono solemni", "138*", ["Ad Praefationem in tono solemni"]],
      ["op-g28-resp-praefatio-ferialis", "Ad Praefationem in tono feriali", "138*-139*", ["Ad Praefationem in tono feriali"]],
      ["op-g28-resp-pater-noster", "Ad Pater noster", "139*", ["Ad Pater noster"]],
      ["op-g28-resp-pax-domini", "Ad Pax Domini", "139*", ["Ad Pax Domini"]],
      ["op-g28-ky-IX-kyrie", "Kyrie IX", "140*", []],
      ["op-g28-ky-IX-gloria", "Gloria IX", "140*-142*", []],
      ["op-g28-ky-IX-gloria-vel", "Gloria (vel) IX", "140*", []],
      ["op-g28-ky-IX-sanctus", "Sanctus IX", "142*", []],
      ["op-g28-ky-IX-agnus", "Agnus IX", "142*-143*", []],
      ["op-g28-ky-IX-ite", "Ite IX", "143*", []],
      ["op-g28-ky-X-kyrie", "Kyrie X", "143*-144*", []],
      ["op-g28-ky-X-gloria", "Gloria X", "144*-145*", []],
      ["op-g28-ky-X-sanctus", "Sanctus X", "148*-149*", []],
      ["op-g28-ky-X-agnus", "Agnus X", "149*", []],
      ["op-g28-ky-X-ite", "Ite X", "149*", []],
      ["op-g28-ky-XI-gloria", "Gloria XI", "150*-151*", []],
      ["op-g28-ky-XI-gloria-vel", "Gloria (vel) XI", "150*", []],
      ["op-g28-ky-XI-sanctus", "Sanctus XI", "151*-152*", []],
      ["op-g28-ky-XI-agnus", "Agnus XI", "152*", []],
      ["op-g28-ky-XII-kyrie", "Kyrie XII", "152*-153*", []],
      ["op-g28-ky-XIII-kyrie", "Kyrie XIII", "153*", []],
      ["op-g28-ky-XIII-gloria", "Gloria XIII", "153*-155*", []],
      ["op-g28-ky-XIII-gloria-vel", "Gloria (vel) XIII", "153*", []],
      ["op-g28-ky-XIII-sanctus", "Sanctus XIII", "155*", []],
      ["op-g28-ky-XIII-agnus", "Agnus XIII", "155*-156*", []],
      ["op-g28-ky-XIV-sanctus", "Sanctus XIV", "156*", []],
      ["op-g28-ky-XIV-agnus", "Agnus XIV", "156*-157*", []],
      ["op-g28-credo-I", "Credo I", "119*-121*", []],
      ["op-g28-credo-III", "Credo III", "157*-160*", []],
      ["op-g28-credo-II", "Credo II", "145*-148*", []],
      // KY28-END
    ];
    if (!D || !D.kyriale) return;
    var last = -1;
    KY28.forEach(function (a) {
      var file = a[0], name = a[1], olds = [name].concat(a[3] || []);
      D.chants[file] = {p: 'ky', i: name, pg: a[2] + ' (1928)'};
      var at = -1;
      D.kyriale.forEach(function (id, n) { if (id !== file && D.chants[id] && olds.indexOf(D.chants[id].i) >= 0) { if (at < 0) at = n; } });
      // drop every old copy, then put the 1928 chant where the first one stood (or after the last 1928 chant placed)
      D.kyriale = D.kyriale.filter(function (id) { return id === file || !(D.chants[id] && olds.indexOf(D.chants[id].i) >= 0); });
      if (D.kyriale.indexOf(file) >= 0) return;
      if (at < 0 || at > D.kyriale.length) at = Math.min(last + 1, D.kyriale.length);
      D.kyriale.splice(at, 0, file); last = at;
    });
  })();
  // Masses made from others: the last Sunday after the Octave of Trinity, and the resumed Sundays after the Epiphany
  (function () {
    var M = D.masses, ROM = ['', 'I', 'II', 'III', 'IV', 'V', 'VI'], O = window.ORATIONS || {};
    if (M.Pent23 && !M.Pent24) {
      M.Pent24 = Object.assign({}, M.Pent23, {title: 'Dominica ultima post Octavam Trinitatis', en: 'Last Sunday after the Octave of Trinity',
        readings: [{type: 'Epistle', ref: 'Ad Colossenses 1: 9-14'}, {type: 'Gospel', ref: 'Matthæus 24: 15-35'}]});
    }
    if (M.Pent2) { M.Pent2.title = 'Dominica infra Octavam Corporis Christi'; M.Pent2.en = 'Sunday within the Octave of Corpus Christi'; }
    if (M.Pent3) { M.Pent3.title = 'Dominica I post Octavam Trinitatis'; M.Pent3.en = '1st Sunday after the Octave of Trinity'; }
    [3, 4, 5, 6].forEach(function (n) {
      var e = M['Epi' + n];
      if (!e || !M.Pent23) return;
      M['Epi' + n + 'r'] = Object.assign({}, M.Pent23, {title: 'Dominica ' + ROM[n - 1] + ' quæ superfuit post Octavam Epiphaniæ',
        en: ['', '1st', '2nd', '3rd', '4th', '5th'][n - 1] + ' Sunday after the Octave of the Epiphany (resumed)', readings: e.readings});
      if (O['Epi' + n]) O['Epi' + n + 'r'] = O['Epi' + n];
    });
    if (!O.Pent24 && O.Pent23) O.Pent24 = O.Pent23;
    // list the Masses made here in the Proper of Time too, after the 23rd Sunday, so the Mass list (Options) can show them
    var tp = (D.sections || []).filter(function (s) { return s.id === 'tempore'; })[0];
    if (tp) {
      var add = ['Epi3r', 'Epi4r', 'Epi5r', 'Epi6r', 'Pent24'].filter(function (k) { return M[k] && tp.items.indexOf(k) < 0; });
      var at = tp.items.indexOf('Pent23');
      if (add.length) Array.prototype.splice.apply(tp.items, [at < 0 ? tp.items.length : at + 1, 0].concat(add));
    }
  })();
  var PARTS = ['pr', 'in', 'gr', 'al', 'tr', 'se', 'ad', 'of', 'co', 'an'];
  var PART_NAME = {in: 'Officium', gr: 'Responsorium', al: 'Alleluia', tr: 'Tractus', se: 'Sequentia', of: 'Offertorium', co: 'Communio', an: 'Ad Vesperas', pr: 'Ante Missam', ad: 'Ad adorationem Crucis'};
  var PART_EN = {in: 'Office', gr: 'Responsory', al: 'Alleluia', tr: 'Tract', se: 'Sequence', of: 'Offertory', co: 'Communion', an: 'Vespers', pr: 'Before Mass', ad: 'Adoration of the Cross'};
  var PART_ABBR = {in: 'Off.', gr: 'Resp.', al: 'Allel.', tr: 'Tract.', se: 'Seq.', of: 'Offert.', co: 'Comm.'};
  var ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'];
  var CONF = {
    introit: null,
    graduale: null,
    proper: {cls: 'ok', text: 'Proper'},
    manual: {cls: 'info', text: 'Dominican Mass'},
    shared: {cls: 'info', text: 'Chants re-used'},
    common: {cls: 'info', text: 'From the Common'},
    dm: {cls: 'ok', text: 'St. Dominic Missal'},
    missal: {cls: 'ok', text: 'Missale O.P.'},
    guess: {cls: 'warn', text: 'Common: check Ordo'}
  };
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var el = function (tag, attrs, kids) {
    var e = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      if (k === 'text') e.textContent = attrs[k];
      else if (k === 'html') e.innerHTML = attrs[k];
      else if (k.slice(0, 2) === 'on') e.addEventListener(k.slice(2), attrs[k]);
      else if (attrs[k] !== null && attrs[k] !== undefined && attrs[k] !== false) e.setAttribute(k, attrs[k]);
    });
    (kids || []).forEach(function (c) { if (c) e.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return e;
  };
  var SMALL = /^(et|in|de|a|ab|ad|ac|cum|e|ex|post|pro|sub|super|ante|per|of|the|and|to)$/i;
  var clean = function (s) {
    s = String(s || '').replace(/<[^>]+>/g, '');
    var letters = s.replace(/[^A-Za-zÀ-ÿÆæŒœ]/g, '');
    if (letters.length > 6 && letters.replace(/[^A-ZÀ-ÞÆŒ]/g, '').length / letters.length > 0.7) {
      s = s.toLowerCase().replace(/[a-zà-ÿæœ]+/g, function (w, i) {
        if (i > 0 && SMALL.test(w)) return w;
        return w.charAt(0).toUpperCase() + w.slice(1);
      }).replace(/\b(o\.p|b\.m\.v|s\.p\.n|ss|s|b|bb|n|d|c|e|v|m|mm|p)\./gi, function (x) { return x.toUpperCase(); });
    }
    return s;
  };

  // ---------------------------------------------------------------- state & URL
  // #<massKey>[&in=id,id&gr=id...]  (only parts the user changed are stored)
  var state = {key: null, parts: null, edited: {}, date: null, season: 'auto', ord: '', credo: '', asp: '', ordo: '', hwr: '1939', edit: false, comm: '', prel: '', sac: '', serv: '', rub: '', o2: '', o3: '', kyp: {}};

  var HWP = document.body && document.body.getAttribute('data-page') === 'hw';
  var BOOKP = document.body && document.body.getAttribute('data-page') === 'book';

  // ---------------------------------------------------------------- data loaded only when a day needs it (speed, 3 Dec 2026)
  // The readings of the 1933 Missal come in shards (data/r33/*.js, tools/speed/shard_readings.py); the Holy Week texts and
  // the rite of the ashes only for their days. A page that loads a whole file (the Holy Week page) is left as it is.
  var LOADED = {}, LOADING = {};
  function loadScript(src) {
    if (LOADED[src]) return Promise.resolve();
    if (!LOADING[src]) LOADING[src] = new Promise(function (ok) {
      var s = document.createElement('script'); s.src = src; if (/holyweek/.test(src)) s.async = false;   // (one after the other)
      s.onload = s.onerror = function () { LOADED[src] = 1; ok(); };
      document.head.appendChild(s);
    });
    return LOADING[src];
  }
  function r33Shard(k) {
    var m = /^S(\d\d)/.exec(k);
    if (m) return 's' + m[1];
    if (/^C/.test(k)) return 'c';
    if (/^(Adv|Nat|Dec|Jan|Epi)/.test(k)) return 'adv';
    if (/^(7a|6a|5a|Quad[1-5]|Quadp)/.test(k)) return 'lent';
    if (/^Quad6/.test(k)) return 'hw';
    if (/^(Pasc|Asc|Litaniis)/.test(k)) return 'pasc';
    if (/^(Pent|Emb|CorpusChristi|SCJ|ChristusRex|Dedicatio)/.test(k)) return 'pent';
    return 'x';
  }
  var R33SPLIT = !window.READINGS33 && typeof Proxy === 'function';
  if (R33SPLIT) {
    // a reading asked for before its shard is here starts the shard, and the page is drawn again when it comes
    window.READINGS33 = new Proxy({}, {get: function (t, k) {
      if (typeof k === 'string' && !(k in t) && !LOADED['data/r33/' + r33Shard(k) + '.js']) loadScript('data/r33/' + r33Shard(k) + '.js').then(dataCame);
      return t[k];
    }});
  }
  var dataTimer = null;
  function dataCame() {
    clearTimeout(dataTimer);
    dataTimer = setTimeout(function () {
      if (!BOOKP && document.getElementById('mass') && state.key) { var y = window.scrollY; drawMass(); window.scrollTo(0, y); }
      if (window.OPBuilder && OPBuilder.refresh) try { OPBuilder.refresh(true); } catch (e) {}
    }, 30);
  }
  // the files a day needs that are not here yet
  function needFor(key, d) {
    var out = [];
    if (R33SPLIT) {
      var ks = [key];
      try { var r = massesOf(d || state.date); ks.push(r.win); (r.alts || []).forEach(function (a) { ks.push(a.key); }); } catch (e) {}
      if (d || state.date) { var dd = d || state.date; ks.push('S' + String(dd.getMonth() + 1).padStart(2, '0')); }
      ks.forEach(function (k) { if (k) { var f = 'data/r33/' + r33Shard(k) + '.js'; if (!LOADED[f] && out.indexOf(f) < 0) out.push(f); } });
    }
    if (key === '5aw' && !window.ASHES) out.push('data/ashes.js');
    if (/^Quad6/.test(key || '') && (!window.HW_TEXT || !window.HOLYWEEK) && (BOOKP || HWP)) { out.push('data/holyweek.js', 'data/holyweek_text.js'); if (BOOKP) out.push('data/holyweek_ten.js'); }
    return out.filter(function (f) { return !LOADED[f]; });
  }
  function ensureData(key, d) { var n = needFor(key, d); return n.length ? Promise.all(n.map(loadScript)) : Promise.resolve(); }
  function readHash() {
    var h = decodeURIComponent(location.hash.slice(1));
    if (!h) return null;
    var bits = h.split('&'), out = {key: bits.shift(), over: {}, opts: {}};
    bits.forEach(function (b) {
      var kv = b.split('=');
      if (PARTS.indexOf(kv[0]) >= 0) out.over[kv[0]] = kv[1] ? kv[1].split(',').map(function (x) { return /^\d+$/.test(x) ? Number(x) : x; }) : [];
      else if (['d', 'season', 'ord', 'credo', 'asp', 'ordo', 'hw', 'conv', 'comm', 'prel', 'sac', 'serv', 'rub', 'o2', 'o3', 'vot', 'short', 'cal', 'prov', 'pr', 'dioc', 'conv', 'kyp', 'fr', 'v'].indexOf(kv[0]) >= 0) out.opts[kv[0]] = kv[1] || '';
    });
    return out;
  }
  function writeHash() {
    if (!state.key || !state.parts) return;
    var bits = [state.key], def = massParts(state.key);
    PARTS.forEach(function (p) {
      var a = (def[p] || []).map(function (c) { return c.id; }).join(',');
      var b = (state.parts[p] || []).map(function (c) { return c.id; }).join(',');
      if (a !== b) bits.push(p + '=' + b);
    });
    if (state.date) bits.push('d=' + iso(state.date));
    else if (state.seasonDate) bits.push('d=' + iso(state.seasonDate));   // a Mass not said on the date given keeps it for its season
    if (state.season !== 'auto') bits.push('season=' + state.season);
    if (state.ord) bits.push('ord=' + state.ord);
    if (kypStr()) bits.push('kyp=' + kypStr());
    if (state.credo) bits.push('credo=' + state.credo);
    if (state.asp) bits.push('asp=' + state.asp);
    if (state.ordo) bits.push('ordo=' + state.ordo);
    if (state.comm) bits.push('comm=' + state.comm);
    if (state.prel) bits.push('prel=' + state.prel);
    if (state.sac) bits.push('sac=' + state.sac);
    if (state.serv) bits.push('serv=' + state.serv);
    if (state.rub) bits.push('rub=' + state.rub);
    if (state.fr === '1') bits.push('fr=1');   // "For friars"
    if (state.o2) bits.push('o2=' + state.o2);
    if (state.o3) bits.push('o3=' + state.o3);
    if (state.vot && vpaOf(state.key)) bits.push('vot=' + state.vot);
    if (state.short === '1' && EMBSAT.test(state.key)) bits.push('short=1');
    if (HWP || state.hwr !== '1939') bits.push('hw=' + state.hwr);
    if (HWP && state.view) bits.push('v=' + state.view);
    history.replaceState(null, '', '#' + bits.concat(calBits()).join('&'));
  }
  // the calendar and the place in the address (also showLacking): cal=1939 when not the default; the place, in both calendars
  // (Joseph, 2 Dec. 2026: both calendars, same features); the Ordo's switches, 1960 only
  function calBits() {
    var bits = [];
    if (CAL.mode !== '1960') bits.push('cal=1939');
    if (CAL.prov) bits.push('prov=' + CAL.prov); if (/^US-/.test(CAL.prov) && CAL.dioc) bits.push('dioc=' + encodeURIComponent(CAL.dioc)); if (/^US-/.test(CAL.prov) && CAL.dioc && CAL.conv) bits.push('conv=' + encodeURIComponent(CAL.conv));
    if (CAL.mode === '1960' && practStr()) bits.push('pr=' + practStr());
    return bits;
  }

  // ---------------------------------------------------------------- chant files
  var gabcCache = {};
  // no jumping while a chant comes (11 Dec 2026, Joseph: "without being jumpy"): the height each chant had when it was last
  // drawn, at about this width, is kept on the phone, and its box holds that height from the moment it is made, before its
  // file is even read (the first time a chant is ever shown, the estimate in renderInto, as before)
  var CHH = (function () { try { return JSON.parse(localStorage.getItem('chH') || '{}'); } catch (e) { return {}; } })(), chhT = 0;
  // the chant is measured with the font its words stand in: the first score waits for it (speed, 25 Dec 2026: the whole page waited for it, and
  // with no chant on the page it was fetched for nothing)
  var CF = null;
  function chantFonts() {
    return CF || (CF = Promise.all(['16px "Crimson Text"', 'italic 16px "Crimson Text"', 'bold 16px "Crimson Text"', '16px Versiculum'].map(function (f) { return document.fonts ? document.fonts.load(f) : null; })).catch(function () {}));
  }
  function noteK() { return !BOOKP && window.OPPref ? OPPref.notes() : 1; }   // (the size of the notes chosen in Settings)
  function chhKey(id, w) { var k = noteK(); return id + (k !== 1 ? '*' + k : '') + (window.exsurge && exsurge.opReady ? '~' : '') + '@' + Math.round((w || window.innerWidth) / 40); }
  // the width of the Mass's column, measured once for a whole drawing (24 Dec 2026): asked again for every chant while the page was
  // being built, it made the browser lay the page out again each time (two fifths of the time of a new day on a phone)
  var MW = 0;
  function massW() {
    if (!MW) { MW = (document.getElementById('mass') || {}).clientWidth || 0; setTimeout(function () { MW = 0; }, 0); }
    return MW;
  }
  function boxW(box) { return (box.isConnected ? box.clientWidth : 0) || massW(); }
  function chHold(box, id) {
    box.setAttribute('data-chid', id);
    var w = boxW(box) || Math.min(760, window.innerWidth - 32), h = CHH[chhKey(id, w)];
    if (h && !box.querySelector('svg')) box.style.minHeight = h + 'px';
    return h;
  }
  function chKeep(box) {
    var id = box.getAttribute('data-chid'), h = box.offsetHeight; if (!id || h < 40 || !box.querySelector('svg')) return;
    CHH[chhKey(id, box.clientWidth)] = h;
    clearTimeout(chhT); chhT = setTimeout(function () {
      var k = Object.keys(CHH); if (k.length > 600) k.slice(0, k.length - 600).forEach(function (x) { delete CHH[x]; });
      try { localStorage.setItem('chH', JSON.stringify(CHH)); } catch (e) {}
    }, 1500);
  }
  function loadGabc(id) {
    if (!gabcCache[id]) {
      var path = /^r\d+$/.test(String(id)) ? 'gabc/r/' + String(id).slice(1) : 'gabc/' + id;
      // the host answers 503 for a moment while a new version is being published: try again before giving up
      var get = function (n) {
        return fetch(path + '.gabc').then(function (r) {
          if (!r.ok) throw new Error('gabc/' + id + '.gabc: ' + r.status);
          return r.text();
        }).catch(function (e) {
          if (n >= 4) { delete gabcCache[id]; throw e; }
          return new Promise(function (ok) { setTimeout(ok, 800 * (n + 1)); }).then(function () { return get(n + 1); });
        });
      };
      gabcCache[id] = get(0);
    }
    return gabcCache[id];
  }
  // The Introit sung in full (antiphon, verse, the whole Glória Patri, the antiphon again): js/introit.js, shared with the
  // chant library
  function fullIntroit(body, header, key) { return window.OPIntroit ? OPIntroit.full(body, header, key) : body; }
  function splitGabc(text) {
    var i = text.indexOf('%%');
    var head = i >= 0 ? text.slice(0, i) : '', body = i >= 0 ? text.slice(i + 2) : text;
    var header = {};
    head.split(/\n/).forEach(function (l) {
      var m = /^\s*([\w-]+)\s*:\s*(.*?);?\s*$/.exec(l);
      if (m) header[m[1].toLowerCase()] = m[2];
    });
    return {header: header, body: body.replace(/^\s+/, '')};
  }

  // ---------------------------------------------------------------- exsurge
  // The chant context and the GABC adjustments are those of jgabc (util.js, propers.js).
  function makeContext(o) {
    o = o || {};
    var ctxt = new exsurge.ChantContext(exsurge.TextMeasuringStrategy.Canvas);
    ctxt.condenseLineAmount = 1;
    ctxt.lineBreaking = 'optimal';
    ctxt.setGlyphScaling(1 / 16);
    ctxt.textColor = 'currentColor';
    ctxt.staffLineColor = ctxt.neumeLineColor = ctxt.dividerLineColor = 'currentColor';
    ctxt.negativeFillColor = 'var(--paper, #fff)';
    ctxt.setFont(o.font || "'Crimson Text', 'Hw Cross', serif", o.size || 19.2 / 0.9);
    ctxt.spaceBetweenSystems = 0;
    ctxt.textStyles.dropCap.size = o.dropSize || 64;
    if (o.dropFont) ctxt.textStyles.dropCap.font = o.dropFont;
    if (o.dropColor) ctxt.textStyles.dropCap.color = o.dropColor;
    ctxt.textStyles.annotation.size = 12.8;
    ctxt.minLyricWordSpacing *= 0.7;
    ctxt.accidentalSpaceMultiplier = 1.5;
    ctxt.specialCharProperties['font-family'] = "'Versiculum'";
    ctxt.specialCharProperties['font-variant'] = 'normal';
    ctxt.specialCharProperties['font-weight'] = '400';
    var defaultSpecialCharText = ctxt.specialCharText;
    ctxt.specialCharText = function (ch) { return defaultSpecialCharText(ch).toLowerCase(); };
    ctxt.setRubricColor(o.rubric || 'var(--rubric, #b3121f)');
    if (o.lines) ctxt.staffLineColor = o.lines;
    if (o.glyph) ctxt.setGlyphScaling(o.glyph);
    return ctxt;
  }
  // Outside Paschaltide the optional "T. P. Alleluia" at the end of a chant is not sung
  function stripTP(gabc) {
    var m = /<i>\s*T\.\s*P\.\s*<\/i>/.exec(gabc);
    if (!m) return gabc;
    var j = gabc.indexOf('(::)', m.index);
    // the Alleluia ends at the first double bar after it; if the T. P. marker itself carries the double bar
    // ("<i>T. P.</i>(::) Al(...)"), at the next one
    var k = j < 0 ? -1 : (/\w\(/.test(gabc.slice(m.index + m[0].length, j)) ? j : gabc.indexOf('(::)', j + 4));
    if (k < 0) return gabc.slice(0, m.index) + '(::)';
    // the verse's sign written on that double bar ("allelúia.(ed) <sp>V/</sp>.(::) Et(f)", 26 Introits): kept, before the
    // verse, which otherwise lost its ℣ outside Paschaltide
    var vs = /<sp>V\/<\/sp>\.?\s*$/.exec(gabc.slice(m.index, k));
    return gabc.slice(0, m.index) + '(::)' + (vs ? ' ' + vs[0].trim() : '') + gabc.slice(k + 4);
  }
  // Seasonal form of a sung proper (XIII, 1-7):
  //  - "E. T. P." / "Extra T. P.": outside Paschaltide the printed alternative ending replaces the last words and the Alleluia;
  //  - outside Paschaltide the Alleluia that the Graduale adds for Paschaltide (often unmarked) is not sung in the Introit,
  //    Offertory and Communion, except where it belongs to the chant all year (KEEP_AL, checked in the Missale O.P. 1933);
  //  - from Septuagesima to Easter no Alleluia at all.
  var B = '(?:\\s*\\([,;:]\\d?\\))?';
  var AL = B + '\\s*(?:T\\.\\s?P\\.\\s*)?[Aa]l\\([^)]*\\)\\s*le\\([^)]*\\)\\s*l[úu]\\([^)]*\\)\\s*[ij]a[.,;:!]?\\([^)]*\\)' + B;
  function stripAlleluia(g) {
    var re = new RegExp('([^\\s()]+?)([,;:]?)(\\([^)]*\\)(?:\\s*\\([^)]*\\))*?)((?:' + AL + ')+)\\s*(\\(::\\)|$)?', 'g'), end = g.replace(/\s+$/, '').length;
    g = g.replace(re, function (m, syl, p, notes, run, bar, off) {
      if (bar === undefined && off + m.replace(/\s+$/, '').length < end) return syl + p + notes + ' (;) ';   // inside the chant
      return syl + (/[.!?]$/.test(syl) ? '' : '.') + notes + ' (::)';
    });
    return g.replace(new RegExp('\\(::\\)(?:' + AL + ')+\\s*(\\(::\\)|$)', 'g'), '(::)').replace(/\(;\)\s*(\([:;,]\d?\))/g, '$1').replace(/\s+\(;\)\s*$/, ' (::)').replace(/\(::\)(\s*\(::\))+/g, '(::)');
  }
  // "E. T. P." / "Extra T. P.": the ending sung outside Paschaltide replaces the last words and the Alleluia
  function etp(g, pasch) {
    var m = /<i>\s*(?:E\.?\s*T\.?\s*P\.?|Extra\s*T\.?\s*P\.?):?\s*<\/i>(?:\([^)]*\))?\s*/.exec(g); if (!m) return g;
    var head = g.slice(0, m.index).replace(/\s+$/, ''), tail = g.slice(m.index + m[0].length).replace(/^\*\s*(\([^)]*\))?\s*/, '');
    if (pasch) return head;
    var n = tail.split(/\s+/).filter(function (w) { return /[A-Za-zÀ-ÿæœ]\(/.test(w); }).length;
    var toks = stripAlleluia(head).replace(/\s*\(::\)\s*$/, '').split(/\s+/);
    while (n > 0 && toks.length) { var t = toks.pop(); if (/[A-Za-zÀ-ÿæœ]\(/.test(t)) n--; }
    while (toks.length && /^(\*?\([^)]*\)|\*)$/.test(toks[toks.length - 1])) toks.pop();
    return toks.join(' ') + ' ' + tail;
  }

  // "Infra Septuag. sic terminatur: * ..." (Graduale O.P. 1950, p. 251, the Offertory Confirma hoc): from Septuagesima the
  // printed ending replaces the last words and the Alleluia; at other times it is left out (1939; as etp() above)
  // C76s (M39 p. 54*: "nullum allelúia dicitur"): an "allelúia" left inside the chant (the Communion Factus est repente,
  // "sedéntes, allelúia : et repléti") is left out too, with its notes; the division before it stays
  function noAlleluia(g) {
    return g.replace(/\s*al\([^)]*\)\s*le\([^)]*\)\s*l[uú]\([^)]*\)\s*ia\s*[:;,.]?\([^)]*\)/gi, '').replace(/\((;|,)\d?\)\s*(\(:\))/g, '$2');
  }
  function septEnd(g, lent) {
    var m = /<alt>\s*Infra Septuag[^<]*<\/alt>(?:\([^)]*\))?\s*/.exec(g); if (!m) return g;
    var head = g.slice(0, m.index).replace(/\s+$/, ''), tail = g.slice(m.index + m[0].length).replace(/^\*\s*(\([^)]*\))?\s*/, '');
    if (!lent) return /\(::\)$/.test(head) ? head : head + ' (::)';
    var n = tail.split(/\s+/).filter(function (w) { return /[A-Za-zÀ-ÿæœ]\(/.test(w); }).length;
    var toks = stripAlleluia(head).replace(/\s*\(::\)\s*$/, '').split(/\s+/);
    while (n > 0 && toks.length) { var t = toks.pop(); if (/[A-Za-zÀ-ÿæœ]\(/.test(t)) n--; }
    while (toks.length && /^(\*?\([^)]*\)|\*)$/.test(toks[toks.length - 1])) toks.pop();
    return toks.join(' ') + ' ' + tail;
  }
  var KEEP_AL = {Epi2: 'of', C75s: 'in of co', S0806: 'co', CorpusChristi: 'in', C62s: 'in'};
  // a Kyriale Ite with "vel Benedicamus" (Ite II, V, VI): keep only the half that is sung today
  // Kyriale Ite II, V, VI carry their Benedicamus after the Ite (II and VI as "vel Benedicamus"): keep only the half sung today
  function dismissGabc(body, ben) {
    var m = /\(::z?\)\s*(?:<i>vel<\/i>\s*)?(B\{?e\}?\()/.exec(body);
    if (!m) return body;
    if (!ben) return body.slice(0, m.index) + '(::)';
    var clef = (/\(([cf]b?[1-4])\)/.exec(body) || [, 'c4'])[1];
    return '(' + clef + ') ' + body.slice(m.index + m[0].length - m[1].length).replace(/^B\{e\}/, 'Be').trim();
  }
  function seasonalGabc(gabc, part) {
    var key = state.key || '', pasch = paschal(), lent = !pasch && currentSeason() === 'lent';
    // 1939: the Holy Spirit infra Septuagesimam (C76s), "Cetera ut supra, excepto quod nullum allelúia dicitur" (M39 p. 54*):
    // its Offertory and Communion stop before the alleluias at any date (Joseph's ruling, 27 Nov 23:00)
    if (key === 'C76s') { pasch = false; lent = true; }
    gabc = etp(gabc, pasch);
    gabc = septEnd(gabc, lent && !pasch);
    if (key === 'C76s' && /^(in|of|co)$/.test(part || '')) gabc = noAlleluia(stripAlleluia(gabc));
    if (pasch) return gabc;
    gabc = stripTP(gabc);
    if (!/^(in|of|co)$/.test(part || '')) return gabc;
    if (!lent && KEEP_AL[key] && KEEP_AL[key].split(' ').indexOf(part) >= 0) return gabc;
    return stripAlleluia(gabc);
  }
  // one clef at the head of the chant; repeated identical clefs and doubled double bars are dropped
  function tidyGabc(g) {
    var cur = null;
    g = g.replace(/\(([cf]b?[1-4])\)/g, function (m, c) { if (c === cur) return '()'; cur = c; return m; });
    return g.replace(/\(\)\s*(?=\()/g, '').replace(/\(::\)(\s*\(\))*(\s*\(::\))+/g, '(::)').replace(/\([:;,]\d?\)\s*\(::\)/g, '(::)');
  }
  function exsurgeGabc(gabc, part) {
    gabc = tidyGabc(seasonalGabc(gabc, part));
    return gabc
      // verbatim LaTeX the renderer cannot read: accented y, emphasised rubrics, braces
      .replace(/(?:<c>)?<v>\\gre(?:alt)?cross<\/v>(?:<\/c>)?/g, '^✠^')      // the cross before the part sung again after the Glória Patri (Antiph. 1933, p. 335)
      .replace(/<v>\\'y<\/v>/g, 'ý').replace(/<v>\\'Y<\/v>/g, 'Ý').replace(/<v>([A-Za-z])<\/v>/g, '$1')
      .replace(/<v>\\emph\{([^}]*)\}<\/v>/g, '<i>$1</i>')
      .replace(/<i>\{([^}]*)\}<\/i>/g, '<i>$1</i>')
      .replace(/<i>(i+j)<\/i>\./g, '<i>$1.</i>')
      .replace(/<v>\\([VRA])bar<\/v>/g, function (m, b) { return b + '/.'; })
      .replace(/<sp>([VRA])\/<\/sp>\.?/g, function (m, b) { return b + '/.'; })
      .replace(/(\)\s+)([^()]*V\/\.\s*\d+\.?)(?=[ (])/g, '$1^$2^')
      .replace(/(\s*)((?:<(\w+)>[^()]*?<\/\3>)?(?:<(\w+)>[^()]*?<\/\4>|[^()<>])+)(?=\s+[^\s()]+\([^)])/g, function (match, ws, main) {
        return (main.match(/[|^]|^\s*$/) || (main.match(/[aeiouyáéíóúýæǽœë]/i) && !main.match(/<\w+>/))) ? match : (ws + '^' + main + '^');
      })
      .replace(/\\emph{([^(}]+)\}/g, '_$1_')
      .replace(/(v[A-Z]__[A-Z])([^_])/g, '$1_3$2')
      .replace(/([^)]\s+)([*†]|<i>(?:i+j|Repet)\.<\/i>)\(/g, '$1^$2^(')
      .replace(/\^?(<i>[^(|]*? [^(|]*?<\/i>)\^?([^(|]*)/g, '^$1^$2')
      .replace(/\*(\([:;,]+\))\s+(<i>i+j\.<\/i>)\(/g, '{*} $2$1 (')
      .replace(/(\s+)({?<i>(?:i+j|Repet)\.<\/i>}?)\(/g, '$1^$2^(')
      .replace(/\[([^\]\s-áéíóú]+)\](?=\()/g, '|$1 ')
      .replace(/\[([^\]\s-]+)-?\](?=\()/g, '|$1')
      .replace(/(<b>[^<]+)œ́/g, '$1œ</b>́<b>')
      .replace(/(?:{})?<i>\(([^)]+)\)<\/i>/g, '_{}$1_')
      .replace(/<\/?i>/g, '_')
      .replace(/(\)\s+(?:\([^)]*\))*)(\s*[^(^|]+)(?=\(\))/g, '$1^$2^')
      .replace(/\\hspace{[^}]*}/g, '')
      .replace(/(?:\(Z\)\s*)?<alt>(.*?\\emph.*?)<\/alt>/gi, '^_$1_^() (Z)\n')
      .replace(/<alt>.*?<\/alt>/gi, '')
      .replace(/\[[ou]ll:[01]?[{}][01]?\]/ig, '')
      .replace(/\s(<nlba>)?\^?\*\^?(?=\s*[^(])/g, ' $1*()')
      .replace(/(\))\s*\(\)/g, ')')
      .replace(/\^_([^_^]*)_\^/g, '^$1^');   // exsurge does not nest italics inside red text
  }

  var renderQueue = Promise.resolve(), glyphSeq = 0;
  // speed (3 Dec 2026): on the Mass and Holy Week pages a chant is drawn when it comes near the screen, not all at load
  // (a booklet draws them all at once: it waits for them before it lays out its pages; printing the page draws the rest)
  var lazyIO = null, lazyPend = [];
  function renderInto(container, body, header, part, o) {
    o = o || {};
    if (!BOOKP && !o.now && typeof IntersectionObserver === 'function') {
      container.__pend = [body, header, part, o];
      // a waiting chant keeps about its height, so the page has its length and only what is near the screen is drawn
      // (the height foreseen from the length of the chant and the width of the column: one staff of 82 to 86 px for every 5 px of
      // words and 6.5 px of notes, measured on the chants of Christmas, 24 Dec 2026; Joseph, 4 Dec 2026: "No jumping while chant loads")
      var kept = !container.querySelector('svg') && container.getAttribute('data-chid') && CHH[chhKey(container.getAttribute('data-chid'), boxW(container))];
      if (kept) {
        container.classList.add('chant-wait'); container.style.minHeight = kept + 'px';
      } else if (!container.querySelector('svg')) {
        var cw = boxW(container) || Math.min(760, window.innerWidth - 32);
        var bt = String(body || ''), txt = bt.replace(/<[^>]+>|\([^)]*\)/g, '').length, nts = (bt.match(/\(([^)]*)\)/g) || []).join('').replace(/[^a-mA-M]/g, '').length;
        container.dataset.ln = txt + ',' + nts + ',' + cw;
        container.classList.add('chant-wait');
        // (a column wider than 720 px shows the staves drawn at 720 a little larger: as many lines, each taller)
        var big = Math.max(1, cw / 720) * noteK();
        container.style.minHeight = Math.min(3000, 4 + Math.max(1, Math.ceil((txt * 5 + nts * 6.5) / Math.max(noteK() > 1 ? 180 : 280, cw / big) - .15)) * (cw < 500 ? 82 : 86) * big) + 'px';
      }
      if (lazyPend.indexOf(container) < 0) lazyPend.push(container);
      if (!lazyIO) lazyIO = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) flushOne(e.target); });
      }, {rootMargin: '700px 0px'});
      lazyIO.unobserve(container); lazyIO.observe(container);
      return Promise.resolve();
    }
    return renderNow(container, body, header, part, o).then(function (r) { if (container.getAttribute('data-chid')) { container.style.minHeight = ''; chKeep(container); } return r; });
  }
  function flushOne(c) {
    if (lazyIO) lazyIO.unobserve(c);
    var i = lazyPend.indexOf(c); if (i >= 0) lazyPend.splice(i, 1);
    var a = c.__pend; c.__pend = null;
    if (!a || !c.isConnected) return Promise.resolve();
    // a chant drawn above what is being read keeps the reader's place: the page is moved by the difference
    var r0 = c.getBoundingClientRect(), h0 = c.offsetHeight;
    return renderNow(c, a[0], a[1], a[2], a[3]).then(function () {
      c.style.minHeight = ''; c.classList.remove('chant-wait'); chKeep(c);
      var dh = c.offsetHeight - h0;
      if (dh && r0.bottom < 80 && !('scrollRestoration' in history && document.readyState === 'loading')) window.scrollBy(0, dh);
    });
  }
  function flushLazy() { return Promise.all(lazyPend.slice().map(flushOne)); }
  // printing with the browser's own command (28 Dec 2026: on paper every chant below the screen was an empty space): the print is made as soon as this returns,
  // so what is still waiting is drawn here at once, without the queue; a chant hidden on the screen is left, for it does not print either
  // (the staves of the screen are kept aside and put back after the print, and the line one was reading stays where it was)
  var aside = null;
  window.addEventListener('beforeprint', function () {
    if (!drew) { flushLazy(); return; }
    if (!aside) { var el = document.elementFromPoint(innerWidth / 2, innerHeight / 2); aside = {el: el, y: el ? el.getBoundingClientRect().top : 0, l: []}; }
    var hw = document.querySelectorAll('.hw-chant:not([data-done])');
    Array.prototype.forEach.call(hw, function (w) {
      if (!w.__gabc || !w.getClientRects().length) return; w.setAttribute('data-done', '1'); if (hwIO) hwIO.unobserve(w);
      var box = w.querySelector('.chant'), id = w.getAttribute('data-id'), t = window.OPGabcFilter ? window.OPGabcFilter(id, w.__gabc) : w.__gabc; if (typeof t !== 'string') t = w.__gabc;
      var g = splitGabc(t); box.innerHTML = ''; renderNow(box, g.body, g.header, w.getAttribute('data-p') || undefined, {}, true); hwSung(w, g.body);
    });
    lazyPend.slice().forEach(function (c) {
      var a = c.__pend; if (!a || !c.isConnected || !c.getClientRects().length) return;
      if (lazyIO) lazyIO.unobserve(c); lazyPend.splice(lazyPend.indexOf(c), 1); c.__pend = null;
      renderNow(c, a[0], a[1], a[2], a[3], true); c.style.minHeight = ''; c.classList.remove('chant-wait');
    });
    // a chant laid out for a phone (or with large notes) is laid out again for the width of the paper, and goes back afterwards
    Array.prototype.forEach.call(document.querySelectorAll('#mass .chant'), function (c) {
      var L = c.querySelectorAll('.line svg'), a = c.__last; if (!a || a[3].width || !L.length || !c.getClientRects().length) return;
      var w = +((L[0].getAttribute('viewBox') || '').split(/[\s,]+/)[2]); if (!w || w > 560) return;
      var o = {}; Object.keys(a[3]).forEach(function (k) { o[k] = a[3][k]; }); o.width = 670;
      var was = document.createDocumentFragment(); while (c.firstChild) was.appendChild(c.firstChild); aside.l.push([c, was, c.style.width, c.className]); c.style.width = '';
      renderNow(c, a[0], a[1], a[2], o, true); c.__last = a;
      if (c.style.width) { var v = c.querySelector('.line svg'); if (v) c.style.width = (v.getAttribute('viewBox') || '').split(/[\s,]+/)[2] + 'px'; }   // (a short one stands at the size of the rest)
    });
  });
  window.addEventListener('afterprint', function () {
    var A = aside; aside = null; if (!A) return;
    A.l.forEach(function (x) { x[0].innerHTML = ''; x[0].appendChild(x[1]); x[0].style.width = x[2]; x[0].className = x[3]; });
    if (A.el && A.el.isConnected) { var d = A.el.getBoundingClientRect().top - A.y; if (Math.abs(d) > 1) window.scrollBy(0, d); }
  });
  var MELODY = /^(Introitus|Graduale|Responsorium|Alleluia|Offertorium|Communio|Hymnus|Tractus|Sequentia|Antiphona|Improperia|Kyri|Gloria|Credo|Sanctus|Agnus|Ite|Benedicamus|Ordinarium|Canticum)/;
  var drew = false;   // the engine and its letters are there: a first chant has been drawn
  function renderNow(container, body, header, part, o, sync) {
    o = o || {};
    if (body && window.OPNames && OPNames.gabc) body = OPNames.gabc(body);   // the Pope's name sung for N. (js/names.js; Joseph, 3 Dec 2026)
    // one layout at a time keeps the page responsive and the order stable
    if (sync) { paint(function () {}); return Promise.resolve(); }
    renderQueue = renderQueue.then(function () { return Promise.all([exsurge.opReady, chantFonts()]); }).then(function () { return new Promise(paint); });
    return renderQueue;
    function paint(resolve) {
        try {
          var ctxt = makeContext(o), hd = header || {}, anno = !o.noAnno && PART_ABBR[part];
          // for the notation chosen in Settings (js/jandel.js): a melody has long and short notes of its own, a common tone has not
          ctxt.op = {mel: o.mel != null ? o.mel : !!part || (MELODY.test(hd['office-part'] || '') && !/^(Ad (Orat|Evang|Praef|Pater|Pax)|Pater noster|Pax Domini|In fine|Exaudi nos: the verses)/.test(hd.name || '')), label: anno, mode: ROMAN[parseInt(hd.mode, 10)], lines: o.lines, red: o.rubric, capColor: o.dropColor, capSize: o.dropSize};
          var gabc = exsurgeGabc(body, part);
          var mappings = exsurge.Gabc.createMappingsFromSource(ctxt, gabc);
          var dropCap = o.noDrop ? false : header['initial-style'] !== '0';
          var score = new exsurge.ChantScore(ctxt, mappings, dropCap);
          if (dropCap && PART_ABBR[part] && !o.noAnno) {
            var mode = ROMAN[parseInt(header.mode, 10)] || '';
            score.annotation = mode ? new exsurge.Annotations(ctxt, '%' + PART_ABBR[part] + '%', '%' + mode + '%')
                                    : new exsurge.Annotations(ctxt, '%' + PART_ABBR[part] + '%');
          }
          var width = o.width || Math.min(container.clientWidth || 600, 720) / noteK();
          container.__last = [body, header, part, o];
          ctxt.width = width;
          var lay = function () {
            try {
              score.layoutChantLines(ctxt, width);
              // a last staff with only a note or two on it: the chant is drawn a little smaller, by a tenth at most, when that takes them onto the staff before (js/chant.js lay, 29 Dec 2026)
              if (!o.width && !BOOKP && !sync) try {
                var LL = score.lines, nl = LL.length, last = LL[nl - 1], few = 0;
                if (nl > 1) { for (var fi = last.notationsStartIndex; fi < last.notationsStartIndex + last.numNotationsOnLine; fi++) if (score.notations[fi] && score.notations[fi].notes && score.notations[fi].notes.length) few++;
                  if (few < 4) { var kk = 1.025, ok = false; for (; kk < 1.11 && !ok; kk += .025) { ctxt.width = width * kk; score.layoutChantLines(ctxt, width * kk); ok = score.lines.length < nl; } if (!ok) { ctxt.width = width; score.layoutChantLines(ctxt, width); } } }
              } catch (e) {}
              // one drawing per staff line, so that a long chant can run across pages
              var lines = score.createSvgNodeForEachLine(ctxt);
              if (lines && !lines.length && lines.nodeType) lines = [lines];
              container.innerHTML = '';
              // exsurge draws notes as references (<use>) to glyphs defined once, in the first line.
              // Printing does not follow such references reliably, so every reference is replaced by a
              // copy of the glyph itself: each line then carries its own notes, on screen and on paper.
              var glyphs = {};
              Array.prototype.forEach.call(lines, function (svg) {
                Array.prototype.forEach.call(svg.querySelectorAll('defs [id]'), function (n) { glyphs[n.getAttribute('id')] = n; });
              });
              Array.prototype.forEach.call(lines, function (svg) {
                Array.prototype.slice.call(svg.querySelectorAll('use')).forEach(function (u) {
                  var h = u.getAttribute('xlink:href') || u.getAttribute('href') || '';
                  var g = glyphs[h.replace(/^#/, '')];
                  if (!g) { u.parentNode.removeChild(u); return; }
                  var x = parseFloat(u.getAttribute('x')) || 0, y = parseFloat(u.getAttribute('y')) || 0;
                  var wrap = document.createElementNS('http://www.w3.org/2000/svg', 'g');
                  wrap.setAttribute('transform', 'translate(' + x + ',' + y + ')');
                  if (u.getAttribute('class')) wrap.setAttribute('class', u.getAttribute('class'));
                  if (u.getAttribute('fill')) wrap.setAttribute('fill', u.getAttribute('fill'));
                  if (u.getAttribute('style')) wrap.setAttribute('style', u.getAttribute('style'));
                  var copy = g.cloneNode(true);
                  copy.removeAttribute('id');
                  wrap.appendChild(copy);
                  u.parentNode.replaceChild(wrap, u);
                });
              });
              // speed (3 Dec 2026): all the lines go in first, then all are measured, then all are framed: one layout,
              // not one per line (each getBBox after an insertion forced a layout of the page)
              Array.prototype.forEach.call(lines, function (svg) {
                var w = parseFloat(svg.getAttribute('width')), h = parseFloat(svg.getAttribute('height'));
                if (w && h && !svg.getAttribute('viewBox')) svg.setAttribute('viewBox', '0 0 ' + w + ' ' + h);
                svg.removeAttribute('width'); svg.removeAttribute('height');
                container.appendChild(el('div', {class: 'line'}, [svg]));
                // exsurge "hides" the lyric of a bar it carries to the next line (a ℣. after a double bar) by setting its y to
                // Number.MAX_SAFE_INTEGER: that invisible copy made the frame unmeasurable, so the line kept exsurge's own frame,
                // drawn ever higher on later lines, over the line above (iPhone, 2 Dec 2026). The copy is dropped
                Array.prototype.slice.call(svg.querySelectorAll('text')).forEach(function (t) { if (Math.abs(parseFloat(t.getAttribute('y')) || 0) > 1e6) t.parentNode.removeChild(t); });
              });
              var boxes = Array.prototype.map.call(lines, function (svg) { try { return svg.getBBox(); } catch (e) { return null; } });
              // the box of the large first letter reaches lower than the letter and the words beside it: so much less room under the first staff (js/chant.js under)
              var low = 0; try { if (!BOOKP && lines[0]) low = under(lines[0]); } catch (e) {}
              Array.prototype.forEach.call(lines, function (svg, li) {
                // fit the frame to what the line actually draws (exsurge places later lines above their frame)
                try {
                  var b = boxes[li]; if (!b) throw 0;
                  var vb = svg.getAttribute('viewBox').split(/\s+/).map(Number);
                  // a stray element can report an absurd size: never let the frame grow beyond twice the line
                  var hh = (b.height > 0 && b.height < vb[3] * 2) ? b.height + 6 - (li ? 0 : low) : vb[3] + 6;
                  // (the later lines of a long chant drift ever higher above their frame, so b.y itself is not bounded)
                  if (isFinite(b.y) && b.height > 0 && b.height < vb[3] * 2) svg.setAttribute('viewBox', [vb[0], (b.y - 3).toFixed(2), vb[2], hh.toFixed(2)].join(' '));
                  else {   // not measurable: at least undo exsurge's drift, so that the line sits in its frame as the first one does
                    var ty = function (s) { var g = s.querySelector('.chantLine'), m = g && /translate\([^,]*,\s*([-\d.e]+)/.exec(g.getAttribute('transform') || ''); return m ? parseFloat(m[1]) : 0; };
                    var d = ty(svg) - ty(lines[0]);
                    if (d) svg.setAttribute('viewBox', [vb[0], d.toFixed(2), vb[2], vb[3]].join(' '));
                  }
                } catch (e) {}
              });
              // the last line's staff stops at the final bar, as in the printed books (exsurge draws it across the whole width,
              // which left an empty staff running on after the chant; Joseph, 5 Dec 2026: "it needs a lot of polish")
              if (!BOOKP) trimStaff(lines[lines.length - 1], container, lines.length);
              if (window.Jandel && !BOOKP) Jandel.after(container, score);
              drew = true;
            } catch (e) { showError(container, e); }
            resolve();
          };
          if (sync) { score.performLayout(ctxt); lay(); } else score.performLayoutAsync(ctxt, lay);
        } catch (e) { showError(container, e); resolve(); }
    }
  }
  function under(svg) {
    var c = svg.querySelector('.dropCap'), t = svg.querySelectorAll('.lyric'); if (!c || !t.length) return 0;
    var k = svg.getBoundingClientRect().width / parseFloat((svg.getAttribute('viewBox') || '').split(/\s+/)[2]), lo = -1e9; if (!(k > 0)) return 0;
    for (var i = 0; i < t.length; i++) if (t[i].textContent.trim()) lo = Math.max(lo, t[i].getBoundingClientRect().bottom);
    var d = (c.getBoundingClientRect().bottom - lo) / k; return d > 0 && d < 60 ? d : 0;
  }
  function trimStaff(svg, box, n) {
    try {
      if (!svg || !svg.isConnected) return;
      var right = 0, sl = svg.querySelectorAll('line.staffLine');
      if (!sl.length) return;
      svg.querySelectorAll('.ChantNotationElement, text.lyric').forEach(function (n) { var r = n.getBoundingClientRect(); if (r.width) right = Math.max(right, r.right); });
      if (!right) return;
      sl.forEach(function (ln) {
        var pt = svg.createSVGPoint(); pt.x = right + 1; pt.y = 0;
        var x2 = pt.matrixTransform(ln.getScreenCTM().inverse()).x, was = parseFloat(ln.getAttribute('x2'));
        if (isFinite(x2) && (!isFinite(was) || x2 < was - 4)) ln.setAttribute('x2', x2.toFixed(1));
      });
      // a chant of one line on the Mass page (Orémus, a versicle): its box stops at the final bar too, so that its Play button sits just after
      // it (js/play.js, style.css .tone-short), as the people's answers do (respLine)
      if (box && n === 1 && box.closest('#mass .part') && !box.closest('.o-resp')) {
        var x = 0, vb = (svg.getAttribute('viewBox') || '').split(/[\s,]+/).map(Number);
        sl.forEach(function (ln) { x = Math.max(x, parseFloat(ln.getAttribute('x2')) || 0); });
        if (x && vb.length === 4 && x + 2 < vb[2] * 0.9) {
          var k = svg.getBoundingClientRect().width / vb[2];
          vb[2] = Math.ceil(x + 2); svg.setAttribute('viewBox', vb.join(' '));
          box.style.width = (vb[2] * k).toFixed(1) + 'px'; box.classList.add('tone-short');
        }
      }
    } catch (e) { /* the full staff stays */ }
  }
  function showError(container, e) {
    container.innerHTML = '';
    container.appendChild(el('p', {class: 'error', text: 'This chant could not be drawn (' + e.message + '). The GABC can still be edited below.'}));
    if (window.console) console.error(e);
  }

  // ---------------------------------------------------------------- selectors
  // "Or choose a Mass" (28 Dec 2026, from Joseph's audit: "a searchable, grouped selector"; it was one list of 486): a field to search, by a
  // name in Latin or English or a date, over groups that open: the seasons, the saints month by month in the order of their days, the
  // Commons, the votive Masses. #selMass is a hidden field with the key of the Mass shown; a choice tells the page by "change", as the old list did.
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  var MON_LA = {ian: 0, jan: 0, feb: 1, mart: 2, apr: 3, maii: 4, iun: 5, iul: 6, aug: 7, sept: 8, oct: 9, nov: 10, dec: 11};
  // the saints whose title stands in Latin alone are found by their English names too (only for the search; nothing of it is shown)
  var FIND_EN = 'alberti albert|alfonsi alphonsus|alvari alvarez|andreæ andrew|annæ anne|antonii anthony|antonini antoninus|archangeli archangel|augustini augustine|bartholomæi bartholomew|basilii basil|bedæ bede|benvenutæ benvenuta|bernardi bernard|catharinæ catherine|catherinæ catherine|christopheri christopher|claræ clare|columbæ columba|cosmæ cosmas|cæciliæ cecilia|damasceni damascene|damiani damian|dominici dominic|francescæ frances|francisci francis|gabrielis gabriel|gregorii gregory|gundisalvi gonsalvo|henrici henry|iacobi james|ignatii ignatius|ioachim joachim|ioannis john|ioannæ joan jane|iordani jordan|isidori isidore|laurentii lawrence|leonis leo|luciæ lucy|lucæ luke|magdalenæ magdalen|marci mark|margaritæ margaret|mariæ mary|matthæi matthew|nicolai nicholas|octava octave|pauli paul|petri peter|philippi philip|pii pius|reginæ queen|rosæ rose|sebastiani sebastian|simonis simon|stephani stephen|stephanæ stephana|susonis suso|translatio translation|vincentii vincent|ægidii giles|æmiliæ emily|cathedra chair|conversio conversion|evangelistæ evangelist|apostoli apostle'.split('|')
    .reduce(function (o, x) { var i = x.indexOf(' '); o[x.slice(0, i)] = x.slice(i + 1); return o; }, {});
  function massGroups() {
    var T = [['Advent', 'Adv1'], ['Christmas and Epiphany', 'Dec24'], ['Septuagesima and Lent', '7a'], ['Passiontide and Holy Week', 'Quad5'], ['Easter to Pentecost', 'Pasc0'], ['After Pentecost', 'Pent1']];
    var G = T.map(function (t) { return {t: t[0], k: []}; }), at = 0, com = {t: 'Commons', k: []}, dead = {t: 'For the dead', k: []}, vot = {t: 'Votive Masses', k: []}, inc = {t: 'Other Masses of the Graduale', k: []};
    var M = MONTHS.map(function (m) { return {t: m, k: []}; });
    D.sections.forEach(function (s) {
      s.items.forEach(function (k) {
        var t = clean(D.masses[k].title), d = /^(\d+) ([A-Za-z]+)\.? — /.exec(t), m = d ? MON_LA[d[2].toLowerCase()] : null;
        if (s.id === 'tempore') {
          for (var q = 0; q < T.length; q++) if (T[q][1] === k) at = q;
          if (k === 'Dedicatio') com.k.push(k); else if (k === 'AscVig') { var e = G[4].k, x = e.indexOf('Asc'); e.splice(x < 0 ? e.length : x, 0, k); } else G[at].k.push(k);
        } else if (d && m != null) M[m].k.push([+d[1], k]);
        else (s.id === 'commune' ? com : s.id === 'votivae' ? (/^C114/.test(k) ? dead : vot) : inc).k.push(k);
      });
    });
    M.forEach(function (g) { g.k = g.k.map(function (x, i) { return [x[0], i, x[1]]; }).sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; }).map(function (x) { return x[2]; }); });
    return [{h: 'The seasons', g: G}, {h: 'The saints', g: M}, {h: 'Commons and votive Masses', g: [com, vot, dead, inc]}].map(function (x) { x.g = x.g.filter(function (g) { return g.k.length; }); return x; });
  }
  function findKey(s) { return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[æœ]|ae|oe/g, 'e').replace(/j/g, 'i').replace(/[^a-z0-9]+/g, ' ').trim(); }
  function fillMassSelect() {
    var inp = $('#selMass'), box = $('#massPick'); if (!inp || !box) return;
    var find = $('#massFind'), all = [], say = el('p', {class: 'mp-say', role: 'status'}), hits = el('ul', {class: 'mp-hits', hidden: 'hidden'}), groups = el('div', {class: 'mp-groups'});
    function row(k, day) {
      var m = D.masses[k], la = clean(m.title), d = /^(\d+) ([A-Za-z]+)\.? — /.exec(la), name = la.replace(/^\d+ [A-Za-z]+\.? — /, ''), en = m.name_en || clean(m.en || '').replace(/^[A-Z][a-z]{2} \d+ — /, '');
      var when = d ? d[1] + ' ' + MONTHS[MON_LA[d[2].toLowerCase()]].slice(0, 3) : '';
      var b = el('button', {type: 'button', class: 'mp-b', 'data-k': k}, [el('span', {class: 'mp-d', text: day ? (d ? d[1] : '') : when}), el('span', {class: 'mp-n', lang: 'la', text: name}), en && findKey(en) !== findKey(name) ? el('small', {lang: 'en', text: en}) : null].filter(Boolean));
      if (k === inp.value) b.setAttribute('aria-current', 'true');
      return el('li', {}, [b]);
    }
    function build() {
      groups.innerHTML = ''; all = [];
      massGroups().forEach(function (x) {
        groups.appendChild(el('h4', {class: 'mp-h', text: x.h}));
        x.g.forEach(function (g) {
          var det = el('details', {class: 'mp-g'}, [el('summary', {}, [el('span', {text: g.t}), el('small', {text: String(g.k.length)})])]);
          det.addEventListener('toggle', function () { if (det.open && !det.querySelector('ul')) det.appendChild(el('ul', {}, g.k.map(function (k) { return row(k, true); }))); });
          groups.appendChild(det);
          g.k.forEach(function (k) {
            var m = D.masses[k], t = clean(m.title), d = /^(\d+) ([A-Za-z]+)\.? — /.exec(t);
            all.push([k, ' ' + findKey(t + ' ' + (m.name_en ? '' : t.toLowerCase().split(/[^a-zæœ]+/).map(function (w) { return FIND_EN[w] || ''; }).join(' ')) + ' ' + (m.name_en || '') + ' ' + clean(m.en || '') + ' ' + g.t + (d ? ' ' + d[1] + ' ' + MONTHS[MON_LA[d[2].toLowerCase()]] : '') + (/\bO\. ?P\b/.test(t) ? ' op dominican' : '') + (/— Ss?\. /i.test(t) ? ' saint st' : /— BB?\. /.test(t) ? ' blessed bl' : '') + (/^Dec2[45]/.test(k) ? ' ' + k.slice(3, 5) + ' december' : k === 'Epi' ? ' 6 january' : k === 'Jan1' ? ' 1 january' : k === 'Jan5a' ? ' 5 january' : '') + (/^C114|^S1102/.test(k) ? ' requiem dead' : '')) + ' ']);
          });
        });
      });
    }
    function look() {
      var q = findKey(find.value).split(' ').filter(Boolean);
      groups.hidden = !!q.length; hits.hidden = !q.length; hits.innerHTML = ''; say.textContent = '';
      if (!q.length) return;
      // (a number is a whole number, 4 or 4th; a word may be the beginning of one, and those that have it whole come first)
      function has(a, w) { return /^\d+$/.test(w) ? new RegExp(' ' + w + '(st|nd|rd|th)? ').test(a[1]) : a[1].indexOf(' ' + w) >= 0; }
      var r = all.filter(function (a) { return q.every(function (w) { return has(a, w); }); }), w0 = r.filter(function (a) { return q.every(function (w) { return a[1].indexOf(' ' + w + ' ') >= 0; }); });
      r = w0.concat(r.filter(function (a) { return w0.indexOf(a) < 0; }));
      r.slice(0, 60).forEach(function (a) { hits.appendChild(row(a[0])); });
      say.textContent = r.length ? (r.length > 60 ? 'The first 60 of ' + r.length : r.length === 1 ? '1 Mass' : r.length + ' Masses') : 'No Mass with these words. Try a name in Latin or English, or a day such as 4 August.';
    }
    [groups, hits].forEach(function (x) {
      x.addEventListener('click', function (e) {
        var b = e.target.closest('.mp-b'); if (!b) return;
        inp.value = b.getAttribute('data-k'); inp.dispatchEvent(new Event('change', {bubbles: true})); mark();
      });
    });
    function mark() { Array.prototype.forEach.call(box.querySelectorAll('.mp-b'), function (b) { if (b.getAttribute('data-k') === inp.value) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current'); }); }
    find.addEventListener('input', look);
    find.addEventListener('keydown', function (e) {   // Enter takes the first found; the arrow goes down into the list
      var f = hits.querySelector('.mp-b'); if (!f) return;
      if (e.key === 'Enter') { e.preventDefault(); f.click(); } else if (e.key === 'ArrowDown') { e.preventDefault(); f.focus(); }
    });
    box.addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp' || !e.target.classList.contains('mp-b')) return;
      var L = Array.prototype.slice.call(e.target.closest('ul').querySelectorAll('.mp-b')), i = L.indexOf(e.target) + (e.key === 'ArrowDown' ? 1 : -1); e.preventDefault();
      if (i < 0) { if (!hits.hidden) find.focus(); } else if (L[i]) L[i].focus();
    });
    build(); box.appendChild(say); box.appendChild(hits); box.appendChild(groups);
    fillMassSelect.mark = mark;
  }
  function chantOptions(part, current) {
    var sel = el('select', {class: 'chant-select', 'aria-label': PART_EN[part] + ' chant'});
    sel.appendChild(el('option', {value: '', text: '(none)'}));
    var og = el('optgroup', {label: 'All ' + PART_NAME[part] + ' chants'});
    Object.keys(D.chants).filter(function (id) { return D.chants[id].p === part; })
      .sort(function (a, b) { return D.chants[a].i.localeCompare(D.chants[b].i); }).forEach(function (id) {
        var c = D.chants[id];
        og.appendChild(el('option', {value: id, text: clean(c.i) + (c.roman ? (/Franciscan/.test(c.i) ? ' — Franciscan Graduale' : ' — Roman Graduale') : ' — p. ' + c.pg), selected: String(current) === id ? 'selected' : null}));
      });
    sel.appendChild(og);
    return sel;
  }

  // ---------------------------------------------------------------- seasons
  function seasonOfDate(d) {
    var E = easter(d.getFullYear()), f = diffDays(d, E);
    if (f >= -63 && f < 0) return 'lent';
    if (f >= 0 && f < 56) return 'pasch';
    return 'annum';
  }
  function currentSeason() {
    if (state.season !== 'auto') return state.season;
    return seasonOfDate(state.date || state.seasonDate || new Date());
  }
  // the chants of a Mass for the season: Tract from Septuagesima, two Alleluias in Paschaltide
  function massParts(key) {
    var m = D.masses[key], parts = {};
    PARTS.forEach(function (p) { parts[p] = (m.parts[p] || []).slice(); });
    var temporal = isTemporal(key), se = m.season || {}, s = currentSeason();
    if (!temporal && s === 'lent' && se.lent && se.lent.tr) { parts.al = []; parts.tr = se.lent.tr.slice(); }
    if (!temporal && s === 'pasch' && se.pasch) {
      if (se.pasch.al) { parts.gr = []; parts.al = se.pasch.al.slice(); parts.tr = []; }
      ['in', 'of', 'co'].forEach(function (p) { if (se.pasch[p]) parts[p] = se.pasch[p].slice(); });
    }
    if (s !== 'lent' && !temporal) parts.tr = parts.al.length ? [] : parts.tr;
    if (s === 'lent' && key !== 'Quad6s') parts.al = [];   // from Septuagesima no Alleluia at all; the Tract (if any) takes its place (XIII, 7)
    // "Quandocumque autem Tractus dicitur, numquam dicitur Sequentia (nisi in Compassione B. Virginis Mariae)" (XIII, 8):
    // e.g. the Purification infra Septuagesimam (G50 p. 416: omissis Alleluia, V. et Sequentia)
    if (s === 'lent' && !temporal && parts.tr.length && !/Compassio|Septem Dolor/i.test(m.title || '')) parts.se = [];
    if (s !== 'lent' && parts.al.length && parts.tr.length && !isEmber(key)) parts.tr = [];   // the Tract is only for Septuagesima-Lent (SCJ)
    if (s !== 'pasch' && !temporal && parts.al.length > 1 && !/Tempore Paschali/.test(m.title || '')) parts.al = parts.al.slice(0, 1);   // the second Alleluia is the Paschal one
    var d = state.date || (state.season === 'auto' ? state.seasonDate : null);   // (the date that sets the season: currentSeason)
    // (not the Sunday within the octave of Christmas when "ejus Officium transferatur in diem 30 Decembris", M39 p. 25: its own Office,
    // with Te Deum and Gloria, on a day of the octave, not on a feria; XIII.6 omits the Alleluia "in Feriis")
    if (ferialUseOfSunday(key, d) && key !== 'Nat1') {
      if (/^Pasc/.test(key)) {
        // a feria of Paschaltide: one verse, taken alternately from the Sunday's two (XIII, 1)
        if (parts.al.length > 1) parts.al = [parts.al[d.getDay() % 2 ? 0 : 1]];
      } else {
        parts.al = [];                                  // on ferias the Alleluia is omitted entirely (XIII, 6; XVII)
        if (/^(7a|6a|5a)$/.test(key)) parts.tr = [];    // nor is the Tract said (XIII, 7)
      }
    }
    // the Mass of a feast said again on the days after it
    var mdR = d ? (d.getMonth() + 1) * 100 + d.getDate() : 0;
    // within the octave of Christmas (29-31 December): the Mass "Die infra Octavam Nativitatis Domini" (M39 pp. 28-29; M65 pp. 20-21;
    // Ordo 1944, 30 Dec.: "Missa de die infra oct. Nat. Puer natus"): the chants of the third Mass without the Sequence; its
    // Epistle and Gospel: seasonalReadings
    if (key === 'Dec25_3' && mdR > 1225) parts.se = [];
    // "Infra Octavam Epiphaniae, omnia fiant sicut in die, excepta Sequentia" (M39 p. 36)
    if (key === 'Epi' && mdR >= 107 && mdR <= 113) parts.se = [];
    if (d && cal60()) {
      // 1960 keeps no octave of the Epiphany or of the Ascension: the days after them are ferias. M65 p. 22: "Diebus ferialibus a 2
      // ad 5 ianuarii Missa dicitur ut die 1 ianuarii, sine Gloria, Alleluia, Credo et Communicantes proprio, cum oratione propria";
      // p. 25: "Diebus ferialibus a 7 ad 12 ianuarii ... Missa de festo Epiphaniae ... sine Gloria, Alleluia, Credo et Communicantes
      // proprio"; p. 184: from the Friday after the Ascension "dicitur Missa de festo Ascensionis, sine Gloria, secundo versu
      // alleluiatico, Credo et Communicantes proprio" (= M39 XIII.6 and XVII, for a feria)
      if ((key === 'Jan1' && mdR >= 102 && mdR <= 105) || (key === 'Epi' && mdR >= 107 && mdR <= 113)) parts.al = [];
      var fA0 = diffDays(d, easter(d.getFullYear()));
      if (key === 'Asc' && fA0 >= 40 && fA0 <= 47) parts.al = parts.al.slice(0, 1);
    }
    // Tempore Ascensionis (Ascension to the Vigil of Pentecost) the second Alleluia is the one the Missal gives for it
    // ascAl: the Ascension verse out of the list the data gives for it. The list is [Ascension verse] (M2 fixes, 2 Dec) but
    // a rebuild (tools/g28/apply.py) may bring back [the Mass's own Alleluia, Ascension verse]: taking the first item would
    // then sing the Mass's own verse twice. So take the last item that is not the Mass's own (first) Alleluia; else the last.
    var ascAl = function (list, own) {
      for (var i = list.length - 1; i >= 0; i--) if (!own || String(list[i].id) !== String(own.id)) return Object.assign({}, list[i]);
      return Object.assign({}, list[list.length - 1]);
    };
    if (!temporal && s === 'pasch' && se.asc && se.asc.al && se.asc.al.length && parts.al.length > 1 && d) {
      var fA = diffDays(d, easter(d.getFullYear()));
      if (fA >= 39 && fA <= 48) parts.al = [parts.al[0], ascAl(se.asc.al, parts.al[0])];
    }
    if (key === 'C79s' && d && inAdvent(d)) {   // in Advent, its own form (M39 pp. 54*-56*; Graduale O.P. 1950 pp. 441, 23, 445)
      parts['in'] = [{id: 5489}]; parts.gr = [{id: 6394}]; parts.al = [{id: 6155}]; parts.tr = []; parts.of = [{id: 4781}]; parts.co = [{id: 6887}];
    } else if (key === 'C79s' && d) {
      var md = (d.getMonth() + 1) * 100 + d.getDate(), fE = diffDays(d, easter(d.getFullYear()));
      if (md >= 1225 || md <= 202) { parts.of = [{id: 8151}]; parts.co = [{id: 7543}]; }       // a Nativitate usque ad Purificationem
      if (fE >= 39 && fE <= 48 && parts.al.length > 1) parts.al = [parts.al[0], {id: 5526}];  // tempore Ascensionis
    }
    if (isEmber(key) && !/^Pent0/.test(key)) parts.al = [];
    // 1960: the second Sunday after Pentecost is within no octave (the calendar has none of Corpus Christi): no Sequence, on it or on
    // its ferias (Missale O.P. 1965, p. 203: "Dominica II post Pentecosten", without one). 1939: "Sequentia Lauda Sion" (M39 p. 262)
    if (key === 'Pent2' && cal60()) parts.se = [];
    if (isVigil(key) && !/^(Jan5a|AscVig)$/.test(key) && !(key === 'Dec24' && (!d || d.getDay() === 0))) parts.al = [];   // Dec24: "Si Dominica fuerit. Alleluia" (Graduale O.P. 1950, p. 24, read on the page image; the Missal of 1939 the same)
    // (by its key: the word alone took the Alleluia from Blessed Innocent V, 22 June, too; 25 Dec 2026)
    if (key === 'S1228' && d && d.getDay() !== 0 && !(d.getMonth() === 0 && d.getDate() === 4)) parts.al = [];   // the octave day, 4 Jan.: "cum Gloria et Alleluia" (Ordo 1944)
    var vp = votivePA(key);
    if (vp) {
      if (vp['in']) parts['in'] = [{id: vp['in']}];
      if (vp.inText) parts['in'] = [{id: null, vtext: vp.inText, vnote: 'The Introit of this votive Mass, as the Missale O.P. (1939) prints it (' + vp.pg + '); no Dominican book prints its melody, so the text is given without notes.'}];
      if (vp.inLent && s === 'lent') parts['in'] = [{id: vp.inLent}];
      if (vp.grAnnum && s !== 'pasch' && !parts.gr.length) parts.gr = [{id: vp.grAnnum}];
      if (vp.seq && parts.se.length) parts.se = [{id: vp.seq}];
      // a feast's own votive form (masses.js "vot", read on its page; C3, 2 Dec.): "In Missis votivis" the Tract after
      // Septuagesima, the Alleluias of Paschaltide (and of the Ascension), the Gradual and Alleluia outside it, the Offertory
      // and Communion of Paschaltide; the Sequence omitted where the page says so
      var cp = function (a) { return a.map(function (x) { return Object.assign({}, x); }); };
      if (vp.lent && s === 'lent') { parts.al = []; parts.tr = cp(vp.lent); parts.se = []; }
      if (vp.pasch && s === 'pasch') { parts.gr = []; parts.tr = []; parts.al = cp(vp.pasch); }
      if (vp.asc && vp.asc.length && s === 'pasch' && d && parts.al.length > 1) { var fV = diffDays(d, easter(d.getFullYear())); if (fV >= 39 && fV <= 48) parts.al = [parts.al[0], ascAl(vp.asc, parts.al[0])]; }   // as above (ascAl)
      if (vp.paschParts && s === 'pasch') ['in', 'of', 'co'].forEach(function (p) { if (vp.paschParts[p]) parts[p] = cp(vp.paschParts[p]); });
      if (vp.annum && s !== 'pasch' && s !== 'lent') ['gr', 'al'].forEach(function (p) { if (vp.annum[p]) parts[p] = cp(vp.annum[p]); });
      if (vp.noSe) parts.se = [];
    }
    return parts;
  }
  // 1939: Masses said "ex voto vel devotione per annum" in a form of their own (Joseph's ruling, 27 Nov 23:00: a selector).
  // S0709, M39 p. 492: "Quando celebratur de SS. Joanne et sociis ex voto vel devotione per annum, Officium erit ut supra, excepto
  // Credo" (Tract Qui seminant, the Paschal Alleluias: masses.js season sets); S0722, p. 503: "Quando per anni circulum celebratur
  // de S. Maria Magdalena ex voto, vel devotione: Officium Ps. 44 Dilexisti ... Reliqua dicuntur ut supra, excepto Credo";
  // S0830, p. 547: "Quando celebratur de beata Rosa ex voto, vel devotione per annum: Officium Ps. 44 Dilexisti ... Omittitur
  // Credo". A private votive Mass follows the rite of the day for the Gloria (Rubr. IX.2: "Missae votivae privatae ...
  // conformantur ritui diei, de quo factum est Officium").
  // Every Mass the Missal gives a rubric "Quando celebratur de ... ex voto vel devotione (per annum)" (each read on its page);
  // the season sets of masses.js already give the chants "pro varietate temporum" (Tract infra Septuag., Alleluias T. P.):
  // S0123 p. 362 "omnia ... sicut in festo, excepto Credo. Et in Postcommunione loco solemnitas dicitur commemoratio";
  // S0213 pp. 383-384, S0405 p. 410, S0430 p. 425, S0505 p. 433, S0510 p. 440, S0817 p. 534, S1009 p. 588, S1115 p. 623,
  // S1002 p. 579: "omnia ... ut supra, excepto Credo" (S0505, S0510: "et extra tempus Paschale Alleluia [omisso] in Officio,
  // Offertorio, et Communione", as seasonalGabc does); S0307 p. 393 (extra Septuag. et T. P. Gr. Os justi, Alleluia O radiosum,
  // the feast's own set) "Et in Secreta, loco Solemnitate, dicatur Commemoratione"; S0420 p. 415 "Officium Ps. 44 Dilexisti";
  // S0424 p. 417 "Officium Cant. 3 Egredimini ... In Postcommunione loco solemnia, dicitur commemorationem" (no Dominican
  // melody of this Introit: its text); S0429 pp. 422-423 "si fuerit extra tempus Paschale, dicatur Officium Protexisti me,
  // Deus, ut supra, omissis Alleluia. Extra Temp. Pasch. Ps. 20 Posuisti ... Infra Septuagesimam Officium Ps. 63 Laetabitur"
  var VPA = {S0709: {pg: 'p. 492'}, S0722: {pg: 'p. 503', 'in': 5384}, S0830: {pg: 'p. 547', 'in': 5384},
    S0123: {pg: 'p. 362', pc: ['celebráta solémnitas', 'celebráta commemorátio']}, S0213: {pg: 'pp. 383-384'}, S0405: {pg: 'p. 410'},
    S0430: {pg: 'p. 425'}, S0505: {pg: 'p. 433'}, S0510: {pg: 'p. 440'}, S0817: {pg: 'p. 534'}, S1002: {pg: 'p. 579'}, S1009: {pg: 'p. 588'},
    S1115: {pg: 'p. 623'}, S0307: {pg: 'p. 393', se: ['solemnitáte', 'commemoratióne']}, S0420: {pg: 'p. 415', 'in': 5384},
    S0424: {pg: 'p. 417', pc: ['cuius solémnia recensémus', 'cuius commemoratiónem recensémus'],
      inText: 'Egredímini et vidéte fíliæ Sion, regem Salomónem in diadémate, quo coronávit eum mater sua, parans crucem Salvatóri suo. T. P. Allelúia, allelúia. ℣. Ps. 8 Glória et honóre coronásti eum, Dómine: et constituísti eum super ópera mánuum tuárum. Glória Patri.'},
    S0429: {pg: 'pp. 422-423', grAnnum: 6960, inLent: 6411},
    // S0804, p. 518: "Missa votiva per annum, pag. 64*" (De S. Dominico P. N., pp. 64*-66*: the Sequence only from "Laudes ergo";
    // T. P. Christus resurgens, T. Ascens. Ascendens: masses.js season sets; also the Tuesday votive Mass C64dom)
    S0804: {pg: 'pp. 518, 64*-66*', seq: 'op-g50-laudes-ergo'}};
  // 1939: a Mass with its own Collect, Secret and Postcommunion in Paschaltide (orations.js "tp"; the votive Mass of the
  // Holy Cross, M39 pp. 51*-53*: "Extra Tempus Paschale ... Tempore Paschali")
  // Advent: from the first Sunday of Advent to the 24th of December
  function inAdvent(d) {
    if (!d) return false;
    var y = d.getFullYear(), x25 = new Date(y, 11, 25), a1 = new Date(y, 11, 25 - (x25.getDay() || 7) - 21), t = new Date(y, d.getMonth(), d.getDate());
    return t >= a1 && t < x25;
  }
  // Our Lady on Saturday in Advent (Joseph, 5 Dec 2026: the site gave "Salve sancta parens" in Advent): the Missale O.P. (1939)
  // prints its own form, pp. 54*-56* ("De sancta Maria in Sabbato ... In Adventu"): Officium Rorate, Oratio Deus qui de beatae
  // Mariae, Lectio Isaiae 7, Responsorium In sole posuit, Alleluia Virga Jesse, Evangelium Missus est (Luc. 1), Offertorium
  // Ave Maria ... et benedictus fructus ventris tui, Secreta In mentibus, Praefatio de B. M. V. Et te in veneratione, Communio
  // Ecce virgo, Postcommunio Gratiam tuam; the English after the St Dominic Missal (1959), pp. 1244-1247
  var C79_ADV = {
    or: ['Deus, qui de beátæ Maríæ Vírginis útero, Verbum tuum, Angelo nuntiánte, carnem suscípere voluísti: præsta supplícibus tuis; ut qui vere eam Genetrícem Dei crédimus, ejus apud te intercessiónibus adjuvémur. Per eúmdem Dóminum nostrum Iesum Christum Fílium tuum, qui tecum vivit et regnat in unitáte Spíritus Sancti Deus: per ómnia sǽcula sæculórum.',
      'O God, who willed that Your Word, at the tidings of an angel, should take flesh in the womb of the blessed virgin Mary; grant to us who beseech You, that we who truly believe her to be the mother of God, may be helped by her prayers to You: through the same Jesus Christ our Lord, Your Son, who lives and reigns with You in the unity of the Holy Spirit, God, forever and ever.'],
    se: ['In méntibus nostris, quǽsumus Dómine, veræ fídei sacraménta confírma: ut qui concéptum de Vírgine, Deum verum et hóminem confitémur; per ejus salutíferæ resurrectiónis poténtiam, ad ætérnam mereámur perveníre lætítiam. Per eúmdem Dóminum nostrum Iesum Christum Fílium tuum, qui tecum vivit et regnat in unitáte Spíritus Sancti Deus: per ómnia sǽcula sæculórum.',
      'Strengthen our minds, we beseech You, O Lord, in the mysteries of the true faith, so that confessing Him, who was conceived of a virgin, to be true God and true man, we may, by the power of His saving resurrection, deserve to arrive at everlasting joy: through the same Jesus Christ our Lord, Your Son, who lives and reigns with You in the unity of the Holy Spirit, God, forever and ever.'],
    pc: ['Grátiam tuam, quǽsumus Dómine, méntibus nostris infúnde: ut qui, Angelo nuntiánte, Christi Fílii tui incarnatiónem cognóvimus; per passiónem ejus et crucem, ad resurrectiónis glóriam perducámur. Per eúmdem Dóminum nostrum Iesum Christum Fílium tuum, qui tecum vivit et regnat in unitáte Spíritus Sancti Deus: per ómnia sǽcula sæculórum.',
      'Pour forth, we beseech You, O Lord, Your grace into our minds; that we, who have known the incarnation of Christ Your Son by the message of an Angel, may by His passion and cross be brought to the glory of His resurrection: through the same Jesus Christ our Lord, Your Son, who lives and reigns with You in the unity of the Holy Spirit, God, forever and ever.']};
  // from Christmas to the Purification, the second form (M39 pp. 56*-57*: "II. A Nativitate Domini usque ad Purificationem":
  // Oratio Deus qui salutis aeternae, Secreta Muneribus nostris, Postcommunio Haec nos communio); English as in the
  // Orationes ad diversa (data/addiv.js bvmNat)
  var C79_NAT = {
    or: ['Deus, qui salútis ætérnæ, beátæ Maríæ virginitáte fecúnda, humáno géneri prǽmia præstitísti: tríbue quǽsumus, ut ipsam pro nobis intercédere sentiámus; per quam merúimus auctórem vitæ suscípere, Dóminum nostrum Iesum Christum Fílium tuum; qui tecum vivit et regnat in unitáte Spíritus Sancti Deus: per ómnia sǽcula sæculórum.', 'O God, who by the fruitful virginity of blessed Mary have bestowed on mankind the rewards of eternal salvation, grant, we beseech You, that we may feel her intercession for us, through whom we were found worthy to receive the Author of life, our Lord Jesus Christ, Your Son, who lives and reigns with You in the unity of the Holy Spirit, God, world without end.'],
    se: ['Munéribus nostris, quǽsumus Dómine, precibúsque suscéptis, intercedénte beáta Dei genitríce María, et cæléstibus nos munda mystériis, et cleménter exáudi. Per Dóminum nostrum Iesum Christum Fílium tuum; qui tecum vivit et regnat in unitáte Spíritus Sancti Deus: per ómnia sǽcula sæculórum.', 'Having received our gifts and prayers, O Lord, we beseech You, through the intercession of the blessed Mary, Mother of God, to cleanse us by these heavenly mysteries and mercifully to hear us: through our Lord Jesus Christ, Your Son, who lives and reigns with You in the unity of the Holy Spirit, God, forever and ever.'],
    pc: ['Hæc nos commúnio, Dómine, purget a crímine; et intercedénte beáta Vírgine Dei genitríce María, cæléstis remédii fáciat esse consórtes. Per eúndem Dóminum nostrum Iesum Christum Fílium tuum, qui tecum vivit et regnat in unitáte Spíritus Sancti Deus: per ómnia sǽcula sæculórum.', 'May this communion, O Lord, cleanse us from crime, and by the intercession of the blessed virgin Mary, mother of God, make us partakers of the heavenly remedy: through the same Jesus Christ our Lord, Your Son, who lives and reigns with You in the unity of the Holy Spirit, God, forever and ever.']
  };
  function inNatBVM(d) { if (!d) return false; var md = (d.getMonth() + 1) * 100 + d.getDate(); return md >= 1225 || md <= 202; }
  // the name of a Mass that depends on the date or the calendar: [Latin, English] or null
  function dateTitle(key, d) {
    // 1960 has no octave of Corpus Christi (Missale O.P. 1965, p. 203)
    // 1960 counts the Sundays from the feasts themselves, as the Today page names them (js/mrank60.js); 1939 counts them from their octaves (js/cal.js)
    if (cal60()) {
      if (key === 'Jan1') return ['Octava Nativitatis Domini', 'Octave Day of Christmas'];   // R. 60, 84 n. 5; 1939 keeps "In Circumcisione Domini"
      if (key === 'Pasc6') return ['Dominica post Ascensionem', 'Sunday after the Ascension'];
      var ROM60 = function (n) { return ['', 'X', 'XX'][Math.floor(n / 10)] + ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX'][n % 10]; };
      var q60 = /^(Epi)([2-6])$/.exec(key) || /^(Pasc)([2-5])$/.exec(key) || /^(Pent)([2-9]|1\d|2[0-3])$/.exec(key), n60 = q60 && +q60[2], w60 = q60 ? q60[1] : 'Pent';
      if (!q60 && /^(Epi\dr|Pent24)$/.test(key) && d) {   // the Sundays of the Epiphany resumed, and the last: numbered on from Pentecost
        n60 = Math.floor((diffDays(d, easter(d.getFullYear())) - 49) / 7);
      }
      if (n60) return ['Dominica ' + ROM60(n60) + {Epi: ' post Epiphaniam', Pasc: ' post Pascha', Pent: ' post Pentecosten'}[w60],
        n60 + (n60 > 10 && n60 < 14 ? 'th' : ['th', 'st', 'nd', 'rd'][n60 % 10] || 'th') + ' Sunday after ' + {Epi: 'Epiphany', Pasc: 'Easter', Pent: 'Pentecost'}[w60]];
    }
    if (key === 'Dec25_3' && d && d.getMonth() === 11 && d.getDate() > 25) return ['Die infra Octavam Nativitatis Domini', 'Day within the Octave of Christmas'];   // M39 p. 28
    return null;
  }
  function feria25Jan(d) { return !!d && cal60() && d.getMonth() === 0 && d.getDate() >= 2 && d.getDate() <= 5; }
  function seasonOrations() {
    var m79 = D.masses && D.masses.C79s, o79 = window.ORATIONS && ORATIONS.C79s;
    if (m79 && state.key === 'C79s') {
      var adv = inAdvent(state.date);
      if (!m79.base) m79.base = {title: m79.title, en: m79.en, name_en: m79.name_en};
      m79.title = adv ? 'Missa votiva de B. Maria Virgine (Rorate)' : m79.base.title;
      m79.en = adv ? 'Votive Mass of Our Lady in Advent (Rorate)' : m79.base.en;
      if (o79) {
        if (!o79.base79) o79.base79 = {or: o79.or, se: o79.se, pc: o79.pc, src: o79.src, en_src: o79.en_src};
        var nat = !adv && inNatBVM(state.date);
        ['or', 'se', 'pc'].forEach(function (k) { o79[k] = adv ? C79_ADV[k] : nat ? C79_NAT[k] : o79.base79[k]; });
        o79.src = adv ? 'Missale O.P. (1939), pp. 54*-56* (De sancta Maria in Sabbato, I: in Adventu)' : nat ? 'Missale O.P. (1939), pp. 56*-57* (De sancta Maria in Sabbato, II: a Nativitate Domini usque ad Purificationem)' : o79.base79.src;
        o79.en_src = adv ? {or: 'dm', se: 'dm', pc: 'dc'} : nat ? {or: 'dm', se: 'ai', pc: 'dc'} : o79.base79.en_src;
      }
    }
    // the names that depend on the date or the calendar, as titlesOf gives them
    Object.keys(D.masses || {}).filter(function (k) { return /^(Jan1|Epi[2-6]r?|Pasc[2-6]|Pent\d+|Dec25_3)$/.test(k); }).forEach(function (k) {
      var m2 = D.masses && D.masses[k]; if (!m2) return;
      if (!m2.base) m2.base = {title: m2.title, en: m2.en, name_en: m2.name_en};
      var t2 = state.key === k ? dateTitle(k, state.date) : null;
      m2.title = t2 ? t2[0] : m2.base.title; m2.en = t2 ? t2[1] : m2.base.en;
    });
    // 1960, the ferias from 2 to 5 January: the Mass of 1 January "cum oratione propria" (M65 pp. 21-22, "Diebus ferialibus a 2 ad 5
    // ianuarii": Oratio Deus qui salutis, Secreta Muneribus nostris "Per eundem", Postcommunio Haec nos communio)
    var oJ = window.ORATIONS && ORATIONS.Jan1;
    if (oJ && state.key === 'Jan1') {
      if (!oJ.baseJ) oJ.baseJ = {or: oJ.or, se: oJ.se, pc: oJ.pc, src: oJ.src, en_src: oJ.en_src};
      var fJ = feria25Jan(state.date);
      ['or', 'se', 'pc'].forEach(function (k) { oJ[k] = fJ ? C79_NAT[k] : oJ.baseJ[k]; });
      if (fJ) oJ.se = [C79_NAT.se[0].replace('Per Dóminum nostrum', 'Per eúndem Dóminum nostrum'), C79_NAT.se[1].replace(/through our Lord Jesus Christ/, 'through the same Jesus Christ our Lord')];
      oJ.src = fJ ? 'Missale O.P. (1965), pp. 21-22 ("Diebus ferialibus a 2 ad 5 ianuarii")' : oJ.baseJ.src;
      oJ.en_src = fJ ? {or: 'dm', se: 'ai', pc: 'dc'} : oJ.baseJ.en_src;
    }
    var x = window.ORATIONS && ORATIONS[state.key]; if (!x || !x.tp) return;
    if (!x.base) x.base = {or: x.or, se: x.se, pc: x.pc, en_src: x.en_src};
    var tp = paschal(); ['or', 'se', 'pc'].forEach(function (k) { x[k] = tp && x.tp[k] ? x.tp[k] : x.base[k]; });
    x.en_src = tp && x.tp.en_src ? x.tp.en_src : x.base.en_src;   // the Paschal prayers have their own source line
  }
  // 1960, R. 429: "In Missis conventualibus semper dici debent omnes lectiones cum suis orationibus et versibus; in ceteris
  // Missis ... dici potest tantum prima oratio ... et prima lectio cum suis versibus, deinde ... secunda oratio (quae sabbato
  // Quatuor Temporum mensis septembris est ordine quarta), quam sequitur memoria forte occurrens, et, omissis sequentibus
  // lectionibus cum suis versibus et orationibus, statim subiungitur ultima lectio seu Epistola cum sequenti tractu vel Alleluia"
  var EMBSAT = /^(Adv3s|Quad1s|Pent0s|EmbSatSept)$/;
  // not offered (Joseph, RULINGS.md 3 Dec 2026 17:07: 1960 = the calendar and missing prayers only; the Missal of 1939 reads
  // every lesson of the Ember Saturday at every Mass)
  function short429ok() { return false && cal60() && !!state.date && EMBSAT.test(state.key) && !HWP; }
  function short429() { return short429ok() && state.short === '1'; }
  // the votive form of a Mass: VPA above, or a feast's own "In Missis votivis" form in masses.js "vot" (C3, 2 Dec.)
  function vpaOf(key) { return VPA[key] || (D.masses[key] && D.masses[key].vot) || null; }
  function votivePA(key) { return state.vot === '1' ? vpaOf(key) : null; }
  function isTemporal(key) { return D.sections[0].items.indexOf(key) >= 0; }

  // ---------------------------------------------------------------- liturgical colour and class
  var COLORS = {white: '#ffffff', red: '#b3313d', green: '#5f8f5f', violet: '#6a3d8f', rose: '#d98aa6', black: '#111111'};
  var COLOR_LA = {white: 'White', red: 'Red', green: 'Green', violet: 'Violet', rose: 'Rose', black: 'Black'};
  function massColor(key, d) {
    var dd = d || state.date, d0IsSunday = function () { return !dd || dd.getDay() === 0; };
    var m = D.masses[key], t = clean(m.title || '').replace(/^\d+ [A-Za-z.]+ — /, '') + ' ' + clean(m.en || '').replace(/^[A-Za-z]+ \d+ — /, '');
    // rose: 1960 only (M65 R. 122: "Paramenta coloris rosacei adhiberi possunt"); the 1939 Missal knows five colours, "Albo,
    // Rubeo, Viridi, Violaceo, et Nigro" (De coloribus, p. 56). The Ordo 1944 allows rose as an alternative ("Viol. vel Ros.",
    // 17 Dec. and Laetare): shown in the label (drawColor)
    // M65 R. 122 (131): "dominica III in Adventu et dominica IV in Quadragesima, sed in Officio et Missa diei dominici tantum":
    // not on the weekdays that repeat the Sunday's Mass
    if (/^(Adv3|Quad4)$/.test(key)) return cal60() && d0IsSunday() ? 'rose' : 'violet';
    // the octave day of the Holy Innocents is in red (Ordo O.P. 1944, 4 Jan.: Dies oct. SS. Innocentium, Rb.)
    if (key === 'S1228' && dd && !(dd.getMonth() === 11 && dd.getDate() === 28)) return 'red';
    // the Holy Innocents, 28 December: violet on a weekday, red on a Sunday, in the 1960 calendar as in that of 1939: M39, De coloribus,
    // pp. 56-57, n. 4 (violet) "In festo SS. Innocentium, extra Dominicam", n. 2 (red) "quando in Dominica evenerit"; so the Mass has no
    // Gloria and no Alleluia (XIII.6), one rule with its colour. 1960 takes only the day and its class (Joseph, RULINGS.md 3 Dec 2026
    // 17:07, 17:35); the Ordo of 2026 too prints 28 Dec. violet. (Red from 2 to 21 Dec. 2026, by M65 R. 116 d.)
    if (key === 'S1228' && cal60()) return d0IsSunday() ? 'red' : 'violet';
    if (!cal60()) { var c39 = color39(key, dd); if (c39) return c39; }
    if (m.color) return m.color;
    if (key === 'AscVig' && cal60()) return 'white';
    if (/Vigilia|Vigil of/.test(t) && !/Pasch|Pentecost|Nativ/.test(t)) return 'violet';
    if (/^(Adv|7a|6a|5a|Quad|EmbWed|EmbFri|EmbSat|Litaniis|Dec24)/.test(key) && !/^(Quad6h|Quad5f)$/.test(key)) return key === 'Quad6f' ? 'black' : 'violet';
    if (/^(Pent0|Pasc6s)/.test(key)) return 'red';
    if (/^(Pent1|Epi1)$/.test(key) && d0IsSunday()) return 'white';
    if (/^(Epi[1-6]|Pent\d)/.test(key) && !/^Pent0/.test(key)) return 'green';
    if (/Defunct|C114s|Mass for the Dead/.test(key + t)) return 'black';
    if (/Passione|Spiritu Sancto|C68s|C75s/.test(key + t)) return 'red';
    if (/\bMm?\.|Mart|Apost|Evang|Protomart|Innocent|Pretiosiss|Sanguin/.test(t) && !/Conversio|Cathedra|Ioannis Ap\. et Evang/.test(t)) return 'red';
    return 'white';
  }
  // 1939 only. Missale O.P. 1939, De coloribus (pp. 56-57): "1. Colore albo utimur a Vesperis Vigiliae Natalis Domini usque ad
  // Octavam Epiphaniae inclusive ... In festo Sanctissimae Trinitatis ... In omnibus festis B. Mariae Virginis ... Item per
  // Octavas praedictorum festorum, quando fit Missa de Octava, et in Dominicis infra Octavas solemnissimas occurrentibus,
  // quando in eis fit Officium de Dominica"; "4. Colore violaceo utimur ... In Missis Litaniarum, Rogationum".
  function color39(key, d) {
    var f = d ? diffDays(d, easter(d.getFullYear())) : null, sun = d && d.getDay() === 0;
    if (key === 'Jan5a') return 'white';                          // the Vigil of the Epiphany (Ordo 1944, 5 Jan.: Alb.)
    if (key === 'Quad5f') return 'white';                         // the Compassion of Our Lady, Totum Duplex (Ordo 1944, 31 Mar.: Alb.)
    // the Vigil of the Ascension, whose Mass carries the Rogations (M39 p. 233: "Feria quarta non fit Missa de Rogationibus,
    // sed sola Memoria in Missa Vigiliae concomitantis"; Ordo 1944, 17 May: Missa conv. de Vig. ... Viol.)
    if (key === 'AscVig') return 'violet';
    if (key === 'Pent1' && d && !sun && f >= 57 && f <= 59) return 'white';   // within the octave of the Trinity (Ordo 1944, 7 Jun.: Alb.)
    // the Sundays within the octaves of Corpus Christi and the Sacred Heart (Ordo 1944, 11 and 18 Jun.: Alb.)
    if (sun && ((key === 'Pent2' && f >= 61 && f <= 67) || (key === 'Pent3' && f >= 69 && f <= 75))) return 'white';
    return null;
  }
  // class of a day of the Proper of the Time (rubrics of 1960)
  function temporalClass(key, d) {
    if (key === 'Epi' && d && !(d.getMonth() === 0 && d.getDate() === 6)) return 4;
    if (key === 'Jan1' && d && !(d.getMonth() === 0 && d.getDate() === 1)) return 4;
    if (key === 'Nat2' && d && d.getDay() !== 0 && !(d.getMonth() === 0 && d.getDate() === 2)) return 4;
    if (/^Dec25/.test(key) && d) return d.getDate() === 25 ? 1 : 2;
    if (/^(Pasc1|Epi[1-6]|Pent\d+)$/.test(key) && d && d.getDay() !== 0) return 4;
    if (/^Adv[1-4]$/.test(key) && d && d.getDay() !== 0) return (d.getMonth() === 11 && d.getDate() >= 17) ? 2 : 3;
    if (/^(Adv[1-4]|Quad[1-6]|Pasc0|Pasc1|Pent0|Pent1|Pasc6s|Dec24|Dec25|Jan1|Epi|Asc|CorpusChristi|SCJ|ChristusRex|5aw)$/.test(key)) return 1;
    if (/^Quad6|^Pasc0|^Pent0/.test(key)) return 1;
    if (d && d.getDay() === 0) return 2;
    if (/^Adv/.test(key) && d && d.getMonth() === 11 && d.getDate() >= 17) return 2;
    if (/^(Adv3[wfs]|EmbWedSept|EmbFriSept|EmbSatSept|Quad1[wfs]|Pent0)/.test(key)) return 2;
    if (/^(7a|6a|5a)$/.test(key) && d && d.getDay() !== 0) return 4;   // ferias of Septuagesima to Quinquagesima week
    if (key === 'AscVig') return 2;
    if (/^(5a|Quad)/.test(key)) return 3;
    return 4;
  }
  // vigils of the II class (rubrics of 1960): St John the Baptist, Sts Peter and Paul, the Assumption
  var VIGIL_CLASS = {G494: 2, G502_3: 2, S0814: 2};
  function feastClass(key) { return VIGIL_CLASS[key] || {I: 1, II: 2, III: 3}[D.masses[key].rank] || 4; }
  // the Annunciation and St Joseph when impeded (rubrics of 1960, nn. 95-96): the Annunciation falling from Palm Sunday
  // to Low Sunday goes to the Monday after Low Sunday; St Joseph falling in Holy Week goes to the Saturday before Palm
  // Sunday; either falling on a Sunday of Lent goes to the Monday
  function feastDate(key, y) {
    var m = D.masses[key], d = new Date(y, m.month, m.day);
    if (key !== 'S0325' && key !== 'S0319') return d;
    var E = easter(y), f = diffDays(d, E);
    if (key === 'S0325' && f >= -7 && f <= 7) return addDays(E, 8);
    if (key === 'S0319' && f >= -7 && f <= -1) return addDays(E, -8);
    if (d.getDay() === 0) return addDays(d, 1);
    return d;
  }

  // ---------------------------------------------------------------- rubrics of the Mass
  // Missale O.P. (1939), Rubricae generales: IX (Gloria), XIII (Gradual, Alleluia, Tract, Sequence),
  // XIV (Credo), XVI (Ite missa est / Benedicamus Domino), XVII (Mass of a feria).
  // (also the resumed Sundays after the Epiphany, Epi3r-Epi6r, said again on the ferias of their week: "dicatur Missa praecedentis
  // Dominicae, omissis Gloria in excelsis et Credo, et uno Versu post Responsorium cum Alleluia", XVII; and the Masses of the I
  // Sunday after the Epiphany and after Pentecost, said only on the ferias: Missale O.P. 1965, pp. 27, 199-200)
  var SUNDAY_MASS = /^(Adv[1-4]|Epi[1-6]r?|EpiDom1|PentDom1|Pent\d+|Pasc[1-6]|7a|6a|5a|Nat1)$/;
  function ferialOnly(key) { return key === 'EpiDom1' || key === 'PentDom1'; }   // Masses never said on their Sunday
  function ferialUseOfSunday(key, d) { return ferialOnly(key) || !!(d && d.getDay() !== 0 && SUNDAY_MASS.test(key)); }
  function isRequiem(key) { return /^(C114s|S1102|S1113)$/.test(key) || /Defunct/.test(D.masses[key].title || ''); }
  function titleText(key) { var m = D.masses[key]; return clean(m.title || '') + ' ' + (m.name_en || '') + ' ' + clean(m.en || ''); }
  function isVigil(key) { return /Vigili|Vigil of|pridie/i.test(titleText(key)) && !/^(Pasc6s|Quad6s)$/.test(key); }
  function isEmber(key) { return /^(Adv3[wfs]|Quad1[wfs]|EmbWedSept|EmbFriSept|EmbSatSept|EmbSatSeptS|Pent0[wfs])$/.test(key); }
  function inSeptLent(d) { var E = easter(d.getFullYear()); return d >= addDays(E, -63) && d < addDays(E, -1); }
  // Gloria and Credo by the rubrics of 1960 followed by the Ordo O.P.: Gloria on Sundays outside Advent and
  // Septuagesima–Lent, on feasts of the I, II and III class and in the octaves, never on ferias, vigils or Ember days
  // (save Pentecost); Credo on Sundays, I class days, and II class feasts of Our Lord, Our Lady, the Apostles and Evangelists.
  // Missale O.P. 1939, Rubricae generales IX.2 (Gloria "quotiescumque in Officio ante Laudes dictum fuerit Te Deum", not in
  // the Masses of a vigil or of a feria with a Mass of its own; the resumed Sunday and private votives follow the day; the
  // Order's weekly votive Masses outside Septuagesima) and XIV (Credo: the list of days and feasts, and any Mass on a day of
  // Credo save Requiems and vigils), with the day as the Missal ranking engine (js/mrank.js) gives it
  var CREDO_FEAST = /B\. Mari(æ|ae) V(irg)?\.|B\. M\. V\.|Mari(æ|ae) ad Nives|Compassio|Apost|App\.|\bAp\.|Evang|Cathedra|ad Vincula|ante Portam Latinam|Barnab|Crucis|Coron(æ|ae) spine|Sanguinis|Transfigur|Arch(ang|\\.)|Michaelis|Angelorum Custod|S\. Joseph\b|S\. Mari(æ|ae) Magdalen|^(Translatio |Commemoratio )?S\. P\. N\. Dominici|^SS?\. .*O\. ?P\.|Catharin(æ|ae) Sen|^S\. P\. N\. Francisci|Eccl\. Doct|Omnium Sanctorum|Dedicatio|Thom(æ|ae) Aq|SS\. Nominis Jesu|Familiae|Famili(æ|ae) Jesu|Reliqui(æ|ae|arum)/;
  // (Reliquiarum: XIV "et in ipsa Ecclesia, ubi habetur Corpus, vel insignis Reliquia Sancti, de quo Missa celebratur": the feast
  // of the Relics kept in our churches, Ordo 1944, 31 Oct.: "2-a Missa conv. extra Chorum de festo (cum Gloria et Credo)")
  function credoDay(r, d) {
    var t = r.temporal, o = r.office, f = diffDays(d, easter(d.getFullYear())), md = (d.getMonth() + 1) * 100 + d.getDate();
    if (d.getDay() === 0) return true;
    if (md >= 1225 || md === 101 || (md >= 106 && md <= 113)) return true;   // the octaves of Christmas and the Epiphany
    if (f === -3 || (f >= 0 && f <= 7) || (f >= 39 && f <= 46) || (f >= 49 && f <= 56) || (f >= 60 && f <= 67) || (f >= 68 && f <= 75)) return true;
    if (o.kind === 'octday' && /^(G515)$/.test(o.key)) return true;   // the octave day of Sts Peter and Paul
    if ((o.kind === 'feast' || o.kind === 'tfeast') && /^Patron/.test(o.patron || '')) return true;   // XIV: "In singulis festis Patronorum loci"
    // the parents of Our Lady are not among the feasts of Our Lady (Ordo 1944, 26 Jul.: Missa sine Credo; 16 Aug.)
    return (o.kind === 'feast' || o.kind === 'tfeast') && CREDO_FEAST.test(o.title || '') && !/(Matris|Patris) B\. Mari/.test(o.title || '');
  }
  // the Te Deum (Breviarium S.O.P. 1924, Rubr. gen. § XV-XXVI): never on feasts of three lessons; on Simplex and Semiduplex
  // feasts and within simple octaves not from Septuagesima to Palm Sunday (Ordo 1944, 19 Feb. and 2 Mar.: Missa sine Gloria);
  // always on Duplex feasts and above and in solemn octaves
  function teDeumDay(r) {
    var t = r.temporal, o = r.office, sept = /^(sept|quad|pass)$/.test(t.season);
    // (the octave day of the Holy Innocents, of three lessons, has the Gloria: Ordo 1944, 4 Jan.)
    if (o.rank === 'Tres Lectiones' && o.kind !== 'octday') return false;
    if (/^(Semiduplex|Simplex)$/.test(o.rank) || (o.kind === 'octave' && o.pv <= 22)) return !sept;
    if (o.kind === 'feast' || o.kind === 'tfeast' || o.kind === 'octday' || o.kind === 'octave') return true;
    if (o.kind === 'bvmSat') return t.season !== 'sept';
    if (o.kind === 'vigil') return false;
    if (t.kind === 'sunday') return !/^(adv|sept|quad|pass)$/.test(t.season);
    if (t.key === 'Epi') return true;                                // the Epiphany, Totum Duplex I cl. (Ordo 1944, 6 Jan.)
    return /^(Pasc0|Pent0|Dec25)/.test(t.key);                    // the octaves of Easter and Pentecost, Christmas
  }
  function ownFeriaMass(key) {
    // (not Quad5f, the Compassion of Our lady, Totum Duplex: "Gloria in excelsis ... Credo", M39 pp. 313-314)
    return isVigil(key) || isEmber(key) && !/^Pent0/.test(key) || key === 'Litaniis' || /^(5a[whfs]|Quad[1-4][mtwhfs]|Quad5[mtwhs]|Quad5fe|Quad6[mtw])$/.test(key);
  }
  function rubricsOf(key, d) {
    // the restored Thursday of the Lord's Supper: "Credo non dicitur", "Loco Ite, missa est hodie dicitur Benedicámus Dómino" (Missale O.P. 1965, pp. 122-123)
    if (key === 'Quad6h' && state.hwr === '1959') return {gloria: true, credo: false, dismiss: 'ben'};
    if (isRequiem(key)) return {gloria: false, credo: false, dismiss: 'req', requiem: true};
    if (cal60() && d) { var r60 = rubrics60(key, d); if (r60) return r60; }
    if (d && window.OPMissalRank && votivePA(key)) {
      // the Order's weekly votive Mass (the Wednesday Mass of St Thomas): "dicuntur extra Septuagesimam cum Gloria" (V.1, p. 48);
      // else a private votive Mass by the rite of the day (IX.2)
      var dv = mr().day(d), gv = dv.masses.some(function (x) { return x.key === key && x.weeklyVotive; }) ? !inSeptLent(d) : teDeumDay(dv);
      return {gloria: gv, credo: false, dismiss: gv ? 'ite' : 'ben'};
    }
    if (d && window.OPMissalRank && !/^(Quad6[hfs]|Pasc6s|Dec24|Jan5a)$/.test(key)) {
      var r = mr().day(d), sec0 = (D.sections.filter(function (s) { return s.items.indexOf(key) >= 0; })[0] || {}).id;
      var said = r.masses.some(function (x) { return x.key === key; }) || r.temporal.keys.indexOf(key) >= 0;
      if (said) {
        var g0, c0;
        if (ownFeriaMass(key)) { g0 = false; c0 = false; }
        // the Title of the church of the house chosen (js/mrank.js houseTitle): XIV "In singulis festis ... Tituli Ecclesiarum nostrarum"
        // (also when the Title is the Office of the day, now ranked Totum Duplex I classis: Joseph, 2 Dec. evening)
        else if (r.houseTitle && r.houseTitle.key === key) { g0 = true; c0 = true; }
        else if (sec0 === 'votivae' && !r.masses.some(function (x) { return x.key === key && /Saturday/.test(x.label || ''); })) {
          // the Order's votive Masses of the week (Rubr. V.1): Gloria outside Septuagesima, except that of Christ the Priest
          // (the Friday Mass of the Holy Cross "feriali ritu", V.1: without Gloria)
          g0 = key !== 'C64s' && key !== 'C51cruc' && !(inSeptLent(d)); c0 = credoDay(r, d);
        } else { g0 = teDeumDay(r); c0 = credoDay(r, d); }
        // the Holy Innocents on a weekday: no Gloria (Ordo 1944, 28 Dec.: Missa sine Gloria ... dic. Credo ... Bened. Domino)
        // a violet Mass of the season (e.g. the Sunday's Mass resumed on Our Lady's Saturday) never has the Gloria
        if (isTemporal(key) && /^(Adv|7a|6a|5a|Quad)/.test(key) && key !== 'Quad5f') g0 = false;
        if (key === 'S1228' && d.getMonth() === 11 && d.getDate() === 28 && d.getDay() !== 0) g0 = false;
        return {gloria: g0, credo: c0, dismiss: g0 ? 'ite' : 'ben'};
      }
      // a private votive Mass chosen for the day (Rubr. V.2): Gloria by the rite of the day ("Missae votivae privatae ...
      // conformantur ritui diei, de quo factum est Officium", IX.2, p. 51; Missae votivae, p. 39*: "secundum ritum diei"), and
      // the Credo on a day of Credo (XIV, p. 54: "si aliqua Missa in die, qua cantari debet Credo occurrerit celebranda")
      if (!cal60() && sec0 === 'votivae' && votive39(d)) { var gp = teDeumDay(r); return {gloria: gp, credo: credoDay(r, d), dismiss: gp ? 'ite' : 'ben'}; }
    }
    var m = D.masses[key], t = titleText(key), sun = d ? d.getDay() === 0 : true, temporal = isTemporal(key);
    var sec = (D.sections.filter(function (s) { return s.items.indexOf(key) >= 0; })[0] || {}).id;
    if (isRequiem(key)) return {gloria: false, credo: false, dismiss: 'req', requiem: true};
    var md = d ? (d.getMonth() + 1) * 100 + d.getDate() : 0, g, c;
    if (temporal) {
      var penitential = /^(Adv|7a|6a|5a|Quad)/.test(key) || key === 'Dec24';
      var ferial = ferialUseOfSunday(key, d) || (key === 'Epi' && md !== 106) || (key === 'Jan1' && md && md !== 101) ||
                   (key === 'Nat2' && d && !sun && md !== 102);
      g = !penitential && !ferial && !isVigil(key) && !(isEmber(key) && !/^Pent0/.test(key)) && key !== 'Litaniis';
      if (/^(Quad6h|Quad6s|Pasc6s)$/.test(key)) g = true;
      if (key === 'Quad6f') g = false;
      c = sun || /^(Dec25_[12]|Pasc0[mtwhfs]?|Asc|Pasc6s|Pent0[mtwhfs]?|CorpusChristi|SCJ|ChristusRex)$/.test(key) ||
          (key === 'Dec25_3' && md === 1225) || (key === 'Jan1' && md === 101) || (key === 'Epi' && md === 106) || (key === 'Nat2' && (sun || md === 102));
      if (key === 'Nat2') { g = !!(sun || md === 102); }
      if (!cal60()) {
        // the Vigil of the Epiphany: "Gloria Patri. Gloria in excelsis" ... "Non dicitur Credo, nisi Dominica fuerit" (M39 pp. 31-32;
        // Ordo 1944, 5 Jan.); the Vigil of Pentecost: "Non dicatur Credo" (M39; Ordo 1944, 27 May: unica Oratio (non dic. Credo))
        if (key === 'Jan5a') g = true;
        if (key === 'Pasc6s') c = false;
      }
      if (/^(Quad6f|Quad6s)$/.test(key)) c = false;
      if (key === 'Quad6h') c = true;   // Rubr. XIV: Feria quinta in Cena Domini
    } else if (sec === 'votivae') {
      g = /Mari|Dominic|Thom|Sacrament|Corporis|Sacerdot/.test(t) && !(d && inSeptLent(d));
      c = false;
    } else {
      var cls = feastClass(key);
      g = !isVigil(key);
      c = !isVigil(key) && (sun || cls === 1 || /Apost|App\.|Evang/.test(t) ||
          (cls === 2 && /\bDomini\b|Christi|Iesu|Jesu|Crucis|Transfigur|Baptism|Mari[aæe]|B\. ?M\. ?V|Virginis Mari|Our Lady/.test(t)));
    }
    // Missale O.P. 1939, Rubricae generales XVI, 1: "Ite Missa est dicitur quotiescumque dictum est Gloria in excelsis. Et dum
    // non dicitur, ejus loco dicitur Benedicamus Domino" (Maundy Thursday: Ite Missa est, p. 166)
    return {gloria: g, credo: c, dismiss: g ? 'ite' : 'ben'};
  }

  // ---------------------------------------------------------------- the 1960 rubrics of the Mass (Missale O.P. 1965, Rubricae
  // generales Missalis, cited "R." with the O.P. number; tools/cal60/m65_rubricae_ocr.txt)
  var LORD60 = /\bDomini\b|Christi|Iesu|Jesu|Crucis|Transfigur|Baptism|Salvatoris|Familiae|Familiæ/;
  var APOST60 = /Apost|App\.|\bAp\.|Evangel|Cathedra|Barnab|Matthi|Marci|Lucae|Lucæ/;
  // The 1960 calendar: the Gloria, the Credo and the dismissal by the rules of the Missal of 1939 (Rubricae generales IX.2, XIV,
  // XVI.1; teDeumDay, credoDay above) applied to the day as the 1960 calendar gives it (Joseph, RULINGS.md 3 Dec 2026 17:07 and
  // 17:35, answer 11: "the 1960 Gloria, Credo and Ite/Benedicamus follow the 1939 rules applied to the 1960 day"). Where a
  // 1939 rule needs a rank the 1960 calendar lacks, the nearest 1960 class: a feast of the I, II or III class is taken as a
  // Duplex (the Te Deum, so the Gloria, in every season); a Memoria or the Mass of a commemorated saint as a Simplex (the Gloria
  // outside Septuagesima-Lent); the 1960 octaves are those of Christmas, Easter and Pentecost (the 1939 octaves of the
  // Epiphany, the Ascension, Corpus Christi and the Sacred Heart are not days of Credo in 1960, save their first day).
  // "Ite, missa est dicitur quotiescumque dictum est Gloria in excelsis. Et dum non dicitur, ejus loco dicitur Benedicamus
  // Domino" (XVI.1). (The earlier rules of M65 R. 393-394, 437-438, 471 are no longer used.)
  function teDeum60(r, d) {
    var o = r.office, t = r.temporal, sept = inSeptLent(d);
    if (o.kind === 'temporal') {
      if (t.kind === 'feast' || t.kind === 'octave') return true;
      if (t.kind === 'sunday') return t.season !== 'adv' && !sept;
      return false;                                        // ferias and vigils of the Time
    }
    if (o.kind === 'vigil') return false;
    if (o.kind === 'bvmSat') return !sept;
    if (o.kind === 'feast') return true;                   // I-III class (as Duplex)
    return !sept;                                          // a Memoria (as Simplex)
  }
  function credo60(r, d) {
    var t = r.temporal, o = r.office, f = diffDays(d, easter(d.getFullYear())), md = (d.getMonth() + 1) * 100 + d.getDate();
    if (d.getDay() === 0) return true;
    if (md >= 1225 || md === 101 || md === 106) return true;                       // the octave of Christmas; the Epiphany
    // the feasts of the Lord kept by the 1960 calendar as feasts of the Time (1939: c in rubricsOf; the Baptism, 13 Jan., in
    // place of the octave day of the Epiphany; the Holy Family; the Holy Name)
    if (o.kind === 'temporal' && t.kind === 'feast' && /^(Jan1|Nat2|Epi|Epi1|S0113|Asc|Pent1|CorpusChristi|SCJ|ChristusRex|Pasc0|Pent0|Dec25_3)$/.test(t.key)) return true;
    if (f === -3 || (f >= 0 && f <= 7) || f === 39 || (f >= 49 && f <= 56) || f === 60 || f === 68) return true;
    if (o.kind === 'feast' && /^Patron/.test(o.patron || '')) return true;          // XIV: "In singulis festis Patronorum loci"
    // the feast as the Missal of 1939 names it (its Kalendarium, data/kalendar39.js), for the list of XIV; else the 1960 title
    var tt = (o.key && title39(o.key)) || o.title || '';
    return o.kind === 'feast' && CREDO_FEAST.test(tt) && !/(Matris|Patris) B\. Mari/.test(tt);
  }
  var KALT39 = null;
  function title39(key) {
    if (!KALT39) { KALT39 = {}; var K = window.KAL39 || {}; Object.keys(K).forEach(function (md) { K[md].forEach(function (e) { if (e[2] && !KALT39[e[2]]) KALT39[e[2]] = e[0]; }); }); }
    return KALT39[key] || '';
  }
  function rubrics60(key, d) {
    var r = mr().day(d), o = r.office, t = r.temporal;
    if (/^Quad6[hfs]$/.test(key)) return null;                    // Holy Week in the rite of 1939 (Joseph, 29 Nov.)
    var said = r.masses.some(function (x) { return x.key === key; }) || r.temporal.keys.indexOf(key) >= 0 || key === o.key;
    var sec0 = (D.sections.filter(function (s) { return s.items.indexOf(key) >= 0; })[0] || {}).id, g, c;
    var weekly = sec0 === 'votivae' && !/^C79s$/.test(key);
    if (!said) {
      // a Mass not of the day (a private votive Mass; votive: 4 = the 1960 class of such a Mass, kept for the calendar): by the
      // rite of the day ("Missae votivae privatae ... conformantur ritui diei", IX.2, p. 51; p. 39*), the Credo on a day of
      // Credo (XIV), as the 1939 calendar does (rubricsOf, votive39)
      if (isTemporal(key) && !votivePA(key)) return null;
      g = teDeum60(r, d);
      c = credo60(r, d);
      return {gloria: !!g, credo: !!c, dismiss: g ? 'ite' : 'ben', votive: 4};
    }
    if (ownFeriaMass(key)) { g = false; c = false; }               // vigils, Ember days, Rogations, Lenten ferias (IX.2, XIV)
    else if (r.houseTitle && r.houseTitle.key === key) { g = true; c = true; }
    else if (weekly && !(o.kind === 'feast' && o.key === key)) { g = key !== 'C64s' && key !== 'C51cruc' && !inSeptLent(d); c = credo60(r, d); }
    else if (o.kind === 'bvmSat' && key === 'C79s') { g = !inSeptLent(d); c = credo60(r, d); }
    else if (key === o.key || (o.kind === 'temporal' && key === t.key)) { g = teDeum60(r, d); c = credo60(r, d); }
    else if (!isTemporal(key) && r.temporal.keys.indexOf(key) < 0) { g = !inSeptLent(d); c = credo60(r, d); }   // a commemorated saint's Mass (as Simplex)
    else { g = teDeum60(r, d); c = credo60(r, d); }
    // a violet Mass of the season never has the Gloria; the Holy Innocents on a weekday: no Gloria (Ordo 1944, 28 Dec.)
    if (isTemporal(key) && /^(Adv|7a|6a|5a|Quad)/.test(key) && key !== 'Quad5f') g = false;
    if (ferialUseOfSunday(key, d) || (key === 'Epi' && (d.getMonth() + 1) * 100 + d.getDate() !== 106) || (key === 'Jan1' && (d.getMonth() + 1) * 100 + d.getDate() !== 101)) g = false;
    if (key === 'S1228' && d.getMonth() === 11 && d.getDate() === 28 && d.getDay() !== 0) g = false;
    // the Vigil of Pentecost: "post Kyrie eleison, incipiat more solito Gloria in excelsis Deo" (M39 p. 241; private Masses, p. 242:
    // "Kyrie, et Gloria in excelsis Deo"; Ordo 1944, 27 May; M65 R. 393 c); "Non dicatur Credo" (M39 p. 242; Ordo 1944)
    if (key === 'Pasc6s') { g = true; c = false; }
    return {gloria: !!g, credo: !!c, dismiss: g ? 'ite' : 'ben'};
  }
  // R. 444-463: the Preface proper to the Mass, else of the Time, else the Common
  function preface60(key, d) {
    var m = D.masses[key]; if (!m || /^Quad6[hfs]$/.test(key)) return null;
    var f = diffDays(d, easter(d.getFullYear())), md = (d.getMonth() + 1) * 100 + d.getDate(), r = mr().day(d);
    if (key === 'S1112') return 'Dominico';                                          // R. 459: Omnium Sanctorum O.P.
    // R. 449 a: "in Missis tam festivis quam votivis ... de Passione Domini et instrumentis Passionis Domini": the Crown of Thorns, 24 April
    // (M65 p. 419, in its Mass: "Præfatio de sancta Cruce"; Ordo 2026)
    if (key === 'S0424') return 'Sancta Cruce';
    if (key === 'C79s' || /in Sabbato/.test(m.title || '')) return (md >= 1225 || md <= 202) ? 'Nativitate' : 'B. Maria Virgine';   // R. 446 a, 456
    // M65 R. 452 (491), p. xxi: "Præfatio de Ss.mo Corde Iesu dicitur in Missis festivis et votivis de Ss.mo Corde Iesu"
    // (1960: the votive Mass of the Sacred Heart takes that Preface all year, not the 1939 Nativity/Cross of M39 p. 45*)
    if (key === 'C44cor') return 'Corde Iesu';
    var mp = PREF39.hasOwnProperty(key) && !/^(Pasc2w)$/.test(key) ? PREF39[key] : m.pref;
    if (key === 'SCJ') return 'Corde Iesu';
    if (key === 'ChristusRex') return 'D. N. Iesu Christo';
    if (key === 'S1004') return 'Francisco';
    if (mp && PREFACES[mp]) return mp;
    // R. 455 a: "tamquam propria, in Missis de festo et votivis Ss.mae Trinitatis" (Trinity Sunday is of the I class, so b) misses it)
    if (key === 'Pent1' || key === 'C39trin') return 'SS. Trinitate';
    // of the Time (R. 446 b - 455)
    if (md >= 1225 || md <= 105) return 'Nativitate';
    // R. 447: "tamquam propria in Missis de festo Epiphaniae" (6 Jan. itself), and through its octave days
    if (md >= 106 && md <= 113) return 'Epiphania';
    if (f >= -46 && f <= -15) return 'Quadragesima';
    if (f >= -14 && f <= -4) return 'Sancta Cruce';
    if (f >= -1 && f <= 38) return 'Paschalis';
    // R. 451: "tamquam propria in festo Ascensionis Domini" (Easter + 39) and to the Vigil of Pentecost
    if (f >= 39 && f <= 47) return 'Ascensione';
    if (f >= 48 && f <= 55) return 'Spiritu Sancto';
    // R. 455 b: the Trinity on the Sundays of Advent and on all Sundays of the II class outside Christmastide and Paschaltide,
    // in the Mass of the Sunday
    if (d.getDay() === 0 && r.temporal.keys.indexOf(key) >= 0 && (r.temporal.season === 'adv' || r.temporal.cls === 'II')) return 'SS. Trinitate';
    return 'Communis';
  }

  // ---------------------------------------------------------------- the ring of the liturgical year
  function liturgicalYear(d) {
    var y = d.getFullYear();
    var adv = function (yy) { var n = new Date(yy, 11, 25); return addDays(n, -((n.getDay() || 7) + 21)); };
    var start = d >= adv(y) ? adv(y) : adv(y - 1), Y = start.getFullYear() + 1, E = easter(Y);
    var end = adv(Y);
    var seg = [
      ['Advent', start, new Date(Y - 1, 11, 25), 'violet'],
      ['Christmas', new Date(Y - 1, 11, 25), new Date(Y, 0, 14), 'white'],
      ['Epiphany', new Date(Y, 0, 14), addDays(E, -63), 'green'],
      ['Septuagesima', addDays(E, -63), addDays(E, -46), 'violet'],
      ['Lent', addDays(E, -46), E, 'violet'],
      ['Eastertide', E, addDays(E, 49), 'white'],
      ['Pentecost', addDays(E, 49), addDays(E, 56), 'red'],
      ['After Pentecost', addDays(E, 56), end, 'green']
    ];
    return {start: start, end: end, seg: seg, total: diffDays(end, start)};
  }
  var SVGNS = 'http://www.w3.org/2000/svg';
  function sv(tag, attrs, text) {
    var e = document.createElementNS(SVGNS, tag);
    Object.keys(attrs).forEach(function (k) { e.setAttribute(k, attrs[k]); });
    if (text != null) e.textContent = text;
    return e;
  }
  var WEEKDAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  // the day, in the side column
  function drawRing() {
    var d = state.date || new Date(), m = D.masses[state.key] || {};
    var today = diffDays(d, new Date()) === 0;
    var set = function (id, t) { var e = document.getElementById(id); if (e) e.textContent = t; };
    set('dayDate', WEEKDAYS[d.getDay()].slice(0, 3) + ' ' + d.getDate() + ' ' + MONTHS[d.getMonth()].slice(0, 3) + ' ' + d.getFullYear() + (today ? ' · Today' : ''));
    set('dayTitle', clean(m.title || '').replace(/^\d+ [A-Za-z.]+ — /, ''));
    set('daySub', m.name_en || clean(m.en || '').replace(/^[A-Z][a-z]{2} \d+ — /, ''));
    if (state.cal) state.cal.set(d);
  }
  function wrap(text, n) {
    var out = [], line = '';
    text.split(/\s+/).forEach(function (w) {
      if ((line + ' ' + w).trim().length > n && line) { out.push(line); line = w; } else line = (line + ' ' + w).trim();
    });
    if (line) out.push(line);
    return out;
  }
  // the rank shown by the colour, for a Mass among the Masses of its day (drawPills; also js/today.js)
  function rankLabelOf(key, rr) {
    if (!rr || !rr.alts.some(function (x) { return x.key === key; })) return '';
    var me = rr.alts.filter(function (x) { return x.key === key; })[0];
    return key === rr.day.office.key || (rr.day.office.kind === 'temporal' && key === rr.day.temporal.key) || !me.label ? dayRankLabel(rr.day) : me.label;
  }
  function drawPills() {
    var m = D.masses[state.key], box = $('#pills');
    if (!box || !m) return;
    var col = massColor(state.key, state.date);
    box.innerHTML = '';
    var dot = el('span', {class: 'dot' + (col === 'white' ? ' white' : ''), 'aria-hidden': 'true'});
    dot.style.background = COLORS[col];
    var bits = [COLOR_LA[col] + (!cal60() && /^(Adv3|Quad4)$/.test(state.key) && (!state.date || state.date.getDay() === 0) ? ' (or rose, Ordo 1944)' : '')], rr = state.date ? massesOf(state.date) : null;
    var lab = rankLabelOf(state.key, rr);
    if (lab) bits.push(lab);
    if (!isTemporal(state.key)) bits.push({annum: 'Per annum', lent: 'Septuagesima–Lent', pasch: 'Paschaltide'}[currentSeason()]);
    box.appendChild(dot);
    box.appendChild(document.createTextNode(bits.join(' · ')));
    drawDayAlts(rr);
  }
  // the Masses of one day side by side under its title, as the Hours stand on the Office page (25 Dec 2026: on a phone the Masses at
  // midnight and at dawn, and the second and third of All Souls, could be reached only through the Settings). The Masses are those
  // the rubrics of the day give (massesOf); the rule of each stands in the Settings, and here as the button's title.
  var MT = {Dec25_1: 'Midnight', Dec25_2: 'Dawn', Dec25_3: 'Day', S1102: 'First', S1102_2: 'Second', S1102_3: 'Third'};
  function massTab(m, i, d) {
    if (MT[m.key]) return MT[m.key];
    if (!i) return 'Of the day';
    if (/^C114/.test(m.key) || m.anniv) return 'For the dead';
    if (m.key === 'Litaniis') return 'Rogations';
    if (/^C79/.test(m.key)) return 'Our Lady';
    if (/Mass of the feria|: the feria/.test(m.label || '')) return 'Of the feria';
    if (/the Sunday|preceding Sunday/.test(m.label || '')) return 'Of the Sunday';
    var v = /^Votive: (.+)$/.exec(m.label || ''); if (v) return v[1];
    var t = (titlesOf(m.key, d).en || clean(D.masses[m.key].title)).replace(/^\d+ [A-Za-z.]+ — /, '').split(/[,(]/)[0].trim();
    return t.length > 26 ? t.slice(0, 25).trim() + '…' : t;
  }
  function drawMassTabs(mhead) {
    var rr = state.date ? massesOf(state.date) : null;
    if (!rr || rr.alts.length < 2 || !rr.alts.some(function (m) { return m.key === state.key; })) return;
    var names = rr.alts.map(function (m, i) { return [m.key, massTab(m, i, state.date), m.label || '']; });
    if (/^Dec25/.test(rr.win)) names.sort(function (a, b) { return a[0] < b[0] ? -1 : 1; });
    mhead.appendChild(el('nav', {class: 'mass-tabs hide-print', 'aria-label': 'The Masses of this day'}, names.map(function (n) {
      var on = n[0] === state.key, a = {type: 'button', class: 'mtab' + (on ? ' on' : ''), text: n[1], onclick: function () { if (n[0] !== state.key) { showMass(n[0]); markChips(n[0]); var b = document.querySelector('.mtab.on'); if (b) b.focus({preventScroll: true}); } }};
      if (on) a['aria-current'] = 'true'; if (n[2]) a.title = n[2];
      return el('button', a);
    })));
  }
  // the other Masses of the day, under the date: on the days of two conventual Masses, the Anniversaries, the Mass of an
  // impeded Sunday, and the Masses the Missal sets that this site does not have yet
  function drawDayAlts(rr) {
    var box = $('#dayAlts');
    if (!box) return;
    box.innerHTML = '';
    if (!rr) return;
    var others = rr.alts.filter(function (m) { return m.key !== state.key; });
    var bits = [];
    others.forEach(function (m) {
      bits.push(el('button', {type: 'button', class: 'da-link', onclick: function () { showMass(m.key); markChips(m.key); }},
        [(m.label ? m.label.replace(/^Conventual Mass: /, '') + ': ' : ''), el('span', {class: 'da-t', text: clean(m.anniv && m.title ? m.title : D.masses[m.key].title).replace(/^\d+ [A-Za-z.]+ — /, '')})]));
    });
    rr.missing.forEach(function (m) {
      bits.push(el('span', {class: 'da-miss', text: (m.label ? lackLabel(m.label) + ': ' : '') + (m.title || m.key || '') + ' (propers not available yet)'}));
    });
    if (bits.length) {
      box.appendChild(el('span', {class: 'da-h', text: 'Also today'}));
      bits.forEach(function (x) { box.appendChild(x); });
    }
    drawCal60Notes(box, rr.day);
  }
  // the 1960 calendar: what the Ordo of the year prints, the notes, and a switch where the Ordos and the rubrics disagree with
  // no clear answer (Joseph, 29 Nov. 2026)
  function drawCal60Notes(box, R) {
    if (!R) return;
    var c60 = R.calendar === 1960, wrap = el('div', {class: 'c60'});
    if (c60 && R.ordo) wrap.appendChild(el('p', {class: 'c60-ordo', text: 'Ordo ' + state.date.getFullYear() + ': ' + R.ordo.title + (R.ordo.memoriae.length ? ' · ' + R.ordo.memoriae.join(' · ') : '')}));
    if (c60) (R.notes || []).forEach(function (n) { wrap.appendChild(el('p', {class: 'c60-note', text: n})); });
    (R.unica || []).forEach(function (u) { wrap.appendChild(el('p', {class: 'c60-note', text: 'Today the Collect, Secret and Postcommunion take the prayer ' + u.label.replace(/\s*\([^()]*R\. \d+\)$/, '').replace(/^For /, 'for ') + ', under one conclusion (R. 406).'})); });
    if (R.requiem && c60) {   // the Masses for the dead allowed today (R. 357-387)
      var q = R.requiem;
      var row = function (name, rule, key, extra) {
        return {name: name, rule: rule, keys: [[key]], text: (rule.ok ? 'allowed' : 'not allowed, ' + rule.why) + (rule.ok && extra ? '. ' + extra : '') + (rule.ok ? ' (' + rule.why.replace(/^.*?(R\. [\d ,a-e-]+).*$/, '$1') + ')' : '') + '.'};
      };
      drawRulePanel(wrap, 'Masses for the dead today', [
        row('Funeral Mass (I class)', q.funeral, 'C114o', 'Not on the Dedication or Title of the church, nor the feast of the town\'s principal patron'),
        row('Day of death, after news of the death, final burial (II class)', q.second, 'C114o'),
        row('3rd, 7th and 30th day (III class)', q.third, 'C114t', 'With the proper prayers for those days (p. 116*)'),
        row('Anniversary, for one (III class)', q.third, 'C114a'),
        row('Anniversary, for several (III class)', q.third, 'C114a2'),
        row('Daily Requiem, "quotidiana" (IV class)', q.daily, 'C114s')],
        ['For a Pope, a Cardinal or a Bishop, the first Mass of All Souls with its own prayers (R. 358). One prayer only (R. 362); the Dies irae only in I class Masses, optional in the others (R. 363).' + (q.oneMass ? ' In a church with one Mass only, no Mass for the dead today: ' + q.oneMass + ' (R. 357 c).' : '')]);
    } else if (R.requiem) drawRulePanel(wrap, 'Masses for the dead today', requiemRows39(R.requiem), requiemNotes39(R.requiem));
    if (R.votive && c60) {   // the votive Masses allowed today (R. 273-353)
      var v = R.votive;
      var vrow = function (name, rule, extra) {
        return {name: name, rule: rule, text: (rule.ok ? 'allowed (' + rule.why + ')' + (extra ? '. ' + extra : '') : 'not allowed, ' + rule.why) + '.'};
      };
      drawRulePanel(wrap, 'Votive Masses today', [
        vrow('I class (consecration of a church, a Eucharistic congress, an extraordinary celebration by indult)', v.first, 'With Gloria and Credo (R. 297)'),
        vrow('II class (blessing of a church, the Rogations, Forty Hours, an external solemnity, a grave public cause, for the Propagation of the Faith, a Nuptial Mass…)', v.second, 'With Gloria unless violet; Credo only on a Sunday (R. 310)' + (v.second.ok && !v.second.sponsis ? '. Not the Nuptial Mass on a Sunday (R. 308)' : '')),
        vrow('III class (Christ the Priest on the first Thursday or Saturday, the Sacred Heart on the first Friday, the Immaculate Heart on the first Saturday, where the devotions are held)', v.third, 'With Gloria, without Credo (R. 350)'),
        vrow('IV class (any Mass allowed as votive, for a just cause)', v.fourth, 'No Gloria, no Credo; not of the same Person as the Office of a I or II class day (R. 284, 353)')],
        [v.conventual ? 'The conventual Mass today may instead be of the Memoria, of a Saint in the Martyrology, the votive Mass of the week, or another Mass allowed as votive (R. 259).' : '',
         'Votive Masses of the Blesseds only in the triduum within a year of the beatification (R. 279). The Sequence is omitted (R. 288).' + (v.oneMass ? ' In a church with one Mass only, no votive Mass today: ' + v.oneMass + ' (R. 293 b).' : '')]);
    } else if (R.votive) drawRulePanel(wrap, 'Votive Masses today', votiveRows39(R), votiveNotes39(R.votive));
    (R.disputes || []).forEach(function (x) {
      var sel = el('select', {'aria-label': x.label});
      x.options.forEach(function (o) { sel.appendChild(el('option', {value: o[0], text: o[1]})); });
      sel.value = x.value;
      sel.addEventListener('change', function () { CAL.pract[x.id] = sel.value; saveCal(); onDate(state.date); });
      wrap.appendChild(el('label', {class: 'c60-sw'}, [el('span', {text: x.label}), sel]));
    });
    if (wrap.childNodes.length) box.appendChild(wrap);
  }

  // the panels "Masses for the dead today" and "Votive Masses today", drawn alike in both calendars (Joseph, 2 Dec. 2026: "both
  // calendars, same features"). A row: {name, rule {ok, why, cite, q (the Missal's words), href (rubrics.html anchor)}, text,
  // keys [[Mass key or null, button label, 1 = its votive form "per annum"]]}
  function drawRulePanel(wrap, title, rows, notes) {
    var det = el('details', {class: 'c60-req'}), ul = el('ul');
    det.appendChild(el('summary', {text: title}));
    rows.forEach(function (x) {
      var r = x.rule; if (!r) return;
      var li = el('li', {}, [el('span', {class: r.ok ? 'c60-y' : 'c60-n', text: r.ok ? '✓ ' : '✗ '}), el('b', {text: x.name}), document.createTextNode(': ' + x.text.replace(/\.\.$/, '.') + ' ')]);
      if (r.ok) (x.keys || []).forEach(function (k) {
        if (k[0] && D.masses[k[0]]) li.appendChild(el('button', {type: 'button', class: 'da-link', text: k[1] || 'Open', onclick: function () { if (k[2]) openVotivePA(k[0]); else showMass(k[0]); }}));
        else if (k[0] === null || (k[0] && !D.masses[k[0]])) li.appendChild(el('span', {class: 'da-miss', text: (k[1] ? k[1] + ' ' : '') + '(propers not available yet)'}));
      });
      if (r.q || r.cite) {
        var src = el('span', {class: 'c60-src'});
        if (r.q) src.appendChild(el('i', {lang: 'la', text: '“' + r.q + '” '}));
        if (r.cite) src.appendChild(r.href ? el('a', {href: 'rubrics.html#' + r.href, text: r.cite}) : document.createTextNode(r.cite));
        li.appendChild(src);
      }
      ul.appendChild(li);
    });
    det.appendChild(ul);
    (notes || []).forEach(function (n) { if (n) det.appendChild(el('p', {class: 'c60-note', text: n})); });
    wrap.appendChild(det);
  }
  // a saint's Mass in its votive form "per annum" (VPA), said today
  function openVotivePA(key) {
    if (state.key !== key) { state.o2 = ''; state.o3 = ''; state.short = ''; }
    state.key = key; state.vot = '1'; showMass(key);
  }
  // 1939: Missale O.P. 1939, Rubricae generales VI (pp. 49-50), XII (p. 52), XIII.9 (p. 53); computed in js/mrank.js
  function requiemRows39(q) {
    var t = function (r, extra) { return r.ok ? 'allowed (' + r.why + ')' + (extra ? '. ' + extra : '') + '.' : 'not allowed, ' + r.why + '.'; };
    var rows = [];
    if (q.allSouls) rows.push({name: 'All Souls', rule: {ok: true, why: 'three Masses', cite: 'Rubr. gen. VI.1, p. 49', q: 'In Commemoratione Omnium Fidelium Defunctorum tres Missae pro Defunctis permittuntur.', href: 'tit-vi-1'},
      text: 'three Masses for the dead.', keys: [['S1102', 'I'], ['S1102_2', 'II'], ['S1102_3', 'III']]});
    if (q.anniversary) rows.push({name: 'The Order\'s Anniversary', rule: {ok: true, cite: 'Rubr. gen. VI.2, p. 49', q: 'Haec quatuor Anniversaria cantari possunt in Festis Totis Duplicibus communibus et infra', href: 'tit-vi-2'},
      text: (q.anniversary.title || '') + ', sung besides the conventual Mass of the day (or as the one conventual Mass for the dead).', keys: [[q.anniversary.key]]});
    rows.push({name: 'The week\'s conventual Mass for the dead', rule: q.weekly, text: q.weekly.ok ? 'today, in place of the conventual Mass of the day, the first day of the week not impeded.' : t(q.weekly).replace(/^not allowed, /, 'not today: '), keys: [['C114s']]});
    rows.push({name: 'Funeral Mass', rule: q.funeral, text: t(q.funeral), keys: [[q.allSouls ? 'S1102' : 'C114o']]});
    rows.push({name: 'Private Masses on the day of the funeral', rule: q.funeralPriv, text: t(q.funeralPriv), keys: [['C114o']]});
    // XII.3 (p. 53): "In die tertio, septimo, et trigesimo depositionis Defuncti, si fuerit Papa, vel Episcopus, vel Sacerdos, Oratio
    // erit ut pro die obitus num. 2 notatum est. Si vero alius fuerit vel alia, Oratio erit Quaesumus Domine, ut animae" (the Mass
    // of p. 116*, C114t)
    rows.push({name: '3rd, 7th and 30th day; after the news of the death', rule: q.third, text: t(q.third, 'On the 3rd, 7th and 30th day the prayers Quǽsumus, Dómine, ut ánimæ (p. 116*); for a Pope, a bishop or a priest the prayer of the day of death (XII.2-3, pp. 52-53); after the news of the death, the Mass of the day of death'), keys: [['C114t', '3rd, 7th, 30th day'], ['C114o', 'Day of death']]});
    rows.push({name: 'Anniversary of the death or burial', rule: q.third, text: t(q.third), keys: [['C114a', 'For one'], ['C114a2', 'For several']]});
    rows.push({name: 'Founded anniversary; the yearly Mass for the dead of a society (sung)', rule: q.founded, text: t(q.founded), keys: [['C114a', 'For one'], ['C114a2', 'For several']]});
    if (q.soulsOctave) rows.push({name: 'Within the eight days of All Souls (sung)', rule: q.soulsOctave, text: t(q.soulsOctave)});
    rows.push({name: 'In the church or chapel of a cemetery', rule: q.cemetery, text: t(q.cemetery)});
    rows.push({name: 'Daily Mass for the dead, sung', rule: q.dailySung, text: t(q.dailySung), keys: [['C114s']]});
    rows.push({name: 'Daily Mass for the dead, read', rule: q.dailyLow, text: t(q.dailyLow), keys: [['C114s']]});
    return rows;
  }
  function requiemNotes39(q) {
    return ['One prayer in the Masses of nn. 3-7 and whenever the Mass for the dead is sung as a Duplex; three in the others (Rubr. gen. XII.1, p. 52). The Sequence in every Mass with one prayer and in the daily Masses sung and the conventual; in the other daily Masses read, as the celebrant chooses (XIII.9, p. 53).',
      'No Mass for the dead while the Blessed Sacrament is exposed, save the Masses of All Souls, nor where a conventual or parish Mass cannot otherwise be said (VI.9, p. 50).' + (q.oneMass ? ' In a church with one Mass only, none today: ' + q.oneMass + ' (VI.9).' : '')];
  }
  // 1939: Rubricae generales V (pp. 48-49), IX.2 (p. 51), X.1 g (p. 52), XIV (pp. 53-54); Missae votivae (p. 39*)
  function votiveRows39(R) {
    var v = R.votive, d = state.date, t = function (r, extra) { return r.ok ? 'allowed (' + r.why + ')' + (extra ? '. ' + extra : '') + '.' : 'not allowed, ' + r.why + '.'; };
    var g = teDeumDay(R), c = d ? credoDay(R, d) : false, rows = [], w = v.weekly, sept = v.septuagesima;
    var WK = {2: [['C64dom', 'St Dominic']], 3: [['S0307', 'St Thomas Aquinas', 1]], 4: [['C62s', 'Blessed Sacrament'], ['C64s', 'Christ the High Priest']],
      5: [['C51cruc', 'Holy Cross'], ['S0405', 'St Vincent Ferrer', 1]], 6: [['C79s', 'Our Lady']]};
    var wx = w.dow >= 2 && w.dow <= 4 ? (sept ? 'In Septuagesima without Gloria, with the Tract' : 'With Gloria and three Alleluias') + (w.dow === 2 ? ', and the Sequence' : '') + (w.dow === 4 ? '; that of Christ the Priest without Gloria' : '') + '; the feria is commemorated and the prayer of the season added (V.1; IX.2, p. 51; p. 39*)' : '';
    rows.push({name: 'The Order\'s votive Mass of the week (conventual)', rule: w, text: t(w, wx), keys: WK[w.dow] || []});
    rows.push({name: 'Private votive Mass, read', rule: v.privata, text: t(v.privata, 'Gloria and Credo by the rite of the day (IX.2; XIV; p. 39*: "secundum ritum diei"): today ' + (g ? 'with' : 'without') + ' Gloria, ' + (c ? 'with' : 'without') + ' Credo; the Office of the day is commemorated in the second place (X.1 g, p. 52). Choose it under "Votive Mass"')});
    // Joseph, 2 Dec. evening: the sung votive Mass (V.8) takes the Gloria as a private votive Mass does (IX.2, by the rite of the day)
    rows.push({name: 'Sung votive Mass (not for a grave cause)', rule: v.cantata, text: t(v.cantata, 'Gloria and Credo as in a private votive Mass, by the rite of the day (IX.2; XIV): today ' + (g ? 'with' : 'without') + ' Gloria, ' + (c ? 'with' : 'without') + ' Credo')});
    rows.push({name: 'Solemn votive Mass for a grave and public cause', rule: v.gravis, text: t(v.gravis, 'With Gloria even on a feria (IX.2, p. 51) and Credo (XIV, p. 54), one prayer (X.1, p. 52), the Preface in the solemn tone as on a Totum Duplex (XV.2, p. 54); not of the Mystery or Saint of the day\'s Office or Memoria (V.4)')});
    rows.push({name: 'Mass for the Bride and Bridegroom', rule: v.sponsis, text: t(v.sponsis), keys: [['C110s']]});
    if (v.cordis) rows.push({name: 'The Sacred Heart on the first Friday', rule: v.cordis, text: t(v.cordis, 'With Gloria, Credo and one prayer (p. 44*)')});
    return rows;
  }
  function votiveNotes39(v) {
    return ['No votive Mass of a Blessed not canonized; of the Mysteries of the Lord only those the Missal gives (p. 39*). None where a conventual Mass cannot otherwise be said (V.9, p. 49).' + (v.oneMass ? ' In a church with one Mass only, none today: ' + v.oneMass + ' (V.9).' : '')];
  }

  // ---------------------------------------------------------------- the page
  function occursOn(key, d) { var r = massesOf(d); return r.temp.indexOf(key) >= 0 || r.alts.some(function (m) { return m.key === key; }); }
  function nextDateOf(key) {
    var d0 = new Date(); d0.setHours(12, 0, 0, 0);
    for (var i = 0; i < 400; i++) { var d = addDays(d0, i); if (ferialOnly(key) ? massesOf(d).win === key : occursOn(key, d)) return d; }
    return null;
  }
  function showMass(key, over) {
    var m = D.masses[key];
    if (!m) return;
    if (state.key && state.key !== key) { state.kyp = {}; state.o2 = ''; state.o3 = ''; state.vot = ''; state.short = ''; }   // the priest's changes belong to the Mass they were made for
    state.key = key;
    state.edited = {};
    // a Mass picked from the list is shown for the next day it is said (a Sunday Mass on its Sunday, with its Alleluia
    // and its Preface), not for whatever day happens to be selected
    // 1960: a votive Mass picked on a IV class day is said on that day, as a votive of the IV class (R. 351-352)
    var votive4 = state.date && !isTemporal(key) && !occursOn(key, state.date) && (function () {
      try {
        if (cal60()) { var v = mr().day(state.date).votive; return v && v.fourth.ok; }
        return (D.sections.filter(function (x) { return x.id === 'votivae'; })[0] || {items: []}).items.indexOf(key) >= 0 && votive39(state.date);   // Rubr. V.2
      } catch (e) { return false; }
    })();
    if (!votive4 && !(votivePA(key) && state.date) && (!state.date || !occursOn(key, state.date))) {
      // the date given (in the link or the calendar) still sets the season of the chants when the Mass is not said that day
      // and has no day of its own (a votive Mass, e.g. C44cor on 7 May 2027: the Paschal Alleluias, not the Gradual)
      if (state.date) state.seasonDate = state.date;
      state.date = nextDateOf(key);
      if ($('#date')) $('#date').value = state.date ? iso(state.date) : '';
    }
    var def = massParts(key);
    state.parts = {};
    PARTS.forEach(function (p) {
      state.parts[p] = (over && over[p]) ? over[p].map(function (id) { return {id: id, chosen: true}; }) : def[p];
    });
    $('#selMass').value = key; if (fillMassSelect.mark) fillMassSelect.mark();
    drawRing(); drawPills(); drawMass(); writeHash();
    document.title = (dateTitle(key, state.date) || [clean(m.title)])[0] + ' — Propria Missae O.P.';
  }

  var ORD_LABEL = {pf: 'Praefatio', as: 'Asperges', ky: 'Kyrie', gl: 'Gloria', cr: 'Credo', sa: 'Sanctus', ag: 'Agnus Dei', it: 'Ite, missa est'};
  // The Ordinary of the day. Kyriale O.P. (1950): I in festis totis duplicibus (I class); II in festis duplicibus et
  // Dominicis (II class, Sundays); III in festis simplicibus (III class); IV Tempore Paschali; V in Sabbatis de B. Virgine;
  // VI infra octavas simplices et in Missis votivis; VIII profestis diebus (ferias). Parts not in GregoBase's Kyriale
  // are taken from the nearest Mass that has them.
  // Missa VI has no Sanctus and Agnus of its own: Graduale O.P. 1928, p. 136*, after its Gloria: "Sanctus, et Agnus Dei, ut
  // pag. 128*-129* [Missa III], vel ut pag. 156*" (C2, 2 Dec 2026; was V)
  var ORD_FALLBACK = {I: ['II'], II: ['I'], III: ['II'], IV: ['I'], V: ['II'], VI: ['III'], VII: ['VI'], VIII: ['VI']};
  function easterOctave(d) { if (!d) return false; var f = diffDays(d, easter(d.getFullYear())); return f >= -1 && f <= 6; }
  function paschaltide(d) { if (!d) return false; var f = diffDays(d, easter(d.getFullYear())); return f >= 0 && f <= 55; }
  // a feast or votive Mass of Our Lady
  function isMarian(key) {
    var m = D.masses[key] || {}, t = titleText(key).replace(/^.*?—\s*/, '');
    if (key === 'Epi1') return false;                                         // the Holy Family, "Jesu, Mariæ, Joseph" in its title: a feast of our Lord
    if (key === 'C79s' || key === 'C82s') return true;
    if (/^S\.\s*Mari(æ|ae)\s+ad Nives/i.test(t)) return true;                  // Our Lady of the Snows
    if (/^B\.\s*Mari(æ|ae)\s+(Virg|V\.)/i.test(t)) return true;               // B. Mariæ Virg. Reginæ, …
    if (/^Ss\.\s*Nominis\s+B/i.test(t)) return true;                         // Holy Name of Mary
    if (/^(S|Ss|SS|B|Bb)\.\s/.test(t)) return false;                           // a saint or blessed (St Joseph, St Anne, Bl. Maria …)
    return /\bMari(a|ae|æ|e)(?![a-zæ])|B\. ?M\. ?V|Virginis Mari|Our Lady|Deipar|Rosarii|Immaculat|Beatae Virginis/i.test(t + ' ' + (m.name_en || ''));
  }
  // 1939 only. Graduale O.P. 1928, Ordinarium Missae, the headings of pp. 117*-136* (tools/handoff/scratch/g28pages.json):
  // I "In Festis solemnibus"; II "In Totis Duplicibus communibus et Dominicis majoribus (Etiam Dom. infra Oct. sol. et supra;
  // Diebus Oct. sol. et supra; et Dom. in quibus mem. Totius Duplicis vel Oct. sol. facta fuerit)"; III "In Duplicibus et
  // Dominicis minoribus, et infra octavas solemnissimas et solemnes"; IV "Tempore Paschali in Dominicis et Duplicibus et supra"
  // (the Kyrie: paschalKyrie); V "Sabbatis, Festis et Octavis B. M. V."; VI "In Semiduplicibus et Simplicibus, infra Octavas
  // simplices et in Missis votivis"; VII "In Festis Trium Lectionum"; VIII "Profestis diebus". The Mass of the Office of the
  // day goes by the Office's rank (js/mrank.js); Sundays, ferias and other Masses as before. "Festis solemnibus" is read as
  // Totum Duplex I and II classis (as against "Totis Duplicibus communibus"): confirmed by Joseph (RULINGS, 2 Dec. evening).
  function kyriale39(key, d, R, sec) {
    if (sec === 'votivae' && !isMarian(key)) return 'VI';                 // "in Missis votivis", with or without the Gloria
    if (votivePA(key)) return isMarian(key) ? 'V' : 'VI';                  // a saint's Mass said "ex voto vel devotione per annum"
    var o = mr().day(d).office;
    if (!o || o.key !== key) return null;
    if (o.rank === 'Tres Lectiones' && (o.kind === 'feast' || o.kind === 'octday')) return 'VII';
    // Sundays (Joseph, 3 Dec 2026). M39 Kyriale: II "In Totis Duplicibus communibus et Dominicis majoribus. Etiam diebus
    // Octavis solemnibus et supra, necnon Dominicis, in quibus Memoria Totius Duplicis vel Octavae solemnis et supra facta
    // fuerit"; III "In Duplicibus et Dominicis minoribus" (G28 pp. 123*, 126*). Dominicae majores: Advent, Septuagesima to
    // Low Sunday, Pentecost. Easter keeps its own rank (I).
    if (o.kind === 'temporal' && d.getDay() === 0 && key !== 'Pasc0') {
      if (/^(Adv[1-4]|7a|6a|5a|Quad[1-6]|Pasc1|Pent0)$/.test(key)) return 'II';
      var cm = mr().day(d).commems || [];
      if (cm.some(function (c) { return /^Totum Duplex/.test(c.rank) || (c.kind === 'octave' && c.pv >= 79); })) return 'II';
      return 'III';
    }
    // only a feria, an Ember day or a vigil without the Gloria falls to VIII: G28 p. 136* "VIII. Profestis diebus"; M39 App.
    // p. 34 "In profestis diebus, et festis trium Lectionum" (Benedicamus VIII). A feast or Our Lady's Saturday without the
    // Gloria keeps the Mass of its rank: G28 p. 130* "V. Sabbatis, Festis et Octavis B. M. V.", p. 134* "VI. In
    // Semiduplicibus et Simplicibus", and M39 App. pp. 33-34, whose Benedicamus for these very days is in the tone of the
    // rank ("in festo SS. Innocentium Martyrum extra Dominicam" = Totis Duplicibus; "Sabbatis de beata Virgine infra
    // Septuagesimam"; "In Semiduplicibus et Simplicibus infra Septuagesimam")
    if (!R.gloria && d.getDay() !== 0 && (o.kind === 'temporal' || o.kind === 'vigil')) return null;
    if (isMarian(key) || o.kind === 'bvmSat') return 'V';
    if (sec === 'votivae') return 'VI';
    if (o.kind === 'octave') return o.pv <= 22 ? 'VI' : 'III';               // within simple / solemn and solemnissimae octaves
    if (o.kind === 'octday') return /^Octava( solemnis| solemnissima)?$/.test(o.rank) ? 'II' : 'VI';   // "Diebus Oct. sol. et supra"
    if (/^Totum Duplex (I|II) classis$/.test(o.rank)) return 'I';
    if (o.rank === 'Totum Duplex') return 'II';
    if (o.rank === 'Duplex') return 'III';
    if (/^(Semiduplex|Simplex)$/.test(o.rank)) return 'VI';
    return null;
  }
  // The Kyriale O.P. after the rubrics of 1960 (Fr. A. Thompson, "The Gloria and Credo in the post-1960 Dominican Rite"):
  // I class I (of Our Lady V); Sundays II; II class III (of Our Lady V); III class VI (of Our Lady, and her Saturdays, V);
  // ferias and days of penance "Profestis diebus" (VIII in the GregoBase numbering, p. 145*).
  function autoKyriale(key, d) {
    var temporal = isTemporal(key);
    var sec = (D.sections.filter(function (s) { return s.items.indexOf(key) >= 0; })[0] || {}).id;
    var R = rubricsOf(key, d), sunday = d && d.getDay() === 0;
    if (!cal60() && d && window.OPMissalRank) { var k39 = kyriale39(key, d, R, sec); if (k39) return k39; }
    if (!R.gloria && !sunday) return 'VIII';
    if (isMarian(key)) return 'V';
    if (sec === 'votivae') return 'VI';
    var cls = temporal ? temporalClass(key, d) : feastClass(key);
    // in the 1960 calendar, the class the day has there (a patron of the province or diocese is raised to the I class)
    if (cal60() && d) { var o6 = mr().day(d).office; if (o6 && o6.key === key && CLS60[o6.cls]) cls = CLS60[o6.cls]; }
    if (temporal && sunday && !/^(Pasc0|Pent0)$/.test(key)) return 'II';      // all Sundays but Easter and Pentecost
    if (cls === 1) return 'I';
    if (sunday) return 'II';
    if (cls === 2) return 'III';
    if (cls === 3) return 'VI';
    return R.gloria ? 'VI' : 'VIII';
  }
  // In Paschaltide the Easter Kyrie (IV): Graduale O.P. (1928), Kyriale p. 129*, "IV. Tempore Paschali in Dominicis et
  // Duplicibus et supra"; p. 160*, "neque Tempore Paschali in Ordinariis de B. M. V. ..., neque in Semiduplicibus et infra".
  // A feast goes by its 1939 rank on the day (Duplex, Totum Duplex, an octave day), not by its class in the Mass list.
  var CLS60 = {I: 1, II: 2, III: 3, IV: 4};
  function paschalKyrie(key, d) {
    if (!paschaltide(d) || isMarian(key) || key === 'Quad6s') return false;
    if (votivePA(key)) return false;   // a votive Mass is not "in Dominicis et Duplicibus et supra" (p. 129*; p. 160*)
    if (d && d.getDay() === 0) return true;
    // the 1960 calendar: "Duplicibus et supra" are the days of the I, II and III class (the code of 1960 made the doubles
    // III class), not the IV class ferias
    if (cal60() && d) {
      var o6 = mr().day(d).office;
      if (o6 && (o6.key === key || o6.kind === 'temporal')) return !!CLS60[o6.cls] && CLS60[o6.cls] <= 3;
      return !isTemporal(key) ? feastClass(key) <= 3 : temporalClass(key, d) <= 2;
    }
    if (!isTemporal(key) || key === 'Pasc2w') {
      var o = null; try { o = window.OPMissalRank ? mr().day(d).office : null; } catch (e) { o = null; }
      if (o && o.key === key) return /(^|\s)(Totum )?Duplex/.test(o.rank || '') || o.kind === 'octday';
      if (!isTemporal(key)) return feastClass(key) <= 2;
    }
    return temporalClass(key, d) <= 2;
  }
  // the parts of the Ordinary chosen one by one (Options, "Mix parts"); kyp=ky.XIII,gl.IX in the address
  var KYP_PARTS = ['ky', 'gl', 'sa', 'ag'], KYP_KIND = {ky: 'Kyrie', gl: 'Gloria', sa: 'Sanctus', ag: 'Agnus'};
  function kypParse(s) { var o = {}; String(s || '').split(',').forEach(function (b) { var kv = b.split('.'); if (KYP_KIND[kv[0]] && /^[IVX]+$/.test(kv[1] || '')) o[kv[0]] = kv[1]; }); return o; }
  function kypStr() { var k = state.kyp || {}; return KYP_PARTS.filter(function (p) { return k[p]; }).map(function (p) { return p + '.' + k[p]; }).join(','); }
  // "Feriis tamen exceptis" (p. 160*): a feria keeps its own Ordinary (VIII, "Profestis diebus")
  function kypFerial(num) { return num === 'VIII'; }
  function ordinaryIds() {
    var o = {}, R = rubricsOf(state.key, state.date), d = state.date;
    if (state.key === 'Quad6f') return o;   // Good Friday: no Ordinary
    var find = function (name) { var r = null; D.kyriale.forEach(function (id) { if (D.chants[id].i === name) r = id; }); return r; };
    // Asperges before the principal Mass on Sundays; Vidi aquam from Easter to Pentecost
    var asp = state.asp;
    // (also on Passion and Palm Sunday, with 'Et secundum' for the Gloria Patri: Missale O.P. 1939, p. 33)
    // not at a Low Mass: the Asperges is "ante Missam majorem", the sung principal Mass (Joseph, 5 Dec 2026: "the low mass has the asperges")
    if (!asp && d && d.getDay() === 0 && !R.requiem && state.ordo !== 'low' && !(state.hwr === '1959' && state.key === 'Quad6')) {   // (the restored Palm Sunday: "omissa aspersione aquæ benedictæ", Missale O.P. 1965, p. 103)
      var f = diffDays(d, easter(d.getFullYear())); asp = (f >= 0 && f <= 49) ? 'vidi' : 'asperges'; }
    if (asp && asp !== 'none') o.as = asp === 'vidi' ? D.front[1] : D.front[0];
    if (state.ord === 'none') { if (R.credo && state.credo && state.credo !== 'none') o.cr = find('Credo ' + state.credo); return o; }
    if (R.requiem) { o.ky = find('Kyrie (Requiem)'); o.sa = find('Sanctus (Requiem)') || find('Sanctus VIII'); o.ag = find('Agnus (Requiem)') || find('Agnus VIII'); o.it = find('Requiescant'); o.req = true; return o; }
    var num = state.ord || autoKyriale(state.key, d);
    var part = function (kind) {
      var chain = [num].concat(ORD_FALLBACK[num] || []), hit = null;
      chain.forEach(function (n) {
        if (hit) return;
        D.kyriale.forEach(function (id) {
          var nm = D.chants[id].i, m = /^(Kyrie|Gloria|Sanctus|Agnus|Ite|Benedicamus)\s+([IVX]+)\b/.exec(nm);
          if (m && m[1] === kind && m[2] === n && !hit) hit = id;
        });
      });
      return hit;
    };
    o.ky = (num === 'VIII' && find('Kyrie VIII - Profestis diebus')) || part('Kyrie');
    if (!state.ord && paschalKyrie(state.key, d)) { o.ky = find('Kyrie IV') || o.ky; o.pk = true; }
    // Graduale O.P. 1928, p. 123* (Missa II): "In Dominicis Adventus et Quadragesimæ cantari potest Kyrie, pag. 152*" (XII);
    // Joseph, 2 Dec 2026: the default on those Sundays
    if (!state.ord && num === 'II' && d && d.getDay() === 0 && /^(Adv[1-4]|Quad[1-6])$/.test(state.key)) { var k12 = find('Kyrie XII'); if (k12) { o.ky = k12; o.k12 = true; } }
    if (R.gloria) o.gl = part('Gloria');
    o.sa = part('Sanctus'); o.ag = part('Agnus');
    // Missa VII "In Festis Trium Lectionum" (Graduale O.P. 1928, p. 136*): "Kyrie, et Gloria, ut in Missa praecedenti [VI] ...
    // Sanctus, Agnus, et Benedicamus, ut profestis diebus"
    if (num === 'VII') { o.sa = find('Sanctus VIII') || o.sa; o.ag = find('Agnus VIII') || o.ag; }
    // Graduale O.P. 1928, p. 160*: "Qualislibet cantus hujus Ordinarii superius in una Missa positus adhiberi potest etiam in
    // alia, Feriis tamen exceptis" (Joseph, 2 Dec 2026: allow it freely, except on ferias)
    if (!kypFerial(num)) KYP_PARTS.forEach(function (k) {
      var n = (state.kyp || {})[k]; if (!n || (k === 'gl' && !R.gloria)) return;
      var hit = null, kind = KYP_KIND[k];
      D.kyriale.forEach(function (id) { var m = /^(Kyrie|Gloria|Sanctus|Agnus)\s+([IVX]+)\b/.exec(D.chants[id].i); if (m && m[1] === kind && m[2] === n && !hit) hit = id; });
      if (hit) { o[k] = hit; if (k === 'ky') o.pk = false; }
    });
    // Ite missa est when the Gloria is said (with two Alleluias in the Easter octave); otherwise Benedicamus Domino (XVI, 1)
    // Missale O.P. 1939, Appendix pp. 33-34 (Toni Ite, Missa est, etc.): the Benedicamus of Advent and Septuagesima-Lent
    // Sundays, the Vigil of Christmas and the Holy Innocents is the tone of Totis Duplicibus (Ite II); Saturdays of Our Lady
    // in Septuagesima, that of Ite V; semidoubles and simples in Septuagesima and votive Masses, that of Ite VI; ferias,
    // vigils, Ember days and feasts of three lessons, Benedicamus VIII (in profestis diebus)
    // (the restored Thursday of the Lord's Supper: the Missal of 1965 says Benedicamus, p. 123, without its notes; the tone "in Dominicis a
    // Septuagesima usque ad Cenam Domini" is taken)
    if (R.dismiss === 'ben') {
      var sec = (D.sections.filter(function (s) { return s.items.indexOf(state.key) >= 0; })[0] || {}).id, tempo = isTemporal(state.key);
      var bn = num === 'VII' ? null : (tempo && d && d.getDay() === 0) || state.key === 'Dec24' || state.key === 'S1228' || state.key === 'Quad6h' ? 'Ite II' :
        state.key === 'C79s' ? 'Ite V' : (sec === 'votivae' || (!tempo && !isVigil(state.key))) ? 'Ite VI' : null;
      // the 1928 Kyriale prints the Benedicamus of II as its own piece (G28 p. 126*); V has none in the 1928 print, so the
      // Graduale O.P. 1950 p. 143* (GregoBase 7318: Ite V with its Benedicamus to the same melody); VI carries "vel Benedicamus"
      var bid = bn && (find(bn.replace('Ite', 'Benedicamus')) || (bn === 'Ite V' && D.chants['7318'] ? '7318' : find(bn)));
      o.it = bid || find('Benedicamus VIII');
    }
    else o.it = (easterOctave(d) || state.key === 'Quad6s') ? find('Ite IV') : (part('Ite') || find('Ite I'));
    // a Credo chosen under Options is sung even on a day whose rubrics do not require it
    if ((R.credo && state.credo !== 'none') || (state.credo && state.credo !== 'none')) o.cr = find('Credo ' + (state.credo || (o.k12 ? 'III' : 'I')));   // with Kyrie XII, Credo III (G28 p. 153*; Joseph, 3 Dec 2026)
    o.num = num;
    return o;
  }

  // ---------------------------------------------------------------- the Preface of the day
  // Rubricae generales XV, 2: the Preface of the season is said also on feasts that have none of their own;
  // Sundays per annum the Preface of the Trinity; otherwise the Common Preface.
  // mode (1939): 'vigil' = the Preface of the season only, never that of an Octave (the Octave Prefaces are said "etiam in festis
  // Sanctorum", Rubr. XV.2, not in vigils: Ordo 1944, 23 Jun. Vigil of St John within the octave of the Sacred Heart and
  // 28 Jun., "Praef. comm."; 9 Aug., the Vigil of St Lawrence within the octave of St Dominic, "Praef. comm."); 'feast' = a
  // feast on a Sunday, which keeps the Preface of the Octave ("Si infra Octavam alicujus Festi propriam Praefationem habentis
  // occurrerit aliud Festum majus, carens propria Praefatione, dicitur etiam Praefatio de Octava", Rubr. XV.2)
  function seasonPreface(d, mode) {
    var y = d.getFullYear(), E = easter(y), f = diffDays(d, E), md = (d.getMonth() + 1) * 100 + d.getDate();
    if (mode === 'vigil') {
      if (md >= 1225 || md <= 105) return 'Nativitate';
      if (f >= -46 && f <= -15) return 'Quadragesima';
      if (f >= -14 && f <= -3) return 'Sancta Cruce';
      if (f >= -1 && f <= 38) return 'Paschalis';
      return null;
    }
    if (md >= 1225 || md <= 105) return 'Nativitate';
    if (md >= 106 && md <= 113) return 'Epiphania';
    // within the Octave of St Joseph's Solemnity his own, even in Paschaltide (Ordo 1944, 27 Apr. and 2 May: Praef. S. Joseph)
    if (f >= 18 && f <= 24 && d.getDay() !== 0) return 'S. Ioseph';
    // the solemnissimae Octaves of Corpus Christi (the Preface of the Nativity: Ordo 1944, 9-15 Jun.) and of the Sacred Heart,
    // on their Sundays too (Rubr. XV.2: the Trinity on Sundays "extra ... Octavas solemnissimas")
    if (f >= 60 && f <= 67) return 'Nativitate';
    if (f >= 68 && f <= 75) return 'Corde Iesu';
    if (f >= -46 && f <= -15) return 'Quadragesima';
    if (f >= -14 && f <= -3) return 'Sancta Cruce';
    if (f >= -1 && f <= 38) return 'Paschalis';
    if (f >= 39 && f <= 47) return 'Ascensione';
    if (f >= 48 && f <= 55) return 'Spiritu Sancto';
    // within Octaves whose feast has its own Preface (the Prefaces' rubrics: "et dicatur per totam Octavam, etiam in festis
    // Sanctorum, nisi propriam habuerint"; on a resumed Sunday "Praefatio Octavae"), but never in the Mass of the Sunday
    if (d.getDay() === 0 && mode !== 'feast') return null;
    if (f >= 57 && f <= 59) return 'SS. Trinitate';                 // SS. Trinitatis, per Octavam usque ad quintam Feriam exclusive
    if (md >= 630 && md <= 706) return 'Apostolis';                 // SS. Petri et Pauli, Octava solemnis
    if (md >= 805 && md <= 811) return 'Dominico';                  // S. P. N. Dominici, Octava solemnis
    if (md >= 816 && md <= 822) return 'B. Maria Virgine';          // Assumptionis, Octava solemnis
    if (md >= 1209 && md <= 1215) return 'B. Maria Virgine';        // Conceptionis Immaculatae, Octava solemnis
    var o1 = new Date(y, 9, 1), ros = addDays(o1, (7 - o1.getDay()) % 7), rd = diffDays(d, ros);
    if (rd >= 1 && rd <= 7) return 'B. Maria Virgine';               // SS. Rosarii, Octava solemnis
    return null;
  }
  // Missale O.P. 1939: Transfiguration "Praefatio de Trinitate"; the Crown of Thorns has none of its own (so that of the
  // season); in all Masses of St Dominic his own; votive Masses with their own (Rubr. gen. XV, 2 and the Prefaces' rubrics)
  var PREF39 = {CorpusChristi: 'Nativitate', Pasc2w: 'S. Ioseph', S1007: 'B. Maria Virgine', S0806: 'SS. Trinitate', S0424: '', S0524: 'Dominico', S0531: 'B. Maria Virgine', C68s: 'Sancta Cruce',
    C75s: 'Spiritu Sancto', C82s: 'B. Maria Virgine'};
  function prefaceOf(key, d) {
    var m = D.masses[key], temporal = isTemporal(key), R = rubricsOf(key, d);
    if (key === 'Quad6f' || !window.PREFACES) return null;
    if (R.requiem) return 'Defunctorum';
    if (cal60() && d) { var p60 = preface60(key, d); if (p60) return p60; }
    // the votive Mass of the Sacred Heart, M39 p. 45*: "Præfatio de Nativitate Domini Quia per incarnáti Verbi, (a Septuagesima
    // ad Vigiliam Pentecostes de Cruce Qui salútem humáni géneris)": Septuagesima = Easter - 63, the Vigil = Easter + 48
    if (key === 'C44cor' && d) { var fC = diffDays(d, easter(d.getFullYear())); if (fC >= -63 && fC <= 48) return 'Sancta Cruce'; }
    var mp = PREF39X.hasOwnProperty(key) ? PREF39X[key] : PREF39.hasOwnProperty(key) ? PREF39[key] : m.pref;
    if (mp && PREFACES[mp]) return mp;
    if (key === 'SCJ') return 'Corde Iesu';
    if (key === 'ChristusRex') return 'D. N. Iesu Christo';
    if (key === 'S1004') return 'Francisco';   // Missale O.P. 1939, Appendix: in all Masses of St Francis
    if (key === 'C79s' || /in Sabbato/.test(m.title || '')) {
      // Saturday of Our Lady: from Christmas to the Purification the Mass Vultum tuum with the Preface of the Nativity
      var md = d ? (d.getMonth() + 1) * 100 + d.getDate() : 0;
      return (md >= 1225 || (md && md <= 202)) ? 'Nativitate' : 'B. Maria Virgine';
    }
    if (key === 'Pent1') return d && d.getDay() !== 0 && diffDays(d, easter(d.getFullYear())) > 59 ? 'Communis' : 'SS. Trinitate';
    if (d && !cal60()) {
      var f39 = diffDays(d, easter(d.getFullYear()));
      // the Sunday within the octave of the Sacred Heart: the Preface of the Nativity (Joseph's ruling R2 on the Ordo 1944,
      // 18 Jun.: "Credo et Praef. Nativ."), as in the octave of Corpus Christi
      if (key === 'Pent3' && d.getDay() === 0 && f39 >= 69 && f39 <= 75) return 'Nativitate';
      if (isVigil(key)) return seasonPreface(d, 'vigil') || 'Communis';
      // a feast on a Sunday with no Preface of its own: that of the Octave it falls in, else of the Trinity (Rubr. XV.2: "In
      // omnibus Dominicis, extra Quadragesimam, tempus Paschale, et Octavas solemnissimas, dicitur Praefatio de Trinitate";
      // Ordo 1944, 23 Jan. St Raymund, 9 Jul. the Martyrs of Gorkum, 22 Oct. the Dedication: "Praef. Trinit.")
      if (d.getDay() === 0 && !SUNDAY_KEY.test(key)) return seasonPreface(d, 'feast') || 'SS. Trinitate';
    }
    var s = d ? seasonPreface(d) : keyPreface(key);
    if (s) return s;
    if (isSundayMass(key, d)) return 'SS. Trinitate';
    return 'Communis';
  }
  // 1939: Prefaces the Missal prints in these Masses that masses.js lacks: "Praefatio de Apostolis" (the Conversion of St Paul,
  // M39 p. 364; the Chair at Antioch, p. 388; St Luke, p. 592), "Praefatio de Nativitate Domini" (the votive Mass of the Blessed
  // Sacrament, p. 41*; p. 130: "necnon in omnibus Missis de SS. Sacramento"), "Praefatio de Cruce" (Christ the Priest, p. 44*),
  // "Praefatio de B. Maria. Et te in Compassione" (the Compassion, p. 314). Ordo 1944: 25 Jan., 22 Feb., 18 Oct. "Praef. Apost.";
  // 7 Sept. "Praef. Nativ." and "Praef. Crucis"; 31 Mar. "Praef. B.M.V. (Et te in Compassione)"
  var PREF39X = {S0125: 'Apostolis', S0222: 'Apostolis', S1018: 'Apostolis', C62s: 'Nativitate', C64s: 'Sancta Cruce', Quad5f: 'B. Maria Virgine'};
  // a Sunday Mass sung on its Sunday (or opened without a date): never the ferial Preface or tone
  var SUNDAY_KEY = /^(Adv[1-4]|Nat[12]|Epi[1-6]r?|EpiDom1|PentDom1|7a|6a|5a|Quad[1-6]|Pasc[0-6]|Pent\d+)$/;
  function isSundayMass(key, d) { return SUNDAY_KEY.test(key) && (!d || d.getDay() === 0); }
  function keyPreface(key) {
    if (/^Nat/.test(key)) return 'Nativitate';
    if (/^Quad[1-4]/.test(key)) return 'Quadragesima';
    if (/^Quad[56]/.test(key)) return 'Sancta Cruce';
    if (/^Pasc[0-5]/.test(key)) return 'Paschalis';
    if (/^Pasc6/.test(key)) return 'Ascensione';
    if (/^Pent0/.test(key)) return 'Spiritu Sancto';
    return null;
  }
  var BVM_WORD = [[/C82s/, 'Veneratióne sanctíssimi Rosárii', 'veneration of the most holy Rosary'], [/Annuntiat/, 'Annuntiatióne', 'Annunciation'], [/Visitat/, 'Visitatióne', 'Visitation'], [/Assumpt/, 'Assumptióne', 'Assumption'],
    [/Nativit/, 'Nativitáte', 'Nativity'], [/Pr(ae|æ)sentat/, 'Præsentatióne', 'Presentation'], [/Concept/, 'Conceptióne immaculáta', 'Immaculate Conception'],
    [/Dolor|Septem|Compassion/, 'Compassióne', 'Compassion'], [/Rosar|Cordis|Nominis|Regin|Lauret/, 'Solemnitáte', 'Solemnity'],
    [/Apparitio/, 'Conceptióne immaculáta', 'Immaculate Conception'], [/Sabbat|C79s/, 'Veneratióne', 'Veneration']];
  var BVM_SOLEMN = [null, 'Solemnitáte', 'Solemnity'];
  // the word of the Preface of Our Lady: by the feast, or within the Octaves of the Assumption and the Immaculate Conception
  function bvmWord(key, d) {
    // 1939: in the vigils "Veneratione" (the Preface's rubric, M39 p. 133: "vel in Vigiliis et in Missis votivis, Veneratione";
    // Ordo 1944, 14 Aug.: "Praef. B.M.V. Et te in Veneratione")
    if (!cal60() && isVigil(key)) return BVM_WORD[BVM_WORD.length - 1];
    if (votivePA(key)) return BVM_WORD[BVM_WORD.length - 1];   // "et in Missis votivis, Veneratione" (p. 133; C3)
    var t = titleText(key) + ' ' + key, w = BVM_WORD.filter(function (x) { return x[0].test(t); })[0];
    if (w) return w;
    // "Dicatur autem secundum denominationem festi, Et te in Conceptione immaculata, vel … Praesentatione, vel in reliquis
    // festivitatibus B. Mariae Virginis, Solemnitate, vel in Vigiliis et in Missis votivis, Veneratione" (M39 p. 199, the
    // Preface of Our Lady): a feast of Our Lady not named there, as Guadalupe (said from the Common), by its own name
    var t0 = clean(D.masses[key] && D.masses[key].title || '').replace(/^[^—]*—\s*/, '');
    if (/bvm/i.test(key) || /^(B\. ?Mari|Commemoratio B\. ?Mari|Patrocinium B\. ?Mari)/.test(t0)) return BVM_SOLEMN;
    // the Saints' days through the octaves of the Assumption and the Immaculate Conception ("per eorum Octavas, etiam in
    // festis Sanctorum infra eas occurrentibus"): 1939 only ("Celebrantur tantum octavae Nativitatis Domini, Paschatis et
    // Pentecostes, exclusis omnibus aliis", Rubr. 1960 n. 57; M65 Rubricae 57 (64))
    var md = d ? (d.getMonth() + 1) * 100 + d.getDate() : 0;
    if (!cal60() && md >= 816 && md <= 822) return BVM_WORD[3];
    if (!cal60() && md >= 1209 && md <= 1215) return BVM_WORD[6];
    // otherwise (as through the octave of the Rosary) by the feast: "in reliquis festivitatibus … Solemnitate"
    return BVM_SOLEMN;
  }
  function prefaceText(name, key, d) {
    var p = PREFACES[name], la = p.la, en = p.tr, t = titleText(key) + ' ' + key;
    if (name === 'B. Maria Virgine') {
      var w = bvmWord(key, d) || [null, 'Festivitáte', 'Feast'];
      la = la.replace('{Festivitáte}', w[1]); en = en.replace('{Feast}', w[2]);
    }
    // "In Missis votivis dicitur: Et te in Veneratione" (M39 p. 133; p. 62*, De S. Joseph; C3)
    if (name === 'S. Ioseph') { var vJ = !!votivePA(key) || key === 'C62jos'; la = la.replace('{Festivitáte}', vJ ? 'Veneratióne' : 'Festivitáte'); en = en.replace('{Feast}', vJ ? 'Veneration' : 'Feast'); }
    if (name === 'Paschalis') {
      var f = d ? diffDays(d, easter(d.getFullYear())) : 10;
      var v = f === -1 ? ['in hac potíssimum nocte', 'on this night above all'] : (f >= 0 && f <= 6 ? ['in hac potíssimum die', 'on this day above all'] : ['in hoc potíssimum', 'at this time above all']);
      la = la.replace('{in hoc potíssimum}', v[0]); en = en.replace('{at this time above all}', v[1]);
    }
    if (name === 'Spiritu Sancto') {
      var g = d ? diffDays(d, easter(d.getFullYear())) : 0, oct = g >= 48 && g <= 55;
      la = la.replace(' {hodiérna die}', oct ? ' hodiérna die' : ''); en = en.replace(' {on this day}', oct ? ' on this day' : '');
    }
    return {name: p.name, en: p.en, la: la, tr: en};
  }
  // the Preface sung from the Missale O.P. (1939), Appendix: solemn tone on days of the I and II class, ferial tone
  // otherwise where the Appendix gives one (Lent, Holy Cross, Paschaltide, the Common); the Requiem Preface is ferial.
  // The Sacred Heart and St Thomas are on the leaves bound in after p. 202 (pdf 137 and 139), read note by note on the page, 24 Dec 2026
  var PREF_SLUG = {'Nativitate': 'nativitate', 'Epiphania': 'epiphania', 'Quadragesima': 'quadragesima', 'Sancta Cruce': 'cruce', 'Paschalis': 'paschalis',
    'Ascensione': 'ascensione', 'Spiritu Sancto': 'spiritu-sancto', 'SS. Trinitate': 'trinitate', 'D. N. Iesu Christo': 'christo-rege',
    'B. Maria Virgine': 'bmv', 'S. Ioseph': 'ioseph', 'Apostolis': 'apostolis', 'Dominico': 'dominico', 'Francisco': 'francisco', 'Communis': 'communis',
    'Defunctorum': 'defunctorum', 'Corde Iesu': 'corde-iesu', 'S. Thoma Aquinate': 'thoma'};
  var PREF_FERIAL = {'Quadragesima': 1, 'Sancta Cruce': 1, 'Paschalis': 1, 'Communis': 1, 'Defunctorum': 1};
  var BVM_SYL = {'Annuntiatióne': 'An-nun-ti-a-ti-ó-ne', 'Visitatióne': 'Vi-si-ta-ti-ó-ne', 'Assumptióne': 'As-sump-ti-ó-ne', 'Nativitáte': 'Na-ti-vi-tá-te',
    'Præsentatióne': 'Præ-sen-ta-ti-ó-ne', 'Conceptióne immaculáta': 'Con-cep-ti-ó-ne im-ma-cu-lá-ta', 'Transfixióne': 'Trans-fi-xi-ó-ne',
    'Solemnitáte': 'So-lem-ni-tá-te', 'Compassióne': 'Com-pas-si-ó-ne', 'Veneratióne': 'Ve-ne-ra-ti-ó-ne', 'Veneratióne sanctíssimi Rosárii': 'Ve-ne-ra-ti-ó-ne sanc-tís-si-mi Ro-sá-ri-i', 'Festivitáte': 'Fe-sti-vi-tá-te'};
  // Missale O.P. 1939, Appendix: the Prefaces "cum cantu solemni" on Sundays and in all feasts Simplex and above and
  // through their octaves; "cum cantu feriali" in profestis diebus and feasts of three lessons. The Pater noster the
  // same: "Cantus ferialis dicitur in festis trium Lectionum et in diebus ferialibus, et in Missis Defunctorum".
  // Ferias, vigils and Ember days (outside the octave of Pentecost) are profestis dies; so are Monday to Wednesday of
  // Holy Week (the Preface of the Cross, ferial "a Dominica Passionis usque ad Cenam Domini exclusive"). Votive Masses
  // are ferial unless sung pro causa publica (Rubr. gen. XV, 2). Feasts of three lessons are not yet told apart
  // from the 1960 classes (tools/RANKS_PLAN.md): every Mass of a Saint or Blessed counts as Simplex or above.
  function solemnDay(key, d) {
    if (isRequiem(key)) return false;
    if (isSundayMass(key, d)) return true;
    if (D.sections.some(function (x) { return x.id === 'votivae' && x.items.indexOf(key) >= 0; })) return false;
    if (isVigil(key) || (isEmber(key) && !/^Pent0/.test(key))) return false;
    if (!isTemporal(key)) return true;
    if (/^(Quad6[mtw]|5aw)$/.test(key)) return false;   // Ash Wednesday: "in capite Jejunii" ferial
    return temporalClass(key, d) === 1;
  }
  function prefaceChant(name, key, d) {
    var slug = PREF_SLUG[name]; if (!slug) return null;
    var tone = name === 'Defunctorum' ? 'ferial' : (!PREF_FERIAL[name] || solemnDay(key, d) ? 'solemn' : 'ferial');
    var f = d ? diffDays(d, easter(d.getFullYear())) : 10;
    if (name === 'Paschalis' && tone === 'solemn') slug = 'paschalis-die';
    var fix = function (b) {
      if (name === 'Paschalis' && tone === 'solemn') {
        if (f === -1) b = b.replace('di(h)e(h)', 'noc(h)te(h)');
        else if (!(f >= 0 && f <= 6)) b = b.replace('hac(h)', 'hoc(h)').replace(' di(h)e(h)', '');
      }
      if (name === 'Spiritu Sancto' && !(f >= 48 && f <= 55)) b = b.replace(/ho\(g\)di\(g\)ér\(g\)na\(g\) di\(g\)e\(g\) \(;\) /, '');
      if (name === 'B. Maria Virgine') {
        var w = bvmWord(key, d);
        var syl = BVM_SYL[w ? w[1] : 'Festivitáte'] || BVM_SYL['Festivitáte'];
        b = b.replace('Fe(h)sti(h)vi(h)tá(h)te(h)', syl.split(' ').map(function (wd) { return wd.split('-').map(function (s) { return s + '(h)'; }).join(''); }).join(' '));
      }
      return b;
    };
    return {id: 'op-m39-praef-' + slug + '-' + tone, tone: tone, fix: fix};
  }
  function drawPreface(key, d, R) {
    var name = prefaceOf(key, d);
    if (!name) return null;
    var P = prefaceText(name, key, d), PC0 = prefaceChant(name, key, d), solemn = PC0 ? PC0.tone === 'solemn' : solemnDay(key, d);
    var dialogue = null;
    D.kyriale.forEach(function (id) { if (D.chants[id].i === (solemn ? 'Ad Praefationem in tono solemni' : 'Ad Praefationem in tono feriali')) dialogue = id; });
    var box = el('section', {class: 'part preface', 'data-part': 'pf'});
    box.appendChild(el('div', {class: 'part-head hide-print'}, [el('h2', {text: 'Praefatio'}), el('span', {class: 'incipit', text: P.name}),
      state.ordo === 'low' ? null : el('span', {class: 'mode', text: solemn ? 'tono solemni' : 'tono feriali'})]));   // no tone at Low Mass (qc_ui W17)
    box.appendChild(el('h2', {class: 'print-only', text: 'Praefatio · ' + P.name}));
    var PC = prefaceChant(name, key, d);
    var tn = toned();
    if (PC && tn) {
      var cb = el('div', {class: 'chant'});
      box.appendChild(cb);
      loadGabc(PC.id).then(function (t) { var g = splitGabc(t); renderInto(cb, PC.fix(g.body), g.header, null); }, function (e) { showError(cb, e); });
    } else if (dialogue && tn) {
      var cb2 = el('div', {class: 'chant'});
      box.appendChild(cb2);
      loadGabc(dialogue).then(function (t) { var g = splitGabc(t); renderInto(cb2, g.body, g.header, null); }, function (e) { showError(cb2, e); });
    }
    // when the Preface is sung the chant already carries the Latin: only the English is added
    var sungPf = !!((PC || dialogue) && tn);
    // in the pews at a sung Mass: the dialogue that the priest sings, as text with the people's answers (the Secret has ended
    // at "Deus," and "Per omnia saecula saeculorum" opens the Preface), then the Preface as text
    if (isSung() && !tn && window.ORDO) {
      var dl = [{w: 'P', la: 'Per ómnia sǽcula sæculórum.', en: 'World without end.'}, {w: 'S', la: 'Amen.', en: 'Amen.'}].concat(((ORDO.offertoryEnd || {}).lines || []).filter(function (l) { return l.la; }));
      dl.forEach(function (l) { var mk = l.w === 'S' ? '℟. ' : '℣. '; if (l.w === 'S' && (PC || dialogue)) { box.appendChild(respLine(PC ? PC.id : dialogue, l.la, l.en, PC ? PC.fix : null)); return; } box.appendChild(el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la'}, [el('span', {class: 'o-mark', text: mk}), l.la]), el('p', {class: 'en-text', lang: 'en'}, [el('span', {class: 'o-mark', text: mk}), l.en])])); });
    }
    box.appendChild(el('div', {class: 'r-cols pf-text' + (sungPf ? ' pf-sung' : '')}, [sungPf ? null : el('p', {class: 'la', lang: 'la', text: P.la}), el('p', {class: 'en-text', lang: 'en', text: P.tr})]));
    if (!sungPf && !state.ordo) box.appendChild(el('p', {class: 'pf-sanctus', text: 'Sanctus, Sanctus, Sanctus…'}));   // the Order of Mass prints the Sanctus (qc_ui C9)
    return box;
  }

  // readings that change with the season within one Mass
  function seasonalReadings(key, d) {
    if (!d) return null;
    var md = (d.getMonth() + 1) * 100 + d.getDate(), fE = diffDays(d, easter(d.getFullYear()));
    // 1939: a Mass whose readings change in Paschaltide (masses.js season.pasch.readings: S0529b, S0602b, M39 pp. 454, 459:
    // "Temp. Pasch. Officium Sancti tui, ut in Comm. plurim. Mart., pag. 15*; Extra Temp. Pasch. Officium Salus autem ... p. 13*")
    var sp = D.masses[key] && (D.masses[key].season || {}).pasch;
    if (sp && sp.readings && fE >= 0 && fE <= 55) return sp.readings;
    // the days within the octave of Christmas (29-31 December): Titus 3 and Luke 2, "Pastores loquebantur" (M39 p. 28), the same
    // Epistle and Gospel as the Mass at dawn; not those of the third Mass of the day itself
    if (key === 'Dec25_3' && md > 1225) return (m33Readings('Dec25_2', (D.masses.Dec25_2 || {}).readings) || []).filter(function (r) { return r.type !== 'Lesson'; });
    if (key !== 'C79s') return null;
    if (inAdvent(d)) return [{type: 'Lesson', ref: 'Isaias 7: 10-15'}, {type: 'Gospel', ref: 'Lucas 1: 26-38'}];   // M39 pp. 54*-55*
    if (md >= 1225 || md <= 202) return [{type: 'Epistle', ref: 'Ad Titum 3: 4-7'}, {type: 'Gospel', ref: 'Lucas 2: 15-19'}];
    if (fE >= 0 && fE <= 55) return [{type: 'Lesson', ref: 'Ecclesiasticus 24: 14-16'}, {type: 'Gospel', ref: 'Joannes 19: 25-27'}];
    return null;
  }

  // the order of the Mass: Introit, Kyrie, Gloria; the lessons, each followed by its gradual; after the Epistle
  // the Gradual, Alleluia or Tract and Sequence; the Gospel; Credo; Offertory; Sanctus, Agnus Dei; Communion; dismissal
  // The Vigil of Pentecost without the prophecies: in 1939 at private Masses, M39 p. 160: "In Missis privatis hujus Vigiliae,
  // omissis Prophetiis, Orationibus et Litaniis, Missa in hunc modum incipiatur. Officium Cum sanctificatus ... Deinde dicitur
  // Kyrie, et Gloria in excelsis Deo, et alia ut supra" (Ordo 1944, 27 May: "Missae priv. sine Prophet. et Litaniis, cum
  // Introitu Cum sanctificatus, (dic. Gloria) et unica Or."); in 1960 always, M65 pp. 185-186 (read on the scan, pdf 125-126):
  // Introit Cum sanctificatus, Gloria, Collect Præsta, Lesson Acts 19, Alleluia Confitemini, Tract Laudate, Gospel John 14
  // (R. 428-429 give no prophecies to this day). The Introit is that of C76s (the same chant, G28; Missal p. 54*).
  // 1960 too follows the 1939 rule (Joseph, RULINGS.md 3 Dec 2026 17:07): short at a Low Mass only
  function pentVigilShort() { return state.key === 'Pasc6s' && (privMass() || (cal60() && state.ordo === 'low')); }
  function massSequence(m, parts) {
    if (pentVigilShort() && m.prophecies && D.masses.C76s) {
      m = Object.assign({}, m, {prophecies: 0});
      parts = Object.assign({}, parts, {'in': (D.masses.C76s.parts || {})['in'] || [], tr: (parts.tr || []).slice(-1)});
    }
    hwNoPages(); var HT = window.HW_TEXT && HW_TEXT[state.hwr] && HW_TEXT[state.hwr][state.key];
    var HW0 = state.hwr !== '1939' && window.HOLYWEEK && HOLYWEEK[state.key], skip = (HW0 && HW0.skipChants) || [];   // 1959 data: only in the 1959 form
    var HW = state.hwr !== '1939' && window.HOLYWEEK && HOLYWEEK[state.key];
    var rs = seasonalReadings(state.key, state.date) || (HW && HW.readings) || m33Readings(state.key, m.readings) || [], pre = rs.filter(function (r) { return r.type !== 'Gospel'; }), gos = rs.filter(function (r) { return r.type === 'Gospel'; });
    if (pentVigilShort()) pre = pre.slice(-1);   // the Epistle only (above)
    // 1960, a votive Mass of the IV class: no Alleluia with its verse or Tract (R. 353 a), no Sequence (R. 288)
    // (not a Mass for the dead: R. 430 "Post Epistolam, dicitur responsorium ... aut tractus, prout in Missali suo loco
    // indicatur"; R. 363 the Sequence Dies irae "dici debet tantum in Missis defunctorum I classis", "omitti potest" in the others)
    var R4 = cal60() && state.date && !isRequiem(state.key) ? rubrics60(state.key, state.date) : null;
    // not applied (Joseph, RULINGS.md 3 Dec 2026 17:07: the rubrics of the Mass follow the Missal of 1939 in both calendars)
    var no4 = false && R4 && R4.votive === 4 ? ['al', 'tr', 'se'] : [];
    var q = [], ch = function (p) { if (no4.indexOf(p) < 0) (parts[p] || []).forEach(function (c, i) { if (skip.indexOf(c.id) < 0) q.push({t: 'chant', p: p, i: i, c: c}); }); };
    var take = function (p, i) { var c = (parts[p] || [])[i]; if (c && no4.indexOf(p) < 0) q.push({t: 'chant', p: p, i: i, c: c}); };
    // with the Order of Mass (state.ordo: low, sung, solemn) its prayers and rubrics go between the chants;
    // at a Low Mass the Ordinary is said, not sung
    var O = window.ORDO && state.ordo && state.key !== 'Quad6f' ? state.ordo : '', R = O ? rubricsOf(state.key, state.date) : {};
    var od = function (k) { if (O) q.push({t: 'ordo', k: k}); };
    // 1939: the collects between the lessons (ORATIONS[key].inter: {after: lesson index, pre, la, en, en_src, rubric, chant}),
    // each after its lesson and the chant that follows it (Missal, e.g. Adv3w p. 7, Adv3s pp. 10-13, Quad1w pp. 68-70, Quad1s
    // pp. 74-77, Quad6w p. 154, EmbWedSept p. 287); and the 2nd and 3rd prayers of the day are said after the last of them,
    // not after the first Collect (the Missal prints "Secunda Oratio ... Tertia Oratio" there: pp. 7, 13, 70, 77, 115, 154, 287, 294)
    var INTER = window.ORATIONS && ORATIONS[state.key] && ORATIONS[state.key].inter && ORATIONS[state.key].inter.length ? ORATIONS[state.key].inter : null;
    // R. 429 (1960): only the first lesson, then the second prayer (in September the fourth), then the Epistle
    if (pentVigilShort()) INTER = null;           // no prayers after the prophecies (above)
    var SHORT = short429() && INTER;
    if (SHORT) INTER = [Object.assign({}, INTER[state.key === 'EmbSatSept' ? 2 : 0], {after: 0})];
    var moved = null, lastAfter = INTER ? Math.max.apply(null, INTER.map(function (x) { return x.after; })) : -1;
    var inters = function (i, afterChant) {
      if (!INTER) return;
      var L = INTER.filter(function (x) { return x.after === i && (!m.prophecies || !!x.chant === afterChant); });
      L.forEach(function (x, j) {
        var lastOne = !m.prophecies && i === lastAfter && j === L.length - 1;
        q.push({t: 'oratio', k: 'or', inter: x, lastInter: lastOne && moved !== null, noExtras: lastOne && moved !== null && !moved.length});
        if (lastOne && moved) moved.forEach(function (p, n) { q.push({t: 'oratio', k: 'or', extra: n + 2, last: n === moved.length - 1, p: p}); });
      });
    };
    var orat = function (k) {
      var x = window.ORATIONS && ORATIONS[state.key]; if (!(x && x[k])) return;
      var ex = k === 'sp' ? [] : morePrayers(k, m), xk = x[k], uni = '';
      // a votive Mass per annum: "loco solemnitas dicitur commemoratio" and the like (VPA; the Latin as the Missal says)
      var vsub = votivePA(state.key); if (vsub && vsub[k] && xk[0].indexOf(vsub[k][0]) >= 0) xk = [xk[0].replace(vsub[k][0], vsub[k][1]), xk[1]];
      if (k === 'or' && INTER && !m.prophecies && !(ex.length && ex[0].unica)) {
        moved = ex; ex = [];
        q.push({t: 'oratio', k: k, x: xk, src: x.src, es: (x.en_src || {})[k], more: 0, moved: true});
        return;
      }
      // a prayer said under one conclusion with the prayer of the Mass (R. 406-408): the two bodies, then one conclusion,
      // that of the prayer added
      if (ex.length && ex[0].unica) {
        var u = ex.shift(), b = splitConcl(xk[0], xk[1]);
        xk = [b.la.replace(/[\s.:;,]+$/, '') + '. ' + u.la.replace(/[\s.:;,]+$/, '') + (u.lc || b.lc ? ': ' + (u.lc || b.lc) : '.'),
              b.en.replace(/[\s.:;,]+$/, '') + '. ' + u.en.replace(/[\s.:;,]+$/, '') + (u.ec || b.ec ? '; ' + (u.ec || b.ec) : '.')];
        uni = u.title;
      }
      q.push({t: 'oratio', k: k, x: xk, src: x.src, es: uni ? '' : (x.en_src || {})[k], more: ex.length, unica: uni});
      ex.forEach(function (p, i) { q.push({t: 'oratio', k: k, extra: i + 2, last: i === ex.length - 1, p: p}); });
    };
    var STRIP = {ky: 'rKy', gl: 'rGl', cr: 'rCr', sa: 'rSa', ag: 'rAg'};
    var ord = function (k) {
      if (O && STRIP[k] && !(k === 'gl' && !R.gloria) && !(k === 'cr' && !R.credo)) q.push({t: 'ordo', k: STRIP[k]});
      if (O === 'low') { if (k === 'ky' || (k === 'gl' && R.gloria) || (k === 'cr' && R.credo) || k === 'sa' || (k === 'ag' && !m.noAgnus)) q.push({t: 'ordo', k: k + 'Low'}); }
      // the priest at a sung or solemn Mass says the Kyrie, the Sanctus and the Agnus Dei at the altar while the choir sings
      // them: the words, not the notes (Joseph, 4 Dec 2026: "The priest also does not need the kyrie chant at the sung mass or
      // at the solemn mass, remember only give the priest what he needs"); Study shows the chant
      else if (priestView() && (k === 'ky' || k === 'sa' || (k === 'ag' && !m.noAgnus))) q.push({t: 'ordo', k: k + 'Low'});
      else q.push({t: 'ord', k: k});
    };
    if (HT) {
      // Holy Week: the rite transcribed exactly as the chosen book prints it; the Ordinary and the
      // Order of Mass go where the book's markers (X) say
      var X = function (x) {
        if (x === 'start') { if (O === 'low') od('chalice'); od('foot'); }
        else if (x === 'startProc') { if (O === 'low') { od('chalice'); od('foot'); } }   // the restored Palm Sunday after the procession: "omissa confessione"
        else if (/^(ky|gl|cr|sa|ag)$/.test(x)) { if (!(x === 'ag' && m.noAgnus)) ord(x); }
        else if (x === 'gradualEnd') { if (O && O !== 'low') od('chalice'); }
        else if (x === 'offer') od('offerDial');
        // Holy Saturday: "Non dicatur Credo, nec Offertorium, sed tantum Dóminus vobíscum. Orémus." (Missale O.P. 1939, p. 188)
        else if (x === 'offerNoOff' || x === 'offertoryNoOff') { if (O) q.push({t: 'ordo', k: x === 'offerNoOff' ? 'offerDial' : 'offertory', noOff: true}); }
        else if (x === 'pref') q.push({t: 'pref'});
        else if (x === 'canon') { od('canon'); od('pater'); ord('ag'); od('communion'); }
        else if (x === 'dismiss') { if (O === 'low' || pewsView()) od('dismiss'); else q.push({t: 'ord', k: 'it'}); }
        else if (x === 'endNoGospel' || x === 'endHolyThursday') od(x);
        else if (x === 'canonNoAg') { od('canon'); od('pater'); od('communion'); }
        // Holy Saturday: the Canon and Pater (with Pax Domini), then the Missal's rubric "sed Agnus Dei non dicatur, nec pax
        // detur" (pp. 189-190), then (X: communion) the priest's communion
        else if (x === 'canonPater') { od('canon'); od('pater'); }
        else od(x);
      };
      // with the Order of Mass on, the proper Communicantes / Hanc igitur / Qui pridie go inside its Canon (drawOrdo), once:
      // their copy under "Infra Canonem" in the propers is then left out
      var c39 = O ? hwCanon39() : null, hide = c39 ? c39.hide.slice() : [];
      // Joseph's ruling (27 Nov): each Postcommunion carries its own sung Dóminus vobíscum · Orémus (a G block, id with dv /
      // vobiscum / oremus, right before or after "L: Postcommunio"); with the Order of Mass shown, its dialogue is used instead
      if (O) HT.forEach(function (sec) {
        var bl = sec.blocks;
        bl.forEach(function (b, i) {
          if (b.t !== 'L' || !/^Postcommunio/.test(b.la)) return;
          [bl[i - 1], bl[i + 1]].forEach(function (g) { if (g && g.t === 'G' && /dv|vobiscum|oremus/i.test(g.id)) hide.push(g); });
        });
      });
      HT.forEach(function (sec, n) {
        var chunk = [], started = false;
        var flush = function () {
          if (!chunk.length) return;
          q.push({t: 'hwtext', s: {la: sec.la, en: sec.en, src: sec.src, blocks: chunk, cont: started}, n: n});
          started = true; chunk = [];
        };
        sec.blocks.forEach(function (b) { if (b.t === 'X') { flush(); X(b.x); } else if (hide.indexOf(b) < 0) chunk.push(b); });
        flush();
      });
      return q;
    }
    if (state.hwr === '1939' && /^Quad6/.test(state.key)) {
      q.push({t: 'hwnote'});
      ['pr', 'in', 'gr', 'al', 'tr', 'se', 'ad', 'of', 'co', 'an'].forEach(function (p) { (parts[p] || []).forEach(function (c, i) { q.push({t: 'chant', p: p, i: i, c: c}); }); });
      return q;
    }
    var hw = function (at) { if (HW) HW.sections.forEach(function (s, i) { if (s.at === at) q.push({t: 'hw', s: s}); }); };
    // Ash Wednesday: the blessing and imposition of the ashes before Mass, its chants (parts.pr) inside it (data/ashes.js:
    // Missale O.P. 1939 pp. 54-56; 1960: Missale O.P. 1965 pp. 39-41; Joseph, 3 Dec 2026)
    var ASH = window.ASHES && ASHES[state.key] && ASHES[state.key][cal60() ? '1960' : '1939'];
    if (O) q.push({t: 'frpre'});   // the friars' lines before Mass (Candlemas: data/friars.js k 'pre'; Joseph, 3 Dec 2026)
    hw('start'); if (ASH) ASH.forEach(function (s) { q.push({t: 'hwtext', s: s, n: 'ash'}); }); else ch('pr'); hw('afterPr');
    if (O === 'low' && !m.prophecies) od('chalice');
    // The prayers at the foot of the altar are said after the blessing of the ashes and of candles in both calendars (Joseph,
    // RULINGS.md 3 Dec 2026 17:07: "the only thing the 1960 should be used for is the calendar and missing prayers"; the
    // Missal of 1939 has no rubric omitting them). The 1960 omission (Codex Rubricarum n. 424 a-b; Missale O.P. 1965 pp. 41,
    // 382: data/ashes.js foot60, items {ash60}) is no longer drawn; js/booklet.js still understands such items.
    if (!m.prophecies && !(HW && HW.noFoot)) od('foot');
    if (O && (parts['in'] || []).length) od('rIn');
    // a chant the Missal prints that is not yet typeset: its words, with a note (never a guessed melody)
    var pend = function (p) { if (m.pending && m.pending[p] && !(parts[p] || []).length) q.push({t: 'pending', p: p, x: m.pending[p]}); };
    pend('in');
    ch('in');
    if (!m.prophecies) { ord('ky'); ord('gl'); hw('afterGl'); od('collect'); orat('or'); od('collectEnd'); }   // afterGl: Maundy Thursday's bells (data/holyweek.js)
    var gr = (parts.gr || []).length, tr = (parts.tr || []).length;
    if (m.prophecies) {
      // Holy Saturday, Vigil of Pentecost: prophecies, the last ones each followed by a tract; the Litany;
      // then the Mass begins with the Kyrie and Gloria
      var ptr = m.ptr != null ? m.ptr : tr, k = 0;
      pre.forEach(function (r, i) {
        if (i === m.prophecies) { ord('ky'); ord('gl'); od('collect'); orat('or'); od('collectEnd'); }
        q.push({t: 'read', r: r, pro: i < pre.length - 1});
        inters(i, false);
        if (i < m.prophecies && i >= m.prophecies - ptr) take('tr', k++);
        inters(i, true);
        hw('lesson' + i);
        if (i === pre.length - 1) { ch('al'); for (var j = k; j < tr; j++) take('tr', j); }
      });
    } else {
      // each lesson is followed by its gradual, in order; the last one also by the Alleluia or Tract
      // m.grAt: the lesson after which each gradual (or hymn) is sung, where the Graduale lacks some of them
      var gi = 0, at = m.grAt || null, al = (parts.al || []).length, ai = 0;
      pre.forEach(function (r, i) {
        var last = i === pre.length - 1;
        if (SHORT && i > 0 && !last) return;            // R. 429: "omissis sequentibus lectionibus cum suis versibus et orationibus"
        if (SHORT && last) { gi = gr; if (m.alEach) ai = Math.max(ai, al - 1); }   // the Epistle "cum sequenti tractu vel Alleluia" only
        q.push({t: 'read', r: r, pro: i < pre.length - 1});
        if (at) { at.forEach(function (li, j) { if (li === i && j < gr) take('gr', j); }); if (last) gi = gr; }
        else if (!last && gi < gr) take('gr', gi++);
        // Ember Wednesday of Pentecost: an Alleluia after each lesson (XIII, 3)
        if (m.alEach && !last && ai < al - 1) take('al', ai++);
        if (!last) inters(i, true);
        hw('lesson' + i);
        if (last) {
          for (; gi < gr; gi++) take('gr', gi);
          pend('gr');
          for (; ai < al; ai++) take('al', ai);
          pend('al');
          ch('tr');
        }
      });
      if (!pre.length) { ch('gr'); ch('al'); ch('tr'); }
    }
    if (O && !m.prophecies) od('rGr');
    ch('se');
    if (O && O !== 'low') od('chalice');
    state._gos = gos[0] || null;
    var passion = gos.some(function (r) { return r.passion; });
    if (gos.length && !passion) od('gospel');
    gos.forEach(function (r) { q.push({t: 'read', r: r}); });
    // 1939: another Gospel the Missal prints for this Mass, which may be read instead (C39s, p. 23*: "Aliud Evangelium")
    if (m.altGospel && gos.length) q.push({t: 'read', r: m.altGospel, alt: true});
    if (gos.length && !passion) od('afterGospel');
    hw('afterGospel');
    ch('ad');
    ord('cr'); od('offerDial'); pend('of'); ch('of'); od('offertory'); orat('se'); od('offertoryEnd'); od('rPf'); q.push({t: 'pref'}); ord('sa');
    od('canon'); od('pater');
    if (!m.noAgnus) ord('ag');
    od('communion');
    pend('co'); ch('co'); ch('an'); hw('afterCo'); od('post'); orat('pc'); orat('sp'); od('postEnd');
    if (O === 'low' || pewsView()) od('dismiss'); else q.push({t: 'ord', k: 'it'});   // in the pews: Ite, missa est as text, with Deo gratias (toned)
    if (!(HW && HW.noLastGospel)) od('end'); else od('endNoGospel');
    hw('end');
    return q;
  }
  function rubricLine(R) {
    var pn = prefaceOf(state.key, state.date), P = pn ? PREFACES[pn] : null, num = state.ord && state.ord !== 'none' ? state.ord : autoKyriale(state.key, state.date);
    if (state.key === 'Quad6f') return 'Lessons and Tracts · the Passion · the Solemn Prayers · the Adoration of the Cross · the Mass of the Presanctified';
    // Holy Saturday, 1939 form: the Kyrie and Gloria the Triduum O.P. (1927) prints, p. 281 (Kyriale IV and II), the Sanctus of the
    // day's Mass, no Agnus Dei (Missale O.P. 1939, p. 190), and Ite, missa est, allelúia (Triduum p. 288)
    if (state.key === 'Quad6s' && state.hwr === '1939') return 'Kyrie IV · Gloria II (Triduum O.P. 1927, p. 281) · no Credo' + (P ? ' · ' + P.en : '') +
      (function () { var sa = ordinaryIds().sa; return sa && D.chants[sa] ? ' · ' + clean(D.chants[sa].i) : ''; })() + ' · no Agnus Dei · Ite, missa est, alleluia, alleluia';
    if (R.requiem) return 'Mass for the Dead · Kyrie (Requiem) · without Gloria or Credo · Sequence Dies iræ · Preface for the Dead · Agnus Dei with dona eis requiem · Requiescant in pace';
    var kyr = num === 'VIII' ? 'VIII (Profestis diebus)' : num;
    if (!state.ord && paschalKyrie(state.key, state.date)) kyr += ', Kyrie IV';
    return (state.ord === 'none' ? '' : 'Kyriale: Missa ' + kyr + ' · ') + (R.gloria ? 'Gloria' : 'no Gloria') + ' · ' + (R.credo ? 'Credo' : 'no Credo') +
      (P ? ' · ' + P.en : '') + ' · ' + (R.dismiss === 'ite' ? 'Ite, missa est' : 'Benedicamus Domino');
  }

  // the bar under the title: form of Mass, language, print & share
  function markBar() {
    var f = $('#segForm'), l = $('#segLang');
    if (f) Array.prototype.forEach.call(f.children, function (b) { var v = b.getAttribute('data-v') || '', on = v === (state.ordo || ''); b.classList.toggle('on', on); b.setAttribute('aria-checked', on); b.hidden = hwConv(state.key) && /^(low|sung|solemn)$/.test(v); });
    if ($('#selOrdo')) Array.prototype.forEach.call($('#selOrdo').options, function (o) { o.hidden = o.disabled = hwConv(state.key) && /^(low|sung|solemn)$/.test(o.value); });
    var ro = $('#rubopts');
    if (ro) {
      ro.hidden = !state.ordo;
      if ($('#selComm')) $('#selComm').value = commOf();
      if ($('#selPrel')) $('#selPrel').value = state.prel || '';
      if ($('#selSac')) $('#selSac').value = state.sac || '';
      if ($('#selServ')) $('#selServ').value = servOf();
      if ($('#chkFr')) $('#chkFr').checked = friarsOn();
      var fr = fullRub();
      if ($('#roAi')) $('#roAi').hidden = !fr;
      ['selPrel', 'selSac', 'selServ'].forEach(function (id) { var x = $('#' + id); if (x) x.parentNode.hidden = !fr || (id === 'selServ' && state.ordo === 'low'); });
      var sr = $('#segRub');
      if (sr) Array.prototype.forEach.call(sr.children, function (b) { var on = (b.getAttribute('data-v') || '') === (state.rub || ''); b.classList.toggle('on', on); b.setAttribute('aria-checked', on); });
    }
    if (l && window.OPLang) { var lv = OPLang.get(); Array.prototype.forEach.call(l.children, function (b) { var on = b.getAttribute('data-v') === lv; b.classList.toggle('on', on); b.setAttribute('aria-checked', on); }); }
  }
  // Holy Week: on the three last days the Office of Tenebræ (Matins and Lauds) stands beside the rite of the day, one of the two at a
  // time (Joseph, 25 Dec 2026: "put tenebrae on each day", "tenebrae only for the triduum"). It is drawn by the Office itself
  // (js/office.js into): its texts, rubrics, chants and settings; the Breviary of 1924 beside the Missal of 1939, that of 1962 beside
  // the rite of 1959. The Triduum's Office is the same every year: its days of 2027 are used.
  var TRID = {Quad6h: ['2027-03-25', 'Missa in Cena Domini', 'Mass of the Lord’s Supper'], Quad6f: ['2027-03-26', 'Passio Domini', 'The Passion of the Lord'], Quad6s: ['2027-03-27', 'Vigilia Paschalis', 'The Easter Vigil']};
  function drawSvc() {
    var box = $('#hwSvc'), T = TRID[state.key]; if (!box) return;
    box.hidden = !T; box.innerHTML = '';
    if (!T) { state.view = ''; document.body.classList.remove('hw-ten'); return; }
    document.body.classList.toggle('hw-ten', state.view === 'ten');
    [['', T[1], T[2]], ['ten', 'Tenebræ', 'Matins and Lauds']].reverse().forEach(function (x) {
      var on = (state.view || '') === x[0];
      box.appendChild(el('button', {type: 'button', class: on ? 'on' : '', 'aria-pressed': on, onclick: function () {
        if ((state.view || '') === x[0]) return;
        state.view = x[0]; drawMass(); writeHash();
        var y = box.getBoundingClientRect().top + window.scrollY - barH() - 14; if (window.scrollY > y) window.scrollTo(0, y);
      }}, [el('b', {text: x[1]}), el('small', {text: x[2]})]));
    });
  }
  function drawTen(main) {
    var key = TRID[state.key][0], r59 = state.hwr === '1959', nav = $('#jump'), want = state.key + state.hwr;
    if (nav) { nav.innerHTML = ''; nav.hidden = true; }
    main.appendChild(el('p', {class: 'loading', text: 'Loading…'}));
    var lib = window.OfficeOP ? Promise.resolve() : ['data/kalendar39.js', 'js/mrank.js', 'js/orank.js', 'js/office.js'].reduce(function (p, u) { return p.then(function () { return /kalendar39|mrank/.test(u) && document.querySelector('script[src*="' + u.replace(/^.*\//, '') + '"]') ? 0 : loadScript(u); }); }, Promise.resolve());
    lib.then(function () {
      var box = el('div', {id: 'office', class: 'hw-office'});
      return OfficeOP.into(box, key, ['Matutinum', 'Laudes'], {rite: r59 ? '1962' : '1954', day: r59 ? 'data/office1962/tri/' + key.slice(5) + '.json' : ''}).then(function () {
        if (state.view !== 'ten' || want !== state.key + state.hwr) return;
        main.innerHTML = ''; main.appendChild(box);
        box.appendChild(el('p', {class: 'hw-more hide-print'}, ['Prime, Terce, Sext, None, Vespers and Compline of this day: ', el('a', {href: 'office.html#Prima&d=' + key, text: 'in the Office ›'})]));
        box.appendChild(el('p', {class: 'source hide-print', text: r59 ? 'Breviarium juxta ritum Ordinis Prædicatorum (1962)' : 'Breviarium juxta ritum S. Ordinis Prædicatorum (1924); Ecclesiasticum Officium O.P. Triduo ante Pascha (1927)'}));
        buildJump(main, Array.prototype.map.call(box.querySelectorAll('.o-in-h h2, .o-h'), function (h) { var la = (h.querySelector('.o-h-la') || h).textContent.trim(), s = {'In I Nocturno': 'Nocturn I', 'In II Nocturno': 'Nocturn II', 'In III Nocturno': 'Nocturn III', 'Ad Laudes': 'Lauds', 'Canticum: Benedictus': 'Benedictus', 'Oratio': 'Prayer'}[la]; return s ? [h, s] : null; }).filter(Boolean));
      });
    }).catch(function (e) { console.warn(e); main.innerHTML = ''; main.appendChild(el('p', {class: 'o-msg', text: 'Tenebræ could not be loaded. If you are offline, open it once while online to keep it.'})); });
  }
  // a strip of links to the parts of the Mass, kept in view while scrolling; the part on screen is marked
  var JUMP = {hw: 1, in: 1, ky: 1, gl: 1, oratio: 1, reading: 1, gr: 1, al: 1, tr: 1, se: 1, cr: 1, of: 1, pf: 1, sa: 1, ag: 1, co: 1, it: 1, as: 1};
  var jumpRO = null;
  var jumpSc = null;   // (Tenebræ: the parts are heads, not boxes: the last one passed is the one being read)
  function buildJump(main, list) {   // (list: [element, name] given by the caller: Tenebræ)
    var nav = $('#jump'); if (!nav) return;
    nav.innerHTML = ''; if (jumpSc) { window.removeEventListener('scroll', jumpSc); jumpSc = null; }
    var secs = [], hwLast = null, lec = '';
    var add = function (sec, t) {
      secs.push(sec);
      nav.appendChild(el('a', {href: '#' + sec.id, 'data-for': sec.id, text: t, onclick: function (e) {
        e.preventDefault();
        var top = sec.getBoundingClientRect().top + window.scrollY - (nav.getBoundingClientRect().height + barH()) - 6;
        window.scrollTo({top: top, behavior: 'smooth'});
      }}));
    };
    if (list) list.forEach(function (x, n) { x[0].id = x[0].id || 'pt-' + n; add(x[0], x[1]); });
    else Array.prototype.forEach.call(main.children, function (sec, n) {
      var p = sec.getAttribute && sec.getAttribute('data-part');
      // Holy Week: a section continued after an Ordinary part (no head of its own) marks its own section's link,
      // not the Kyrie or Credo before it (Holy Week QC, 2 Dec 2026)
      if (p === 'hw' && sec.classList.contains('hw-cont') && hwLast) { sec.setAttribute('data-jump', hwLast); secs.push(sec); return; }
      // the Canon among the parts (Joseph, 4 Dec 2026: "Jump bar ... Canon")
      var canon = p === 'ordo' && /^Canon Miss/.test(((sec.querySelector('.part-head h2, h3, .o-h') || {}).textContent || '').trim());
      if (!canon && (!p || !JUMP[p] || sec.classList.contains('o-extra'))) return;
      var h = sec.querySelector(canon ? '.part-head h2, h3, .o-h' : '.part-head h2, h3');
      var t = h ? (h.firstChild && h.firstChild.nodeType === 3 ? h.firstChild.nodeValue : h.textContent) : '';
      t = (t || '').trim();
      if (!t && p === 'oratio') t = {or: 'Oratio', se: 'Secreta', pc: 'Postcommunio', sp: 'Super populum'}[sec.getAttribute('data-k')] || '';
      if (!t) return;
      if (HWP && state.hwr === '1959' && secs.length) {   // (the lessons, tracts and prayers of the Vigil and of Good Friday are one part; a note between two parts is none)
        if (/^(Oratio|Tractus)$/.test(t) && /^Quad6[fs]$/.test(state.key)) { if (lec) { sec.setAttribute('data-jump', lec); secs.push(sec); return; } sec.id = sec.id || 'p-' + n; lec = sec.id; add(sec, 'Lectiones'); return; }
        if (/^(Ad Gl[oó]ria|Ad Communionem|Post Evangelium)/.test(t) && hwLast) { sec.setAttribute('data-jump', nav.lastChild.getAttribute('data-for')); secs.push(sec); return; }
      }
      if (p === 'pf') t = 'Praefatio';
      if (canon) t = 'Canon';
      sec.id = sec.id || 'p-' + n;
      if (p === 'hw') hwLast = sec.id;
      add(sec, t);
    });
    nav.hidden = secs.length < 3;
    // the strip fades at an edge where there are more parts to scroll to, instead of cutting a name in half (style.css .jump.fl/.fr)
    var edges = function () { var x = nav.scrollLeft, more = nav.scrollWidth - nav.clientWidth; nav.classList.toggle('fl', x > 2); nav.classList.toggle('fr', more - x > 2); };
    if (!nav.__edges) { nav.__edges = edges; nav.addEventListener('scroll', function () { nav.__edges(); }, {passive: true}); window.addEventListener('resize', function () { nav.__edges(); }); }
    nav.__edges = edges; edges();
    var th = barH();
    document.documentElement.style.setProperty('--toph', th + 'px');
    var mark = function (a) {
      if (!a || a.classList.contains('on')) return;
      Array.prototype.forEach.call(nav.querySelectorAll('a.on'), function (x) { x.classList.remove('on'); });
      a.classList.add('on');
      var r = a.getBoundingClientRect(), nr = nav.getBoundingClientRect();
      if (r.left < nr.left || r.right > nr.right) nav.scrollTo({left: a.offsetLeft - 16, behavior: 'smooth'});
    };
    // the last part whose head has passed is the one being read: by its place, so that a fold that opens or closes above or below does not mislead it (26 Dec 2026)
    var due = 0; jumpSc = function () { if (due) return; due = requestAnimationFrame(function () { due = 0; var at = secs[0]; secs.forEach(function (s) { if (s.getBoundingClientRect().top < th + 170) at = s; });
      if (at) mark(nav.querySelector('a[data-for="' + (at.getAttribute('data-jump') || at.id) + '"]')); }); };
    window.addEventListener('scroll', jumpSc, {passive: true}); if (list) { jumpSc(); return; }
    if (jumpRO) jumpRO.disconnect(); if (window.ResizeObserver) { jumpRO = new ResizeObserver(function () { if (window.scrollY >= 40) jumpSc(); }); jumpRO.observe($('#mass')); }   // (the notes are drawn as one reads: the page grows without a scroll)
    // at the top of the page, before any part reaches the band, the first part is the one being read (16 Dec 2026)
    if (window.scrollY < 40 && !nav.querySelector('a.on') && nav.querySelector('a')) nav.querySelector('a').classList.add('on');
  }

  // the height of the menu over the page: none where the menu is the side rail (a tablet or a computer), so the parts bar
  // marks the part being read and a tap on a part lands on it (16 Dec 2026)
  function barH() { var t = $('.top'); if (!t) return 0; var r = t.getBoundingClientRect(); return r.width < window.innerWidth / 2 ? 0 : t.offsetHeight; }

  var ordIdUsed = false;
  // the processions the Processions page carries for a day of Mass (both calendars)
  function procOf(key, d) {
    if (key === 'S0202') return {id: 'purificatio', en: 'Before Mass', what: 'the blessing of candles and the procession', pp: '66–72'};
    // All Souls: the procession with its stations after the Mass (the sung Mass is the first: M39 p. 609, "eamdem adhibeat, qui Missam
    // cum cantu celebrat"; Processionarium pp. 292-300; Caer. nn. 1689-1693; Joseph, 3 Dec 2026 14:12), both calendars
    if (key === 'S1102') return {id: 'defuncti', en: 'After Mass', what: 'the procession for the dead, with its stations', pp: '292–300', after: true};
    // on Ascension Day itself (M39 and M65, before the Mass: "Finita Tertia ... Finita processione"), not on the days that repeat its Mass
    if (key === 'Asc' && (!d || diffDays(d, easter(d.getFullYear())) === 39)) return {id: 'ascensio', en: 'After Terce', what: 'the procession', pp: '46–51'};
    if (key === 'CorpusChristi') return {id: 'corpus', en: 'After Terce', what: 'the procession', pp: '51–66'};   // Processionarium O.P. 1913
    if (key === 'S0804') return {id: 'dominici', en: 'After Terce', what: 'the procession', pp: '73–76'};
    if (key === 'S0815') return {id: 'assumptio', en: 'After Terce', what: 'the procession', pp: '77–81'};
    var f = d ? diffDays(d, easter(d.getFullYear())) : null;
    if (f !== null && f >= 36 && f <= 38) return {id: 'rogationes', en: 'Rogation day, before Mass', what: 'the procession and the Litany', pp: '124–130'};
    // St Mark, the Greater Litanies (Missale O.P. 1939, p. 418: "Hodie omnia fiant ut in diebus Rogationum ... et si contingat
    // transferri festum S. Marci, non tamen transfertur Processio et Missa; nisi quando praedictum Festum occurrat in die
    // Paschae: tunc enim in Feriam III transfertur Processio et Missa Rogationum"): the same procession, on 25 April, or on
    // Easter Tuesday when 25 April is Easter Sunday
    if (d && ((iso(d).slice(5) === '04-25' && f !== 0) || (f === 2 && iso(d).slice(5) === '04-27')))
      return {id: 'rogationes', en: 'St Mark, the Greater Litanies, before Mass', what: 'the procession and the Litany', pp: '124–130'};
    return null;
  }
  // the title of a Mass on a date, Latin and English, as the head of the Mass page shows it (drawMass; also js/today.js)
  function titlesOf(key, d) {
    var m = D.masses[key], mb = m.base || m;   // (C79s: seasonOrations changes the drawn Mass's title; the list keeps its own)
    var latin = clean(mb.title).replace(/^\d+ [A-Za-z.]+ — /, '');
    var english = mb.name_en || (isTemporal(key) ? clean(mb.en || '') : '');
    if (key === 'C79s' && d && inAdvent(d)) { latin = 'Missa votiva de B. Maria Virgine (Rorate)'; english = 'Votive Mass of Our Lady in Advent (Rorate)'; }   // M39 p. 55*
    var dt0 = dateTitle(key, d); if (dt0) { latin = dt0[0]; english = dt0[1]; }
    // on a date, a feast takes its title from the 1939 calendar (e.g. "Patrocinium S. Thomæ", "Translatio S. Catharinae",
    // "B. Martini de Porres"): the Mass may be borrowed from another feast, and some titles in the Mass list are later
    var off0 = null; try { off0 = d && window.OPMissalRank ? mr().day(d).office : null; } catch (e) { off0 = null; }
    if (off0 && off0.key === key && off0.title && /^(feast|tfeast|octday)$/.test(off0.kind)) {
      var ot = clean(off0.title).replace(/^Dies octava: /, 'In Octava ');
      var fold = function (x) { return x.toLowerCase().replace(/æ/g, 'ae').replace(/œ/g, 'oe').replace(/j/g, 'i').normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
      var w0 = ot.split(/[ ,.:]/)[0], OWN = {Patrocinium: 'Patronage of ', Translatio: 'Translation of ', Impressio: 'Stigmata of '};
      if (/^BB?\. /.test(ot) && english) english = english.replace(/^(Sts?\.|SS\.|Saints?)\s/, function (x0) { return /^(Sts|SS|Saints)/.test(x0) ? 'Bls. ' : 'Bl. '; });
      if (OWN[w0] && fold(latin).indexOf(fold(w0)) < 0 && english) english = OWN[w0] + english;
      latin = ot;
    }
    var at0 = key === 'S1113' ? annivOf(d) : null;
    if (at0) {
      latin = clean(at0);   // as the Kalendarium names it
      english = /Patrum/.test(at0) ? 'Anniversary of our fathers and mothers' : /C(œ|oe)meteri/i.test(at0) ? 'Anniversary of those buried in our cemeteries'
        : /Benefact/.test(at0) ? 'Anniversary of the relatives and benefactors of the Order' : 'Anniversary of all the deceased brethren and sisters of the Order';
    }
    return {la: latin, en: english};
  }
  // Palm Sunday and the Triduum are only ever the solemn conventual rite (Joseph, 5 Dec 2026: "holy week can only be solemn
  // conventual masses, so theres no point having the option"): any form chosen becomes the Conventual Mass, and the other
  // forms are hidden while such a day is open (Propers only stays)
  function hwConv(k) { return /^Quad6[hfs]?$/.test(k || ''); }
  function drawMass() {
    if (BOOKP) return;
    if (hwConv(state.key) && state.ordo && state.ordo !== 'conv') state.ordo = 'conv';
    if ($('#segForm')) Array.prototype.forEach.call($('#segForm').children, function (b) { b.hidden = hwConv(state.key) && /^(low|sung|solemn)$/.test(b.getAttribute('data-v') || ''); });
    var need = state.key ? needFor(state.key, state.date) : [];
    if (need.length) {   // the day's data first, then the page (no half-drawn Mass)
      var mm = $('#mass'); if (mm && !mm.querySelector('.part, .loading')) mm.appendChild(el('p', {class: 'loading', text: 'Loading…'}));
      Promise.all(need.map(loadScript)).then(drawMass);
      return;
    }
    var m = D.masses[state.key], main = $('#mass'), mhead = $('#mhead') || main;
    if (HWP) drawSvc();
    main.innerHTML = ''; if (mhead !== main) mhead.innerHTML = '';
    markBar(); ordIdUsed = false; seasonOrations(); syncKyp();
    var mbar = $('#massbar'), hwStub = !HWP && /^Quad6[mtwhfs]?$/.test(state.key);
    if (mbar) mbar.hidden = hwStub;
    if (hwStub) {
      main.appendChild(el('header', {class: 'mass-head'}, [el('h1', {text: clean(m.title).replace(/^\d+ [A-Za-z.]+ — /, '')}), el('p', {class: 'en', text: m.name_en || clean(m.en || '')})]));
      main.appendChild(el('div', {class: 'hw-card'}, [
        el('p', {text: 'Holy Week has its own section, with the whole rite of each day as the Missale O.P. (1939) gives it.'}),
        el('a', {class: 'sbtn hw-go', href: 'holyweek.html#' + state.key, text: 'Open in Holy Week ›'})]));
      return;
    }
    var tt = titlesOf(state.key, state.date), latin = tt.la, english = tt.en;
    mhead.appendChild(el('header', {class: 'mass-head'}, [
      el('h1', {text: latin}),
      english && english !== latin ? el('p', {class: 'en', text: english}) : null
    ]));
    var ord = ordinaryIds();
    var d0 = state.date || new Date();
    main.insertBefore(el('div', {class: 'choir-head print-only'}, [
      el('div', {class: 'c-cross', text: '✠'}),
      el('div', {class: 'ch-title', text: clean(m.title).replace(/^\d+ [A-Za-z.]+ — /, '')}),
      el('div', {class: 'ch-sub', text: WEEKDAYS[d0.getDay()] + ', ' + d0.getDate() + ' ' + MONTHS[d0.getMonth()] + ' ' + d0.getFullYear() + ' · Graduale juxta ritum Ordinis Praedicatorum'})
    ]), main.firstChild);
    if (HWP && state.view === 'ten' && TRID[state.key]) { drawTen(main); return; }
    hwCites = [];
    var R = rubricsOf(state.key, state.date);
    mhead.appendChild(el('p', {class: 'rubric-line', text: rubricLine(R)}));
    drawMassTabs(mhead);
    // days with a procession before Mass: a link to the Processions page; the Asperges itself stays on this page
    // (Joseph, 2 Dec 2026). Processionarium O.P.: Purification pp. 66-72; Ascension "finíta Tértia" pp. 46-51; "Feria II in
    // Rogationibus et duabus Feriis proxime subsequentibus" pp. 124-126.
    var proc = procOf(state.key, state.date);
    if (proc) mhead.appendChild(el('p', {class: 'o-hint proc-link hide-print'}, [
      el('span', {text: proc.en + ': '}),
      el('a', {href: 'processions.html#' + proc.id, text: proc.what + ' (Processionarium, pp. ' + proc.pp + ') ›'})]));
    // 1939: the votive form "per annum" of this Mass (VPA)
    if (vpaOf(state.key)) {
      var vsel = el('select', {'aria-label': 'Form of this Mass'});
      vsel.appendChild(el('option', {value: '', text: 'On the feast'}));
      vsel.appendChild(el('option', {value: '1', text: (vpaOf(state.key).label || 'Votive, “ex voto vel devotione per annum”') + ' (Missal ' + vpaOf(state.key).pg + ')'}));
      vsel.value = state.vot === '1' ? '1' : '';
      vsel.addEventListener('change', function () { state.vot = vsel.value; showMass(state.key); });
      mhead.appendChild(el('p', {class: 'o-hint hide-print'}, [el('span', {text: 'Form: '}), vsel]));
    }
    // 1960: the Ember Saturdays' shorter form outside the conventual Mass (R. 429)
    if (short429ok()) {
      var ssel = el('select', {'aria-label': 'Lessons of this Mass'});
      ssel.appendChild(el('option', {value: '', text: 'All the lessons (always in the conventual Mass)'}));
      ssel.appendChild(el('option', {value: '1', text: 'The first lesson and the Epistle only (R. 429, in other Masses)'}));
      ssel.value = state.short === '1' ? '1' : '';
      ssel.addEventListener('change', function () { state.short = ssel.value; showMass(state.key); });
      mhead.appendChild(el('p', {class: 'o-hint hide-print'}, [el('span', {text: 'Lessons: '}), ssel]));
    }
    // in the pews with the Ordinary turned off (Settings): the Proper alone, without the Order of Mass, the sung Ordinary
    // and the Preface, nor the Asperges (js/shell.js, localStorage 'pewsOrd')
    var propOnly = propAlone = pewsView() && (propView() || (function () { try { return localStorage.getItem('pewsOrd') === 'off'; } catch (e) { return false; } })());
    if (!(HWP && window.HW_TEXT && HW_TEXT[state.hwr] && HW_TEXT[state.hwr][state.key])) main.appendChild(el('h2', {class: 'caps-head', id: 'chants', text: state.ordo && !propOnly ? 'Ordo et Proprium Missae' : 'Proprium Missae'}));
    if (ord.as && !propOnly) { if (state.ordo && window.ORDO && ORDO.rAs) { var asr = drawSection({la: '', en: '', lines: secLines(ORDO.rAs), k: 'rAs', strip: 1}, R); if (asr) main.appendChild(asr); } main.appendChild(drawOrdinary('as', ord.as)); }
    var readHead = false;
    // "Propers" shows only what the choir sings: the chants of the Proper and the Ordinary; the prayers, lessons and Preface
    // come with an Order of Mass (Joseph, 29 Nov. 2026)
    var choirOnly = !state.ordo && !(HWP && window.HW_TEXT && HW_TEXT[state.hwr] && HW_TEXT[state.hwr][state.key]);
    massSequence(m, state.parts).filter(function (it) { return !(choirOnly && (it.t === 'oratio' || it.t === 'read' || it.t === 'pref')) && !(propOnly && (it.t === 'ordo' || it.t === 'ord' || it.t === 'pref' || it.t === 'frpre')); }).forEach(function (it) {
      if (it.t === 'chant') main.appendChild(drawSlot(it.p, it.i, it.c));
      else if (it.t === 'pref') { var pf = drawPreface(state.key, state.date, R); if (pf) main.appendChild(pf); }
      else if (it.t === 'ord') { if (ord[it.k]) main.appendChild(drawOrdinary(it.k, ord[it.k])); }
      else if (it.t === 'oratio') { main.appendChild(drawOratio(it)); if (it.k === 'or' && (it.inter ? it.noExtras : it.extra ? it.last : !it.more && !it.moved) && moreAllowed(D.masses[state.key])) main.appendChild(moreControls()); }
      else if (it.t === 'hw') { var hws = drawSection(it.s, R); if (hws) { hws.setAttribute('data-part', 'hw'); main.appendChild(hws); } }   // (among the chips, as in the form of 1939)
      else if (it.t === 'hwtext') main.appendChild(drawHwText(it.s, it.n));
      else if (it.t === 'pending') main.appendChild(el('section', {class: 'part pending', 'data-part': it.p}, [
        el('h3', {class: 'pend-h'}, [PART_NAME[it.p], ' ', el('i', {text: it.x.inc})]),
        el('p', {class: 'hint rubric', text: 'The chant of this ' + ({'in': 'Introit', gr: 'Gradual', al: 'Alleluia', tr: 'Tract', of: 'Offertory', co: 'Communion'}[it.p] || 'part') + ' is not yet typeset on this site; the words are from the Missale O.P. (1939), p. ' + it.x.pg + '.'}),
        el('p', {class: 'pend-la', lang: 'la', text: it.x.la}),
        it.x.en ? el('p', {class: 'pend-en m-tr', lang: 'en', text: it.x.en}) : null]));
      else if (it.t === 'hwnote') main.appendChild(el('p', {class: 'hint rubric', text: 'This day of Holy Week is still being transcribed from the Missale O.P. (1939); its chants follow.'}));
      else if (it.t === 'ordo') { var os = drawOrdo(it.k, R, it); if (os) main.appendChild(os); }
      else if (it.t === 'frpre') { var fp = drawSection({la: '', en: '', lines: [], k: 'pre', strip: 1}, R); if (fp) main.appendChild(fp); }
      else {
        if (!readHead) { readHead = true; }
        if (it.alt) {
          var ad = el('details', {class: 'part alt-gospel'}, [el('summary', {class: 'rubric', text: 'Aliud Evangelium · another Gospel, which may be read instead (Missale O.P. 1939, ' + (/p\. [\d*]+/.exec(it.r.src || '') || ['p. 23*'])[0] + ')'})]);
          ad.appendChild(drawReading(it.r, false)); main.appendChild(ad);
        } else main.appendChild(drawReading(it.r, it.pro));
      }
    });
    if (false) {
      main.appendChild(el('p', {class: 'hint hide-print', id: 'ordinary'}, ['To add the Kyrie, Gloria, Credo, Sanctus and Agnus Dei, choose a Mass of the Kyriale under Options.']));
    }
    var src = {dm: 'Chants as assigned by the St. Dominic Missal (1959)', missal: 'Chants as given in the Missale O.P. (1939)',
      proper: 'Proper Mass of the Graduale O.P.', common: 'Common named by the Missale O.P. (1939)', guess: 'Common chosen from the saint\'s title: check the Ordo',
      shared: 'Chants re-used from elsewhere in the Graduale', g50: 'Mass as the Graduale O.P. gives it on the day', g28: 'Mass as the Graduale O.P. of 1928 gives it, typeset from its scan', manual: 'Dominican Mass, checked against the Missale O.P.'}[m.conf];
    // a procession after Mass (procOf .after): the link drawn again where it comes, after the end of the Mass
    if (proc && proc.after) main.appendChild(el('p', {class: 'o-hint proc-link proc-after hide-print'}, [
      el('span', {text: proc.en + ': '}), el('a', {href: 'processions.html#' + proc.id, text: proc.what + ' (Processionarium, pp. ' + proc.pp + ') ›'})]));
    buildJump(main);
    // the page is the Missal's (not the Graduale's) where the Mass's note says so: "Missale O.P. (1939), pp. 44*-46*: ..." (the
    // votive Masses C44cor, C61ang, C63pp etc., and the Masses read from the Missal page by page); the Graduale's otherwise
    var mPage = m.conf === 'missal' && m.page && ['p. ', 'pp. '].some(function (p) { return (m.note || '').indexOf('Missale O.P. (1939), ' + p + m.page) === 0; });
    if (HWP && hwCites && hwCites.length) main.appendChild(el('details', {class: 'hw-fold hw-cites hide-print'}, [el('summary', null, [el('span', {class: 'la', text: 'Sources'})]), el('ul', null, hwCites.map(function (t) { return el('li', {text: t}); }))]));
    main.appendChild(el('p', {class: 'source hide-print'}, [
      // a Mass of the 1960 Missal only (St Pius X, M65 pp. 522-523): its texts from M65, chants from G50 where it has them
      (m.conf === 'm65' ? 'Missale O.P. (1965), pp. ' + m.page + ' · Mass as the Missal prints it; chants from the Graduale O.P. (1950) where it has the same text, otherwise the Missal\'s text without notes. Readings and prayers: Missale O.P. (1965)' :
      (mPage ? 'Missale O.P. (1939), ' + (/-/.test(m.page) ? 'pp. ' : 'p. ') + m.page : (m.conf === 'g28' ? 'Graduale O.P. (1928)' : 'Graduale O.P. (1950)') + (m.page ? ', p. ' + m.page : '')) + (src ? ' · ' + src : '') + '. Readings and prayers: Missale O.P. (1933/1939)') + (isSung() ? '; reading tones: Harrison O.P. (1920)' : '') + '. ',
      el('a', {href: 'about.html', text: 'About the sources'})
    ]));
    if (!state.edit) return;
    var add = el('section', {class: 'add hide-print'});
    var partSel = el('select', {'aria-label': 'Part to add'});
    PARTS.forEach(function (p) { partSel.appendChild(el('option', {value: p, text: PART_EN[p]})); });
    add.appendChild(el('div', {class: 'row'}, [
      el('span', {text: 'Add a chant: '}), partSel,
      el('button', {type: 'button', class: 'btn small', text: 'Add', onclick: function () {
        state.parts[partSel.value].push({id: null, chosen: true}); drawMass(); writeHash();
      }})
    ]));
    if (m.extras && m.extras.length) {
      var list = el('ul', {class: 'extras'});
      m.extras.forEach(function (id) {
        var c = D.chants[id];
        if (!c) return;
        var p = PARTS.indexOf(c.p) >= 0 ? c.p : null;
        list.appendChild(el('li', null, [
          el('span', {text: (p ? PART_EN[p] : c.p.toUpperCase()) + ': ' + clean(c.i) + ' (p. ' + c.pg + ') '}),
          p ? el('button', {type: 'button', class: 'linkbtn', text: 'add', onclick: function () {
            state.parts[p].push({id: id, chosen: true}); drawMass(); writeHash();
          }}) : null
        ]));
      });
      add.appendChild(el('details', null, [el('summary', {text: 'Other chants printed on these pages of the Graduale (' + m.extras.length + ')'}), list]));
    }
    main.appendChild(add);
  }

  // The proper Communicantes and Hanc igitur (Missale O.P. 1939, Praefationes pp. 194-199, and the rubrics of each Mass):
  // Christmas to its octave day inclusive, also in the Masses of Saints ("et noctem" in the first Mass); the Epiphany and its
  // octave; the Easter Vigil to Low Sunday inclusive (with Hanc igitur); the Ascension and its octave, "etiam in Festo S. Crucis,
  // et aliis quibuscumque Missis: exceptis Missis Defunctorum"; the Vigil of Pentecost to the Saturday inclusive (with Hanc igitur).
  var CANON_MID = 'Sed et memóriam venerántes, in primis gloriósæ semper Vírginis Maríæ, Genitrícis ejúsdem Dei et Dómini nostri Jesu Christi: ',
      CANON_END = 'sed et beatórum Apostolórum ac Mártyrum tuórum, Petri et Pauli, Andréæ, Jacóbi, Joánnis, Thomæ, Jacóbi, Philíppi, Bartholomǽi, Matthǽi, Simónis et Thaddǽi: Lini, Cleti, Cleméntis, Xysti, Cornélii, Cypriáni, Lauréntii, Chrysógoni, Joánnis et Pauli, Cosmæ et Damiáni: et ómnium Sanctórum tuórum; quorum méritis precibúsque concédas, ut in ómnibus protectiónis tuæ muniámur auxílio. Per eúmdem Christum Dóminum nostrum. Amen.',
      CANON_END_EN = 'and also of thy blessed Apostles and Martyrs, Peter and Paul, Andrew, James, John, Thomas, James, Philip, Bartholomew, Matthew, Simon and Thaddeus; Linus, Cletus, Clement, Xystus, Cornelius, Cyprian, Laurence, Chrysogonus, John and Paul, Cosmas and Damian, and of all thy Saints; by whose merits and prayers grant that we may in all things be defended by the help of thy protection. Through the same Christ our Lord. Amen.',
      MARY_EN = 'and honouring the memory in the first place of the glorious ever-virgin Mary, Mother of the same our God and Lord Jesus Christ, ',
      HANC_PASCH = ['Hanc ígitur oblatiónem servitútis nostræ, sed et cunctæ famíliæ tuæ, quam tibi offérimus pro his quoque, quos regeneráre dignátus es ex aqua et Spíritu Sancto, tríbuens eis remissiónem ómnium peccatórum, quǽsumus, Dómine, ut placátus accípias: diésque nostros in tua pace dispónas, atque ab ætérna damnatióne nos éripi, et in electórum tuórum júbeas grege numerári. Per Christum Dóminum nostrum. Amen.',
        'We therefore beseech thee, O Lord, graciously to accept this oblation of our service and that of all thy household, which we offer thee also for those whom thou hast vouchsafed to bring to a new birth by water and the Holy Ghost, granting them remission of all their sins; order our days in thy peace, and bid us be delivered from eternal damnation and numbered in the flock of thine elect. Through Christ our Lord. Amen.'];
  function communicantes(la, en, mid, midEn) {
    return ['Communicántes, et ' + la + ': ' + (mid || CANON_MID) + CANON_END, 'In communion with, and ' + en + ', ' + (midEn || MARY_EN) + CANON_END_EN];
  }
  function properCanon(key, d) {
    if (!d || isRequiem(key)) return null;
    var y = d.getFullYear(), md = (d.getMonth() + 1) * 100 + d.getDate(), f = diffDays(d, easter(y));
    if (key === 'Dec25_1') return {'Communicántes': communicantes('noctem sacratíssimam celebrántes, qua beátæ Maríæ intemeráta virgínitas huic mundo édidit Salvatórem',
      'celebrating the most sacred night on which the spotless virginity of blessed Mary brought forth the Saviour to this world', 'Sed et memóriam venerántes, in primis ejúsdem gloriósæ semper Vírginis Maríæ, Genitrícis ejúsdem Dei et Dómini nostri Jesu Christi: ', 'and honouring the memory in the first place of the same glorious ever-virgin Mary, Mother of the same our God and Lord Jesus Christ, ')};
    if (md >= 1225 || md <= 101) return {'Communicántes': communicantes('diem sacratíssimum celebrántes, quo beátæ Maríæ intemeráta virgínitas huic mundo édidit Salvatórem',
      'celebrating the most sacred day on which the spotless virginity of blessed Mary brought forth the Saviour to this world', 'Sed et memóriam venerántes, in primis ejúsdem gloriósæ semper Vírginis Maríæ, Genitrícis ejúsdem Dei et Dómini nostri Jesu Christi: ', 'and honouring the memory in the first place of the same glorious ever-virgin Mary, Mother of the same our God and Lord Jesus Christ, ')};
    // (1960: without the octaves of the Epiphany and the Ascension, only on the feasts themselves: M65 pp. 25, 28-29, 184-185)
    if (md >= 106 && md <= (cal60() ? 106 : 113)) return {'Communicántes': communicantes('diem sacratíssimum celebrántes, quo Unigénitus tuus in tua tecum glória coætérnus, in veritáte carnis nostræ visibíliter corporális appáruit',
      'celebrating the most sacred day on which thine only-begotten Son, co-eternal with thee in thy glory, appeared visibly in a true body of flesh like ours')};
    if (f >= -1 && f <= 7) return {'Communicántes': f === -1 ?
      communicantes('noctem sacratíssimam celebrántes Resurrectiónis Dómini nostri Jesu Christi secúndum carnem', 'celebrating the most sacred night of the Resurrection of our Lord Jesus Christ according to the flesh') :
      communicantes('diem sacratíssimum celebrántes Resurrectiónis Dómini nostri Jesu Christi secúndum carnem', 'celebrating the most sacred day of the Resurrection of our Lord Jesus Christ according to the flesh'), 'Hanc ígitur': HANC_PASCH};
    if (f >= 39 && f <= (cal60() ? 39 : 46)) return {'Communicántes': communicantes('diem sacratíssimum celebrántes, quo Dóminus noster, unigénitus Fílius tuus, unítam sibi fragilitátis nostræ substántiam in glóriæ tuæ déxtera collocávit',
      'celebrating the most sacred day on which our Lord, thine only-begotten Son, set at the right hand of thy glory the substance of our frail nature which he had united to himself')};
    if (f >= 48 && f <= 55) return {'Communicántes': communicantes('diem sacratíssimum Pentecóstes celebrántes, quo Spíritus Sanctus Apóstolis in ígneis linguis appáruit',
      'celebrating the most sacred day of Pentecost, on which the Holy Ghost appeared to the Apostles in tongues of fire', 'Sed et memóriam venerántes, in primis gloriósæ semper Vírginis Maríæ, Genitrícis Dei et Dómini nostri Jesu Christi: ', 'and honouring the memory in the first place of the glorious ever-virgin Mary, Mother of our God and Lord Jesus Christ, '), 'Hanc ígitur': HANC_PASCH};
    return null;
  }
  // a section of the Order of Mass: rubrics in red, the priest's and ministers' parts with their translation
  // Holy Week, 1939 form: what the Missale O.P. (1939) prints for the Order of Mass, in place of the 1959 data (data/holyweek.js)
  var HW39 = {
    Quad6: {lastGospel: 'Matthæus 21: 1-9'},   // "Si Missa privata legitur, in fine dicatur Evangelium Cum appropinquásset Jesus" (p. 146)
    Quad6s: {alleluiaDismiss: true}            // "Ite missa est, allelúia, allelúia" (p. 190)
  };
  // 1939, the proper last Gospels. Rubr. gen. XVI.2 (M39 pp. 54-55): "Notandum quod Evangelium In principio erat Verbum semper
  // dicatur in fine cujuslibet Missae, nisi ..." (the cases below, each with its words). Read on the scan, 2 Dec 2026.
  // At every form of Mass unless the rubric excepts one. 1960: the same rules applied to the 1960 day (Joseph, 3 Dec 2026 17:07).
  // Returns {g: the Gospel (READINGS33 object, or {type, ref} where the 1933 text is not in the data), r: the rubric line} or null.
  function gospelOfKey39(k) {
    var s = /^Epi[3-6]r$/.test(k) ? k.slice(0, -1) : k;   // the resumed Sundays after the Epiphany read their own Gospel
    return (m33Readings(s, (D.masses[k] || D.masses[s] || {}).readings) || []).filter(function (r) { return r.type === 'Gospel'; })[0] || null;
  }
  function lastGospelOf39(key, d) {
    key = key || state.key; d = d || state.date;
    if (!key || !d || !D.masses[key] || !window.OPMissalRank) return null;
    // h. "In Missis autem Defunctorum semper legitur Evangelium In principio" (p. 55)
    if (isRequiem(key)) return null;
    var mk = function (k, la, en, cite) { var g = gospelOfKey39(k); return g && g.ref ? {g: g, key: k, r: la + ' (' + cite + '): ' + en + ':'} : null; };
    // a. "nisi ad tertiam Missam Natalis Domini, loco cujus dicitur Evangelium Cum natus esset Jesus" (p. 54); the Mass, p. 25:
    // "Loco Evangelii In princípio, dícitur: Sequéntia sancti Evangélii secúndum Matthǽum. c. 2 Cum natus esset Jesus …"
    // (the days in the octave say the same Mass, but only the third Mass of the day itself has this Gospel)
    if (key === 'Dec25_3' && d.getMonth() === 11 && d.getDate() === 25) return mk('Epi', 'Loco Evangélii In princípio, dícitur', 'in place of the Gospel In principio is said', 'Missal p. 25');
    // The 1960 calendar: the same rules (Joseph, RULINGS.md 3 Dec 2026 17:07: "the only thing the 1960 should be used for is
    // the calendar and missing prayers"; the Last Gospel follows the 1939 rules applied to the 1960 calendar's day). A proper
    // last Gospel comes only from a Sunday, a Lenten feria, an Ember day or the Rogations that the 1960 calendar commemorates
    // in this Mass (js/mrank60.js day().commems); with no such commemoration, In principio.
    if (cal60()) {
      var r6 = mr().day(d), t6 = r6.temporal || {}, f6 = diffDays(d, easter(d.getFullYear())), conv6 = state.ordo === 'conv';
      var cm6 = function (kind, k) { return (r6.commems || []).filter(function (c) { return c.kind === kind && (!k || c.key === k); })[0]; };
      if (cm6('litany')) {   // f. with IV.4 and St Mark (p. 418): not at the Rogation Mass itself
        if (key === 'Litaniis') return null;
        var sung6 = conv6 || state.ordo === 'sung' || state.ordo === 'solemn', cond6 = sung6 && key !== 'AscVig' && (r6.masses || []).some(function (m) { return m.key === 'Litaniis'; });
        return mk('Litaniis', 'Ultimum Evangélium Rogatiónum', 'the last Gospel is that of the Rogations' + (cond6 ? ' (unless the Mass of the Rogations is also sung, with the procession)' : ''), 'Rubr. gen. XVI.2, Missal p. 55; IV.4, p. 48; St Mark, p. 418');
      }
      if (key === t6.key) return null;
      var sun6 = cm6('sunday', t6.key);   // d. and e.: the Sunday commemorated (not the 4th of Advent on Christmas Eve)
      if (sun6 && iso(d).slice(5) !== '12-24') return mk(t6.key, 'In fine dicéndum est Evangélium de Domínica', 'at the end the Gospel of the Sunday is said', 'Rubr. gen. XVI.2, Missal pp. 54-55');
      var fer6 = cm6('feria', t6.key);
      if (fer6 && f6 >= -46 && f6 < 0 && d.getDay() !== 0) return conv6 ? null : mk(t6.key, 'Dícitur Evangélium de Féria currénte', 'the Gospel of the current feria is said', 'Rubr. gen. XVI.2, Missal p. 54');
      if (fer6 && /^(Adv3[wfs]|EmbWedSept|EmbFriSept|EmbSatSept)$/.test(t6.key) && !isTemporal(key)) {
        if (t6.key === 'Adv3w' && isMarian(key)) {
          var own6 = ((seasonalReadings(key, d) || m33Readings(key, D.masses[key].readings) || []).filter(function (r) { return r.type === 'Gospel'; })[0] || {}).ref;
          var ferG = (gospelOfKey39('Adv3w') || {}).ref, st6 = function (x) { return (x || '').replace(/-.*$/, ''); };
          if (own6 && ferG && st6(own6) === st6(ferG)) return null;
        }
        return mk(t6.key, 'In fine dícitur Evangélium de Féria', 'at the end the Gospel of the Ember day is said', 'Rubr. gen. XVI.2, Missal p. 55');
      }
      return null;
    }
    var R0 = mr(), t = R0.temporal(d), day = R0.day(d), fE = diffDays(d, easter(d.getFullYear())), conv = state.ordo === 'conv';
    // c. Palm Sunday, private Masses: the Gospel of the blessing of the palms (p. 54; p. 146): drawOrdo, HW39.Quad6 (Low Mass)
    // d. "et quando in Dominicis de alio festo, quam de Dominicis celebratur; quia tunc in fine dicendum est Evangelium de
    // Dominica, excepta Dominica quarta Adventus, (si in eam incidat Vigilia Nativitatis Domini) cujus tunc in fine non legitur
    // Evangelium" (pp. 54-55). Any Mass on a Sunday that is not the Sunday's own.
    // St Mark on a Sunday (25 April, not Easter): the day's own rubric (p. 418) is the particular law and names no Sunday
    // exception ("Hodie omnia fiant ut in diebus Rogationum ... Et dicatur Memoria et ultimum Evangelium Rogationum in omnibus
    // Missis, praeterquam in Missa conventuali vel cantata, si altera dicatur Missa de Rogationibus"); only Easter moves the
    // Rogations. So every Mass but the Rogation Mass ends with the Rogations' Gospel; the Rogation Mass itself, having read
    // Luke 11, ends with the Sunday's (XVI.2 d). Joseph, 2 Dec 2026: "what does the missal say".
    if (d.getDay() === 0 && iso(d).slice(5) === '04-25' && fE !== 0 && key !== 'Litaniis' && key !== t.key) {
      var sungM = conv || state.ordo === 'sung' || state.ordo === 'solemn';
      if (!(sungM && day.twoMasses))
        return mk('Litaniis', 'Ultimum Evangélium Rogatiónum', 'the last Gospel is that of the Rogations', 'St Mark, Missal p. 418');
    }
    if (d.getDay() === 0 && t.kind === 'sunday') {
      if (key === t.key || iso(d).slice(5) === '12-24') return null;
      return mk(t.key, 'In fine dicéndum est Evangélium de Domínica', 'at the end the Gospel of the Sunday is said', 'Rubr. gen. XVI.2, Missal p. 54');
    }
    // e. "item ultimum Evangelium dicitur de Dominica in omnibus Missis, in quibus facta fuerit memoria Dominicae anticipatae"
    // (p. 55); Rubr. III.4 (p. 47): "Idem fiat (etiam omissa Homilia) de Missa alicujus Dominicae, quae post Oct. Epiphaniae vel
    // Trinitatis resumi nequit, cujus tamen Evangelium legitur in fine omnium Missarum, in quibus de tali Dominica facta fuerit
    // Memoria." A resumed Sunday is not "anticipata" (Ordo 1944, 9 Aug.: m. Dom., "ult. Ev. S. Joann."). js/mrank.js does not yet
    // place a Sunday that cannot be resumed: this takes it from day.commems ({kind: 'sunday', anticipated: true}) once it does.
    var ant = day.commems.filter(function (c) { return c.kind === 'sunday' && c.anticipated && c.key; })[0];
    // (the Sunday is commemorated only in the private Masses of the day: js/mrank.js privateOnly; memoriasOf)
    if (ant && key !== ant.key && (!ant.privateOnly || privMass())) return mk(ant.key, 'Ultimum Evangélium dícitur de Domínica', 'the last Gospel is that of the Sunday', 'Rubr. gen. XVI.2, Missal p. 55; III.4, p. 47');
    // b. "et nisi in diebus ferialibus per totam Quadragesimam, quando Missa non est de Feria, excepta Missa conventuali, quia
    // tunc dicitur Evangelium de Feria currente" (p. 54). From Ash Wednesday to Holy Saturday, any Mass not of the feria (a
    // feast, a votive Mass) at every form but the Conventual Mass. (Rubr. IV.2, p. 47, likewise: private Masses "de Officio diei
    // cum Memoria Feriae ... et ultimo Evangelio Feriae".)
    if (fE >= -46 && fE < 0 && d.getDay() !== 0) {
      if (key === t.key || conv) return null;
      return mk(t.key, 'Dícitur Evangélium de Féria currénte', 'the Gospel of the current feria is said', 'Rubr. gen. XVI.2, Missal p. 54');
    }
    // f. "similiter in Feriis Quatuor Temporum Septembris, Adventus, et in diebus Rogationum, quando de festo aliquo celebratur,
    // vel Missa votiva legitur, in fine dicitur Evangelium de Feria, nisi quando in Feria iv. Quatuor Temporum Adventus dicitur
    // Missa aliqua B. Mariae, quae habeat idem Evangelium ac illud dictae Feriae iv." (p. 55). The rubric excepts no form of Mass
    // here (the Ordo 1944, 20 Dec., gives "Ev. S. Joan." at the 2nd conventual Mass of the feast, "sine mem.": not followed).
    if (/^(Adv3[wfs]|EmbWedSept|EmbFriSept|EmbSatSept)$/.test(t.key)) {
      if (key === t.key || key === t.key + 'S' || isTemporal(key)) return null;   // a Mass of the Time is neither a feast nor a votive Mass
      if (t.key === 'Adv3w' && isMarian(key)) {
        var own = ((seasonalReadings(key, d) || m33Readings(key, D.masses[key].readings) || []).filter(function (r) { return r.type === 'Gospel'; })[0] || {}).ref;
        var fer = (gospelOfKey39('Adv3w') || {}).ref, start = function (x) { return (x || '').replace(/-.*$/, ''); };
        if (own && fer && start(own) === start(fer)) return null;
      }
      return mk(t.key, 'In fine dícitur Evangélium de Féria', 'at the end the Gospel of the Ember day is said', 'Rubr. gen. XVI.2, Missal p. 55');
    }
    // f. (the Rogations) with Rubr. IV.4 (p. 48): on 25 April and the three Rogation days "Memoria Feriae (vel Vigilia) et
    // ultimum Evangelium Rogationum dicitur in omnibus Missis privatis, quae non sunt Defunctorum"; the Vigil of the Ascension
    // has "sola Memoria [Rogationum] in Missa Vigiliae" (p. 233), so its Mass ends with the Rogations' Gospel (Ordo 1944, 17 May:
    // "ult. Ev. Rogat." at the Vigil, in choir and in private Masses). St Mark (p. 418): "Et dicatur Memoria et ultimum
    // Evangelium Rogationum in omnibus Missis, praeterquam in Missa conventuali vel cantata, si altera dicatur Missa de
    // Rogationibus": two conventual Masses (IV.4) -> none at the Conventual or Sung Mass of the feast; with one (a feast of the
    // I or II class, IV.4: "si vero Processio non fiat, dicitur unica Missa conventualis de die cum memoria Feriae (vel
    // Vigiliae) et ultimo Evangelio Rogationum") it is said, and the rubric line names the condition.
    if (t.rogation) {
      if (key === 'Litaniis') return null;
      var sung = conv || state.ordo === 'sung' || state.ordo === 'solemn';
      if (sung && key !== 'AscVig' && day.twoMasses) return null;
      var cond = sung && key !== 'AscVig' && day.masses.some(function (m) { return m.key === 'Litaniis'; });
      return mk('Litaniis', 'Ultimum Evangélium Rogatiónum', 'the last Gospel is that of the Rogations' + (cond ? ' (unless the Mass of the Rogations is also sung, with the procession)' : ''), 'Rubr. gen. XVI.2, Missal p. 55; IV.4, p. 48');
    }
    // g. "in Vigiliis vero Sanctorum, quae occurrunt in Festis, vel Quatuor Temporibus, non legitur Evangelium Vigiliae in fine
    // Missae" (p. 55): a vigil never gives the last Gospel.
    return null;
  }
  // lines: the "end" section of the Order of Mass (js/booklet.js uses it too, for the congregation booklet)
  function lastGospel39(lines) {
    var p = lastGospelOf39(state.key, state.date);
    if (!p) return lines;
    var b = p.g.ref.split(' ')[0], skip = false;
    return lines.reduce(function (a, l) {
      // with the Full directions John 1 is cut at Et Verbum caro factum est (ORDO_CUES.end): the rest of it and the direction
      // there go with it (cue 1: a cut's direction; cont: the rest of the cut text)
      if (skip && (l.cue === 1 || l.cont)) return a;
      skip = false;
      if (/^Inítium sancti Evangélii/.test(l.la || '')) {
        var at = a.length; while (at > 0 && a[at - 1].cue) at--;   // the day's rubric before the direction for Initium (ORDO_CUES.end)
        a.splice(at, 0, {r: p.r});
        a.push({w: 'P', la: 'Sequéntia sancti Evangélii secúndum ' + (EV_LA[b] || 'N') + '.', en: 'The continuation of the holy Gospel according to ' + (EV_EN[b] || 'N') + '.'});
      }
      else if (/^In princípio erat Verbum/.test(l.la || '')) { a.push({read: p.g.ref, r33: p.g}); skip = true; }
      else a.push(l);
      return a;
    }, []);
  }
  // the proper Communicantes, Hanc igitur and Qui pridie of the 1939 form (Thursday p. 163, Saturday p. 189), from HW_TEXT's
  // "Infra Canonem": {canon: {incipit: [la, en, cut]}, hide: [the blocks they come from]}
  function hwCanon39() {
    var HT = window.HW_TEXT && HW_TEXT[state.hwr] && HW_TEXT[state.hwr][state.key];
    if (!HT) return null;
    var canon = {}, hide = [], KEY = {COMMUNICANTES: 'Communicántes', HANC: 'Hanc ígitur', QUI: 'Qui prídie'};
    HT.forEach(function (sec) {
      var on = false;
      sec.blocks.forEach(function (b) {
        if (b.t === 'L') { on = /^Infra Canonem/.test(b.la); if (on) hide.push(b); return; }
        if (!on) return;
        if (b.t === 'X') { on = false; return; }
        var m = b.t === 'T' && /^\^(COMMUNICANTES|HANC|QUI)\b/.exec(b.la);
        if (m) { var w = KEY[m[1]]; canon[w] = [w.split(' ')[0] + b.la.slice(m[0].length), b.en || '', /et réliqua/.test(b.la)]; hide.push(b); }
        else if (b.t === 'R' && /^Item\.?$/.test(b.la)) hide.push(b);
      });
    });
    return Object.keys(canon).length ? {canon: canon, hide: hide} : null;
  }
  // the Communion of the faithful in ORDO.communion (the placeholder from "Communion of the faithful." to "custódiat te"):
  // none, the simple rite (ORDO.commSimple: St Dominic Missal 1959 pp. 640-641) or the friars' (ORDO.commConv: M39 p. 46,
  // De sacra Communione nn. 5-9). Used by drawOrdo and by the people's and choir booklets (ProprOP.commRep, with their form)
  function commRep(lines, ordo) {
    var c0 = lines.findIndex(function (l) { return /^Communion of the faithful/.test(l.r || ''); });
    var c1 = lines.findIndex(function (l) { return /custódiat te in vitam/.test(l.la || ''); });
    var cm = ordo ? (state.comm || (ordo === 'conv' ? 'friars' : 'simple')) : commOf(), rep = cm === 'none' ? [] : cm === 'friars' ? ORDO.commConv.lines : ORDO.commSimple.lines;
    // both calendars: the 1939 rite, with the Confiteor (Joseph, RULINGS.md 3 Dec 2026 17:07: the 1960 books give only the
    // calendar and missing prayers; so not Codex Rubricarum n. 503, nor ORDO.commConv60, M65's Ritus p. l of 1965)
    if (c0 >= 0 && c1 > c0) lines = lines.slice(0, c0).concat(rep, lines.slice(c1 + 1));
    return lines;
  }
  // ORDO_CUES[section]: drop / rep change a direction of data/ordo.js adv (matched by its opening words); before puts a direction
  // before the line that opens with those words; at (Latin) and en (English) cut a prayer there, with the direction r between
  var ORDO_CUES = {
    canon: [
      {rep: /^Bowing profoundly, with hands joined, he begins secretly/, by: 'Bowing profoundly, with hands joined before his breast, he begins secretly:'},
      {line: 'Te ígitur', at: 'uti accépta', en: 'that thou wouldst accept', r: 'He stands erect; at benedicas, his left hand laid on the altar, he signs the whole offering with three crosses (the first three fingers of the right hand extended):'},
      {line: 'Te ígitur', at: 'in primis, quæ', en: 'which in the first place', r: 'At In primis he joins his hands before his breast:'},
      {line: 'Te ígitur', at: 'una cum fámulo', en: 'together with thy servant', r: 'At the first N. he names the Pope (left out when the See is vacant); at the second, the Bishop of the diocese:'},
      {drop: /^At Papa he names the Pope/},
      {rep: /^With hands joined; after tuarum he pauses/, by: 'With hands joined before his breast he says the Memento of the living:'},
      {line: 'Meménto, Dómine', at: 'et ómnium circumstántium', en: 'and of all here present', r: 'With hands joined and eyes lowered, he pauses to remember in his mind (not in words) the living whom he wishes to commend to God; then he continues:'},
      {line: 'Communicántes', at: 'Per eúndem Christum', en: 'Through the same Christ', r: 'He joins his hands and bows his head:'},
      {rep: /^He makes three crosses over the offerings, then one over the Host/, by: 'His left hand laid on the altar, he makes three crosses over the whole offering:'},
      {line: 'Quam oblatiónem', at: 'ut nobis Cor', en: 'that it may become for us', r: 'At Corpus one cross over the Host only, at Sanguis one over the chalice only; at Jesu Christi he bows his head:'},
      {rep: /^He wipes his fingers on the corporal and takes the Host/, by: 'He wipes the thumbs and forefingers on the corporal and takes the Host with the thumb and forefinger of each hand:'},
      {line: 'Qui prídie', at: 'et elevátis óculis', en: 'and with his eyes lifted up', r: 'He raises his eyes to heaven, and at once lowers them:'},
      {line: 'Qui prídie', at: 'tibi grátias agens', en: 'giving thanks to thee', r: 'At benedixit, holding the Host in his left hand, he signs it once with the cross:'},
      {line: 'Qui prídie', at: 'Accípite, et manducáte', en: 'Take and eat', r: 'He takes the Host again with the thumb and forefinger of the right hand:'},
      {line: 'Qui prídie', at: 'HOC EST ENIM', en: 'FOR THIS IS MY BODY', r: 'Bending a little, not leaning on the altar, he says the words of consecration secretly, attentively and without interruption:'},
      {rep: /^He uncovers the chalice; taking it in both hands/, by: 'He uncovers the chalice and lightly shakes into it the fingers with which he raised the Host:'},
      {line: 'Símili modo', at: 'accípiens et hunc', en: 'taking also this excellent chalice', r: 'He takes the chalice by the middle with his right hand and by the foot with his left:'},
      {line: 'Símili modo', at: 'item tibi grátias agens', en: 'and giving thanks to thee', r: 'He raises his eyes and the chalice a little, and at once sets it down; at benedixit he makes a cross over the chalice:'},
      {line: 'Símili modo', at: 'Accípite, et bíbite', en: 'Take and drink', r: 'He takes the chalice by the middle with his right hand, tilting it a little towards himself, the left hand under its foot:'},
      {line: 'Símili modo', at: 'HIC EST ENIM', en: 'FOR THIS IS THE CHALICE', r: 'Standing, with head bowed, he says the words of consecration secretly, attentively and without interruption:'},
      {drop: /^At Hostiam puram he makes three crosses/},
      {line: 'Unde et mémores', at: 'hóstiam ✠ puram', en: 'a pure ✠ victim', r: 'His left hand on the corporal, he makes three crosses over the whole offering:'},
      {line: 'Unde et mémores', at: 'Panem ✠ sanctum', en: 'the holy ✠ Bread', r: 'One cross over the Host only:'},
      {line: 'Unde et mémores', at: 'et Cálicem ✠ salútis', en: 'and the Chalice ✠', r: 'One over the chalice only:'},
      {rep: /^Bowing profoundly with arms crossed; rising at ut quotquot/, by: 'Bowing profoundly, his hands crossed before his breast, the left arm beneath the right:'},
      {line: 'Súpplices', at: 'ut quotquot', en: 'that as many of us', r: 'He rises little by little, and at altaris participatione kisses the corporal, his arms still crossed:'},
      {line: 'Súpplices', at: 'sacrosánctum Fílii tui', en: 'the most sacred', r: 'Standing erect, his left hand on the corporal, he blesses the Host at Corpus and the chalice at Sanguinem:'},
      {line: 'Súpplices', at: 'omni benedictióne', en: 'may be filled with every', r: 'He signs himself with the three last fingers, without touching himself:'},
      {line: 'Súpplices', at: 'Per eúndem Christum', en: 'Through the same Christ', r: 'At Per eumdem he joins his hands before his breast:'},
      {rep: /^With hands joined; at N\. et N\. he pauses/, by: 'With hands joined before his breast he says the Memento of the dead:'},
      {line: 'Meménto étiam', at: 'qui nos præcessérunt', en: 'who are gone before us', r: 'With his eyes fixed on the Sacrament he pauses to remember the dead; then he continues with hands extended:'},
      {line: 'Meménto étiam', at: 'Per eúndem Christum', en: 'Through the same Christ', r: 'At Per eumdem he joins his hands again:'},
      {line: 'Nobis quoque', at: 'fámulis tuis, de multitúdine', en: 'thy servants, hoping', r: 'With hands extended, secretly:'},
      {rep: /^He blesses the offerings at sanctificas, vivificas, benedicis/, by: 'He lays his left hand on the altar:'},
      {line: 'Per quem hæc', at: 'sancti ✠ fícas', en: '✠ sanctify', r: 'He signs the whole offering three times:'},
      {line: 'Per quem hæc', at: 'Per ip ✠ sum', en: 'Through ✠ him', r: 'He uncovers the chalice and, kneeling, adores; rising, he takes the Host and, holding the foot of the chalice, makes three crosses with it over the chalice:'},
      {line: 'Per quem hæc', at: 'est tibi Deo Patri', en: 'is unto thee, God the Father', r: 'At Deo Patri a fourth cross before the lip of the chalice:'},
      {line: 'Per quem hæc', at: 'in unitáte Spíritus', en: 'in the unity of the Holy', r: 'At Spiritus Sancti a cross low before the foot of the chalice; then he lays the Host on the corporal, covers the chalice and adores kneeling:'},
      {before: 'Per ómnia sǽcula sæculórum', r: 'Laying his hands on the corporal on either side, he says aloud:'}
    ],
    // the Credo said at Low Mass (Modus V.1-2): each gesture at its words
    rCr: [{drop: /^He continues at the Gospel corner, bowing at Jesum Christum/}, {drop: /^He bows at simul adoratur and signs himself/}],
    crLow: [
      {line: 'Credo in unum', at: 'Patrem omnipoténtem', en: 'the Father almighty', r: 'He goes on to the Gospel corner and continues with hands joined:'},
      {line: 'Credo in unum', at: 'Et in unum Dóminum', en: 'And in one Lord', r: 'He bows his head at Jesum Christum:'},
      {line: 'Credo in unum', at: 'Et incarnátus', en: 'And became incarnate', trim: ['(Hic genuflectitur.)', '(Here all kneel.)'], r: 'At Et incarnatus est he comes to the middle of the altar and kneels, rising after Homo factus est:'},
      {line: 'Credo in unum', at: 'Crucifíxus', en: 'He was crucified', r: 'Having risen, he continues:'},
      {line: 'Credo in unum', at: 'Qui cum Patre', en: 'Who together with', r: 'He bows his head at simul adoratur:'},
      {line: 'Credo in unum', at: 'Et vitam', en: 'And the life', r: 'He signs himself:'}
    ],
    // the Preface dialogue at Low Mass (Modus VIII.1): the hands before the words, not after them
    offertoryEnd: [{before: 'Dóminus vobíscum', r: 'His hands laid on the altar, he says aloud Per omnia saecula saeculorum, and Dominus vobiscum; at Sursum corda he raises and extends them; at Gratias agamus he joins them and bows:'}],
    rPf: [{rep: /^His hands lie on the altar for Per omnia saecula/, by: 'With hands extended he says the Preface, joining them at supplici confessione dicentes:', low: 1}],
    pater: [
      {rep: /^His hands are laid on the corporal; at Pater noster/, by: 'His hands are laid on the corporal:'},
      {before: 'Pater noster, qui es', r: 'He raises his hands and extends them:'},
      {line: 'Líbera nos', at: 'da propítius pacem', en: 'mercifully grant peace', r: 'His left hand on the corporal, he signs himself with the paten, kisses it, and lays it aside:'},
      {line: 'Líbera nos', at: 'et ab omni perturbatióne', en: 'and secure from all disturbance', r: 'He uncovers the chalice and adores kneeling; rising, he takes the Host and holds it over the chalice:'},
      {line: 'Líbera nos', at: 'Per eúndem Dóminum', en: 'Through the same Jesus Christ', r: 'He breaks the Host in two over the chalice:'},
      {line: 'Líbera nos', at: 'qui tecum vivit', en: 'who liveth and reigneth', r: 'He breaks off a particle from the half in his right hand:'},
      {rep: /^At da propitius pacem he signs himself with the paten/, by: 'Holding the parts of the Host as if joined, aloud:'}
    ],
    // the Offertory (Modus VII.2-5, data/rubtext.js modus-vii-2 … modus-vii-5). The Dominican Ordo has no Veni sanctificator:
    // the host and the chalice are offered together with Suscipe sancta Trinitas
    offertory: [
      // VII.2: "then he lays his hands on the altar and says Quid retribuam, raising them, and at Calicem salutaris joining them"
      {rep: /^At the middle he uncovers the chalice and sets the veil aside; laying his hands on the altar, he says/, by: 'At the middle he uncovers the chalice and sets the veil aside; he lays his hands on the altar and says, raising them:'},
      {line: 'Quid retríbuam', at: 'Cálicem salutáris', en: 'I will take the chalice', r: 'At Calicem salutaris he joins his hands:', ref: ['modus-vii-2']},
      // VII.3: "he takes the chalice, with the paten and the host upon it, in both hands, and raising it above the corporal to the
      // height of his breast, holding the middle of the chalice with the right hand and the foot with the left, he says the
      // prayer with his eyes raised to God"
      {rep: /^Raising the chalice, with the paten and host on it, to the height of his breast, he offers them/, by: 'Raising the chalice, with the paten and the host upon it, above the corporal to the height of his breast, the right hand at its middle and the left at its foot, he offers them, his eyes raised to God:'},
      // VII.4: "he begins In spiritu humilitatis, bowing profoundly to the altar, and at et placeat tibi he stands erect"
      {line: 'In spíritu humilitátis', at: 'et pláceat tibi', en: 'and be pleasing to thee', r: 'At et placeat tibi he stands erect:', ref: ['modus-vii-4']},
      // VII.5: "Turned to the people, with hands raised and extended, he says in a moderate voice: Orate fratres. With hands joined
      // before his breast, continuing secretly: ut meum … he completes the circle towards the Gospel corner"; by the tabernacle
      // or the exposed Sacrament he turns back the way he came (Varia II.10, II.7: the lines these replace)
      {rep: /^Without kissing the altar he turns to the people, says Orate fratres/, by: 'Without kissing the altar he turns to the people and, with hands raised and extended, says in a moderate voice:'},
      {rep: /^He steps towards the Gospel side and turns to the people by his right, so as not to turn his back to the tabernacle; he says Orate fratres/, by: 'He steps towards the Gospel side and turns to the people by his right, so as not to turn his back to the tabernacle; with hands raised and extended he says in a moderate voice:'},
      {rep: /^He genuflects, steps towards the Gospel corner and turns to the people; he says Orate fratres/, by: 'He genuflects, steps towards the Gospel corner and turns to the people; with hands raised and extended he says in a moderate voice:'},
      {line: 'Oráte, fratres', at: 'ut meum ac vestrum', en: 'that my sacrifice', ref: ['modus-vii-5'], alt: [
        {'if': '!sac', r: 'With hands joined before his breast he continues secretly, completing the circle:'},
        {'if': 'tab', r: 'With hands joined before his breast he continues secretly, and returns the same way:'},
        {'if': 'exp', r: 'With hands joined before his breast he continues secretly, and returns the same way, genuflecting:'}]}
    ],
    // the commixtion, the prayer before Communion, the priest's Communion and the ablutions (Modus XIII.1-2, XIV.1-2). The
    // Dominican priest's Communion has no Panem caelestem, Domine non sum dignus, Quid retribuam (said at the Offertory) or
    // Sanguis: he receives the Host saying Corpus et Sanguis … custodiant me, then the Blood saying nothing (XIII.2)
    communion: [
      // XIII.1: "Then he says secretly: Haec sacrosancta commixtio, and at once reverently lets fall into the chalice the particle
      // of the Host which he holds in the right hand, continuing the words"
      {rep: /^Letting the particle fall into the chalice, he says secretly/, by: 'Then he says secretly:'},
      {line: 'Hæc sacrosáncta', at: 'Córporis et Sánguinis', en: 'of the Body and Blood', r: 'At once he reverently lets fall into the chalice the particle of the Host he holds in his right hand, continuing:', ref: ['modus-xiii-1']},
      // XIII.2: "With what devotion he can he says the prayer Domine Jesu Christe, Fili Dei vivi; when it is finished he commends
      // himself to the Lord in a short mental prayer, adding no other prayer, nor does he strike his breast; but with his head
      // only bowed, holding the chalice in his right hand, he at once takes the sacred Body of Christ"
      {rep: /^With head bowed, he says with all devotion this one prayer/, by: 'With what devotion he can, he says the prayer:'},
      {rep: /^Holding the chalice in his right hand, he receives the Host, saying/, by: 'The prayer finished, he commends himself to the Lord in a short mental prayer, adding no other prayer and not striking his breast; then, with his head only bowed and holding the chalice in his right hand, he receives the Host, saying:'},
      // XIV.1: "carrying the chalice in both hands, he goes to the Epistle corner for the ablution, which is poured of wine alone,
      // saying nothing … The second ablution, of wine and water, he receives over his fingers, saying secretly: Quod ore
      // sumpsimus; then he wipes the fingers with the purificator, and afterwards … drinks it, wiping his mouth with the
      // purificator, and lastly the chalice"; XIV.2: "covering it with the pall and veil; and bowing his head to the cross, he
      // goes to the Missal (which the server will have carried to the Epistle corner)"
      {rep: /^He takes the first ablution, of wine, saying nothing/, by: 'Carrying the chalice in both hands, he goes to the Epistle corner and takes the first ablution, of wine alone, saying nothing; at the second, of wine and water poured over his fingers, he says secretly:'},
      {rep: /^He wipes his fingers and the chalice and covers it; then he goes to the Missal/, by: 'He wipes his fingers with the purificator, drinks the second ablution, and wipes his mouth and the chalice; he covers the chalice and, bowing his head to the cross, goes to the Missal at the Epistle corner and reads the Communion.'}
    ],
    // the Placeat, the blessing and the last Gospel (Modus XV.2-3)
    end: [
      // XV.2: "bowing profoundly … with hands joined he says secretly: Placeat tibi sancta Trinitas; this said, at Per Christum he
      // stands erect and kisses the altar. Turned to the people, he gives the blessing with the right hand fully extended,
      // laying the left on his breast, signing the people with a single cross"
      {rep: /^Turned back to the altar, bowing profoundly, he says secretly/, by: 'Turned back to the altar, bowing profoundly, with hands joined he says secretly:'},
      {line: 'Pláceat tibi', at: 'Per Christum', en: 'Through Christ', r: 'At Per Christum he stands erect and kisses the altar:', ref: ['modus-xv-2']},
      {rep: /^At Per Christum he kisses the altar; then, turning to the people, he blesses them/, by: 'Turned to the people, he blesses them with the right hand fully extended, the left laid on his breast, signing them with a single cross:'},
      {rep: /^At Per Christum he kisses the altar, and turns towards the Pope/, by: 'He turns towards the Pope; kneeling as if asking leave to bless, he blesses the people on the side away from the Pope:'},
      {rep: /^At Per Christum he kisses the altar, and turns towards the Bishop/, by: 'He turns towards the Bishop; bowing as if asking leave to bless, he blesses the people on the side away from the Bishop:'},
      {drop: /^At Per Christum he kisses the altar\.$/},
      // XV.3: "In saying Dominus vobiscum he signs a cross with his thumb on the altar at the place of the Gospel, or on the book …
      // In saying Initium, etc., he signs his forehead, mouth and breast with the sign of the cross with his thumb, and his whole
      // person, as was done at the first Gospel … as he continues the Gospel with hands joined, he looks towards the Gospel
      // corner … When he comes to Et Verbum caro factum est, he genuflects on the right knee, and at et habitavit in nobis
      // rises. The server answers: Deo gratias; and the priest signs his whole person as above". (A proper last Gospel,
      // lastGospel39, takes the place of John 1 with its cut and its genuflexion.)
      {rep: /^At the Gospel side he signs the altar with his thumb/, by: 'At the Gospel corner, in saying Dominus vobiscum, he signs a cross with his thumb on the altar at the place of the Gospel, or on the book:'},
      {before: 'Inítium sancti Evangélii', r: 'In saying Initium, etc., he signs his forehead, mouth and breast with his thumb, and his whole person, as at the first Gospel:', ref: ['modus-xv-3']},
      {before: 'Sequéntia sancti Evangélii', r: 'In saying Initium, etc., he signs his forehead, mouth and breast with his thumb, and his whole person, as at the first Gospel:', ref: ['modus-xv-3']},
      {before: 'In princípio erat Verbum', r: 'He continues the Gospel with hands joined, looking towards the Gospel corner:', ref: ['modus-xv-3']},
      {line: 'In princípio erat Verbum', at: 'Et Verbum caro', en: 'And the Word was made flesh', trim: ['(Hic genuflectitur.)', '(Here all genuflect.)'], r: 'At Et Verbum caro factum est he genuflects on the right knee, rising at et habitavit in nobis:', ref: ['modus-xv-3']},
      {before: 'Deo grátias', r: 'At the answer Deo gratias he signs his whole person as at Initium:', ref: ['modus-xv-3']}
    ]
  };
  // a Mass with no last Gospel (Holy Week, HW.noLastGospel): the Placeat and the blessing as above
  ORDO_CUES.endNoGospel = ORDO_CUES.endHolyThursday = ORDO_CUES.end;
  function cueLines(lines, cues) {
    var out = [];
    lines.forEach(function (l) {
      if (l.r) {
        if (cues.some(function (c) { return c.drop && c.drop.test(l.r) && (!c.low || state.ordo === 'low'); })) return;
        var rp = cues.filter(function (c) { return c.rep && c.rep.test(l.r) && (!c.low || state.ordo === 'low'); })[0];
        out.push(rp ? {r: rp.by, m: l.m, 'if': l['if'], ref: l.ref} : l);
        return;
      }
      var la = l.la || '';
      // a cue's direction line: its own ref (the Modus paragraph, opened from the direction) when it has one; alt gives one
      // direction per circumstance ({if, r}: e.g. the way he turns back at the Orate fratres, by the tabernacle or not),
      // each shown only when its condition and the line's hold
      var cueOut = function (c, kind) {
        (c.alt || [{r: c.r}]).forEach(function (v) {
          var o = {r: v.r, m: l.m, 'if': [l['if'], v['if']].filter(Boolean).join(',') || undefined, cue: kind};
          if (c.ref) o.ref = c.ref;
          out.push(o);
        });
      };
      cues.forEach(function (c) { if (c.before && la.indexOf(c.before) === 0) cueOut(c, 'b'); });
      var cuts = cues.filter(function (c) { return c.at && la.indexOf(c.line) === 0; });
      if (!cuts.length) { out.push(l); return; }
      var en = l.en || '', pl = 0, pe = 0, parts = [];
      cuts.forEach(function (c) {
        var a = la.indexOf(c.at, pl + 1), e = en.indexOf(c.en, pe + 1);
        if (a <= pl || e <= pe) return;   // not in this text: no cut
        var xl = la.slice(pl, a), xe = en.slice(pe, e);
        if (c.trim) { xl = xl.replace(c.trim[0], ''); xe = xe.replace(c.trim[1], ''); }   // a note the direction now gives
        parts.push({la: xl.trim(), en: xe.trim(), c: c}); pl = a; pe = e;
      });
      if (!parts.length) { out.push(l); return; }
      parts.forEach(function (x, i) {
        var o = {}; Object.keys(l).forEach(function (n) { o[n] = l[n]; }); o.la = x.la; o.en = x.en;
        if (i) { delete o.w; o.cont = 1; }
        out.push(o); cueOut(x.c, 1);
      });
      var last = {}; Object.keys(l).forEach(function (n) { last[n] = l[n]; }); last.la = la.slice(pl).trim(); last.en = en.slice(pe).trim(); delete last.w; last.cont = 1;
      out.push(last);
    });
    return out;
  }
  function drawOrdo(k, R, it) {
    var O = window.ORDO, sec, lines;
    if (k === 'dismiss') { sec = {la: R.requiem ? 'Requiescant in pace' : R.dismiss === 'ite' ? 'Ite, missa est' : 'Benedicamus Domino', en: 'Dismissal'}; lines = O.dismiss[R.requiem ? 'req' : R.dismiss === 'ite' ? 'ite' : 'ben']; }
    else if (k === 'endNoGospel' || k === 'endHolyThursday') {
      sec = O.end; var el0 = secLines(O.end), eg = el0.findIndex(function (l) { return /^At the Gospel side/.test(l.r || '') || /^Dóminus vobíscum/.test(l.la || ''); }); lines = el0.slice(0, eg);
      // "dicit more solito Pláceat tibi, sancta Trínitas, sed omittit benedictionem" (Missale O.P. 1965, p. 123)
      if (k === 'endHolyThursday') lines = lines.filter(function (l) { return !/^(Benedíctio Dei|Amen\.)/.test(l.la || '') && !/bless|bow their heads|Gospel corner|last Gospel/.test(l.r || ''); });
    }
    else { sec = O[k]; if (!sec) return null; lines = it && it.basic ? sec.lines : it && it.full && sec.adv ? sec.adv : secLines(sec); }   // it.basic / it.full: the booklet's Rubrics setting   // it.full: the booklet's plain Canon, with its rubrics
    // the Full directions (sec.adv) are in use: noted here, before the changes below make a new list (commRep, a proper Canon)
    var advOn = k === 'endNoGospel' || k === 'endHolyThursday' ? fullRub() && !!O.end.adv : !!(sec && sec.adv && lines === sec.adv);
    if (k === 'foot' && it && it.ash60 && window.ASHES && ASHES.foot60) lines = ASHES.foot60(lines, it.ash60);   // 1960: Ash Wednesday (M65 p. 41), Candlemas (p. 382)
    // the Communion of the faithful: none, the simple rite, or (at a Conventual Mass) the Communion of the friars (commRep)
    if (k === 'communion' && window.ORDO) lines = commRep(lines);
    if (R.requiem && k === 'communion') lines = lines.filter(function (l) { return !/^Pax tibi/.test(l.la || '') && !/^He kisses the lip of the chalice/.test(l.r || ''); });
    // Maundy Thursday "Dicatur Agnus Dei, sed pax non detur" (p. 163); Holy Saturday "nec pax detur" (p. 190)
    if (k === 'communion' && (state.hwr === '1939' ? /^Quad6[hs]$/ : /^Quad6h$/).test(state.key)) lines = lines.filter(function (l) { return !/^Pax tibi/.test(l.la || '') && !/^He kisses the lip of the chalice|\bthe Pax\b/.test(l.r || ''); });
    // Holy Saturday: no Offertory (p. 188)
    if (it && it.noOff) lines = lines.filter(function (l) { return !/(reads|says) the Offertory/.test(l.r || ''); }).map(function (l) {
      return l.r ? {r: l.r.replace(/^Then he says Oremus, and the Offertory\.$/, 'Then he says Oremus; the Offertory is not said.').replace(/^The Offertory said, raising/, 'Raising'), m: l.m, 'if': l['if'], ref: l.ref} : l;
    });
    // the 1959 data only in the 1959 form; the 1939 form has its own (HW39, and the Canon from HW_TEXT)
    var HWk = state.hwr !== '1939' ? window.HOLYWEEK && HOLYWEEK[state.key] : HW39[state.key];
    if (k === 'dismiss' && HWk && HWk.alleluiaDismiss) lines = lines.map(function (l) { return {w: l.w, la: l.la.replace(/\.$/, ', allelúia, allelúia.'), en: l.en.replace(/\.$/, ', alleluia, alleluia.')}; });
    // at a private Mass of Palm Sunday the Gospel of the blessing is the last Gospel
    var HW = HWk;
    if (k === 'canon') { var c39 = hwCanon39(); if (c39) HW = {canon: c39.canon}; }
    if (k === 'canon' && !(HW && HW.canon)) { var pc = properCanon(state.key, state.date); if (pc) HW = {canon: pc}; }
    if (k === 'canon' && HW && HW.canon) {
      lines = lines.map(function (l) {
        var hit = l.la && Object.keys(HW.canon).filter(function (w) { return l.la.indexOf(w) === 0; })[0];
        if (!hit) return l;
        var v = HW.canon[hit];
        // "Qui prídie … hódie, accépit panem, et réliqua ut in Canone" (p. 163): the proper opening, then the Canon's words
        if (v[2]) {
          var pa = v[0].indexOf('accépit panem'), a = l.la.indexOf('accépit panem'), pe = v[1].indexOf('took bread'), e = l.en.indexOf('took bread');
          if (pa > 0 && a > 0) return {w: 'P', la: v[0].slice(0, pa) + l.la.slice(a), en: pe > 0 && e > 0 ? v[1].slice(0, pe) + l.en.slice(e) : v[1]};
        }
        return {w: 'P', la: v[0], en: v[1]};
      });
    }
    if (k === 'end' && HW && HW.lastGospel && state.ordo === 'low') {
      lines = lines.map(function (l) {
        if (/^Inítium sancti Evangélii/.test(l.la || '')) return {w: 'P', la: 'Sequéntia sancti Evangélii secúndum Matthǽum.', en: 'The continuation of the holy Gospel according to Matthew.'};
        if (/^In princípio erat Verbum/.test(l.la || '')) return {read: HW.lastGospel};
        return l;
      });
    }
    // Full rubrics: each direction at the very words it governs, splitting the prayer there (Joseph, 6 Dec 2026: "put rubrics
    // where they would be most helpful … look at the canon"). From the Modus et Ritus dicendi Missam, Missale O.P. 1939,
    // IX-XII (data/rubtext.js modus-ix-1 … modus-xii-3). Only on the Full directions (sec.adv); a cue whose words are not in the
    // line (a proper Canon text, Holy Week) is left out, so nothing is ever cut in the wrong place.
    var fullOn = it && it.basic ? false : it && it.full ? true : fullRub();
    // (a section with Full directions: only when they are the lines in use, advOn above; the Communion's lines and a proper
    // Canon are always new lists, so "not the basic list" would also cut the basic prayers)
    if (sec && lines && ORDO_CUES[k] && (sec.adv ? advOn : fullOn)) lines = cueLines(lines, ORDO_CUES[k]);
    if (k === 'end') lines = lastGospel39(lines);   // the proper last Gospels, 1939 (Rubr. gen. XVI.2, M39 pp. 54-55)
    if (toned() && k === 'canon') {
      var n = lines.length;
      if (n > 1 && /^Per ómnia sǽcula sæculórum/.test(lines[n - 2].la || '') && /^Amen/.test(lines[n - 1].la || '')) lines = lines.slice(0, n - 2);
    }
    if (toned() && k === 'pater') {
      // Missale O.P. 1939, Appendix: the ferial chant in feasts of three lessons, on ferias and in Masses for the Dead
      var sol = solemnDay(state.key, state.date) && !R.requiem, after = false, L2 = [];
      L2.push({r: 'The priest sings (' + (sol ? 'solemn' : 'ferial') + ' tone):'});
      L2.push({g: sol ? 'op-m39-pater-solemn' : 'op-m39-pater-ferial', nd: 1, en: 'World without end. ℟. Amen. Let us pray. Admonished by saving precepts, and following the divine institution, we make bold to say: Our Father … And lead us not into temptation. ℟. But deliver us from evil.'});
      // "Sed libera nos a malo": the choir sings it (the chant above; Graduale O.P. 1928, p. 139*); at a Solemn Mass the deacon and
      // the other ministers also answer it in a low voice (M39 p. 44, De officio ministrorum n. 24). Joseph, 3 Dec 17:28: print both
      if (state.ordo === 'solemn' || state.ordo === 'conv') {
        L2.push({r: 'The choir sings ℟. Sed líbera nos a malo (Graduale O.P. 1928, p. 139*); the deacon and the other ministers answer it in a low voice (Missale O.P. 1939, p. 44, n. 24):'});
        L2.push({w: 'S', la: 'Sed líbera nos a malo.', en: 'But deliver us from evil.'});
      }
      lines.forEach(function (l) {
        if (/^Líbera nos/.test(l.la || '')) after = true;
        if (!after) { if (l.r && /^His hands are laid on the corporal/.test(l.r)) L2.unshift(l); else if (l.r && /^The ministers answer in a low voice/.test(l.r)) return; else if (l.r) L2.push(l); else if (/^Amen\.$/.test(l.la || '') && l.w === 'P') L2.push(l); return; }
        if (/^Pax\s*✠?\s*Dómini/.test(l.la || '')) { L2.push({g: 'op-m39-pax', nd: 1, en: 'World without end. ℟. Amen. The peace ✠ of the Lord be ✠ always with ✠ you. ℟. And with thy spirit.'}); return; }
        if (/^Per ómnia sǽcula sæculórum\.?$/.test(l.la || '') || /^Amen\.$/.test(l.la || '') || /^Et cum spíritu tuo/.test(l.la || '')) return;
        L2.push(l);
      });
      lines = L2;
    }
    return drawSection({la: sec.la, en: sec.en, lines: lines, k: k, strip: sec.strip, linesOnly: !!(it && it.linesOnly)}, R);
  }
  // "For friars" (Joseph, 3 Dec 2026: "a rubric selection 'for friars' which will enable friars only rubrics such as prostration
  // on the forms during the canon"): the rubrics addressed to the friars in choir (data/friars.js, cited in tools/friars/rubrics.md),
  // put in red into the sections of the Order of Mass. Hash fr=1. Off: nothing changes.
  function friarsOn() { return state.fr === '1'; }
  // the day's prostrations, Caeremoniale O.P. 1869, nn. 787-789 (pp. 223-224): A at the first Collect, the first Postcommunion
  // and from the Sanctus to the Agnus Dei ("in omnibus Missis Feriarum Quadragesimae ... etiamsi non fiat Officium de Feria ...
  // item in Missis propriis de Feria, aut de Vigilia (exceptis Vigiliis Nativitatis et Epiphaniae D.), aut pro Defunctis, extra
  // Tempus Paschale, si tamen fiat Officium de Feria"); B the same "praeterquam ad Orationes" ("in Profestis diebus extra Tempus
  // Paschale ... Missa Dominicalis quae in Dominica non fuit celebrata vel Missa de Cruce ... nisi sint solemnes Votivae"); C "post
  // elevationem Calicis usque ad Pater noster tantum" in all other Masses. Both calendars, by the day's engine (question Q2)
  var frMemo = {};
  function friarsProstr() {
    var key = state.key, d = state.date; if (!d || !D.masses[key]) return 'C';
    var id = key + iso(d) + (cal60() ? '60' : '39'); if (frMemo[id]) return frMemo[id];
    var f = diffDays(d, easter(d.getFullYear())), sun = d.getDay() === 0, v = 'C';
    if (!sun && f >= -46 && f <= -4 && isTemporal(key)) v = 'A';   // Ash Wednesday to Wednesday of Holy Week
    else if (!paschaltide(d)) {
      var E = mr(), day = E.day(d) || {}, o = day.office || {}, t = day.temporal || (E.temporal ? E.temporal(d) : null) || {};
      var ofFeria = (o.kind === 'temporal' && (t.kind === 'feria' || t.kind === 'vigil')) || o.kind === 'vigil';
      var vot = D.sections.some(function (x) { return x.id === 'votivae' && x.items.indexOf(key) >= 0; });
      if (!sun && ofFeria && !vot && (isRequiem(key) || isTemporal(key) || isVigil(key)) && !/^(Dec24|Jan5a?)$/.test(key)) v = 'A';
      else if (!sun && (SUNDAY_MASS.test(key) || vot)) v = 'B';
    }
    return (frMemo[id] = v);
  }
  // the conditions of data/friars.js (x)
  function friarsX(x, R) {
    var P = state.parts || {}, has = function (p) { return (P[p] || []).length > 0; };
    var req = !!(R && R.requiem), tri = /^Quad6[hs]$/.test(state.key), d = state.date, pax, sol;
    if (x.indexOf('key:') === 0) return new RegExp('^(' + x.slice(4) + ')$').test(state.key || '');   // a line for certain days only (key:Pent0|Pasc6s)
    if (x === 'sun3') return !!d && d.getDay() === 0 && d.getDate() >= 15 && d.getDate() <= 21;   // the third Sunday of the month (Caer. n. 1739)
    // the cappa at Mass (Caer. n. 568): All Saints to Holy Saturday, on Doubles, the Sundays of Advent and Septuagesima-Lent, All Souls, Ash Wednesday
    if (x === 'cappa') return !!d && (d.getMonth() >= 10 || diffDays(d, easter(d.getFullYear())) < 0) && (dayRank(state.key, d).dup || /^(S1102(_[23])?|5aw)$/.test(state.key) || (d.getDay() === 0 && (/^Adv[1-4]$/.test(state.key) || inSeptLent(d))));
    if (x === 'salve') return (P['in'] || []).some(function (c) { var z = D.chants[c.id]; return z && /^Salve,? sancta parens/i.test(clean(z.i || '')); });
    if (/^has(Gr|Al|Tr|Se)$/.test(x)) return has(x.slice(3).toLowerCase());
    if (x === 'commFriars') return commOf() === 'friars';
    if (x === 'commOther') return commOf() === 'simple';
    if (req || tri) return false;   // no Pax at all (M39 p. 44, n. 25)
    if (cal60()) {
      // the 1960 calendar keeps M39 n. 25 (Joseph, RULINGS.md 3 Dec 2026 17:07: the 1939 rubrics; where a 1939 rule needs a
      // rank the 1960 calendar lacks, the nearest 1960 class): "Duplex and above" and Sundays -> Sundays
      // and feasts of the I-III class (not ferias, vigils or votive Masses of the IV class); "magnae solemnitates" -> the I class
      var t = d ? (mr().day(d) || {}).temporal || {} : {}, R4p = d ? rubrics60(state.key, d) : null;
      var feria = !!d && d.getDay() !== 0 && ((isTemporal(state.key) && t.kind === 'feria') || isVigil(state.key) || !!(R4p && R4p.votive === 4));
      sol = isTemporal(state.key) ? temporalClass(state.key, d) === 1 : feastClass(state.key) === 1;
      pax = !feria;
    } else {
      // M39 n. 25: "In Dominicis autem diebus, et festis Duplicibus, et supra ... Porro in magnis solemnitatibus"
      var dr = dayRank(state.key, d); pax = dr.sun || dr.dup; sol = dr.sol;
    }
    if (x === 'pax') return pax && !sol;
    if (x === 'paxSol') return pax && sol;
    if (x === 'noPax') return !pax;
    return false;
  }
  function friarsLines(k, lines, R) {
    var F = window.FRIARS; if (!F || !k) return lines;
    var md = modeOf(), cal = cal60() ? '60' : '39', pr = null, out = lines.slice(), starts = [], ends = [];
    F.forEach(function (f) {
      if (f.k !== k || (f.m && f.m.indexOf(md) < 0) || (f.cal && f.cal !== cal)) return;
      if (f.pr && f.pr.indexOf(pr || (pr = friarsProstr())) < 0) return;
      if ((f.x && !friarsX(f.x, R)) || (f['if'] && !holds(f['if'], R))) return;
      var ln = {r: f.r, cite: f.cite, ref: f.ref, fr: f.id};   // the citation is drawn by rubLine (citeNodes), with links
      if (!f.at || f.at === 'end') { ends.push(ln); return; }
      if (f.at === 'start') { starts.push(ln); return; }
      var re = new RegExp(f.at.re), i = -1;
      for (var j = 0; j < out.length && i < 0; j++) if (!out[j].fr && re.test(out[j].la || out[j].r || '')) i = j;
      if (i < 0) { if (!f.at.need) ends.push(ln); return; }
      if (!f.at.before) { i++; if (f.at.skip && out[i] && new RegExp(f.at.skip).test(out[i].r || '')) i++; }
      while (out[i] && out[i].fr) i++;
      out.splice(i, 0, ln);
    });
    return starts.length || ends.length || out.length !== lines.length ? starts.concat(out, ends) : lines;
  }
  function drawSection(sec, R) {
    var mode = modeOf(), lines = sec.lines, k = sec.k;
    if (friarsOn()) lines = friarsLines(k, lines, R);   // "For friars": the choir's rubrics (data/friars.js)
    lines = lines.filter(function (l) { return showLine(l, R); });
    if (!lines.length) return null;
    var b0 = gospelBook();
    if (k === 'gospel' && b0 && EV_LA[b0]) lines = lines.map(function (l) { return /secúndum N\./.test(l.la || '') ? {w: l.w, la: l.la.replace('N.', EV_LA[b0] + '.'), en: l.en.replace(/according to N\./, 'according to ' + EV_EN[b0] + '.')} : l; });
    if (mode !== 'l' && !pewsView() && /^(collect|offerDial|post|postEnd|gospel)$/.test(k || '')) lines = singLines(lines);   // in the pews: as text (toned)
    lines = pewsResp(k, lines, R);   // ... with the people's answers in notes
    if (R.requiem) lines = lines.filter(function (l) { return !/^(Benedíctio Dei omnipoténtis|Amen\.$)/.test(l.la || '') || k !== 'end'; });
    if (HWP && !BOOKP) hwSec = sec.en || sec.la;
    if (sec.linesOnly) return {la: sec.la, en: sec.en, lines: lines};   // the booklets (js/booklet.js) lay the lines out themselves
    var box = el('section', {class: 'part ordo' + (sec.strip ? ' rubstrip' : ''), 'data-part': 'ordo'});
    if (!sec.strip) box.appendChild(el('div', {class: 'part-head'}, [el('h2', {text: sec.la}), el('span', {class: 'incipit', text: sec.en})]));
    lines.forEach(function (l, i) {
      if (l.r) { box.appendChild(rubLine(l)); return; }
      if (l.rg) { box.appendChild(respLine(l.rg, l.la, l.en, l.fix)); return; }
      if (l.read && l.type === 'Psalmus' && HWP) { if (!box.querySelector('.hw-ps7')) box.appendChild(psalms7(lines)); return; }
      if (l.read) { box.appendChild(drawReading(l.r33 ? Object.assign({}, l.r33, {said: true, title: '', title_en: ''}) : {type: l.type || 'Gospel', ref: l.read})); return; }
      if (l.g || l.gabc) {
        if (l.n) box.appendChild(el('p', {class: 'hw-chant-n', text: HWP && !BOOKP ? hwClean(l.n) : l.n}));
        box.appendChild(l.gabc ? gabcBox(l.gabc) : chantBox(l.g, l.nd ? {noDrop: true} : undefined));
        if (l.en) box.appendChild(el('p', {class: 'en-text tone-en', lang: 'en', text: l.en}));
        return;
      }   // a chant of the 1959 Holy Week (gabc/op59-*)
      var near = function (j) { return lines[j] && lines[j].w === 'S'; };
      var mark = l.nm || l.w === 'C' || /^(℟|℣|Ant\.)/.test(l.la) ? '' : l.w === 'S' ? '℟. ' : (l.w === 'D' || near(i + 1) || near(i - 1)) && l.la.length < 140 ? '℣. ' : '';
      box.appendChild(el('div', {class: 'r-cols o-line'}, [
        el('p', {class: 'la', lang: 'la'}, [mark ? el('span', {class: 'o-mark', text: mark}) : null, l.la]),
        el('p', {class: 'en-text', lang: 'en'}, [mark ? el('span', {class: 'o-mark', text: mark}) : null, l.en])]));
    });
    return box;
  }
  // the Collect, Secret or Postcommunion of the day
  function flectamusDay(key, d) {
    return isTemporal(key) && /^(5a[whfs]|Quad[1-6][mtwhfs])$/.test(key) && !/^Quad6[hfs]$/.test(key) && !(d && d.getDay() === 0);
  }
  // the seven Penitential Psalms, verse by verse as the Rites have them (the Processionary of 1930), each folded under its name
  function psalms7(lines) {
    var w = el('div', {class: 'hw-ps7'}), want = lines.filter(function (l) { return l.type === 'Psalmus'; }).map(function (l) { return +l.read.replace(/^Psalmi (\d+).*/, '$1'); });
    fetch('data/rites/psalms.json').then(function (r) { return r.json(); }).then(function (J) {
      J['1930'].filter(function (q) { return want.indexOf(q.n) >= 0; }).forEach(function (q) {
        w.appendChild(el('details', {class: 'hw-fold'}, [el('summary', null, [el('span', {class: 'la', text: 'Psalmus ' + q.n}), el('span', {class: 'en-text', text: q.v[0][1].split(/[*,:]/).slice(0, 2).join(',').trim()})])].concat(q.v.map(function (v) {
          return el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la', text: v[1]}), el('p', {class: 'en-text', lang: 'en', text: v[2]})]);
        }))));
      });
    });
    return w;
  }
  function chantBox(id, o) {
    var cb = el('div', {class: 'chant'});
    loadGabc(id).then(function (t) { var g = splitGabc(t); renderInto(cb, g.body, g.header, null, o); }, function (e) { showError(cb, e); });
    return cb;
  }
  // a chant made here (the tones of the prayers and readings), drawn without a large initial
  function gabcBox(gabc) {
    var cb = el('div', {class: 'chant tone'});
    renderInto(cb, gabc, {}, null, {noDrop: true});
    return cb;
  }
  var EV_LA = {Matthæus: 'Matthǽum', Marcus: 'Marcum', Lucas: 'Lucam', Joannes: 'Ioánnem', Ioannes: 'Ioánnem'};
  var EV_EN = {Matthæus: 'Matthew', Marcus: 'Mark', Lucas: 'Luke', Joannes: 'John', Ioannes: 'John'};
  function gospelBook() { var g = state._gos; return g && g.ref ? g.ref.split(' ')[0] : null; }
  function isSung() { return state.ordo === 'sung' || state.ordo === 'solemn' || state.ordo === 'conv'; }
  // "In the pews" (Settings, I am; Joseph, 3 Dec 2026): at a sung Mass the people sing the Ordinary and the responses, so
  // those keep their notes; the choir's propers and the ministers' readings are shown as text with the translation
  // each part of the Mass page has what that person needs, and Study has everything (Joseph, 3 Dec 2026, 23:22: "On the main
  // page ... each part should have exactly what he needs, then the study section should have everything")
  function roleNow() { try { return /booklet\.html/.test(location.pathname) ? '' : localStorage.getItem('role') || ''; } catch (e) { return ''; } }
  function studyNow() { return !!(document.body && document.body.classList.contains('study')); }
  function priestView() { return roleNow() === 'priest' && !studyNow(); }
  // the day's propers to read, in Latin and English, opened by the Propers button on a phone (index.html?p; Joe, 17 Dec 2026:
  // "it should take you to a nice page where the propers are in Latin and English"): read as in the pews, the propers only
  function propView() { return /[?&]p\b/.test(location.search) && !/booklet\.html/.test(location.pathname); }
  // ... read (the Latin with its translation) or chant (the propers in notes), the switch at the top of that page (Joe, 17 Dec 2026)
  function propRead() { try { return sessionStorage.getItem('propMode') !== 'chant'; } catch (e) { return true; } }
  function pewsView() { try { return (propView() || localStorage.getItem('role') === 'pews') && !/booklet\.html/.test(location.pathname) && !studyNow(); } catch (e) { return false; } }
  // what the priest or deacon sings is shown in notes only to those who sing it: in the pews the words and the people's own
  // responses as text (Joseph, 4 Dec 2026: "Pews at a Sung/Solemn Mass get no chant for what the priest or deacon sings ... They
  // get the words, plus their own responses as text"); the Ordinary and the Asperges antiphon stay in notes (the people sing them)
  function toned() { return isSung() && !pewsView(); }
  // ... but the people's own answers keep their notes (Joseph, 4 Dec 2026, 23:29: "Make sure all the peoples responses are
  // still notated in the pew view"): the answer is cut out of the chant that holds it (respPiece) and drawn under the
  // priest's words (respLine); if it cannot be found it is shown as text
  function plainKey(s) { return (s || '').replace(/<sp>[^<]*<\/sp>/g, '').replace(/<[^>]*>/g, '').replace(/[{}]/g, '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/æ/g, 'ae').replace(/œ/g, 'oe').replace(/j/g, 'i').replace(/[^a-z]/g, ''); }
  function respPiece(body, text) {
    var want = plainKey(text), re = /([^()]*)\(([^)]*)\)/g, m, T = [];
    if (!body || !want) return null;
    while ((m = re.exec(body))) T.push({t: plainKey(m[1]), s: m.index === 0 || /^\s/.test(m[1]), a: m.index + m[1].length - m[1].replace(/^\s+/, '').length, b: m.index + m[0].length});
    for (var i = 0; i < T.length; i++) {
      // whole words only: in a prayer's tone "perpé-tu-a men-tis" also spells "amen" (Joseph, 5 Dec 2026: "this amen is just wrong chant")
      if (!T[i].t || !T[i].s || want.indexOf(T[i].t) !== 0) continue;
      var acc = '', j = i;
      while (j < T.length && acc.length < want.length) acc += T[j++].t;
      if (acc !== want || (j < T.length && T[j].t && !T[j].s)) continue;
      var cl = body.slice(0, T[i].a).match(/\(([cf]b?[1-4])\)/g), clef = cl ? cl[cl.length - 1] : '(c4)';
      return clef + ' ' + body.slice(T[i].a, T[j - 1].b).replace(/<sp>R\/<\/sp>\.?\s*/g, '') + ' (::)';   // (℟. is on the English line)
    }
    return null;
  }
  // src: a chant's id, or {gabc: body}; fix: a change made to the chant before it is cut (a Preface's, the dismissal's)
  function respLine(src, la, en, fix) {
    // one ℟. before the staff, the Play button beside it, the English under it (style.css .o-resp; Joseph, 5 Dec 2026: "in the pews
    // at a sung mass, some of the responses look awful")
    var w = el('div', {class: 'o-resp'}), cb = el('div', {class: 'chant tone'}), txt = la.replace(/^℟\.\s*/, '');
    var lead = el('span', {class: 'o-mark r-lead', 'aria-hidden': 'true', text: '℟.'});
    w.appendChild(lead); w.appendChild(cb);
    if (en && !/^Amen\.?$/.test(txt)) w.appendChild(el('p', {class: 'en-text tone-en', lang: 'en'}, [el('span', {class: 'o-mark', text: '℟. '}), en.replace(/^℟\.\s*/, '')]));   // (Amen needs no English)
    var asText = function () { w.classList.add('as-text'); lead.remove(); Array.prototype.forEach.call(w.querySelectorAll(':scope > .tone-en'), function (x) { x.remove(); }); cb.replaceWith(el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la'}, [el('span', {class: 'o-mark', text: '℟. '}), txt]), el('p', {class: 'en-text', lang: 'en'}, [el('span', {class: 'o-mark', text: '℟. '}), (en || '').replace(/^℟\.\s*/, '')])])); var e2 = w.querySelector('.tone-en'); if (e2) e2.remove(); };
    // a short staff, as long as the answer (not the whole column): its width foreseen from its letters and notes
    var go = function (body) {
      var pc = respPiece(fix ? fix(body) : body, txt); if (!pc) return asText();
      var nl = pc.replace(/<[^>]+>|\([^)]*\)/g, '').length, nn = (pc.match(/\(([^)]*)\)/g) || []).join('').replace(/[^a-mA-M]/g, '').length;
      var cw = Math.min((massW() || 600) - 84, 720);   // (less the ℟. margin and the Play button's column: style.css .o-resp)
      var wd = Math.min(cw, (70 + nl * 13 + nn * (window.exsurge && exsurge.opReady ? 15 : 9)) * noteK()); cb.style.width = wd + 'px';   // (style.css .o-resp: never wider than the column)
      // once drawn, the staff stops at the final bar (exsurge draws its lines across the whole width)
      var mo = new MutationObserver(function () {
        var svg = cb.querySelector('svg'); if (!svg) return; mo.disconnect();
        requestAnimationFrame(function () {
          try {
            var right = 0;
            svg.querySelectorAll('.ChantNotationElement, text.lyric').forEach(function (n) { var r = n.getBoundingClientRect(); if (r.width) right = Math.max(right, r.right); });
            if (!right) return;
            var x2 = 0;
            svg.querySelectorAll('line.staffLine').forEach(function (ln) { var pt = svg.createSVGPoint(); pt.x = right + 1; pt.y = 0; x2 = pt.matrixTransform(ln.getScreenCTM().inverse()).x; ln.setAttribute('x2', x2); });
            // ... and the box stops there too, so that the Play button sits just after the final bar
            var vb = (svg.getAttribute('viewBox') || '').split(/[\s,]+/).map(Number);
            if (x2 && vb.length === 4 && x2 + 2 < vb[2]) { var k = cb.clientWidth / vb[2]; vb[2] = Math.ceil(x2 + 2); svg.setAttribute('viewBox', vb.join(' ')); cb.style.width = (vb[2] * k) + 'px'; }
          } catch (e) { /* the full staff stays */ }
        });
      });
      mo.observe(cb, {childList: true, subtree: true});
      renderInto(cb, pc, {}, null, {noDrop: true, width: wd / noteK()});
    };
    if (typeof src === 'string') loadGabc(src).then(function (t) { go(splitGabc(t).body); }, asText); else go(src && src.gabc);
    return w;
  }
  // in the pews at a sung Mass: which chant holds each answer of the people in a section of the Order of Mass
  function pewsResp(k, lines, R) {
    if (!(isSung() && pewsView()) || !/^(collect|offerDial|post|postEnd|gospel|canon|pater|dismiss)$/.test(k || '')) return lines;   // (the last Gospel is said)
    var sol = solemnDay(state.key, state.date) && !(R && R.requiem), pat = sol ? 'op-m39-pater-solemn' : 'op-m39-pater-ferial', b = gospelBook(), afterPax = false;
    var it = k === 'dismiss' ? ordinaryIds().it : null, ben = rubricsOf(state.key, state.date).dismiss === 'ben';
    return lines.map(function (l) {
      if (/^Pax/.test(l.la || '')) afterPax = true;
      if (l.w !== 'S' || !l.la) return l;
      var src = null, fix = null;
      if (/^Et cum spíritu tuo/.test(l.la)) src = k === 'pater' ? 'op-m39-pax' : '7339';
      else if (/^Glória tibi, Dómine/.test(l.la) && b && window.OPMassTones && OPMassTones.sequentia) { var sq = OPMassTones.sequentia(b); if (sq) src = {gabc: sq}; }
      else if (/^Sed líbera nos/.test(l.la)) src = pat;
      else if (/^Amen\.$/.test(l.la) && k === 'canon') src = pat;
      else if (/^Amen\.$/.test(l.la) && k === 'pater') src = 'op-m39-pax';
      else if (k === 'dismiss' && it) { src = it; fix = function (body) { return dismissGabc(body, ben); }; }
      return src ? {w: 'S', la: l.la, en: l.en, rg: src, fix: fix} : l;
    });
  }
  // the form of Mass as a letter of data/ordo.js (l Low, s Sung, m Solemn, c Conventual), and the circumstances chosen on the page
  function modeOf() { return {low: 'l', sung: 's', solemn: 'm', conv: 'c'}[state.ordo] || 'l'; }
  function commOf() { return state.comm || (state.ordo === 'conv' ? 'friars' : 'simple'); }
  function servOf() { return state.serv || (state.ordo === 'solemn' || state.ordo === 'conv' ? 'full' : 'one'); }
  function holds(cond, R) {
    if (!cond) return true;
    var inc = function (p, re) { return ((state.parts || {})[p] || []).some(function (c) { var x = D.chants[c.id]; return x && re.test(x.i || ''); }); };
    var or = window.ORATIONS && ORATIONS[state.key];
    var dr = dayRank(state.key, state.date), gl = !!(R && R.gloria), sd = dr.sun || dr.dup;
    // ministri-iv-2 (p. 41): "dum cantatur Gloria in excelsis in Dominicis diebus, et in festis Duplicibus, vel Kyrie eleison,
    // quando Gloria in excelsis a Septuagesima usque ad Pascha non dicitur": the Kyrie case is a Sunday's (Caer. 1869 n. 1022:
    // "vel dum cantatur Kyrie in Dominicis ... a Septuagesima usque ad Pascha"); on ferias the chalice comes at the entrance
    // (ministri-iii-1) (rubric_audit.md section 2, bug 5)
    var sept = !!(state.date && inSeptLent(state.date)), chgl = gl && sd, chky = !gl && sept && dr.sun;
    // one prayer only (ministri-xix-3, p. 44: "Si vero unica tantum Oratio dicenda sit"): no 2nd/3rd prayer, no Prayer over the people
    var onepr = /onepr/.test(cond) && !(or && or.sp) && D.masses[state.key] && !morePrayers('pc', D.masses[state.key]).length;   // (computed only where asked)
    // no Gloria Patri at the Introit (Rubr. gen. IX.1, p. 51): a Mass for the dead, and Passiontide when the Mass is de Tempore
    var nogp = !!(R && R.requiem) || (/^Quad[56]/.test(state.key) && state.key !== 'Quad5f');
    var fr = fullRub(), sac = fr ? state.sac : '', prel = fr ? state.prel : '';   // the circumstances are chosen only with the full rubrics
    var on = {tab: sac === 'tab', exp: sac === 'exp', sac: !!sac, pope: prel === 'pope', bp: prel === 'bp',
              prel: prel === 'pope' || prel === 'bp', mo: prel === 'mo', one: servOf() === 'one', full: servOf() === 'full', req: !!(R && R.requiem),
              flect: flectamusDay(state.key, state.date), sp: !!(or && or.sp), adjuva: inc('tr', /^Domine non secundum/), veni: inc('al', /^Veni Sancte Spiritus/), nogl: !gl,
              sun: dr.sun, dup: dr.dup, td: dr.td, sd: sd, thur: dr.thur, sol: dr.sol, sept: sept, chgl: chgl, chky: chky, chin: !chgl && !chky,
              onepr: !!onepr, nogp: nogp,
              // the three Masses of Christmas said by one priest (De defectibus IX.4, p. 24; Missal pp. 19-20)
              xmas12: /^Dec25_[12]$/.test(state.key), xmas3: state.key === 'Dec25_3'};
    return cond.split(',').every(function (c) { var neg = c.charAt(0) === '!', v = !!on[neg ? c.slice(1) : c]; return neg ? !v : v; });
  }
  // the full directions of the Missal (Ritus servandus), or the basic Order of Mass with its few directions
  function fullRub() { return state.rub === 'full'; }
  function rubPref() { try { return localStorage.getItem('rubrics') === 'full' ? 'full' : ''; } catch (e) { return ''; } }
  function secLines(sec) { return fullRub() && sec.adv ? sec.adv : sec.lines; }
  // the rank of the day, for the directions that depend on it (Missale O.P. 1939, Kalendarium, data/kalendar39.js); an approximation
  // until the full classification of days is built
  var KALRANK = null;
  function dayRank(key, d) {
    if (!KALRANK) { KALRANK = {}; var K = window.KAL39 || {}; Object.keys(K).forEach(function (md) { K[md].forEach(function (e) { if (e[2] && !KALRANK[e[2]]) KALRANK[e[2]] = e[1]; }); }); }
    var rank = KALRANK[key] || '', m = D.masses[key] || {}, t = titleText(key);
    if (isTemporal(key) && temporalClass(key, d) === 1 && /^(Dec25(_\d)?|Jan1|Epi|Pasc0|Asc|Pent0|CorpusChristi|SCJ|ChristusRex)$/.test(key)) rank = 'Totum Duplex';
    var sun = isSundayMass(key, d) || !!(d && d.getDay() === 0);
    var td = /Totum Duplex/.test(rank), dup = td || /^Duplex/.test(rank);
    var vot = D.sections.some(function (x) { return x.id === 'votivae' && x.items.indexOf(key) >= 0; }) && /Dominic|Thom|Sacrament|Corporis|Mari/.test(t);
    // ministri-vii-2 (p. 42): "Thuriferarius adsit in festis Simplicibus, et supra, et in Dominicis diebus, et in tertia Feria,
    // quando fit de B. Dominico, in quarta, quando de B. Thoma, vel de alio Sancto Ordinis, in quinta, quando de SS. Corpore
    // Christi, et in Sabbato, quando de B. Maria Virgine, et in die octava Simplicium Octavarum"; so xiv-2 (p. 44) for the paten
    // ("vel Octava Solemnis ... ceteris vero diebus patena a Subdiacono non teneatur"). In 1939 the days of the Time with incense
    // are its feasts and the days within their solemn octaves, not the Ember days, Advent and Holy Week ferias or vigils
    // (rubric_audit.md section 2, bug 6); the 1960 calendar keeps its classes (temporalClass).
    var timeFeast = isTemporal(key) && (cal60() ? temporalClass(key, d) <= 2 : /^(Dec25(_\d)?|Nat[12]|Jan1|Epi|EpiOct|Pasc0[mtwhfs]?|Asc|Pent0[mtwhfs]?|Pent1|CorpusChristi|SCJ|ChristusRex|Dedicatio|Quad6h)$/.test(key));
    var thur = sun || dup || /Simplex|Semiduplex|Novem|Octava sol/.test(rank) || vot || timeFeast;
    var sol = /^(Dec25(_\d)?|Pasc0|Asc|Pent0|CorpusChristi|S0815|S0804|S1101)$/.test(key);
    return {rank: rank, sun: sun, dup: dup, td: td, thur: thur, sol: sol};
  }
  function showLine(l, R) { return (!l.m || l.m.indexOf(modeOf()) >= 0) && holds(l['if'], R); }
  // a direction of the rubrics: the short form always shown; when it rests on paragraphs of the Missal, tapping it opens them (English)
  var COND_LABEL = {tab: 'Tabernacle', exp: 'Exposition', sac: 'Blessed Sacrament', pope: 'The Pope present', bp: 'Prelate present', prel: 'Prelate present', mo: 'Master of the Order', one: 'One acolyte', req: 'Requiem'};
  // a citation "M39 p. 40, n. 2; Caer. O.P. 1869, nn. 683-684, pp. 195-196" as nodes: each Caeremoniale number links to its
  // paragraph on its own page (caeremoniale.html#caer-683; tools/caer/ids.md)
  function citeNodes(c) {
    var out = [' ('];
    c.split('; ').forEach(function (part, i) {
      if (i) out.push('; ');
      var m = /^(Caer\. O\.P\. 1869, nn?\. )([\d, -]+?)(, pp?\..*)$/.exec(part);
      if (!m) { out.push(part); return; }
      out.push(m[1]);
      m[2].split(/(, |-)/).forEach(function (t) {
        out.push(/^\d+$/.test(t) ? el('a', {class: 'caer-ln', href: 'caeremoniale.html#caer-' + t, text: t}) : t);
      });
      out.push(m[3]);
    });
    out.push(')');
    return out;
  }
  // the Missal points to its own pages ("Secunda et tertia Oratio, pag. 63", "the absolution (p. 54)"): on the page the thing itself stands there, so the number is left out (26 Dec 2026)
  function hwNoPages() {
    if (!window.HW_TEXT || HW_TEXT.pg) return;
    var f = function (t) { return t.replace(/ \((?:pag|p)\. (?:54|165|185)\)/g, '').replace(/,\* pag\. 185/g, ',*').replace(' (Triduum O.P. 1927, pp. 276-281)', '').replace('The rest is done as on p. 188 and the following pages.', 'The rest is done as below.').replace(/, (?:pag|p)\. (?:54|63|65|139|185)(?=[:.,\s]|$)/g, ''); };
    (function w(o) { for (var k in o) { if (typeof o[k] === 'string') { if (/\bp(?:p|ag)?\. \d/.test(o[k])) o[k] = f(o[k]); } else if (o[k] && typeof o[k] === 'object') w(o[k]); } })(HW_TEXT);
    Object.defineProperty(HW_TEXT, 'pg', {value: 1});
  }
  function hwClean(t) { return t.replace(/\s*\((?:Cantus Gregoriani|Triduum ante|as in the|tone of the|the same melody as|ibid|The prayer for the Jews)[^)]*\)\.?/g, function (m) { hwCite(m.replace(/^\s*\(|\)\.?$/g, '')); return /^\s*\((?:Cantus|Triduum)[^)]*\.\)$/.test(m) ? '' : ''; }).replace(/\s+([:;,.])/g, '$1'); }
  function rubLine(l) {
    var tag = l.fr ? 'Friars' : (l['if'] || '').split(',').filter(function (c) { return COND_LABEL[c]; }).map(function (c) { return COND_LABEL[c]; })[0];
    var lead = tag ? el('span', {class: 'o-cond', text: tag}) : null;
    if (HWP && !BOOKP) {   // Holy Week, the form of 1959: the rubric in English, the Latin of the book at a tap (js/ui.js), the pages in the list of sources at the foot
      var h = hwClean(l.r), i59 = h.indexOf(' — '), lat = i59 > 0 ? h.slice(0, i59) : ''; h = i59 > 0 ? h.slice(i59 + 3) : h;
      return el('div', {class: 'r-cols o-line hw-r o-rub'}, [lat ? el('p', {class: 'la', lang: 'la', text: lat}) : null, el('p', {class: 'en-text', lang: 'en', text: h})]);
    }
    var body = l.cite ? [l.r].concat(citeNodes(l.cite)) : [l.r];
    if (!l.ref || !fullRub()) return el('p', {class: 'o-rub' + (tag ? ' cond' : '')}, [lead].concat(body));
    var full = el('div', {class: 'rx-full'});
    var d = el('details', {class: 'o-rub rx' + (tag ? ' cond' : '')}, [el('summary', {}, [lead].concat(body)), full]);
    d.addEventListener('toggle', function () {
      if (!d.open || full.firstChild) return;
      full.appendChild(el('p', {class: 'rx-wait', text: 'Opening the rubrics…'}));
      loadRubText().then(function (T) {
        full.innerHTML = '';
        l.ref.forEach(function (id) {
          var x = T[id]; if (!x) return;
          var tx = el('span'); tx.innerHTML = x[1]; full.appendChild(el('p', {class: 'rx-p'}, [el('span', {class: 'rx-h', text: x[0]}), ' ', tx]));
        });
        full.appendChild(el('p', {class: 'rx-ai', text: 'AI translation from the Latin of the Missal; not yet checked by a human translator.'}));
        full.appendChild(el('a', {class: 'rx-go', href: 'rubrics.html#' + l.ref[0], text: 'In the Rubrics of the Missal ›'}));
      }, function () { full.innerHTML = ''; full.appendChild(el('a', {class: 'rx-go', href: 'rubrics.html#' + l.ref[0], text: 'Open in the Rubrics of the Missal ›'})); });
    });
    return d;
  }
  var rubTextP = null;
  function loadRubText() {
    if (window.RUBTEXT) return Promise.resolve(window.RUBTEXT);
    if (!rubTextP) rubTextP = new Promise(function (ok, no) {
      var sc = document.createElement('script'); sc.src = 'data/rubtext.js';
      sc.onload = function () { window.RUBTEXT ? ok(window.RUBTEXT) : no(); }; sc.onerror = function () { rubTextP = null; no(); };
      document.head.appendChild(sc);
    });
    return rubTextP;
  }
  // at a Sung or Solemn Mass the greetings, Orémus and the announcement of the Gospel are sung:
  // Graduale O.P. (1950), Modus respondendi in Missa, pp. 146*-147* (Ad Orationes I; Ad Evangelium);
  // Orémus after Harrison (1920) p. 67; the Dóminus vobíscum of the Gospel "like those for the Prayers" (p. 77)
  function singLines(lines) {
    var o = [], nx = function (i, re) { return lines[i + 1] && re.test(lines[i + 1].la || ''); };
    for (var i = 0; i < lines.length; i++) {
      var l = lines[i], la = l.la || '';
      if (/^Dóminus vobíscum\.$/.test(la) && nx(i, /^Et cum spíritu tuo\.$/)) { o.push({g: '7339', nd: 1, en: 'The Lord be with you. ℟. And with thy spirit.'}); i++; continue; }
      if (/^Orémus\.$/.test(la)) { o.push({g: 'op-h-oremus', nd: 1, en: 'Let us pray.'}); continue; }
      if (/^Sequéntia sancti Evangélii/.test(la) && nx(i, /^Glória tibi/) && window.OPMassTones) {
        // Readings in English: the announcement in English on the same notes, after the Dóminus vobíscum, which stays in
        // Latin (Joseph, 3 Dec 2026, 23:38: "The lord be with you always in Latin")
        var b = gospelBook(), g = b && (readEn() ? seqEn(b) : OPMassTones.sequentia(b));
        if (g) { o.push({gabc: g, en: 'The continuation of the holy Gospel according to ' + EV_EN[b] + '. ℟. Glory be to thee, O Lord.'}); i++; continue; }
      }
      o.push(l);
    }
    return o;
  }

  // the announcement of the Gospel in English (BETA), on the notes of "Sequéntia sancti Evangélii secúndum N." (Graduale
  // O.P. 1950, p. 147*): the reciting note, RE before the last words of the first half, "Evangélii" FA MI MI MI FA as
  // "ho-ly Gos-pel" FA MI MI FA; MI from the accent of the name; the answer MI from its last accent
  function seqEn(b) {
    var N = {Matthæus: 'Mat(g)thew.(g)', Marcus: 'Mark.(g)', Lucas: 'Luke.(g)', Joannes: 'John.(g)', Ioannes: 'John.(g)'}[b];
    if (!N) return null;
    return '(f3) The(h) con(h)ti(h)nu(h)a(h)tion(h) of(h) the(f) ho(h)ly(g) Gos(g)pel(h) (;) ac(h)cor(h)ding(h) to(h) ' + N + ' (::) ' +
      '<sp>R/</sp>. Glo(h)ry(h) be(h) to(h) thee,(h) O(g) Lord.(g) (::)';
  }

  // ---------------------------------------------------------------- 2nd and 3rd prayers
  // Missale O.P. 1939, Rubr. gen. X-XI: the priest adds a 2nd and 3rd prayer (Collect, Secret and Postcommunion alike):
  // of the season (Orationes ad supplendum numerum ternarium), from the Orationes ad diversa, or a commemoration.
  // "Orémus" only before the first and the second; only the first and the last keep their conclusion.
  var CONCL_LA = /\s*(Per (?:Dóminum|eúndem|eúmdem|Christum)|Qui (?:vivis|tecum|vivit|cum eódem)|qui tecum vivit|Dóminum nostrum I[eé]sum Christum Fílium tuum: Qui)\b(?!.*\b(?:Per Dóminum|Per eúndem|Qui vivis)\b).*$/;
  var CONCL_EN = /[;:,.]?\s*(?:[Tt]hrough (?:our Lord|the same (?:our )?(?:Lord|Christ|Jesus Christ)|Jesus Christ|Christ our Lord)\b(?!.*\b[Tt]hrough (?:our Lord|the same (?:our )?(?:Lord|Christ|Jesus Christ)|Jesus Christ|Christ our Lord)\b)|[Ww]ho (?:live|lives|livest|liveth|with the same God the Father)\b(?!.*\b(?:[Tt]hrough (?:our Lord|the same (?:our )?(?:Lord|Christ|Jesus Christ)|Jesus Christ|Christ our Lord)|[Ww]ho liv))).*$/;
  function splitConcl(la, en) {
    var a = CONCL_LA.exec(la), b = CONCL_EN.exec(en || '');
    return {la: a ? la.slice(0, a.index).trim() : la, lc: a ? a[0].trim() : '', en: b ? en.slice(0, b.index).trim() : (en || ''), ec: b ? b[0].replace(/^[;:,.]?\s*/, '') : '', s: 'or'};
  }
  function prayerOf(id, k) {
    if (!id) return null;
    if (/^m:/.test(id)) {
      var key = id.slice(2), x = window.ORATIONS && ORATIONS[key];
      if (!x || !x[k] || !D.masses[key]) return null;
      var p = splitConcl(x[k][0], x[k][1]); p.s = (x.en_src || {})[k]; p.title = 'Commemoration: ' + massLabel(key); return p;
    }
    if (/^x:/.test(id)) {
      var Mm = window.MEMORIAE && MEMORIAE[id.slice(2)];
      if (!Mm || !Mm[k]) return null;
      var r = splitConcl(Mm[k][0], Mm[k][1]); r.s = (Mm.en_src || {})[k]; r.title = 'Commemoration: ' + Mm.la; return r;
    }
    var S = window.ADDIV && ADDIV.sets[id];
    if (!S || !S[k]) return null;
    var q = {}; for (var f in S[k]) q[f] = S[k][f];
    // the label names the intention only: the prayer itself is printed beneath it, and in the Secret and Postcommunion
    // an incipit of the Collect would not match (qc_ui W2, C1, C3)
    var t = S.en.replace(/\s*\((another|Advent|Christmastide|Paschaltide|through the year)\)/, '');
    q.title = t.charAt(0).toLowerCase() + t.slice(1); return q;
  }
  function moreAllowed(m) {
    var R = rubricsOf(state.key, state.date);
    return (!R.requiem || state.key === 'C114s' || state.key === 'S1113') && !m.prophecies && !/^Quad6[hfs]?$/.test(state.key) && !!(window.ORATIONS && ORATIONS[state.key] && ORATIONS[state.key].or);
  }
  // the 2nd and 3rd prayers the Missal prescribes for the day (Rubr. gen. X.1; the Missal prints them in the Masses of the
  // Time from the First Sunday of each season): ids of ADDIV sets or 'm:KEY' commemorations; 'lib' = at the priest's choice
  // the commemorations of the day (js/mrank.js), as 'm:KEY' where the site has their prayers; none in the Mass of the
  // feria or vigil on the days of two conventual Masses ("altera de Feria aut Vigilia, sine Memoria Officii diei",
  // Rubr. IV.2), and only those the Rubrics allow at the conventual and sung Mass (VIII.2)
  // A Low Mass is a private Mass: in the 1939 calendar it says the commemorations reserved to private Masses (js/mrank.js
  // privateOnly). Rubr. VIII.2 (p. 51): "Sed de his omnibus Memoria fit tantum in Missis privatis"; IV.2 (p. 47): "Missae
  // autem privatae ... aut de Feria vel Vigilia cum Memoria Officii diei; aut de Officio diei cum Memoria Feriae vel Vigiliae";
  // IV.3-4 (p. 48); III.4 (p. 47). (In the 1960 calendar privateOnly means "not said" by the number of R. 109: not used.)
  function privMass() { return state.ordo === 'low' && !cal60(); }
  // the prayer of a feria commemorated on the Rogation days is that of the Rogations (Ordo 1944, 15 May: "m. Rog. (Or. propr.)";
  // "Missae priv. de festo tantum, cum mem. Rog."), on the Vigil of the Ascension that of the Vigil, then of the Rogations
  // (17 May: "aut de festo cum m. Vigil. et Rogat.")
  function rogMem(c, r) {
    if (c.kind !== 'feria' || (r.temporal.keys || []).indexOf('Litaniis') < 0) return null;
    var ok = function (k) { return window.ORATIONS && ORATIONS[k] && D.masses[k] && k !== state.key; };
    var out = [];
    if (c.key === 'AscVig' && ok('AscVig')) out.push('m:AscVig');
    if (ok('Litaniis')) out.push('m:Litaniis');
    return out;
  }
  function memoriasOf(d) {
    if (!d || !window.OPMissalRank) return [];
    var r = mr().day(d), pm = privMass(), said = function (c) { return pm || !c.privateOnly; };
    // a votive Mass: the Office of the day is commemorated in the 2nd place (Rubr. X.1 g; Missal, Missae votivae: "fit
    // Memoria Feriae de qua factum est Officium, et additur Oratio pro diversitate Temporum assignata")
    var vot = state.key !== r.office.key && r.office.kind !== 'bvmSat' && (!!votivePA(state.key) || D.sections.some(function (x) { return x.id === 'votivae' && x.items.indexOf(state.key) >= 0; }));
    if (vot) {
      var ok = function (k) { return k && k !== state.key && window.ORATIONS && ORATIONS[k] && ORATIONS[k].or && D.masses[k]; };
      var first = r.office.kind === 'temporal' ? r.temporal.key : r.office.key;
      var res = ok(first) ? ['m:' + first] : [];
      r.commems.forEach(function (c) {
        if (!said(c) || c.kind === 'bvm') return;
        (rogMem(c, r) || (ok(c.key) ? ['m:' + c.key] : [])).forEach(function (x) { if (res.indexOf(x) < 0) res.push(x); });
      });
      res.high = /^(Totum Duplex|Duplex)/.test(r.office.rank || '') || (cal60() && r.office.kind === 'feast');
      return res;
    }
    var keep;
    if (r.twoMasses && state.key !== r.office.key) {
      // the Mass of the feria or vigil (or of the resumed Sunday) on a day of two conventual Masses: "sine Memoria Officii
      // diei" in choir (IV.2); a private Mass "cum Memoria Officii diei" (IV.2, p. 47), "cum Memoria de eis de quibus non
      // dicitur Missa" (IV.3, p. 48), "additis ... aliis Memoriis forte occurrentibus" (III.4, p. 47). Ordo 1944, 17 Mar.:
      // "vel de feria (ut Missa conv. unica)" = "de feria cum mem. festi ttm"; 7 Dec.: "aut de Vigil. (ut Missa conv. unica)"
      // = "de Vigil. ... cum m. festi, fer. et S. Andreae"; 24 Jan.: "aut de Dom. (ut Missa conv. unica)" = "de Dom. ... cum 2-a
      // Or. festi, 3-a S. Timothei". Not where no private Mass of it is allowed (IV.2: I and II class; IV.4: the Rogations).
      if (!pm || r.masses.some(function (m) { return m.key === state.key && m.noPrivate; })) return [];
      keep = [{key: r.office.key, title: r.office.title, rank: r.office.rank, kind: 'feast', pv: r.office.pv}].concat(r.commems.filter(function (c) { return c.key !== state.key || rogMem(c, r); }));
    } else {
      if (state.key !== r.office.key && r.office.kind !== 'temporal' && !(r.office.kind === 'octave' && D.masses[state.key] && state.key === r.office.key)) {
        if (!r.masses.some(function (m) { return m.key === state.key; })) return [];
      }
      keep = r.commems;
    }
    keep = keep.filter(function (c) {
      if (c.kind === 'bvm') return said(c);
      if (rogMem(c, r)) return said(c) && rogMem(c, r).length > 0;
      if (!c.key || !(window.ORATIONS && ORATIONS[c.key] && D.masses[c.key])) return said(c) && !!(c.x || memoriaId(c, d));
      return said(c) && (c.key !== state.key || !!rogMem(c, r));
    });
    var out = [];
    keep.forEach(function (c) {
      var rg = rogMem(c, r);
      if (rg) { rg.forEach(function (x) { out.push(x); }); return; }
      if (c.key === 'Adv3w' && window.MEMORIAE && MEMORIAE['Adv3w|Feria IV Quatuor Temporum Adventus']) { out.push('x:Adv3w|Feria IV Quatuor Temporum Adventus'); return; }   // Festina
      out.push(c.kind === 'bvm' ? bvmSet(d) : c.key && window.ORATIONS && ORATIONS[c.key] && D.masses[c.key] ? 'm:' + c.key : (c.x && window.MEMORIAE && MEMORIAE[c.x] ? 'x:' + c.x : memoriaId(c, d)));
    });
    out = out.filter(function (x, i) { return out.indexOf(x) === i; });
    // a Commemoration of a feast Totum Duplex or Duplex, or of a solemn Octave, leaves no prayer to be added (Rubr. X.1)
    out.high = keep.some(function (c) { return /^(Totum Duplex|Duplex)/.test(c.rank || '') || (c.kind === 'octave' && c.pv >= 25) || (cal60() && c.kind === 'feast'); });   // 1960: a feast commemorated (I-III class) as Duplex
    return out;
  }
  // the prayers of a Memoria of the Kalendarium (data/memoriae.js), by its title (the month breaks a tie)
  function memoriaId(c, d) {
    if (!window.MEMORIAE || !c.title) return null;
    var best = null, m = d.getMonth() + 1;
    for (var k in MEMORIAE) if (MEMORIAE[k].la === c.title) { if (!best || +MEMORIAE[k].md.slice(0, 2) === m) best = k; }
    return best ? 'x:' + best : null;
  }
  // the prayer of Our Lady for her commemoration on Saturdays (Brev. § XXI.3; Missal, De S. Maria in Sabbato I-III):
  // in Advent Deus, qui de beatae; from Christmas to the Purification Deus, qui salutis; else Concede nos famulos
  function bvmSet(d) {
    var sp = seasonPrayers(d), md = (d.getMonth() + 1) * 100 + d.getDate();
    if (sp && sp.o2 === 'bvmAdv') return 'bvmAdv';
    if (md >= 1225 || md < 202) return 'bvmNat';
    return 'bvm';
  }
  var BVM_SETS = {bvm: 1, bvmAdv: 1, bvmNat: 1};
  function prescribed(m) {
    seasonOrations();
    var P = prescribed0(m);
    // the 1960 calendar: the prayers its Ordo orders for the day (js/mrank60.js unica: for the Pope or the Bishop on their
    // anniversaries, Pro Fidei propagatione; R. 406-415), after the prayers of X.1, as an Oratio imperata (X.1: "ultimo loco")
    if (cal60() && state.date && moreAllowed(m) && !/^(S1113|C114s)$/.test(state.key)) {
      (mr().day(state.date).unica || []).forEach(function (u) { if (P.indexOf(u.id) < 0 && (!/^m:/.test(u.id) || (ORATIONS[u.id.slice(2)] && u.id.slice(2) !== state.key))) P = P.concat([u.id]); });
    }
    // votive Masses of Our Lady: without a Memoria the Oratio Ecclesiae (n. 7) replaces the prayer of Our Lady or A cunctis;
    // with one, the 3rd prayer is at the priest's choice (Missal p. 320, n. 2; Rubr. X.1 d; Ordo 1944, 9 Sept.: "In Missa
    // (Salve sancta Parens.) ... 2-a Or. S. Gorgonii, 3-a ad libitum")
    if (/^C(79|82)s$/.test(state.key) && P.length) {
      var memo = P.some(function (x) { return /^m:/.test(x); });
      P = P.map(function (x) { return BVM_SETS[x] || x === 'd2' ? (memo ? 'lib' : 'd7') : x; });
    }
    // a week with no free day for the Mass for the dead: the conventual Mass of the least solemn day adds Omnipotens pro
    // vivis et defunctis after the prayers prescribed (Rubr. gen. VI.2; js/mrank.js omnipotensDay) (qc_ui W6)
    var d = state.date;
    // (not where the Ordo says "tantum" or "sine mem.": a resumed Sunday, the Vigil of the Ascension in choir)
    var dd0 = d && window.OPMissalRank ? mr().day(d) : null, noAdd = !!(dd0 && ((dd0.resumed === state.key && (dd0.office.kind === 'octave' || dd0.commems.some(function (c) { return c.kind === 'octave' || c.kind === 'vigil'; }))) || state.key === 'AscVig'));
    if (d && window.OPMissalRank && !noAdd && moreAllowed(m) && P.indexOf('d38') < 0 && mr().omnipotensDay && mr().omnipotensDay(d) === iso(d) && mr().day(d).win === state.key) P = P.concat(['d38']);
    return P;
  }
  // the Order's four Anniversaries (Kalendarium; js/mrank.js): the one kept on this date, transferred or not
  function annivOf(d) {
    if (!d || !window.OPMissalRank) return null;
    var a = mr().day(d).masses.filter(function (x) { return x.anniv && x.title; })[0];
    return a ? a.title : null;
  }
  function prescribed0(m) {
    if (!moreAllowed(m)) return [];
    // the 1960 calendar: the number and order of the prayers by the Missal of 1939 (Rubr. gen. X.1, VIII), with the
    // commemorations of the 1960 day (Joseph, RULINGS.md 3 Dec 2026 17:07, 17:35). The ranks X.1 needs, from the 1960 classes
    // as for the Gloria (rubrics60): the feast of the day of the I class = I classis; of the II or III class = Duplex (only the
    // Memoriae); the Mass of a commemorated saint or a Memoria = Simplex (three prayers); a commemorated feast of the I-III
    // class = Duplex (nothing added after it: memoriasOf .high); a feast of the Time (the Baptism, 13 Jan.) as the feasts.
    // The seasons of X.1 b-d are dates and stay as printed: between the Vigil of the Ascension and the Octave of the Sacred
    // Heart (octaves in 1939, ferias in 1960) the Missal assigns no seasonal prayer, so a feria there has its Memoriae only.
    // prescribed60 (R. 396-397, 423) is no longer used.
    // the weekly Mass for the brethren, familiars and benefactors (Rubr. gen. VI.2, XII.6): Deus, veniae largitor (the Mass's
    // own), Deus, qui nos patrem (Orationes diversae pro Defunctis n. 8), Omnipotens ... qui vivorum (ad diversa n. 38)
    if (state.key === 'C114s') return ['defPM', 'd38'];
    // the Order's four Anniversaries, Rubr. gen. XII.7: "prima Oratio erit Deus Indulgentiarum, in plurali numero; secunda
    // et tertia ut supra num. 4 [Deus, veniae largitor; Omnipotens ... qui vivorum], praeterquam in duobus, in quibus
    // secunda Oratio in mense Februario erit Deus, qui nos Patrem, et in mense Julio secunda erit Deus, cujus miseratione,
    // tertia vero non mutatur"; so the Ordo 1944 (4 Feb., 12 Jul., 5 Sept., 10 Nov.): three prayers, not one (XII.1)
    if (state.key === 'S1113') {
      var at = annivOf(state.date) || '', mo = state.date ? state.date.getMonth() + 1 : 0;
      return [/Patrum et Matrum/.test(at) || (!at && mo === 2) ? 'defPM' : /C(œ|oe)meteri/i.test(at) || (!at && mo === 7) ? 'defMis' : 'defFr', 'd38'];
    }
    var d = state.date, dr = dayRank(state.key, d), sp = seasonPrayers(d), mem = memoriasOf(d), md = d ? (d.getMonth() + 1) * 100 + d.getDate() : 0;
    // no commemoration of Our Lady in a Mass of Our Lady (Vigil of the Assumption on a Saturday)
    if (isMarian(state.key)) { var hi = mem.high; mem = mem.filter(function (x) { return !BVM_SETS[x]; }); mem.high = hi; }
    if (state.key === 'Dec25_2') return ['x:1225|S. Anastasiæ Mart.'];   // "Memoria de S. Anastasia" (Missal pp. 21-22)
    if (/^(Pasc0|Pent0|Dec25(_\d)?|Jan1)$/.test(state.key) && !(/^Dec25/.test(state.key) && md !== 1225)) return [];   // the days themselves; not the days within their octaves (30 Dec.: "cum Or. ut in Laud.")
    var od0 = d && window.OPMissalRank ? mr().day(d) : null;
    var idOf = function (c) { return c.kind === 'bvm' ? bvmSet(d) : c.key && window.ORATIONS && ORATIONS[c.key] && D.masses[c.key] ? 'm:' + c.key : memoriaId(c, d); };
    // the Mass of a Sunday resumed on a weekday (Rubr. III.3-4): the octave, the vigil and the Memoriae of the day are
    // commemorated, the feast of the day is not (it has its own Mass outside choir), and nothing is added; within the octaves
    // of the Solemnity of St Joseph and of the Rosary "sine mem." (Ordo 1944: 2 May "de Dom. ... sine mem."; 3 Oct. "sine
    // ulla mem."; 4 Jul. "cum m. oct. ttm"; 9 Aug. "cum m. Vigil. ttm"; 25 Oct. "2-a Or. Dedic., 3-a SS. Mm.")
    // (only within an octave or with a vigil: otherwise the usual prayers, Ordo 1944 15 Jul., 30 Oct., 14 Nov.; 24 Jan.
    // "de Dom. praec. ... cum 2-a Or. A cunctis, 3-a ad libit.")
    var resOct = od0 && od0.resumed === state.key && od0.office.key !== state.key &&
      (od0.office.kind === 'octave' || od0.commems.some(function (c) { return c.kind === 'octave' || c.kind === 'vigil'; }));
    if (resOct) {
      // (and not of St Dominic's octave: 9 Aug. "cum m. Vigil. ttm")
      var NOOCT = /^(Pasc2w|S1007|S0804)$/;
      return (od0.office.kind === 'octave' && !NOOCT.test(od0.office.key || '') && ORATIONS[od0.office.key] ? ['m:' + od0.office.key] : [])
        .concat(od0.commems.filter(function (c) {
          if (c.kind === 'octave') return !NOOCT.test(c.key || '') && !/Solemnitas S\. Joseph|Rosarium|Dominici/.test(c.title || '');
          return c.kind === 'vigil' || c.kind === 'memoria';
        }).map(idOf)).filter(function (x, i, a) { return !!x && a.indexOf(x) === i; });
    }
    // the Mass of the Vigil of the Ascension in choir commemorates the Rogations, then the prayer of the Cross (Ordo 1944,
    // 17 May: "de Vig. (sine Gloria) cum 2-a Or. Rogat., 3-a Crucis"; Rubr. X.1 c)
    if (state.key === 'AscVig' && ORATIONS.Litaniis) return ['m:Litaniis', 'cruce'];
    // the Mass of an Ember feria in choir on a day of two conventual Masses commemorates a vigil falling that day, then
    // A cunctis (Ordo 1944, 20 Sept.: "cum 2-a Or. Vigil. (S. Matthaei), 3-a A cunctis")
    if (od0 && od0.twoMasses && state.key !== od0.office.key && isEmber(state.key)) {
      var vg = od0.commems.filter(function (c) { return c.kind === 'vigil' && c.key && ORATIONS[c.key] && D.masses[c.key]; }).map(function (c) { return 'm:' + c.key; });
      if (vg.length) return vg.concat(['d2']);
    }
    // the Mass of a vigil in choir on a day of two conventual Masses in Advent commemorates the feria, then Deus qui caritatis
    // in a Mass of Our Lady, else the prayer of Our Lady (Ordo 1944, 7 Dec.: "de Vigilia ... 2-a Or. fer., 3-a Deus, qui
    // caritatis"; X.1 a). A private Mass of the vigil: "cum m. festi, fer. et S. Andreae" (the same page)
    if (od0 && od0.twoMasses && !privMass() && state.key !== od0.office.key && od0.temporal.season === 'adv' && od0.commems.some(function (c) { return c.kind === 'vigil' && c.key === state.key; })) {
      var fk = od0.temporal.key;
      return (ORATIONS[fk] && D.masses[fk] ? ['m:' + fk] : []).concat([isMarian(state.key) ? 'd15' : 'bvmAdv']);
    }
    // the Sundays of Advent II-IV: the printed pair of Advent I without a Memoria (Ordo 1944, 17 Dec. "2-a et 3-a Or. Dom. I");
    // with the Memoria of the octave of Our Lady, then Deus qui caritatis (X.1 a; 10 Dec. "2-a Or. oct., 3-a Deus, qui caritatis")
    if (/^Adv[234]$/.test(state.key) && d && d.getDay() === 0) {
      var am = memoriasOf(d);
      if (!am.length) return ['bvmAdv', 'd15'];
      if (am.length === 1 && od0 && od0.commems.some(function (c) { return c.kind === 'octave' && /Concept|Mari/.test(c.title || ''); })) return am.concat(['d15']);
    }
    // Dominica in Ramis Palmarum and the Vigil of Pentecost: "una tantum dicitur Oratio, etiamsi quae ad Laudes facta fuerit
    // Memoria" (Rubr. gen. X.1 f; VIII.2)
    if (/^(Quad6|Pasc6s)$/.test(state.key)) return [];
    // the rank is that of the day's office when this Mass is the office of the day (Ordo 1944 diff A: the rank of the Mass
    // key is wrong inside octaves and for Temporal days without a Kalendarium entry)
    var od = d && window.OPMissalRank ? mr().day(d) : null, isOff = !!(od && od.office.key === state.key);
    if (cal60() && od) {   // the 1960 classes as 1939 ranks (above)
      if (isOff && (od.office.kind === 'feast' || (od.office.kind === 'temporal' && od.temporal.kind === 'feast'))) dr = /(^|[^I])I classis/.test(od.office.rank || '') ? {rank: 'Totum Duplex I classis', dup: true} : {rank: 'Duplex', dup: true};
      else if (!isTemporal(state.key) && !votivePA(state.key) && !D.sections.some(function (x) { return x.id === 'votivae' && x.items.indexOf(state.key) >= 0; })) dr = {rank: 'Simplex', dup: false};
      else if (!isTemporal(state.key)) dr = {rank: '', dup: false};
    }
    var orank = isOff ? (od.office.rank || '') : '', okind = isOff ? od.office.kind : '';
    var cls1 = function (r) { return /(^|[^I])I classis/.test(r || ''); };   // "I classis", not "II classis"
    // a day within a simple octave is of the Simplex rite: three prayers (X.1)
    var inSimpleOct = od && od.office.kind === 'octave' && od.office.key === state.key && od.office.pv < 25;
    if (inSimpleOct) dr = {rank: 'Simplex', dup: false};
    // a saint's Mass said as a votive Mass (the Wednesday Mass of St Thomas, the forms "ex voto vel devotione") has the prayers
    // of a votive Mass, not of its feast's rank: X.1 (p. 52) "et in Missis votivis ... Orationes ad supplendum numerum
    // ternarium sumantur"; p. 39*: "fit Memoria Feriae de qua factum est Officium, et additur Oratio pro diversitate Temporum
    // assignata" (Ordo 1944, 19 Apr.: "Missa vot. S. Thomae Aq. cum 2-a Or. Dom. praec.; 3-a Crucis")
    if (votivePA(state.key)) dr = {rank: 'Semiduplex', dup: false};
    if (state.key === 'Jan5a') return ['bvmNat', 'd11'];                       // the Vigil of the Epiphany, as printed (X.1 f)
    // the Sundays of Lent and Passiontide and the Monday and Wednesday of Holy Week, though of the I class, take the 2nd and
    // 3rd prayers printed in the Missal (Dom. I Quadr., p. 65: Deus qui caritatis, A cunctis); Ordo 1944, 27 Feb., 5 and 26
    // Mar., 3 and 5 Apr.: "2-a et 3-a Or. (Dom. I. Quadrag.) ut in Missali". With a Memoria, only the Memoria (VIII.1:
    // "omittenda est tertia Oratio"; Ordo 12 Mar. "2-a Or. S. Gregorii"; 4 Apr. "m. S. Isidori ttm")
    if (/^(Quad[1-5]|Quad6[mtw])$/.test(state.key)) return mem.length ? mem.slice() : (state.key === 'Quad6t' ? [] : ['d15', 'd2']);
    // Ash Wednesday, a feria: with a Memoria, A cunctis follows (X.1 d; Ordo 1944, 23 Feb. "2-a Orat. B. Petri Dam., 3-a A cunctis")
    // (even after a Duplex: St Peter Damian, Doctor, is followed by A cunctis in the Ordo)
    if (state.key === '5aw') return mem.length ? mem.concat(['d2']) : ['d15', 'd2'];
    // the Feast of the Holy Family: no prayer of Our Lady (X.1 b "praeterquam in festo S. Familiae"; Ordo 9 Jan. 1944
    // "Missa propr. cum mem. oct.")
    if (state.key === 'Epi1') return mem.filter(function (x) { return !BVM_SETS[x]; });
    // a feast of the I class (the office's rank, or the Kalendarium's): only the Memoriae the Rubrics allow (VIII.2)
    var c1 = isOff ? cls1(orank) : (cls1(dr.rank) || (!votivePA(state.key) && cls1(KALRANK && KALRANK[state.key])));   // (a votive form is not its feast's class)
    if (c1 || (isTemporal(state.key) && temporalClass(state.key, d) === 1 && !(od && od.office.kind === 'octave'))) return mem.slice();
    // 4 January: "2a Oratio erit de B. M. V., 3a pro Papa" (X.1 b); 2 Jan. to the octave day exclusive, daily after the other
    // Memoriae, Deus qui salutis (X.1 b; Ordo 1944, 7-12 Jan. "In Missa (sine Sequentia) m. B. V.")
    if (md === 104) return ['bvmNat', 'd6'];
    if (sp && sp.o2 === 'bvmNat') return mem.concat(mem.indexOf('bvmNat') < 0 ? ['bvmNat'] : []);
    // an octave day of a solemn octave (the Octave of the Epiphany "absque mem.", 13 Jan.; SS. Peter and Paul, 6 Jul.), a
    // Duplex or Totum Duplex: only the Memoriae (X.1: "nisi facta fuerit Memoria Totius Duplicis, Duplicis vel Octavae
    // solemnis"; the rite of the Mass is Semiduplex and below)
    if (isOff && (okind === 'octday' && /Octava/.test(orank))) return mem.slice();
    if (dr.dup || (isOff && /^(Totum Duplex|Duplex)/.test(orank))) return mem.slice();   // Doubles: only the Memoriae (as many as at Lauds)
    if (!sp) return mem.slice();
    // a Mass of Our Lady with one Memoria (the Vigil of the Assumption): the 3rd prayer is ad libitum (X.1 d "nisi dicenda
    // occurrat Memoria de B. Maria V. ... quia in hoc casu 3a Oratio erit ad libitum"; Ordo 14 Aug. "2-a Or. S. Eusebii, 3-a ad lib.")
    if (isMarian(state.key) && mem.length === 1 && !mem.high) return [mem[0], sp.with3 === 'cruce' ? 'cruce' : sp.with3 === 'd15' ? 'd15' : 'lib'];
    // a Sunday: Lauds end with the suffrage of Our Lady, so after the Memoriae A cunctis follows (X, preamble: "tot Orationes
    // dicuntur, quot memoriae in Laudibus dictae fuerint"; Ordo 1944, 16 and 30 Jan., 14 May, 23 Jul.: "4-a A cunctis"),
    // unless a Totum Duplex, Duplex or solemn Octave was commemorated (VIII.1: "omittenda est tertia Oratio")
    var sunday = d && d.getDay() === 0 && isTemporal(state.key);
    if (sunday && mem.length && !mem.high) return mem.concat(sp.with3 === 'cruce' && mem.indexOf('cruce') < 0 ? ['cruce'] : []).concat(mem.indexOf('d2') < 0 ? ['d2'] : []);
    if (mem.high) return mem.slice();                                          // X.1: after a Duplex or solemn Octave, none added
    if (mem.length >= 2) return mem.concat(sp.with3 === 'cruce' && mem.indexOf('cruce') < 0 ? ['cruce'] : []);   // X.1 c, e
    // Septuagesima to Ash Wednesday: a feast with no Memoria takes A cunctis and a prayer ad libitum, as through the year
    // (Ordo 1944, 16 Feb., B. Bernard Scammacca, Semid.: "2-a Orat. A cunctis., 3-a ad libitum"; scan p. 19)
    if (!mem.length && sp.with3 === 'd15' && !isTemporal(state.key) && d && diffDays(d, easter(d.getFullYear())) < -46) return ['d2', 'lib'];
    if (mem.length === 1) {
      // Our Lady commemorated on a Saturday: A cunctis is left out; the 3rd prayer is at the priest's choice through the
      // year, Deus, qui caritatis from Septuagesima to Maundy Thursday, de Cruce in Paschaltide (Missal p. 320, nn. 1, 3;
      // Ordo 1944, 23 Sept.: "2-a Or. Concede., 3-a ad libitum"); in Advent she is the season's prayer
      if (BVM_SETS[mem[0]]) return mem[0] === sp.o2 ? [sp.o2, sp.o3 || 'lib'] : [mem[0], sp.with3 === 'd2' ? 'lib' : sp.with3 || 'lib'];
      // with one Memoria the 3rd prayer is A cunctis also from Septuagesima to Maundy Thursday: Deus qui caritatis replaces
      // only the prayer ad libitum after a Memoria of Our Lady or All Saints (X.1 d; Ordo 1944, 6 Feb. "2-a Or. SS. Vedasti
      // et Amandi, 3-a A cunctis"; 1 Mar. "2-a Or. S. Albini, 3-a A cunctis")
      if (sp.with3 === 'd15') return [mem[0], 'd2'];
      return [mem[0], sp.with3 || 'lib'];
    }
    return [sp.o2, sp.o3 || 'lib'];
  }
  // the 1960 code: after the prayer of the Mass, the Memoriae of the day only, as many as R. 103 allows (js/mrank60.js gives
  // them in order, R. 105); the prayers added to make up a number (A cunctis, of Our Lady, ad libitum) are gone, and never more
  // than three prayers in all (R. 396-397). The Mass for the dead admits no other prayer (R. 403).
  function prescribed60(m) {
    var d = state.date; if (!d) return [];
    if (state.key === 'Dec25_2') return ['x:1225|S. Anastasiæ Mart.'];   // Ordo: "In secunda Missa: Memoria S. Anastasiae"
    if (state.key === 'S1113' || state.key === 'C114s') return [];
    var mem = memoriasOf(d).filter(function (x) { return !!x; });
    if (isMarian(state.key)) mem = mem.filter(function (x) { return !BVM_SETS[x]; });
    var r = mr().day(d), un = (r.unica || []).map(function (u) { return u.id; }).filter(function (id) { return !/^m:/.test(id) || (ORATIONS[id.slice(2)] && id.slice(2) !== state.key); });
    // R. 396 a: on the days of the I class, the prayer under one conclusion and one privileged Memoria; else the number of the day
    var P = un.concat(mem).slice(0, 2);
    // (R. 423-425, one prayer at the priest's choice on IV-class days, is not offered: Joseph, RULINGS.md 3 Dec 2026 17:35,
    // answer 13, "use the 1939 rule for the prayers")
    return P;
  }
  // what is said: the Missal's prayers; where a place is at the priest's choice ('lib'), the prayer he has chosen (state.o2 for
  // the 2nd place, state.o3 for the 3rd and later), or none
  function chosen(m) {
    var P = prescribed(m);
    return P.map(function (x, i) { return x === 'lib' ? (libChoices(m).indexOf(state[i ? 'o3' : 'o2']) >= 0 ? state[i ? 'o3' : 'o2'] : '') : x; })
      .filter(function (x) { return !!x; });
  }
  // the prayers the priest may take where the Missal leaves the 3rd prayer ad libitum: the Orationes ad diversa (Missal pp.
  // 100*-113*), less those already said today, A cunctis when Our Lady or All Saints is commemorated (Rubr. X.1 d; p. 320, n. 3),
  // and the priest's own prayer, which belongs to the anniversary of his ordination (X.2)
  function libChoices(m) {
    if (!window.ADDIV) return [];
    var P = prescribed(m), d = state.date, mem = d ? memoriasOf(d) : [];
    var bvm = P.some(function (x) { return BVM_SETS[x]; }) || isMarian(state.key);
    return Object.keys(ADDIV.sets).filter(function (k) {
      if (!/^d\d+$/.test(k) || P.indexOf(k) >= 0 || mem.indexOf(k) >= 0) return false;
      if (k === 'd13') return false;
      if (k === 'd2' && bvm) return false;
      return true;
    }).sort(function (a, b) { return +a.slice(1) - +b.slice(1); });
  }
  function morePrayers(k, m) {
    if (!moreAllowed(m)) return [];
    var out = [];
    var U = cal60() && state.date ? (mr().day(state.date).unica || []) : [], un = U.map(function (u) { return u.id; });
    chosen(m).forEach(function (id) {
      var p = prayerOf(id, k); if (!p) return;
      var u = U[un.indexOf(id)];
      if (u) {
        p.unica = true; p.title = u.label.replace(/\s*\([^()]*R\. \d+\)$/, '').replace(/^For /, 'for ');
        // the Pope by name (Leo XIV: "fámulum tuum Leónem"); the Bishop as the Ordo names him for the diocese chosen (js/names.js)
        if (/Pope/.test(u.label) && state.date >= new Date(2025, 4, 8)) { p.la = p.la.replace(/\bN\./, 'Leónem'); p.en = p.en.replace(/\bN\./, 'Leo'); }
        var bp = /Bishop/.test(u.label) && window.OPNames && OPNames.bishop();
        if (bp) { p.la = p.la.replace(/\bN\./, bp.acc); p.en = p.en.replace(/\bN\./, bp.en); }
      }
      out.push(p);
    });
    return out;
  }
  function massLabel(key) { var m = D.masses[key]; return clean(m.title || '').replace(/[,.\s]+$/, ''); }
  // the prayers of the season to make up the number three (Rubr. gen. X.1), when no commemoration is made; an aid,
  // since the rank of the day is approximate until the classification of days is built
  function seasonPrayers(d) {
    if (!d) return null;
    var y = d.getFullYear(), E = easter(y), f = diffDays(d, E), md = (d.getMonth() + 1) * 100 + d.getDate();
    var adv = new Date(y, 11, 3); adv.setDate(3 - adv.getDay());            // the First Sunday of Advent: Sunday from 27 Nov to 3 Dec
    if (d >= adv && md <= 1224) return {o2: 'bvmAdv', o3: 'd15', with3: 'bvmAdv', name: 'Advent'};
    if (md >= 102 && md <= 112) return {o2: 'bvmNat', o3: md === 104 ? 'd6' : '', name: 'from 2 January to the Octave of the Epiphany'};
    if (f >= -63 && f < -3) return {o2: 'd15', o3: 'd2', with3: 'd15', name: 'from Septuagesima to Maundy Thursday'};
    if (f >= 7 && f <= 38) return {o2: 'cruce', o3: 'd2', with3: 'cruce', name: 'Paschaltide'};
    if ((md >= 113 && f < -63) || (f >= 75 && d < adv)) return {o2: 'd2', o3: '', with3: 'd2', name: 'through the year'};
    return null;
  }
  function setName(id) {
    if (!id) return '';
    if (/^m:/.test(id)) return D.masses[id.slice(2)] ? massLabel(id.slice(2)) : '';
    if (/^x:/.test(id)) return window.MEMORIAE && MEMORIAE[id.slice(2)] ? MEMORIAE[id.slice(2)].la : '';
    var S = window.ADDIV && ADDIV.sets[id]; return S ? (S.inc || S.la) : '';
  }
  function moreControls() {
    var box = el('div', {class: 'o-more hide-print'});
    if (!window.ADDIV) return box;
    var m = D.masses[state.key], P = prescribed(m);
    // a choice is offered only where the Missal leaves a prayer at the priest's choice (Rubr. X.1: "Tertia Oratio ad libitum")
    P.forEach(function (x, i) {
      if (x !== 'lib') return;
      var slot = i ? 'o3' : 'o2', name = (i + 2) + (i ? 'rd' : 'nd') + ' prayer (at the priest’s choice)';
      var sel = el('select', {'aria-label': name, 'data-o': slot});
      sel.appendChild(el('option', {value: '', text: 'None'}));
      libChoices(m).forEach(function (id) { var S = ADDIV.sets[id]; sel.appendChild(el('option', {value: id, text: S.n + '. ' + S.en + ' · ' + S.inc})); });
      sel.value = state[slot] || '';
      if (sel.selectedIndex < 0) sel.value = '';
      sel.addEventListener('change', function () { state[slot] = sel.value; drawMass(); writeHash(); });
      box.appendChild(el('div', {class: 'o-picks'}, [el('label', {class: 'o-pick' + (state[slot] ? ' o-changed' : '')}, [el('span', {text: name}), sel])]));
      box.appendChild(el('p', {class: 'o-hint', text: 'Missal, Rubr. gen. X.1: the ' + (i + 2) + (i ? 'rd' : 'nd') + ' prayer is at the priest’s choice today, from the Orationes ad diversa.'}));
    });
    return box;
  }

  // a prayer sung by the priest at Mass: the Mass oration tone of the Processionarium O.P. (1913), pp. 404-406
  // (Lead B's OPMassTones.orationProc), or Harrison (1920) pp. 66-67 until it is there. Returns GABC or null.
  function tonePrayer(la, oremus) {
    if (!window.OPMassTones) return null;
    try {
      if (OPMassTones.orationProc) return OPMassTones.orationProc(la, {tone: 'mass', dv: false, oremus: !!oremus});
      return OPMassTones.oration(la, {noOremus: !oremus});
    } catch (e) { console.warn('tone', e); return null; }
  }
  // where the English of a prayer or reading comes from (en_src): 'dm' the St Dominic Missal (1959), 'dc' the same corrected where it did not say
  // what the Latin says (23 Dec 2026: the words of the Office where the Latin is the same), 'ai' an AI translation
  function enSrc(s) { return s === 'ai' ? el('span', {class: 'tr-src tr-ai', text: 'AI translation'}) : (s === 'dm' || s === 'dc' ? el('span', {class: 'tr-src', text: 'After the St Dominic Missal (1959)' + (s === 'dc' ? ', corrected to the Latin' : '')}) : null); }
  var PRE_EN = {'Dóminus vobíscum.': 'The Lord be with you.', 'Orémus.': 'Let us pray.', 'Flectámus génua.': 'Let us kneel.', 'Leváte.': 'Arise.'};
  // ℟. Amen after a prayer: in notes in the pews at a sung Mass (from the prayer's tone, og), otherwise as text
  function amenLine(og) {
    if (og && og.indexOf('A(') >= 0) return respLine({gabc: og}, 'Amen.', '');
    return el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la'}, [el('span', {class: 'o-mark', text: '℟. '}), 'Amen.'])]);
  }
  // a collect between the lessons (1939; massSequence)
  function drawInter(it) {
    var x = it.inter, box = el('section', {class: 'part ordo oratio cont o-inter', 'data-part': 'oratio', 'data-k': 'or'});
    box.appendChild(el('p', {class: 'o-xlab', text: 'Collect after the lesson'}));
    var pre = (x.pre || '').match(/[^.]+\./g) || [];
    pre.forEach(function (s) {
      s = s.trim();
      box.appendChild(el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la', text: s}), el('p', {class: 'en-text', lang: 'en', text: PRE_EN[s] || ''})]));
      if (s === 'Dóminus vobíscum.') box.appendChild(el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la'}, [el('span', {class: 'o-mark', text: '℟. '}), 'Et cum spíritu tuo.']), el('p', {class: 'en-text', lang: 'en', text: 'And with thy spirit.'})]));
    });
    var og = toned() ? tonePrayer(x.la, false) : null, pg = !og && isSung() ? tonePrayer(x.la, false) : null;   // pg: in the pews, for the Amen
    if (og) {
      box.appendChild(gabcBox(og));
      box.appendChild(el('p', {class: 'en-text tone-en', lang: 'en'}, [x.en + (og.indexOf('A(g)men') >= 0 ? ' ℟. Amen.' : ''), enSrc(x.en_src)]));
    } else {
      box.appendChild(el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la', text: x.la}), el('p', {class: 'en-text', lang: 'en'}, [x.en, enSrc(x.en_src)])]));
      box.appendChild(amenLine(pg));
    }
    if (x.rubric && !/^The first Collect/.test(x.rubric)) box.appendChild(el('p', {class: 'o-hint rubric', text: x.rubric}));   // (notes on the first Collect stay out)
    var pg = /pp?\. [\d*\-]+/.exec(x.src || '');
    if (pg) box.appendChild(el('p', {class: 'o-hint', text: 'Missale O.P. (1939), ' + pg[0]}));
    return box;
  }
  var propAlone = false;          // the Proper alone, without the Order of Mass (drawMass)
  function drawOratio(it) {
    if (it.inter) return drawInter(it);
    if (it.extra) return drawMore(it);
    var name = {or: ['Oratio', 'Collect'], se: ['Secreta', 'Secret'], pc: ['Postcommunio', 'Postcommunion'], sp: ['Oratio super populum', 'Prayer over the People']}[it.k];
    var box = el('section', {class: 'part ordo oratio', 'data-part': 'oratio', 'data-k': it.k});
    // with the Order of Mass shown, the Collect and Postcommunion go under its heading (Oratio, Postcommunio)
    // (not on the propers page, where the Order of Mass and its headings are left out: the Collect stood there without a name; Joe, 22 Dec 2026)
    if (propAlone || !(state.ordo && window.ORDO && (it.k === 'or' || it.k === 'pc'))) box.appendChild(el('div', {class: 'part-head'}, [el('h2', {text: name[0]}), el('span', {class: 'incipit', text: it.k === 'sp' && it.x[2] ? name[1] + ' · ' + it.x[2] : name[1]})]));
    else box.classList.add('cont');
    if (it.unica) box.appendChild(el('p', {class: 'o-xlab', text: 'With the prayer ' + it.unica.replace(/^Commemoration: /, '') + ', under one conclusion (R. 406)'}));
    // Missale O.P. 1939 (Feria IV Cinerum): "Flectamus genua, et Levate, quotidie in Quadragesima in Missa de tempore:
    // exceptis Dominicis, et die Cenae, et Sabbato Paschae"; the deacon sings them after Oremus, before the Collect
    if (it.k === 'or' && flectamusDay(state.key, state.date)) {
      // sung: Orémus has just been sung (Order of Mass); the deacon's Flectámus génua, Leváte (Missal Appendix p. 34)
      if (toned()) { box.appendChild(chantBox('op-m39-flectamus', {noDrop: true})); box.appendChild(el('p', {class: 'en-text tone-en', lang: 'en', text: 'Let us kneel. ℟. Arise.'})); }
      else box.appendChild(el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la', text: 'Orémus. ℣. Flectámus génua. ℟. Leváte.'}), el('p', {class: 'en-text', lang: 'en', text: 'Let us pray. ℣. Let us kneel. ℟. Arise.'})]));
    }
    // Lenten ferias: after the Postcommunion the priest sings Orémus (Proc. O.P. 1913, p. 405) and the deacon
    // Humiliáte cápita vestra Deo (Missal Appendix p. 34)
    if (it.k === 'sp' && toned()) {
      box.appendChild(chantBox('op-h-oremus', {noDrop: true}));
      box.appendChild(chantBox('op-m39-humiliate', {noDrop: true}));
      box.appendChild(el('p', {class: 'en-text tone-en', lang: 'en', text: 'Let us pray. ℣. Bow down your heads before God.'}));
    } else if (it.k === 'sp') box.appendChild(el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la', text: 'Orémus. ℣. Humiliáte cápita vestra Deo.'}), el('p', {class: 'en-text', lang: 'en', text: 'Let us pray. ℣. Bow down your heads before God.'})]));
    // at a Sung or Solemn Mass the Collect, Postcommunion and Prayer over the People are sung in the tone of the
    // prayers (tonePrayer; Orémus is sung just before); the Secret is said in a low voice
    var og = null;
    if (toned() && it.k !== 'se') og = tonePrayer(it.x[0], false);
    var pg = !og && isSung() && it.k !== 'se' ? tonePrayer(it.x[0], false) : null;   // in the pews: the chant of its Amen
    if (og) {
      box.appendChild(gabcBox(og));
      var amen = og.indexOf('A(g)men') >= 0;
      box.appendChild(el('p', {class: 'en-text tone-en', lang: 'en'}, [it.x[1] + (amen ? ' ℟. Amen.' : ''), enSrc(it.es)]));
      if (!amen) box.appendChild(el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la'}, [el('span', {class: 'o-mark', text: '℟. '}), 'Amen.'])]));
      return box;
    }
    if (it.k === 'se' && isSung() && !it.more) {
      // said in a low voice as far as "Deus"; "Per omnia saecula saeculorum" is sung aloud at the beginning of the Preface
      // the printed pointing before "per ómnia" is kept ("Deus: per ómnia" -> "Deus:"; a comma where there is none)
      var sl = it.x[0].replace(/\s*([,:;]?)\s*per ómnia sǽcula sæculórum\.?\s*$/i, function (m, p) { return p || ','; }), se = it.x[1].replace(/,?\s*(?:world without end|forever and ever)\.?\s*$/i, ',');
      box.appendChild(el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la', text: sl}), el('p', {class: 'en-text', lang: 'en'}, [se, enSrc(it.es)]), ]));
      return box;
    }
    box.appendChild(el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la', text: it.x[0]}), el('p', {class: 'en-text', lang: 'en'}, [it.x[1], enSrc(it.es)])]));
    box.appendChild(amenLine(pg));
    return box;
  }
  // a 2nd or 3rd prayer: Orémus before the 2nd; the conclusion only on the last; at the Secret of a sung Mass,
  // "Per omnia saecula saeculorum" of the last is sung at the beginning of the Preface
  // the text of a 2nd or 3rd prayer: its conclusion only on the last (also used by the booklets)
  var NTH = {2: '2nd', 3: '3rd'};
  function moreText(it, sung) {
    var p = it.p, la = p.la, en = p.en, lc = it.last ? p.lc : '', ec = it.last ? p.ec : '';
    if (it.k === 'se' && sung && it.last) { lc = lc.replace(/\s*([,:;]?)\s*per ómnia sǽcula sæculórum\.?\s*$/i, function (m, p) { return p || ','; }); ec = ec.replace(/,?\s*(?:world without end|forever and ever)\.?\s*$/i, ','); }   // as above: no "Deus:,"
    if (lc) { la = la.replace(/\s+$/, '') + ' ' + lc; en = en.replace(/[\s.;:,]+$/, '') + (p.cont ? ', ' : '; ') + ec.charAt(0).toLowerCase() + ec.slice(1); }
    else { la = la.replace(/[\s:;,]+$/, '') + (/[.!?]$/.test(la.trim()) ? '' : '.'); en = en.replace(/[\s:;,.]+$/, '') + '.'; }
    return {la: la, en: en, label: (NTH[it.extra] || it.extra + 'th') + ' prayer · ' + p.title};
  }
  function drawMore(it) {
    var p = it.p, box = el('section', {class: 'part ordo oratio cont o-extra', 'data-part': 'oratio', 'data-k': it.k});
    if (it.extra === 2) box.appendChild(el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la', text: 'Orémus.'}), el('p', {class: 'en-text', lang: 'en', text: 'Let us pray.'})]));
    box.appendChild(el('p', {class: 'o-xlab', text: (NTH[it.extra] || it.extra + 'th') + ' prayer · ' + p.title}));
    var mt = moreText(it, isSung()), la = mt.la, en = mt.en;
    var src = enSrc(p.s);
    // at a sung Mass the Collect and Postcommunion are sung in the tone of the prayers (Harrison 1920, pp. 66-67), Orémus
    // before the second, the conclusion and Amen only on the last; the Secret is said in a low voice
    var og = null;
    if (toned() && it.k !== 'se') og = tonePrayer(la, it.extra === 2);
    var pg = !og && isSung() && it.k !== 'se' && it.last ? tonePrayer(la, it.extra === 2) : null;   // in the pews: the chant of its Amen
    if (og) {
      if (it.extra === 2) { var orl = box.querySelector('.o-line'); if (orl) box.removeChild(orl); }   // Orémus is sung with the tone
      box.appendChild(gabcBox(og));
      box.appendChild(el('p', {class: 'en-text tone-en', lang: 'en'}, [(it.extra === 2 ? 'Let us pray. ' : '') + en + (it.last ? ' ℟. Amen.' : ''), src]));
      return box;
    }
    box.appendChild(el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la', text: la}), el('p', {class: 'en-text', lang: 'en'}, [en, src])]));
    if (it.last && !(it.k === 'se' && isSung())) box.appendChild(amenLine(pg));
    return box;
  }
  // Holy Week transcribed as printed. Markup: {red}, *black inside a rubric*, ^initial
  function hwInline(s, rubric) {
    var out = [], re = rubric ? /\{([^}]*)\}|\*([^*]*)\*|\^(\S)/g : /\{([^}]*)\}|\^(\S)/g, last = 0, m;
    while ((m = re.exec(s))) {
      if (m.index > last) out.push(s.slice(last, m.index));
      if (m[1] != null) out.push(el('span', {class: 'r', text: m[1]}));
      else if (rubric && m[2] != null) out.push(el('span', {class: 'k', text: m[2]}));
      else out.push(el('span', {class: 'r ini', text: rubric ? m[3] : m[2]}));
      last = re.lastIndex;
    }
    if (last < s.length) out.push(s.slice(last));
    return out;
  }
  // Holy Week chant: drawn in place, as on the Mass pages, when it comes near the screen.
  // Everything needed is kept on data- attributes, so a copied node still draws.
  var hwIO = null;
  function hwGo(wrap) {
    if (wrap.getAttribute('data-done')) return; wrap.setAttribute('data-done', '1');
    var box = wrap.querySelector('.chant'), id = wrap.getAttribute('data-id');
    box.innerHTML = ''; box.appendChild(el('p', {class: 'loading', text: 'Loading…'})); chHold(box, id);
    // window.OPGabcFilter (js/hwnames.js) may put a typed name into the GABC, or choose another file, before drawing
    loadGabc(id).then(function (text) { return window.OPGabcFilter ? window.OPGabcFilter(id, text) : text; })
      .then(function (text) { box.innerHTML = ''; var g = splitGabc(text); renderInto(box, g.body, g.header, wrap.getAttribute('data-p') || undefined); hwSung(wrap, g.body); })
      .catch(function (e) { showError(box, e); });
  }
  // the words of a score are not printed a second time under it: a line after it whose Latin is all in the score keeps only its
  // English (class hw-sung, style.css). A line with a rubric or a cross that the score has not stays whole.
  function hwSung(wrap, body) {
    var fold = function (t) { return String(t).toLowerCase().replace(/ǽ|æ/g, 'ae').replace(/œ́|œ/g, 'oe').replace(/j/g, 'i').normalize('NFD').replace(/[^a-z]/g, ''); };
    var sung = fold(body.replace(/<sp>'?(ae|oe)<\/sp>/g, '$1').replace(/<v>[\s\S]*?<\/v>|<sp>[\s\S]*?<\/sp>/g, '').replace(/\([^)]*\)/g, '').replace(/<[^>]+>/g, '')), at = 0, crosses = (body.match(/✠|\+/g) || []).length;
    for (var r = wrap.nextElementSibling; r && r.classList.contains('hw-t'); r = r.nextElementSibling) {
      var la = r.querySelector('.la'); if (!la) break;
      var rub = [].filter.call(la.querySelectorAll('.r'), function (x) { return !x.classList.contains('ini') && !/^[\s℣℟.*]*$/.test(x.textContent) && !(crosses && /^\s*✠\s*$/.test(x.textContent)); });
      var w = fold(la.textContent.replace(/[℣℟]\.?/g, '')), k = w ? sung.indexOf(w, at) : -1;
      if (rub.length || k < 0) break;
      at = k + w.length; r.classList.add('hw-sung');
    }
    // the Missal's text printed before its own chant (the Tracts of Good Friday): its title stays, the words are in the score
    var pr = wrap.previousElementSibling, pla = pr && pr.classList.contains('hw-t') && pr.querySelector('.la');
    if (pla && !pla.querySelector('.hw-dup')) {
      var ti = [], tx = []; [].forEach.call(pla.childNodes, function (x) { (x.nodeType === 1 && x.classList.contains('r') && !x.classList.contains('ini') && !/^[\s℣℟.*]*$/.test(x.textContent) ? ti : tx).push(x); });
      var pw = fold(tx.map(function (x) { return x.textContent; }).join('').replace(/[℣℟]\.?/g, ''));
      if (ti.length === 1 && ti[0] === pla.firstChild && pw.length > 30 && sung.indexOf(pw) === 0) { var du = el('span', {class: 'hw-dup'}); tx.forEach(function (x) { du.appendChild(x); }); pla.appendChild(du); }
    }
  }
  // a chant's label: its name in red; the tone and the book after it, small and grey (not on a phone)
  function hwLabel(n) {
    var m = /^(.*?)((?: · in the [^(]*?| in tono [^(]*?)?(?:\s*\((?:Processionarium|Proc\.|Missale|Graduale|Triduum)[^)]*\)(?:, adapted)?)?)$/.exec(n);
    return el('p', {class: 'hw-chant-n'}, [el('span', {text: m ? m[1] : n}), m && m[2] ? el('span', {class: 'hw-cn', text: ' ' + m[2].replace(/^\s*·?\s*/, '')}) : null]);
  }
  // draw a Holy Week chant again (js/hwnames.js, when the name typed beside it changes)
  window.OPHwRedraw = function (wrap) { wrap.removeAttribute('data-done'); hwGo(wrap); };
  function hwWatch(root) {
    var ws = (root || document).querySelectorAll('.hw-chant:not([data-done])');
    if (!('IntersectionObserver' in window)) { Array.prototype.forEach.call(ws, hwGo); return; }
    if (!hwIO) hwIO = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { hwIO.unobserve(e.target); hwGo(e.target); } }); }, {rootMargin: '600px 0px'});
    Array.prototype.forEach.call(ws, function (w) { hwIO.observe(w); });
    // the notes of the chants further down are fetched when the page has nothing else to do, so that they are at hand if the page is printed
    clearTimeout(hwAhead); hwAhead = setTimeout(function () {
      if (navigator.connection && navigator.connection.saveData) return;
      var L = Array.prototype.filter.call(ws, function (w) { return !w.getAttribute('data-done') && w.isConnected && w.getClientRects().length; });
      (function next() { var w = L.shift(); if (!w) return; if (w.getAttribute('data-done')) return next(); loadGabc(w.getAttribute('data-id')).then(function (t) { w.__gabc = t; }, function () {}).then(function () { (window.requestIdleCallback || setTimeout)(next); }); })();
    }, 3500);
  }
  var hwAhead = 0;
  document.addEventListener('keydown', function (e) {   // Cmd or Ctrl + P before they are all here: fetched first, then printed
    if (!(e.metaKey || e.ctrlKey) || e.shiftKey || e.altKey || String(e.key).toLowerCase() !== 'p') return;
    var L = Array.prototype.filter.call(document.querySelectorAll('.hw-chant:not([data-done])'), function (w) { return !w.__gabc && w.getClientRects().length; }); if (!L.length) return;
    e.preventDefault(); Promise.all(L.map(function (w) { return loadGabc(w.getAttribute('data-id')).then(function (t) { w.__gabc = t; }, function () {}); })).then(function () { window.print(); });
  });
  function hwChant(b) {
    var c = b.t === 'G' ? {id: b.id} : (state.parts[b.p] || [])[b.i];
    if (!c || !c.id) return null;
    var wrap = el('div', {class: 'hw-chant', 'data-id': c.id, 'data-p': b.p || ''}, [b.n && !b.q ? hwLabel(b.n) : null, el('div', {class: 'chant'})]);
    // the Passion's Eli / Eloi in the book's two printed forms (Proc. p. 438; Joseph, Q12: offer both)
    if (b.alt) {
      var lab = ['Vel: the second printed form (Proc. p. 438)', 'The first printed form (Proc. p. 438)'];
      var btn = el('button', {type: 'button', class: 'hw-vel hide-print', text: lab[0].replace(/ \(Proc\. p\. \d+\)$/, '')});
      btn.addEventListener('click', function () {
        var toVel = wrap.getAttribute('data-id') === c.id;
        wrap.setAttribute('data-id', toVel ? b.alt : c.id);
        btn.textContent = lab[toVel ? 1 : 0];
        wrap.removeAttribute('data-done'); hwGo(wrap);
      });
      wrap.insertBefore(btn, wrap.firstChild);
    }
    setTimeout(function () { hwWatch(); }, 0);
    return wrap;
  }
  function hwTitle(b) { var m = /^\{([^}]*[a-zæ]{2}[^}]*)\}/.exec(b.la); return m ? m[1] : ''; }
  // all, at: the list these blocks were cut from and where (a reading in English looks at the title before it and at the text after it)
  function hwBlocks(blocks, into, all, at) {
    all = all || blocks; at = at || 0;
    var skip = 0; blocks.forEach(function (b, i) {
      if (skip) { skip--; return; }
      if (b.t === 'T' && b.s > 1 && (!b.cid || hwHas(b.cid))) {   // its title, the chants that give its words, and then its English, as for every chant of the Mass
        var tm = hwTitle(b); if (tm) into.appendChild(el('div', {class: 'r-cols o-line hw-t hw-s hw-l'}, [el('p', {class: 'la', lang: 'la', text: tm})]));
        var run = blocks.slice(i + 1, i + b.s); hwBlocks(run, into, all, at + i + 1); skip = run.length;
        into.appendChild(el('div', {class: 'r-cols o-line hw-t hw-s'}, [el('p', {class: 'en-text', lang: 'en'}, hwInline((b.en || '').replace(tm ? /^\{[^}]*\}\s*/ : /^$/, ''), false))])); return;
      }
      var en = b.t === 'G' && readEn() && hwReadEn(b, all[at + i - 1], all[at + i + 1]);
      if (en) { into.appendChild(en); all[at + i + 1].sungEn = true; } else if (b.sungEn && readEn()) return; else hwBlock1(b, into);   // (its words stand under its notes)
      if (friarsOn()) friarsHw(b, into);
    });
  }
  // a Holy Week lesson, Epistle or Gospel sung in English (BETA): the same tone as its Latin (data/passion_en.js HW_READ_TONE),
  // on the English of the title before it and of the text after it
  function hwReadEn(b, prev, next) {
    if (!readEn()) return null;
    var tone = window.HW_READ_TONE && HW_READ_TONE[b.id];
    if (!window.HW_READ_TONE || !window.OPEnglish || !window.OPMassTones || !window.OPMassTones.readingProcEn) { enLoad().then(function () { var y = window.scrollY; drawMass(); window.scrollTo(0, y); }); return null; }
    if (!tone || !next || next.t !== 'T' || !/^\^/.test(next.la || '') || !next.en) return null;
    var T = window.OPMassTones, cl = function (t) { return String(t || '').replace(/\{[^}]*\}/g, ' ').replace(/[\^*]/g, '').replace(/\s+/g, ' ').trim(); };
    var title = prev && prev.t === 'T' && /^\{(L|✠)/.test(prev.la || '') && tone !== 'Evangelium' ? cl(prev.en) : '';
    var body = cl(next.en), g = null;
    try {
      if (tone === 'Lectio') g = T.lessonProcEn(body, {title: title});
      else if (tone === 'Epistola') g = title ? T.epistleTitleProcEn(title).replace(/ \(::\)$/, ' (:) ') + T.readingProcEn(body, false).replace(/^\(f3\) /, '') : T.readingProcEn(body, false);
      else g = T.readingProcEn(body, true);
    } catch (e) { console.warn('English tone', e); return null; }
    var w = el('div', {class: 'hw-en-read'});   // not .hw-chant: that is drawn from a file (hwWatch)
    // drawn when it comes into view: a Holy Week section may still be hidden (its tab), and a hidden score has no width
    var cb = el('div', {class: 'chant tone'}), drawn = false, tries = 0, draw = function () {
      if (drawn || !cb.isConnected) return;
      if (!cb.offsetWidth) { if (tries++ < 40) setTimeout(draw, 500); return; }   // its section is still opening: try again
      drawn = true; renderInto(cb, g, {}, null, {noDrop: true});
    };
    w.appendChild(cb);
    if ('IntersectionObserver' in window) { var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { draw(); if (drawn) io.disconnect(); } }); }, {rootMargin: '600px 0px'}); setTimeout(function () { io.observe(cb); }, 0); }
    else setTimeout(draw, 0);
    w.appendChild(enNote('English adaptation of the Dominican reading tone, beta, for practice: the rite sings it in Latin.'));
    return w;
  }
  // "For friars" in the 1939 Holy Week (HW_TEXT): the lines of data/friars.js with hw (the Mass keys) go after the block whose
  // Latin matches at.re (the Caeremoniale O.P. 1869 on the Passion, Good Friday: tools/caer/text/p4c1a2.txt, p4c1a4.txt)
  function friarsHw(b, into) {
    var ash = !!(window.ASHES && ASHES[state.key]), cal = cal60() ? '60' : '39';   // also the rite of the ashes before Mass, both calendars
    if ((state.hwr !== '1939' && !ash) || !window.FRIARS || !b.la) return;
    FRIARS.forEach(function (f) {
      if (!f.hw || f.hw.indexOf(state.key) < 0 || (f.cal && f.cal !== cal) || !f.at || !new RegExp(f.at.re).test(b.la)) return;
      into.appendChild(rubLine({r: f.r, cite: f.cite, fr: f.id}));
    });
  }
  function hwHas(id) { return Object.keys(state.parts || {}).some(function (p) { return (state.parts[p] || []).some(function (c) { return String(c.id) === String(id); }); }); }
  function hwBlock1(b, into) {
    (function () {
      if (b.t === 'C' || b.t === 'G') { var ch = hwChant(b); if (ch) { if (b.pp) ch.classList.add('hw-pp-chant'); into.appendChild(ch); } return; }
      if (b.t === 'P7') { if (!BOOKP) into.appendChild(psalms7(b.n.map(function (n) { return {type: 'Psalmus', read: 'Psalmi ' + n}; }))); return; }
      if (b.t === 'F') {
        var inner = el('div', {class: 'hw-fold-body'});
        hwBlocks(b.blocks, inner);
        // the Passion (blocks marked pp by tools/hw39/build.py): the chant carries the Latin, so the Missal's Latin text
        // is shown only on request, once for the whole Passion
        var pen = b.blocks.some(function (x) { return x.pp; }) && passEn(b);
        if (pen && readEn() && window.PASSION_EN && PASSION_EN[pen]) {
          // the Passion sung in English (BETA): tools/passion/en_import.py, data/passion_en.js
          var P = PASSION_EN[pen], ib = el('div', {class: 'hw-fold-body hw-pass-en'});
          ib.appendChild(enNote('The Passion sung in English, beta, for practice: the rite sings it in Latin. Setting: ' + P.src + '.'));
          var PB = P.blocks;
          PB.forEach(function (x) {
            if (x.t === 'G') { var ch = hwChant({t: 'G', id: x.id}); if (ch) { ch.classList.add('hw-pp-chant'); ib.appendChild(ch); } }
            else ib.appendChild(el('p', {class: 'hw-en-rub'}, [el('span', {class: 'r-rub', text: x.en})]));
          });
          into.appendChild(el('details', {class: 'hw-fold'}, [el('summary', null, [el('span', {class: 'la', text: b.la}), el('span', {class: 'en-text', text: b.en})]), ib]));
          return;
        }
        if (pen && readEn() && !window.PASSION_EN) enLoad().then(function () { var y = window.scrollY; drawMass(); window.scrollTo(0, y); });
        if (b.blocks.some(function (x) { return x.pp; })) {
          var laBtn = el('button', {type: 'button', class: 'hw-la-btn hide-print', text: 'Show the Latin text of the Missal'});
          laBtn.addEventListener('click', function () {
            var on = inner.classList.toggle('hw-la-on');
            laBtn.textContent = on ? 'Hide the Latin text of the Missal' : 'Show the Latin text of the Missal';
          });
          var pbs = el('div', {class: 'hw-pbs hide-print'}, [laBtn]);
          if (pen) { var enBtn = el('button', {type: 'button', class: 'hw-la-btn', text: 'Sing in English'}); enBtn.addEventListener('click', function () { setReadEn(true); }); pbs.insertBefore(enBtn, laBtn); }
          inner.insertBefore(pbs, inner.firstChild);
        }
        into.appendChild(el('details', {class: 'hw-fold'}, [el('summary', null, [el('span', {class: 'la', text: b.la}), el('span', {class: 'en-text', text: b.en})]), inner]));
        return;
      }
      // a line whose words stand under the notes beside it (tools/hw39/sung.py): only its title is printed, and its English
      if (!BOOKP && b.t === 'I' && HWCITE.test(b.la)) { hwCite(b.en || b.la); return; }
      if (!BOOKP && b.t === 'T' && /^Credo\.?$/.test(b.la)) return;   // (the Creed itself follows, with its notes)
      if (b.t === 'R' && b.q) return;   // (the page of the Missal where the prayers under it stand)
      if (b.t === 'T' && b.s && (!b.cid || hwHas(b.cid))) {
        var tm = hwTitle(b), ln = el('div', {class: 'r-cols o-line hw-t hw-s'}, [
          tm ? el('p', {class: 'la', lang: 'la'}, [el('span', {class: 'r', text: tm})]) : null,
          el('p', {class: 'en-text', lang: 'en'}, hwInline(b.en || '', false))]);
        into.appendChild(ln); return;
      }
      var R = b.t === 'R', cls = {H: 'hw-h', I: 'hw-i', L: 'hw-l', R: 'hw-r', T: 'hw-t'}[b.t];
      if (b.t === 'L') {
        var lab = function (s) { var p = s.split(' | '); return [p[0], p[1] ? el('span', {class: 'hw-ref', text: ' ' + p[1]}) : null]; };
        into.appendChild(el('div', {class: 'r-cols o-line hw-l'}, [el('p', {class: 'la', lang: 'la'}, lab(b.la)), el('p', {class: 'en-text', lang: 'en'}, lab(b.en || ''))]));
        return;
      }
      if (b.pp === 'title') {   // the Passion's title line, sung just above: only its chapters, as the Missal prints them
        var ref = function (s) { var m = (s || '').match(/\{([^}]*)\}\s*$/); return m ? m[1] : ''; };
        into.appendChild(el('div', {class: 'r-cols o-line hw-t hw-pp hw-pp-title'}, [
          el('p', {class: 'la', lang: 'la'}, hwInline(b.la, false)),
          el('p', {class: 'hw-pp-ref', text: ref(b.en) || ref(b.la)})]));
        return;
      }
      if (b.t === 'I' && /^Si /.test(b.la)) { R = true; cls = 'hw-r'; }   // (a case: a rubric)
      var cut = function (t) { return !BOOKP && R ? t.replace(/\s*\((?:Cærem|Caerem)[^)]*\)\s*$/, function (m) { hwCite(m.replace(/^\s*\(|\)\s*$/g, '')); return ''; }) : t; };
      into.appendChild(el('div', {class: 'r-cols o-line ' + cls + (b.pp ? ' hw-pp' : '')}, [
        el('p', {class: 'la', lang: 'la'}, hwInline(cut(b.la), R)),
        el('p', {class: 'en-text', lang: 'en'}, hwInline(cut(b.en || ''), R))]));
    })();
  }
  var hwCites = null, hwSec = '', HWCITE = /^(?:Ex Officio Triduo|Ex Processionario|Missale O\.P\.|The Missal prints)/;
  function hwCite(t) { t = hwSec + ': ' + t; if (hwCites && hwCites.indexOf(t) < 0) hwCites.push(t); }
  function drawHwText(sec, n) {
    var box = el('section', {class: 'part ordo hw' + (sec.cont ? ' hw-cont' : ''), 'data-part': 'hw'});
    if (!sec.cont) box.appendChild(el('div', {class: 'part-head'}, [el('h2', {text: sec.la}), el('span', {class: 'incipit', text: sec.en})]));
    hwSec = sec.en || sec.la; if (!sec.cont && sec.src) { if (BOOKP) box.appendChild(el('p', {class: 'meta hw-src', text: sec.src})); else hwCite(sec.src); }
    // the title the book prints over a section says what its head, or the head of the page, says already
    hwBlocks(sec.blocks[0] && sec.blocks[0].t === 'H' ? sec.blocks.slice(1) : sec.blocks, box);
    return box;
  }
  function findKyriale(name) { var r = null; D.kyriale.forEach(function (id) { if (D.chants[id].i === name) r = id; }); return r; }
  // the celebrant intones the Gloria and the Credo (as the priest's booklet gives them): his view gives
  // the intonation in notes and then the text, from "Et in terra pax" and "Patrem omnipotentem" (Joseph, 3 Dec 2026, 23:23)
  function intonedText(k) {
    var O = window.ORDO && ORDO[k === 'gl' ? 'glLow' : 'crLow'], l = O && O.lines.filter(function (x) { return x.la; })[0];
    if (!l) return null;
    var la = k === 'gl' ? l.la.replace(/^Glória in excélsis Deo\.\s*/, '') : l.la.replace(/^Credo in unum Deum,\s*/, '');
    var en = k === 'gl' ? (l.en || '').replace(/^Glory (be )?to God (in|on) (the )?high(est)?\.\s*/i, '') : (l.en || '').replace(/^I believe in one God,\s*/i, '');
    return {la: la.charAt(0).toUpperCase() + la.slice(1), en: en.charAt(0).toUpperCase() + en.slice(1)};
  }
  function intonationOf(body) {
    var cut = body.search(/\s(?:\((?:,|;|:|::)\d?\)\s*)*(Et|Pa)\{?\w*\}?\w*\(/);
    if (cut <= 0) return null;
    return body.slice(0, cut).replace(/\s*\((?:,|;|:|::)\)\s*$/, '').replace(/\bGL\{ó\}/, 'Gló').replace(/<v>\\emph\{vel\}<\/v>/g, '<i>vel</i> ') + ' (::)';
  }
  function drawOrdinary(k, id) {
    if ((k === 'gl' || k === 'cr') && priestView() && isSung()) {
      var tx = intonedText(k);
      if (tx) {
        var ps = el('section', {class: 'part', 'data-part': k});
        ps.appendChild(el('div', {class: 'part-head hide-print'}, [el('h2', {text: ORD_LABEL[k]}), el('span', {class: 'incipit', text: D.chants[id] ? clean(D.chants[id].i) : ''})]));
        ps.appendChild(el('h2', {class: 'print-only', text: ORD_LABEL[k]}));
        ps.appendChild(el('p', {class: 'hint rubric', text: 'The celebrant intones:'}));
        var ib = el('div', {class: 'chant'}); ps.appendChild(ib);
        loadGabc(id).then(function (t) { var g = splitGabc(t), ig = intonationOf(g.body); if (ig) renderInto(ib, ig, g.header, null); else ib.remove(); }, function () { ib.remove(); });
        ps.appendChild(el('div', {class: 'r-cols o-line'}, [el('p', {class: 'la', lang: 'la', text: tx.la}), el('p', {class: 'en-text', lang: 'en', text: tx.en})]));
        return ps;
      }
    }
    var slot = el('section', {class: 'part', 'data-part': k, id: (k === 'ky' || k === 'as') && !ordIdUsed ? (ordIdUsed = true, 'ordinary') : null});
    var box = el('div', {class: 'chant'}), nm = D.chants[id] ? D.chants[id].i : '';
    var label = k === 'it' && (/^Benedicamus/.test(nm) || rubricsOf(state.key, state.date).dismiss === 'ben') ? 'Benedicamus Domino' : k === 'it' && /^Requiescant/.test(nm) ? 'Requiescant in pace' : ORD_LABEL[k];
    slot.appendChild(el('div', {class: 'part-head hide-print'}, [el('h2', {text: label}), el('span', {class: 'incipit', text: D.chants[id] ? clean(D.chants[id].i) : ''})]));
    slot.appendChild(el('h2', {class: 'print-only', text: label + (D.chants[id] ? ' · ' + clean(D.chants[id].i).replace(/^(Kyrie|Gloria|Credo|Sanctus|Agnus|Ite|Benedicamus)\s*/, '') : '')}));
    slot.appendChild(box);
    if (k === 'ag' && rubricsOf(state.key, state.date).requiem && !findKyriale('Agnus (Requiem)'))
      slot.appendChild(el('p', {class: 'hint rubric', text: 'At a Mass for the Dead: “dona eis requiem” twice, and the third time “dona eis requiem sempiternam”.'}));
    if (k === 'ky' && id === findKyriale('Kyrie IV') && state.ord !== 'IV')
      slot.appendChild(el('p', {class: 'hint rubric', text: 'In Paschaltide the Easter Kyrie is sung on Sundays and on Doubles and above (Graduale O.P. 1928, Kyriale p. 129*).'}));
    box.appendChild(el('p', {class: 'loading', text: 'Loading…'})); chHold(box, id);
    if (k === 'as') slot.appendChild(drawAspergesPrayers());
    loadGabc(id).then(function (t) { var g = splitGabc(t); if (k === 'as') g.body = aspergesGabc(g.body); renderInto(box, k === 'it' ? dismissGabc(g.body, rubricsOf(state.key, state.date).dismiss === 'ben') : g.body, g.header, null); }, function (e) { showError(box, e); });
    return slot;
  }

  // the Asperges as the Missale O.P. (1939), p. 33 orders it: Ps. Miserere and Gloria Patri, then the antiphon again; on
  // Passion and Palm Sunday "loco Gloria dicitur Et secundum multitudinem"; in Paschaltide Vidi aquam with the verse Haec dies
  // (Easter Day), Confitemini (the other Sundays to Pentecost exclusive) or Emitte (Pentecost). The Graduale prints the variants
  // one after another: only the day's is shown.
  function aspergesGabc(b) {
    var d = state.date, f = d ? diffDays(d, easter(d.getFullYear())) : 999;
    b = b.replace(/<alt>[\s\S]*?<\/alt>/g, '');
    if (/Vi\(ef\)di/.test(b)) {
      var parts = b.split(/(?=<sp>V\/<\/sp>\.)/), ant = parts[0], vs = parts.slice(1);
      var want = f === 0 ? /^<sp>V\/<\/sp>\.\s*Hæc/ : f === 49 ? /^<sp>V\/<\/sp>\.\s*E\(/ : /^<sp>V\/<\/sp>\.\s*Con\(/;
      var v = vs.filter(function (x) { return want.test(x); })[0] || vs[0] || '';
      return ant + v;
    }
    var i1 = b.search(/Gló\(cfe\)ri/), i2 = b.search(/<sp>V\/<\/sp>\.\s*Et\(cfe\)\s*se/);
    if (i1 < 0 || i2 < 0) return b;
    if (f === -14 || f === -7) return b.slice(0, i1) + b.slice(i2).replace(/^<sp>V\/<\/sp>\.\s*/, '');
    return b.slice(0, i2);
  }
  // "Postea dicat Sacerdos" (Missale O.P. 1939, p. 33): the versicles and the prayer after the Asperges
  function drawAspergesPrayers() {
    var d = state.date, f = d ? diffDays(d, easter(d.getFullYear())) : 999, tp = f >= 0 && f <= 49 ? ' Allelúia.' : '', tpe = tp ? ' Alleluia.' : '';
    var L = [
      {la: '℣. Osténde nobis, Dómine, misericórdiam tuam.' + tp, en: '℣. Show us, O Lord, Thy mercy.' + tpe},
      {la: '℟. Et salutáre tuum da nobis.' + tp, en: '℟. And grant us Thy salvation.' + tpe},
      {la: '℣. Dómine exáudi oratiónem meam.', en: '℣. O Lord, hear my prayer.'},
      {la: '℟. Et clamor meus ad te véniat.', en: '℟. And let my cry come unto Thee.'},
      {la: '℣. Dóminus vobíscum.', en: '℣. The Lord be with you.'},
      {la: '℟. Et cum spíritu tuo.', en: '℟. And with thy spirit.'},
      {la: 'Orémus. Exáudi nos, Dómine sancte, Pater omnípotens, ætérne Deus: et míttere dignéris sanctum Angelum tuum de cælis; qui custódiat, fóveat, prótegat, vísitet, atque deféndat omnes habitántes in hoc habitáculo: Per Christum Dóminum nostrum.',
       en: 'Let us pray. Hear us, O holy Lord, almighty Father, everlasting God: and vouchsafe to send Thy holy Angel from heaven, to guard, cherish, protect, visit and defend all that dwell in this house. Through Christ our Lord.'},
      {la: '℟. Amen.', en: '℟. Amen.'}];
    var box = el('div', {class: 'asp-after'});
    box.appendChild(el('p', {class: 'hint rubric', title: 'Missale O.P. 1939, p. 33: “Postea dicat Sacerdos”; p. 40, De officio ministrorum altaris 2: “stando ante gradus presbyterii … dicat ℣. Ostende nobis, etc. Dominus vobiscum. Oremus. Exaudi nos”', text: 'When the antiphon is finished, the priest, standing before the steps, says:'}));
    var mk = function (t, cls, lang) {
      var m = /^(℣\.|℟\.)\s*/.exec(t);
      return el('p', {class: cls, lang: lang}, m ? [el('span', {class: 'o-mark', text: m[1] + ' '}), t.slice(m[0].length)] : [t]);
    };
    // sung: the versicles in the tone "quotiescumque dicitur ℣. a Sacerdote" (Proc. O.P. 1913, pp. 395-396), the prayer
    // (not "de corpore Missae") in the tone of the prayers at the Hours (pp. 407-408): gabc/op-tone-asperges-*
    // the Asperges belongs to the sung principal Mass of Sunday, so its versicles and prayer are always given in their tone
    // (only a Low Mass chosen on the page shows them as text)
    if (state.ordo !== 'low' && !pewsView()) {   // in the pews: as text, with the people's answers (toned)
      box.appendChild(chantBox(tp ? 'op-tone-asperges-v-tp' : 'op-tone-asperges-v', {noDrop: true}));
      box.appendChild(el('p', {class: 'en-text tone-en', lang: 'en', text: L.slice(0, 4).map(function (l) { return l.en; }).join(' ')}));
      box.appendChild(chantBox('op-tone-asperges-or', {noDrop: true}));
      box.appendChild(el('p', {class: 'en-text tone-en', lang: 'en', text: L.slice(4).map(function (l) { return l.en; }).join(' ')}));
      return box;
    }
    L.forEach(function (l, i) {
      // in the pews at a sung Mass the people's answers keep their notes (respLine)
      if (state.ordo !== 'low' && /^℟\./.test(l.la)) { box.appendChild(respLine(i < 4 ? (tp ? 'op-tone-asperges-v-tp' : 'op-tone-asperges-v') : 'op-tone-asperges-or', l.la, l.en)); return; }
      box.appendChild(el('div', {class: 'r-cols o-line'}, [mk(l.la, 'la', 'la'), mk(l.en, 'en-text', 'en')]));
    });
    return box;
  }

  // ---------------------------------------------------------------- readings
  var bibleCache = {};
  function bibleBook(lang, book) {
    var key = lang + '/' + book;
    if (!bibleCache[key]) bibleCache[key] = fetch('bible/' + lang + '/' + encodeURIComponent(book) + '.txt').then(function (r) {
      if (!r.ok) throw new Error(book); return r.text();
    }).then(function (t) {
      var v = {};
      t.split('\n').forEach(function (l) { var a = l.split('\t'); if (a.length >= 3) v[a[0] + ':' + a[1]] = a.slice(2).join(' '); });
      return v;
    });
    return bibleCache[key];
  }
  // 'Ad Romanos 13: 11-14' or '3 Regum 19: 3-8'; several sections separated by ';', verse lists by ','
  function parseRef(ref) {
    var m = /^(\d)?\s*([^\d:]+?)(?:\s+(\d))?\s+(\d+):\s*(.+)$/.exec(ref.trim());
    if (!m) return null;
    var book = m[2].trim() + (m[1] ? ' ' + m[1] : (m[3] ? ' ' + m[3] : '')), ch = +m[4], out = [];
    m[5].split(';').forEach(function (seg) {
      seg = seg.trim();
      var c = /^(\d+):\s*(.*)$/.exec(seg);
      if (c) { ch = +c[1]; seg = c[2]; }
      seg.split(',').forEach(function (r) {
        var x = /^(\d+)[a-c]?(?:\s*-\s*(?:(\d+):)?(\d+)[a-c]?)?$/.exec(r.trim());
        if (!x) return;
        var a = +x[1], ch2 = x[2] ? +x[2] : ch, b = x[3] ? +x[3] : a;
        out.push([ch, a, ch2, b]);
        ch = ch2;
      });
    });
    return {book: book, ranges: out};
  }
  function readingText(lang, ref) {
    var p = parseRef(ref);
    if (!p) return Promise.resolve('');
    return bibleBook(lang, p.book).then(function (v) {
      var words = [];
      p.ranges.forEach(function (r) {
        for (var c = r[0]; c <= r[2]; c++) {
          for (var n = (c === r[0] ? r[1] : 1); n <= (c === r[2] ? r[3] : 200); n++) {
            if (v[c + ':' + n] === undefined) { if (c < r[2]) break; else continue; }
            words.push(v[c + ':' + n]);
          }
        }
      });
      return words.join(' ');
    });
  }
  var READ_LA = {Lesson: 'Lectio', Epistle: 'Epistola', Gospel: 'Evangelium', Psalmus: 'Psalmus', Canticum: 'Canticum'};
  // the Missal's own text (title + opening formula) where tools/m33 read it from the 1933 Missal
  // Masses said from a Common: their readings are the Common's, as the Missal prints them. S0417b: M39 p. 413, "Officium
  // Gaudeamus, ut in Communi nec Virg. nec Mart., pag. 36*". The Beati raised after 1939 (not in the Missal): the Common whose
  // chants the site gives them, all five chants the same (Joseph, 6 Dec 2026: no Roman references)
  var READ_FROM = {S0417b: 'C36s', S0110b: 'C55s', S0704b: 'C55s', S1209b: 'C55s', S0401b: 'C11s', S0708b: 'C11s', S0508b: 'C25s',
    S0521b: 'C32s', S0907b: 'C32s', S0620bx: 'C51s', S1119b: 'C51s'};
  function m33Readings(key, rs) {
    // the 1933 Missal wins (checked in tools/m33); a part it does not give (scan unreadable) keeps the site's reference, but
    // never one taken from the Roman Missal (masses.js roman: true)
    var R = window.READINGS33 || {}, M = R[key] || [], F = (READ_FROM[key] && R[READ_FROM[key]]) || [];
    rs = (rs || []).filter(function (r) { return !r.roman; });
    if (!M.length && !F.length) return rs;
    var g = function (r) { return r.type === 'Gospel'; }, ng = function (r) { return !g(r); };
    var pick = function (a) { return {type: a.type, ref: a.ref, title: a.title, title_en: a.title_en, la: a.la, en: a.en, p33: a.p33, en_src: a.en_src}; };
    var pre = M.filter(ng).length ? M.filter(ng).map(pick) : F.filter(ng).length ? F.filter(ng).map(pick) : rs.filter(ng);
    var gos = M.filter(g).length ? M.filter(g).map(pick) : F.filter(g).length ? F.filter(g).map(pick) : rs.filter(g);
    return pre.concat(gos);
  }
  // a reading sung at a Sung or Solemn Mass: [title gabc or null, body gabc] or null. Processionarium O.P. (1913):
  // the prophecies (every lesson before the last one in the Epistle's place) in the tone of the lessons, pp. 408-413;
  // the Epistle (or the lesson in its place), pp. 414-419; the Gospel, pp. 424-426 (Lead B's OPMassTones.*Proc).
  // Until those are there, Harrison (1920) ch. VI 5-6. pro: the reading is a prophecy.
  function toneReading(la, r, pro) {
    var T = window.OPMassTones, gos = r.type === 'Gospel';
    if (!T || !la) return null;
    try {
      // the Gospel's Dóminus vobíscum and Sequéntia are sung in the Order of Mass just before (singLines): the body only
      if (gos && T.readingProc) return [null, T.readingProc(la, true)];
      if (pro && T.lessonProc) return [null, T.lessonProc(la, {title: r.title || ''})];
      if (T.readingProc && T.epistleTitleProc) return [r.title ? T.epistleTitleProc(r.title) : null, T.readingProc(la, false)];
      return [gos || !r.title ? null : T.epistleTitle(r.title), T.reading(la, gos)];
    } catch (e) { console.warn('tone', e); return null; }
  }
  // a rubric printed inside a reading (e.g. Phil 2, "Hic genuflectitur :", Missal p. 428; Joseph 28 Nov): marked ⟦…⟧ in
  // data/readings33.js; shown in red, left out of the sung tone, kept as plain words elsewhere
  var RUB_IN = /⟦([^⟧]*)⟧\s*/g;
  function rubOut(t) { return (t || '').replace(RUB_IN, ''); }
  function rubPlain(t) { return (t || '').replace(/⟦([^⟧]*)⟧/g, '$1'); }
  function rubNodes(t) {
    var out = [], last = 0, m; RUB_IN.lastIndex = 0;
    while ((m = RUB_IN.exec(t || ''))) { if (m.index > last) out.push(document.createTextNode(t.slice(last, m.index))); out.push(el('span', {class: 'r-rub', text: m[1]})); out.push(document.createTextNode(' ')); last = RUB_IN.lastIndex; }
    out.push(document.createTextNode((t || '').slice(last))); return out;
  }
  // ---------------------------------------------------------------- the readings chanted in English (BETA)
  // localStorage readEn = '1'; data/en_stress.js and js/entone.js are loaded only when English is chosen
  function readEn() { try { return localStorage.getItem('readEn') === '1'; } catch (e) { return false; } }
  var enLoading = null;
  function enLoad() {
    if (window.OPEnglish && window.EN_STRESS && window.OPMassTones && window.PASSION_EN) return Promise.resolve();
    if (enLoading) return enLoading;
    var add = function (src) { return new Promise(function (ok, no) { var x = document.createElement('script'); x.src = src; x.onload = ok; x.onerror = no; document.head.appendChild(x); }); };
    // the tones (js/psalm.js, js/mtones.js) are not on every page (Holy Week): loaded with the English
    enLoading = (window.OPPsalm ? Promise.resolve() : add('js/psalm.js')).then(function () { return window.OPMassTones && window.OPMassTones.readingProcEn ? null : add('js/mtones.js'); })
      .then(function () { return window.EN_STRESS ? null : add('data/en_stress.js'); }).then(function () { return window.OPEnglish ? null : add('js/entone.js'); })
      .then(function () { return window.PASSION_EN ? null : add('data/passion_en.js'); });
    return enLoading;
  }
  function enTone(r, pro) {
    var T = window.OPMassTones;
    if (!window.OPEnglish || !T || !T.readingProcEn) { enLoad().then(function () { var y = window.scrollY; drawMass(); window.scrollTo(0, y); }); return null; }
    try {
      var gos = r.type === 'Gospel';
      if (pro && T.lessonProcEn) return [null, T.lessonProcEn(rubOut(r.en), {title: r.title_en || ''})];
      return [!gos && r.title_en ? T.epistleTitleProcEn(r.title_en) : null, T.readingProcEn(rubOut(r.en), gos)];
    } catch (e) { console.warn('English tone', e); return null; }
  }
  // the Passions in English (data/passion_en.js); the restored Holy Week reads a shorter one (from Gethsemani to the burial)
  function passEn(b) {
    var m = /(?:according to |\()(Matthew|Mark|Luke|John)\b/.exec(b.en || ''), p = m ? {Matthew: 'mt', Mark: 'mc', Luke: 'lc', John: 'jo'}[m[1]] : null;
    return p && p !== 'jo' && state.hwr === '1959' ? p + '59' : p;
  }
  // "Readings in English" is one setting for the whole site (Joseph, 3 Dec 19:15): Settings > Display, on the Mass and Holy Week
  function setReadEn(on) {
    try { localStorage.setItem('readEn', on ? '1' : '0'); } catch (e) {}
    // the Passion being read stays open, and at its beginning: Latin and English are not cut into the same lines
    var y = window.scrollY, folds = function () { return [].slice.call(document.querySelectorAll('#mass details.hw-fold')); }, nm = function (d) { var q = d.querySelector('summary .la'); return q ? q.textContent : ''; };
    var was = folds().filter(function (d) { return d.open; }).map(nm), pas = folds().filter(function (d) { return d.open && d.querySelector('.hw-pbs, .hw-pass-en > .en-beta'); })[0], at = pas && pas.getBoundingClientRect().top, pn = pas && nm(pas);
    var go = function () {
      if (!document.getElementById('mass')) return;
      drawMass(); folds().forEach(function (d) { if (was.indexOf(nm(d)) >= 0) d.open = true; });
      var q = pn && folds().filter(function (d) { return nm(d) === pn; })[0];
      if (!q) { window.scrollTo(0, y); return; }
      // the scores above are drawn as they come into view and push it down: held there until the page is still, or the reader moves
      var held = true, off = function () { held = false; }, t0 = Date.now(), E = ['wheel', 'touchstart', 'keydown', 'mousedown'];
      E.forEach(function (n) { window.addEventListener(n, off, {passive: true, once: true}); });
      (function hold() {
        if (!held || !q.isConnected || Date.now() - t0 > 4000) { E.forEach(function (n) { window.removeEventListener(n, off); }); return; }
        var d = q.getBoundingClientRect().top - Math.max(90, Math.min(at, 300)); if (Math.abs(d) > 1) window.scrollBy(0, d);
        requestAnimationFrame(hold);
      })();
    };
    if (on) enLoad().then(go, go); else go();
  }
  function enNote(text) {
    var b = el('button', {type: 'button', class: 'linkbtn', text: 'Sing in Latin'});
    b.addEventListener('click', function () { setReadEn(false); });
    return el('p', {class: 'en-beta hide-print'}, [text + ' ', b]);
  }

  function drawReading(r, pro) {
    var la = el('p', {class: 'la'}), en = el('p', {class: 'en-text'});
    var box = el('section', {class: 'reading', 'data-part': 'reading'}, [
      el('h3', null, r.type === 'Psalmus' && /^Psalmi /.test(r.ref) ? [r.ref.replace(/^Psalmi (\d+).*$/, 'Psalmus $1')] : [READ_LA[r.type], el('span', {class: 'ref', text: r.ref}), r.roman ? el('span', {class: 'badge warn', title: 'Reference from the Roman Missal (jgabc); not read from the Dominican Missal', text: 'Roman ref.'}) : null]),
      el('div', {class: 'r-cols'}, [la, en])]);
    var psTitle = function (t) { return r.type === 'Psalmus' ? t.replace(/^(Ipsi David[^.]*|Canticum graduum|Psalmus David[^.]*|A Psalm for David[^.]*|A gradual canticle|A psalm of David[^.]*)\.\s*/i, '') : t; };
    if (r.la && isSung() && !pewsView() && window.OPMassTones && /^(Lesson|Epistle|Gospel)$/.test(r.type) && !r.passion && !r.said) {   // said: a last Gospel, read, not sung
      var gos = r.type === 'Gospel', tr = toneReading(rubOut(r.la), r, pro), tg = tr && tr[0], rg = tr && tr[1];
      if (rg) {
        box.querySelector('.r-cols').remove();
        // English (BETA): the same tone on the English stresses, for practice (js/entone.js; not in the books)
        // only the lessons, Epistles and Gospels (Joseph, 3 Dec 18:40): not the canticles and psalms (never sung in this tone)
        if (r.en && /^(Lesson|Epistle|Gospel)$/.test(r.type)) {
          var eg = readEn() && enTone(r, pro);
          if (eg) {
            if (eg[0]) box.appendChild(gabcBox(eg[0]));
            box.appendChild(gabcBox(eg[1]));
            box.appendChild(enNote('English adaptation of the Dominican reading tone, beta, for practice: the rite sings the readings in Latin, and no Dominican book gives a tone for English.'));
            box.appendChild(el('p', {class: 'en-text tone-en', lang: 'la'}, [el('span', {class: 'r-title', text: gos ? '' : (r.title || '')})].concat(rubNodes(r.la || ''))));
            return box;
          }
        }
        if (tg) box.appendChild(gabcBox(tg));
        box.appendChild(gabcBox(rg));
        box.appendChild(el('p', {class: 'en-text tone-en', lang: 'en'}, [el('span', {class: 'r-title', text: gos ? '' : (r.title_en || '')})].concat(rubNodes(r.en || ''), [enSrc(r.en_src)])));   // the rubric in red here too
        return box;
      }
    }
    if (r.la) {
      // the title heads each column (Latin over the Latin, English over the English); the source goes on the reference line
      la.appendChild(el('span', {class: 'r-title', text: r.title || ''})); rubNodes(r.la).forEach(function (n) { la.appendChild(n); });
      en.appendChild(el('span', {class: 'r-title', text: r.title_en || ''})); rubNodes(r.en || '').forEach(function (n) { en.appendChild(n); });
      var es = enSrc(r.en_src); if (es) en.appendChild(es);
      return box;
    }
    readingText('la', r.ref).then(function (t) { la.textContent = psTitle(t); }, function () { la.textContent = ''; });
    readingText('en', r.ref).then(function (t) { en.textContent = psTitle(t); }, function () { en.textContent = ''; });
    return box;
  }
  function drawReadings(m) {
    var box = el('section', {class: 'readings', id: 'readings'});
    var rs = (m.readings || []).filter(function (r) { return !r.roman; });   // never a Roman Missal reference
    if (!rs.length) return box;
    box.appendChild(el('h2', {class: 'caps-head', text: 'Lectiones'}));
    rs.forEach(function (r) {
      var la = el('p', {class: 'la'}), en = el('p', {class: 'en-text'});
      box.appendChild(el('div', {class: 'reading'}, [
        el('h3', null, r.type === 'Psalmus' && /^Psalmi /.test(r.ref) ? [r.ref.replace(/^Psalmi (\d+).*$/, 'Psalmus $1')] : [READ_LA[r.type], el('span', {class: 'ref', text: r.ref}), r.roman ? el('span', {class: 'badge warn', title: 'Reference from the Roman Missal (jgabc); not read from the Dominican Missal', text: 'Roman ref.'}) : null]),
        el('div', {class: 'r-cols'}, [la, en])]));
      readingText('la', r.ref).then(function (t) { la.textContent = t; }, function () { la.textContent = ''; });
      readingText('en', r.ref).then(function (t) { en.textContent = t; }, function () { en.textContent = ''; });
    });
    return box;
  }

  function drawSlot(part, index, c) {
    var slot = el('section', {class: 'part', 'data-part': part});
    var sel = chantOptions(part, c.id);
    var chantBox = el('div', {class: 'chant', 'aria-live': 'polite'});
    var editor = el('textarea', {class: 'gabc hide-print', spellcheck: 'false', rows: '6', hidden: 'hidden', 'aria-label': 'GABC of this chant'});
    var info = el('span', {class: 'src'});
    var toggle = el('button', {type: 'button', class: 'linkbtn', text: 'Edit GABC', onclick: function () {
      editor.hidden = !editor.hidden; toggle.textContent = editor.hidden ? 'Edit GABC' : 'Hide GABC';
    }});
    var remove = el('button', {type: 'button', class: 'linkbtn', text: 'Remove', onclick: function () {
      state.parts[part].splice(index, 1); drawMass(); writeHash();
    }});
    var ch = D.chants[c.id] || {};
    var incipit = el('span', {class: 'incipit', text: clean(ch.i || '').replace(/\s*\(.*?\)\s*/g, ' ').replace(/\.\.\..*$/, '').replace(/(\s*all\.)+\s*$/i, '').replace(/\s+alleluia\s*$/i, '').trim()});
    var mode = el('span', {class: 'mode'});
    var partName = part === 'an' && state.key === 'Quad6s' ? 'Ad Laudes' : PART_NAME[part];
    var head = el('div', {class: 'part-head hide-print'}, [el('h2', {text: partName}), state.edit ? sel : incipit, mode]);
    if (c.roman) head.appendChild(/Franciscan/.test(ch.i || '') ?
      el('span', {class: 'badge warn', title: 'Not in the Graduale O.P.: the melody of the Franciscan Graduale (Graduale Seraphicum)', text: 'Franciscan melody'}) :
      el('span', {class: 'badge warn', title: 'Not in the Graduale O.P. on GregoBase: the melody of the Roman Graduale', text: 'Roman melody'}));
    if (state.edit) { head.appendChild(toggle); head.appendChild(remove); }
    // where the Missal and the Graduale give different chants (masses.js vel, tools/audit/fixes/M3.json: C93s, C64s in
    // Paschaltide), each form is offered (RULINGS.md, 3 Dec 2026 09:59: "wherever the books differ on a rite, always add an
    // option for each form"): a "Vel" button swaps in the other book's form, on this page only, as the Holy Week ones (hwChant)
    if (c.vel && !state.edit) head.appendChild(el('button', {type: 'button', class: 'hw-vel', text: c.velLabel || 'Vel', onclick: function () {
      var alt = Object.assign({}, c.vel), back = Object.assign({}, c); delete back.vel; alt.vel = back;
      if (slot.parentNode) slot.parentNode.replaceChild(drawSlot(part, index, alt), slot);
    }}));
    slot.appendChild(head);
    slot.appendChild(el('h2', {class: 'print-only', text: partName}));
    if (c.bnote && !c.vtext) slot.appendChild(el('p', {class: 'hint rubric hide-print', text: c.bnote}));
    slot.appendChild(chantBox);
    var trc = c.id && (D.trans[c.id] || D.trans[String(c.id)]);
    var trDiv = null;
    // the word of the feast in the English of Gaudeámus too
    if (part === 'in' && String(c.id) === '4289' && trc && window.OPIntroit && OPIntroit.gaudWord) trc = Object.assign({}, trc, {t: trc.t.replace('Nativity', {'Præsentatióne': 'Presentation', 'Visitatióne': 'Visitation', 'Assumptióne': 'Assumption', 'Solemnitáte': 'solemnity'}[OPIntroit.gaudWord(state.key)] || 'Nativity')});
    if (trc && trc.t) { slot.classList.add('m-pair'); trDiv = el('div', {class: 'm-tr hide-print'}, trimTPText(trc.t).split(/(℣\.|℟\.)/).map(function (x) { return /^[℣℟]\.$/.test(x) ? el('span', {class: 'r', text: x}) : x; }).concat([trSrc(trc)])); slot.appendChild(trDiv); }
    slot.appendChild(editor);
    if (state.edit) slot.appendChild(el('p', {class: 'meta hide-print'}, [info]));
    sel.addEventListener('change', function () {
      state.parts[part][index] = {id: sel.value ? (/^\d+$/.test(sel.value) ? Number(sel.value) : sel.value) : null, chosen: true};
      drawMass(); writeHash();
    });
    // 1939: an Introit the Missal prints with the saint's name (Gaudeamus ... sub honore beatae N.) whose melody no Dominican book
    // prints with that name: the Missal's text, unnotated (Joseph's ruling 27 Nov 22:15; masses.js parts.in[i].m39text)
    var m39o = part === 'in' && c.id && !state.edit && ((D.masses[state.key].parts.in || []).filter(function (x) { return x.id === c.id && x.m39text; })[0] || {});
    if (String(c.id) === '4289' && window.OPIntroit && OPIntroit.gaudWord) m39o = {};          // (Gaudeámus of our Lady: the Graduale has the notes of each feast's word, js/introit.js)
    var m39t = c.vtext || m39o && m39o.m39text, m39en = c.vtext ? c.ven : m39o && m39o.m39en;
    if (m39t) {
      if (trDiv) { slot.removeChild(trDiv); slot.classList.remove('m-pair'); trDiv = null; }
      // its English (AI translation, data/masses.js ven / m39en: tools/trans/vtext_ai.py)
      if (m39en) { slot.classList.add('m-pair'); trDiv = el('div', {class: 'm-tr hide-print'}, trimTPText(m39en).split(/(℣\.|℟\.)/).map(function (x) { return /^[℣℟]\.$/.test(x) ? el('span', {class: 'r', text: x}) : x; }).concat([trSrc({s: 'own'})])); slot.insertBefore(trDiv, editor); }
      chantBox.className = 'said';
      chantBox.appendChild(el('p', {class: 'la', lang: 'la', text: m39t}));
      chantBox.appendChild(el('p', {class: 'hint rubric', text: c.vnote || 'The Missale O.P. (1939) gives this Introit with the saint’s name; no Dominican book prints its melody with that name, so the text is given without notes.'}));
      return slot;
    }
    if (!c.id) { chantBox.appendChild(el('p', {class: 'empty', text: 'Choose a chant from the list.'})); return slot; }
    if (state.key === 'C76s' && part === 'co') slot.appendChild(el('p', {class: 'hint rubric', text: 'Missale O.P. (1939), p. 54*: “Cetera ut supra, excepto quod nullum allelúia dicitur”: the Communion is sung without its alleluias, as the Offertory’s printed ending “Infra Septuag. sic terminatur” (Graduale O.P. 1950, p. 251).'}));
    chantBox.appendChild(el('p', {class: 'loading', text: 'Loading…'})); chHold(chantBox, c.id);
    loadGabc(c.id).then(function (text) {
      var g = splitGabc(text);
      if (!g.body.trim()) {
        chantBox.innerHTML = '';
        chantBox.appendChild(el('p', {class: 'empty', text: 'This chant (Graduale O.P. p. ' + D.chants[c.id].pg + ') has not been transcribed in GregoBase yet. Its GABC can be typed in the editor.'}));
        editor.hidden = false; toggle.textContent = 'Hide GABC';
      }
      var edited = state.edited[part + index];
      editor.value = edited != null ? edited : g.body;
      var h = g.header, meta = [];
      if (h.mode) mode.textContent = 'Mode ' + (ROMAN[parseInt(h.mode, 10)] || h.mode);
      if (h.mode) meta.push('Mode ' + h.mode);
      if (h.commentary) meta.push(h.commentary);
      meta.push('Graduale O.P. p. ' + D.chants[c.id].pg);
      if (h.transcriber) meta.push('transcribed by ' + h.transcriber);
      info.textContent = meta.join(' · ') + ' · ';
      info.appendChild(el('a', {href: 'https://gregobase.selapa.net/chant.php?id=' + c.id, target: '_blank', rel: 'noopener', text: 'GregoBase ' + c.id}));
      var shown = function () { return part === 'in' ? fullIntroit(editor.value, h, state.key) : editor.value; };
      // the English of the Introit follows the Latin as it is sung: Glory be, then the antiphon again
      if (part === 'in' && trDiv && !/Glory be/.test(trDiv.textContent)) {
        var lt = gabcText(shown()), ant0 = trimTPText(trc.t).split('℣.')[0].trim();
        var antE = ant0.split(/\s+/).slice(0, 6).join(' ').replace(/[,.;:]$/, '') + '…';
        if (/Gl[oó]ria Patri/.test(lt) && !/sine Gl[oó]ria Patri/.test(lt)) { trDiv.appendChild(document.createTextNode(' Glory be to the Father, and to the Son, and to the Holy Ghost. As it was in the beginning, is now, and ever shall be, world without end. Amen. ')); }
        if (/Ant\.|Gl[oó]ria Patri|repetitur/.test(lt) && ant0) { trDiv.appendChild(el('span', {class: 'r', text: 'Ant. '})); trDiv.appendChild(document.createTextNode(antE)); }
        var ts0 = trDiv.querySelector('.tr-src'); if (ts0) trDiv.appendChild(ts0);   // the source stays last
      }
      // the priest at a sung or solemn Mass reads the propers at the altar while the choir sings them (Joseph, 3 Dec 2026,
      // 23:1x: "the priest at a solemn mass doesn't need the chanted propers"; Modus II.1: "In a clear and audible voice he
      // begins the Introit"): the text, without the notes; Study shows the chant
      if ((propView() ? propRead() : (state.ordo === 'low' || (pewsView() && isSung()) || (priestView() && isSung()))) && !state.edit) {   // on the propers page (index.html?p): as its Read or Chant switch says   // at Low Mass the priest reads the proper: the text only, without the notes (and in the pews, the choir's propers as text)
        chantBox.innerHTML = ''; chantBox.className = 'said'; mode.textContent = '';
        var tx = gabcText(seasonalGabc(shown(), part)).replace(/^(\S)(\S*)/, function (a, f, r) { return f + r.toLowerCase(); })
          .replace(/Ant\.\s*([A-ZÁÉÍÓÚÆŒ]+)\s*$/, function (a, w) { return 'Ant. ' + w.charAt(0) + w.slice(1).toLowerCase(); });
        var antw = tx.split('℣.')[0].trim().split(/\s+/).slice(0, 3).join(' ').replace(/[,.;:]$/, '');
        tx = tx.replace(/Ant\.\s*[^℣]*$/, 'Ant. ' + antw + '…');          // (the repeat by its first words, however long the intonation in the book)
        var lp = el('p', {class: 'la', lang: 'la'});
        // the book's own directions in the chant (sine Gloria Patri, repetitur…) stay red, as rubrics
        tx.split(/(℣\.|℟\.|Ant\.|sine Gl[oó]ria Patri,?\s*sed repetitur:?|sine Gl[oó]ria Patri\.?|(?:et )?repetitur:?|Ps\.)/).forEach(function (x) {
          if (!x) return;
          if (/^(℣\.|℟\.|Ant\.|Ps\.)$/.test(x)) lp.appendChild(el('span', {class: 'o-mark', text: x + ' '}));
          else if (/^(sine|(et )?repetitur)/.test(x)) lp.appendChild(el('span', {class: 'said-rub', text: x + ' '}));
          else lp.appendChild(document.createTextNode(x.replace(/^\s+/, '')));
        });
        chantBox.appendChild(lp);
        return;
      }
      renderInto(chantBox, shown(), h, part);
      var timer;
      editor.addEventListener('input', function () {
        state.edited[part + index] = editor.value;
        clearTimeout(timer);
        timer = setTimeout(function () { renderInto(chantBox, shown(), h, part); }, 400);
      });
    }).catch(function (e) { showError(chantBox, e); });
    return slot;
  }

  // ---------------------------------------------------------------- calendar
  function easter(y) { // Anonymous Gregorian algorithm
    var a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25),
        g = Math.floor((b - f + 1) / 3), h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4,
        l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451),
        month = Math.floor((h + l - 7 * m + 114) / 31), day = ((h + l - 7 * m + 114) % 31) + 1;
    return new Date(y, month - 1, day);
  }
  var DAY = 864e5;
  function addDays(d, n) { var r = new Date(d); r.setDate(r.getDate() + n); return r; }
  function diffDays(a, b) { return Math.round((Date.UTC(a.getFullYear(), a.getMonth(), a.getDate()) - Date.UTC(b.getFullYear(), b.getMonth(), b.getDate())) / DAY); }
  var WD = ['', 'm', 't', 'w', 'h', 'f', 's'];

  // the Missal ranking engine (js/mrank.js): the Mass of a date by the Dominican rite before 1955
  var MR = null;
  // the calendar: 1939 (the Missal of 1939 and its Kalendarium, js/mrank.js) or 1960 (the Order's calendar after the code
  // of rubrics of 1960, with the Ordo of the year where we have it, js/mrank60.js; Joseph, 29 Nov. 2026); remembered on the
  // device, carried in the link (cal=1939 when not the default, prov=, dioc=, pr=)
  var CAL = (function () {
    var c = {mode: '', prov: '', dioc: '', conv: '', pract: {}};
    try { c.conv = localStorage.getItem('convent') || ''; } catch (e) {}
    // the 1960 calendar is the default (Joseph, 29 Nov. 2026: "Make the site default to the 1960 calendar now")
    c.mode = '1960';
    try { c.mode = localStorage.getItem('calendar') === '1939' ? '' : '1960'; c.prov = localStorage.getItem('province') || ''; if (c.prov === 'SFAS') c.prov = 'US-SN'; c.dioc = localStorage.getItem('diocese') || ''; c.pract = JSON.parse(localStorage.getItem('practice') || '{}') || {}; } catch (e) {}
    return c;
  })();
  function cal60() { return CAL.mode === '1960' && !!window.OPMissalRank60 && !!window.KAL60; }
  var MR60 = null;
  function mr() {
    if (cal60()) return MR60 || (MR60 = window.OPMissalRank60(window.KAL60, D.masses, {province: /^\d+$/.test(CAL.prov) ? +CAL.prov : CAL.prov, diocese: /^US-/.test(CAL.prov) ? CAL.dioc : '', convent: /^US-/.test(CAL.prov) && CAL.dioc ? CAL.conv : '', practice: CAL.pract}));
    return MR || (MR = window.OPMissalRank(window.KAL39 || {}, D.masses, places39()));
  }
  // 1939: the diocese and house chosen in Options (their days from the Ordo, data/kalendar60.js); js/mrank.js keeps what the
  // Missal's Kalendarium (p. 14) orders: the Dedication of the cathedral and the principal patrons; the house's Title as a Mass
  function places39() {
    var P = /^US-/.test(CAL.prov) && window.KAL60 && KAL60.usprov ? KAL60.usprov[CAL.prov.slice(3)] : null;
    if (!P || !CAL.dioc) return {};
    return {places: (P.dioceses[CAL.dioc] || []).concat(P.ubique || []), convent: CAL.conv || ''};
  }
  // the names of the provinces and dioceses of the Ordo, in English
  var PROV_EN = {1: 'Spain', 2: 'Toulouse', 3: 'France', 4: 'St Dominic (Italy)', 5: 'Rome, St Catherine', 6: 'St Thomas Aquinas (Italy)',
    8: 'Teutonia', 9: 'England', 10: 'Poland', 13: 'Croatia', 15: 'Portugal', 18: 'Ireland', 20: 'St John the Baptist (Peru)',
    24: 'Our Lady of the Rosary', 34: 'Southern Germany and Austria', 86: 'Denmark (Vicariate)', 87: 'Jerusalem (Patriarchate)'};
  var DIOC_EN = [[/CANADA \(UBIQUE/, 'Canada (feasts of the whole country)'], [/MEXICANA \(UBIQUE/, 'Mexico (feasts of the whole country)'],
    [/HELVETICA \(UBIQUE/, 'Switzerland (feasts of the whole country)'], [/ANCHORAG/, 'Anchorage–Juneau'], [/CAMPENI|LAS VEGAS/, 'Las Vegas'], [/PORTLAND/, 'Portland in Oregon'], [/ROM/, 'Rome'],
    [/MEXICAL/, 'Mexicali'], [/TORONT/, 'Toronto'], [/ANGELORUM/, 'Los Angeles'], [/SANCTI FRANCISCI/, 'San Francisco'], [/QUERCOPOL/, 'Oakland'],
    [/LAUSANN/, 'Lausanne, Geneva and Fribourg'], [/SACRAMENT/, 'Sacramento'], [/TUCSON/, 'Tucson'], [/AURELI/, 'New Orleans'], [/BALTIMOR/, 'Baltimore'],
    [/SEATTIL/, 'Seattle'], [/LACUS SALSI/, 'Salt Lake City'], [/FAIRBANKS/, 'Fairbanks'], [/CINCINNAT/, 'Cincinnati'], [/BUFFAL/, 'Buffalo'],
    [/RICHMOND/, 'Richmond'], [/INDIANAPOL/, 'Indianapolis'], [/SANCTI LUDOVICI/, 'St Louis'], [/DETROIT/, 'Detroit'], [/HARTFORT/, 'Hartford'],
    [/LUDOVICOPOL/, 'Louisville'], [/VASHINGTON|WASHINGTON/, 'Washington'], [/COLUMBENS/, 'Columbus'], [/PROVIDENT/, 'Providence'],
    [/YOUNGSTON/, 'Youngstown'], [/DENVER/, 'Denver'], [/SANCTÆ FIDEI|SANCTAE FIDEI/, 'Santa Fe'], [/GALVESTON/, 'Galveston–Houston'], [/MIAMI/, 'Miami'],
    [/SANCTI ANTONII/, 'San Antonio'], [/AUSTIN/, 'Austin'], [/DALLAS/, 'Dallas'], [/RUBRIBACUL/, 'Baton Rouge'], [/EBORAC/, 'New York'],
    [/CHICAG/, 'Chicago'], [/JEFFERSON/, 'Jefferson City'], [/LAFAYETT/, 'Lafayette in Indiana'], [/MADISON/, 'Madison'], [/RALEIGH/, 'Raleigh'],
    [/PAULOPOL|MINNEAPOL/, 'St Paul and Minneapolis'], [/MEMPHIT/, 'Memphis']];
  function diocName(k) {
    var n = DIOC_EN.filter(function (x) { return x[0].test(k); })[0];
    return n ? n[1] + (/ARCHI/.test(k) ? ' (Archdiocese)' : '') : k.replace(/^(ARCHI)?DI(Œ|OE|O)CESI\.?\s*/i, '');
  }
  function saveCal() {
    try { localStorage.setItem('calendar', CAL.mode || '1939'); localStorage.setItem('province', CAL.prov); localStorage.setItem('diocese', CAL.dioc); localStorage.setItem('convent', CAL.conv || ''); localStorage.setItem('practice', JSON.stringify(CAL.pract)); } catch (e) {}
    MR60 = null; MR = null;
  }
  function practStr() { return Object.keys(CAL.pract).filter(function (k) { return CAL.pract[k]; }).map(function (k) { return k + ':' + CAL.pract[k]; }).join(','); }
  // the Temporale key for a date (the Mass of the day, or of the preceding Sunday on a free feria)
  function temporaleKey(d) { return mr().temporaleKey(d); }

  function iso(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function fromIso(v) { var p = v.split('-').map(Number); return new Date(p[0], p[1] - 1, p[2]); }

  // the Masses of a date, the one said first (the conventual Mass in choir), with the others the Rubrics allow
  function massesOf(d) {
    var r = mr().day(d), alts = r.masses.filter(function (m) { return m.key && D.masses[m.key]; });
    // the Masses at midnight and at dawn belong to 25 December only, not to the days within the octave
    if (!(d.getMonth() === 11 && d.getDate() === 25)) alts = alts.filter(function (m) { return !/^Dec25_[12]$/.test(m.key); });
    var win = alts.length ? alts[0].key : (temporaleKey(d).filter(function (k) { return D.masses[k]; })[0] || null);
    // the Mass of the day itself is not on this site yet: say so, rather than show another Mass in its place
    var first = r.masses[0], lack = !!(first && (!first.key || !D.masses[first.key]));
    if (lack) win = null;
    return {win: win, lack: lack ? first : null, alts: alts, missing: r.masses.filter(function (m) { return !m.key || !D.masses[m.key]; }), day: r,
      temp: temporaleKey(d).filter(function (k) { return D.masses[k]; }), feasts: [], beati: []};
  }
  function dayRankLabel(r) {
    if (r.calendar === 1960) {
      var o6 = r.office, t6 = r.temporal, c6 = o6.cls ? o6.cls + ' class' : '';
      if (o6.kind === 'bvmSat') return 'Saturday of Our Lady, IV class';
      if (o6.kind === 'temporal') return (t6.kind === 'sunday' ? 'Sunday' : t6.kind === 'octave' ? 'Within the octave' : t6.kind === 'vigil' ? 'Vigil' : t6.kind === 'feast' ? 'Feast' : 'Feria') + (c6 ? ', ' + c6 : '');
      return (o6.kind === 'vigil' ? 'Vigil, ' : '') + c6 + (o6.patron ? ' (' + o6.patron.toLowerCase() + ')' : '');
    }
    var o = r.office, rk = o.rank ? mr().rankShort(o.rank) : '';
    if (o.kind === 'bvmSat') return 'Saturday of Our Lady';
    if (o.kind === 'octave') return 'Within the octave';
    if (o.kind === 'octday') return 'Octave day';
    if (o.kind === 'temporal') {
      var t = r.temporal;
      // "ejus Officium transferatur in diem 30 Decembris" (Missal, Dominica infra Oct. Nativitatis)
      if (o.key === 'Nat1' && t.kind !== 'sunday') return 'Sunday within the octave (transferred to 30 Dec.)';
      if (t.kind === 'sunday') return t.pv >= 96 ? 'Sunday of the I class' : (t.pv >= 88 ? 'Sunday of the II class' : 'Sunday');
      if (t.kind === 'vigil') return 'Vigil';
      if (t.pv >= 100) return 'Totum Duplex, I class';
      if (t.pv >= 99) return 'Privileged feria';
      if (t.pv >= 98) return 'Within the octave, I class';
      if (t.pv >= 97) return 'Within the octave';
      return t.pv >= 21 ? 'Major feria' : 'Feria';
    }
    return rk + (o.patron ? ' (' + o.patron.toLowerCase() + ')' : '');
  }

  function onDate(d, keepMass) {
    state.date = d;
    $('#date').value = iso(d);
    var r = massesOf(d), box = $('#dateResults');
    box.innerHTML = '';
    var mk = function (k, label, vpa) {
      // (the Wednesday votive Mass of St Thomas is his Mass of 7 March in its votive form: js/mrank.js votivePA)
      return el('button', {type: 'button', 'data-k': k, class: 'alt' + (k === r.win ? ' win' : ''), onclick: function () { if (vpa) openVotivePA(k); else showMass(k); markChips(k); }},
        [el('small', {text: label}), titlesOf(k, d).la]);   // (the date's own title: C79s in Advent is "Rorate")
    };
    var R = r.day, head = dayRankLabel(R);
    if (R.office.transferredFrom) head += ' (transferred from ' + R.office.transferredFrom.slice(8) + '.' + R.office.transferredFrom.slice(5, 7) + ')';
    if (r.alts.length > 1 || r.missing.length) {
      r.alts.forEach(function (m, i) { box.appendChild(mk(m.key, m.label || (i || r.lack ? 'or' : head), m.votivePA)); });
      r.missing.forEach(function (m) {
        box.appendChild(el('span', {class: 'alt missing', title: 'This Mass is in the Missal but not yet on this site'},
          [el('small', {text: (lackLabel(m.label) || 'Propers') + ' — not available yet'}), m.title || (m.key || '')]));
      });
    }
    fillVotive(d);
    if (!keepMass && r.lack) showLacking(r.lack, head);
    else if (!keepMass && r.win) showMass(r.win);
    else { drawRing(); drawPills(); writeHash(); }
  }
  // the votive Masses that may be said on the day (Joseph, 2 Dec. 2026: "on days where you can do a votive mass, give the
  // votive masses as a selection"): 1960, a IV class day (R. 351-352); the Masses of the Missal's Missae votivae
  function fillVotive(d) {
    var f = $('#votField'), s = $('#selVot'); if (!f || !s) return;
    var ok = false; try { ok = cal60() ? !!(mr().day(d).votive || {}).fourth && mr().day(d).votive.fourth.ok : votive39(d); } catch (e) { ok = false; }
    f.hidden = !ok; if (!ok) return;
    if (!s.options.length) {
      s.appendChild(el('option', {value: '', text: 'None (the Mass of the day)'}));
      var sec = D.sections.filter(function (x) { return x.id === 'votivae'; })[0] || {items: []};
      sec.items.filter(function (k) { return D.masses[k] && !isRequiem(k); }).forEach(function (k) {
        s.appendChild(el('option', {value: k, text: clean(D.masses[k].title).replace(/^\d+ [A-Za-z.]+ — /, '') + (D.masses[k].en ? ' — ' + clean(D.masses[k].en) : '')}));
      });
      // the feasts the Missal gives a votive form of ("In Missis votivis", masses.js "vot"), and the Guardian Angels (p. 62*:
      // "ut supra in festo proprio ... cum iis, quae notantur in fine ejusdem Missae"), opened in that form (C3, 2 Dec.)
      ['S1002'].concat(Object.keys(D.masses).filter(function (k) { return D.masses[k].vot; })).forEach(function (k) {
        if (D.masses[k]) s.appendChild(el('option', {value: 'vot:' + k, text: clean(D.masses[k].title).replace(/^\d+ [A-Za-z.]+ — /, '') + ' (votive form)'}));
      });
      s.addEventListener('change', function () { if (/^vot:/.test(s.value)) openVotivePA(s.value.slice(4)); else if (s.value) showMass(s.value); else onDate(state.date); });
    }
    var sv = state.vot === '1' ? 'vot:' + state.key : state.key;
    s.value = D.masses[state.key] && s.querySelector('option[value="' + sv + '"]') ? sv : (s.querySelector('option[value="' + state.key + '"]') ? state.key : '');
  }
  // 1939, Rubr. gen. V.2 (M39 p. 25): private votive Masses "prohibentur in omnibus Officiis Totis Duplicibus, et Duplicibus, in
  // Dominicis ..., per Octavas privilegiatas, in Feriis Quatuor Temporum, in Feriis Adventus a die 17 ad 23 Decembris ..., in
  // Feriis Quadragesimae a die Cinerum ... ad Feriam IV Majoris Hebdomadae ..., diebus Rogationum, in Vigiliis, et in diebus
  // octavis ...; proinde legi tantum possunt, ex rationabili tamen causa, in Festis Semiduplicibus, Simplicibus, diebus infra
  // Octavas non privilegiatas, Feria VI post Octavam Ascensionis, Festis trium Lectionum et Feriis superius non exceptis"
  // (now computed by js/mrank.js, votiveRules39: it also bars resumed Sundays ("licet resumptis"), the octaves of the Ascension
  // and the Sacred Heart (privileged, V.3), vigils and octave days merely commemorated, and allows the Friday after the octave of
  // the Ascension, as V.2 says; the older reckoning below is kept for an engine without it)
  function votive39(d) {
    var r0 = mr().day(d); if (r0.votive && r0.votive.privata) return r0.votive.privata.ok;
    var r = r0, o = r.office, t = r.temporal || {}, md = (d.getMonth() + 1) * 100 + d.getDate(), f = diffDays(d, easter(d.getFullYear()));
    if (d.getDay() === 0) return false;
    if (/Duplex/.test(o.rank || '') && !/Semiduplex/.test(o.rank || '')) return false;
    if (o.kind === 'vigil' || o.kind === 'octday') return false;
    if (o.kind === 'octave' && (f >= 0 && f <= 7 || f >= 49 && f <= 56 || f >= 60 && f <= 67 || md >= 1225 || md <= 113)) return false;   // privileged octaves
    var keys = (t.keys || [t.key]).join(' ');
    if (/Adv3[wfs]|Quad1[wfs]|Pent0[wfs]|EmbWedSept|EmbFriSept|EmbSatSept/.test(keys)) return false;   // Ember days
    if (md >= 1217 && md <= 1223) return false;
    if (f >= -46 && f <= -4) return false;                                                       // Ash Wednesday to Holy Wednesday
    if (f >= -3 && f <= 7 || f >= 49 && f <= 56) return false;                                   // the Triduum; the octaves of Easter and Pentecost
    if (md >= 1224 || md <= 101 || md >= 105 && md <= 113) return false;                         // Christmas and Epiphany, with their vigils and octaves
    if (o.kind === 'temporal' && /^(Jan5a|Dec24|AscVig|Pasc6s|Asc|Pasc6|CorpusChristi|SCJ|ChristusRex|Nat2|Jan1|Epi|Dedicatio)$/.test(t.key)) return false;   // feasts and vigils of the Time
    if (f >= 36 && f <= 38) return false;                                                        // the Rogation days
    if (r.masses.some(function (m) { return /^(Litaniis|Dec24)$/.test(m.key); })) return false;
    return true;
  }
  // a day whose Mass is in the Missal but whose propers are not on this site yet
  function lackLabel(s) { return (s || '').replace(/\s*\((M39 p\.|as the Ordo)[^)]*\)/g, ''); }
  var LACK_EN = {};   // (its English name, by key; the last two, EpiDom1 and PentDom1, were added on 22 Dec. 2026: tools/cal60/m65_masses.py)
  function showLacking(m, head) {
    state.key = ''; state.parts = null;
    var main = $('#mass'), mhead = $('#mhead') || main;
    if (BOOKP || !main) return;
    main.innerHTML = ''; if (mhead !== main) mhead.innerHTML = '';
    if ($('#massbar')) $('#massbar').hidden = true;
    if ($('#selMass')) $('#selMass').value = '';
    if ($('#pills')) $('#pills').innerHTML = '';
    var t = clean(m.title || m.key || '').replace(/^\d+ [A-Za-z.]+ — /, '');
    main.appendChild(el('header', {class: 'mass-head'}, [el('h1', {text: t}), el('p', {class: 'en', text: LACK_EN[m.key] || head || ''})]));
    main.appendChild(el('div', {class: 'hw-card lack-card'}, [
      el('p', {}, [el('strong', {text: 'Propers not available yet.'})]),
      el('p', {text: 'This Mass is in the Missal, but its texts and chant are not on this site yet' + (m.label ? ' (' + lackLabel(m.label) + ')' : '') + '.'})]));
    var d = state.date || new Date(), set = function (id, x) { var e = document.getElementById(id); if (e) e.textContent = x; };
    set('dayDate', WEEKDAYS[d.getDay()].slice(0, 3) + ' ' + d.getDate() + ' ' + MONTHS[d.getMonth()].slice(0, 3) + ' ' + d.getFullYear() + (diffDays(d, new Date()) === 0 ? ' · Today' : ''));
    set('dayTitle', t); set('daySub', LACK_EN[m.key] || '');
    if (state.cal) state.cal.set(d);
    drawDayAlts(massesOf(d));
    try { history.replaceState(null, '', '#' + [(m.key || 'day'), 'd=' + iso(d)].concat(calBits()).join('&')); } catch (e) {}
    document.title = t + ' — Propria Missae O.P.';
  }
  function markChips(k) {
    Array.prototype.forEach.call(document.querySelectorAll('#dateResults .alt'), function (b) { b.classList.toggle('win', b.getAttribute('data-k') === k); });
  }
  function shiftDay(n) { onDate(addDays(state.date || new Date(), n)); }
  // ‹ and ›, the most used buttons of the site (the visitors' figures, 24 Dec 2026): the new date stands at once, the Mass of it is
  // drawn a moment after, and several presses in a row are one drawing, not one each
  var stepN = 0, stepT = 0;
  function dayWords(d) { return WEEKDAYS[d.getDay()].slice(0, 3) + ' ' + d.getDate() + ' ' + MONTHS[d.getMonth()].slice(0, 3) + ' ' + d.getFullYear() + (diffDays(d, new Date()) === 0 ? ' · Today' : ''); }
  function stepDay(n) {
    stepN += n; var e = document.getElementById('dayDate'); if (e) e.textContent = dayWords(addDays(state.date || new Date(), stepN));
    if (stepT) return;
    stepT = 1; requestAnimationFrame(function () { setTimeout(function () { var k = stepN; stepN = 0; stepT = 0; if (k) shiftDay(k); else drawRing(); }, 0); });
  }

  function fillOrdinarySelects() {
    var nums = [];
    D.kyriale.forEach(function (id) { var m = /^(Kyrie|Gloria|Sanctus|Agnus)\s+([IVX]+)\b/.exec(D.chants[id].i); if (m && nums.indexOf(m[2]) < 0) nums.push(m[2]); });
    var so = $('#selOrd'); so.appendChild(el('option', {value: '', text: 'Automatic (by the rank of the day)'})); so.appendChild(el('option', {value: 'none', text: 'None'}));
    nums.forEach(function (n) { so.appendChild(el('option', {value: n, text: 'Missa ' + n})); });
    var sc = $('#selCredo'); sc.appendChild(el('option', {value: '', text: 'Automatic (Credo I when it is said)'})); sc.appendChild(el('option', {value: 'none', text: 'None'}));
    D.kyriale.forEach(function (id) { var m = /^Credo\s+([IVX]+)$/.exec(D.chants[id].i); if (m) sc.appendChild(el('option', {value: m[1], text: 'Credo ' + m[1]})); });
    // "Mix parts": each part of the Ordinary from any Mass of the Kyriale (Graduale O.P. 1928, p. 160*), not on ferias
    var f0 = so.closest ? so.closest('.field') : null;
    if (f0 && !document.getElementById('kypField')) {
      var box = el('div', {class: 'field', id: 'kypField'}, [el('label', {text: 'Mix parts (p. 160*)'})]), row = el('div', {class: 'kyp-row'});
      KYP_PARTS.forEach(function (k) {
        var sel = el('select', {id: 'kyp-' + k, 'aria-label': KYP_KIND[k]});
        sel.appendChild(el('option', {value: '', text: KYP_KIND[k] + ': as the Mass'}));
        var have = [];
        D.kyriale.forEach(function (id) { var m = /^(Kyrie|Gloria|Sanctus|Agnus)\s+([IVX]+)\b/.exec(D.chants[id].i); if (m && m[1] === KYP_KIND[k] && have.indexOf(m[2]) < 0) { have.push(m[2]); sel.appendChild(el('option', {value: m[2], text: KYP_KIND[k] + ' ' + m[2]})); } });
        sel.addEventListener('change', function () { state.kyp = state.kyp || {}; if (sel.value) state.kyp[k] = sel.value; else delete state.kyp[k]; drawMass(); writeHash(); });
        row.appendChild(sel);
      });
      box.appendChild(row);
      box.appendChild(el('p', {class: 'o-hint', id: 'kypNote', text: ''}));
      f0.parentNode.insertBefore(box, f0.nextSibling);
    }
  }
  // the "Mix parts" selects follow the state; on a feria they are switched off ("Feriis tamen exceptis", p. 160*)
  function syncKyp() {
    if (!document.getElementById('kypField') || !state.key) return;
    var ferial = false; try { ferial = kypFerial(state.ord || autoKyriale(state.key, state.date)); } catch (e) {}
    KYP_PARTS.forEach(function (k) { var sel = document.getElementById('kyp-' + k); if (!sel) return; sel.value = (state.kyp || {})[k] || ''; sel.disabled = ferial; });
    var nt = document.getElementById('kypNote'); if (nt) nt.textContent = ferial ? 'Not on a feria: "Feriis tamen exceptis" (Graduale O.P. 1928, p. 160*).' : '';
  }

  // exposed for testing and for the browser console (tools/check/prayers44.py): the 2nd/3rd prayers of the Mass shown
  window.OPTest = {
    key: function () { return state.key; },
    prescribed: function () { return D.masses[state.key] ? prescribed(D.masses[state.key]) : null; },
    names: function () { return (D.masses[state.key] ? prescribed(D.masses[state.key]) : []).map(function (x) { return x === 'lib' ? 'ad lib.' : setName(x) || x; }); },
    // Gloria/Credo, Preface, colour and Kyriale of the Mass shown (Ordo 1944 sections I-M)
    mass: function () { if (!D.masses[state.key]) return null; var k = state.key, d = state.date, R = rubricsOf(k, d), p = prefaceOf(k, d), w = p === 'B. Maria Virgine' ? bvmWord(k, d) : null;
      return {gloria: !!R.gloria, credo: !!R.credo, preface: p + (w ? ' (' + w[1] + ')' : ''), color: massColor(k, d), kyriale: R.requiem ? 'Requiem' : autoKyriale(k, d) + (paschalKyrie(k, d) ? '+K.IV' : ''),
        masses: mr().day(d).masses.map(function (x) { return x.key; })}; },
    day: function () { var r = mr().day(state.date); return {office: r.office.key, rank: r.office.rank, kind: r.office.kind, win: r.win,
      commems: r.commems.map(function (c) { return (c.privateOnly ? '(priv) ' : '') + (c.title || c.key || c.kind); })}; }
  };
  // ---------------------------------------------------------------- the two PDFs
  // the words of a chant, from its GABC
  function gabcText(body) {
    return body
      .replace(/<sp>V\/<\/sp>\.?/g, '℣.').replace(/<sp>R\/<\/sp>\.?/g, '℟.').replace(/<sp>\*<\/sp>/g, '')
      // the GABC special characters for the ligatures: <sp>'ae</sp> = ǽ, <sp>ae</sp> = æ, <sp>'oe</sp> = œ́, <sp>oe</sp> = œ
      // (the said text showed "s'aecula": rubric_audit.md IX.1)
      .replace(/<sp>'(ae|æ)<\/sp>/g, 'ǽ').replace(/<sp>(ae|æ)<\/sp>/g, 'æ').replace(/<sp>'(oe|œ)<\/sp>/g, 'œ́').replace(/<sp>(oe|œ)<\/sp>/g, 'œ')
      .replace(/\([^)]*\)/g, '')
      .replace(/\[[^\]]*\]/g, '')
      .replace(/<\/?[a-z]+>/gi, '')
      .replace(/[{}*†_^|]/g, '')
      .replace(/\s+/g, ' ')
      .replace(/\s+([,.;:!?])/g, '$1')
      .replace(/Gl[oó]ri\s*-?\s*a\.?\s*E\s*u\s*o\s*u\s*a\s*e\.?/g, 'Gloria Patri.')
      .replace(/\s*E\s*u\s*o\s*u\s*a\s*e\.?\s*$/g, '')
      .trim();
  }
  function paschal() { return currentSeason() === 'pasch' || /^(Pasc|Asc|AscVig|Litaniis|Pent0)/.test(state.key || '') || (state.key && D.masses[state.key] && /Tempore Paschali/.test(D.masses[state.key].title || '')); }
  // where the English of a chant comes from, shown after it
  var TR_SRC = {douay: 'Douay-Rheims', dra: 'Douay-Rheims, adapted to the chant', own: 'AI translation'};
  function trSrc(t) { var k = t.s || 'own'; return el('span', {class: 'tr-src' + (k === 'own' ? ' tr-ai' : ''), text: TR_SRC[k] || TR_SRC.own}); }
  function trimTPText(t) {
    if (paschal()) return t.replace(/\(P\.T\.\s*([^)]*)\)/g, '$1');
    return t.replace(/\s*\(P\.T\.[^)]*\)/g, '').replace(/\s*T\.\s?P\.\s*Alleluia,?\s*alleluia!?/g, '').replace(/,\s*alleluia[!.]?\s*(?=(℣\.|Glory be|$))/gi, '. ').replace(/\.\s*\./g, '.').trim();
  }
  function chantLatin(id) {
    return loadGabc(id).then(function (t) {
      var b = splitGabc(t).body;
      b = seasonalGabc(b, (D.chants[id] || {}).p);
      return gabcText(b);
    }, function () { return ''; });
  }
  var PART_EN_FULL = {in: 'Office', gr: 'Responsory', al: 'Alleluia', tr: 'Tract', se: 'Sequence', of: 'Offertory', co: 'Communion', an: 'Vespers antiphon', pr: 'Before Mass', ad: 'Adoration of the Cross'};
  var READ_EN = {Lesson: 'Lesson', Epistle: 'Epistle', Gospel: 'Gospel'};
  function buildCongregation() {
    var m = D.masses[state.key], box = $('#cong'), d = state.date || new Date(), jobs = [];
    box.innerHTML = ''; seasonOrations();
    var col = massColor(state.key);
    var rr = massesOf(d), cls = rr.alts.some(function (x) { return x.key === state.key; }) && (state.key === rr.day.office.key || rr.day.office.kind === 'temporal') ? dayRankLabel(rr.day) : '';
    var title = clean(m.title).replace(/^\d+ [A-Za-z.]+ — /, '');
    var en = m.name_en || (isTemporal(state.key) ? clean(m.en || '') : '');
    box.appendChild(el('header', {class: 'c-head'}, [
      el('div', {class: 'c-cross', text: '✠'}),
      el('div', {class: 'c-kicker', text: 'Missa juxta ritum Sacri Ordinis Praedicatorum'}),
      el('h1', {text: title}),
      en && en !== title ? el('div', {class: 'c-en', text: en}) : null,
      el('div', {class: 'c-date', text: WEEKDAYS[d.getDay()] + ', ' + d.getDate() + ' ' + MONTHS[d.getMonth()] + ' ' + d.getFullYear() +
        (cls ? ' · ' + cls : '') + ' · ' + COLOR_LA[col]})
    ]));
    var sec = function (labLa, labEn, ref, isReading) {
      var la = el('div', {class: 'c-la', lang: 'la'}), enb = el('div', {class: 'c-en-text', lang: 'en'});
      box.appendChild(el('section', {class: 'c-sec' + (isReading ? ' c-read' : '')}, [
        el('h2', null, [el('span', {class: 'c-lab', text: labLa}), el('span', {class: 'c-lab-en', text: labEn}), ref ? el('span', {class: 'c-ref', text: ref}) : null]),
        el('div', {class: 'c-cols'}, [la, enb])
      ]));
      return {la: la, en: enb};
    };
    var chantSec = function (p, c) {
      var tr = D.trans[c.id] || D.trans[String(c.id)];
      var o = sec(PART_NAME[p], PART_EN_FULL[p], tr && tr.r ? tr.r : '');
      if (tr) { o.en.textContent = trimTPText(tr.t); o.en.appendChild(trSrc(tr)); }
      else o.en.appendChild(el('span', {class: 'c-missing', text: '(No English translation of this chant is available yet.)'}));
      jobs.push(chantLatin(c.id).then(function (t) { o.la.textContent = t; }));
    };
    var readSec = function (r) {
      var o = sec(READ_LA[r.type], READ_EN[r.type], r.ref, true);
      if (r.la) { o.la.textContent = rubPlain(r.la); o.en.textContent = rubPlain(r.en || ''); return; }   // as printed in the Missale O.P. (1933)
      jobs.push(readingText('la', r.ref).then(function (t) { o.la.textContent = t; }, function () {}));
      jobs.push(readingText('en', r.ref).then(function (t) { o.en.textContent = t; }, function () {}));
    };
    var R = rubricsOf(state.key, state.date), O = ordinaryIds(), OT = window.ORDINARY || {};
    box.appendChild(el('p', {class: 'c-rubric', text: rubricLine(R)}));
    var ordSec = function (t) { if (!t) return; var o = sec(t.la_name, t.en_name, ''); o.la.textContent = t.la; o.en.textContent = t.tr || t.en; };
    if (O.as) ordSec(O.as === D.front[1] ? OT.vidi : OT.as);
    massSequence(m, state.parts).forEach(function (it) {
      if (it.t === 'ord') {
        if (!O[it.k]) return;
        if (it.k === 'ag') ordSec(R.requiem ? OT.agReq : OT.ag);
        else if (it.k === 'it') {
          var nm = (D.chants[O.it] || {}).i || '';
          ordSec(/Requiescant/.test(nm) ? OT.req : /Benedicamus/.test(nm) ? OT.ben : (easterOctave(d) || state.key === 'Quad6s') ? OT.itePasch : OT.ite);
        } else ordSec(OT[it.k]);
        return;
      }
      if (it.t === 'chant') { if (it.c.id) chantSec(it.p, it.c); }
      else if (it.t === 'read') readSec(it.r);
      else if (it.t === 'pref') {
        var pn = prefaceOf(state.key, state.date);
        if (pn) { var P = prefaceText(pn, state.key, state.date), o = sec('Praefatio', P.en, ''); o.la.textContent = P.la; o.en.textContent = P.tr; }
      }
    });
    box.appendChild(el('footer', {class: 'c-foot', text: 'Chants: Graduale O.P. (1950). Readings: Vulgate and Douay-Rheims. English of the chants: Douay-Rheims where the chant is the text of Scripture, otherwise an AI translation (marked).'}));
    return Promise.all(jobs);
  }
  function printAs(mode) {
    var go = function () {
      document.body.setAttribute('data-print', mode);
      var old = document.title;
      document.title = clean(D.masses[state.key].title).replace(/^\d+ [A-Za-z.]+ — /, '') + (mode === 'choir' ? ' — Choir' : ' — Congregation');
      setTimeout(function () { window.print(); document.title = old; }, 150);
    };
    var go0 = go; go = function () { flushLazy().then(go0, go0); };
    if (mode === 'congregation') buildCongregation().then(go, go); else go();
  }
  window.addEventListener('afterprint', function () { document.body.removeAttribute('data-print'); });

  if ('serviceWorker' in navigator && location.protocol !== 'file:') {
    window.addEventListener('load', function () { navigator.serviceWorker.register('sw.js').catch(function () {}); });
  }
  // the Order of Mass section k as the Mass page shows it today (mode, conditions, Requiem, proper Canon, sung lines), unrendered
  function ordoLinesOf(k, it) { var x = {}; Object.keys(it || {}).forEach(function (n) { x[n] = it[n]; }); x.linesOnly = true; return drawOrdo(k, rubricsOf(state.key, state.date), x); }
  window.ProprOP = {seqEn: seqEn, hwConv: hwConv, D: D, ordoLinesOf: ordoLinesOf, commRep: commRep, lastGospel39: lastGospel39, lastGospelOf39: lastGospelOf39, rubPlain: rubPlain, moreText: moreText, aspergesGabc: aspergesGabc, tonePrayer: tonePrayer, toneReading: toneReading, dismissGabc: dismissGabc, solemnDay: solemnDay, flectamusDay: flectamusDay, PART_NAME: PART_NAME, clean: clean, prefaceText: prefaceText, prefaceChant: prefaceChant, seasonalReadings: seasonalReadings, chantLatin: chantLatin, trimTPText: trimTPText, paschal: function () { return paschal(); }, stripTP: stripTP, seasonalGabc: seasonalGabc, prefaceChant: prefaceChant, findKyriale: findKyriale, iso: iso, diffDays: diffDays, addDays: addDays, exsurgeGabc: exsurgeGabc, prefaceOf: prefaceOf, autoKyriale: autoKyriale, isMarian: isMarian, paschalKyrie: paschalKyrie, ordinaryIds: ordinaryIds, rubricsOf: rubricsOf, massSequence: massSequence, buildCongregation: buildCongregation, printAs: printAs, gabcText: gabcText, renderInto: renderInto, loadGabc: loadGabc, splitGabc: splitGabc, temporaleKey: temporaleKey, showMass: showMass, massesOf: massesOf, massColor: massColor, massParts: massParts, readingText: readingText, m33Readings: m33Readings, fullIntroit: fullIntroit, state: function () { return state; }, easter: easter, titleText: titleText, feastClass: feastClass, temporalClass: temporalClass, isTemporal: isTemporal, cal60: function () { return cal60(); }, redraw: function () { drawMass(); }, setFriars: function (on) { if ((state.fr === '1') === !!on) return; state.fr = on ? '1' : ''; drawMass(); writeHash(); }};

  // the day as the head of the Mass page shows it, for the Today page (js/today.js): the Mass of the day, its titles, colour and rank
  window.ProprOP.setReadEn = setReadEn;
  window.ProprOP.flushLazy = flushLazy;
  window.ProprOP.ensureData = ensureData; window.ProprOP.needFor = needFor;
  window.ProprOP.readEn = readEn;
  // the booklets sing the readings in English too when the setting is on (Joseph, 3 Dec 2026: "The English readings option
  // should be under chants and apply to the booklets as well"): the scripts loaded first, then the tone with no redraw
  window.ProprOP.enLoad = enLoad; window.ProprOP.passEn = passEn;
  window.ProprOP.enToneOf = function (r, pro) {
    var T = window.OPMassTones; if (!window.OPEnglish || !T || !T.readingProcEn || !r || !r.en) return null;
    try { var gos = r.type === 'Gospel';
      if (pro && T.lessonProcEn) return [null, T.lessonProcEn(rubOut(r.en), {title: r.title_en || ''})];
      return [!gos && r.title_en ? T.epistleTitleProcEn(r.title_en) : null, T.readingProcEn(rubOut(r.en), gos)];
    } catch (e) { return null; }
  };
  // the three Masses of Christmas by the hour: the first is begun straight after midnight, the second is said at dawn, before Prime,
  // the third in the day (Cæremoniale O.P. 1869, nn. 598 and 601); the hours as Today gives them (Prime from 8)
  window.ProprOP.massNow = function (d, h) {
    if (d.getMonth() !== 11 || d.getDate() !== 25) return '';
    var k = h < 5 ? 'Dec25_1' : h < 8 ? 'Dec25_2' : 'Dec25_3';
    return massesOf(d).alts.some(function (m) { return m.key === k; }) ? k : '';
  };
  // the Hour after which the conventual Mass is sung (Missale O.P. 1939, Rubr. gen. XVIII): Sundays all the year after Terce; from
  // Easter to the Exaltation of the Cross after Terce, but on Fridays, the Ember days within the octave of Pentecost and the Vigils
  // kept with a fast after Sext; from the Exaltation to Ash Wednesday after Sext; from Ash Wednesday to Easter after None. The Vigil of
  // Pentecost after None (Cæremoniale O.P. 1869, n. 604). The third Mass of Christmas is left to the prelate (n. 601). By the calendar
  // of 1960: after Terce.
  window.ProprOP.massAfter = function (d) {
    if (cal60() || d.getDay() === 0 || (d.getMonth() === 11 && d.getDate() === 25)) return 'Tertia';
    var n = diffDays(d, easter(d.getFullYear())), md = (d.getMonth() + 1) * 100 + d.getDate(), VIG = [623, 628, 809, 814], next = addDays(d, 1);
    if ((n >= -46 && n < 0) || n === 48) return 'Nona';
    if (n < 0 || md >= 914) return 'Sexta';
    if (d.getDay() === 5 || n === 52 || n === 55 || VIG.indexOf(md) >= 0) return 'Sexta';
    if (d.getDay() === 6 && VIG.indexOf((next.getMonth() + 1) * 100 + next.getDate()) >= 0) return 'Sexta';   // a Vigil that falls on a Sunday is kept on the Saturday
    return 'Tertia';
  };
  window.ProprOP.dayInfo = function (d, key) {
    var rr = massesOf(d), k = key && D.masses[key] ? key : rr.win;
    if (!k) { var lk = rr.lack || {}; return {key: lk.key || '', la: clean(lk.title || lk.key || '').replace(/^\d+ [A-Za-z.]+ — /, ''), en: LACK_EN[lk.key] || dayRankLabel(rr.day), color: '', colorLa: '', rank: dayRankLabel(rr.day), day: rr.day, lack: true}; }
    var t = titlesOf(k, d), c = massColor(k, d);
    return {key: k, la: t.la, en: t.en, color: c, colorLa: COLOR_LA[c], hex: COLORS[c], rank: rankLabelOf(k, rr), day: rr.day, lack: false};
  };
  // the day in short, for the daily Ordo (ordo.html): the Mass of the day, its Gloria, Credo and Preface, and the other Masses allowed
  window.ProprOP.ordoOf = function (d) {
    var rr = massesOf(d), info = window.ProprOP.dayInfo(d), k = rr.win, out = {info: info, day: rr.day, alts: []};
    if (k) { var R = rubricsOf(k, d); out.gloria = !!R.gloria; out.credo = !!R.credo; out.requiem = !!R.requiem; out.dismiss = R.dismiss; out.preface = prefaceOf(k, d); }
    rr.alts.forEach(function (m) { if (m.key !== k) out.alts.push({key: m.key, label: m.label || '', la: titlesOf(m.key, d).la}); });
    return out;
  };
  window.ProprOP.partsOf = function (k, d) { var o = state.date, se = state.season; state.date = d; state.season = 'auto'; try { return massParts(k); } finally { state.date = o; state.season = se; } };   // (for tools/check: the chants of a Mass on a date)
  window.ProprOP.calMode = function () { return CAL.mode === '1960' ? '1960' : '1939'; };   // the calendar this page goes by
  window.OPNamesDate = function () { return state.date || null; };   // the Pope's name by the date of the Mass (js/names.js)
  // a link that names the calendar sets it (and it is then remembered, as a choice made on the page would be)
  function calFromHash() {
    var h0 = readHash(); if (!h0) return;
    if (h0.opts.cal === '1960' || h0.opts.cal === '1939') {
      CAL.mode = h0.opts.cal === '1960' ? '1960' : ''; CAL.prov = h0.opts.prov === 'SFAS' ? 'US-SN' : (h0.opts.prov || ''); CAL.dioc = h0.opts.dioc || ''; CAL.conv = h0.opts.conv || '';
      CAL.pract = {}; (h0.opts.pr || '').split(',').forEach(function (x) { var kv = x.split(':'); if (kv[1]) CAL.pract[kv[0]] = kv[1]; });
      saveCal();
    }
  }
  function start() {
    calFromHash();
    if (!document.getElementById('selMass')) return;   // loaded as a library (e.g. by the Office page)
    fillMassSelect();
    fillOrdinarySelects();
    $('#selMass').addEventListener('change', function (e) { if (e.target.value) showMass(e.target.value); });
    $('#date').addEventListener('change', function (e) { if (e.target.value) onDate(fromIso(e.target.value)); });
    $('#prevDay').addEventListener('click', function () { stepDay(-1); });
    if ($('#btnToday')) $('#btnToday').addEventListener('click', function () { var t0 = new Date(); t0.setHours(0, 0, 0, 0); onDate(t0); if (state.cal && state.cal.set) state.cal.set(t0); });
    $('#nextDay').addEventListener('click', function () { stepDay(1); });
    if (window.matchMedia && matchMedia('(max-width: 960px)').matches) Array.prototype.forEach.call(document.querySelectorAll('.side .collapse'), function (x) { x.removeAttribute('open'); });
    if (window.OPCal && $('#cal')) {
      state.cal = OPCal($('#cal'), {
        date: new Date(), lazy: true,
        onPick: function (d) { onDate(d); },
        dot: function (d) { var w = massesOf(d).win, c = w ? massColor(w, d) : ''; return c === 'black' ? '#7a7a7a' : (c ? COLORS[c] : ''); }
      });
    }
    // the calendar (1939 | 1960) and, for 1960, the province (its Blesseds and proper feasts)
    var markCal = function () {
      Array.prototype.forEach.call(document.querySelectorAll('#segCal button'), function (b) { var on = (b.getAttribute('data-v') || '') === CAL.mode; b.classList.toggle('on', on); b.setAttribute('aria-checked', on); });
      // the place pickers in both calendars; in 1939 the province chooses the dioceses (its Blesseds are those of the 1960 Ordo)
      if ($('#provField')) $('#provField').hidden = false;
      if ($('#diocField')) $('#diocField').hidden = !/^US-/.test(CAL.prov);
      if ($('#convField') && !(/^US-/.test(CAL.prov) && CAL.dioc)) $('#convField').hidden = true;
      else if ($('#selConv') && $('#selConv').options.length > 1) $('#convField').hidden = false;
      if ($('#calHint')) $('#calHint').textContent = CAL.mode === '1960' ? 'Rubrics of the Missal of 1965; the printed Ordo where we have one (2011, 2018–2027). Holy Week as in 1939.' : 'The Missal of 1939 and its Kalendarium. Of the place chosen: the Dedication of the cathedral and the principal patrons (Kalendarium, p. 14), the Title of the house\'s church, the bishop\'s name.';
    };
    if ($('#selProv') && window.KAL60) {
      var sp = $('#selProv');
      sp.appendChild(el('option', {value: '', text: 'The whole Order'}));
      var usg = el('optgroup', {label: 'United States'});
      [['US-SN', 'Holy Name (West)'], ['US-SI', 'St Joseph (East)'], ['US-SA', 'St Albert the Great (Central)'], ['US-SM', 'St Martin de Porres (South)']]
        .forEach(function (x) { usg.appendChild(el('option', {value: x[0], text: x[1]})); });
      sp.appendChild(usg);
      var og = el('optgroup', {label: 'With proper Blesseds'});
      Object.keys(KAL60.provinces).map(function (n) { return [n, PROV_EN[n] || KAL60.provinces[n]]; }).sort(function (a, b) { return a[1].localeCompare(b[1]); })
        .forEach(function (x) { og.appendChild(el('option', {value: x[0], text: x[1]})); });
      sp.appendChild(og);
      sp.value = CAL.prov;
      sp.addEventListener('change', function () { CAL.prov = sp.value; fillDioc(); saveCal(); markCal(); if (state.cal && state.cal.redraw) state.cal.redraw(); if (state.date) onDate(state.date); });
    }
    // the dioceses of the chosen US province (the Ordo lists each province's own; Rome, Toronto, Mexicali and Lausanne-Geneva-
    // Fribourg under the Holy Name)
    var fillDioc = function () {
      var sdc = $('#selDioc'); if (!sdc || !window.KAL60 || !KAL60.usprov) return;
      sdc.innerHTML = '';
      sdc.appendChild(el('option', {value: '', text: 'None'}));
      var P0 = /^US-/.test(CAL.prov) ? KAL60.usprov[CAL.prov.slice(3)] : null;
      if (P0) {
        var dn = Object.keys(P0.dioceses).map(function (k) { return [k, diocName(k)]; });
        var us = el('optgroup', {label: 'United States'}), ab = el('optgroup', {label: 'Elsewhere'});
        dn.sort(function (a, b) { return a[1].localeCompare(b[1]); }).forEach(function (x) { (/Rome|Toronto|Mexicali|Lausanne|Canada|Mexico|Switzerland/.test(x[1]) ? ab : us).appendChild(el('option', {value: x[0], text: x[1]})); });
        sdc.appendChild(us); if (ab.childNodes.length) sdc.appendChild(ab);
      }
      if (!P0 || !P0.dioceses[CAL.dioc]) CAL.dioc = '';
      sdc.value = CAL.dioc;
      fillConv();
    };
    // the houses of the chosen diocese that have their own feasts in the Ordo (Title, Dedication, patrons)
    var fillConv = function () {
      var sc = $('#selConv'); if (!sc) return;
      var P0 = /^US-/.test(CAL.prov) && window.KAL60 && KAL60.usprov ? KAL60.usprov[CAL.prov.slice(3)] : null;
      var L = P0 && CAL.dioc ? (P0.dioceses[CAL.dioc] || []) : [], seen = {};
      sc.innerHTML = '';
      sc.appendChild(el('option', {value: '', text: 'None'}));
      L.forEach(function (r) { var c = r[4] && r[4].conv; if (c && !seen[c]) { seen[c] = 1; sc.appendChild(el('option', {value: c, text: 'Conventus ' + c})); } });
      if (!seen[CAL.conv]) CAL.conv = '';
      sc.value = CAL.conv;
      if ($('#convField')) $('#convField').hidden = !Object.keys(seen).length;
    };
    if ($('#selDioc')) {
      fillDioc();
      $('#selDioc').addEventListener('change', function () { CAL.dioc = $('#selDioc').value; fillConv(); saveCal(); if (state.date) onDate(state.date); });
    }
    if ($('#selConv')) $('#selConv').addEventListener('change', function () { CAL.conv = $('#selConv').value; saveCal(); if (state.date) onDate(state.date); });
    if ($('#segCal')) $('#segCal').addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      CAL.mode = b.getAttribute('data-v') || ''; saveCal(); markCal();
      if (state.cal && state.cal.redraw) state.cal.redraw();
      if (state.date) onDate(state.date);
    });
    markCal();
    $('#selSeason').addEventListener('change', function (e) { state.season = e.target.value; showMass(state.key); });
    $('#selOrd').addEventListener('change', function (e) { state.ord = e.target.value; drawMass(); writeHash(); });
    $('#selCredo').addEventListener('change', function (e) { state.credo = e.target.value; drawMass(); writeHash(); });
    $('#selAsp').addEventListener('change', function (e) { state.asp = e.target.value; drawMass(); writeHash(); });
    $('#selOrdo').addEventListener('change', function (e) { state.ordo = e.target.value; drawMass(); writeHash(); });
    if ($('#segRub')) $('#segRub').addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      state.rub = b.getAttribute('data-v') || ''; try { localStorage.setItem('rubrics', state.rub); } catch (x) {}
      drawMass(); writeHash();
    });
    // the circumstances of the Mass (shown with the Order of Mass): Communion, a prelate, the Blessed Sacrament, the servers
    [['selComm', 'comm'], ['selPrel', 'prel'], ['selSac', 'sac'], ['selServ', 'serv']].forEach(function (x) {
      var sel = $('#' + x[0]); if (sel) sel.addEventListener('change', function (e) { state[x[1]] = e.target.value; drawMass(); writeHash(); });
    });
    if ($('#chkFr')) $('#chkFr').addEventListener('change', function (e) { state.fr = e.target.checked ? '1' : ''; drawMass(); writeHash(); });
    if ($('#segForm')) $('#segForm').addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      state.ordo = b.getAttribute('data-v') || ''; $('#selOrdo').value = state.ordo; drawMass(); writeHash();
    });

    if ($('#btnPM')) {
      var pmb = $('#btnPM'), pml = $('#pmList');
      var pmClose = function () { pml.hidden = true; pmb.setAttribute('aria-expanded', 'false'); };
      pmb.addEventListener('click', function (e) { e.stopPropagation(); pml.hidden = !pml.hidden; pmb.setAttribute('aria-expanded', String(!pml.hidden)); });
      pml.addEventListener('click', function (e) { setTimeout(pmClose, e.target.id === 'btnShare' ? 1600 : 0); });
      document.addEventListener('click', function (e) { if (!e.target.closest('.pmenu')) pmClose(); });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape') pmClose(); });
    }
    // the booklets (Choir Book, Priest's Missal, Congregation Booklet) open as A4 pages ready to print
    var openBook = function (b) { writeHash(); window.open('booklet.html?b=' + b + location.hash, '_blank'); };
    $('#btnChoir').addEventListener('click', function () { openBook('choir'); });
    $('#btnCong').addEventListener('click', function () { openBook('cong'); });
    if ($('#btnPriest')) $('#btnPriest').addEventListener('click', function () { openBook('priest'); });
    $('#chkEdit').addEventListener('change', function (e) { state.edit = e.target.checked; drawMass(); });
    $('#btnShare').addEventListener('click', function () {
      var url = location.href, b = $('#btnShare');
      if (navigator.share) navigator.share({title: document.title, url: url}).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(url).then(function () { b.textContent = 'Link copied'; setTimeout(function () { b.textContent = 'Share this Mass'; }, 1500); });
    });
    var resizeTimer, lastW = window.innerWidth;
    window.addEventListener('resize', function () {
      if (Math.abs(window.innerWidth - lastW) < 40) return;
      lastW = window.innerWidth;
      clearTimeout(resizeTimer); resizeTimer = setTimeout(function () { if (state.key) drawMass(); }, 300);
    });
    state.fr = ((readHash() || {}).opts || {}).fr === '1' ? '1' : '';   // "For friars", on every page (Mass, Holy Week, booklets)
    if (HWP) {
      var hh = readHash() || {key: 'Quad6', opts: {}}, KEYS = ['Quad6', 'Quad6m', 'Quad6t', 'Quad6w', 'Quad6h', 'Quad6f', 'Quad6s'];
      var stored = ''; try { stored = localStorage.getItem('hwRite') || ''; } catch (e) {}
      state.hwr = hh.opts.hw === '1959' || hh.opts.hw === '1939' ? hh.opts.hw : (stored || '1939');
      state.ordo = hh.opts.ordo || ''; state.comm = hh.opts.comm || (hh.opts.conv === '1' ? 'friars' : ''); state.prel = hh.opts.prel || ''; state.sac = hh.opts.sac || ''; state.serv = hh.opts.serv || ''; state.rub = hh.opts.rub || rubPref(); state.ord = hh.opts.ord || ''; state.kyp = kypParse(hh.opts.kyp); $('#selOrdo').value = state.ordo; $('#selOrd').value = state.ord;
      var today = new Date(); today.setHours(0, 0, 0, 0);
      var Ey = easter(today.getFullYear()); if (diffDays(today, Ey) > 0) Ey = easter(today.getFullYear() + 1);
      var dayOf = function (k) { return addDays(Ey, KEYS.indexOf(k) - 7); };
      // the 1959 reform is post-1955: kept for reference, hidden unless asked for (Joseph, 26 Nov 2026)
      var b59 = document.querySelector('#hwRite [data-r="1959"]'), show59 = $('#hwShow59');
      if (state.hwr === '1959' && b59) b59.hidden = false;
      // with the 1960 calendar the restored rite is offered as an option (Joseph, 2 Dec. 2026: "1965 Holy Week: Yes, as an
      // option"); the 1939 rite stays the default
      if (cal60() && b59) b59.hidden = false;
      if (show59) show59.addEventListener('click', function () { if (b59) b59.hidden = !b59.hidden; if (b59 && b59.hidden && state.hwr === '1959') { state.hwr = '1939'; try { localStorage.setItem('hwRite', '1939'); } catch (er) {} drawMass(); writeHash(); mark(); } });
      var mark = function () {
        Array.prototype.forEach.call(document.querySelectorAll('#hwDays button'), function (b) { var on = b.getAttribute('data-k') === state.key; b.classList.toggle('on', on); b.setAttribute('aria-current', on ? 'page' : 'false'); });
        Array.prototype.forEach.call(document.querySelectorAll('#hwRite button'), function (b) { var on = b.getAttribute('data-r') === state.hwr; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
      };
      state.view = hh.opts.v === 'ten' ? 'ten' : '';
      var openDay = function (k) { if (KEYS.indexOf(k) < 0) k = 'Quad6'; state.key = k; onDate(dayOf(k), true); showMass(k); mark(); window.scrollTo(0, 0); };
      $('#hwDays').addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) openDay(b.getAttribute('data-k')); });
      $('#hwRite').addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b) return;
        state.hwr = b.getAttribute('data-r'); try { localStorage.setItem('hwRite', state.hwr); } catch (er) {}
        drawMass(); writeHash(); mark();
      });
      openDay(hh.key);
      return;
    }
    var h = readHash();
    if (BOOKP) {
      var ob = (h && h.opts) || {};
      state.season = ob.season || 'auto'; state.ord = ob.ord || ''; state.kyp = kypParse(ob.kyp); state.credo = ob.credo || ''; state.asp = ob.asp || ''; state.ordo = ob.ordo || ''; state.comm = ob.comm || (ob.conv === '1' ? 'friars' : ''); state.prel = ob.prel || ''; state.sac = ob.sac || ''; state.serv = ob.serv || ''; state.rub = ob.rub || rubPref(); state.hwr = ob.hw === '1959' ? '1959' : '1939'; state.o2 = ob.o2 || ''; state.o3 = ob.o3 || ''; state.vot = ob.vot || ''; state.short = ob.short || '';   // (vot, short: a votive form or the shorter Ember Saturday, chosen in the booklet builder)
      var bd = ob.d ? fromIso(ob.d) : new Date(); bd.setHours(0, 0, 0, 0);
      if (h && D.masses[h.key]) state.key = h.key;
      onDate(bd, !!(h && D.masses[h.key]));
      if (h && D.masses[h.key]) showMass(h.key, h.over);
      // the day's data before the booklet is built (a booklet is not drawn twice)
      ensureData(state.key, state.date).then(function () { if (state.key) seasonOrations(); if (window.OPBook) OPBook.build(window.ProprOP); });   // (the title and prayers of the date)
      return;
    }
    if (h && D.masses[h.key]) {
      var o = h.opts;
      state.season = o.season || 'auto'; state.ord = o.ord || ''; state.kyp = kypParse(o.kyp); state.credo = o.credo || ''; state.asp = o.asp || ''; state.ordo = o.ordo || ''; state.comm = o.comm || (o.conv === '1' ? 'friars' : ''); state.prel = o.prel || ''; state.sac = o.sac || ''; state.serv = o.serv || ''; state.rub = o.rub || rubPref(); state.hwr = o.hw === '1959' ? '1959' : '1939'; state.o2 = o.o2 || ''; state.o3 = o.o3 || ''; state.vot = o.vot || ''; state.short = o.short || '';
      $('#selSeason').value = state.season; $('#selOrd').value = state.ord; $('#selCredo').value = state.credo; $('#selAsp').value = state.asp; $('#selOrdo').value = state.ordo; 
      state.key = h.key;
      onDate(o.d ? fromIso(o.d) : new Date(), true);
      showMass(h.key, h.over);
    } else {
      onDate(h && h.opts.d ? fromIso(h.opts.d) : new Date());
      var nw = window.OPPlace ? OPPlace.now() : new Date(), mk = state.date && iso(state.date) === iso(nw) ? window.ProprOP.massNow(nw, nw.getHours()) : '';
      if (mk && state.key && mk !== state.key) { showMass(mk); markChips(mk); }   // Christmas: the Mass of this hour
    }
  }
  start();
})();
