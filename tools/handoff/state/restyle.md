# Restyle of the other pages to the "A+E 1" Mass design (restyle helper)

Scope: holyweek.html, office.html, rubrics.html (template tools/rubrics/build_rubrics.py), prayers.html
(template tools/prayers/build_prayers.py), processions.html (template tools/proc/build_proc.py), about.html.
NOT mine: booklet.html, js/booklet*.js, js/shell.js, shell.css's existing Settings / This Mass block.
My CSS goes only at the END of shell.css in the section "/* ===== other pages (restyle helper) */".

Tools: /tmp/restyle/tools/shot.py OUTDIR pages... (390x844 + 1300x900, blocks external fonts; run under
`flock -w 900 /tmp/browser.lock`), /tmp/restyle/tools/dbg.py URL JS. Before shots: /tmp/restyle/before/, after: /tmp/restyle/after/.

## Done
- before screenshots taken (all 7 pages)
- verified build_rubrics.py / build_prayers.py / build_proc.py rebuild byte-identical output before editing
  (build_proc.py: RENDER script now put before js/shell.js, as on the live page)
- BUG FIX: the Office never loaded ("could not be loaded"): js/names.js replaced window.OPNames (from js/cal.js: la, en),
  so OPNames.la threw in office.js. Both now merge into one object (js/names.js, js/cal.js).
- js/pages.js (new; loaded after js/shell.js on holyweek, office, rubrics, prayers, processions, about):
  HW day bar (‹ day ›, popover of the 7 days = the moved #hwDays, rite chip), HW Settings as rows (rite, 1959 switch,
  translation, Order of Mass, Kyriale, Print & share, edit); Office chip + Settings as rows (day, breviary, translation,
  chant, priest); Library: TOC <details> open on desktop, active tab scrolled into view.
- holyweek.html, office.html: gear/sheet labelled "Settings"; pages.js script tag. about.html: pages.js tag.
- templates: rubrics/prayers headers get <div class="top-tools"> (search was missing), TOC wrapped in
  <details class="lib-toc">, pages.js tag; rebuilt rubrics.html, prayers.html, processions.html.
- shell.css: section "/* ===== other pages (restyle helper) */" at the end.

- sw.js: js/pages.js in SHELL, VERSION propria-v296
- checks passed: Chromium + WebKit 390x844 / 1300x900, dark, print, functional click-through (tools/func.py), no console errors
- after shots: /tmp/restyle/after/ (also dark/, print/, wk/)

## Left
- nothing; waiting on Joseph's review. Not pushed.
