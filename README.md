# dominicanrite.com: the Dominican Rite Mass and Office

The Mass and the Divine Office of the Dominican Rite (Ordo Praedicatorum) for any day, in Latin and English, with the chant in
square notation, from the Order's own books: the Missale O.P. (1939; 1965 for the 1960 calendar), the Graduale O.P. (1928, 1950),
the Breviarium O.P. (1909, 1924), the Antiphonarium O.P. (1933), the Processionarium (1913) and the Caeremoniale (1869).
A static site (GitHub Pages); no build step is needed to serve it.

## Pages
| Page | What it is | Code |
|---|---|---|
| index.html | the Mass of the day (1939 or 1960 calendar), by role: priest, choir, in the pews, friar | js/app.js, js/mrank.js (1939), js/mrank60.js (1960), data/*.js |
| holyweek.html | Holy Week (1939; the 1959 reform for reference) | js/app.js, data/holyweek*.js |
| office.html | the Divine Office, 1954 and 1909 | js/office.js, js/orank.js, data/office/, data/office1909/ |
| booklet.html | the booklet builder (choir, priest, people, readings) | js/bbuilder.js, js/booklet.js |
| rubrics.html, prayers.html, processions.html, about.html | the Library | built by tools/rubrics, tools/prayers, tools/proc |
| (every page) | menu, search, Settings | js/ui.js, js/shell.js, js/pages.js, shell.css, style.css |

Chant: gabc/ (one file per chant) drawn by js/exsurge.min.js through js/chant.js; tones in js/tones.js, js/mtones.js, js/psalm.js.
Offline: sw.js (its VERSION is bumped on every push).

## The repository
- `RULINGS.md`: every decision Joseph has made, with the date. Read it first.
- `docs/SOURCES.md`: every book used, where it is and where it came from. `docs/`: older notes.
- `tools/`: the builders and checks. The main ones:
  - `tools/check/`: `mass_sweep.py` (224 test days; run before every push), `year.py` (a whole year), `office.py` and `office_page.py` (the Office). Browser runs go under `flock /tmp/browser.lock` (`tools/check/BROWSER_LOCK.md`).
  - `tools/audit/fixes/*.json` + `apply_fixes.py`: the only way Mass data is changed (`--dry` must show 0 conflicts).
  - `tools/push_files.sh MSG files…`: pushes only the named files (a missing path is removed), after the sweep.
  - Mass: `tools/m39`, `tools/m33`, `tools/g28`, `tools/g50`, `tools/orat39`, `tools/ordo44`, `tools/cal60`, `tools/hw39`, `tools/passion`, `tools/ashes`, `tools/friars`, `tools/caer`.
  - Office: `tools/b09` (1909), `tools/office` (1954), `tools/OFFICE_HANDOFF.md`.
  - `tools/handoff/state/*.md`: each line of work's current state ("Resume here").
  - `tools/TODO.md`, `tools/HANDOFF.md`, `tools/STATUS.md`: the long-running plan and history.

A private project for devotion and reference, not affiliated with the Order of Preachers.
Based on the Propers tool of [bbloomf/jgabc](https://github.com/bbloomf/jgabc).
