# Handoff: 1909 Breviary OCR → website

This folder is for the agent working on the site. **Do not re-OCR.** Use these files.

## What you get

| File | Use |
|---|---|
| `index.json` | Start here |
| `sanctorale.json` | Saints' Offices by `MM-DD\|title` — each has `hours` (vespers1, matins, lauds…) and full `text` |
| `temporale.json` | Proper of Time blocks |
| `psalter.json` | Psalter |
| `commune.json` | Commons |
| `rubrics.json` | Rubrics |
| `supplements.json` | Extra offices / litanies |
| `../v1.json`, `../v2.json` | Every PDF page if you need a citation or a missing piece |

## How to put it on the site

The live 1909 Office is `data/office1909/YYYY/MM-DD.json` built by `tools/b09/build.py`.
Wire this package by:

1. Matching `calendar1909.txt` entries to `sanctorale.json` → `feasts`.
2. Taking Latin from `hours.matins` / `hours.lauds` / `hours.vespers1` / `hours.vespers2` (etc.).
3. Keeping page cites from `volume` + `pdf_pages`.
4. Leaving any day “in præparatione” until the text is eye-checked on the scan (project rule).

Sanctorale feasts found: **318**.  
Calendar feasts not aligned: **14** (listed in `sanctorale.json` → `missing_from_alignment`).

Text comes from the careful re-OCR under `../perfect/` when that file is present (`tessdata_best` Latin, 400 dpi, two columns). Each feast may carry `mean_conf` and `needs_eye_check`. A day with `needs_eye_check` is not ready to go live until someone has compared it with the page image.

## Source

Drive folder (Joseph): Antiphons → Cormier 1909 `*_text.pdf` volumes.
