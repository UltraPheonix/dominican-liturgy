# 1909 Breviary OCR → organized JSON

Source PDFs (Cormier 1909, text-layer copies from Joseph’s Drive
`Dominican Chant Propers – Source Materials / Antiphons`):

| Vol | File | Drive id | Pages |
|---|---|---|---|
| 1 | `Breviarium_Cormier_1909_prior_cropped … (vol. 1)_text.pdf` | `1TCbbT9Zd8XZvWHP1a9Kb7ZZV001rh3OH` | 1577 |
| 2 | `Breviarium_Cormier_1909_posterior_cropped … (vol. 2)_text.pdf` | `1Wq-X2172ObfF3Xmvaly-ZE5AGjMvPs5N` | 1369 |

## Output

- `manifest.json` — edition metadata, page counts, method notes
- `v1.json` / `v2.json` — one object per PDF page, organized fields
- `extract.py` — builds the JSON from the PDFs (text layer first; Tesseract Latin for empty/weak pages)

## Page object

```json
{
  "pdf_page": 101,
  "book_page": "15",
  "section": "psalter",
  "running_head": "DOMINICA AD MATUTINUM.",
  "text": "…",
  "method": "text_layer",
  "chars": 2370
}
```

`section` is one of: `front`, `rubrics`, `psalter`, `temporale`, `sanctorale`,
`commune`, `supplement`, `unknown`.

## Rebuild

```bash
# PDFs at /tmp/b09/v1.pdf and /tmp/b09/v2.pdf
python3 tools/b09/ocr_json/extract.py
```
