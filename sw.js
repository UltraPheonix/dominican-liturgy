/* Offline support: the site's own files are kept, and every chant, reading and page that has been
   opened once stays available without a connection. Bump VERSION when the site changes. */
var VERSION = 'propria-v778';
// "Download the whole site" (js/ui.js OPOffline) keeps every file in a cache of its own that outlives the versions:
// used only when a file is not in this version's cache and the network cannot be reached
var FILES = 'propria-files';
var SHELL = ['./', 'index.html', 'today.html', 'shelves.html', 'min/shelves.css', 'min/shelves.js', 'art/pd/lib/dominic.webp', 'art/pd/lib/chants.webp', 'art/pd/lib/booklets.webp', 'art/pd/lib/meditations.webp', 'art/pd/lib/rubrics.webp', 'art/pd/lib/tones.webp', 'art/pd/lib/processions.webp', 'art/pd/lib/prayers.webp', 'art/pd/lib/holyweek.webp', 'min/meditation.js', 'min/today.js', 'min/art.js', 'about.html', 'settings.html', 'min/settings.js', 'rubrics.html', 'caeremoniale.html', 'min/rubrics.js', 'min/pagelang.js', 'processions.html', 'emergency.html', 'rites.html', 'min/rites.js', 'data/rites/penance.json', 'data/rites/anointing.json', 'data/rites/habit.json', 'data/rites/profession.json', 'data/rites/viaticum.json', 'data/rites/commendation.json', 'data/rites/burial.json', 'data/rites/blessings.json', 'data/rites/need.json', 'data/rites/veiling.json', 'data/rites/third.json', 'data/rites/child.json', 'data/rites/tertiaries.json', 'data/rites/rosary.json', 'data/rites/confrat.json', 'data/rites/imelda.json', 'data/rites/benefits.json', 'data/rites/nuptial.json', 'data/rites/visit.json', 'data/rites/excom.json', 'data/rites/chapter.json', 'data/rites/refectory.json', 'data/rites/prior.json', 'data/rites/master.json', 'data/rites/gencap.json', 'data/rites/magister.json', 'data/rites/convent.json', 'data/rites/legate.json', 'data/rites/prelate.json', 'data/rites/prince.json', 'data/rites/rules.json', 'data/rites/names.json', 'data/rites/chant.json', 'data/rites/psalms.json', 'data/rites/benediction.json', 'min/style.css', 'min/shell.css', 'min/shell.js', 'min/sky.js', 'min/light.js', 'min/ask.js', 'library.html', 'min/library.js', 'min/introit.js', 'psalms.html', 'min/psalmtool.js', 'min/chant.js', 'min/pages.js', 'data/search.js', 'min/versiculum.css', 'min/app.js', 'min/mrank.js', 'min/orank.js', 'data/kalendar39.js', 'min/mrank60.js', 'data/kalendar60.js', 'min/names.js', 'data/bishops.js', 'js/exsurge.min.js', 'min/play.js', 'min/jandel.js', 'min/play.css', 'min/psalm.js', 'min/tones.js', 'data/pointing.js', 'min/mtones.js', 'min/entone.js', 'min/entones.js', 'data/en_stress.js', 'data/passion_en.js', 'data/chant/office.json', 'data/chant/inton.json',
  'data/masses.js', 'data/prefaces.js', 'data/ordinary.js', 'data/ordo.js', 'data/friars.js', 'data/orations.js', 'data/addiv.js', 'data/memoriae.js', 'data/r33/adv.js', 'data/r33/c.js', 'data/r33/hw.js', 'data/r33/lent.js', 'data/r33/pasc.js', 'data/r33/pent.js', 'data/r33/s01.js', 'data/r33/s02.js', 'data/r33/s03.js', 'data/r33/s04.js', 'data/r33/s05.js', 'data/r33/s06.js', 'data/r33/s07.js', 'data/r33/s08.js', 'data/r33/s09.js', 'data/r33/s10.js', 'data/r33/s11.js', 'data/r33/s12.js', 'data/r33/x.js', 'data/introit_gp.js', 'data/holyweek.js', 'data/holyweek_text.js', 'data/ashes.js', 'office.html', 'holyweek.html', 'holyweek-set.html', 'min/hwset.css', 'min/hwset.js', 'min/bkoffice.js', 'min/office.js', 'min/office-look.js', 'min/office-look.css', 'min/ui.js', 'min/cal.js', 'data/office/common.json', 'data/office/range.json', 'manifest.webmanifest', 'icon.svg', 'icon-180.png', 'icon-192.png', 'fonts/versiculum.ttf'];

