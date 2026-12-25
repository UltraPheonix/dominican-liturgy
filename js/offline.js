/* Use it offline (Joseph, 3 Dec 2026: "add a download entire website button so people can bookmark it on a phone and kinda treat like an
   app"; 25 Dec 2026: "Work on offline download more as well"). js/ui.js loads this where it is needed: in Settings, and on any page when
   something is kept and the site or the day has changed.
     two weeks    the Mass and both Offices of the next 14 days with their pictures, and every prayer, rite, reading and chant
     everything   every day there is, the Library's books and booklets, all pictures
   The list is data/offline.json, made at every push (tools/offline/build_list.py): each file with its size and fingerprint. Only what is
   missing or has changed is fetched, each file is checked against its fingerprint before it is kept, and what no page uses any more goes.
   The chants come in 64 packs (data/pk). sw.js answers from what is kept when there is no connection, and, once everything kept is of the
   site's present version, at once and without asking the network. */
(function () {
  'use strict';
  var d = document, CACHE = 'propria-files', KEPT = 'data/__saved.json', OFF = window.OPOffline || (window.OPOffline = {});
  function get(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  function put(k, v) { try { if (v) localStorage.setItem(k, v); else localStorage.removeItem(k); } catch (e) {} }
  function ymd(t) { return t.getFullYear() + '-' + ('0' + (t.getMonth() + 1)).slice(-2) + '-' + ('0' + t.getDate()).slice(-2); }
  var can = 'caches' in window && !!(window.crypto && crypto.subtle);

  // ---- what each choice keeps
  function wanted(files, level) {
    if (level === 'all') return files;
    var days = {}, pics = {}, t = new Date();
    for (var i = -1; i <= 14; i++) {
      var x = new Date(t.getFullYear(), t.getMonth(), t.getDate() + i), k = ymd(x).split('-');
      days[k[0] + '/' + k[1] + '-' + k[2]] = 1;
      if (window.OPDayPicture) try { pics[OPDayPicture(x)] = 1; } catch (e) {}
    }
    return files.filter(function (f) {
      var p = f[0], m;
      if ((m = /^data\/office(?:1909)?\/(\d{4}\/\d\d-\d\d)\.json$/.exec(p))) return days[m[1]];
      if ((m = /^art\/pd\/w\/(\w+)\.webp$/.exec(p))) return pics[m[1]];      // (of the others the small one: sw.js)
      return !/^art\/(pd\/)?[^/]+\.jpg$|^js\/paged|^data\/library_ix\.js$/.test(p);      // (the booklets' own)
    });
  }
  var LIST = null;
  function list() {
    return LIST || (LIST = fetch('data/offline.json', {cache: 'no-store'}).then(function (r) { if (!r.ok) throw new Error('list'); return r.json(); }).catch(function (e) { LIST = null; throw e; }));
  }
  function mb(kb) { return kb < 1024 ? '1 MB' : Math.round(kb / 1024) + ' MB'; }
  function sum(files) { return files.reduce(function (n, f) { return n + f[1]; }, 0); }

  // ---- the work
  var S = {busy: false, done: 0, of: 0, err: ''}, ears = [], stop = false;
  function tell() { ears = ears.filter(function (f) { return f() !== false; }); }
  function sha(buf) {
    return crypto.subtle.digest('SHA-1', buf).then(function (h) {
      return Array.prototype.map.call(new Uint8Array(h), function (x) { return (x < 16 ? '0' : '') + x.toString(16); }).join('').slice(0, 12);
    });
  }
  function json(o) { return new Response(JSON.stringify(o), {headers: {'Content-Type': 'application/json'}}); }
  function work(level) {
    var C, L, M;
    return Promise.all([caches.open(CACHE), list()]).then(function (a) { C = a[0]; L = a[1]; return C.match(KEPT); }).then(function (r) { return r ? r.json() : null; }).then(function (m) {
      M = m && m.files ? m : {files: {}};
      var want = wanted(L.files, level), names = {}, need = [], failed = 0, since = 0, i = 0;
      want.forEach(function (f) { names[f[0]] = 1; if (M.files[f[0]] !== f[2]) need.push(f); });
      M.done = need.length ? null : L.v; S.of = sum(need); S.done = 0; tell();
      function keep() { since = 0; return C.put(KEPT, json(M)); }
      function one(f) {
        // kept already by an earlier attempt, else from the site ("X-Save": sw.js lets it through and makes no second copy)
        return C.match(f[0]).then(function (r) { return r ? r.arrayBuffer().then(function (b) { return sha(b); }) : ''; }).then(function (h) {
          if (h === f[2]) return true;
          return fetch(f[0], {cache: 'no-cache', headers: {'X-Save': '1'}}).then(function (r) {
            if (!r.ok) return false;
            var type = r.headers.get('Content-Type') || '';
            return r.arrayBuffer().then(function (b) { return sha(b).then(function (h2) { return h2 === f[2] && C.put(f[0], new Response(b, {headers: {'Content-Type': type}})).then(function () { return true; }); }); });
          });
        }).catch(function (e) { if (e && e.name === 'QuotaExceededError') { stop = 'full'; } return false; }).then(function (ok) {
          if (ok) M.files[f[0]] = f[2]; else failed++;
          S.done += f[1]; tell();
          if (++since > 60) return keep();
        });
      }
      function next() { return stop || i >= need.length ? Promise.resolve() : one(need[i++]).then(next); }
      var go = []; for (var w = 0; w < 10; w++) go.push(next());
      return Promise.all(go).then(function () { return C.keys(); }).then(function (ks) {
        if (stop) return keep().then(function () { throw new Error(stop); });
        // what no page uses any more, or the choice no longer holds
        var base = new URL('.', d.baseURI).href;
        return Promise.all(ks.map(function (k) { var p = decodeURIComponent(k.url.replace(base, '')); if (p === KEPT || names[p]) return; delete M.files[p]; return C.delete(k); }));
      }).then(function () {
        Object.keys(M.files).forEach(function (p) { if (!names[p]) delete M.files[p]; });
        M.done = failed ? null : L.v; M.level = level; M.day = ymd(new Date());
        return keep();
      }).then(function () {
        if (failed) throw new Error('some');
        put('offlineV', L.v); put('offlineDay', M.day); put('offlineKB', String(Math.round(sum(want))));
        if (navigator.serviceWorker && navigator.serviceWorker.controller) navigator.serviceWorker.controller.postMessage('saved');
      });
    });
  }
  // one page at a time does the work, however many are open
  function locked(fn) { return navigator.locks ? navigator.locks.request('op-offline', {ifAvailable: true}, function (l) { return l ? fn() : null; }) : fn(); }
  OFF.run = function () {
    var level = OFF.level(); if (!can || !level || S.busy) return Promise.resolve();
    S.busy = true; S.err = ''; stop = false; put('offlineV', ''); tell();
    if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(function () {});
    return Promise.resolve(locked(function () { return work(level); })).catch(function (e) { S.err = stop === 'off' ? '' : e.message === 'full' ? 'full' : 'some'; }).then(function () {
      S.busy = false; LIST = null; tell();
      if (stop === 'off') return OFF.level() ? OFF.run() : caches.delete(CACHE);
    });
  };
  // the choice changed: what was going on ends first
  OFF.set = function (level) {
    put('offlineAll', level); put('offlineV', '');
    if (S.busy) { stop = 'off'; return; }
    if (level) OFF.run(); else { put('offlineDay', ''); put('offlineKB', ''); caches.delete(CACHE).then(function () { if (navigator.serviceWorker && navigator.serviceWorker.controller) navigator.serviceWorker.controller.postMessage('saved'); }); tell(); }
  };

  // ---- the card, in Settings
  var WHAT = {
    '': 'Pages you have opened work without a connection. Keep more here, for a journey or a church with no signal.',
    '2w': 'The Mass and the Office of the next 14 days, and every rite, prayer, reading and chant. Each day the next one is added.',
    'all': 'The whole site: every day there is, both Offices, the Library, the booklets and all pictures.'
  };
  OFF.card = function () {
    var c = d.createElement('section'); c.className = 'app-card off-card hide-print';
    var app = OFF.standalone(), ios = OFF.ios() && !app;
    c.innerHTML = '<h2>Use it offline</h2><div class="set-seg off-seg" role="radiogroup" aria-label="What to keep on this device"></div>' +
      '<p class="app-p off-what"></p><div class="app-bar" hidden><i></i></div><p class="app-note" role="status" hidden></p>' +
      (app ? '' : '<div class="app-row"><button type="button" class="app-btn app-install">Add to home screen</button></div>');
    var seg = c.querySelector('.off-seg'), what = c.querySelector('.off-what'), bar = c.querySelector('.app-bar'), note = c.querySelector('.app-note'), size = {};
    [['', 'Off'], ['2w', 'Two weeks'], ['all', 'Everything']].forEach(function (o) {
      var b = d.createElement('button'); b.type = 'button'; b.setAttribute('role', 'radio'); b.textContent = o[1]; b.setAttribute('data-l', o[0]);
      b.addEventListener('click', function () { if (OFF.level() !== o[0]) { OFF.set(o[0]); draw(); } });
      seg.appendChild(b);
    });
    function draw() {
      if (c.isConnected === false && c.dataset.was) return false;
      if (c.isConnected) c.dataset.was = '1';
      var l = OFF.level(), v = get('offlineV'), kb = +get('offlineKB');
      Array.prototype.forEach.call(seg.children, function (b) { var on = b.getAttribute('data-l') === l; b.classList.toggle('on', on); b.setAttribute('aria-checked', String(on)); });
      what.textContent = WHAT[l] + (l && size[l] ? ' ' + size[l] + '.' : '');
      var n = '', pc = S.of ? Math.min(100, Math.round(100 * S.done / S.of)) : 0;
      if (!can) n = 'This browser cannot keep files.';
      else if (S.busy) n = S.of > 200 ? 'Saving: ' + pc + '% of ' + mb(S.of) + '. You can go on using the site.' : 'Looking for what is new…';
      else if (S.err === 'full') n = 'There is not enough room on this device. Choose “Two weeks”, or free some space.';
      else if (S.err) n = 'Not everything could be saved. The rest follows the next time you open the site with a connection.';
      else if (l && v) n = '✓ Saved' + (kb ? ' (' + mb(kb) + ')' : '') + ' and kept up to date. Works without a connection.';
      else if (l) n = 'The rest is saved the next time there is a connection.';
      else if (ios) n = 'On an iPhone, add the site to your home screen first and choose here inside the app: Safari clears what a site has kept after some days without a visit.';
      note.textContent = n; note.hidden = !n; bar.hidden = !(S.busy && S.of > 200); bar.firstChild.style.width = pc + '%';
    }
    draw(); ears.push(draw);
    if (can) list().then(function (L) { ['2w', 'all'].forEach(function (l) { size[l] = 'About ' + mb(sum(wanted(L.files, l))); }); LIST = null; draw(); }).catch(function () {});
    var ins = c.querySelector('.app-install');
    if (ins) ins.addEventListener('click', function () {
      OFF.install().then(function (r) {
        note.hidden = false;
        note.innerHTML = r === 'installed' ? 'Added. Open it from your home screen.' : r === 'dismissed' ? 'Not added. You can add it later from here.' :
          r === 'ios' ? 'In Safari, tap the <b>Share</b> button (the square with an arrow), then <b>Add to Home Screen</b>.' :
          'In your browser’s menu, choose <b>Install</b> or <b>Add to Home screen</b>.';
      });
    });
    return c;
  };
})();
