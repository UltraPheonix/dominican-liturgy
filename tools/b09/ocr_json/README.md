# 1909 Breviary OCR → organized JSON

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
  v1.json, v2.json       # every PDF page (text, section, running head)
  extract.py             # rebuild page JSON from the PDFs
  reocr.py               # optional full Tesseract re-OCR pass
  organize.py            # build the site_ready package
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

## Rebuild

```bash
# PDFs at /tmp/b09/v1.pdf and v2.pdf
python3 tools/b09/ocr_json/extract.py
python3 tools/b09/ocr_json/organize.py
```

Text quality: the Drive PDFs already carry an Internet Archive text layer; empty leaves are marked `blank`. A full local Tesseract re-OCR of every page is available via `reocr.py` if you need a second pass.
