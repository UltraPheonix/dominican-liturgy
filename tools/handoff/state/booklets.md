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

## Tested (3 Dec, Chrome under the lock)
- Builder desktop 1300 px and phone 390 px: 3 Dec 2026, 6 Dec 2026 (Sunday, Asperges), 2 Feb 2027, 10 Feb, 3-4 May
  (Rogations; the Rogation Mass chosen by default when it goes with the procession, not on Sundays), 6 May (Ascension),
  21 Mar (Palm Sunday), 25 Mar (Maundy Thursday), 26 Mar (Good Friday), 25 Apr (St Mark). No page errors.
- Interactions: unticking a rite reloads the preview without it; Readings tab added/removed; Low disables Readings.
- PDFs (page.pdf, prefer CSS page size) for every booklet of Candlemas and Palm Sunday, Ash Wednesday, Rogation Monday,
  Ascension; Letter + English below (3 Dec), English none + no procession (2 Feb), Readings (6 Dec). Contact sheets in
  tools/check/out/booklets/.
- Also fixed: the People's booklet printed the Gloria/Credo on days without them (cong 'ord' now checks ORD).

## Open / questions for Joseph
- The Office hours of Holy Week and the Salve procession are offered unticked: tick by default?
- Rogation Mass as the default with the procession (not on Sundays): OK?
- Ash Wednesday: only the three antiphons are in the data (no blessing prayers of the ashes).
- Not covered: a Corpus Christi procession (not in processions.html); the 1959/1965 Holy Week form in the booklets.
- Long rubric + first chant lines are kept together, which can leave a gap at the foot of a page (old pagination rule).