// Smaller updates (speed-qol B, 4 Dec 2026). A new version used to download all of SHELL again (about 10 MB, 2.8 MB
// compressed) and to forget every chant and reading opened before, though a push usually changes one or two files. Now
// the new version's cache is filled from the old ones: a file is taken over only when it is known to be unchanged, and
// downloaded otherwise, so the new version is still wholly the site as it is now once it takes over. Two ways to know:
// 1) data/hashes.json (tools/offline/hashes.py, run by tools/push_files.sh at every push) gives each file's SHA-1: an old
//    copy with the same bytes is the same file, and no request is made at all. The list is trusted only when it was
//    written for this very VERSION, so a list left from an earlier push can never keep an old file.
// 2) Without that list, the server is asked whether the old copy is still current (If-None-Match, If-Modified-Since):
//    "304 Not Modified" keeps it. GitHub Pages gives every file a new ETag and date at each deploy, so on the live site
//    this saves little; it is the safe way when the list is missing.
// A request that fails (no connection) fails the whole install: the old version stays in charge, and the browser tries
// again later, checking what this attempt already saved like any old copy.
var PREFIX = VERSION.replace(/\d+$/, '');   // the versions' caches; not spelled out, as push_files.sh rewrites that word
self.addEventListener('install', function (e) {
  // 5 Dec 2026: every download in update() goes past the browser's own cache (no-cache, no-store), so a page seen in
  // the last minutes is never kept in the new version
  e.waitUntil(update().then(function () { return self.skipWaiting(); }));
});
// the file's path in the site as data/hashes.json writes it ("bible/en/Ad Colossenses.txt"; a folder is its index.html)
function sitePath(url) {
  var p = url.pathname.slice(new URL(self.registration.scope).pathname.length);
  try { p = decodeURIComponent(p); } catch (err) {}
  return p === '' || /\/$/.test(p) ? p + 'index.html' : p;
}
// true when the kept copy's bytes have the fingerprint the list gives (the first digits of their SHA-1)
function same(res, want) {
  return res.clone().arrayBuffer().then(function (b) { return crypto.subtle.digest('SHA-1', b); }).then(function (h) {
    var hex = Array.prototype.map.call(new Uint8Array(h), function (x) { return (x < 16 ? '0' : '') + x.toString(16); }).join('');
    return hex.slice(0, want.length) === want;
  }).catch(function () { return false; });
}
// The file as the server has it now: the old copy when it is unchanged, else a new download; null when the file is no
// longer on the site (404). The HTTP cache is never asked (no-cache, no-store), as it may hold an older copy.
function current(url, old, want) {
  return (old && want ? same(old, want) : Promise.resolve(false)).then(function (kept) {
    if (kept) return old;
    var h = {}, ask = old && !want;
    if (ask && old.headers.get('ETag')) h['If-None-Match'] = old.headers.get('ETag');
    else if (ask && old.headers.get('Last-Modified')) h['If-Modified-Since'] = old.headers.get('Last-Modified');
    ask = Object.keys(h).length > 0;
    return fetch(url.href, ask ? {headers: h, cache: 'no-store'} : {cache: 'no-cache'}).then(function (r) {
      if (ask && r.status === 304) return old;
      if (r.ok) return r;
      if (r.status === 404 || r.status === 410) return null;
      throw new Error(r.status + ' ' + url.href);
    });
  });
}
function update() {
  var vc, hashes = null, old = {};
  return Promise.all([
    caches.open(VERSION), caches.keys(),
    fetch('data/hashes.json', {cache: 'no-store'}).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; })
  ]).then(function (a) {
    vc = a[0];
    if (a[2] && a[2].version === VERSION && self.crypto && crypto.subtle) hashes = a[2].files;
    // every copy the old versions keep, the newest first (this version's own too: what a failed attempt saved)
    var names = a[1].filter(function (k) { return k.indexOf(PREFIX) === 0 && /^\d+$/.test(k.slice(PREFIX.length)); })
      .sort(function (x, y) { return y.slice(PREFIX.length) - x.slice(PREFIX.length); });
    return names.reduce(function (p, n) {
      return p.then(function () { return caches.open(n); }).then(function (c) {
        return c.keys().then(function (ks) {
          return Promise.all(ks.map(function (k) {
            if (!old[k.url]) return c.match(k).then(function (r) { if (r && !old[k.url]) old[k.url] = r; });
          }));
        });
      });
    }, Promise.resolve());
  }).then(function () {
    // SHELL first (true: must be there), then whatever else was kept: chants, readings, pages opened with a query
    var urls = {}, done = {};
    SHELL.forEach(function (f) { urls[new URL(f, self.location).href] = true; });
    // (with the list at hand, only what the site still has: not a script or a chant that is gone)
    Object.keys(old).forEach(function (u) { if (!urls[u] && (!hashes || new URL(u).origin !== self.location.origin || hashes[sitePath(new URL(u))])) urls[u] = false; });
    var list = Object.keys(urls), i = 0;
    var one = function (u) {
      var url = new URL(u);
      // Google's fonts: a changed font gets a new address, so the kept copy is always right (and cannot be checked)
      if (url.origin !== self.location.origin) return vc.put(u, old[u]);
      // one check for a file kept under several queries (a page opened for several days)
      var path = url.origin + url.pathname;
      if (!done[path]) done[path] = (old[u] ? Promise.resolve(old[u]) : saved().then(function (sv) { return sv.any ? kept(url) : undefined; }))
        .then(function (o) { return current(url, o, hashes && hashes[sitePath(url)]); });
      return done[path].then(function (r) {
        if (r) return vc.put(u, r.clone());
        if (urls[u]) throw new Error('missing ' + u);
        return vc.delete(u);
      });
    };
    // eight at a time
    var next = function () { return i < list.length ? one(list[i++]).then(next) : Promise.resolve(); };
    var workers = []; for (var w = 0; w < 8; w++) workers.push(next());
    return Promise.all(workers);
  });
}
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k !== VERSION && k !== FILES; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});
// ---- what "Use it offline" keeps (js/offline.js), in FILES. "now": all of it is of this very version, so it is as good as this
// version's own cache and no request is made; otherwise it is asked only when the network cannot be reached
var SAVED = null;
function saved() {
  return SAVED || (SAVED = caches.has(FILES).then(function (h) {
    return h ? caches.open(FILES).then(function (c) { return c.match('data/__saved.json'); }).then(function (r) { return r ? r.json() : null; }) : null;
  }).then(function (m) { return {any: !!m, now: !!m && m.done === VERSION}; }).catch(function () { return {}; }));
}
self.addEventListener('message', function (e) { if (e.data === 'saved') SAVED = null; });
// a chant stands in one of 64 packs (tools/offline/build_list.py: the same sum)
function pack(p) { var h = 0; for (var i = 0; i < p.length; i++) h = (h * 31 + p.charCodeAt(i)) & 0xffff; return ('0' + h % 64).slice(-2); }
function kept(url, off) {
  var p = sitePath(url);
  return caches.open(FILES).then(function (c) {
    // no connection, and a large picture that is not kept: the small one of it
    if (off && /^art\/pd\/w\//.test(p)) return c.match(p).then(function (r) { return r || c.match(p.replace('/w/', '/thumb/')); });
    if (!/^(gabc|data\/chant\/op)\/.*\.gabc$/.test(p)) return c.match(p);
    return c.match('data/pk/' + pack(p) + '.json').then(function (r) { return r ? r.json() : {}; }).then(function (o) {
      return o[p] == null ? undefined : new Response(o[p], {headers: {'Content-Type': 'text/plain; charset=utf-8'}});
    });
  });
}
self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;
  var url = new URL(req.url);
  var fonts = /fonts\.(googleapis|gstatic)\.com$/.test(url.hostname);
  if (url.origin !== location.origin && !fonts) return;
  // Speed (3 Dec 2026): everything is answered from this version's cache at once, and fetched only when missing. The
  // cache belongs to one VERSION: a new version (sw.js changed) is installed in the background, takes over, and the
  // next page opened is wholly the new one (never yesterday's script with today's page). The pages are kept the same
  // way: the browser looks for a new sw.js on every page opened, and js/ui.js offers to reload when one has come.
  // the list of what is new (js/ui.js) always from the network: it changes every week
  if (/\/data\/whatsnew\.json$/.test(url.pathname)) return;
  var nav = req.mode === 'navigate', here = url.origin === location.origin;
  var own = function (o) { return caches.open(VERSION).then(function (vc) { return vc.match(req, o); }); };
  // js/offline.js fetching what it keeps: no second copy here
  if (req.headers.get('X-Save')) { e.respondWith(own({ignoreSearch: true}).then(function (h) { return h || fetch(req); })); return; }
  e.respondWith(own({ignoreSearch: !fonts && !nav}).then(function (hit) {
    if (hit) return hit;
    return (here ? saved() : Promise.resolve({})).then(function (sv) { return sv.now ? kept(url) : undefined; }).then(function (k) {
      if (k) return k;
      return fetch(req).then(function (r) {
        if (r.ok || (!nav && r.type === 'opaque')) { var cp = r.clone(); caches.open(VERSION).then(function (c) { c.put(req, cp); }); }
        return r;
      }).catch(function (err) {
        // no connection: this version's copy of the page opened with another query, what is kept, the front page
        return (nav ? own({ignoreSearch: true}) : Promise.resolve()).then(function (h) { return h || (here ? saved().then(function (sv) { return sv.any ? kept(url, true) : undefined; }) : undefined); })
          .then(function (h) { return h || (nav ? caches.match('index.html') : undefined); }).then(function (h) { if (h) return h; throw err; });
      });
    });
  }));
});
