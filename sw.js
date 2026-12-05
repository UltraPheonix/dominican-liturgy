/* Offline support: the site's own files are kept, and every chant, reading and page that has been
   opened once stays available without a connection. Bump VERSION when the site changes. */
var VERSION = 'propria-v347';
// "Download the whole site" (js/ui.js OPOffline) keeps every file in a cache of its own that outlives the versions:
// used only when a file is not in this version's cache and the network cannot be reached
var FILES = 'propria-files';
var SHELL = ['./', 'index.html', 'today.html', 'js/today.js', 'about.html', 'settings.html', 'js/settings.js', 'rubrics.html', 'processions.html', 'style.css', 'shell.css', 'js/shell.js', 'js/ask.js', 'library.html', 'js/library.js', 'js/introit.js', 'psalms.html', 'js/psalmtool.js', 'js/chant.js', 'js/pages.js', 'data/search.js', 'versiculum.css', 'js/app.js', 'js/mrank.js', 'js/orank.js', 'data/kalendar39.js', 'js/mrank60.js', 'data/kalendar60.js', 'js/names.js', 'data/bishops.js', 'js/exsurge.min.js', 'js/play.js', 'play.css', 'js/psalm.js', 'js/tones.js', 'js/mtones.js', 'js/entone.js', 'data/en_stress.js', 'data/passion_en.js', 'data/chant/office.json',
  'data/masses.js', 'data/prefaces.js', 'data/ordinary.js', 'data/ordo.js', 'data/friars.js', 'data/orations.js', 'data/addiv.js', 'data/memoriae.js', 'data/r33/adv.js', 'data/r33/c.js', 'data/r33/hw.js', 'data/r33/lent.js', 'data/r33/pasc.js', 'data/r33/pent.js', 'data/r33/s01.js', 'data/r33/s02.js', 'data/r33/s03.js', 'data/r33/s04.js', 'data/r33/s05.js', 'data/r33/s06.js', 'data/r33/s07.js', 'data/r33/s08.js', 'data/r33/s09.js', 'data/r33/s10.js', 'data/r33/s11.js', 'data/r33/s12.js', 'data/r33/x.js', 'data/introit_gp.js', 'data/holyweek.js', 'data/holyweek_text.js', 'data/ashes.js', 'office.html', 'holyweek.html', 'js/office.js', 'js/ui.js', 'js/cal.js', 'data/office/common.json', 'data/office/range.json', 'manifest.webmanifest', 'icon.svg', 'icon-180.png', 'icon-192.png', 'fonts/versiculum.ttf'];
self.addEventListener('install', function (e) {
  // 5 Dec 2026: fetched past the browser's own cache, so a page seen in the last minutes is not kept in the new version
  e.waitUntil(caches.open(VERSION).then(function (c) { return c.addAll(SHELL.map(function (u) { return new Request(u, {cache: 'reload'}); })); }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k !== VERSION && k !== FILES; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});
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
  var nav = req.mode === 'navigate';
  var kept = function (o) { return caches.open(FILES).then(function (c) { return c.match(req, o); }); };
  e.respondWith(caches.open(VERSION).then(function (vc) { return vc.match(req, {ignoreSearch: !fonts && !nav}); }).then(function (hit) {
    if (!hit && nav) return fetch(req).then(function (r) {
      if (r.ok) { var cp = r.clone(); caches.open(VERSION).then(function (c) { c.put(req, cp); }); }
      return r;
    }).catch(function () { return caches.open(VERSION).then(function (vc) { return vc.match(req, {ignoreSearch: true}); }).then(function (h2) { return h2 || kept({ignoreSearch: true}); }).then(function (h3) { return h3 || caches.match('index.html'); }); });
    return hit || fetch(req).then(function (r) {
      if (r.ok || r.type === 'opaque') { var cp = r.clone(); caches.open(VERSION).then(function (c) { c.put(req, cp); }); }
      return r;
    }).catch(function (err) { return kept({ignoreSearch: !fonts}).then(function (h4) { if (h4) return h4; throw err; }); });
  }));
});
