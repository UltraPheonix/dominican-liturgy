#!/usr/bin/env python3
"""Extract the 1909 Breviarium O.P. (Cormier) into organized per-page JSON.

Primary source: the text layer already in the Drive PDFs.
Fallback: Tesseract Latin OCR for empty or very thin pages.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import pymupdf as fitz

ROOT = Path(__file__).resolve().parent
PDF = {
    1: Path(os.environ.get("B09_V1", "/tmp/b09/v1.pdf")),
    2: Path(os.environ.get("B09_V2", "/tmp/b09/v2.pdf")),
}
DRIVE = {
    1: {
        "id": "1TCbbT9Zd8XZvWHP1a9Kb7ZZV001rh3OH",
        "name": "Breviarium_Cormier_1909_prior_cropped (5.18x6.5) pg 1-1577 (vol. 1)_text.pdf",
        "label": "Pars prior",
    },
    2: {
        "id": "1Wq-X2172ObfF3Xmvaly-ZE5AGjMvPs5N",
        "name": "Breviarium_Cormier_1909_posterior_cropped (5.18x6.5) pg 1-1374 (vol. 2)_text.pdf",
        "label": "Pars posterior",
    },
}

# Running-head → section. Order matters: first match wins.
SECTION_RULES = [
    (re.compile(r"RUBRIC|RUKRIC|RUBRICÆ|RUBRICAE", re.I), "rubrics"),
    (re.compile(r"PROPRIUM\s+SANCTORUM", re.I), "sanctorale"),
    (re.compile(r"COMMUNE\b", re.I), "commune"),
    (re.compile(
        r"ADVENTUS|NATIVITATE|EPIPHAN|SEPTUAGESIM|QUADRAGESIM|PASSIONE|RAMIS\s+PALM|"
        r"CENA\s+DOMINI|PARASCEVE|SABBATO\s+SANCTO|PASCH|ASCENSION|PENTECOST|"
        r"CORPUS\s+CHRISTI|TRINITAT|SACRATISSIMI\s+CORDIS",
        re.I,
    ), "temporale"),
    (re.compile(
        r"\bDIE\s+(?:[IVXLC]+|[0-9]+)\.?\s+(?:JAN|FEB|MART|APR|MAI|IUN|JUL|AUG|SEP|OCT|NOV|DEC)",
        re.I,
    ), "sanctorale"),
    (re.compile(
        r"AD\s+MATUTINUM|AD\s+LAUDES|AD\s+PRIMAM|AD\s+TERTIAM|AD\s+SEXTAM|"
        r"AD\s+NONAM|AD\s+VESPERAS|AD\s+COMPLETORIUM|PSALTER|FERIA\s+|DOMINICA\s+AD\s+",
        re.I,
    ), "psalter"),
    (re.compile(
        r"LITANI|SUFFRAG|OFFICIUM\s+B\.?\s*M|OFFICIUM\s+DEFUNCT|SEPTEM\s+PSALMI|"
        r"ORDO\s+AD\s+|BENEDICTIO|PRECES\b",
        re.I,
    ), "supplement"),
]

BOOK_PAGE_RE = re.compile(
    r"(?m)^\s*((?:[ivxlcdm]+\.?|[0-9]+(?:\*[0-9]*)?|[0-9]+\*[0-9]*))\s*$",
    re.I,
)
HEAD_PAGE_RE = re.compile(
    r"(?:\b([ivxlcdm]{1,8})\.?\b)|(?:\b(\d{1,4})\*?\b)",
    re.I,
)


def clean_text(t: str) -> str:
    t = t.replace("\u00ad", "")  # soft hyphen
    t = re.sub(r"[ \t]+\n", "\n", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip() + ("\n" if t.strip() else "")


def running_head(text: str) -> str:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if not lines:
        return ""
    # Prefer an early all-caps / title-ish line
    for ln in lines[:4]:
        letters = re.sub(r"[^A-Za-zÆŒæœÁÉÍÓÚáéíóú]", "", ln)
        if len(letters) >= 8 and sum(1 for c in letters if c.isupper()) / len(letters) > 0.6:
            return ln
    return lines[0][:120]


def book_page(text: str, head: str) -> str | None:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    # Standalone page number near the top
    for ln in lines[:6]:
        if BOOK_PAGE_RE.fullmatch(ln):
            return ln.rstrip(".")
    # Often the head line ends with the page number
    if head:
        m = re.search(r"(\d{1,4}\*?|[ivxlcdm]{1,8}\.?)\s*$", head, re.I)
        if m and len(m.group(1)) <= 6:
            return m.group(1).rstrip(".")
    return None


def classify_section(head: str, text: str, prev: str) -> str:
    probe = (head + "\n" + "\n".join(text.splitlines()[:8]))[:500]
    for rx, name in SECTION_RULES:
        if rx.search(probe):
            return name
    if prev and prev != "unknown":
        return prev
    # Front matter: very early pages with little body text
    if not head and len(text) < 200:
        return "front"
    return "unknown"


def tesseract_page(doc: fitz.Document, i: int, dpi: int = 300) -> str:
    """OCR one page with Latin Tesseract. Returns text or ''."""
    if not shutil_which("tesseract"):
        return ""
    pix = doc[i].get_pixmap(dpi=dpi, colorspace=fitz.csGRAY)
    with tempfile.TemporaryDirectory() as td:
        png = Path(td) / "p.png"
        pix.save(png)
        out_base = Path(td) / "out"
        env = dict(os.environ)
        env["OMP_THREAD_LIMIT"] = "1"
        r = subprocess.run(
            ["tesseract", str(png), str(out_base), "-l", "lat", "--psm", "1"],
            capture_output=True,
            text=True,
            env=env,
        )
        txt_path = Path(str(out_base) + ".txt")
        if r.returncode != 0 or not txt_path.exists():
            return ""
        return txt_path.read_text(encoding="utf-8", errors="replace")


def shutil_which(cmd: str) -> str | None:
    from shutil import which

    return which(cmd)


def extract_volume(vol: int, ocr_thin: bool = True, thin_limit: int = 40) -> dict:
    path = PDF[vol]
    if not path.exists():
        raise SystemExit(f"missing PDF for volume {vol}: {path}")
    doc = fitz.open(path)
    pages = []
    prev_section = "front"
    ocr_count = 0
    for i in range(doc.page_count):
        raw = doc[i].get_text("text")
        method = "text_layer"
        if (not raw.strip() or len(raw.strip()) < thin_limit) and ocr_thin:
            ocr = tesseract_page(doc, i)
            if len(ocr.strip()) > len(raw.strip()):
                raw = ocr
                method = "tesseract_lat"
                ocr_count += 1
        text = clean_text(raw)
        head = running_head(text)
        section = classify_section(head, text, prev_section)
        if section != "unknown":
            prev_section = section
        pages.append(
            {
                "pdf_page": i + 1,
                "book_page": book_page(text, head),
                "section": section,
                "running_head": head,
                "text": text,
                "method": method,
                "chars": len(text),
            }
        )
        if (i + 1) % 100 == 0 or i + 1 == doc.page_count:
            print(f"  v{vol}: {i + 1}/{doc.page_count} (ocr fallbacks so far: {ocr_count})", flush=True)
    meta = DRIVE[vol]
    return {
        "volume": vol,
        "label": meta["label"],
        "source": {
            "drive_id": meta["id"],
            "filename": meta["name"],
            "page_count": doc.page_count,
        },
        "stats": {
            "pages": len(pages),
            "chars": sum(p["chars"] for p in pages),
            "empty": sum(1 for p in pages if p["chars"] == 0),
            "by_section": _count(pages, "section"),
            "by_method": _count(pages, "method"),
            "ocr_fallbacks": ocr_count,
        },
        "pages": pages,
    }


def _count(pages, key):
    out = {}
    for p in pages:
        out[p[key]] = out.get(p[key], 0) + 1
    return dict(sorted(out.items(), key=lambda kv: (-kv[1], kv[0])))


def main(argv: list[str]) -> None:
    vols = [1, 2]
    if len(argv) > 1:
        vols = [int(x) for x in argv[1:]]
    results = {}
    for vol in vols:
        print(f"Extracting volume {vol}…", flush=True)
        data = extract_volume(vol)
        out = ROOT / f"v{vol}.json"
        out.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"  wrote {out} ({out.stat().st_size // 1024} KB)", flush=True)
        print(f"  stats: {json.dumps(data['stats'], ensure_ascii=False)}", flush=True)
        results[str(vol)] = {
            "label": data["label"],
            "source": data["source"],
            "stats": data["stats"],
            "file": out.name,
        }

    manifest = {
        "title": "Breviarium juxta ritum Sacri Ordinis Prædicatorum",
        "editor": "Hyacinthus Maria Cormier O.P.",
        "year": 1909,
        "rite": "Dominican (Ordo Praedicatorum)",
        "language": "la",
        "drive_folder": "https://drive.google.com/drive/folders/1FyM6U0TeWvopHxY0t1ueXaqUsx0V_gPC",
        "drive_subfolder": "Antiphons",
        "method": (
            "Primary: extract embedded text layer from the cropped Internet Archive PDFs. "
            "Fallback: Tesseract 5 Latin (--psm 1) for empty or very thin pages. "
            "Section labels are inferred from running heads; book_page when a page number is visible."
        ),
        "volumes": results,
        "note": (
            "The embedded text layer is itself OCR and still contains typical scan errors "
            "(broken words, confused glyphs). Pages marked method=tesseract_lat were re-read "
            "locally. A full high-quality re-OCR of every page is a separate, longer pass."
        ),
    }
    man = ROOT / "manifest.json"
    man.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {man}", flush=True)


if __name__ == "__main__":
    main(sys.argv)
