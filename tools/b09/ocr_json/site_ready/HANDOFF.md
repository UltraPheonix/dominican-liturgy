# Handoff: 1909 Breviary OCR → website

This folder is for the agent working on dominicanrite.com. **Do not re-OCR.** Put these files on the site.

## Start here

1. Read `index.json`
2. Load saints from `sanctorale.json` (or individual files in `feasts/`)
3. Fall back to `../v1.json` / `../v2.json` when you need a page citation or a missing piece

## What each file is

| File | What it is |
|---|---|
| `sanctorale.json` | Proper of Saints. Key = `MM-DD\|calendar title`. Each feast has `hours` (vespers1, matins, lauds, …), full `text`, `volume`, `pdf_pages` |
| `feasts/*.json` | Same feasts, one file each (`08-04__s_p_n_dominici_conf.json`) |
| `temporale.json` | Proper of Time (page blocks) |
| `psalter.json` | Psalter |
| `commune.json` | Commons |
| `rubrics.json` | Rubricae generales |
| `supplements.json` | Litanies, suffrages, special offices |
| `../v1.json`, `../v2.json` | Raw page dump of both volumes |
| `../manifest.json` | Drive source ids |

## How to wire into the site

The live 1909 Office is `data/office1909/YYYY/MM-DD.json` (built by `tools/b09/build.py`).

Recommended path:

1. Match `tools/b09/calendar1909.txt` to `sanctorale.json` → `feasts` by `date` + `title`.
2. Prefer structured `hours.matins` / `hours.lauds` / `hours.vespers1` / `hours.vespers2` when present.
3. If a feast only has `hours.full`, keep that Latin and split later, or leave the day “in præparatione”.
4. Cite `volume` + `pdf_pages` on the Office source line.
5. **Do not invent chant** — this package is text only.
6. Eye-check against the page image before marking a day live (Joseph’s rule in `RULINGS.md` / `OFFICE_GOAL.md`).

## Coverage (this build)

- **224** sanctorale feasts aligned and written
- **117** calendar feasts not yet aligned (listed in `sanctorale.json` → `missing_from_alignment`) — usually memoriae, vigils, or OCR headings too damaged to match
- Hours are split when the book’s own labels (`Ad Matutinum`, `Ad Laudes`, …) were found; otherwise `hours.full` holds the whole feast text

## Source

Joseph’s Drive → Antiphons → Cormier 1909 `*_text.pdf` (vols 1–2).
