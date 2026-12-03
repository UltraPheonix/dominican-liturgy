# Booklet builder (helper "booklets", 3 Dec 2026)

Joseph (RULINGS.md, "Redesign", 3 Dec 07:36-07:55): the Booklets tab opens a builder page (day, form, which booklets, live
preview, download); everything special on the day is included by default, each with a box to leave it out.

## Built (local, not pushed)
- booklet.html: no `?b=` = the builder (body.builder, #bld); `?b=choir|priest|cong|read` = one booklet (as before).
  `window.__bkHash` keeps the address before app.js rewrites it.
- js/bbuilder.js (new): the builder UI. Day (date, ‹ ›, Today), Mass select (the day's Masses + votive and Requiem Masses the
  day allows, from massesOf(d).day.votive / .requiem), form (Low/Sung/Solemn/Conventual), "Also on this day" checkboxes,
  booklets (Choir, Priest, People, Readings) each with "Print / PDF", English facing/below/none, paper A4/Letter.
  Preview = iframe `booklet.html?b=X&embed=1&tr=&paper=&x=<ids>#<mass hash>`; it posts its height and "ready".
  Print: the iframe's print() on a computer; a new tab with `&print=1` (prints itself when laid out) on phones.
  Choices kept in the builder's hash (bk, tr, paper, view, x) and localStorage bkPrefs.
- js/booklet.js: params embed/print/tr/paper/x; extrasOf(api) (exported OPBook.extras): asp, proc-purificatio,
  proc-ascensio, proc-rogationes (Rogation days and St Mark 25 Apr), pr (Ash Wednesday ashes), hw-<n> (Holy Week sections
  but "Ad Missam"; the Office hours unticked), proc-salve (unticked). Processions read from processions.html (DOMParser)
  and laid out per book (procUnits). Holy Week now also in the Choir book (hwChoir) and the People's (hwCong).
  New Readings booklet (buildRead). Letter paper geometry; pair() modes below/none; People's Asperges (data/ordinary.js).
- booklet.css: builder styles, embed, letter, pair modes.
- js/app.js (one line, BOOKP branch): state.vot / state.short read from the hash (votive form in a booklet).

## To do / test
- Test in Chrome (under flock /tmp/browser.lock) desktop + 390 px: ordinary day, a Sunday, 2 Feb 2027, 10 Feb 2027,
  3 May 2027, 6 May 2027, 21 Mar 2027; print each to PDF once.
- Test server: `python3 -m http.server 8791 --bind 127.0.0.1` from the repo; scripts /tmp/bk/bld.py, /tmp/bk/shot.py.
