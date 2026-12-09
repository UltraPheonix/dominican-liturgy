# 1909 Breviary OCR → organized JSON

> Merged 9 Dec 2026 (slimmed from PR #1): kept perfect/v1.json, v2.json (the careful OCR, both volumes) and site_ready/;
> dropped the old Internet Archive text layer (v1.json, v2.json at this level), the per-page copies (perfect/v1/, v2/) and
> site_ready/feasts/ (a repeat of sanctorale.json); rerun perfect_ocr.py to regenerate them. The rule that wrote "cœlum" is
> reverted: the 1909 Breviary prints "cælum". Measured against the eye-checked texts (tools/b09/fix): about 22 errors per
> 100 words (11 ignoring accents and æ/œ); needs_eye_check does not predict errors. Never live without the eye pass.

**For the website agent: start at [`site_ready/HANDOFF.md`](site_ready/HANDOFF.md) and [`site_ready/index.json`](site_ready/index.json).**

## Source

Cormier 1909 Breviary, from Joseph’s Drive  
`Dominican Chant Propers – Source Materials / Antiphons`:

| Vol | Drive id | Pages |
|---|---|---|
| 1 | `1TCbbT9Zd8XZvWHP1a9Kb7ZZV001rh3OH` | 1577 |
| 2 | `1Wq-X2172ObfF3Xmvaly-ZE5AGjMvPs5N` | 1369 |

## Layout

```
tools/b09/ocr_json/
  manifest.json          # edition + Drive ids + page counts
  v1.json, v2.json       # earlier page dump (IA text layer) — superseded
  perfect_ocr.py         # careful tessdata_best re-OCR (use this)
  perfect/               # per-page JSON + assembled v1.json / v2.json
  lat.user-words         # liturgical Latin lexicon for Tesseract
  organize.py            # build the site_ready package (prefers perfect/)
  site_ready/
    HANDOFF.md           # how to put this on dominicanrite.com
    index.json           # master map
    sanctorale.json      # all saints' feasts (date|title → hours + text)
    feasts/*.json        # one file per feast
    temporale.json
    psalter.json
    commune.json
    rubrics.json
    supplements.json
```

## Careful OCR (required for site text)

The Drive PDFs’ Internet Archive text layer is **not** good enough. Use:

```bash
# PDFs at /tmp/b09/v1.pdf and v2.pdf; tessdata_best at /tmp/tessdata_best
pip install pymupdf pillow   # if needed
python3 tools/b09/ocr_json/perfect_ocr.py          # both volumes, resumable
# or: python3 tools/b09/ocr_json/perfect_ocr.py 1  # one volume
python3 tools/b09/ocr_json/perfect_ocr.py assemble # rebuild volume JSON only
python3 tools/b09/ocr_json/organize.py             # rebuild site_ready from perfect/
```

Settings: tessdata_best `lat`, 400 dpi, autocontrast + sharpen, two-column split, TSV confidence, Latin drop-cap / ligature cleanup. Pages with weak OCR are flagged `needs_eye_check`.

**Still machine OCR.** Eye-check flagged pages against the page image before a day goes live.
